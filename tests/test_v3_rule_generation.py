"""The V3 catalog is a build artifact: edit CORRECTIONS in audit_rules.py, regenerate, review.

rules_v3.csv must never be edited by hand, or the next regeneration silently drops the edit.
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

from src.tools import rule_filter


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "auditoria_rules_v3" / "audit_rules.py"


def load_audit():
    spec = importlib.util.spec_from_file_location("audit_rules", AUDIT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RuleGenerationTests(unittest.TestCase):
    def regenerate(self, audit):
        """Run the real generator into a temp folder, restoring the shared filter state."""
        saved = (rule_filter.RULES, rule_filter.BY_ID)
        directory = tempfile.TemporaryDirectory(prefix="rules-v3-")
        self.addCleanup(directory.cleanup)
        out = Path(directory.name)
        audit.DST = out / "rules_v3.csv"
        audit.OUTDIR = out
        try:
            code = audit.main()
        finally:
            rule_filter.RULES, rule_filter.BY_ID = saved
        return code, out

    def test_generator_reproduces_the_committed_catalog_and_diff(self):
        audit = load_audit()
        code, out = self.regenerate(audit)
        self.assertEqual(code, 0)
        self.assertEqual(
            (out / "rules_v3.csv").read_bytes(),
            (ROOT / "src" / "tools" / "rules_v3.csv").read_bytes(),
            "rules_v3.csv differs from the generator output: edit CORRECTIONS, not the CSV",
        )
        self.assertEqual(
            (out / "diff_summary.md").read_bytes(),
            (ROOT / "auditoria_rules_v3" / "diff_summary.md").read_bytes(),
        )

    def test_generator_never_modifies_the_original_catalog(self):
        source = ROOT / "src" / "tools" / "rules.csv"
        before = source.read_bytes()
        audit = load_audit()
        self.regenerate(audit)
        self.assertEqual(source.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
