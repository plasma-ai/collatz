"""Exact finite evidence for the shift-crossing reconstruction analysis.

Reconstruct four (306,485) words from L1057's valuation list and literal
swap recipes. Check irrational crossing signs and norm floors without
floating point, the four-point certificate, the positive affine return,
and local Pell/valuation/map-preservation tests, including the complete
bounded wider-three window. Runtime is a few seconds.
The general theorems and infinite Pell family are proved in the prose.
From repository root:
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence/main.py
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from wider_three import check_wider

from tools import Checker, evidence_parser

checker = Checker(quiet=True)
ROOT = Path(__file__).resolve().parents[6]


def require(ok: bool, label: str) -> None:
    """Keep every mathematical obligation active under optimized Python."""
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def numerator(w: list[int]) -> int:
    """Compute the numerator of a positive odd-step exponent word."""
    n = a = 0
    for e in w:
        n = 3 * n + 2**a
        a += e
    return n


def rotations(w: list[int]) -> tuple[int, list[int]]:
    """Construct exact cycle numerators and check their affine recurrence."""
    delta = 2 ** sum(w) - 3 ** len(w)
    ns = [numerator(w)]
    for e in w[:-1]:
        require((3 * ns[-1] + delta) % 2**e == 0, 'exact rational rotation')
        ns.append((3 * ns[-1] + delta) // 2**e)
    require(3 * ns[-1] + delta == ns[0] * 2 ** w[-1], 'full closure')
    return delta, ns


def odd_step(x: int) -> tuple[int, int]:
    """Return the positive odd successor and its exact valuation."""
    y = 3 * x + 1
    e = 0
    while y % 2 == 0:
        y //= 2
        e += 1
    return y, e


def fixtures() -> None:
    """Verify the exact coprime fixtures and selected residual."""
    path = (
        ROOT
        / 'wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
    )
    base = json.loads(path.read_text())
    cases = [
        ([], 16, 27, 117878333098),
        ([(195, 264)], 16, 27, 290892363352),
        ([(155, 147)], 16, 27, 14528258549),
        ([(155, 147), (149, 145), (185, 135)], 9, 35, 446422194830025),
    ]
    for pairs, phase, twice_h, expected_floor in cases:
        w = base[:]
        for i, j in pairs:
            w[i], w[j] = w[j], w[i]
        require(len(w) == 306 and sum(w) == 485 and min(w) >= 1, 'fixture domain')
        k, a, t = len(w), sum(w), len(w) // 2
        delta, ns = rotations(w)
        require(delta > 0, 'positive conductor')
        xs = [F(n, delta) for n in ns]
        ww = w + w
        ds = [2 * sum(ww[j : j + t]) - a for j in range(k)]
        norms = [xs[j] ** 2 - F(2) ** ds[j] * xs[(j + t) % k] ** 2 for j in range(k)]
        require(all(z != 0 for z in norms), 'irrational comparisons never zero')
        cross = [j for j in range(k) if norms[j] > 0 > norms[(j + 1) % k]]
        require(
            cross == [phase] and ds[phase] == twice_h, 'exact unique quadratic crossing'
        )
        j, d = phase, ds[phase]
        x, y = xs[j], xs[(j + t) % k]
        require(
            (3 * x + 1) ** 2 < F(2) ** d * (3 * y + 1) ** 2,
            'strict quadratic crossing bound',
        )
        wr = ww[j : j + k]
        p, q = numerator(wr[:t]), numerator(wr[t:])
        require(
            norms[j] == (F(2) ** d * q * q - p * p) / delta,
            'full-conductor norm identity',
        )
        require(norms[j].__floor__() == expected_floor, 'exact norm floor')
        for offset, expected_sign in (((a + 1) // 2, 1), ((a - 1) // 2, -1)):
            rounded = [
                xs[z] - F(2) ** (sum(ww[z : z + t]) - offset) * xs[(z + t) % k]
                for z in range(k)
            ]
            require(
                all(expected_sign * r > 0 for r in rounded),
                'rounded half comparison silent',
            )
        if len(pairs) == 3:
            n = ns[137] + ns[241] - ns[139] - 2 * ns[94]
            require(
                n % 2 == 1 and 0 < 3 * n < delta,
                'four-point full-conductor certificate',
            )
            phases, betas, signs = [137, 241, 139, 94], [0, 0, 0, 1], [1, 1, -1, -1]
            g = min(w[z] + b for z, b in zip(phases, betas, strict=True))
            after = sum(
                s * 2 ** (b + w[z] - g) * ns[(z + 1) % k]
                for z, b, s in zip(phases, betas, signs, strict=True)
            )
            require(
                2**g * after == 3 * n - delta and after < 0,
                'literal transported four-point crossing',
            )
            check_wider(w, delta, ns, require)
    print(
        'Four exact coprime fixtures, their quadratic crossings, and the four-point certificate checked.'
    )


def local_repairs() -> None:
    """Check literal affine returns and the local Pell reduction failure."""
    qword = [1, 3, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3]
    y = 83
    for e in qword:
        y, actual = odd_step(y)
        require(actual == e, 'affine-return literal valuation')
    require(y == 167 == 2 * 83 + 1 and sum(qword) == 26, 'positive unit affine return')
    d = 2**27 - 3**17
    require(
        d == 5077565 and numerator(qword) - 2**26 == 83 * d,
        'positive remaining conductor',
    )
    x, y = 27, 19
    for _ in range(8):
        require(x > 0 and y > 0 and x % 2 == y % 2 == 1, 'positive odd Pell pair')
        require(x * x - 2 * y * y == 7, 'fixed positive norm')
        require(
            (3 * x + 1) ** 2 < 2 * (3 * y + 1) ** 2, 'strict local integer crossing'
        )
        x, y = 3 * x + 4 * y, 2 * x + 3 * y
    require(
        odd_step(27) == (41, 1) and odd_step(19) == (29, 1), 'first crossing valuations'
    )
    require(41**2 - 2 * 29**2 == -1, 'next norm negative')
    require(
        (3 * 27 - 4 * 19, 3 * 19 - 2 * 27) == (5, 3), 'Pell reduction decreases pair'
    )
    require((3 * 41 - 4 * 29, 3 * 29 - 2 * 41) == (7, 5), 'reduced next pair')
    require(odd_step(5)[0] == 1 != 7, 'Pell reduction fails map preservation')
    require(
        (3 * 27 - 4 * 19 - 2, 3 * 19 - 2 * 27) == (3, 3)
        and (3 * 41 - 4 * 29 - 2, 3 * 29 - 2 * 41) == (5, 5),
        'constant offset repairs the first common exponent-one step',
    )
    require(
        odd_step(41) == (31, 2) and odd_step(29) == (11, 3),
        'next original exponents differ',
    )
    require(
        (3 * 31 - 4 * 11 - 2, 3 * 11 - 2 * 31) == (47, -29),
        'same offset fails positivity and the next map step',
    )
    # The odd 5x+1 control 1 -> 3 -> 1 has comparison 3-2*sqrt(2).
    require(
        (5 * 1 + 1) // 2 == 3 and (5 * 3 + 1) // 16 == 1,
        'quadratic multiplier-five control',
    )
    require(
        3**2 - 2 * 2**2 == 1 and (5 * 3 + 1) ** 2 < 2 * 2**2 * (5 * 1 + 1) ** 2,
        'integral quadratic crossing of norm one survives',
    )
    print('Positive affine return and local Pell obstruction checks passed.')


def second_split() -> None:
    """Test the closed variable-forcing quotient of an even-even unit fixture."""
    p = [2, 1, 2, 1, 2, 1, 4, 2, 1, 3]
    q = [1, 1, 1, 1, 1, 1, 1, 2, 3, 1]
    w = p + q
    delta, ns = rotations(w)
    xs = [F(n, delta) for n in ns]
    require(min(xs) > 1, 'tower fixture all states above one')
    t, a = 10, 16
    hs = [sum((w + w)[k : k + t]) - a for k in range(2 * t)]
    rs = [xs[k] - F(2) ** hs[k] * xs[(k + t) % (2 * t)] for k in range(2 * t)]
    ss = [xs[k] + F(2) ** hs[k] * xs[(k + t) % (2 * t)] for k in range(2 * t)]
    require(hs[0] == 3 and rs[0] == 1, 'tower unit crossing')
    require(ns[0] % (2**a + 3**t) == 0, 'tower plus factor cancels')
    require(ss[0] == F(873447, 6487) and ss[t] == ss[0] / 8, 'twisted tower endpoint')
    gauge = [0, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3]
    exponents = [p[k] + gauge[k] - gauge[k + 1] for k in range(t)]
    forcing = [F(2) ** gauge[k] * (1 + F(2) ** hs[k]) for k in range(t)]
    z = [F(2) ** gauge[k] * ss[k] for k in range(t + 1)]
    require(exponents == [1, 1, 1, 1, 1, 1, 4, 2, 1, 3], 'positive quotient exponents')
    require(
        forcing == [9, 10, 10, 12, 12, 16, 16, 9, 9, 12], 'variable quotient forcing'
    )
    require(z[-1] == z[0], 'gauge closes the sum boundary')
    for k in range(t):
        require(
            2 ** exponents[k] * z[k + 1] == 3 * z[k] + forcing[k],
            'literal quotient recurrence',
        )
    hh = [sum((exponents * 2)[k : k + 5]) - 8 for k in range(t)]
    bb = [z[k] - F(2) ** hh[k] * z[(k + 5) % t] for k in range(t)]
    ff = [forcing[k] - F(2) ** hh[k] * forcing[(k + 5) % t] for k in range(t)]
    require(
        hh[5] == 3 and bb[5] == F(5592, 499) and ff[5] == -56,
        'second crossing has different forcing threshold',
    )
    require(bb[5] > 0 > bb[6], 'second split crosses')
    require((bb[5] / 8 - 1) / 2 == F(100, 499), 'finite normalized certificate')
    print('Second-split unit fixture and its variable forcing checked.')


def main() -> int:
    """Run the full declared evidence and propagate every failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    fixtures()
    local_repairs()
    second_split()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
