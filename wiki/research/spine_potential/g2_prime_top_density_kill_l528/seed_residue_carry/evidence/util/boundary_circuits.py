"""Delayed boundary circuits with full binary content and actual-source images."""
from math import gcd
from .checks import require as need
from .words import valuation as v2
from .orbit_phase import history

def check(n, a, b):
    xs, cyc = history(n, a, b, 1500)
    if cyc is not None:
        xs = xs[:cyc] + xs[cyc:] * 3
    z = [(a - 2) * x + b for x in xs]
    A, B = (1, 0)
    pre = [((a - 2) * A, b * A + B)]
    for t, x in enumerate(xs[:-1]):
        bit = x % 2
        A *= a ** bit
        B = a ** bit * B + b * (1 - bit) * 2 ** t
        pre.append(((a - 2) * A, b * A + B))
    rows = []
    T = 0
    while T < len(xs) - 2:
        if xs[T] % 2:
            T += 1
            continue
        end = T
        while end < len(xs) and xs[end] % 2 == 0:
            end += 1
        length = end - T
        if length < 3 or end + 1 >= len(xs):
            T = end
            continue
        d = length - 1
        t = T + d
        q = (1, -3, 2)
        rho = (4, 2, 1)
        need(all((sum((q[j] * z[T + h + j] for j in range(3))) == 0 for h in range(d))), 'all delayed root constraints')
        E = sum((q[j] * z[t + j] for j in range(3)))
        raw = [sum((rho[j] * q[j] * pre[t + j][i] for j in range(3))) for i in range(2)]
        expected = [2 * (a - 1) * pre[t][0], 2 * (a - 1) * pre[t][1] + 2 * (a - 3) * b * 2 ** t]
        need(raw == expected, 'exact general-map boundary image')
        need(raw[0] * n + raw[1] == 2 ** (t + 2) * E, 'original-source evaluation')
        need(sum((w * abs(x) for w, x in zip(rho, q))) == 12, 'full fixed coefficient price')
        content = gcd(*raw)
        prim = [x // content for x in raw]
        if a == 3:
            prefix_content = gcd(*pre[t])
            need(E == z[t] and E % 2 and (content == 4 * prefix_content) and (v2(content) == 2), 'ternary full content and two-bit precision debit')
            need(prim == [x // prefix_content for x in pre[t]], 'no new primitive direction')
            need(v2(prim[0] * n + prim[1]) == t, 'exact remaining binary precision')
        rows.append(dict(n=n, a=a, b=b, T=T, delay=d, price=12, raw_image=raw, full_content=content, primitive_image=prim, exact_precision=v2(prim[0] * n + prim[1])))
        T = end
    return rows

def run():
    cases=[(27,3,1),(703,3,1),(837799,3,1),(1410123943,3,1),(7,5,1),(5,3,-1),(17,3,-1)]
    cases += [((2**(k+1)-b)//a,a,b) for a,b,ks in
              [(3,1,range(3,24,2)),(3,-1,range(4,25,2)),(5,1,range(3,24,4))] for k in ks]
    rows=[r for case in cases for r in check(*case)]
    need(len(rows)==170,'complete boundary-circuit test domain')
    return dict(cases=len(rows),max_delay=max(r['delay'] for r in rows),rows=rows)
