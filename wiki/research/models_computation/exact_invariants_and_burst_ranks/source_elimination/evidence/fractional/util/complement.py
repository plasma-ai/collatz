"""Exact complement of the two new heads at any finite packet window.

CRT constructs fixed positive integer examples, not one infinite orbit.
"""
from .common import OUTPUT, record_check

import json
from pathlib import Path

from . import incoming as c


def case(ell, d, tail):
    bits = 3*tail+5
    C_residue = -pow(9**ell, -1, 2**bits) % 2**bits
    binary = 2**(3*ell+1+bits)
    bres = (2**(3*ell+1)*C_residue-5)*pow(3**d, -1, binary) % binary
    # Exact valuation one for the M head; the X1 head then also has S=1.
    tres = -2*pow(4**(d+2), -1, 9) % 9
    u = c.crt(bres, binary, tres, 9)
    n = 3**d*u
    x = c.pi(n)
    c.check(c.valuation(n, 3) == d and u % 6 == 1, 'fixed original factorization')
    c.check(c.valuation(4**(d+2)*u+5, 3) == 1, 'M head valuation exactly one')
    c.check(c.valuation(96*4**d*u+33, 3) == 1, 'X1 head valuation exactly one')
    c.check(c.region(x) == 'D' and x[0] == 2 and c.inverse_d(x) is None, 'old elementary rules absent')
    original_rank = c.rho(x)
    for N in (4**(d+2)*u+5, 96*4**d*u+33):
        c.check(2*N//3 > original_rank, 'new head does not contract even strictly')
    z = x
    for clock in range(ell+tail):
        z = c.induced(z)
        c.check(c.region(z) == 'D' and z[0] == 2 and c.rho(z) > original_rank,
                ('whole induced window expands', clock+1))
    z = x
    for clock in range(1, ell+tail+2):
        z = c.quotient(z)
        m = c.rho(z)-1
        c.check(m % 3 == 1, ('later original-factor guard absent', clock))
        c.check(c.valuation(16*m+5, 3) == 1, ('even d=0 M extension has low valuation', clock))
        c.check(c.rho(z) > original_rank, ('whole Q window above original rank', clock))
    return {'ell': ell, 'd': d, 'tail': tail, 'u': u, 'n': n,
            'unit_period': 9*binary, 'head_valuations': [1, 1],
            'expanding_induced_returns': ell+tail,
            'Q_steps_without_new_head_or_forward_reduction': ell+tail+1}


def main():
    rows = [case(*args) for args in ((3, 1, 1), (3, 1, 4), (4, 3, 16), (3, 2, 64))]
    output = {'scope': 'Finite-window complement with arbitrary extension parameter; no infinite avoiding orbit.',
              'checks': c.CHECKS, 'examples': rows}
    (OUTPUT/'complement.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
