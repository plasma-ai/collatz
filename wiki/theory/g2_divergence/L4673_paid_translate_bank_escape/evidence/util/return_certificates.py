"""Replay twelve retained return certificates on exact positive pd completions.

Also test the finite portion of the nonzero-state renewal estimate. A
truncated return envelope is never presented as a full-future certificate.
"""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
from core import T, d, D, depthword, A, BETA, Jless
from families import lift

R = json.loads((ASSETS / 'returns.json').read_text())
require(
    set(R)
    == {'d6', '22', '333', '44', 'gap3', '34', 'd5', 'd1', '434', 'gap2', '334', '433'},
    'complete return-certificate domain',
)
PATTERNS = {
    '22': '01101101',
    '333': '0111011101110',
    '334': '01110111011110',
    '34': '011101111',
    '433': '01111011101110',
    '434': '01111011101111',
    '44': '0111101111',
    'd5': '01111101',
    'd6': '011111101',
    'gap2': '1001',
    'gap3': '10001',
    'd1': '0101',
}
PRE = {2: [4, 2, 3, 2, 4, 3], 3: [4, 2, 3, 2, 4, 2], 4: [3, 2, 4, 3, 2, 3, 2]}
SUF = {
    2: [2, 3, 2, 4, 3, 2, 3, 3, 2, 4, 2, 3, 2, 4, 2],
    3: [3, 2, 4, 2, 3, 3, 2, 4, 3, 2, 3, 2, 4, 2],
    4: [4, 2, 3, 2, 4, 3, 2, 3, 3, 2, 4, 2, 3, 2],
}
GS = {(0, b) for b in BETA.values()}
out = []
for name, row in R.items():
    require(len(row['eps']) == len(row['eta']), 'equal input/output clocks')
    require(set(row['eps'] + row['eta']) <= {0, 1}, 'binary certificate words')
    require(
        PATTERNS[name] in ''.join(map(str, row['eps'])),
        'literal named forbidden pattern',
    )
    start, end = (row['start'], row['end'])
    pre = depthword([(q, 1) for q in PRE[start]])
    suf = depthword([(q, 1) for q in SUF[end]])
    bits = pre + row['eps'] + suf
    for mod3 in (0, 1):
        n = lift(bits, mod3)
        b = BETA[PRE[start][0]]
        yq = A * (n + 1) + b - 1
        require(yq.denominator == 1, 'return_certificates: check 32')
        y0 = int(yq)
        m = y0
        shift = 2 if PRE[start][0] == 4 else 1
        for _ in range(shift):
            m = T(m)
        require(0 < m < n and Jless(m, n), 'return_certificates: check 37')
        x, y, delta = (n, y0, 0)
        cuts = []
        ys = []
        for t in range(len(bits) + 1):
            state = (delta, b)
            if state in GS:
                cuts.append(t)
            if t == len(pre):
                require(state == (0, BETA[start]), 'return_certificates: check 44')
            if t == len(pre) + len(row['eps']):
                require(state == (0, BETA[end]), 'return_certificates: check 45')
            if len(pre) <= t < len(pre) + len(row['eps']):
                require(
                    (x % 2, y % 2)
                    == (row['eps'][t - len(pre)], row['eta'][t - len(pre)]),
                    'return_certificates: check 47',
                )
            require(
                y + 1 == A * F(3) ** delta * (x + 1) + b,
                'return_certificates: check 48',
            )
            ys.append(y)
            ex, ey = (x % 2, y % 2)
            an = A * F(3) ** (delta + ey - ex)
            b = (F(3) ** ey * b + 1 - ey - an * (1 - ex)) / 2
            delta += ey - ex
            x, y = (T(x), T(y))
        N = 3
        M = N + 1
        C = 6 * M
        require(len(cuts) > M + 1, 'return_certificates: check 56')
        gaps = [cuts[j + 1] - cuts[j] for j in range(len(cuts) - 1)]
        tested = 0
        for i in range(len(cuts) - M):
            env = max(
                (C * gaps[j] - 2 * (cuts[j] - cuts[i]) for j in range(i, len(gaps)))
            )
            for a in range(i, len(cuts) - M):
                for u in range(cuts[a], cuts[a + 1]):
                    require(
                        d(ys[u]) <= cuts[a + M] - u, 'return_certificates: check 63'
                    )
                    require(
                        4 * (3 * d(ys[u]) - 2 * (u - cuts[i])) <= 3 * env,
                        'return_certificates: check 64',
                    )
                    tested += 1
        dn, dm = (D(n), D(m))
        require(dn == 3 * PRE[start][0], 'return_certificates: check 67')
        out.append(
            dict(
                pattern=name,
                mod3=mod3,
                n=str(n),
                source=str(m),
                Dn=dn,
                Dm=dm,
                return_length=len(row['eps']),
                graph_cuts=len(cuts),
                renewal_checks=tested,
            )
        )
print(
    'literal return and renewal checks',
    len(out),
    sum((r['renewal_checks'] for r in out)),
)
print([(r['pattern'], r['mod3'], r['Dn'], r['Dm'], r['return_length']) for r in out])
(OUTPUT / 'return_certificates.json').write_text(json.dumps(out, indent=2) + '\n')
