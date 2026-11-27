"""Exact all-target prefix-span repair in one complete small count cell."""

from fractions import Fraction
from functools import reduce
import json
import math
from prefix_mixing import HERE, prefixes, numerators, primitive, canon
from common import need


def compositions(A, K):
    if K == 1:
        yield (A,)
    else:
        for a in range(1, A - K + 2):
            for rest in compositions(A - a, K - 1):
                yield ((a,) + rest)


def solve(mat, rhs):
    rows = [[Fraction(x) for x in row] + [Fraction(b)] for row, b in zip(mat, rhs)]
    m, n = (len(rows), len(mat[0]))
    r = 0
    piv = []
    for c in range(n):
        p = next((j for j in range(r, m) if rows[j][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = (rows[p], rows[r])
        v = rows[r][c]
        rows[r] = [x / v for x in rows[r]]
        for j in range(m):
            if j != r and rows[j][c]:
                v = rows[j][c]
                rows[j] = [x - v * y for x, y in zip(rows[j], rows[r])]
        piv.append(c)
        r += 1
    if any((all((x == 0 for x in row[:-1])) and row[-1] for row in rows)):
        return (None, r)
    ans = [Fraction(0) for _ in range(n)]
    for j, c in enumerate(piv):
        ans[c] = rows[j][-1]
    return (ans, r)


def cell(w):
    K, A = (len(w), sum(w))
    D, cs = numerators(w)
    g = math.gcd(D, cs[0])
    mat = [[2 ** prefixes(w, i)[t] for i in range(K)] for t in range(K)]
    rank = solve(mat, [1] * K)[1]
    rows = []
    for b in compositions(A, K):
        if canon(b) != b:
            continue
        Dt, ct = numerators(b)
        need(D == Dt, 'D == Dt')
        p = prefixes(b, 0)
        solution, r = solve(mat, [2 ** p[t] for t in range(K)])
        need(r == rank, 'r == rank')
        row = dict(
            target=b,
            rank=r,
            in_span=solution is not None,
            native_admitted=ct[0] % g == 0,
        )
        if solution is not None:
            need(sum(solution) == 1, 'sum(solution) == 1')
            need(
                sum((n * c for n, c in zip(solution, cs))) == ct[0],
                'sum((n * c for n, c in zip(solution, cs))) == ct[0]',
            )
            den = math.lcm(*(n.denominator for n in solution))
            coeff = [int(n * den) for n in solution]
            row.update(
                coefficients=coeff,
                denominator=den,
                coefficient_l1=sum((abs(n) for n in coeff)),
                unit_denominator=math.gcd(den, D) == 1,
            )
            if row['unit_denominator']:
                need(row['native_admitted'], "row['native_admitted']")
        if row['native_admitted']:
            ys = [c // g for c in ct]
            need(all((c % g == 0 for c in ct)), 'all((c % g == 0 for c in ct))')
            row.update(
                maximum=max(ys),
                minimum=min(ys),
                strict=(len(primitive(b)), max(ys)) < (len(primitive(w)), max(cs) // g)
                and len(primitive(b)) > 1,
            )
        rows.append(row)
    out = dict(
        source=w,
        K=K,
        A=A,
        D=D,
        g=g,
        forcing=D // g,
        source_maximum=max(cs) // g,
        source_minimum=min(cs) // g,
        matrix_rank=rank,
        targets=rows,
    )
    return out


if __name__ == '__main__':
    result = [cell((1, 1, 2, 2, 2, 2)), cell((1, 2, 2)), cell((1, 1, 1, 2, 2, 2, 2, 2))]
    (HERE / 'span_repair.json').write_text(json.dumps(result, indent=2))
    for r in result:
        summary = {k: v for k, v in r.items() if k != 'targets'}
        summary['target_necklaces'] = len(r['targets'])
        summary['admitted_strict'] = [t for t in r['targets'] if t.get('strict')]
        print(json.dumps(summary), flush=True)
