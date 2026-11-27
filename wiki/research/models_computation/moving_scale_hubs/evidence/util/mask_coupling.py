"""First test of a conditional negative-covariance supplier for fork mass.

Inputs are actual ordinary integers and complete first exits. The tested
averaging inequality is a proposed supplier, not an assumed independence law.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from util.graph import boundary_graph, step


def table(A, q, c, selected=True):
    H = 2 * A
    K = 32 * (A.bit_length() - 1) + 7
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    src = [
        n
        for n in range(A + 1 if selected else A // 2 + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = {ann[n] for n in src if 0 < ann[n] < A // 2}
    incoming = defaultdict(Counter)
    for b in support:
        v = b
        seen = set()
        odd = []
        while 0 < v < H and v not in seen:
            seen.add(v)
            if v % 2:
                odd.append(v)
                if len(odd) >= K + 1:
                    break
            v = step(v, q, c)
        for j in range(1, len(odd)):
            incoming[odd[j]][odd[j - 1]] += 1
    B = {
        v: sum(cs.values()) ** 2 - sum(x * x for x in cs.values())
        for v, cs in incoming.items()
    }
    rows = []
    for depth in range(4):
        mod = q**depth
        cells = defaultdict(lambda: [0, 0, 0, 0])
        for v in range(1, H, 2):
            cell = (v.bit_length() - 1, v % mod)
            cs = cells[cell]
            f = int(full[v] >= H)
            cs[0] += 1
            cs[1] += f
            cs[2] += B.get(v, 0)
            cs[3] += f * B.get(v, 0)
        expectation = Fraction()
        actual = Fraction()
        positive = Fraction()
        negative = Fraction()
        witnesses = []
        for (r, res), (n, m, b, z) in sorted(cells.items()):
            mean = Fraction(m * b, n)
            diff = Fraction(z) - mean
            expectation += mean / (1 << r)
            actual += Fraction(z, 1 << r)
            if diff > 0:
                positive += diff / (1 << r)
                witnesses.append(
                    dict(
                        shell=r,
                        residue=res,
                        modulus=mod,
                        count=n,
                        exiting=m,
                        total_mass=b,
                        exiting_mass=z,
                        discrepancy=str(diff),
                        nonzero=[
                            dict(v=v, B=B[v], exits=full[v] >= H)
                            for v in sorted(B)
                            if B[v] and v.bit_length() - 1 == r and (v % mod == res)
                        ],
                    )
                )
            else:
                negative -= diff / (1 << r)
        if not actual == expectation + positive - negative:
            raise ValueError('actual == expectation + positive - negative')
        rows.append(
            dict(
                A=A,
                map=[q, c],
                selected=selected,
                depth=depth,
                actual=str(actual),
                prediction=str(expectation),
                positive_discrepancy=str(positive),
                negative_discrepancy=str(negative),
                bad_cells=len(witnesses),
                first_witness=witnesses[0] if witnesses else None,
            )
        )
    return rows
