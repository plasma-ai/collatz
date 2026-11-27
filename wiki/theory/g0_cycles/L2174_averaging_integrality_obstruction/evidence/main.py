"""Exact evidence for L2174. Full run under one second with Fraction arithmetic. Checks period-three weights for all six short words and every corrected weight, moment, zero relation and affine row. No uniform compression is asserted."""

from fractions import Fraction
from itertools import combinations
from math import gcd

from util.arithmetic import compositions, rational_cycle


def solve(A, b):
    rows = [[Fraction(x) for x in row] + [Fraction(v)] for row, v in zip(A, b)]
    rank, pivots = (0, [])
    K = len(A[0])
    for j in range(K):
        k = next((k for k in range(rank, len(rows)) if rows[k][j]), None)
        if k is None:
            continue
        rows[k], rows[rank] = (rows[rank], rows[k])
        s = rows[rank][j]
        rows[rank] = [x / s for x in rows[rank]]
        for k in range(len(rows)):
            if k != rank and rows[k][j]:
                s = rows[k][j]
                rows[k] = [x - s * y for x, y in zip(rows[k], rows[rank])]
        pivots.append(j)
        rank += 1
    if any((not any(row[:-1]) and row[-1] for row in rows)):
        return (None, rank)
    if rank < K:
        return ('underdetermined', rank)
    w = [Fraction(0)] * K
    for i, j in enumerate(pivots):
        w[j] = rows[i][-1]
    return (w, rank)


def test(P, word, short, mult=3, offset=59):
    K, ell = (len(word), len(short))
    identity = [[Fraction(i == j) for j in range(K)] for i in range(K)]
    matrices, M = ([], identity)
    for f in short:
        matrices.append(M)
        out = [[Fraction(0)] * K for _ in range(K)]
        for i, e in enumerate(word):
            out[(i + 1) % K] = [Fraction(2) ** (e - f) * x for x in M[i]]
        M = out
    A = [[x - y for x, y in zip(row, unit)] for row, unit in zip(M, identity)]
    b = [0] * K
    for matrix in matrices:
        A.append([sum((row[j] for row in matrix)) for j in range(K)])
        b.append(1)
    w, rank = solve(A, b)
    if w is None or w == 'underdetermined':
        return {'word': short, 'rank': rank, 'solution': w}
    weights, centers = ([], [])
    for matrix in matrices:
        wt = [sum((x * y for x, y in zip(row, w))) for row in matrix]
        if not sum(wt) == 1:
            raise ValueError('Exact invariant failed: sum(wt) == 1')
        weights.append(wt)
        centers.append(sum((x * y for x, y in zip(wt, P))))
    if not all(
        (sum((x * y for x, y in zip(row, w))) == w[i] for i, row in enumerate(M))
    ):
        raise ValueError(
            'Exact invariant failed: all((sum((x * y for x, y in zip(row, w))) == w[i] for i, row in enumerate(M)))'
        )
    if not all(
        (
            mult * centers[i] + offset == (1 << f) * centers[(i + 1) % ell]
            for i, f in enumerate(short)
        )
    ):
        raise ValueError(
            'Exact invariant failed: all((mult * centers[i] + offset == (1 << f) * centers[(i + 1) % ell] for i, f in enumerate(short)))'
        )
    return {
        'word': short,
        'rank': rank,
        'nonnegative': all((x >= 0 for wt in weights for x in wt)),
        'weights': [[str(x) for x in wt] for wt in weights],
        'centers': [str(x) for x in centers],
        'integral': all((x.denominator == 1 for x in centers)),
    }


def run():
    word = [1, 2, 1, 2, 1, 3]
    P, Q = rational_cycle(word, offset=59)
    if not (Q == 1 and P == [217, 355, 281, 451, 353, 559]):
        raise ValueError(
            'Exact invariant failed: Q == 1 and P == [217, 355, 281, 451, 353, 559]'
        )
    if not gcd(len(word), sum(word)) == 2:
        raise ValueError('Exact invariant failed: gcd(len(word), sum(word)) == 2')
    out = []
    for short in compositions(5, 3):
        rec = test(P, word, short)
        out.append(rec)
        print(rec, flush=True)
    short = [1, 2, 2]
    numerators, denominator = rational_cycle(short, offset=59)
    centers = [Fraction(p, denominator) for p in numerators]
    weights = []
    for z, f in zip(centers, short):
        feasible = None
        for inds in combinations(range(len(word)), 3):
            A = [[1] * 3, [P[i] for i in inds], [1 << word[i] for i in inds]]
            w, rank = solve(A, [1, z, 1 << f])
            if isinstance(w, list) and all((x >= 0 for x in w)):
                feasible = [Fraction(0)] * len(word)
                for i, x in zip(inds, w):
                    feasible[i] = x
                break
        if not feasible is not None:
            raise ValueError('Exact invariant failed: feasible is not None')
        weights.append(feasible)
    corrections = []
    for t, f in enumerate(short):
        raw = [Fraction(0)] * len(word)
        for i, e in enumerate(word):
            raw[(i + 1) % len(word)] = Fraction(2) ** (e - f) * weights[t][i]
        if not sum(raw) == 1:
            raise ValueError('Exact invariant failed: sum(raw) == 1')
        correction = [x - y for x, y in zip(weights[(t + 1) % len(short)], raw)]
        if not sum(correction) == 0:
            raise ValueError('Exact invariant failed: sum(correction) == 0')
        if not sum((x * y for x, y in zip(correction, P))) == 0:
            raise ValueError(
                'Exact invariant failed: sum((x * y for x, y in zip(correction, P))) == 0'
            )
        corrections.append(correction)
    repair = {
        'short': short,
        'centers': [str(x) for x in centers],
        'weights': [[str(x) for x in w] for w in weights],
        'balanced_zero_corrections': [[str(x) for x in c] for c in corrections],
        'integral': all((x.denominator == 1 for x in centers)),
    }
    print('balanced correction repair', repair, flush=True)
    return {'transport_only': out, 'repair': repair}


def main():
    from tools import Checker, evidence_parser

    evidence_parser(
        'Exact offset-59 averaging witness and all six short words.', quick=False
    ).parse_args()
    checker = Checker()
    data = run()
    rows = data['transport_only']
    checker.check(
        'all six short words have unique period-three weights',
        len(rows) == 6 and all((r['rank'] == 6 for r in rows)),
    )
    checker.check(
        'every uncorrected candidate has a negative weight and fractional center',
        all((not r['nonnegative'] and (not r['integral']) for r in rows)),
    )
    checker.check(
        'corrected center is the displayed noninteger triple',
        data['repair']['centers'] == ['1357/5', '2183/5', '1711/5']
        and (not data['repair']['integral']),
    )
    checker.check(
        'displayed nonnegative weights reproduced',
        data['repair']['weights']
        == [
            ['3/20', '0', '17/20', '0', '0', '0'],
            ['0', '3/20', '0', '17/20', '0', '0'],
            ['16/45', '7/15', '0', '0', '0', '8/45'],
        ],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
