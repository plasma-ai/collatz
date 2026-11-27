"""First test of phase selection coupled to the complete source image.

Only exact image generators and LOWER price bounds are reported; this is
not a weighted upper bound or an infinite selection assertion.
"""
from checks import require
import json
from fractions import Fraction as F
from math import gcd, log
from quotient_correction import Case, bezout, combine, dot, fixtures, kernel_lattice, orbit

def main():
    name, y, a, b, M, guard, _ = next((v for v in fixtures() if v[0] == 'nested_trace'))
    ys, e = orbit(y, a, b, M, guard)
    x, c = (F(b, a), F(M, a - b))
    xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
    C = Case(name, e, ys, a, b, M, xi)
    h = 126
    for K in range(100, 128):
        ell = h + K + 1
        require('ell <= guard', ell <= guard)
        L = kernel_lattice(C.contact(h, K), h + 1)
        if not L:
            print(json.dumps(dict(h=h, K=K, ell=ell, rank=0, branch='zero_lattice')), flush=True)
            continue
        qr = [C.q(v, h) for v in L]
        ur = [F(dot(v, C.src(h)), b ** K) for v in L]
        require('all((z.denominator == 1 for z in ur))', all((z.denominator == 1 for z in ur)))
        ur = list(map(int, ur))
        g, co = bezout(qr)
        gamma = gcd(*ur)
        if not g:
            print(json.dumps(dict(h=h, K=K, ell=ell, rank=len(L), branch='real_zero', source_image=gamma)), flush=True)
            continue
        u0 = dot(co, ur)
        real_kernel = kernel_lattice([qr], len(L))
        delta = gcd(*(dot(z, ur) for z in real_kernel))
        if delta:
            rem = u0 % delta
            floor = min(rem, delta - rem)
        else:
            floor = abs(u0)
        value_floor = xi * a * g / F(b) ** ell
        require('u0 % M == a * y * g * pow(b, -ell, M) % M', u0 % M == a * y * g * pow(b, -ell, M) % M)
        require('delta % M == 0', delta % M == 0)
        unit_source_feasible = gamma != 0 and ((u0 - gamma) % delta == 0 or (u0 + gamma) % delta == 0 if delta else abs(u0) == gamma)
        print(json.dumps(dict(h=h, K=K, ell=ell, rank=len(L), q_generator=str(g), source_image=str(gamma), real_kernel_source_image=str(delta), minimum_abs_source_at_minimum_abs_q=str(floor), source_generator_feasible_at_minimum_abs_q=unit_source_feasible, value_floor_log=log(value_floor.numerator) - log(value_floor.denominator), lower_bound_only=True)), flush=True)
if __name__ == '__main__':
    main()
