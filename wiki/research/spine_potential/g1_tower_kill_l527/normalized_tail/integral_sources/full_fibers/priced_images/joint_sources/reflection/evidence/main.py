"""Check the declared finite reflection, price, shadow and correction cases.

Domain: matching orders 1..16,24,32,40; six boundary cuts; ten free-width
kernels and one multiplier-only kernel; Gaussian/trace cuts 24,25,36,48,60;
four digit-bank cuts and the stated cyclic/multiplier controls.
Arithmetic: exact integers, fractions and python-flint matrices/polynomials.
Run from the repository root with uv run --no-sync python and this path.
Expected runtime: several minutes, peak memory below 4 GiB. No quick mode.
The full command and limitations are on the evidence index. Finite checks
do not prove the cofinal price bound or an arbitrary-H1 transfer.
"""

from tools import evidence_parser
from util import (
    boundaries,
    controls,
    endpoints,
    free_coefficients,
    images,
    multiplier_kernel,
    shadows,
    structured,
)
from util.checks import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for module in (
        endpoints,
        images,
        boundaries,
        controls,
        free_coefficients,
        multiplier_kernel,
        structured,
        shadows,
    ):
        print('Checking ' + module.__name__, flush=True)
        module.replay()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
