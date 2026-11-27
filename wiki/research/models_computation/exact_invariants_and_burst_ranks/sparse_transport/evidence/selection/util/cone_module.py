"""Exact module checks for qualitative cone existence and its height control."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import random

import sympy as sp

import positive_cone as pc

b = pc.b
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
X = sp.Symbol('X')


def poly(coeffs):
    return sp.Poly.from_list(list(reversed(coeffs)), X, domain=sp.QQ)


def degree(row):
    return max(p.degree() for p in row)


def lead(row):
    d = degree(row)
    return max(i for i in range(2) if row[i].degree() == d)


def module_basis(bits, order):
    ep = poly(bits[:order])
    rows = [[ep, poly([1])], [sp.Poly(X**order, X, domain=sp.QQ), poly([0])]]
    operations = 0
    while lead(rows[0]) == lead(rows[1]):
        hi = int(degree(rows[1]) >= degree(rows[0]))
        lo = 1-hi
        k = lead(rows[hi])
        factor = sp.Poly((rows[hi][k].LC()/rows[lo][k].LC())*X**(degree(rows[hi])-degree(rows[lo])), X, domain=sp.QQ)
        before = 2*degree(rows[hi])+lead(rows[hi])
        rows[hi] = [rows[hi][j]-factor*rows[lo][j] for j in range(2)]
        b.m.require(2*degree(rows[hi])+lead(rows[hi]) < before, 'row-reduction progress')
        operations += 1
    determinant = rows[0][0]*rows[1][1]-rows[1][0]*rows[0][1]
    b.m.require(determinant == sp.Poly(-X**order, X, domain=sp.QQ), 'unchanged polynomial module determinant')
    b.m.require(sum(degree(row) for row in rows) == order, 'row degrees sum to contact order')
    for p,q in rows:
        err = q*ep-p
        b.m.require(all(err.nth(i) == 0 for i in range(order)), 'module row has full contact')
        common = p.gcd(q)
        b.m.require(common == sp.Poly(X**common.degree(), X, domain=sp.QQ), 'row gcd is a monomial')
    return rows, operations


def exact_equal_values(pairs, q, order):
    """An explicit integer cone construction, without claiming good height."""
    for (qu, pu), (qv, pv) in combinations(pairs, 2):
        d = max(len(qu), len(pu), len(qv), len(pv))-1
        scale = q.denominator**d
        vals = [scale*b.polynomial_value(v, q) for v in (qu, pu, qv, pv)]
        b.m.require(all(v.denominator == 1 for v in vals), 'evaluation denominator cleared')
        uq, up, vq, vp = map(int, vals)
        if uq*vp-vq*up == 0:
            continue
        aa, bb = vp-vq, uq-up
        den = pc.linear(qu, qv, aa, bb)
        num = pc.linear(pu, pv, aa, bb)
        hit = pc.candidate(den, num, q, order)
        b.m.require(hit is not None and hit['qval'] == hit['pval'], 'explicit equal positive evaluations')
        return hit
    return None


def main():
    rng = random.Random(126503)
    bits = [1]+[rng.randrange(2) for _ in range(63)]
    patterns = dict(random=bits, thue_morse=[1-i.bit_count()%2 for i in range(64)],
                    periodic=[1 if i%3 in (0,1) else 0 for i in range(64)])
    module_checks = []
    for name, seq in patterns.items():
        for r in (1,2,4,8,12,16):
            order, d = 3*r+1, 2*r
            rows, operations = module_basis(seq, order)
            ds = [int(degree(row)) for row in rows]
            rank_two = max(ds) <= d
            if rank_two:
                det = rows[0][0].eval(b.Q)*rows[1][1].eval(b.Q)-rows[1][0].eval(b.Q)*rows[0][1].eval(b.Q)
                b.m.require(det != 0, 'balanced basis evaluates with rank two')
            else:
                p,q = rows[ds.index(min(ds))]
                b.m.require(min(ds) <= r, 'unbalanced basis gives a low-degree rational fit')
                common = p.gcd(q)
                pp, qq = p.exquo(common), q.exquo(common)
                b.m.require(qq.nth(0) != 0, 'reduced rational fit has a unit at zero')
                b.m.require(all((qq*poly(seq[:order])-pp).nth(i) == 0
                                for i in range(order-common.degree())), 'reduced fit has stated contact')
            module_checks.append(dict(pattern=name, r=r, order=order, degrees=ds,
                                      rank_two=rank_two, operations=operations))
    digits = b.control_digits(64)
    control = []
    for r in (1,2,3,4,5,6,8,10,12,16):
        pairs = pc.forms(digits, r)
        hit = pc.choose(pairs, b.Q, 3*r+1)
        construction = 'basis or small two-row combination'
        if hit is None:
            hit = exact_equal_values(pairs, b.Q, 3*r+1)
            construction = 'equal-value construction'
        if hit is None:
            images = [(b.polynomial_value(den, b.Q), b.polynomial_value(num, b.Q))
                      for den,num in pairs]
            b.m.require(any(qv != 0 for qv,pv in images), 'empty control cone has a nonzero image')
            b.m.require(all(pv == -b.A*qv for qv,pv in images), 'control cone image is the negative target line')
            rows, operations = module_basis(digits, 3*r+1)
            ds = [int(degree(row)) for row in rows]
            b.m.require(min(ds) <= r and max(ds) > 2*r, 'empty control cone has an unbalanced module')
            p,q = rows[ds.index(min(ds))]
            if r == 4:
                eq = poly([1,-1,-1,0,1])
                ep = poly([2*b.B-b.A, -(b.A-b.B), -b.B, b.A-b.B])
                b.m.require(p*eq == q*ep, 'explicit degree-four rational control fit')
                b.m.require(ep+b.A*eq == poly([-b.B,b.A])*poly([-2,-1,1,1]),
                            'explicit negative target factorization')
                err = eq*poly(digits[:13])-ep
                b.m.require(all(err.nth(i) == 0 for i in range(13)), 'explicit thirteen-digit contact')
            control.append(dict(r=r, empty=True, degrees=ds, operations=operations,
                                rational_P=[str(p.nth(i)) for i in range(degree([p,q])+1)],
                                rational_Q=[str(q.nth(i)) for i in range(degree([p,q])+1)]))
            print('same-base control', r, 'empty cone', ds, flush=True)
            continue
        qval, pval = F(hit['qval']), F(hit['pval'])
        integer = b.A**hit['degree']*(-b.A*qval-pval)
        precision = 63*hit['order']
        b.m.require(integer.denominator == 1 and integer < 0, 'same-base control signed integer')
        b.m.require(integer.numerator % 2**precision == 0, 'same-base control divisibility')
        bound = b.A**(hit['degree']+1)*hit['norm']
        b.m.require(2**precision <= abs(integer) <= bound, 'same-base cone height obstruction')
        hit['r'] = r
        hit['construction'] = construction
        hit['norm_bits'] = hit['norm'].bit_length()
        hit['target_adjusted_surplus_bits'] = precision-(bound-1).bit_length()
        control.append(hit)
        print('same-base control', r, hit['norm_bits'], hit['target_adjusted_surplus_bits'], construction, flush=True)
    (OUTPUT / "cone_module.json").write_text(json.dumps(dict(module_checks=module_checks,
                                                        same_base_control=control, checks=b.m.CHECKS), indent=2)+'\n')
    print('checks', b.m.CHECKS, flush=True)


if __name__ == '__main__':
    main()
