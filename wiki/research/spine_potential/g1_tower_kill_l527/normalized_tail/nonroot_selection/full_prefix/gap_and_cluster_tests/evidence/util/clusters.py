"""Binary cohort defect and a completely paid mixed quadratic control.

The fixed positive source is retained within each finite tested cluster.
Sources vary across d; no H1 bank is asserted.
"""
from fractions import Fraction as F
from math import gcd, log2
from flint import fmpz_mat
from tools import Checker
import json
import contextlib
import sys

CHECKER = Checker(quiet=True)


def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise AssertionError(message)


def lg(q):
    q = F(q)
    return log2(q.numerator) - log2(q.denominator)


def val2(n):
    check(n != 0, 'valuation is finite')
    return (abs(n) & -abs(n)).bit_length() - 1


def main():
    rows = fmpz_mat([[2, 0, 1], [3, 2, 1], [3, -2, 1]])
    check(rows.det() == -4, 'quadratic span determinant')
    check(list(rows.snf().entries()) == [1, 0, 0, 0, 1, 0, 0, 0, 4],
          'cyclic binary index four')
    for t in range(-30, 31):
        for D in range(2, 203, 4):
            check((2*t-2*(t*t+D)) % 4 == 0, 'all admissible quadratic generators retain B=2A modulo four')
    for d in (4, 8, 12):
        i = d*d
        J = i+d
        p, qstep = 3**d, 2**(d+1)
        h = p-qstep
        aend, qend = p**J, qstep**J
        bend = (aend-qend)//h
        M = ((qend-bend)*pow(aend, -1, 2*qend)) % (2*qend)
        check(M > 0 and M % 2 == 1, 'positive odd bank for the entire finite cluster')
        ordinary_seed = 2**d * M - 1
        state = ordinary_seed
        for _ in range(J):
            check(val2(state+1) == d, 'literal reset depth')
            for _ in range(d):
                check(state % 2 == 1, 'literal odd letter')
                state = (3*state+1)//2
            check(state % 2 == 0, 'literal final even letter')
            state //= 2
            check(state % 2 == 1, 'reset is odd')
        N = (d+1)*i
        a, q = p**i, 2**N
        b = (a-q)//h
        r = M % q
        check((a*r+b) % q == 0, 'complete original source residue')
        t = (b+a*r)//q
        multiplier = 1 if t % 2 else 2
        A, B, C = multiplier, -2*multiplier*t, multiplier*(t*t+a*a)
        beta = (A-2*C+B//2)//2
        gamma = (A-2*C-B//2)//2
        alpha = 3*C-A
        reconstructed = [sum(c*int(rows[j,k]) for j,c in enumerate((alpha,beta,gamma))) for k in range(3)]
        check(reconstructed == [A,B,C], 'literal integer combination of P0,P1,Pminus1')
        raw = [A*a*a, 2*A*a*b+B*a*q, A*b*b+B*b*q+C*q*q]
        expected = [multiplier*a*a, -2*r*multiplier*a*a,
                    (r*r+q*q)*multiplier*a*a]
        check(raw == expected, 'mixed quadratic in unchanged original X')
        content = gcd(*raw)
        check(content == multiplier*a*a, 'complete binary and odd coefficient content')
        G = [z//content for z in raw]
        check(G == [1,-2*r,r*r+q*q], 'primitive positive quadratic')
        value = G[0]*M*M+G[1]*M+G[2]
        check(value == (M-r)**2+q*q, 'same-bank value')
        E = F(2**val2(value), sum(abs(z) for z in G))
        narrow_bound = 2*(h*h+2)*F(q,a)**2
        check(F(1,2) <= E <= 2, 'uniform bounded mixed gain')
        check(narrow_bound < F(1,2) <= E, 'narrow local-family decay does not extend to mixed combinations')
        print(json.dumps(dict(d=d, start=i, length=d, N=N, sigma=d*i,
                              bank=str(M), ordinary_seed=str(ordinary_seed), r=str(r), binary_multiplier=multiplier,
                              primitive_coefficients=list(map(str,G)),
                              value_v2=val2(value), E=str(E), logE=lg(E),
                              narrow_log_bound=lg(narrow_bound))), flush=True)
    with contextlib.redirect_stdout(sys.stderr):
        return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
