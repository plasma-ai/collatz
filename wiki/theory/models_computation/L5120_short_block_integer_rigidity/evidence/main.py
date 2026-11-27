"""Run the exact short-block classification and its shared transfer controls.

From the repository root, run this file with uv run --no-sync python.
The shared entry point uses exact arithmetic and embedded inputs, runs in
a few seconds, and raises or exits nonzero on every failed obligation.
Its broader controls do not enlarge the scope of L5120.
"""

import runpy
import sys
from pathlib import Path


if __name__ == "__main__":
    shared = (
        Path(__file__).resolve().parents[4]
        / "research/models_computation/integer_geometry_transfers/evidence/main.py"
    )
    sys.path.insert(0, str(shared.parent))
    runpy.run_path(str(shared), run_name="__main__")
