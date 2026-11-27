"""Check the bounded modular phase repair without a free source refund."""
from checks import require
import json
from fractions import Fraction as F
from math import gcd
from quotient_correction import Case, dot, fixtures, orbit

def main():
    a, b, M, source_residue = (243, 128, 115, 106)
    period = next((n for n in range(1, 116) if pow(b, n, M) == 1))
    phases = [(ell, a * source_residue * pow(b, -ell, M) % M) for ell in range(1, period + 1)]
    require('period == 44', period == 44)
    print(json.dumps(dict(test='source_congruence_phases', period=period, unit_charge_phases=[ell for ell, rho in phases if rho in (1, M - 1)], phases=phases)))
    spec = next((v for v in fixtures() if v[0] == 'nested_trace'))
    name, y, a, b, M, guard, _ = spec
    ys, e = orbit(y, a, b, M, guard)
    x, c = (F(b, a), F(M, a - b))
    xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
    C = Case(name, e, ys, a, b, M, xi)
    h, K = (2, 1)
    v = [-871, 3494, -3494]
    q = C.q(v, h)
    u = F(dot(v, C.src(h)), b ** K)
    price = C.price(v, h, K)
    require('q == 1 and u.denominator == 1 and (u != 0)', q == 1 and u.denominator == 1 and (u != 0))
    rhoq = int(u) % M
    for shift in range(45):
        vv = [0] * shift + v
        hh, ell = (h + shift, h + shift + K + 1)
        require('ell <= guard and gcd(*vv) == 1', ell <= guard and gcd(*vv) == 1)
        require('all((dot(vv, row) == 0 for row in C.contact(hh, K)))', all((dot(vv, row) == 0 for row in C.contact(hh, K))))
        require('C.q(vv, hh) == b ** shift * q', C.q(vv, hh) == b ** shift * q)
        require('F(dot(vv, C.src(hh)), b ** K) == u', F(dot(vv, C.src(hh)), b ** K) == u)
        require('C.price(vv, hh, K) == price', C.price(vv, hh, K) == price)
        rho = a * y * pow(b, -ell, M) % M
        require('rho * C.q(vv, hh) % M == rhoq', rho * C.q(vv, hh) % M == rhoq)
    print(json.dumps(dict(test='exact_paid_phase_transport', windows=45, source=str(y), guard=guard, initial_h=h, K=K, primitive_content=1, original_charge_residue=rhoq, value_and_tail_each_unchanged=True, transported_q='128^shift', claimed_new_direction=False)))
if __name__ == '__main__':
    main()
