"""Replay general reset transfer, cycle-head families, delayed stems and controls.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5825_cycle_shadow_capture/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from fractions import Fraction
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


def certificate(q, r, f, g, pairs, expected, original=None):
    n = q * 8**r - 3
    x = n
    for _ in range(2 * r):
        x = step(x)
    require(x == q * 9**r - 3, 'Packet identity')
    z = Fraction(-3)
    for letter in f:
        require(branch(x) == letter, 'Forward cylinder guard')
        x = step(x)
        z = forward(z, letter)
    merge = x
    for letter in g:
        z = shadow_inverse(z, letter)
    require(z == -3, 'Cycle head did not return shadow to -3')
    m = endpoint(x, g + 'UV' * pairs)
    require(
        m == expected and 0 <= m < (n if original is None else original),
        'Original threshold',
    )
    for _ in range(len(g) + 2 * pairs):
        m = step(m)
    return m == merge


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    for t in range(65):
        n = 90 + 144 * t
        beta = valuation_three(n)
        expected = Fraction(n) * Fraction(2, 3) ** beta / 8 - 1
        check.check(
            f'general zero-reference reset {n}',
            reset_replay(n, 0, 'pp', 'VU', beta, expected, n),
        )
    for j in range(4):
        q = 60 * 9**j
        beta = valuation_three(q)
        for r in (20 - j, 52 - j):
            n = q * 8**r - 3
            x = n
            for _ in range(2 * r):
                x = step(x)
            require(x == q * 9**r - 3, 'Reset packet identity')
            expected = (q // 3**beta) * 2 ** (2 * r + beta - 1) - 1
            check.check(
                f'general packet reset {q},{r}',
                reset_replay(x, -3, 'opoupu', 'PVPVU', 2 * r + beta, expected, n),
            )
    for r in (4, 36, 292, 3204):
        check.check(
            f'first cycle family {r}',
            certificate(60, r, 'opoupp', 'VPPVU', r, 15 * 8**r - 3),
        )
    for r in (1, 9, 73, 801):
        check.check(
            f'second cycle family {r}',
            certificate(12, r, 'opooop', 'UVVP', r + 1, 8 ** (r + 1) - 3),
        )
    for r in (128, 256, 384, 1024, 2048, 4096):
        check.check(
            f'third cycle family {r}',
            certificate(12, r, 'opooupop', 'UUUUU', r, 3 * 8**r - 3),
        )
    q = 199740
    for r in (4, 292, 580, 1156):
        R = q * 8**r
        require(
            R % 243 == 210 and (64 * R - 237) % 81 == 0, 'Delayed stem integer guard'
        )
        original = (64 * R - 237) // 81
        x = original
        for letter in 'oouu':
            require(branch(x) == letter, 'Delayed forward guard')
            x = step(x)
        check.check(
            f'delayed stem {r}', x == R - 3 and original % 8 == 3 and original % 3 != 0
        )
        check.check(
            f'delayed capture {r}',
            certificate(q, r, 'opoupp', 'VPPVU', r, R // 4 - 3, original),
        )
    check.check('literal plus identity', endpoint(6, 'UV') == 5)
    check.check(
        'native minus basins',
        (native_minimum(20, 3, -1), native_minimum(17, 3, -1)) == (5, 17),
    )
    check.check(
        'native five basins',
        (native_minimum(20, 5, 1), native_minimum(17, 5, 1)) == (13, 17),
    )
    return check.finish()


def valuation_three(n):
    require(n > 0, 'Positive discrepancy required')
    count = 0
    while n % 3 == 0:
        n //= 3
        count += 1
    return count


def reset_replay(start, shadow, f, g, reserve, expected, original):
    y, z = start, Fraction(shadow)
    for letter in f:
        require(branch(y) == letter, 'Reset forward guard')
        y = step(y)
        z = forward(z, letter)
    for letter in g:
        z = shadow_inverse(z, letter)
    require(z == -1, 'Reset shadow endpoint')
    k = (
        reserve
        + sum(letter != 'p' for letter in f)
        - sum(letter != 'P' for letter in g)
    )
    require(k >= 0, 'Reset reserve')
    m = endpoint(y, g + 'V' * k)
    require(m == expected and 0 <= m < original, 'Reset endpoint and original')
    for _ in range(len(g) + k):
        m = step(m)
    return m == y


if __name__ == '__main__':
    raise SystemExit(main())
