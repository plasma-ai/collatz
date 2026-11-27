"""Counterexample search for all denominator/valuation cases of the paid bound."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
from endpoint_centers import LOCAL, price
qs = sorted({F(u, v) for u in range(-3, 4) for v in range(1, 4)})
count = 0
cases = {'binary_saturated': 0, 'ternary_saturated': 0, 'main': 0, 'naive_fails': 0}
witness = None
for M, m, N, S, q0, qk in product([1, 5], [1, 5, 7, 13], range(1, 6), range(1, 6), qs, qs):
    r = price(M, m, N, S, q0, qk)
    if r is None:
        continue
    count += 1
    if r['U2'] >= N + r['V2']:
        cases['binary_saturated'] += 1
    elif r['V3'] >= S + r['U3']:
        cases['ternary_saturated'] += 1
    else:
        cases['main'] += 1
    if r['naive_fails']:
        cases['naive_fails'] += 1
        if witness is None:
            witness = dict(M=M, m=m, N=N, S=S, q0=str(q0), qk=str(qk), data=r)
result = dict(cases=count, by_case=cases, first_naive_failure=witness)
(LOCAL / 'endpoint_lemma_check.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
