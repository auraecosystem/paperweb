import unittest
from content import CATALOG, DOCS
from main import app

class CatalogTests(unittest.TestCase):
    def test_app_registers_core_routes(self):
        paths = {route.path for route in app.routes if hasattr(route, "path")}
        for path in (
            "/", "/explore", "/papers", "/workbooks", "/formats", "/quantum",
            "/playground", "/research", "/extensions", "/sheets", "/search",
            "/api/catalog", "/health",
        ):
            self.assertIn(path, paths)

    def test_registry_sections(self):
        for key in ("project", "extensions", "sheets", "functions", "dataset", "formats", "papers"):
            self.assertIn(key, CATALOG)

    def test_extension_pages_are_generated(self):
        for item in CATALOG["extensions"]:
            self.assertIn("extensions/" + item["slug"], DOCS)

    def test_sheet_pages_are_generated(self):
        for item in CATALOG["sheets"]:
            self.assertIn("sheets/" + item["slug"], DOCS)

    def test_format_pages_exist(self):
        for name in ("xqsl", "xsim", "xrls", "xai", "xdim"):
            self.assertIn("formats/" + name, DOCS)

    def test_research_pages_exist(self):
        for key in ("research/quantum-paper", "research/bibliography", "research/model-task-taxonomy"):
            self.assertIn(key, DOCS)

    def test_slugs_are_unique(self):
        for key in ("extensions", "sheets"):
            slugs = [item["slug"] for item in CATALOG[key]]
            self.assertEqual(len(slugs), len(set(slugs)))

    def test_dataset_conflict_is_visible(self):
        data = CATALOG["dataset"]
        self.assertEqual(data["status"], "external-source-not-ingested")
        self.assertNotEqual(data["reported_metadata_examples"], data["reported_narrative_examples"])
        self.assertIn("263,098", DOCS["datasets/aura-the-auracle"])
        self.assertIn("260,293", DOCS["datasets/aura-the-auracle"])

    def test_core_documentation_exists(self):
        for key in (
            "index", "system/engines", "system/xlsl", "system/pipelines",
            "system/data-governance", "developers/extension-authoring",
            "developers/contributing", "functions/core-functions",
            "datasets/aura-the-auracle",
        ):
            self.assertIn(key, DOCS)

if __name__ == "__main__":
    unittest.main()
