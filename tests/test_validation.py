"""Testes da validacao numerica."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from benchmark import validation  # noqa: E402


class TestValidation(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(0)
        self.a = rng.random((16, 16), dtype=np.float64)
        self.b = rng.random((16, 16), dtype=np.float64)
        self.c = self.a @ self.b

    def test_full_validation_ok(self):
        res = validation.validate_full(self.c, self.a, self.b, tolerance=1e-9)
        self.assertTrue(res.validated)
        self.assertEqual(res.status, "ok")
        self.assertEqual(res.method, "full_numpy")

    def test_full_validation_detects_error(self):
        bad = self.c + 1.0
        res = validation.validate_full(bad, self.a, self.b, tolerance=1e-9)
        self.assertFalse(res.validated)
        self.assertEqual(res.status, "failed")

    def test_sampled_validation_ok(self):
        res = validation.validate_sampled(self.c, self.a, self.b, tolerance=1e-9, rows=4, cols=4)
        self.assertTrue(res.validated)
        self.assertIn("sampled", res.method)

    def test_sampled_detects_error(self):
        bad = self.c.copy()
        bad[0, 0] += 100.0
        res = validation.validate_sampled(bad, self.a, self.b, tolerance=1e-9, rows=16, cols=16)
        self.assertFalse(res.validated)


if __name__ == "__main__":
    unittest.main()
