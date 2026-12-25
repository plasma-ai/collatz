"""Check the finite-time forms of the coalescence metric by enumeration.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence/main.py
Allow three minutes. With --quick the run takes a few seconds.

A map (a, I) is x -> 3^a x + I. For two maps the program follows both
shortcut paths from every residue u modulo 2^m and records the first date
at which the sites and the adjusted odd counts agree. The full run uses
m = 12 and the quick run m = 9. The checks use exact arithmetic:

- that agreement does not depend on the lift of u;
- the pointwise triangle property and the resulting inequality of the
  failure counts, for every triple of a fixed family of seven maps;
- the negative-type inequality with weights (1, 1, -1, -1) on every
  four of the seven maps and the pentagonal inequality with weights
  (1, 1, 1, -1, -1) on every five, for the failure counts;
- that the failure counts of a pair equal those of its quotient pair,
  and are unchanged by right composition;
- the symmetry of the gap sums under I -> -I at degree zero;
- the one-step relations for the gap sums, by comparing the enumeration
  with a recursion that uses only those relations;
- monotonicity of the mean absolute gap and the lower bound given
  by the degree. At degree zero the mean is at least one after
  the first differing bit of the inputs has been read.

It then computes the exact fair mean of the gap for the pair (0, 1) at
date 16 (date 12 with --quick) and compares it with 27/16 (with 3/2).

Last, it prints two seeded estimates for each of seven pairs. The
initial gap plus the number of departures from a tie estimates the
mean absolute gap at date m. It has the same expectation as the
terminal absolute gap. The other estimate uses the probability of
surviving m steps, scaled by sqrt(pi m)/2. Both expectations tend
to the same constant. No check reads the estimates.
"""

from __future__ import annotations

import random
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations

from tools import Checker, evidence_parser

Map = tuple[int, int]

FAMILY: tuple[Map, ...] = ((0, 0), (0, 1), (0, -3), (1, 0), (1, 2), (1, -1), (2, 5))
RIGHT: tuple[Map, ...] = ((0, 7), (1, -4), (2, 1))


