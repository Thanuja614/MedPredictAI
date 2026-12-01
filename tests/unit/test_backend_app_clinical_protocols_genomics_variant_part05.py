"""Unit tests verifying module loading and exported symbols for backend/app/clinical/protocols/genomics_variant_part05.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "protocols", "genomics_variant_part05.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["SeverityGrade_125_5_1", "InputData_125_5_1", "ProtocolEngine_125_5_1", "SeverityGrade_125_5_2", "InputData_125_5_2", "ProtocolEngine_125_5_2", "SeverityGrade_125_5_3", "InputData_125_5_3", "ProtocolEngine_125_5_3", "SeverityGrade_125_5_4"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
