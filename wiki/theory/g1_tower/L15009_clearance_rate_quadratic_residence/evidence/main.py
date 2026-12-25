#!/usr/bin/env python3
"""Certified constants and the hop inequality of L15009.

The claim concerns divergent orbits of the shortcut map that satisfy H1
and a clearance rate on their pd anchors. No such orbit is known, so
this run does not test the claim. It checks the constants the pages
print and, on real orbits, the one inequality of the proof that holds
on every orbit. Integers are exact. Real constants are balls
(python-flint arb, 256 bits): a comparison counts only when it is
certain for every real number in the balls.

Notation: alpha = log2 3, p = 1/alpha, H2 the binary entropy,
g(f) = (1 - f) H2((p - f)/(1 - f)) for 0 <= f < p, f* the root of
g(f) = 1/2 in (2/5, 1/2) and mu* = 1/f* - 1. On an orbit x_t = T^t(n):
d_t = v2(x_t + 1); for a rational weight mu, t is mu-dominated when
mu d_t >= mu d_(t+h) - h for every h >= 0; pd means 3/2-dominated; an
anchor is a time t with d_t >= 1 and t = 0 or x_(t-1) even; c_r are
the pd anchors in order, b_r = d_(c_r), G_r = c_(r+1) - c_r - b_r.

Checks:

1. Constants. alpha - 1 < mu* < 3/2 < 1/(alpha - 1); g(2/5) = s*; the
   root f* by certified bisection, with g(lo) > 1/2 > g(hi) at the two
   ends of a bracket of width 2^-200 (g is strictly decreasing, proved
   on L13495's proof page, section 7); the decimals of f*, mu*,
   3 - 2 mu*, 3/2 - mu*, g(1/2) and of the point a_1 where
   g(a_1) = 5711/10000, with the ratio (1 - a_1)/a_1; the limit ratio
   gamma = 100 (alpha - 1)/(100 - 37 alpha) of the formal word on
   L13495's proof page, section 9, with mu* < gamma < 3/2.
2. The hop inequality on real orbits, followed to 1. For each pair of
   consecutive pd anchors and each time t in [c_r, c_(r+1)):
   c_(r+1) - t <= d_t + G_r, and, at six weights mu, if t is
   mu-dominated then (1 + mu) d_t >= mu b_(r+1) - G_r. The
   mu-dominated times are found by a suffix maximum of mu d_u - u,
   which is exact on an orbit that reaches 1, since every later score
   on the cycle 1, 2 is below the score at the first 1; a brute-force
   recomputation from the definition confirms it on the first seeds.
3. Witness and controls. The hop 37 -> 7 of the orbit of 37 is pinned:
   c_r = 0, b_r = 1, G_r = 3, b_(r+1) = 3, and t = 1 (value 56, depth 0)
   is 1-dominated with equality in the hop inequality. Dropping the term
   d_t from the left side (mu d_t >= mu b_(r+1) - G_r) must fail at
   every weight; equality must occur in the first inequality.

What the run does not check: the claim, which concerns orbits no
computation reaches; the remark on L13495's proof page, section 7, which
the proof cites; and the limits taken in the proof.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15009_clearance_rate_quadratic_residence/evidence/main.py

The full run reads seeds below 20000 and takes about twenty seconds;
--quick reads seeds below 2000 and takes a few seconds.
"""

from __future__ import annotations

from collections.abc import Callable
from itertools import pairwise

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

ctx.prec = 256

# decimals printed on the card and proof page, each a truncation
PRINTED = {
    's*': '0.5768506779',
    'f*': '0.4516320444',
    'mu*': '1.2141918675',
    '3 - 2 mu*': '0.5716162648',
    '3/2 - mu*': '0.2858081324',
    'g(1/2)': '0.4147697251',
    'a_1': '0.4041504656',
    '(1 - a_1)/a_1': '1.4743259872',
    'gamma': '1.4144429',
}
# the weights at which the hop inequality is checked
WEIGHTS = (
    fmpq(3, 5),
    fmpq(1),
    fmpq(6, 5),
    fmpq(121, 100),
    fmpq(3, 2),
    fmpq(17, 10),
)
FULL_SEEDS = 20000
QUICK_SEEDS = 2000
BRUTE_SEEDS = 300
BISECT_STEPS = 200


def log2(value: arb | fmpq | int) -> arb:
    """Return the base-2 logarithm as a ball."""
    return arb(value).log() / arb(2).log()


