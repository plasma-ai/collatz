"""Replay the stated L8626 domain using the shared exact reset evidence."""

import subprocess
import sys
from pathlib import Path


def main() -> int:
    wiki = Path(__file__).resolve().parents[4]
    driver = wiki / "research/g0_cycles/nonone_returns/seeded_resets/evidence/main.py"
    return subprocess.run(
        [sys.executable, "-O", str(driver), "--select", "classification"], check=False
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
