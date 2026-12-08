"""Unit checks for the read-only portfolio branch governance contract."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from branch_governance import audit, validate


class BranchGovernanceTests(unittest.TestCase):
    def setUp(self):
        self.policy = json.loads((ROOT / "docs/branch-governance.json").read_text(encoding="utf-8"))

    def test_reference_policy(self):
        self.assertEqual(validate(self.policy), [])

    def test_caos_publication_exception(self):
        policy = copy.deepcopy(self.policy)
        policy.update(publication="master", permanent=["master", "development"], allowedPrefixes=["feature/", "docs/"])
        report = audit(policy, ["master", "development", "feature/f1"])
        self.assertFalse(report["missingPermanent"])
        self.assertFalse(report["aboveTarget"])

    def test_state_and_bot_refs(self):
        self.policy["exceptions"].extend(["automation/cdos-state", "release-please--branches--main"])
        result = audit(self.policy, ["main", "development", "automation/cdos-state", "release-please--branches--main", "dependabot/pip/x", "archive/recovery", "docs/branches"])
        self.assertEqual(len(result["exempt"]), 4)
        self.assertEqual(result["nonExemptTopics"], 1)
        self.assertFalse(result["cleanupAuthorized"])

    def test_budget_and_legacy_are_advisory(self):
        refs = ["main", "development", "fix/a", "fix/b", "fix/c", "old-long-name", "feat/x", "docs/y"]
        result = audit(self.policy, refs)
        self.assertTrue(result["aboveTarget"])
        self.assertTrue(result["aboveExceptionalTotal"])
        self.assertEqual(result["legacy"], ["old-long-name"])
        self.assertFalse(result["cleanupAuthorized"])

    def test_missing_permanent(self):
        self.assertEqual(audit(self.policy, ["main"])["missingPermanent"], ["development"])

    def test_invalid_authority_and_schema(self):
        for changes in ({"agentMayDeleteRefs": True}, {"targetActiveTopics": True}, {"permanent": ["main", "main"]}, {"publication": []}, {"allowedPrefixes": ["FIX/"]}, {"exceptions": [None]}, {"version": "2"}):
            with self.subTest(changes=changes):
                self.assertTrue(validate({**self.policy, **changes}))
        self.assertTrue(validate([]))

    def test_duplicate_inventory_rejected(self):
        with self.assertRaises(ValueError):
            audit(self.policy, ["main", "main"])


if __name__ == "__main__":
    unittest.main()
