import unittest
from content import CATALOG
from main import app


class ResearchPageTests(unittest.TestCase):
    def test_research_domain_routes_are_registered(self):
        paths = {route.path for route in app.routes if hasattr(route, "path")}
        expected = {
            "/science",
            "/science/{domain}",
            "/notebooks",
            "/datasets",
            "/gallery",
            "/api",
        }
        self.assertTrue(expected.issubset(paths))

    def test_domain_catalogue_contains_all_requested_disciplines(self):
        slugs = {item["slug"] for item in CATALOG["research_domains"]}
        self.assertEqual(
            slugs,
            {"mathematics", "physics", "medical", "biology", "chemistry", "quantum"},
        )

    def test_model_task_taxonomy_is_exposed_in_catalogue(self):
        categories = CATALOG["model_task_categories"]
        self.assertIn("sentence-similarity", categories["Language"])
        self.assertIn("automatic-speech-recognition", categories["Audio"])
        self.assertIn("object-detection", categories["Vision"])
        self.assertIn("reinforcement-learning", categories["Specialist"])

    def test_workbook_registry_includes_quantum_workflow_sheets(self):
        names = {item["name"] for item in CATALOG["sheets"]}
        self.assertIn("Teleportation_Simulation", names)
        self.assertIn("AI_Quantum_Workflows", names)
        self.assertEqual(len(names), 33)

    def test_project_metadata_is_exposed(self):
        metadata = CATALOG["project_metadata"]
        self.assertEqual(metadata["author"], "Seriki Yakub")
        self.assertEqual(metadata["year"], 2025)
        self.assertEqual(metadata["paper_type"], "scientific_paper")
        self.assertEqual(metadata["dataset_license"], "creativeml-openrail-m")
        self.assertIn("QuantumIDE", metadata["related_projects"])

    def test_catalogue_does_not_claim_dataset_ingestion(self):
        self.assertEqual(CATALOG["dataset"]["status"], "external-source-not-ingested")


if __name__ == "__main__":
    unittest.main()
