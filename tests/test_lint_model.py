import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location("lint_model", ROOT / "scripts/lint_model.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "examples/model.json").read_text(encoding="utf-8"))

    def codes(self):
        return {item["code"] for item in MODULE.lint(self.model)}

    def test_proposed_example_is_consistent(self):
        self.assertEqual(MODULE.lint(self.model), [])

    def test_missing_endpoint(self):
        self.model["relationships"][0]["to"] = "absent"
        self.assertIn("missing-endpoint", self.codes())

    def test_duplicate_identity(self):
        self.model["elements"].append(copy.deepcopy(self.model["elements"][0]))
        self.assertIn("duplicate-id", self.codes())

    def test_cycle(self):
        self.model["elements"].extend([
            dict(id="node_a", kind="deployment-node", parent="node_b"),
            dict(id="node_b", kind="deployment-node", parent="node_a"),
        ])
        self.assertIn("containment-cycle", self.codes())

    def test_hidden_view_endpoint(self):
        self.model["views"][0]["relationships"].append("opens_web")
        self.assertIn("hidden-endpoint", self.codes())

    def test_verified_requires_evidence(self):
        self.model["elements"][0]["status"] = "verified"
        self.assertIn("verified-without-evidence", self.codes())

    def test_view_level(self):
        self.model["views"][0]["elements"].append("api")
        self.assertIn("view-level", self.codes())


if __name__ == "__main__":
    unittest.main()
