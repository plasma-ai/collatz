"""Check the finite witnesses for synchronous orbit mixing.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/synchronous_mixing/evidence/main.py
Default and --quick perform the same full check. Coverage: all six positive
three-letter words of total five, all 462 seven-letter words of total twelve,
all 120 one/two-block eight-letter targets of total thirteen, exact displayed
mixtures, modular annihilators, and the signed and multiplier controls.
All witnesses are explicit below and are reconstructed using integer and
Fraction arithmetic. Python and the repository tools package are the only
dependencies. Normally below one second and well below 2 GiB; no files written.

These author checks do not prove L526 or the qualified small-block calibration.
The universal rigidity, finite-chain and arbitrary-repetition statements rest
on the written proofs in the owning page, not the sampled matrix identities.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok: bool, message: str) -> None:
    """Keep every named obligation active under optimized Python."""
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def prefix(e: Sequence[int], i: int, j: int = 0) -> int:
    """Sum a cyclic prefix from the indicated starting phase."""
    return sum(e[(j + h) % len(e)] for h in range(i))


def power2(a: int) -> F:
    """Return an exact power of two, including negative exponents."""
    return F(2**a) if a >= 0 else F(1, 2 ** (-a))


def matrix(e: Sequence[int]) -> list[list[int]]:
    """Build the integer matrix of cyclic prefix powers."""
    return [[2 ** prefix(e, i, j) for j in range(len(e))] for i in range(len(e))]


def dot(a: Sequence[int | F], b: Sequence[int | F]) -> int | F:
    """Pair two exact vectors without floating-point arithmetic."""
    return sum(x * y for x, y in zip(a, b))


def target(v: Sequence[int]) -> list[int]:
    """Build the anchored target prefix vector."""
    return [2 ** prefix(v, i) for i in range(len(v))]


def m(e: Sequence[int]) -> int:
    """Count nonempty even runs in the shortcut parity word."""
    return sum(x > 1 for x in e)


def primitive(e: tuple[int, ...]) -> bool:
    """Test all nonidentity cyclic rotations of a displayed word."""
    return all(e != e[d:] + e[:d] for d in range(1, len(e)))


def smooth(q: int, primes: Sequence[int]) -> bool:
    """Test whether a positive denominator uses only the given primes."""
    for p in primes:
        while q % p == 0:
            q //= p
    return q == 1


def states(e: Sequence[int], p: int = 3, b: int = 1) -> list[F]:
    """Reconstruct each rational state from its independent rotated sum."""
    K = len(e)
    D = 2 ** sum(e) - p**K
    check(D != 0, 'nonzero conductor')
    out = []
    for j in range(K):
        rho = sum(p ** (K - 1 - i) * 2 ** prefix(e, i, j) for i in range(K))
        out.append(F(b * rho, D))
    for i in range(K):
        check(2 ** e[i] * out[(i + 1) % K] == p * out[i] + b, 'direct rotated closure')
    return out


def verify_mix(
    e: Sequence[int], v: Sequence[int], c: Sequence[int | F], p: int = 3, b: int = 1
) -> tuple[list[F], list[F]]:
    """Check prefix equations, row masses, actual states and transport."""
    K = len(e)
    check(len(v) == len(c) == K, 'dimension')
    check(sum(e) == sum(v), 'same total')
    M = matrix(e)
    Y = target(v)
    check(all(dot(row, c) == y for row, y in zip(M, Y)), 'exact prefix equation')
    x = states(e, p, b)
    z = states(v, p, b)
    for i in range(K + 1):
        w = [c[j] * power2(prefix(e, i, j) - prefix(v, i)) for j in range(K)]
        check(sum(w) == 1, 'row mass one')
        check(
            sum(w[j] * x[(i + j) % K] for j in range(K)) == z[i % K],
            'actual mixed state',
        )
        wn = [c[j] * power2(prefix(e, i + 1, j) - prefix(v, i + 1)) for j in range(K)]
        check(
            all(wn[j] == w[j] * power2(e[(i + j) % K] - v[i % K]) for j in range(K)),
            'weight transport',
        )
    return x, z


def main() -> int:
    """Run every finite witness, obstruction and literal control check."""
    evidence_parser(__doc__).parse_args()
    # The two original calibration fixtures, and both actual 5x+1 controls.
    a = (1, 1, 3)
    b = (1, 2, 2)
    x, z = verify_mix(a, b, [F(2, 3), F(1, 3), F(0)])
    check(x == [F(19, 5), F(31, 5), F(49, 5)], 'one-block states')
    check(z == [F(23, 5), F(37, 5), F(29, 5)], 'two-block states')
    check(max(z) < max(x), 'convex maximum decrease')
    x, z = verify_mix(b, a, [F(1), F(-1, 2), F(1, 2)])
    check(m(a) < m(b) and max(z) > max(x), 'signed repair changes the rank')
    x5, z5 = verify_mix((1, 1, 5), (1, 3, 3), [F(4, 5), F(1, 5), F(0)], 5, 1)
    check(
        x5 == [F(13), F(33), F(83)] and z5 == [F(17), F(43), F(27)],
        'positive 5x+1 control map',
    )
    verify_mix((1, 3, 3), (1, 1, 5), [F(1), F(-1, 4), F(1, 4)], 5, 1)

    controls = [
        (3, 1, (2,), [1]),
        (3, -1, (1, 2), [5, 7]),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), [17, 25, 37, 55, 41, 61, 91]),
        (3, 1, (1,), [-1]),
        (3, 1, (1, 2), [-5, -7]),
        (3, 1, (1, 1, 1, 2, 1, 1, 4), [-17, -25, -37, -55, -41, -61, -91]),
    ]
    for p, c, e, expected in controls:
        check(states(e, p, c) == list(map(F, expected)), 'control cycle')

    # Exact inverse checks for the complete three-letter, total-five cell.
    mat_a = [[1, 1, 1], [2, 2, 8], [4, 16, 16]]
    mat_b = [[1, 1, 1], [2, 4, 4], [8, 16, 8]]
    inv_a = [[F(4, 3), 0, F(-1, 12)], [0, F(-1, 6), F(1, 12)], [F(-1, 3), F(1, 6), 0]]
    inv_b = [[2, F(-1, 2), 0], [-1, 0, F(1, 8)], [0, F(1, 2), F(-1, 8)]]
    for e, M, inv in [(a, mat_a, inv_a), (b, mat_b, inv_b)]:
        check(matrix(e) == M, 'explicit prefix matrix')
        for i in range(3):
            for j in range(3):
                check(
                    sum(inv[i][h] * M[h][j] for h in range(3)) == int(i == j),
                    'explicit inverse',
                )
        for cuts in combinations(range(1, 5), 2):
            v = (cuts[0], cuts[1] - cuts[0], 5 - cuts[1])
            c = [dot(row, target(v)) for row in inv]
            xx, zz = verify_mix(e, v, c)
            nonneg = all(t >= 0 for t in c)
            support = sum(t > 0 for t in c)
            if e == b:
                check(not (nonneg and support > 1), 'binary fixture convex rigidity')
            if e == b:
                check(
                    max(zz) >= max(xx),
                    'signed max repair impossible in whole small cell',
                )

    # R6 fails on a seven-letter word; localization away from D repairs it.
    w7 = (1, 1, 2, 2, 2, 2, 2)
    v7 = (1, 1, 1, 1, 1, 1, 6)
    c7 = list(
        map(F, ['21/11', '-10/11', '-5/176', '21/176', '-5/44', '21/44', '-5/11'])
    )
    D7 = 2**12 - 3**7
    check(D7 == 1909 and gcd(D7, 11) == 1, 'safe denominator repair')
    verify_mix(w7, v7, c7)
    l7 = [pow(5, i, 11) for i in range(7)]
    M7 = matrix(w7)
    check(
        all(sum(l7[i] * M7[i][j] for i in range(7)) % 11 == 0 for j in range(7)),
        'mod11 obstruction to R6',
    )
    seven_counts = {}
    seven_admitted = []
    for cuts in combinations(range(1, 12), 6):
        points = (0, *cuts, 12)
        v = tuple(points[i + 1] - points[i] for i in range(7))
        residue = dot(l7, target(v)) % 11
        seven_counts[m(v)] = seven_counts.get(m(v), 0) + 1
        if m(v) < 5:
            check(residue != 0, 'all lower block targets obstructed over R6')
        if residue == 0:
            seven_admitted.append(v)
    check(sum(seven_counts.values()) == 462, 'complete seven-letter cell')
    check(
        set(seven_admitted) == {w7[j:] + w7[:j] for j in range(7)},
        'only source rotations pass mod11',
    )

    # Stronger R_D repair has a different, exact obstruction.
    w = (1, 1, 2, 2, 1, 2, 2, 2)
    v = (1, 1, 1, 1, 2, 3, 1, 3)
    c = list(map(F, ['3/2', '0', '-1/4', '1/4', '-1/2', '-1/4', '3/4', '-1/2']))
    K = 8
    A = 13
    D = 2**A - 3**K
    check(D == 1631 == 7 * 233, 'conductor')
    check(primitive(w) and primitive(v), 'primitive witness words')
    xx, zz = verify_mix(w, v, c)
    check(
        xx
        == [F(n, D) for n in (12377, 19381, 29887, 22823, 17525, 27103, 20735, 15959)],
        'displayed source states',
    )
    check(
        zz
        == [F(n, D) for n in (8833, 14065, 21913, 33685, 51343, 38915, 14797, 23011)],
        'displayed terminal states',
    )
    check(m(w) == 5 and m(v) == 3, 'actual block descent')
    check(
        all(smooth(t.denominator, (2, 3)) for t in c), 'admissible signed coefficients'
    )
    rho = int(xx[0] * D)
    check(
        rho == 12377 and gcd(rho, D) == 1 and rho % 7 == 1,
        'original integer closure explicitly absent',
    )
    M = matrix(w)
    Mv = matrix(v)
    ell = [pow(2, i, 7) for i in range(K)]
    for B in (M, Mv):
        check(
            all(sum(ell[i] * B[i][j] for i in range(K)) % 7 == 0 for j in range(K)),
            'left annihilator for both source and terminal target',
        )
        check(
            sum(4 ** (K - 1 - i) * B[i][0] for i in range(K)) % 7 == 0,
            'extra evaluation at four',
        )
    check((4 - 3) % 7 == 1, 'additive beta correction is outside the obstruction')

    candidates = []
    for i in range(K):
        t = [1] * K
        t[i] += A - K
        candidates.append(tuple(t))
    for i, j in combinations(range(K), 2):
        for b in range(1, A - K):
            t = [1] * K
            t[i] += b
            t[j] += A - K - b
            candidates.append(tuple(t))
    check(
        len(candidates) == len(set(candidates)) == 120,
        'complete one/two-block target list',
    )
    residues = {}
    for t in candidates:
        check(sum(t) == A and all(a >= 1 for a in t) and m(t) <= 2, 'target conditions')
        r = dot(ell, target(t)) % 7
        check(r != 0, 'no admissible lower-block target')
        key = f'{m(t)},{r}'
        residues[key] = residues.get(key, 0) + 1
    check(
        residues
        == {
            '1,5': 3,
            '1,3': 3,
            '1,6': 2,
            '2,2': 12,
            '2,3': 33,
            '2,5': 33,
            '2,4': 6,
            '2,6': 22,
            '2,1': 6,
        },
        'exact residue distribution',
    )

    # The displayed source/target prefix span is invariant under the cyclic shift.
    for e in (w, v, w7):
        B = matrix(e)
        k = len(e)
        a = sum(e)
        for j in range(k):
            Ccol = [B[i + 1][j] for i in range(k - 1)] + [2**a * B[0][j]]
            expected = [2 ** e[j] * B[i][(j + 1) % k] for i in range(k)]
            check(Ccol == expected, 'cyclic invariance proves chain inclusion')
        for r in (2, 3):
            repeated = e * r
            for i in range(2 * k + 1):
                check(
                    all(
                        prefix(repeated, i, j) == prefix(e, i, j % k)
                        for j in range(r * k)
                    ),
                    'repetition duplicates columns',
                )
            for i in range(k + 1):
                check(
                    all(prefix(e, i + k, j) == prefix(e, i, j) + a for j in range(k)),
                    'source period fixes target total',
                )

    print(
        'Coverage: 6 small-cell words; 462 seven-letter words; 120 low-block targets; literal controls.'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
