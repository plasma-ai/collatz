"""Check the complete finite certificate for L11177's cubic Rudin bound.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L11177_rudin_cubic_values/evidence/main.py

Exact Python integers and python-flint check one retained 15 by 15 matrix:
all 2700 coefficient contacts, determinant at one, degrees, norms, C and
the strict ratio thresholds. Allow a few seconds. No quick mode, external
input, network, discovery search or cached result is used. The infinite
valuation bound and relation-rank argument are in the accompanying proof.
Every rejected obligation fails also under python -O.
"""
from pathlib import Path
import json
import math

from flint import fmpz_mat
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
CHECK = Checker(quiet=True)
C = 125110743590438054476567530594814350072229970960215396764713490807022943740318120270341261767791259306075884276138188911562312432381986537182984402894848


def require(label, condition):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def multiply(x, y, size):
    out = [0]*size
    for i, a in enumerate(x):
        for j, b in enumerate(y[:size-i]):
            out[i+j] += a*b
    return out


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((BASE/'assets/basis.json').read_text())
    require('declared complete parameters',
            (data['order'], data['degree'], data['total_degree']) == (180,12,4))
    monomials = [(i, s-i) for s in range(5) for i in range(s,-1,-1)]
    require('all fifteen monomials', data['monomials'] == [list(m) for m in monomials])
    basis = data['basis']
    require('matrix shape', len(basis) == 15 and all(len(row) == 15 for row in basis))
    require('integer coefficients and degree ceilings', all(
        len(poly) == 13 and all(type(x) is int for x in poly)
        for row in basis for poly in row))

    R = [1]*180
    S = [1]*180
    for j in range(1,180):
        if j % 2:
            R[j], S[j] = S[j//2], -S[j//2]
        else:
            R[j] = S[j] = R[j//2]
    require('sign-valued coefficients', set(R+S) == {-1,1})
    require('both functional equations', all(
        R[2*j] == S[2*j] == R[j]
        and R[2*j+1] == S[j] and S[2*j+1] == -S[j]
        for j in range(90)))
    one = [1]+[0]*179
    RP, SP = [one], [one]
    for _ in range(4):
        RP.append(multiply(RP[-1],R,180))
        SP.append(multiply(SP[-1],S,180))
    series = [multiply(RP[i],SP[j],180) for i,j in monomials]
    for i,row in enumerate(basis):
        for k in range(180):
            residual = sum(row[h][l]*series[h][k-l]
                           for h in range(15) for l in range(min(k,12)+1))
            require(f'row {i} contact {k}', residual == 0)
    determinant = int(fmpz_mat([[sum(p) for p in row] for row in basis]).det())
    require('nonzero complete determinant at one',
            determinant != 0 and determinant == int(data['determinant']))
    norms = [sum(abs(x) for p in row for x in p) for row in basis]
    require('complete row norms', norms == data['norms'])
    require('exact coefficient constant', math.prod(sorted(norms)[-12:])
            == C == int(data['largest_twelve_product']))
    require('full denominator degree', 12*12+3+4+4 == 155)
    for p,q in [(243,128),(9,8),(2187,2048)]:
        require(f'strict threshold at {p}/{q}', q**180 > p**155)
    require('three-halves threshold fails', 2**180 <= 3**155)
    for source,a,b,period in [(5,3,-1,3),(17,3,-1,11),(13,5,1,7),(17,5,1,7)]:
        x = source
        tape = []
        for _ in range(period):
            tape.append(x % 2)
            x = (a*x+b)//2 if x % 2 else x//2
        require(f'complete positive control cycle {source},{a},{b}', x == source)
        require(f'no Rudin or complementary control phase {source},{a},{b}', all(
            any(tape[(j+shift) % period] != (1+sign*coefficients[j])//2
                for j in range(180))
            for shift in range(period) for coefficients in (R,S) for sign in (-1,1)))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
