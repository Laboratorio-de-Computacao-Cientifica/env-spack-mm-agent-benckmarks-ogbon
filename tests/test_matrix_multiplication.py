"""Testes do backend CPU e do registro de resultado da multiplicacao."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from benchmark.cpu_backend import multiply_cpu, run_cpu  # noqa: E402
from benchmark.gpu_backend import check_gpu_backend  # noqa: E402


class TestCpuBackend(unittest.TestCase):
    def test_multiply_correctness(self):
        a = np.array([[1, 2], [3, 4]], dtype=np.float32)
        b = np.array([[5, 6], [7, 8]], dtype=np.float32)
        c = multiply_cpu(a, b)
        expected = np.array([[19, 22], [43, 50]], dtype=np.float32)
        self.assertTrue(np.allclose(c, expected))

    def test_run_cpu_metrics(self):
        a, b = np.random.default_rng(0).random((32, 32)), np.random.default_rng(1).random((32, 32))
        res = run_cpu(a, b, "float64", 32)
        self.assertGreater(res.elapsed_seconds, 0)
        self.assertEqual(res.backend, "cpu")
        self.assertAlmostEqual(res.flops, 2 * 32 ** 3)
        self.assertGreater(res.gflops, 0)

    def test_gpu_backend_availability_shape(self):
        avail = check_gpu_backend()
        self.assertIsInstance(avail.available, bool)
        self.assertTrue(avail.backend)


if __name__ == "__main__":
    unittest.main()
