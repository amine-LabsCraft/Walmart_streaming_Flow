"""Programs and scripts used by the alerting tests.

The programs of Prometheus are not Python packages: the tests that need them
are skipped, with the reason, when they are neither in the PATH nor in the
folder WALMART_TEST_TOOLS.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import sys
from pathlib import Path
from types import ModuleType

import pytest

MONITORING = Path(__file__).resolve().parents[2] / "airflow" / "monitoring"


def load_script(path: Path) -> ModuleType:
    """Import a script that runs on its own in a container."""
    spec = importlib.util.spec_from_file_location(f"walmart_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # data classes look their module up
    spec.loader.exec_module(module)
    return module


def tool(name: str) -> str:
    path = shutil.which(name, path=os.environ.get("WALMART_TEST_TOOLS") or None)
    if not path:
        pytest.skip(f"{name} absent (voir tests/README.md)", allow_module_level=True)
    return path
