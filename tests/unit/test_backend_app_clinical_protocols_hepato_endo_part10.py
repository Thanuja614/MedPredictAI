"""Unit tests verifying module loading and exported symbols for backend/app/clinical/protocols/hepato_endo_part10.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "protocols", "hepato_endo_part10.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["SeverityGrade_113_10_1", "InputData_113_10_1", "ProtocolEngine_113_10_1", "SeverityGrade_113_10_2", "InputData_113_10_2", "ProtocolEngine_113_10_2", "SeverityGrade_113_10_3", "InputData_113_10_3", "ProtocolEngine_113_10_3", "SeverityGrade_113_10_4"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
