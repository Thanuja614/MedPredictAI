"""Unit tests verifying module loading and exported symbols for backend/app/clinical/pharmacology/pgx_guidelines_protocols.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "pharmacology", "pgx_guidelines_protocols.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["Engine_81_1", "Engine_81_2", "Engine_81_3", "Engine_81_4", "Engine_81_5", "Engine_81_6", "Engine_81_7", "Engine_81_8", "Engine_81_9", "Engine_81_10"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