def entropy(z: arb) -> arb:
    """Return the binary entropy H2(z), logarithms to base 2."""
    return -(z * log2(z) + (1 - z) * log2(1 - z))


def truncated(value: arb, text: str) -> bool:
    """Return whether value lies in [x, x + 10^-k) for the decimal x of text."""
    whole, _, digits = text.partition('.')
    scale = 10 ** len(digits)
    low = fmpq(int(whole + digits), scale)
    return bool(value >= low) and bool(value < low + fmpq(1, scale))


def root(
    fun: Callable[[fmpq], arb], target: fmpq, lo: fmpq, hi: fmpq
) -> tuple[arb, bool]:
    """Bisect a decreasing function for fun(f) = target; return ball, bracket."""
    ok = bool(fun(lo) > target) and bool(fun(hi) < target)
    for _ in range(BISECT_STEPS):
        mid = (lo + hi) / 2
        value = fun(mid)
        if value > target:
            lo = mid
        elif value < target:
            hi = mid
        else:
            ok = False
            break
    return arb((lo + hi) / 2, (hi - lo) / 2), ok


def check_constants(checker: Checker) -> None:
    """Check section 1."""
    print('1. constants')
    alpha = log2(3)
    p = 1 / alpha

    def g(f: fmpq | arb) -> arb:
        """Return g(f) = (1 - f) H2((p - f)/(1 - f))."""
        f = arb(f)
        return (1 - f) * entropy((p - f) / (1 - f))

    half = fmpq(1, 2)
    star = fmpq(3, 5) * entropy((p - fmpq(2, 5)) / fmpq(3, 5))
    checker.check(
        f's* = (3/5) H2(q) = {PRINTED["s*"]}...',
        truncated(star, PRINTED['s*']),
        star.str(20),
    )
    checker.check(
        'g(2/5) = s*, to 2^-200',
        bool(abs(g(fmpq(2, 5)) - star) < arb(2) ** -200),
    )
    f_star, ok = root(g, half, fmpq(2, 5), half)
    mu = 1 / f_star - 1
    checker.check(
        f'g(f*) = 1/2 at f* = {PRINTED["f*"]}... (bracket of width 2^-{BISECT_STEPS})',
        ok and truncated(f_star, PRINTED['f*']),
        f_star.str(20),
    )
    for name, value in (
        ('mu*', mu),
        ('3 - 2 mu*', 3 - 2 * mu),
        ('3/2 - mu*', fmpq(3, 2) - mu),
        ('g(1/2)', g(half)),
    ):
        checker.check(
            f'{name} = {PRINTED[name]}...',
            truncated(value, PRINTED[name]),
            value.str(20),
        )
    checker.check(
        'alpha - 1 < mu* < 3/2 < 1/(alpha - 1)',
        bool(alpha - 1 < mu)
        and bool(mu < fmpq(3, 2))
        and bool(fmpq(3, 2) < 1 / (alpha - 1)),
    )
    checker.check(
        'g(1/2) < 1/2 < g(2/5): the threshold lies inside [2/5, 1/2]',
        bool(g(half) < half) and bool(g(fmpq(2, 5)) > half),
    )
    a_1, ok = root(g, fmpq(5711, 10000), fmpq(2, 5), half)
    checker.check(
        f'g(a_1) = 5711/10000 at a_1 = {PRINTED["a_1"]}...',
        ok and truncated(a_1, PRINTED['a_1']),
        a_1.str(20),
    )
    ratio = (1 - a_1) / a_1
    checker.check(
        f'(1 - a_1)/a_1 = {PRINTED["(1 - a_1)/a_1"]}..., between mu* and 3/2',
        truncated(ratio, PRINTED['(1 - a_1)/a_1'])
        and bool(ratio > mu)
        and bool(ratio < fmpq(3, 2)),
        ratio.str(20),
    )
    gamma = 100 * (alpha - 1) / (100 - 37 * alpha)
    checker.check(
        f'100 (alpha - 1)/(100 - 37 alpha) = {PRINTED["gamma"]}...,'
        ' between mu* and 3/2',
        truncated(gamma, PRINTED['gamma'])
        and bool(gamma > mu)
        and bool(gamma < fmpq(3, 2)),
        gamma.str(20),
    )


def orbit(n: int) -> list[int]:
    """Return the shortcut orbit of n up to and including its first 1."""
    xs = [n]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
    return xs


def depth(x: int) -> int:
    """Return v2(x + 1)."""
    y = x + 1
    count = 0
    while y % 2 == 0:
        y //= 2
        count += 1
    return count


