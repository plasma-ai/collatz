"""Determine whether the retained fractional complement forces a source defect.

All arithmetic is on the same complete source. Negative 2-adic valuation of a
mixed mean is compatible with integral source coordinates when its weights
have a dyadic denominator; it is not an integrality contradiction.
"""
from shared import ROOT, OUT
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
from coupled_exact import rho


def val(x, p):
    x = F(x)
    if not x:
        return None
    n, d, v = abs(x.numerator), x.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def need(b, label):
    if not b:
        raise ArithmeticError(label)


def main():
    base = ROOT / 'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'
    words = json.loads((base / 'matched_paths/evidence/assets/words.json').read_text())
    fixtures = json.loads((base / 'evidence/assets/fixtures.json').read_text())
    witnesses = json.loads((OUT / 'coupled_exact.json').read_text())
    out = []
    for name, pads in [('run_zeros_39', words['run_zeros_39']),
                       ('square_free_179', list(map(int, fixtures['anchor_counterexample'])))]:
        h = sum(([1] * (a + 3) + [5] for a in pads), [])
        k, E = len(h), sum(h)
        D = 2**E - 3**k
        for hit in witnesses[name]['failed_complements']:
            i, j = hit['i'], hit['j']
            rot = h[i:] + h[:i]
            L = (j - i) % k
            U, V = rot[:L], rot[L:]
            u, v = F(3**L, 2**sum(U)), F(3**(k-L), 2**sum(V))
            b, d = F(43*rho(U), 2**sum(U)), F(43*rho(V), 2**sum(V))
            X, Y = F(43*rho(rot), D), F(43*rho(rot[L:]+rot[:L]), D)
            r = F(hit['r'])
            q = r*v + (1-r)*u
            p = u*v/q
            rr = r*v/q
            z0 = r*X + (1-r)*Y
            z1 = rr*Y + (1-rr)*X
            hp = (r*v*b + (1-r)*u*d)/q
            jq = r*d + (1-r)*b
            need(z1 == p*z0+hp and z0 == q*z1+jq, 'two-path equations')
            need(F(hit['P_rho'])*43 == hp*2**hit['P_counts'][1], 'native forcing complement')
            need(val(X,2) == val(Y,2) == 0, 'ordinary 2-adic source')
            # A finite ordinary integer pair obeying the same source U path
            # and these means' dyadic residues exists. Take the closed source
            # cylinder modulo enough powers of two, then its positive lift.
            B = sum(U) + max(1, -val(r,2), -val(rr,2)) + max(0, val(z0,2)) + 2
            modulus = 1 << B
            Xlift = X.numerator * pow(X.denominator, -1, modulus) % modulus
            Ylift = u*Xlift+b
            need(Ylift.denominator == 1 and Ylift > 0, 'integer path lift')
            need(val(r*Xlift+(1-r)*Ylift,2) == val(z0,2), 'same mixed initial dyadic defect')
            out.append(dict(name=name, cuts=[i,j], r=str(r), next_r=str(rr),
                            source_v2=[val(X,2),val(Y,2)],
                            source_difference_v2=val(Y-X,2),
                            weight_v2=[val(r,2),val(rr,2)],
                            mean_v2=[val(z0,2),val(z1,2)],
                            complement_numerator_v2=val(hit['P_rho'],2),
                            integer_path_lift_bits=B,
                            lift_respects_source_U=True))
    (OUT / 'partial_segment.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
