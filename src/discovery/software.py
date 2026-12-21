"""Descoberta de software (versões de Python, Java, Spark, CUDA, compiladores).

Somente leitura. Nao assume que um gerenciador de ambientes exista.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from dataclasses import dataclass, asdict
from typing import Optional


def _run(cmd: list[str], timeout: int = 15) -> str:
    """Executa comando com locale C para parsing estavel."""
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    env["LANG"] = "C"
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
        return ((p.stdout or "") + (p.stderr or "")).strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return ""


def _ver(text: str, pattern: str) -> Optional[str]:
    m = re.search(pattern, text)
    return m.group(1) if m else None


@dataclass
class Software:
    python_version: Optional[str] = None
    python_path: Optional[str] = None
    numpy_version: Optional[str] = None
    java_version: Optional[str] = None
    java_home: Optional[str] = None
    spark_version: Optional[str] = None
    spark_home: Optional[str] = None
    spark_submit: Optional[str] = None
    pyspark_version: Optional[str] = None
    cuda_version: Optional[str] = None
    nvcc_version: Optional[str] = None
    nvidia_driver: Optional[str] = None
    gcc_version: Optional[str] = None
    openmpi_version: Optional[str] = None
    modules_system: Optional[str] = None
    module_list: list[str] = None
    spack: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["module_list"] = self.module_list or []
        return d


def _python_info() -> tuple[Optional[str], Optional[str], Optional[str]]:
    path = shutil.which("python3") or shutil.which("python")
    if not path:
        return None, None, None
    ver = _ver(_run([path, "--version"]), r"(\d+\.\d+\.\d+)")
    numpy_v = _ver(_run([path, "-c", "import numpy; print(numpy.__version__)"]), r"(\d+\.\d+\.\d+)")
    return ver, path, numpy_v


def _java_info() -> tuple[Optional[str], Optional[str]]:
    path = shutil.which("java")
    if not path:
        return None, os.environ.get("JAVA_HOME")
    ver = _ver(_run([path, "-version"]), r'version "([^"]+)"')
    home = os.environ.get("JAVA_HOME")
    if not home:
        home = str(os.path.realpath(path)).rsplit("/bin/", 1)[0] if "/bin/" in os.path.realpath(path) else None
    return ver, home


def _spark_info() -> tuple[Optional[str], Optional[str], Optional[str], Optional[str]]:
    home = os.environ.get("SPARK_HOME")
    submit = shutil.which("spark-submit")
    version = None
    if submit:
        version = _ver(_run([submit, "--version"]), r"version (\d+\.\d+\.\d+)")
    pyspark_v = _ver(
        _run(["python3", "-c", "import pyspark; print(pyspark.__version__)"]),
        r"(\d+\.\d+\.\d+)",
    )
    return version, home, submit, pyspark_v


def _cuda_info() -> tuple[Optional[str], Optional[str], Optional[str]]:
    nvcc = shutil.which("nvcc")
    nvcc_v = None
    if nvcc:
        nvcc_v = _ver(_run([nvcc, "--version"]), r"release (\d+\.\d+)")
    if shutil.which("nvidia-smi") and shutil.which("nvidia-smi"):
        drv = _run(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"])
        driver = drv.splitlines()[0].strip() if drv.strip() else None
    else:
        driver = None
    # versao do runtime CUDA, quando o driver informa
    cuda_v = nvcc_v
    if not cuda_v and driver and shutil.which("nvidia-smi"):
        out = _run(["nvidia-smi"])
        m = re.search(r"CUDA Version:\s*(\d+\.\d+)", out)
        cuda_v = m.group(1) if m else None
    return cuda_v, nvcc_v, driver


def discover_software() -> Software:
    sw = Software()
    sw.python_version, sw.python_path, sw.numpy_version = _python_info()
    sw.java_version, sw.java_home = _java_info()
    sw.spark_version, sw.spark_home, sw.spark_submit, sw.pyspark_version = _spark_info()
    sw.cuda_version, sw.nvcc_version, sw.nvidia_driver = _cuda_info()
    sw.gcc_version = _ver(_run(["gcc", "--version"]), r"(\d+\.\d+\.\d+)")
    sw.openmpi_version = _ver(_run(["mpirun", "--version"]), r"(\d+\.\d+)")
    sw.modules_system = "lmod" if shutil.which("modulecmd") or shutil.which("lmodule") else None
    loaded = os.environ.get("LOADEDMODULES") or ""
    sw.module_list = [m for m in loaded.split(":") if m]
    spack = os.environ.get("SPACK_ROOT") or shutil.which("spack")
    sw.spack = spack
    return sw
