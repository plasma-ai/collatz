"""Replay the fixed 754-bit bound without constructing or reducing a lattice."""
from fractions import Fraction as F
from pathlib import Path
import json

import stair_phase_pair as sp

HERE = Path(__file__).resolve().parent
witness = json.loads((HERE.parent / 'assets/stair_pair_754.json').read_text())
n, r, m, h, q, sign = (witness[k] for k in ('n', 'r', 'm', 'h', 'q', 'sign'))
Q = list(map(F, witness['Q']))
P = sp.P_for(Q, m, q)
sp.sl.need(P == list(map(F, witness['P'])), 'retained exact low polynomial')
sp.sl.need(len(Q) <= n + 1 and any(Q), 'nonzero witness of declared degree')
t = F(2, q)
for s in range(m, m + r):
    coefficient = sum((Q[j]*t**sp.sl.exponent(s-j) for j in range(len(Q))), F(0))
    sp.sl.need(coefficient == 0, 'all native middle coefficients cancel')
length = m + r + 2
sp.sl.need(length == witness['required_rows'] and witness['phases'] == [0, 1],
           'finite original-prefix scope')
rows = sp.pc.rows_for_depths([h+i//2 for i in range(length+1)], [1]*length, q=q, sign=sign)
result = sp.price(Q, m, r, rows, h, q, sign)
sp.sl.need(result['nonzero_determinant'], 'the two fixed forms cannot both vanish')
for form in result['forms']:
    height = max(abs(int(form['a'])), abs(int(form['b'])))
    exponent = form['V'] - witness['lower_gain']
    sp.sl.need(exponent >= 0 and height < 1 << exponent, 'exact gain exceeds 754')
output = HERE.parent / 'output'
output.mkdir(exist_ok=True)
(output / 'fixed_witness.json').write_text(json.dumps(result, indent=1) + '\n')
print('Fixed 82-row witness: nonzero determinant; both exact gains exceed 754.')
