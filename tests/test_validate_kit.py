import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import validate_kit


class TaxonomyTests(unittest.TestCase):
    def test_all_taxonomies_load(self):
        ids = validate_kit.load_taxonomy_ids(ROOT)
        self.assertEqual(len(ids), 8)
        for name, terms in ids.items():
            self.assertTrue(terms, name)

    def test_classifications_present(self):
        ids = validate_kit.load_taxonomy_ids(ROOT)
        for term in ("DC-PHI", "DC-PII", "DC-PCI", "DC-PUBLIC"):
            self.assertIn(term, ids["data-classifications"])


class SchemaTests(unittest.TestCase):
    def test_schemas_load(self):
        schemas = validate_kit.load_schemas(ROOT)
        self.assertEqual(len(schemas), 15)

    def test_agent_schema_required(self):
        schemas = validate_kit.load_schemas(ROOT)
        self.assertIn("agent_id", schemas["agent"]["required"])
        self.assertIn("owner", schemas["agent"]["required"])


class ValidateTests(unittest.TestCase):
    def test_examples_pass(self):
        files, rows, errors = validate_kit.validate(ROOT / "examples")
        self.assertGreater(files, 0)
        self.assertEqual(errors, [])

    def test_bad_taxonomy_id_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "agent-inventory.csv"
            with open(path, "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["agent_id", "agent_type", "autonomy_level", "human_gate_type"])
                w.writerow(["AGT-9", "AGT-NOPE", "AUT-1", "GATE-EACH"])
            files, rows, errors = validate_kit.validate(path)
            self.assertTrue(any("AGT-NOPE" in e for e in errors))

    def test_bad_date_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "findings.csv"
            with open(path, "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["finding_id", "control_id", "severity", "due_date"])
                w.writerow(["FND-9", "AG-01", "SEV-HIGH", "Jan 15"])
            files, rows, errors = validate_kit.validate(path)
            self.assertTrue(any("due_date" in e for e in errors))

    def test_engagement_json_passes(self):
        files, rows, errors = validate_kit.validate(ROOT / "examples" / "engagement.json")
        self.assertEqual(errors, [])

    def test_main_usage_error(self):
        self.assertEqual(validate_kit.main(["validate_kit.py"]), 2)

    def test_main_missing_path(self):
        self.assertEqual(validate_kit.main(["validate_kit.py", "/nope/nothing"]), 2)


if __name__ == "__main__":
    unittest.main()
