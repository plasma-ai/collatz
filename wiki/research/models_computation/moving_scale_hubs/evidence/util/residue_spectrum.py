"""Finite averaged residue operator; exact counterexamples to its closure."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
z = sp.Symbol('z')
report = []
for q, c, r in [(3, 1, 2), (3, 1, 3), (3, -1, 2), (3, -1, 3), (5, 1, 2)]:
    M = q**r
    E, O = sp.zeros(M), sp.zeros(M)
    inv2 = pow(2, -1, M)
    for a in range(M):
        E[a, a * inv2 % M] = 1
        O[a, (q * a + c) * inv2 % M] = 1
    P = (E + O) / 2
    char = sp.factor(P.charpoly(z).as_expr())
    entry = dict(q=q, c=c, digits=r, M=M, charpoly=str(char))
    report.append(entry)
    print(entry, flush=True)

# Specific ordinary integers in the A=512 panel: the same mod-9 and
# mod-27 parent residues have distinct child residues at the same precision.
for M in [9, 27]:
    x, y = 512, 512 + M
    nx, ny = (2 * x - 1) // 3, (2 * y - 1) // 3
    if not (x % M == y % M and x % 3 == y % 3 == 2 and nx % M != ny % M):
        raise ValueError(('nonclosure test', M))
    print(
        'nonclosure',
        M,
        dict(parents=[x, y], children=[nx, ny], child_residues=[nx % M, ny % M]),
        flush=True,
    )

(OUT / 'residue_spectrum.json').write_text(json.dumps(report, indent=2) + '\n')

# Exact Dobrushin coefficients; no floating eigensolver or orbit claim.
for M in (9, 27):
    inv2 = pow(2, -1, M)
    mat = [[int(i == j) for j in range(M)] for i in range(M)]
    vals = []
    for d in range(1, 9):
        mat = [
            [
                mat[(i * inv2) % M][j] + mat[((3 * i + 1) * inv2) % M][j]
                for j in range(M)
            ]
            for i in range(M)
        ]
        overlap = min(
            sum(min(mat[i][k], mat[j][k]) for k in range(M))
            for i in range(M)
            for j in range(M)
        )
        vals.append(str(sp.Rational(2**d - overlap, 2**d)))
    print('Dobrushin', M, vals, flush=True)
for d in (1, 2, 3):
    M = 3 ** (2 * d + 1)
    inv2 = pow(2, -1, M)
    supports = []
    for start in (0, 3**d):
        S = {start}
        for _ in range(d):
            S = {y for x in S for y in ((x * inv2) % M, ((3 * x + 1) * inv2) % M)}
        supports.append(S)
    if supports[0] & supports[1]:
        raise ValueError('dimension-uniform obstruction')
    print(
        'disjoint',
        dict(d=d, M=M, starts=[0, 3**d], sizes=[len(x) for x in supports]),
        flush=True,
    )

if not (21**16 > 2**17 * 10**16 and 21**32 < 2**35 * 10**32):
    raise ValueError('relaxed exponent comparison')
print('relaxed exponent: 17/16 < log2(21/10) < 35/32, exact integer comparisons hold')
