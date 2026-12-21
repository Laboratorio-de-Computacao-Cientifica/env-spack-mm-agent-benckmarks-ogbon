"""Testes do gerador de matrizes."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from benchmark.matrix_generator import generate_matrix, generate_pair  # noqa: E402


class TestMatrixGenerator(unittest.TestCase):
    def test_shape_and_dtype_float32(self):
        m, spec = generate_matrix(16, "float32", seed=1)
        self.assertEqual(m.shape, (16, 16))
        self.assertEqual(m.dtype, np.float32)
        self.assertEqual(spec.dimension, 16)
        self.assertEqual(spec.elements, 256)

    def test_reproducible_with_same_seed(self):
        a, _ = generate_matrix(8, "float32", seed=7)
        b, _ = generate_matrix(8, "float32", seed=7)
        self.assertTrue(np.array_equal(a, b))

    def test_different_seed_differs(self):
        a, _ = generate_matrix(8, "float32", seed=7)
        b, _ = generate_matrix(8, "float32", seed=8)
        self.assertFalse(np.array_equal(a, b))

    def test_pair_metadata(self):
        a, b, meta = generate_pair(8, "float64", seed=3)
        self.assertEqual(a.shape, (8, 8))
        self.assertEqual(b.shape, (8, 8))
        self.assertEqual(meta["dtype"], "float64")
        self.assertEqual(meta["dimension"], 8)
        self.assertGreater(meta["estimated_memory_mb"], 0)

    def test_unsupported_method_raises(self):
        with self.assertRaises(ValueError):
            generate_matrix(4, "float32", method="invalido")


if __name__ == "__main__":
    unittest.main()
