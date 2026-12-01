"""Unit tests verifying module loading and exported symbols for backend/app/clinical/pharmacology/anticoag_reversal_protocols.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "pharmacology", "anticoag_reversal_protocols.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["Engine_79_1", "Engine_79_2", "Engine_79_3", "Engine_79_4", "Engine_79_5", "Engine_79_6", "Engine_79_7", "Engine_79_8", "Engine_79_9", "Engine_79_10"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
