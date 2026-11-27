"""Exact finite checks for the construction and certificates in L3534.

Both coefficient sets, M=1,7,12345, and widths 4,8,16,32,64,128.
The proof, not this finite grid, establishes the all-width result.
"""

from itertools import combinations
from math import prod
import sys

from tools import Checker, evidence_parser


def v2(n):
    if not n:
        raise ValueError('valuation of zero')
    return (abs(n) & -abs(n)).bit_length() - 1


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)

    def require(label, condition):
        if not checker.check(label, condition):
            checker.finish()
            raise ValueError(label)

    count = 0
    for M in (1, 7, 12345):
        for w in (4, 8, 16, 32, 64, 128):
            k = w.bit_length() + 1
            modulus, period = 1 << k, 1 << (k-2)
            for positive in (False, True):
                coefficients = (1, 5) if positive else (1, -1)
                table = {}
                for a in range(period):
                    for c in coefficients:
                        residue = c * pow(3, a, modulus) % modulus
                        require('unit representatives distinct', residue not in table)
                        table[residue] = (c, a)
                require('unit coverage', set(table) == set(range(1, modulus, 2)))
                terms, clocks, exponents, cs = [M], [], [], []
                total = M
                for _ in range(w):
                    b = v2(total)
                    c, a = table[-(total >> b) % modulus]
                    term = c * 3**a * 2**b
                    if total + term == 0:
                        a += period
                        term = c * 3**a * 2**b
                    require('nonzero new total', total + term != 0)
                    total += term
                    terms.append(term)
                    clocks.append(b)
                    exponents.append(a)
                    cs.append(c)
                    require('new precision', v2(total) >= b+k)
                V, E, P = v2(total), max(exponents), prod(abs(c) for c in cs)
                require('strict clocks', clocks[0] == 0 and all(b<c for b, c in zip(clocks, clocks[1:])))
                partial = M
                for term, b in zip(terms[1:], clocks):
                    require('exact prefix certificate', v2(partial) == b)
                    partial += term
                require('final sum', partial == total and total != 0)
                require('width and envelope', V >= w*k and E < 2*period <= 2*w)
                require('product and signs', (P <= 5**w and all(t>0 for t in terms)) if positive else P == 1)
                require('height includes all charges', max(map(abs, terms)) <= M*P*3**E*2**V)
                if w <= 8:
                    for size in range(1, len(terms)+1):
                        for subset in combinations(terms, size):
                            require('nonzero subsum', sum(subset) != 0)
                count += 1
                print(f'M={M}, w={w}, positive={positive}: V={V}, E={E}; certified')
    require('full declared grid', count == 36)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
