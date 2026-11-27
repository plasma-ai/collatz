"""Check rare crossing guards, complete slope exclusions and actual minima on four large packets.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5828_reserve_crossing_packets/evidence/main.py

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


def small_slope(y, budget, target):
    """Return a word of slope <= target, or a complete exclusion."""
    seen = {}
    calls = 0

    def visit(y, k, b, word):
        nonlocal calls
        calls += 1
        a = budget - k
        if 2**b * target.denominator <= 3**a * target.numerator:
            return word
        if 2 ** (b + k) * target.denominator > 3**budget * target.numerator:
            return None
        y %= 3**k
        key = (y, k)
        if key in seen and seen[key] <= b:
            return None
        seen[key] = b
        choices = []
        if k and y % 3 == 0:
            choices.append((4 * y // 3, k - 1, b + 2, 'U'))
        if k and y % 3 == 2:
            choices.append(((2 * y - 1) // 3, k - 1, b + 1, 'V'))
        choices.append((4 * y + 2, k, b + 2, 'P'))
        for z, kk, bb, letter in choices:
            answer = visit(z, kk, bb, word + letter)
            if answer is not None:
                return answer
        return None

    word = visit(y, budget, 0, '')
    return (word, calls)


def exponent_lift(unit, start_unit, precision):
    """Solve start_unit*8^j=unit mod3^precision, using its exact subgroup."""
    if not precision >= 2:
        raise ValueError('Failed exact guard')
    ratio = unit * pow(start_unit, -1, 3**precision) % 3**precision
    if ratio % 9 not in (1, 8):
        return None
    j = 0 if ratio % 9 == 1 else 1
    period = 2
    for ell in range(3, precision + 1):
        matches = [
            j + t * period
            for t in range(3)
            if pow(8, j + t * period, 3**ell) == ratio % 3**ell
        ]
        if not len(matches) == 1:
            raise ValueError('Failed exact guard')
        j = matches[0]
        period *= 3
    if not pow(8, j, 3**precision) == ratio:
        raise ValueError('Failed exact guard')
    return (j, period)


def affine_tree(y, k, target):
    calls = 0

    def visit(y, k, alpha, word):
        nonlocal calls
        calls += 1
        if alpha <= target:
            return word
        if alpha * Fraction(2, 3) ** k > target:
            return None
        choices = [(4 * y + 2, k, 4, 'P')]
        if k and y % 3 == 0:
            choices.append((4 * y // 3, k - 1, Fraction(4, 3), 'U'))
        if k and y % 3 == 2:
            choices.append(((2 * y - 1) // 3, k - 1, Fraction(2, 3), 'V'))
        for z, kk, mult, letter in choices:
            result = visit(z, kk, alpha * mult, word + letter)
            if result is not None:
                return result
        return None

    answer = visit(y, k, Fraction(1), '')
    return (answer, calls)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    specs = [
        (12, 816, 1458, 5, 'PVPPUVVV', 8, 16384, -1251, 19683, 7380, 40, 346),
        (
            60,
            147,
            13122,
            11,
            'PVVPUPVUUVUVVU',
            10,
            131072,
            34821,
            177147,
            84420,
            59,
            53678,
        ),
    ]
    for q, r0, period, h, head, e, aa, bb, den, residue, v, unit_residue in specs:
        t = (h - 1) // 2
        b = sum(1 if letter == 'V' else 2 for letter in head)
        z = Fraction(-3)
        for letter in head:
            z = shadow_inverse(z, letter)
        check.check(
            f'head image {q}',
            z == -v - 1 and sum(letter != 'P' for letter in head) == h,
        )
        check.check(
            f'exponent guard {q}',
            (q // 3) * pow(8, r0 - t, 3**e) % (3**e) == unit_residue,
        )
        check.check(f'exponent period {q}', pow(8, period, 3**e) == 1)
        check.check(
            f'actual extra V guard {q}', (2**b * unit_residue - v) % (3**e) == 0
        )
        mu = Fraction(aa, den)
        excluded, calls = small_slope(residue, e + 1, mu)
        independent, other_calls = affine_tree(residue, e + 1, mu)
        check.check(
            f'complete slope exclusion {q}', excluded is None and independent is None
        )
        check.check(
            f'exclusion coverage {q}', calls == other_calls == (34 if q == 12 else 69)
        )
        bound = Fraction(aa + 1) * Fraction(3**e, 2 ** (e + 1)) + bb + den - (aa + 1)
        for r in (r0, r0 + period):
            n = q * 8**r - 3
            x = n
            for _ in range(2 * r):
                x = step(x)
            require(x == q * 9**r - 3, 'Actual packet identity')
            z = endpoint(x, 'UV' * (r - t))
            m = endpoint(z, head + 'V' * e)
            require((aa * n + bb) % den == 0, 'Endpoint divisibility')
            check.check(
                f'actual formula {q},{r}', m == (aa * n + bb) // den and 0 <= m < n
            )
            reverse = m
            for _ in range(2 * (r - t) + len(head) + e):
                reverse = step(reverse)
            check.check(f'common future {q},{r}', reverse == x)
            check.check(
                f'endpoint comparison hypotheses {q},{r}',
                n % (3 ** (e + 1)) == residue and n > bound,
            )
            check.check(f'full saturation {q},{r}', endpoint(x, 'UV' * r) == n)
            saturated = minimum(n, e + 1)
            full = minimum(z, h + e)
            one_more = minimum(endpoint(z, 'UV'), h + e - 2)
            check.check(
                f'complete finite minima {q},{r}',
                full == m < saturated == n and m < one_more,
            )
    comparisons = 0
    for k in range(1, 7):
        for residue in range(3**k):
            for target in (Fraction(2, 3), Fraction(3, 4), Fraction(8, 9)):
                a, _ = affine_tree(residue, k, target)
                b, _ = small_slope(residue, k, target)
                check.check(
                    f'independent slope query {k},{residue},{target}',
                    (a is None) == (b is None),
                )
                comparisons += 1
    check.check('small residue coverage', comparisons == 3276)
    check.check('positive slope control', affine_tree(6, 2, Fraction(8, 9))[0] == 'UV')
    check.check(
        'literal native control separation',
        (
            native_minimum(20, 3, -1),
            native_minimum(17, 3, -1),
            native_minimum(20, 5, 1),
            native_minimum(17, 5, 1),
        )
        == (5, 17, 13, 17),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
