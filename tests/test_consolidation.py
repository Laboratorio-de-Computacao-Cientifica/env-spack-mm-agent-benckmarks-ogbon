"""Testes da consolidacao de resultados (idempotencia e validacao)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from analysis import consolidate  # noqa: E402


def _write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh)


def _record(profile, dim, time_s, status="ok", warmup=False, run_id=None):
    return {
        "experiment_id": f"{profile}-N{dim}-float32",
        "run_id": run_id or f"r-{profile}-{dim}-{time_s}",
        "cluster": "ogbon", "node": "c255", "job_id": "1",
        "timestamp": "2026-12-21T00:00:00+0000",
        "profile": profile, "dimension": dim, "dtype": "float32",
        "seed": 42, "cpus": 8, "gpus": 0 if profile == "cpu" else 1,
        "time_multiplication_seconds": time_s,
        "time_total_seconds": time_s + 0.1,
        "status": status, "repetition": 0, "warmup": warmup,
    }


class TestConsolidation(unittest.TestCase):
    def test_consolidates_valid_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = os.path.join(tmp, "raw")
            out = os.path.join(tmp, "cons")
            _write(os.path.join(raw, "cpu", "a.json"), _record("cpu", 512, 0.10))
            _write(os.path.join(raw, "cpu", "b.json"), _record("cpu", 512, 0.12))
            _write(os.path.join(raw, "cpu", "w.json"), _record("cpu", 512, 0.50, warmup=True))
            _write(os.path.join(raw, "cpu", "bad.json"), _record("cpu", 512, 0.0, status="error"))
            meta = consolidate.consolidate(raw, out)
            self.assertEqual(meta["valid_executions"], 2)
            self.assertEqual(meta["invalid_executions"], 1)
            self.assertTrue(os.path.exists(os.path.join(out, "consolidated_results.csv")))
            with open(os.path.join(out, "consolidated_results.json"), encoding="utf-8") as fh:
                rows = json.load(fh)
            self.assertEqual(len(rows), 2)
            # warmup nao entra
            self.assertFalse(any(r.get("warmup") for r in rows))

    def test_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = os.path.join(tmp, "raw")
            out = os.path.join(tmp, "cons")
            _write(os.path.join(raw, "cpu", "a.json"), _record("cpu", 256, 0.05))
            m1 = consolidate.consolidate(raw, out)
            with open(os.path.join(out, "consolidated_results.json"), encoding="utf-8") as fh:
                first = json.load(fh)
            m2 = consolidate.consolidate(raw, out)
            with open(os.path.join(out, "consolidated_results.json"), encoding="utf-8") as fh:
                second = json.load(fh)
            self.assertEqual(m1["valid_executions"], m2["valid_executions"])
            self.assertEqual(len(first), len(second))

    def test_deduplicates_by_run_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = os.path.join(tmp, "raw")
            out = os.path.join(tmp, "cons")
            _write(os.path.join(raw, "cpu", "a.json"), _record("cpu", 256, 0.05, run_id="same"))
            _write(os.path.join(raw, "cpu", "b.json"), _record("cpu", 256, 0.06, run_id="same"))
            meta = consolidate.consolidate(raw, out)
            self.assertEqual(meta["valid_executions"], 1)

    def test_speedup_computed(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = os.path.join(tmp, "raw")
            out = os.path.join(tmp, "cons")
            _write(os.path.join(raw, "cpu", "a.json"), _record("cpu", 512, 1.0))
            _write(os.path.join(raw, "gpu-1", "b.json"), _record("gpu-1", 512, 0.25))
            consolidate.consolidate(raw, out)
            with open(os.path.join(out, "consolidated_performance.csv"), encoding="utf-8") as fh:
                import csv
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 1)
            self.assertAlmostEqual(float(rows[0]["speedup_vs_cpu"]), 4.0)


if __name__ == "__main__":
    unittest.main()
