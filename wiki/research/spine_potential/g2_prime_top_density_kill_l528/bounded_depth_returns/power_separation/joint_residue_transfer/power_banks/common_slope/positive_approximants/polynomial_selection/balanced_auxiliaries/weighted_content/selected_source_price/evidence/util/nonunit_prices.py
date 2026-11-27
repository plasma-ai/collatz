"""Repair a unit-image lift by retaining all nonzero source classes.

The first nested trace cut has an exact global minimum. At the other cuts
only the real-zero reduction, full contents and displayed bounds are claimed.
"""
from checks import require
import json
from fractions import Fraction as F
from math import gcd, log
from quotient_correction import Case, Q, combine, dot, fixtures, kernel_lattice, orbit
from arithmetic import rows
from flint import fmpz_mat

def main():
    for name, y, a, b, M, guard, cuts in fixtures():
        if name == 'T1':
            continue
        ys, e = orbit(y, a, b, M, guard)
        x, c = (F(b, a), F(M, a - b))
        xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
        C = Case(name, e, ys, a, b, M, xi)
        for h, K in cuts:
            ell = h + K + 1
            qrow = [a ** (h - i) * b ** i for i in range(h + 1)]
            V = kernel_lattice(C.contact(h, K) + [qrow], h + 1)
            if not V:
                print(json.dumps(dict(case=name, h=h, K=K, real_kernel_rank=0)), flush=True)
                continue
            V = rows(fmpz_mat(V).lll())
            images = [F(dot(v, C.src(h)), b ** K) for v in V]
            require('all((z.denominator == 1 for z in images))', all((z.denominator == 1 for z in images)))
            generator = gcd(*map(int, images))
            if not generator:
                print(json.dumps(dict(case=name, h=h, K=K, real_kernel_source_zero=True)), flush=True)
                continue
            candidates = V[:]
            for i in range(len(V)):
                for j in range(i):
                    candidates += [[u + s * v for u, v in zip(V[i], V[j])] for s in (1, -1)]
            paid = []
            for v in candidates:
                if not any(v) or not dot(v, C.src(h)):
                    continue
                content = gcd(*v)
                v = [z // content for z in v]
                u = F(dot(v, C.src(h)), b ** K)
                require('u.denominator == 1 and C.q(v, h) == 0', u.denominator == 1 and C.q(v, h) == 0)
                P = C.price(v, h, K)[0]
                require('P >= abs(u) >= generator', P >= abs(u) >= generator)
                paid.append((P, v, u, content))
            P, v, u, content = min(paid)
            value_unit = xi * a / b ** ell
            reduced = value_unit > P
            lower_value_unit = F(y * a, b ** ell)
            rec = dict(case=name, h=h, K=K, ell=ell, real_kernel_rank=len(V), source_generator_real_kernel=generator, candidate_charge=int(u), candidate_price=str(P), candidate_price_float=float(P), coefficient_content_removed=content, value_unit_log=log(value_unit.numerator) - log(value_unit.denominator), every_global_minimizer_has_q_zero=reduced, q_zero_for_every_Xi_at_least_source=lower_value_unit > P, global_minimum_claimed=False, beta=v)
            if name == 'nested_trace' and (h, K) == (2, 1):
                explicit = [b * (a - b), -a * a, a * a]
                require('e[:4] == [0, 1, 1, 0]', e[:4] == [0, 1, 1, 0])
                require('len(V) == 1 and (v == explicit or v == [-z for z in explicit])', len(V) == 1 and (v == explicit or v == [-z for z in explicit]))
                require('gcd(*explicit) == 1 and u in (M, -M)', gcd(*explicit) == 1 and u in (M, -M))
                require('P == F(73769, 243) and reduced and (lower_value_unit > P)', P == F(73769, 243) and reduced and (lower_value_unit > P))
                rec.update(global_minimum_claimed=True, exact_global_minimum=str(P), source_one_class_q_residue=37, q_residue_modulus=115)
            print(json.dumps(rec), flush=True)
if __name__ == '__main__':
    main()
