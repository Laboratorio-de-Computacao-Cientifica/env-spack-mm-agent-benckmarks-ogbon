"""Testes da camada de descoberta."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from discovery import hardware, software, infrastructure  # noqa: E402


class TestHardwareDiscovery(unittest.TestCase):
    def test_discover_cpu_returns_dict(self):
        info = hardware.discover_cpu()
        self.assertIsInstance(info, dict)
        self.assertIn("logical_cpus", info)
        self.assertGreaterEqual(info["logical_cpus"], 0)

    def test_discover_memory_positive(self):
        mem = hardware.discover_memory()
        if mem is not None:
            self.assertGreater(mem, 0)

    def test_discover_gpus_returns_list(self):
        gpus = hardware.discover_gpus()
        self.assertIsInstance(gpus, list)

    def test_discover_hardware_dataclass(self):
        hw = hardware.discover_hardware()
        self.assertTrue(hw.hostname)
        self.assertIsInstance(hw.to_dict(), dict)


class TestSoftwareDiscovery(unittest.TestCase):
    def test_python_detected(self):
        ver, path, _ = software._python_info()
        self.assertIsNotNone(ver)
        self.assertIsNotNone(path)

    def test_software_dict(self):
        sw = software.discover_software()
        d = sw.to_dict()
        self.assertIn("python_version", d)
        self.assertIn("spark_version", d)


class TestSlurmInfo(unittest.TestCase):
    def test_partitions_parse(self):
        parts = infrastructure._sinfo_partitions()
        self.assertIsInstance(parts, list)
        for p in parts:
            self.assertIn("name", p)
            self.assertIn("gres", p)

    def test_slurm_available_boolean(self):
        self.assertIsInstance(infrastructure._slurm_available(), bool)


if __name__ == "__main__":
    unittest.main()
