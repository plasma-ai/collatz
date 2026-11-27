"""Replay retained native signed controls and the S2/V7 calibration."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
from main import calibrations
from util.order_witnesses import CHECK, controls

from tools import Checker


def main() -> int:
    check = Checker(quiet=True)
    calibrations(check)
    controls()
    check.check("native signed-map controls", CHECK.finish() == 0)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
