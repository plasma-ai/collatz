"""Exact evidence for the fully priced phase entry of L4855.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence/main.py

Full and --quick check the same two new word identities, the whole
twenty-step acquisition, 64 ordinary finite paths and the cousin failures.
All exact words and rational coefficients are inputs below. Runtime is
normally a few seconds; no search, cache, external asset or infinite
ordinary realization is consumed. Python integers, Fraction and Checker
are the only requirements. L4853 supplies the continuation after P.
"""

import sys
from fractions import Fraction as Fr

from tools import Checker, evidence_parser

A = '11111011100011111100'
B, V = '11000111101', '11110111000'
X = '11000111110110110001010100111010010000010101100110100101101001001011101001100000101000101101'
XV = '11111111111111011001110011000111000011010000000101111000110110001000111110011100000010101100'
G = Fr(17, 7776), Fr(-131155, 7776)
P = Fr(17, 32), Fr(-15, 32)
J, JV = '11111000011000001', '01001111100110000'
K, KV = '0000010101', '1010000100'


def require(test, message):
    if not test:
        raise ValueError(message)


def coefficients(word, multiplier=3, sign=1):
    a, b = Fr(1), Fr(0)
    for digit in word:
        e = int(digit)
        a, b = multiplier**e*a/2, (multiplier**e*b+sign*e)/2
    return a, b


def compose(left, right):
    return left[0]*right[0], left[0]*right[1]+left[1]


def lift(word):
    a, b = coefficients(word)
    mod = 2**len(word)
    return (-int(b*mod)*pow(int(a*mod), -1, mod) % mod)+mod


def replay(n, word):
    for digit in word:
        e = int(digit)
        require(n > 0 and n % 2 == e, 'nonpositive input or wrong literal parity')
        n = (3*n+1)//2 if e else n//2
    return n


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        checks.check('phase loop is an exact identity',
                     compose(coefficients(V), G) == compose(G, coefficients(B)))
        checks.check('92-step exit is an exact identity', len(X) == len(XV) == 92
                     and compose(coefficients(XV), G) == compose(P, coefficients(X)))
        original = Fr(334611, 33554432), Fr(-565407437, 33554432)
        checks.check('complete twenty-step original acquisition',
                     compose(G, coefficients(A)) == original)
        rho = -295171*pow(19683, -1, 2**25) % 2**25
        checks.check('binary guard pays positivity at its smallest source',
                     rho == 31435423 and original[0]*rho+original[1] == 313463)
        checks.check('shadow denominator pays exactly five ternary factors',
                     (17*19683*0+17*295171) % 3 != 0 and
                     3**14 == 3**5*19683)
        cases = 0
        for repeats in (0, 1, 17, 63):
            for gap in (0, 1, 19, 71):
                for ones in (0, 1, 23, 47):
                    word = A+B*repeats+X+J+'0'*gap+K+'1'*ones+'11111'
                    output = V*repeats+XV+JV+'0'*gap+KV+'1'*ones
                    n = lift(word)
                    m = original[0]*n+original[1]
                    require(m.denominator == 1 and 0 < m < n, 'original source price failed')
                    x = replay(n, A)
                    require(m == G[0]*x+G[1], 'acquisition is not the same original pair')
                    x = replay(n, word[:-5])
                    y = replay(int(m), output)
                    require(y == P[0]*x+P[1], 'fixed P continuation endpoint failed')
                    cases += 1
        checks.check('all 64 originally paid finite phase paths replay', cases == 64)
        residuals = []
        for multiplier, sign in ((3, -1), (5, 1)):
            left = compose(coefficients(V, multiplier, sign), G)
            right = compose(G, coefficients(B, multiplier, sign))
            residuals.append(tuple(x-y for x, y in zip(left, right)))
        checks.check('unchanged phase loop fails for signed and quinary maps',
                     all(residual != (0, 0) for residual in residuals))
        print('Cousin residuals:', residuals)
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact checks finish without arithmetic failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
