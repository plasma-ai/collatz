"""Finite author evidence for L11058's explicit rational block family.

Run from repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence/main.py

Reconstructs k=10,100,1000; verifies closure, minimum, valley count,
geometric occupancy and uniform constants. Exact integers/gmpy2 rationals,
a few seconds, no files written. The proof supplies the infinite family.
"""

import gmpy2 as g

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
P0, Q0, R0 = g.mpz(3)**27, g.mpz(265188496472939), g.mpz(2)**43
P1, Q1, R1 = 3*P0, g.mpz(660012150190657), 2*R0
BLOCKS = ((P0, Q0, R0), (P1, Q1, R1))


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def phases(order):
    pn, rn, numerator = g.mpz(1), g.mpz(1), g.mpz(0)
    for bit in order:
        p, q, r = BLOCKS[bit]
        numerator, pn, rn = p*numerator+q*rn, p*pn, r*rn
    D = rn-pn
    need(D > 0, 'positive conductor')
    values = [numerator]
    for bit in order:
        p, q, r = BLOCKS[bit]
        z = p*values[-1]+q*D
        need(z % r == 0, 'exact rational numerator transport')
        values.append(z//r)
    need(values[-1] == values[0], 'closed rational source')
    return values[:-1], D


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    lam, kap = g.mpq(P0, R0), g.mpq(P1, R1)
    rho = lam*kap
    f = g.mpq(Q0, R0-P0)
    c = (kap*g.mpq(Q0, R0)+g.mpq(Q1, R1))/(rho-1)
    need(0 < lam < 1 < rho and kap > 1 and f > 0 and c > 0,
         'expanding pair and contracting A constants')
    maximum = (f+lam**2*c)/(1-lam**2)
    beta = lam**5*(f+c)*(1-1/rho)/(1-lam**4)
    need(maximum > 0 and beta > 0, 'positive uniform constants')
    for k, expected_J in ((10, 31), (100, 287), (1000, 2843)):
        d0 = 1
        while rho**k*lam**d0 >= 1:
            d0 += 2
        need(d0 == 1 or rho**k*lam**(d0-2) >= 1, 'least odd contraction exponent')
        d = d0+2
        order = [0, 1]*k+[0]*d
        J = len(order)
        need(J == expected_J and J % 2 == 1, 'explicit odd block word length')
        values, D = phases(order)
        s = g.mpq(min(values), D)
        total_slope = rho**k*lam**d
        need(lam**4 <= total_slope < lam**2, 'uniform total-slope interval')
        z = (f+total_slope*c-(f+c)*lam**d)/(1-total_slope)
        need(g.mpq(values[0], D) == z, 'exact closed starting value')
        need(s == lam*z+g.mpq(Q0, R0) and s > f, 'minimum is after first A')
        valleys = sum(values[i] < values[i-1] and values[i] < values[(i+1) % J]
                      for i in range(J))
        need(valleys == k, 'exact strict valley count')
        need(values[0] % D != 0, 'tested source omits ordinary S')
        need(s <= maximum and s-f >= beta, 'uniform minimum bounds')
        scale = g.mpz(2)**80
        low = sum(min(values)*scale//value for value in values)
        geometric = (1+1/lam)/(1-1/rho)+(s/(s-f))/(1-lam)
        uniform = (1+1/lam)/(1-1/rho)+(maximum/beta)/(1-lam)
        need(g.mpq(low+J, scale) <= geometric <= uniform,
             'certified occupancy is below geometric and uniform bounds')
        need(geometric < g.mpq(563, 20), 'three displayed geometric bounds below 28.15')
    print('Three exact bounded-occupancy and growing-valley controls passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
