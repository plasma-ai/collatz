"""Paid q-nonzero correction with every source-image multiple allowed.

Use a complete lift of the smallest real-evaluation image, then correct in
the entire real kernel without prescribing the source charge. Dominance
comparisons are exact. Only the first trace cut has a proved global minimum.
"""
from checks import require
import json
from fractions import Fraction as F
from math import gcd, log
from quotient_correction import Case, Q, bezout, combine, dot, fixtures, kernel_lattice, line_minimum, orbit
from arithmetic import rows
from flint import fmpz_mat, fmpq_mat

def rational_Q(v):
    return (sum(map(abs, v)) + abs(sum(v))) / 2

def project_and_round(v, V):
    if not V:
        return (v, rational_Q(list(map(F, v))))
    A = fmpq_mat(V)
    vv = fmpq_mat([[z] for z in v])
    alpha = (A * A.transpose()).solve(A * vv)
    coeff = [F(int(alpha[i, 0].p), int(alpha[i, 0].q)) for i in range(len(V))]
    real = [F(z) - sum((c * w[j] for c, w in zip(coeff, V))) for j, z in enumerate(v)]
    near = [z - sum((round(c) * w[j] for c, w in zip(coeff, V))) for j, z in enumerate(v)]
    bound = rational_Q(real) + F(sum((Q(w) for w in V)), 2)
    require('Q(near) <= bound', Q(near) <= bound)
    return (near, bound)

def main():
    for name, y, a, b, M, guard, cuts in fixtures():
        if name not in ('GE', 'nested_trace'):
            continue
        ys, e = orbit(y, a, b, M, guard)
        x, c = (F(b, a), F(M, a - b))
        xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
        C = Case(name, e, ys, a, b, M, xi)
        for h, K in cuts:
            ell = h + K + 1
            L = rows(fmpz_mat(kernel_lattice(C.contact(h, K), h + 1)).lll())
            qr = [C.q(v, h) for v in L]
            g, co = bezout(qr)
            require('g > 0', g > 0)
            v = combine(co, L)
            Vc = kernel_lattice([qr], len(L))
            V = [combine(z, L) for z in Vc]
            if V:
                V = rows(fmpz_mat(V).lll())
            require('all((C.q(w, h) == 0 for w in V))', all((C.q(w, h) == 0 for w in V)))
            initial_Q = Q(v)
            v, rounding_bound = project_and_round(v, V)
            rounded_Q = Q(v)
            for sweep in range(8):
                changed = False
                for w in V:
                    _, m, vv = line_minimum(v, w, g, 0, 0, 1)
                    if m:
                        v = vv
                        changed = True
                if not changed:
                    break
            require('C.q(v, h) == g and gcd(*v) == 1', C.q(v, h) == g and gcd(*v) == 1)
            require('all((dot(v, row) == 0 for row in C.contact(h, K)))', all((dot(v, row) == 0 for row in C.contact(h, K))))
            charge = F(dot(v, C.src(h)), b ** K)
            require('charge.denominator == 1', charge.denominator == 1)
            require('(int(charge) - a * y * g * pow(b, -ell, M)) % M == 0', (int(charge) - a * y * g * pow(b, -ell, M)) % M == 0)
            nonzero_by_residue = a * y * g % M != 0
            require('nonzero_by_residue and charge != 0', nonzero_by_residue and charge != 0)
            P, value, tail = C.price(v, h, K)
            require('P >= abs(charge)', P >= abs(charge))
            dominance = P < 2 * value
            stationary = all((line_minimum(v, w, g, 0, 0, 1)[1] == 0 for w in V))
            rec = dict(case=name, h=h, K=K, source=str(y), guard=guard, real_image_generator=g, primitive_content=1, source_charge=str(charge), nonzero_by_original_residue=True, initial_Q=str(initial_Q), Q=str(Q(v)), beta=v, rounded_Q=str(rounded_Q), full_rounding_bound=str(rounding_bound), full_price=str(P), price_log=log(P.numerator) - log(P.denominator), value=str(value), tail=str(tail), coordinate_stationary=stationary, every_q_nonzero_minimizer_has_abs_q_g=dominance, global_q_nonzero_minimum_claimed=False)
            if name == 'nested_trace' and (h, K) == (2, 1):
                require('g == 1 and len(V) == 1 and stationary and dominance', g == 1 and len(V) == 1 and stationary and dominance)
                rec['global_q_nonzero_minimum_claimed'] = True
            print(json.dumps(rec), flush=True)
if __name__ == '__main__':
    main()
