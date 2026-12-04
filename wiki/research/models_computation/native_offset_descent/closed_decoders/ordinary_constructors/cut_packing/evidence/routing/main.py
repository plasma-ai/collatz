"""Exact restricted routing first tests, not ordinary-source coverage.

Run from the repository root with uv run --no-sync python and this path.
Standard-library exact arithmetic, normally under a minute and 1 GiB.
Checks offset98 blocks through length4, four macro slopes, twelve smaller
slopes in the stated windows and peak patterns. No quick mode or caches.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from util import translation_routes, macro_routes, press_low_carrier
from util.checks import CHECK
from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    translation_routes.run()
    macro_routes.main()
    press_low_carrier.main()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
