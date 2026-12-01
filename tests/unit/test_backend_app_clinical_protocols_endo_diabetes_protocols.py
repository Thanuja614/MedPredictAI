"""Unit tests verifying module loading and exported symbols for backend/app/clinical/protocols/endo_diabetes_protocols.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "protocols", "endo_diabetes_protocols.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["Engine_27_1", "Engine_27_2", "Engine_27_3", "Engine_27_4", "Engine_27_5", "Engine_27_6", "Engine_27_7", "Engine_27_8", "Engine_27_9", "Engine_27_10"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
