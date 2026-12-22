import os
import unittest
from unittest.mock import patch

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


if __name__ == "__main__":
    unittest.main()
