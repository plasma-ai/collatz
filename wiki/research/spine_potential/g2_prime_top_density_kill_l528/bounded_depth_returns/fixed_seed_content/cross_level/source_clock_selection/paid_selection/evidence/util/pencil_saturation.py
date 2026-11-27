"""Exact paid saturation of a synchronized two-row pencil at one source."""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from synchronized import make
from arithmetic import pairs, form, val, lift

def saturation(n, i, j, r, p=None, m=1, maker=make):
    z = n + 1
    left, right = (maker(n, i, j, r), maker(n, i, j, r + 1))
    need(left and right and left['paid'] and right['paid'], "left and right and left['paid'] and right['paid']")
    A, E = (-left['A'], -left['E'])
    As = -right['A']
    beta = (As - A) // 2
    need(beta > 0 and beta % 2 and (As - A == 2 * beta), 'beta > 0 and beta % 2 and (As - A == 2 * beta)')
    nu = val(E)
    d = E // 2 ** nu
    if p is None:
        q = 2 ** nu // z
        candidates = [a for a in range(max(1, q - 3), q + 5) if a % 2]
        p = min(candidates, key=lambda a: abs(a) + abs(2 ** nu - z * a))
    need(p % 2 and m % 2 and (gcd(p, m) == 1), 'p % 2 and m % 2 and (gcd(p, m) == 1)')
    S = beta * m
    t = (d * p - m * A) // 2
    h1, h2 = (S - t, t)
    lam0 = beta * d
    target = (p, 2 ** nu * m - z * p)
    need(h1 + h2 == S and S % 2, 'h1 + h2 == S and S % 2')
    need(h1 * A + h2 * As == lam0 * p, 'h1 * A + h2 * As == lam0 * p')
    need(S * E == lam0 * 2 ** nu * m, 'S * E == lam0 * 2 ** nu * m')
    u, v = (left['paid'], right['paid'])
    lam1, lam2 = (u['scalar'], v['scalar'])
    g1, g2 = (left['full_content'], right['full_content'])
    c = [h1 * lam2 * g1 * a + h2 * lam1 * g2 * b for a, b in zip(u['c'], v['c'])]
    P = pairs(z, j + len(c) + 1)[j:]
    root, out = (form(c, P, 0), form(c, P, 1))
    lam = lam1 * lam2 * lam0
    need(out == tuple((lam * a for a in target)), 'out == tuple((lam * a for a in target))')
    need(gcd(*out) == lam, 'gcd(*out) == lam')
    need(root[0] % 2 and root[0] * z + root[1] == 0, 'root[0] % 2 and root[0] * z + root[1] == 0')
    need(out[0] * z + out[1] and val(out[0] * z + out[1]) == nu, 'out[0] * z + out[1] and val(out[0] * z + out[1]) == nu')
    row_gcd = gcd(*c)
    need(row_gcd % 2 == 1, 'row_gcd % 2 == 1')
    selection_gcd = gcd(h1, h2)
    primitive_selection = (h1 // selection_gcd, h2 // selection_gcd)
    reduced = [a // row_gcd for a in c]
    reduced_root = form(reduced, P, 0)
    reduced_out = form(reduced, P, 1)
    need(reduced_root[0] % 2 and reduced_root[0] * z + reduced_root[1] == 0, 'reduced_root[0] % 2 and reduced_root[0] * z + reduced_root[1] == 0')
    need(reduced_out == tuple((lam // row_gcd * a for a in target)), 'reduced_out == tuple((lam // row_gcd * a for a in target))')
    need(lam % row_gcd == 0 and gcd(*reduced_out) == lam // row_gcd, 'lam % row_gcd == 0 and gcd(*reduced_out) == lam // row_gcd')
    direct = lift(z, j, *target)
    need(direct and direct['floor'] <= nu, "direct and direct['floor'] <= nu")
    Q = Fraction(2 ** nu, sum(map(abs, target)))
    eta = Fraction(abs(out[0] * z + out[1]), z * sum(map(abs, out)))
    need(Q == Fraction(z, m) * eta, 'Q == Fraction(z, m) * eta')
    result = dict(n=n, z=z, i=i, j=j, r=r, beta=beta, odd_evaluation=d, nu=nu, target=target, Q=Q, quality_float=float(Q), source_ratio=Q / z, coefficients=(h1, h2), inner_scalar=lam0, scalar=lam, root=root, raw=out, row=c, row_gcd=row_gcd, primitive_selection=primitive_selection, selection_cost=sum(map(abs, primitive_selection)), reduced_row=reduced, reduced_scalar=lam // row_gcd, direct_lift=direct, price=sum(map(abs, c)), reduced_price=sum((abs(a // row_gcd) for a in c)), inputs=[left, right], eta=eta)
    return result

def main():
    n = 695043993217074413482397858526745179
    rows = [saturation(n, 126, 133, 1)]
    for p, m in [(1, 1), (3, 1), (5, 3), (-7, 5), (125337, 1)]:
        rows.append(saturation(n, 126, 133, 1, p, m))
    (HERE / 'pencil_saturation.json').write_text(json.dumps(rows, indent=2, default=str) + '\n')
    best = rows[0]
    old = best['inputs'][0]
    D = abs(old['E']) // 2 ** (old['j'] + 1)
    w = val(D, 3)
    u = D // (2 ** val(D) * 3 ** w)
    best_bound = Fraction(best['z'], u)
    need(best['Q'] > best_bound, "best['Q'] > best_bound")
    print('nu', best['nu'], 'target', best['target'])
    print('Q', str(best['Q']), 'Q_float', float(best['Q']))
    print('old upper bound with G=1 and full ternary capture', str(best_bound), float(best_bound))
    print('old 6-free u', u, 'ratio to old bound', float(best['Q'] / best_bound))
    print('coefficients', best['coefficients'])
    print('primitive selection coefficients', best['primitive_selection'])
    print('selection cost', best['selection_cost'])
    print('full row price', best['price'])
    print('reduced row price', best['reduced_price'])
    print('direct L4915 price', best['direct_lift']['price'])
    print('full output scalar', best['scalar'])
    print('PASS: every target is a genuine paid first failure at the SAME source and anchor; complete gcd, both coordinates and all coefficients checked')
if __name__ == '__main__':
    main()
