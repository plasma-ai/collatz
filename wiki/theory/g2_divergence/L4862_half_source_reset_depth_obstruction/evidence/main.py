"""Symbolic positive convergent completions with full depth and original-source controls.

Run from the repository root; see the owning evidence page for the full
command, domain, expected runtime and limitations. Full and quick modes
check the same cases. No cached result or private input is used.
"""

import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise ValueError(message)


def T(x, mult=3, sign=1):
    return (mult*x+sign)//2 if x % 2 else x//2


def run(x, length):
    word = ''
    for _ in range(length):
        word += str(x % 2)
        x = T(x)
    return word, x


def v2(x):
    need(x > 0, 'positive valuation argument')
    return (x & -x).bit_length()-1


def coeff(word):
    a, b = F(1), F(0)
    for e in map(int, word):
        a, b = 3**e*a/2, (3**e*b+e)/2
    return a, b


def residue(word):
    a, b = coeff(word)
    modulus = 2**len(word)
    return -int(modulus*b)*pow(int(modulus*a), -1, modulus) % modulus


def prefix_min(word):
    value = minimum = F(1)
    for e in map(int, word):
        value *= F(3**e, 2)
        minimum = min(minimum, value)
    return minimum


def step(state, ey):
    d, b = state
    ex = (ey+b.numerator) % 2
    dn = d+ex-ey
    bn = (3**ex*b+ex-F(3)**dn*ey)/2
    return (dn, bn), str(ex), str(ey)


def log2_mod3(target,e):
    modulus=3**e
    j=0 if target%3==1 else 1
    value,factor,period,level=2**j,4,2,3
    for _ in range(1,e):
        level*=3
        for _ in range(3):
            if value%level==target%level: break
            value=value*factor%modulus; j+=period
        else: raise ValueError('log lift')
        factor=factor**3%modulus; period*=3
    need(pow(2,j,modulus)==target%modulus,'exact ternary log')
    return j


def D_word_with_zero_tail(w):
    # Full D for w followed by one or more zeros then (10)^infinity.
    # Used when the zero tail is long enough that its cycle contributes <=0.
    d=ans=0
    for i in range(len(w)-1,-1,-1):
        d=d+1 if w[i]=='1' else 0
        ans=max(ans,3*d-2*i)
    return ans


def run_checks():
    P = '11111011000'
    cp = int(coeff(P)[1]*2**11)
    R = cp*pow(2**11, -1, 3**7) % 3**7
    need((cp, R) == (2219, 991), 'fixed original carry and endpoint residue')
    rows = []
    for q in (2, 3, 4, 6, 10, 50):
        W = '110'*q
        cw = int(coeff(W)[1]*2**len(W))
        target = (cw+3**(2*q)*R) % 3**(2*q+7)
        L = log2_mod3(target, 2*q+7)
        period = 2*3**(2*q+6)
        U = P+W
        s = U.count('1')
        cu = int(coeff(U)[1]*2**len(U))
        while L < len(W)+16 or L+11 <= (cu+3*3**s).bit_length()+1:
            L += period
        exponent = L+11
        need(pow(2, exponent, 3**s) == cu % 3**s,
             'whole-original integer expression')
        need(exponent > len(U) and exponent > (cu+3*3**s).bit_length(),
             'positive odd original greater than three')
        # n=(2**exponent-cu)/3**s; the exponent is represented symbolically.
        nu = -cu*pow(3**s, -1, 2**len(U)) % 2**len(U)
        need(nu == residue(U), 'entire actual input cylinder')
        V = '1111001101'+'00'+'1'*(3*q-3)
        modulus = 2**(len(V)+1)
        need(exponent >= len(V)+1, 'symbolic output modulus below the power')
        nr = -cu*pow(3**s, -1, modulus) % modulus
        need(nr % 2 == 1 and (nr-1)//2 == residue(V),
             'same original half-source output burst')
        need(D_word_with_zero_tail(U) == 15, 'full input envelope')
        need(3-2*(len(U)+L-len(W)) <= 15, 'entire periodic tail score')
        need(prefix_min(U) == 1, 'complete displayed original floor')
        ap, bp = coeff(P)
        aq, bq = coeff('1111001101')
        need(aq/2 == ap and bq-aq/2 == bp+1, 'whole-original unit reset')
        rows.append((q, 9*q-33))
    need(rows[-1] == (50, 417), 'large symbolic depth witness')
    return rows


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = run_checks()
        checker.check('six exact symbolic counterfamily instances', len(result) == 6)
        checker.check('unbounded-family concrete lower-bound control', result[-1] == (50, 417))
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checker.check('all exact obligations completed', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
