"""Testes de estatisticas e metricas de desempenho."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from analysis import statistics as st  # noqa: E402


class TestStatistics(unittest.TestCase):
    def test_flops(self):
        self.assertEqual(st.flops(2), 16.0)

    def test_gflops(self):
        self.assertAlmostEqual(st.gflops(2e9, 1.0), 2.0)
        self.assertEqual(st.gflops(2e9, 0), 0.0)

    def test_speedup(self):
        self.assertAlmostEqual(st.speedup(10.0, 2.0), 5.0)
        self.assertIsNone(st.speedup(10.0, 0))

    def test_parallel_efficiency(self):
        self.assertAlmostEqual(st.parallel_efficiency(8.0, 2), 4.0)
        self.assertIsNone(st.parallel_efficiency(None, 2))
        self.assertIsNone(st.parallel_efficiency(8.0, 0))

    def test_summarize(self):
        s = st.summarize([1.0, 2.0, 3.0])
        self.assertEqual(s["count"], 3)
        self.assertAlmostEqual(s["mean"], 2.0)
        self.assertAlmostEqual(s["median"], 2.0)
        self.assertAlmostEqual(s["min"], 1.0)
        self.assertAlmostEqual(s["max"], 3.0)
        self.assertIsNotNone(s["cv"])

    def test_summarize_empty(self):
        s = st.summarize([])
        self.assertEqual(s["count"], 0)
        self.assertIsNone(s["mean"])


if __name__ == "__main__":
    unittest.main()