def step(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def apply(alpha: Map, x: int) -> int:
    """Evaluate the affine map alpha at x."""
    return 3 ** alpha[0] * x + alpha[1]


def compose(alpha: Map, beta: Map) -> Map:
    """Return alpha after beta."""
    return (alpha[0] + beta[0], 3 ** alpha[0] * beta[1] + alpha[1])


def quotient(alpha: Map, beta: Map) -> Map:
    """Return delta with beta = delta after alpha, for deg alpha <= deg beta."""
    gap = beta[0] - alpha[0]
    return (gap, beta[1] - 3**gap * alpha[1])


def first_agreement(alpha: Map, beta: Map, u: int, m: int) -> tuple[int, list[int]]:
    """Return the first agreement date through m (m + 1 if none) and the gaps."""
    x, y = apply(alpha, u), apply(beta, u)
    gap = beta[0] - alpha[0]
    gaps = [gap]
    sigma = m + 1
    for j in range(m + 1):
        if sigma > m and gap == 0 and x == y:
            sigma = j
        if j == m:
            break
        gap += (y % 2) - (x % 2)
        x, y = step(x), step(y)
        gaps.append(gap)
    return (sigma, gaps)


def profile(alpha: Map, beta: Map, m: int) -> tuple[list[int], list[int]]:
    """Enumerate u modulo 2^m: agreement dates and the sums of |gap| by date."""
    sigmas = []
    sums = [0] * (m + 1)
    for u in range(2**m):
        sigma, gaps = first_agreement(alpha, beta, u, m)
        sigmas.append(sigma)
        for j, gap in enumerate(gaps):
            sums[j] += abs(gap)
    return (sigmas, sums)


def failures(sigmas: list[int], m: int) -> list[int]:
    """Count the residues that have not agreed by each date."""
    return [sum(1 for sigma in sigmas if sigma > j) for j in range(m + 1)]


def successors(pair: Map) -> tuple[Map, Map]:
    """Return the two pairs that one fair step produces."""
    a, i = pair
    if i % 2 == 0:
        return ((a, i // 2), (a, (3 * i + 1 - 3**a) // 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) // 2), (a - 1, (i - 3 ** (a - 1)) // 2))
    return ((1, (3 * i + 1) // 2), (1, (1 - 3 * i) // 2))


@cache
def recursive_sum(pair: Map, m: int) -> int:
    """Sum of |gap| at date m over 2^m residues, from the one-step relations."""
    if pair == (0, 0):
        return 0
    if m == 0:
        return pair[0]
    first, second = successors(pair)
    return recursive_sum(first, m - 1) + recursive_sum(second, m - 1)


def check_lifts(chk: Checker) -> None:
    """Check that agreement through date 8 depends on u modulo 2^8 only."""
    ok = True
    for alpha, beta in (((0, 1), (1, 2)), ((0, 0), (0, -3)), ((1, -1), (2, 5))):
        for u in range(2**8):
            base = first_agreement(alpha, beta, u, 8)
            for h in (1, -1, 12345):
                ok = ok and first_agreement(alpha, beta, u + 2**8 * h, 8) == base
    chk.check('agreement and gaps through date 8 are functions of u modulo 2^8', ok)


def check_family(chk: Checker, m: int) -> None:
    """Check the triangle property, the quotient pair and right composition."""
    sig: dict[tuple[Map, Map], list[int]] = {}
    for alpha, beta in combinations(FAMILY, 2):
        sigmas, _ = profile(alpha, beta, m)
        sig[(alpha, beta)] = sigmas
        sig[(beta, alpha)] = sigmas
    # pointwise triangle property and the inequality of failure counts
    pointwise = True
    counted = True
    triples = 0
    for alpha, beta, gamma in permutations(FAMILY, 3):
        triples += 1
        s_ab, s_bg, s_ag = sig[(alpha, beta)], sig[(beta, gamma)], sig[(alpha, gamma)]
        pointwise = pointwise and all(
            s_ag[u] <= max(s_ab[u], s_bg[u]) for u in range(2**m)
        )
        f_ab, f_bg, f_ag = failures(s_ab, m), failures(s_bg, m), failures(s_ag, m)
        counted = counted and all(f_ag[j] <= f_ab[j] + f_bg[j] for j in range(m + 1))
    # inequalities of a nonnegative combination of cut semimetrics
    fail = {pair: failures(sigmas, m) for pair, sigmas in sig.items()}
    quadrangle = True
    pentagon = True
    for size, minus in ((4, 2), (5, 2)):
        for subset in combinations(FAMILY, size):
            for negative in combinations(subset, minus):
                weight = {x: (-1 if x in negative else 1) for x in subset}
                for j in range(m + 1):
                    total = sum(
                        weight[x] * weight[y] * fail[(x, y)][j]
                        for x, y in combinations(subset, 2)
                    )
                    if size == 4:
                        quadrangle = quadrangle and total <= 0
                    else:
                        pentagon = pentagon and total <= 0
    chk.check(
        'failure counts satisfy the negative-type inequality on fours', quadrangle
    )
    chk.check('failure counts satisfy the pentagonal inequality on fives', pentagon)
    chk.check('the family gives 210 ordered triples', triples == 210)
    chk.check('agreement of two pairs gives agreement of the third', pointwise)
    chk.check('failure counts are subadditive at every date', counted)
    # quotient pair and right composition
    reduced = True
    invariant = True
    for alpha, beta in combinations(FAMILY, 2):
        low, high = (alpha, beta) if alpha[0] <= beta[0] else (beta, alpha)
        target = failures(sig[(low, high)], m)
        delta = quotient(low, high)
        reduced = reduced and failures(profile((0, 0), delta, m)[0], m) == target
        for gamma in RIGHT:
            moved = profile(compose(low, gamma), compose(high, gamma), m)[0]
            invariant = invariant and failures(moved, m) == target
    chk.check('a pair and its quotient pair have equal failure counts', reduced)
    chk.check('right composition keeps the failure counts', invariant)


def check_gap_sums(chk: Checker, m: int) -> None:
    """Check symmetry, the one-step relations, monotonicity and lower bounds."""
    grid = [(a, i) for a in range(4) for i in range(-9, 10) if (a, i) != (0, 0)]
    chk.check('the grid has 75 pairs', len(grid) == 75)
    sums = {pair: profile((0, 0), pair, m)[1] for pair in grid}
    symmetric = all(sums[(0, k)] == sums[(0, -k)] for k in range(1, 10))
    chk.check('gap sums at degree zero are even in the shift', symmetric)
    relations = True
    monotone = True
    bounded = True
    for pair in grid:
        for j in range(m + 1):
            # one residue modulo 2^j stands for 2^(m-j) residues modulo 2^m
            exact = Fraction(sums[pair][j], 2 ** (m - j))
            relations = relations and exact == recursive_sum(pair, j)
            if j < m:
                monotone = monotone and 2 * recursive_sum(pair, j) <= recursive_sum(
                    pair, j + 1
                )
            valuation = (pair[1] & -pair[1]).bit_length() - 1 if pair[1] else 0
            if pair[0] >= 1 or j > valuation:
                bounded = bounded and exact >= max(1, pair[0]) * 2**j
    chk.check('enumerated gap sums satisfy the one-step relations', relations)
    chk.check('the fair mean of the gap does not decrease in the date', monotone)
    chk.check('the fair mean meets its degree and first differing bit bounds', bounded)


def check_lower_bound(chk: Checker, quick: bool) -> None:
    """Compute the exact fair mean of the gap for the pair (0, 1)."""
    m, bound = (12, Fraction(3, 2)) if quick else (16, Fraction(27, 16))
    total = profile((0, 0), (0, 1), m)[1][m]
    mean = Fraction(total, 2**m)
    chk.check(
        'enumeration and recursion agree for (0, 1)', total == recursive_sum((0, 1), m)
    )
    chk.check(
        f'the fair mean of the gap of (0, 1) at date {m} is at least {bound}',
        mean >= bound,
    )
    print(f'  exact mean at date {m}: {mean} = {float(mean):.6f}')


def estimate(pair: Map, steps: int, runs: int, seed: int) -> tuple[float, float, float]:
    """Use exits from a tie to estimate the mean absolute gap. Also scale survival."""
    rng = random.Random(seed)
    exits = []
    alive = 0
    for _ in range(runs):
        gap, beta = pair
        power = 3**gap
        count = 0
        for _ in range(steps):
            if gap == 0 and beta == 0:
                break
            low = rng.getrandbits(1)
            high = low ^ (beta & 1)
            if high == low:
                beta = (3 * beta + 1 - power) // 2 if low else beta // 2
            elif high == 1:
                count += gap == 0
                beta = (3 * beta + 1) // 2
                gap += 1
                power *= 3
            elif gap == 0:
                count += 1
                beta = (1 - 3 * beta) // 2
                gap = 1
                power = 3
            else:
                power //= 3
                gap -= 1
                beta = (beta - power) // 2
        alive += not (gap == 0 and beta == 0)
        exits.append(count)
    mean = sum(exits) / runs
    spread = (sum((x - mean) ** 2 for x in exits) / runs / runs) ** 0.5
    scaled = (alive / runs) * (steps * 3.141592653589793) ** 0.5 / 2
    return (pair[0] + mean, spread, scaled)


def observe(quick: bool) -> None:
    """Print seeded estimates of seven constants; nothing is checked."""
    steps, runs = (2**11, 1000) if quick else (2**15, 4000)
    pairs = ((0, 1), (0, 2), (0, 3), (0, 27), (1, 2), (1, -1), (3, 0))
    print(f'  observations from {runs} seeded runs of {steps} fair steps (no check):')
    for seed, pair in enumerate(pairs):
        mean, spread, scaled = estimate(pair, steps, runs, 20261223 + seed)
        print(
            f'    pair {pair}: gap estimate {mean:.2f} (standard error {spread:.2f}),'
            f' scaled survival {scaled:.2f}'
        )


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the coalescence metric.').parse_args()
    chk = Checker()
    m = 9 if args.quick else 12
    check_lifts(chk)
    check_family(chk, m)
    check_gap_sums(chk, m)
    check_lower_bound(chk, args.quick)
    observe(args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
