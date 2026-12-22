import os
import unittest
import httpx
from unittest.mock import AsyncMock, patch

from starlette.testclient import TestClient

from main import app
from service_integration import configured_service_url

client = TestClient(app)


class ServiceIntegrationTests(unittest.TestCase):
    def test_service_page_is_registered(self):
        response = client.get("/service")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Connected workbook service", response.text)
        self.assertIn("AURA_PAPERWEB_API_URL", response.text)

    def test_health_is_explicitly_unavailable_when_unconfigured(self):
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": ""}):
            response = client.get("/api/service/health")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json()["error"], "service_not_configured")

    def test_search_rejects_oversized_query_before_network_access(self):
        response = client.get("/api/service/search", params={"q": "x" * 201})
        self.assertEqual(response.status_code, 400)

    def test_upload_requires_expected_extension(self):
        response = client.post(
            "/api/service/workbooks/import",
            files={"workbook": ("macro.xlsm", b"not a workbook", "application/octet-stream")},
        )
        self.assertEqual(response.status_code, 415)

    def test_service_url_requires_http_scheme_and_host(self):
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "javascript:alert(1)"}):
            self.assertIsNone(configured_service_url())
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://example.invalid/api"}):
            self.assertEqual(configured_service_url(), "https://example.invalid/api")

    def test_service_url_rejects_embedded_credentials(self):
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://user:secret@example.invalid"}):
            self.assertIsNone(configured_service_url())

    def test_service_url_rejects_malformed_authority(self):
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://[invalid"}):
            self.assertIsNone(configured_service_url())
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://example.invalid:bad"}):
            self.assertIsNone(configured_service_url())

    def test_health_proxies_to_configured_companion_service(self):
        payload = {"status": "ok", "service": "aura-paperweb"}
        upstream = httpx.Response(200, json=payload)
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://api.example.invalid"}):
            with patch("service_integration.service_request", new=AsyncMock(return_value=upstream)) as request:
                response = client.get("/api/service/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), payload)
        request.assert_awaited_once_with("/api/health", params=None)

    def test_import_proxies_xlsx_and_returns_download(self):
        upstream = httpx.Response(
            200,
            content=b"sample-xlsl-package",
            headers={
                "content-type": "application/vnd.aura.xlsl",
                "content-disposition": 'attachment; filename="aura-workbook.xlsl"',
            },
        )
        with patch.dict(os.environ, {"AURA_PAPERWEB_API_URL": "https://api.example.invalid"}):
            with patch("service_integration.service_request", new=AsyncMock(return_value=upstream)) as request:
                response = client.post(
                    "/api/service/workbooks/import",
                    files={"workbook": ("sample.xlsx", b"xlsx-bytes", "application/octet-stream")},
                )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"sample-xlsl-package")
        self.assertEqual(response.headers["content-type"], "application/vnd.aura.xlsl")
        self.assertIn("attachment", response.headers["content-disposition"])
        request.assert_awaited_once()


if __name__ == "__main__":
    unittest.main()
