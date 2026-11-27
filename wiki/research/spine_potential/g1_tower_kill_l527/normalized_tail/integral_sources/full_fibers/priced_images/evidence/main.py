"""Replay priced-image witnesses, exact lattices, controls and phase repairs.

Domain: the 16 retained odd lifts, six value images, two literal index
counterexamples, three Thue contact quotients, two support intersections,
three phase products, four truncations, and the stated rational controls.
Arithmetic: exact Python integers/Fraction and python-flint; logarithms
are displays only. See _index.md for the full command and limitations.
"""

from __future__ import annotations

from core import (
    CHECKER,
    coefficient_cover,
    controls,
    counterexamples,
    finite_images,
    witness_checks,
)
from repairs import run_repairs

from tools import evidence_parser


def main() -> int:
    """Run the full finite check, with no cache or quick branch."""
    evidence_parser(__doc__, quick=False).parse_args()
    witness_checks()
    finite_images()
    counterexamples()
    controls()
    coefficient_cover()
    run_repairs()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
