"""L2912 exact finite inputs for the qualified fixed-division path bound.

Checks every separation comparison for 10<=H<256 and the complete literal
first-return graphs for 1<=H<=9, the complete K<2900 minimum remainder and
all starts through 860946, plus infinite-tail constants and four affine cycle
controls. Python integer arithmetic; no external inputs;
expected runtime is seconds. The proof supplies the infinite reduction and
the explicitly qualified L328/L2911 premises.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


@cache
def lower_neighbor(D: int) -> int:
    """Floor of D log(2)/log(3/2), using exact integer comparisons."""
    lo, hi = D, 2 * D
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3**mid < 2 ** (D + mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def odd_step(x: int) -> tuple[int, int]:
    """Return the exact ordinary odd successor and division exponent."""
    numerator, exponent = 3 * x + 1, 0
    while numerator % 2 == 0:
        numerator //= 2
        exponent += 1
    return numerator, exponent


def small_graph(H: int) -> dict[int, tuple[int, int, int]]:
    """Complete W-edge subgraph, without a trajectory length cutoff."""
    b = 1 << H
    holes = {h for h in range(b, 2 * b) if h % 4 == 3 and 3 * h + 1 >= 4 * b}
    edges = {}
    for source in holes:
        x, word, seen = source, [], {source}
        while True:
            y, exponent = odd_step(x)
            word.append(exponent)
            if y in holes:
                if (
                    len(word) >= 2
                    and word[0] == 1
                    and word[1] >= 2
                    and all(e == 1 for e in word[2:])
                ):
                    edges[source] = (y, word[1], len(word))
                break
            if y in seen or y >= 4 * b:
                break
            seen.add(y)
            x = y
    return edges


def main() -> int:
    """Check every finite input of the qualified dwell and two-change proofs."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    checker.check('label upper logarithm comparison', 3**2 > 2**3)
    checker.check('label lower logarithm comparison', 3**5 < 2**8)
    checker.check(
        'separation infinite-tail base',
        2 ** (5 * 256 - 13) > (240 * 3**14) ** 8 * 256**120,
    )
    checker.check('separation infinite-tail monotonicity', 2**5 * 256**120 > 257**120)
    checker.check('cycle height constant', 241**8 < 2**65)
    pairs = 0
    for H in range(10, 256):
        b = 1 << H
        for k in range(2, min(H + 1, (3 * H + 21) // 8) + 1):
            pairs += 1
            L = (2 * H + 3 * (k - 1) - 1) // (3 * (k - 1))
            M = 2 ** (k - 1) - 1
            checker.check('positive separation comparison factor', 3 * b > L * M)
            checker.check('physical context lower weight', 3 * L * (k - 1) >= 2 * H)
            checker.check('physical path coarse ceiling', 4 * (k - 1) * L <= 5 * H)
            for j in range(1, L + 1):
                D = j * (k - 1)
                q0 = lower_neighbor(D)
                checker.check(
                    'exact adjacent logarithmic neighbors',
                    3**q0 < 2 ** (D + q0) and 3 ** (q0 + 1) > 2 ** (D + q0 + 1),
                )
                for q in (q0, q0 + 1):
                    a, c = 2 ** (D + q), 3**q
                    checker.check(
                        'complete finite separation comparison',
                        (3 * b - L * M) * max(a, c) > 3 * b * min(a, c),
                    )

    maxima = []
    for H in range(1, 10):
        edges = small_graph(H)
        maximum = 0
        for source, (_, k, _) in edges.items():
            x, count, cost, visited = source, 0, 0, set()
            while x in edges and edges[x][1] == k:
                if x in visited:
                    checker.check('small graph has no fixed-k cycle', False)
                    break
                visited.add(x)
                y, _, weight = edges[x]
                count += 1
                cost += weight
                x = y
            checker.check(
                'small complete return dwell',
                count <= 2 * ((2 * H + 3 * (k - 1) - 1) // (3 * (k - 1))),
            )
            checker.check('small complete physical dwell', cost <= 5 * H)
            maximum = max(maximum, cost)
        maxima.append(maximum)
    checker.check('complete small-height maxima', maxima == [0, 0, 0, 2, 0, 2, 3, 5, 4])
    checker.check('two-change cutoff value', 140 + 230 * 12 == 2900 < 4096)
    checker.check('general change cutoff base', 5 * (397 * 3 - 875) - 115 * 8 > 0)

    largest_minimum_bound = (0, 0, 0)
    for K in range(2, 2900):
        power_three = 3**K
        E0 = power_three.bit_length()
        power_two = 2**E0
        bound = K * power_two // (3 * (power_two - power_three))
        checker.check(
            'minimal positive conductor exponent',
            power_two // 2 < power_three < power_two,
        )
        checker.check('complete period-to-minimum remainder', bound <= 860946)
        largest_minimum_bound = max(largest_minimum_bound, (bound, K, E0))
    checker.check(
        'largest rounded minimum bound', largest_minimum_bound == (860946, 2301, 3647)
    )
    starts, maximum_stopping = 0, 0
    for start in range(3, 860947, 2):
        x, steps = start, 0
        # Exhausting this limit fails; it never silently assumes convergence.
        while x >= start and steps < 1000:
            x, _ = odd_step(x)
            steps += 1
        checker.check('complete initial interval descends below each start', x < start)
        maximum_stopping = max(maximum_stopping, steps)
        starts += 1
    checker.check('complete initial interval coverage', starts == 430472)
    checker.check('observed maximum stopping length', maximum_stopping == 111)

    for q, c, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = q * x + c
            checker.check(
                'ordinary affine control cycle',
                numerator // (numerator & -numerator) == y,
            )
    print(
        f'{pairs} height/label pairs; complete H<=9 graphs; '
        f'K<2900 remainder; all {starts} odd starts descend'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
