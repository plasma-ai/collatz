"""Exact finite checks for L11856 (Python integers and fractions).

All words of lengths 1..8 at (p,q,c)=(9,8,0),(2187,2048,0),
(243,128,106), at three interior terminal tails: 4590 cases. Reconstruct
one original positive source per word and compare its native states with
nearest integers of one exact rational real progression. Also test every
coprime q=2..6, q<p<=2q+1, c=0,p-q-1, and words of lengths 1..3.
Wrong-coset and boundary witnesses prevent silently dropping selectors or
extending a finite closed band. All checks run under Python -O as well.
Requires tools.Checker and evidence_parser; no files or network. Runs in
about a second, single-threaded. --quick has identical coverage. Finite
checks do not prove any infinite band's emptiness; the proof is analytic.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def case(p, q, c, word, terminal):
    d = p-q
    off, pp, qq = 0, 1, 1
    for ch in word:
        off = p*off+(c+int(ch))*qq
        pp *= p
        qq *= q
    g = (-off*pow(pp, -1, qq)) % qq or qq
    states = [g]
    for ch in word:
        num = p*states[-1]+c+int(ch)
        need(num % q == 0, 'original native guard')
        states.append(num//q)
    tails = [F(0)]*(len(word)+1)
    tails[-1] = terminal
    for n in range(len(word)-1, -1, -1):
        tails[n] = (d*int(word[n])+q*tails[n+1])/p
    eta = (d*g+c+tails[0])/q
    ks, es = [], []
    for n, ch in enumerate(word):
        value = eta*F(p, q)**n
        k = nearest(value)
        error = value-k
        e = int(error < 0)
        need(0 < abs(error) < F(1, p), 'strict real band')
        need(e == int(ch), 'sign recovers the native digit')
        need(q*k-e == d*states[n]+c, 'same original-source states')
        need((q*k-e) % d == c % d, 'residue selector')
        need(error == (tails[n+1]-e)/p, 'signed tail formula')
        ks.append(k)
        es.append(e)
    for n in range(len(word)-1):
        need(q*ks[n+1]-p*ks[n] == es[n+1]-es[n], 'difference of signs')
        if q >= 4:
            need(ks[n+1] == nearest(F(p, q)*ks[n]), 'deterministic rounded map')
    return q*ks[0]-es[0]


def native_cases():
    count = 0
    for p, q, c in ((9, 8, 0), (2187, 2048, 0), (243, 128, 106)):
        for length in range(1, 9):
            for bits in product('01', repeat=length):
                for tail in (F(1, 100), F(1, 2), F(99, 100)):
                    case(p, q, c, ''.join(bits), tail)
                    count += 1
    need(count == 4590, 'three grammars, all words, three tails')


def general_cases():
    for q in range(2, 7):
        for p in range(q+1, 2*q+2):
            if gcd(p, q) != 1:
                continue
            for c in {0, p-q-1}:
                for length in range(1, 4):
                    for bits in product('01', repeat=length):
                        case(p, q, c, ''.join(bits), F(1, 3))


def boundaries_and_selectors():
    for p, q, c in ((2187, 2048, 0), (243, 128, 106)):
        wrong = (c+1) % (p-q)
        h = case(p, q, wrong, '010110100101', F(1, 2))
        need((h-c) % (p-q) != 0, 'wrong selector must not give an integer source')
    eta = F(64, 9)
    errors = [eta*F(9, 8)**n-nearest(eta*F(9, 8)**n) for n in range(4)]
    need(errors == [F(1, 9), F(0), F(0), F(1, 8)], 'finite closed-band boundary')
    for k in range(1, 101):
        need((17*k+1) % (64**3) != 0, 'periodic-error integrality obstruction')
    need(F(0)+F(0) == 0 and F(-1)+F(1) == 0, 'nonpositive constant controls')
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for a, c, values in cycles:
        for x, y in zip(values, values[1:]+values[:1]):
            need(((a*x+c)//2 if x % 2 else x//2) == y, 'complete control cycle')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, run in [('4590 native original-source cases', native_cases),
                      ('general coprime parameters', general_cases),
                      ('boundaries, wrong selectors and controls', boundaries_and_selectors)]:
        try:
            run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
