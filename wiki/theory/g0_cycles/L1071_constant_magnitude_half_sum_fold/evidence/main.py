"""Exact diagnostics for the literal constant-magnitude half-sum fold.

Check the complete 27,990-word parameter family described by the evidence
page, repeated presentations, both unit fixtures and their shorter-return
tests, the constant-height carry proof, local repair failures, and the
actual signed integer controls. Integer/Fraction only;
the proof, not this census, supplies the universal conditional theorem.
Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/main.py
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Preserve every mathematical obligation under optimized Python."""
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def rotations(w: list[int], p: int = 3, b: int = 1) -> tuple[int, list[F]]:
    """Construct and check the exact rational cycle of a literal word."""
    n = a = 0
    for e in w:
        require(e >= 1, 'positive word letter')
        n = p * n + b * 2**a
        a += e
    delta = 2**a - p ** len(w)
    ns = [n]
    for e in w[:-1]:
        require((p * ns[-1] + b * delta) % 2**e == 0, 'exact rotation')
        ns.append((p * ns[-1] + b * delta) // 2**e)
    require(p * ns[-1] + b * delta == 2 ** w[-1] * ns[0], 'word closure')
    return delta, [F(n, delta) for n in ns]


def coordinates(w: list[int]) -> tuple[list[F], list[int], list[F]]:
    """Form normalized half sums without assuming constant magnitude."""
    t, a = len(w) // 2, sum(w) // 2
    require(len(w) % 2 == 0 and sum(w) % 2 == 0, 'even-even totals')
    _, xs = rotations(w)
    ww = w + w
    hs = [sum(ww[k : k + t]) - a for k in range(2 * t)]
    zs = [
        (xs[k] + F(2) ** hs[k] * xs[(k + t) % (2 * t)]) / (1 + F(2) ** hs[k])
        for k in range(2 * t)
    ]
    require(zs[:t] == zs[t:], 'normalized half sum is periodic')
    return xs, hs, zs


def literal(v: list[int], d0: list[int], d1: list[int]) -> list[int]:
    """Build a unit witness from its displayed two-copy carry data."""
    t = len(v)
    require(len(d0) == len(d1) == t + 1, 'carry endpoint counts')
    return [
        e + ds[i + 1] - ds[i] + ((1 - 2 * b) if i == t - 1 else 0)
        for b, ds in enumerate((d0, d1))
        for i, e in enumerate(v)
    ]


def two_valuation(n: int) -> int:
    """Return the exact 2-adic valuation of a nonzero integer."""
    require(n != 0, 'nonzero valuation input')
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd_step(n: int) -> int:
    """Take the positive odd 3x+1 successor."""
    require(n > 0 and n % 2 == 1, 'positive odd local input')
    return (3 * n + 1) // 2 ** two_valuation(3 * n + 1)


def remove_two_three(n: int) -> int:
    """Remove every factor of 2 and 3 from a positive integer."""
    require(n > 0, 'positive normalization input')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def check_shorter_returns(xs: list[F], hs: list[int], zs: list[F]) -> None:
    """Reject every shorter return of the three declared cut-value families."""
    t = len(xs) // 2
    valid = [0, 0, 0]
    for k in range(t):
        h, z = hs[k], zs[k]
        s = 2 ** max(0, -h) * xs[k] + 2 ** max(0, h) * xs[k + t]
        odd_z = z / F(2) ** (two_valuation(z.numerator) - two_valuation(z.denominator))
        candidates = (z, odd_z, F(remove_two_three(s.numerator), s.denominator))
        for family, start in enumerate(candidates):
            if start.numerator % 2 == 0 or start.denominator % 2 == 0:
                continue
            valid[family] += 1
            value = start
            for length in range(1, 2 * t):
                image = 3 * value + 1
                e = two_valuation(image.numerator) - two_valuation(image.denominator)
                require(e >= 1, 'unique positive odd rational itinerary')
                value = image / F(2) ** e
                require(
                    value != start, 'no return with strictly fewer original odd steps'
                )
                if t == 23 and k == 0 and family == 0 and length == t:
                    require(
                        value == F(44225092961, 43295774645),
                        'explicit half-length endpoint',
                    )
    require(valid == [t - 1, t, t], 'all distinct half cuts tested')
    print(f'Unit witness t={t}: {3 * t} cut candidates, no shorter return.')


def main() -> int:
    """Run every declared finite check and propagate failures."""
    evidence_parser(__doc__, quick=False).parse_args()
    count = coprime = 0
    for height in range(1, 7):
        for t in range(1, 6):
            for middle in product((-height, height), repeat=t - 1):
                hs = (height, *middle, -height)
                for choices in product(range(1, 4), repeat=t):
                    vs = [
                        c + (height if hs[k] != hs[k + 1] else 0)
                        for k, c in enumerate(choices)
                    ]
                    p = [v + (hs[k] - hs[k + 1]) // 2 for k, v in enumerate(vs)]
                    q = [v - (hs[k] - hs[k + 1]) // 2 for k, v in enumerate(vs)]
                    w = p + q
                    xs, actual_hs, zs = coordinates(w)
                    d, target = rotations(vs)
                    require(actual_hs[:t] == list(hs[:-1]), 'prescribed half profile')
                    require(zs[:t] == target, 'literal target at every phase')
                    require(sum(vs) * 2 == sum(w), 'halved exponent total')
                    for k, v in enumerate(vs):
                        require(2**v * zs[(k + 1) % t] == 3 * zs[k] + 1, 'target step')
                        require(
                            d % zs[k].denominator == 0, 'target denominator divides D'
                        )
                    if height == 3:
                        m = 2 ** sum(vs) + 3**t
                        delta = d * m
                        require((xs[0] * delta).denominator == 1, 'source numerator')
                        require(
                            int(xs[0] * delta) % m != 0, 'height-three M-part fails'
                        )
                    count += 1
                    coprime += gcd(2**height + 1, d) == 1
    require((count, coprime) == (27990, 25289), 'complete parameter coverage')
    print('parameter words:', count, 'coprime:', coprime)

    w = [1, 1, 1, 1, 7, 1, 1, 1, 1, 1]
    xs, hs, zs = coordinates(w)
    require(hs == [3] * 5 + [-3] * 5, 'positive example profile')
    require(min(xs) == F(58025, 6487) > 1, 'positive example minimum')
    require(zs[0] == F(211, 13), 'positive example target')
    require(rotations([1, 1, 1, 1, 4])[1] == zs[:5], 'positive example literal word')
    for copies in (2, 3, 4, 5):
        _, repeated_h, repeated_z = coordinates(w * copies)
        if copies % 2 == 0:
            require(all(h == 0 for h in repeated_h), 'even repetition forces H=0')
        else:
            require(
                repeated_h == hs * copies, 'odd repetition preserves half discrepancy'
            )
            require(
                all(z == zs[k % 5] for k, z in enumerate(repeated_z)),
                'target period halves primitive source period, not just displayed length',
            )

    cases = [
        (
            [1, 2, 2, 1, 2, 2, 1, 2, 2],
            [0, 2, 1, 0, 1, 0, 0, 0, 1, 0],
            [0, 2, 1, 2, 2, 1, 0, 0, 0, 0],
            2,
            F(6),
        ),
        (
            [1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2],
            [0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0],
            [0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0],
            1,
            F(10, 3),
        ),
    ]
    for v, d0, d1, k, expected in cases:
        w = literal(v, d0, d1)
        xs, hs, zs = coordinates(w)
        ratio = 2 ** w[k] * (1 + F(2) ** hs[k + 1]) / (1 + F(2) ** hs[k])
        require(ratio == expected, 'exact non-dyadic transition factor')
        require(ratio * zs[k + 1] == 3 * zs[k] + 1, 'changed-height equation')
        require(abs(hs[k]) != abs(hs[k + 1]), 'magnitude really changes')
        require(min(xs) > 1, 'unit witness is positive')
        check_shorter_returns(xs, hs, zs)
        if len(v) == 23:
            reduced = []
            for j, h in enumerate(hs):
                s = 2 ** max(0, -h) * xs[j] + 2 ** max(0, h) * xs[(j + 23) % 46]
                reduced.append(F(remove_two_three(s.numerator), s.denominator))
            d = 43295774645
            require(reduced[:23] == reduced[23:], 'unit-normalized list is periodic')
            require(
                reduced[2:4] == [F(1223714346889, d), F(5614953997613, d)],
                'unit-normalization witness values',
            )
            require(
                (3 * reduced[2] + 1) / reduced[3]
                == F(3714438815312, 5614953997613)
                < 1,
                'unit normalization is not a literal positive exponent step',
            )
    for h in range(-12, 13):
        for hh in range(-12, 13):
            ratio = (1 + F(2) ** hh) / (1 + F(2) ** h)
            n, d = ratio.numerator, ratio.denominator
            is_power = n & (n - 1) == 0 and d & (d - 1) == 0
            require(is_power == (abs(h) == abs(hh)), 'odd-part classification')

    carry = [(1, 2, -1), (-1, 1, -5), (-5, 1, -11), (-11, 3, -5)]
    for r, e, rr in carry:
        require(two_valuation(3 * r - 7) == e, 'forced constant-height valuation')
        require((3 * r - 7) // 2**e == rr, 'forced constant-height transition')
        require(e <= 3, 'opposite-height switch would require nonpositive letter')

    pairs = [
        (329, 41, 3),
        (247, 31, 3),
        (371, 47, 3),
        (557, 71, 3),
        (209, 107, 1),
        (157, 161, 0),
        (59, 121, -1),
    ]
    reduced = []
    for k, (x, y, h) in enumerate(pairs):
        n = 2 ** max(0, -h) * x + 2 ** max(0, h) * y
        reduced.append(remove_two_three(n))
        if k + 1 < len(pairs):
            xx, yy, hh = pairs[k + 1]
            require((odd_step(x), odd_step(y)) == (xx, yy), 'actual local pair step')
            require(
                hh == h + two_valuation(3 * y + 1) - two_valuation(3 * x + 1),
                'actual local height transport',
            )
    require(reduced == [73, 55, 83, 125, 47, 53, 239], 'normalized integer outputs')
    require(
        all(odd_step(reduced[k]) == reduced[k + 1] for k in range(4)),
        'repair initially agrees for four transitions',
    )
    require(odd_step(47) == 71 != 53, 'repair fails at changing-height transition')
    require(
        (9 * 73 + 1) // 2 == 329 and (9 * 73 - 1) // 16 == 41,
        'literal unit inverse coordinates',
    )
    require(
        (9 * 73 + 1) % 4 == 2 and (9 * 73 - 1) % 32 == 16,
        'exact odd inverse congruences',
    )

    controls = [
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for p, b, w, start in controls:
        _, xs = rotations(w, p, b)
        require(
            xs[0] == start and all(x.denominator == 1 for x in xs),
            'actual signed or multiplier control',
        )
        require(
            len(w) % 2 != 0 or sum(w) % 2 != 0, 'primitive control outside even-even'
        )
        for copies in (2, 4):
            ww = w * copies
            t, a = len(ww) // 2, sum(ww) // 2
            doubled = ww + ww
            require(
                all(sum(doubled[k : k + t]) == a for k in range(len(ww))),
                'repeated controls have H=0',
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
