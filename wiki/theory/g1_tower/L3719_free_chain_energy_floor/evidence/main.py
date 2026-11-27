"""Replay exact chain-start independence witnesses and cycle controls.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3719_free_chain_energy_floor/evidence/main.py

Allow ten seconds, one thread and 1 GiB. The default and --quick have
identical full coverage. Nothing is written. The analytic small-ball
bound is proved on the owning page; this replay checks its finite examples.
"""

from fractions import Fraction as Q
from pathlib import Path
import sys

import sympy as sp
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / 'L3717_ordered_character_corrections/evidence/util'
sys.path.insert(0, str(COMMON))

from polynomials import checker, mul, norm, orbit, require


def factors(q):
    q = Q(q)
    result = dict(sp.factorint(q.numerator))
    for p, e in sp.factorint(q.denominator).items():
        result[p] = result.get(p, 0) - e
    require(all(sp.isprime(p) for p in result), 'prime-exponent coordinates')
    require(
        Q(q) == sp.prod(Q(int(p)) ** int(e) for p, e in result.items()),
        'exact factorization reconstruction',
    )
    return result


def census(n, N):
    xs = orbit(n, 3, 1, N)
    starts = [xs[t] + 1 for t in range(N) if t == 0 or xs[t - 1] % 2 == 0]
    rows = [factors(Q(3, 2))] + [factors(x) for x in starts]
    primes = sorted(set().union(*(set(row) for row in rows)))
    matrix = sp.Matrix([[row.get(p, 0) for row in rows] for p in primes])
    rank = matrix.rank()
    free = [
        j
        for j in range(1, len(rows))
        if matrix[:, :j].row_join(matrix[:, j + 1 :]).rank() < rank
    ]
    private = [
        j
        for j in range(1, len(rows))
        if any(
            p not in (2, 3)
            and rows[j].get(p, 0)
            and all(not rows[k].get(p, 0) for k in range(1, len(rows)) if k != j)
            for p in primes
        )
    ]
    graph = {(t, Q(x + 1)): 1 for t, x in enumerate(xs)}
    q = {(0, Q(1)): 1, (1, Q(3, 2)): -1}
    require(
        norm(q) + norm(mul(q, graph)) == 2 * len(starts) + 2,
        'complete odd-chain seed identity',
    )
    return starts, rank, len(free), len(private)


def main():
    evidence_parser(__doc__).parse_args()
    starts, rank, free, _ = census(27, 26)
    require(starts == [28, 32, 122, 92, 104, 176, 446, 335], 'source-27 chain starts')
    require(rank == 9 and free == 8, 'all eight starts free')
    later, _, later_free, _ = census(27, 27)
    require(
        later == starts + [168] and later_free == 6,
        'same-source loss of two free starts',
    )
    require(
        168**5 == Q(3, 2) ** 5 * 28**5 * 32**2,
        'exact dependence involving the new start',
    )
    _, _, free, private = census(65535, 23)
    require(
        (free, private) == (7, 6), 'private primes are sufficient but not necessary'
    )
    xs = orbit(65535, 3, 1, 92)
    require(xs[85:87] == [2, 1] and xs[85:89] == xs[87:91], 'actual cycle entry')
    for N in [87, 88, 90, 128, 256]:
        xs = orbit(65535, 3, 1, N)
        graph = {(t, Q(x + 1)): 1 for t, x in enumerate(xs)}
        h = {(0, Q(1)): 1, (2, Q(1)): -1}
        require(
            norm(h) + norm(mul(h, graph)) <= 176, 'bounded full Bohr periodic control'
        )
    for a, c, n, p in [(3, -1, 5, 3), (3, -1, 17, 11), (5, 1, 13, 7)]:
        xs = orbit(n, a, c, 3 * p)
        require(
            xs[:p] == xs[p : 2 * p] == xs[2 * p :], 'signed or quinary positive cycle'
        )
        graph = {(t, Q((a - 2) * x + c)): 1 for t, x in enumerate(xs)}
        h = {(0, Q(1)): 1, (p, Q(1)): -1}
        require(norm(h) + norm(mul(h, graph)) == 2 + 2 * p, 'complete periodic norm')
    print('Exact ranks, dependence, full seed and periodic controls replayed.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
