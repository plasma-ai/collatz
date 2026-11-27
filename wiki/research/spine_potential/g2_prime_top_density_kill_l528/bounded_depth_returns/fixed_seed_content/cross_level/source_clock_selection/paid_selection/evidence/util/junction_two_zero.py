"""Mixed-precision binary junction: a genuine same-row double zero."""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from cycle2_transport import make2
from arithmetic import pairs, form, record, val

def main():
    n = 695043993217074413482397858526745179
    z = n + 1
    a = make2(n, 119, 126, 0)
    b = make2(n, 126, 133, 0)
    need(a and b and a['paid'] and b['paid'], "a and b and a['paid'] and b['paid']")
    A1, E1 = (-a['A'], -a['E'])
    A2, E2 = (-b['A'], -b['E'])
    nu1, nu2 = (val(E1), val(E2))
    need(nu2 > nu1, 'nu2 > nu1')
    d1, d2 = (E1 // 2 ** nu1, E2 // 2 ** nu2)
    U, V = (2 ** (nu2 - nu1) * d2, -d1)
    lam1, lam2 = (a['paid']['scalar'], b['paid']['scalar'])
    g1, g2 = (a['full_content'], b['full_content'])
    k1, k2 = (U * lam2 * g1, V * lam1 * g2)
    end = max(a['j'] + len(a['paid']['c']), b['j'] + len(b['paid']['c']))
    c = [0] * end
    for w, t, vec in [(k1, a['j'], a['paid']['c']), (k2, b['j'], b['paid']['c'])]:
        for j, x in enumerate(vec):
            c[t + j] += w * x
    P = pairs(z, len(c) + 8)
    forms = [form(c, P, i) for i in range(6)]
    values = [x * z + y for x, y in forms]
    L = U * A1 + V * A2
    need(L % 2 and values[0] == values[1] == 0, 'L % 2 and values[0] == values[1] == 0')
    need(forms[0][0] % 2 and forms[1] == (lam1 * lam2 * L, -lam1 * lam2 * L * z), 'forms[0][0] % 2 and forms[1] == (lam1 * lam2 * L, -lam1 * lam2 * L * z)')
    first = next((i for i, x in enumerate(values) if x))
    rec = record(z, *forms[first])
    rowgcd = gcd(*c)
    need(rowgcd % 2 and all((f[0] % 2 for f in forms)), 'rowgcd % 2 and all((f[0] % 2 for f in forms))')
    reduced = [x // rowgcd for x in c]
    reduced_forms = [form(reduced, P, i) for i in range(6)]
    need(all((f[0] % 2 for f in reduced_forms)), 'all((f[0] % 2 for f in reduced_forms))')
    need(record(z, *reduced_forms[first])['primitive'] == rec['primitive'], "record(z, *reduced_forms[first])['primitive'] == rec['primitive']")
    qa = form(a['paid']['c'], P[a['j']:], 2)
    qb = form(b['paid']['c'], P[b['j']:], 2)
    need(forms[2] == tuple((k1 * x + k2 * y for x, y in zip(qa, qb))), 'forms[2] == tuple((k1 * x + k2 * y for x, y in zip(qa, qb)))')
    out = dict(n=n, z=z, inputs=[a, b], precisions=[nu1, nu2], odd_values=[d1, d2], selection=[U, V], paid_weights=[k1, k2], root_factor=L, row=c, row_gcd=rowgcd, reduced_row=reduced, forms=forms, values=values, first_nonzero=first, record=rec, price=sum(map(abs, c)), reduced_price=sum(map(abs, reduced)), next_delayed_inputs=[qa, qb])
    (HERE / 'junction_two_zero.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('same source', n, 'input precisions', nu1, nu2)
    print('selection U,V', U, V)
    print('genuine evaluated zeros', first, 'first primitive output', rec['primitive'])
    print('primitive precision', rec['precision'], 'Q', rec['Q'], float(rec['Q']))
    print('reduced full original price', out['reduced_price'])
    print('PASS paid common coefficient row, all zeros and odd leading coefficients, actual nonzero first failure, complete content')
if __name__ == '__main__':
    main()
