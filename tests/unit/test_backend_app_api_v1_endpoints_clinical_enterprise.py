"""Unit tests verifying module loading and exported symbols for backend/app/api/v1/endpoints/clinical_enterprise.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "app", "api", "v1", "endpoints", "clinical_enterprise.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["ClinicalAssessmentPayload", "evaluate_cardiology_ascvd", "evaluate_cardiology_heart_failure", "evaluate_cardiology_arrhythmia", "evaluate_cardiology_coronary", "evaluate_cardiology_valvular", "evaluate_cardiology_hypertension", "evaluate_cardiology_lipids", "evaluate_cardiology_hemodynamics", "evaluate_nephrology_ckd"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
