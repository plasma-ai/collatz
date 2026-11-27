"""Compute every terminal-count input at 393213 and 13 and replay ordinary capture.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5826_two_center_capture_obstruction/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from pathlib import Path
import runpy

from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[2]
        / 'L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
step = _core['step']
branch = _core['branch']
forward = _core['forward']
inverse = _core['inverse']
endpoint = _core['endpoint']
shadow_inverse = _core['shadow_inverse']
smaller = _core['smaller']
minimum = _core['minimum']
terminal_charge = _core['terminal_charge']
smaller_union = _core['smaller_union']
native_minimum = _core['native_minimum']


def excluded(n):
    unit = n + 3
    v = beta = 0
    while unit % 2 == 0:
        unit //= 2
        v += 1
    while unit % 3 == 0:
        unit //= 3
        beta += 1
    original = terminal_charge(n)
    for e in range((n + 3).bit_length() + 1):
        m = 2**e * unit - 1
        if 0 <= m < n and original - terminal_charge(m) == v - e + 2 * beta:
            return False
        for epsilon in (0, 1):
            m = 2**e * 3**epsilon * unit - 3
            if 0 <= m < n and original - terminal_charge(m) == v - e + 2 * (
                beta - epsilon
            ):
                return False
    return True


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    check.check('original terminal count', terminal_charge(393213) == -15)
    check.check('small obstruction count', terminal_charge(13) == -12)
    check.check('all candidates 393213', excluded(393213))
    check.check('all candidates 13', excluded(13))
    tables = [
        {terminal_charge(2**e - 1) - e for e in range(19)},
        {terminal_charge(2**e - 3) - e for e in range(2, 19)},
        {terminal_charge(3 * 2**e - 3) - e for e in range(17)},
    ]
    expected = [
        {0, -1, -5, -7, -15, -17, -22, -24, -32},
        {-1, -3, -5, -7, -8, -16, -17, -22, -24},
        {0, -1, -3, -5, -6, -11, -15, -20, -25},
    ]
    check.check('complete finite table values', tables == expected)
    x = 393213
    for _ in range(10):
        x = step(x)
    check.check('packet exit', x == 708585)
    for letter in 'op':
        require(branch(x) == letter, 'Ordinary repair guard')
        x = step(x)
    check.check(
        'ordinary acceptance', x == 265719 and inverse(x, 'U') == 354292 < 393213
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
