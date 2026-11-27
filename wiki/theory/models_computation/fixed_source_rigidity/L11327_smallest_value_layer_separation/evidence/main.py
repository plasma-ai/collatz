"""Replay the complete finite evidence supporting L11327.

From the repository root run uv run --no-sync python -O and this path.
Delegates to the shared contact-flag entry point, including the full
one-parameter minimum, source chart and every finite endpoint. Allow
several seconds. This supplies author evidence, not independent review.
"""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[6]
    entry = root / "wiki/research/models_computation/source_arithmetic_tools/rigidity/contact_flags/evidence/main.py"
    return subprocess.run([sys.executable, "-O", "-B", str(entry)], check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
