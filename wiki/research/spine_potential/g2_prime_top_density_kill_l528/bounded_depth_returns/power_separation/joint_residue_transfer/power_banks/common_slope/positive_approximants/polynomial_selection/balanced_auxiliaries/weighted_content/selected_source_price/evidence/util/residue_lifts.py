"""Full-price lifts in q residue classes, preserving the original source.

The complete finite-index lattice is used, so q may move by any multiple of
the modulus.  Rounding and exact line minimization are upper bounds only.
No global closest-vector or infinite supplier claim is made.
"""
from checks import require
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log
from quotient_correction import Case, Q, bezout, combine, dot, fixtures, kernel_lattice, line_minimum, orbit
from arithmetic import rows
from flint import fmpq_mat, fmpz_mat

def coordinates(v, W):
    A = fmpq_mat(W)
    rhs = A * fmpq_mat([[z] for z in v])
    sol = (A * A.transpose()).solve(rhs)
    theta = [F(int(sol[i, 0].p), int(sol[i, 0].q)) for i in range(len(W))]
    require('all((sum((c * w[j] for c, w in zip(theta, W))) == z for j, z in enumerate(v)))', all((sum((c * w[j] for c, w in zip(theta, W))) == z for j, z in enumerate(v))))
    return theta

def main():
    for name, y, a, b, M, guard, cuts in fixtures():
        if name not in ('GE', 'nested_trace'):
            continue
        if '--phase' in sys.argv:
            if name != 'nested_trace':
                continue
            cuts = [(126, 112)]
        ys, e = orbit(y, a, b, M, guard)
        require('len(e) == guard', len(e) == guard)
        x, c = (F(b, a), F(M, a - b))
        xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
        C = Case(name, e, ys, a, b, M, xi)
        for h, K in cuts:
            ell = h + K + 1
            L = rows(fmpz_mat(kernel_lattice(C.contact(h, K), h + 1)).lll())
            qr = [C.q(v, h) for v in L]
            g, co = bezout(qr)
            require('g == 1', g == 1)
            t = combine(co, L)
            V = [combine(z, L) for z in kernel_lattice([qr], len(L))]
            m = M // gcd(a * y * g, M)
            require('m == 115', m == 115)
            W = C.weighted([[m * z for z in t]] + V, h, K)
            theta = coordinates(t, W)
            require('all(((m * z).denominator == 1 for z in theta))', all(((m * z).denominator == 1 for z in theta)))
            require('all((C.q(w, h) % (g * m) == 0 for w in W))', all((C.q(w, h) % (g * m) == 0 for w in W)))
            ug = [F(dot(w, C.src(h)), b ** K) for w in W]
            require('all((z.denominator == 1 for z in ug))', all((z.denominator == 1 for z in ug)))
            ug = list(map(int, ug))
            gamma = gcd(*(int(F(dot(v, C.src(h)), b ** K)) for v in L))
            image_W = gcd(*ug)
            require('image_W == lcm(gamma, M)', image_W == lcm(gamma, M))
            basis_prices = [C.price(w, h, K)[0] for w in W]
            radius_bound = sum(basis_prices, F(0)) / 2
            require('radius_bound >= F(image_W, 2)', radius_bound >= F(image_W, 2))
            A, T = (xi * a / b ** ell, c / F(a) ** K)
            den = lcm(A.denominator, T.denominator)
            AA, TT = (int(A * den), int(T * den))
            rho = a * y * g * pow(b, -ell, M) % M
            for residue in sorted({1, pow(rho, -1, M)}):
                delta = [residue * z - round(residue * z) for z in theta]
                v = [residue * z - sum((round(residue * tj) * w[j] for tj, w in zip(theta, W))) for j, z in enumerate(t)]
                exact_round_bound = sum((abs(z) * p for z, p in zip(delta, basis_prices)))
                rounded_price = C.price(v, h, K)[0]
                require('rounded_price <= exact_round_bound <= radius_bound', rounded_price <= exact_round_bound <= radius_bound)
                require('C.q(v, h) % M == residue', C.q(v, h) % M == residue)
                for sweep in range(6):
                    changed = False
                    for w in W:
                        q, qw = (C.q(v, h), C.q(w, h))
                        _, shift, vv = line_minimum(v, w, q, qw, AA, TT)
                        if shift:
                            v = vv
                            changed = True
                    if not changed:
                        break
                raw_q = C.q(v, h)
                raw_charge = F(dot(v, C.src(h)), b ** K)
                require('raw_q % M == residue and raw_charge.denominator == 1', raw_q % M == residue and raw_charge.denominator == 1)
                require('int(raw_charge) % M == rho * residue % M != 0', int(raw_charge) % M == rho * residue % M != 0)
                content = gcd(*v)
                require('content > 0', content > 0)
                v = [z // content for z in v]
                q = C.q(v, h)
                charge = F(dot(v, C.src(h)), b ** K)
                require('charge.denominator == 1 and charge != 0 and (q != 0)', charge.denominator == 1 and charge != 0 and (q != 0))
                require('all((dot(v, row) == 0 for row in C.contact(h, K)))', all((dot(v, row) == 0 for row in C.contact(h, K))))
                require('gcd(*v) == 1', gcd(*v) == 1)
                price, value, tail = C.price(v, h, K)
                require('price >= abs(charge) and price <= rounded_price / content', price >= abs(charge) and price <= rounded_price / content)
                if name == 'GE' and (h, K, residue) == (11, 6, 53):
                    require('rho == 102 and q == 168 and (charge == 1)', rho == 102 and q == 168 and (charge == 1))
                    require('content == 1 and price < 2 < 13', content == 1 and price < 2 < 13)
                    coarse_upper = F((y + 1) * a * abs(q), b ** ell) + F(Q(v), a ** K)
                    require('price <= coarse_upper < 2', price <= coarse_upper < 2)
                rec = dict(case=name, source=str(y), guard=guard, h=h, K=K, rank=len(L), real_image_generator=g, modulus=m, residue=residue, source_residue=rho * residue % M, source_image_generator=gamma, coset_lattice_image=image_W, half_basis_bound=str(radius_bound), half_basis_floor=str(F(image_W, 2)), exact_rounding_bound=str(exact_round_bound), rounded_price=str(rounded_price), primitive_divisor=content, raw_q=str(raw_q), q=str(q), source_charge=str(charge), Q=str(Q(v)), beta=v, value=str(value), tail=str(tail), full_price=str(price), price_log=log(price.numerator) - log(price.denominator), sweeps=sweep + 1, global_minimum_claimed=False)
                print(json.dumps(rec), flush=True)
if __name__ == '__main__':
    main()
