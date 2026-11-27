"""Exact finite rational-return and mixed-cycle certificates for L1402.

Full check only. No external inputs, output files or bare assertions.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def parity(x):
    return x.numerator & 1 if isinstance(x, Fraction) else x & 1


def step(x, multiplier=3, offset=1):
    if isinstance(x, Fraction):
        if not x.denominator & 1:
            raise ValueError('Parity requires an odd rational denominator.')
        return (multiplier*x+offset)/2 if parity(x) else x/2
    return (multiplier*x+offset)//2 if parity(x) else x//2


def valuation_two(y):
    if isinstance(y, Fraction):
        if not y.denominator & 1:
            raise ValueError('Expected an odd denominator.')
        y = y.numerator
    y = abs(y)
    if not y:
        raise ValueError('A pole is not a finite valuation.')
    return (y & -y).bit_length()-1


def a(x):
    return valuation_two(x+1)


def trajectory(x, y, horizon):
    ax = ay = 0
    rows = []
    for _ in range(horizon+1):
        rows.append((x, y, ax-ay, ax, ay))
        ax += parity(x)
        ay += parity(y)
        x, y = step(x), step(y)
    return rows


def energy(row):
    x, y, d = row[:3]
    r = a(x)-a(y)
    return (d+r)**2+r*r

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    p, den, length = 2124746, 117733, 22
    anchor = Fraction(-p, den)
    cycle = trajectory(anchor, anchor+1, length)
    mu = Fraction(3**14, 2**22)
    check.check('closed rational adjacent pair', cycle[-1] == (anchor, anchor+1, 0, 14, 14))
    check.check('expanding affine fixed point',
                mu > 1 and anchor == -Fraction(10623730, 3**14-2**22))
    check.check('cycle has no pole', all(x != -1 and y != -1 for x,y,*_ in cycle))
    check.check('bounded cycle valuations',
                (max(a(row[0]) for row in cycle), max(a(row[1]) for row in cycle)) == (9,12))
    words = ('0111111111001101101000', '1111111111011000000011')
    for endpoint, word, image, constant in (
        (1817598, words[0], 2072698, 10623730),
        (1817599, words[1], 2072699, 10623730+2**22-3**14),
    ):
        x, num, const, div = endpoint, 1, 0, 1
        for j, bit in enumerate(word):
            odd = int(bit)
            check.check(f'positive word {endpoint},{j}', parity(x) == odd)
            check.check(f'rational word {endpoint},{j}', parity(cycle[j][endpoint-1817598]) == odd)
            if odd:
                num *= 3
                const = 3*const+div
            div *= 2
            x = step(x)
        check.check(f'affine return {endpoint}',
                    (num, const, div, x) == (3**14, constant, 2**22, image))
    for k in (88,176,352,704):
        b = p*pow(2**k,-1,den) % den or den
        n = (2**k*b-p)//den
        check.check(f'integral positive lift {k}', n > 0 and den*n == 2**k*b-p)
        repeats = k//88
        rows = trajectory(n,n+1,22*repeats)
        check.check(f'matched rational parity {k}', all(
            (parity(row[0]),parity(row[1])) ==
            (parity(cycle[t%22][0]),parity(cycle[t%22][1])) for t,row in enumerate(rows)))
        for r in range(repeats+1):
            x,y,d,*_ = rows[22*r]
            check.check(f'repeated exact return {k},{r}',
                        y == x+1 and d == 0 and Fraction(x)-anchor == mu**r*(Fraction(n)-anchor))
    neg = trajectory(-18,-17,100)
    check.check('mixed periods start after six', all(
        neg[t+33][0:2] == neg[t][0:2] and neg[t+33][2] == neg[t][2]+1
        for t in range(6,68)))
    check.check('mixed frequency certificate',
                neg[39][3]-neg[6][3] == 22 and neg[39][4]-neg[6][4] == 21)
    for k in (32,64,128,256):
        rows = trajectory(2**k-18,2**k-17,k)
        check.check(f'mixed positive prefix {k}', all(
            (parity(row[0]),parity(row[1])) ==
            (parity(neg[t if t < 6 else 6+(t-6)%33][0]),
             parity(neg[t if t < 6 else 6+(t-6)%33][1]))
            for t,row in enumerate(rows[:-1])))
    print('Exact rational return, affine words, four repeated lifts and mixed cycles checked.')
    print('Reservoir tails and asymptotic exclusion require the written author proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
