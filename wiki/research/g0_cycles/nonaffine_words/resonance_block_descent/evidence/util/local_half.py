from block_redistribution import need
"""A nonvacuous local E-channel test, with full exact source rows."""
from first_tests import C, orbit, lag_rows, factor, TMP
from repairs import half, val
from fractions import Fraction as F
from math import gcd
import json
rows = []
for h in range(1, 6):
    w = tuple((5 if j in (0, h) else 1 for j in range(10)))
    if h == 5:
        continue
    v = half(w)
    need(v is not None, 'exact arithmetic check')
    D = 2 ** 18 - 3 ** 10
    Dh, E = (2 ** 9 - 3 ** 5, 2 ** 9 + 3 ** 5)
    cu, cv = (C(v[:5]), C(v[5:]))
    X = orbit(v)
    need(val(X[0], 5) >= 0 and val(D, 5) == 1 and (E % 5 == 0), 'exact arithmetic check')
    for row in lag_rows(v):
        if row['t'] != 1 or row['r'] != 1:
            continue
        Y = orbit(row['f'])

        def residue(x, p):
            if x.denominator % p == 0:
                return None
            return x.numerator * pow(x.denominator, -1, p) % p
        native = X[0].denominator
        native_X = orbit(v, native)
        native_Y = orbit(row['f'], native)
        rows.append(dict(w=v, D=D, Dh=Dh, E=E, cu=cu, cv=cv, full_E_cancel=(cu - cv) % E == 0, E_prime_cancellation=(cu - cv) % 5 == 0, native=native, source=list(map(str, X)), source_residues=[residue(x, 5) for x in X], lag=row, target=list(map(str, Y)), native_X=list(map(str, native_X)), native_Y=list(map(str, native_Y)), target_p_integral=val(Y[0], 5) >= 0))
out = dict(rows=rows)
(TMP / 'local_half.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=1))
