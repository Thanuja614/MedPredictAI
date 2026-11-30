"""Unit tests verifying module loading and exported symbols for backend/app/clinical/protocols/cardio_arrhythmia_schemas.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "clinical", "protocols", "cardio_arrhythmia_schemas.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["Tier_13_1", "Schema_13_1", "Tier_13_2", "Schema_13_2", "Tier_13_3", "Schema_13_3", "Tier_13_4", "Schema_13_4", "Tier_13_5", "Schema_13_5"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