def dominated(d: list[int], mu: fmpq) -> list[bool]:
    """Return the mu-dominated flags by a suffix maximum of num d_u - den u."""
    num, den = int(mu.p), int(mu.q)
    flags = [False] * len(d)
    best = None
    for t in range(len(d) - 1, -1, -1):
        score = num * d[t] - den * t
        if best is None or score >= best:
            flags[t] = True
            best = score
    return flags


def dominated_brute(d: list[int], mu: fmpq) -> list[bool]:
    """Return the mu-dominated flags from the definition, over the prefix."""
    return [
        all(mu * d[t] >= mu * d[t + h] - h for h in range(len(d) - t))
        for t in range(len(d))
    ]


def pd_anchors(xs: list[int], d: list[int], pd: list[bool]) -> list[int]:
    """Return the pd anchors: pd times that start maximal odd runs."""
    return [
        t
        for t in range(len(xs))
        if d[t] >= 1 and (t == 0 or xs[t - 1] % 2 == 0) and pd[t]
    ]


def check_hops(checker: Checker, seeds: int) -> None:
    """Check sections 2 and 3."""
    print(f'2. hop inequality on seeds 1..{seeds - 1}')
    hops = 0
    tile_fail = 0
    tile_equal = 0
    brute_fail = 0
    counts = {mu: [0, 0, 0, 0] for mu in WEIGHTS}
    for n in range(1, seeds):
        xs = orbit(n)
        d = [depth(x) for x in xs]
        flags = {mu: dominated(d, mu) for mu in WEIGHTS}
        if n < BRUTE_SEEDS:
            for mu in WEIGHTS:
                if flags[mu] != dominated_brute(d, mu):
                    brute_fail += 1
        anchors = pd_anchors(xs, d, flags[fmpq(3, 2)])
        for c, c_next in pairwise(anchors):
            hops += 1
            gap = c_next - c - d[c]
            b_next = d[c_next]
            for t in range(c, c_next):
                if c_next - t > d[t] + gap:
                    tile_fail += 1
                if c_next - t == d[t] + gap:
                    tile_equal += 1
                for mu in WEIGHTS:
                    if not flags[mu][t]:
                        continue
                    row = counts[mu]
                    row[0] += 1
                    right = mu * b_next - gap
                    if (1 + mu) * d[t] < right:
                        row[1] += 1
                    if (1 + mu) * d[t] == right:
                        row[2] += 1
                    if mu * d[t] < right:
                        row[3] += 1
    checker.check(
        f'suffix-maximum flags equal the definition on seeds below {BRUTE_SEEDS}',
        brute_fail == 0,
        f'{brute_fail} mismatches',
    )
    checker.check(
        f'c_(r+1) - t <= d_t + G_r at every time of {hops} hops',
        hops > 0 and tile_fail == 0,
        f'{tile_fail} failures',
    )
    for mu in WEIGHTS:
        seen, fail, equal, _ = counts[mu]
        checker.check(
            f'mu = {mu}: (1 + mu) d_t >= mu b_(r+1) - G_r at {seen} mu-dominated times'
            f' ({equal} equalities)',
            seen > 0 and fail == 0,
            f'{fail} failures',
        )
    print('3. witness and controls')
    xs = orbit(37)
    d = [depth(x) for x in xs]
    one = dominated(d, fmpq(1))
    anchors = pd_anchors(xs, d, dominated(d, fmpq(3, 2)))
    checker.check(
        'witness: hop 37 -> 7 has c = 0, b = 1, G = 3, b_next = 3;'
        ' t = 1 (56, depth 0) is 1-dominated with 2 d_t = b_next - G',
        anchors[:2] == [0, 4]
        and xs[4] == 7
        and d[0] == 1
        and d[4] == 3
        and 4 - 0 - d[0] == 3
        and xs[1] == 56
        and one[1]
        and 2 * d[1] == d[4] - 3,
    )
    checker.check(
        'equality occurs in c_(r+1) - t <= d_t + G_r',
        tile_equal > 0,
    )
    for mu in WEIGHTS:
        checker.check(
            f'control, mu = {mu}: mu d_t >= mu b_(r+1) - G_r fails somewhere',
            counts[mu][3] > 0,
            f'{counts[mu][3]} failures of the weakened form',
        )


def main() -> int:
    """Run the checks and return the exit status."""
    args = evidence_parser(
        'Check the constants and hop inequality of L15009.'
    ).parse_args()
    checker = Checker()
    check_constants(checker)
    check_hops(checker, QUICK_SEEDS if args.quick else FULL_SEEDS)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
