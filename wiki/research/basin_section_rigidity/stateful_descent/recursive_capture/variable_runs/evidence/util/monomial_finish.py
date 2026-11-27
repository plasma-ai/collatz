"""Finite rational part of the all-depth d>=0 finishing obstruction."""
from paths import OUT, ASSETS
import json
import sys
from fractions import Fraction as F
from pathlib import Path
base = OUT
from heads import heads, forward_rational
from core import counts

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)

def patterns(weight, prefix=''):
    if weight == 0:
        yield prefix
    if weight >= 1:
        yield from patterns(weight - 1, prefix + 'u')
    if weight >= 2:
        yield from patterns(weight - 2, prefix + 'p')
rows = []
for d in range(3):
    for beta in range(2 - d, 6 - d):
        for alpha in range((2 * beta + 2 * d - 4) // 3 + 1, beta + 1):
            A = 2 - F(2) ** (d + beta - 2) / F(3) ** alpha
            for pat in patterns(beta - alpha):
                u = 0
                total = F(0)
                for i, ch in enumerate(pat):
                    u += ch == 'u'
                    total += F(4 ** i, 3 ** u)
                check(A > total, ('positive offset contradiction', d, alpha, beta, pat, A, total))
                rows.append(dict(d=d, alpha=alpha, beta=beta, pattern=pat, required=str(A), maximum=str(total)))
small = []
for B in ('up', 'uop'):
    a, b = counts(B)
    hs = heads(forward_rational(B, 0), 0)
    check(max((x[0] for x in hs)) == a, ('small second-run offset', B, hs))
    small.append(dict(B=B, heads=hs))
out = dict(rational_cases=rows, small_second_run_offsets=small, remaining_d='d>=3 excluded by beta>2d-4 and beta<=5-d', scope='negative-center monomial head plus shared-reserve cycle cash-out')
(base / 'monomial_finish.json').write_text(json.dumps(out, indent=1))
print(json.dumps(dict(rational_cases=len(rows), small_second_run_offsets=small)))
