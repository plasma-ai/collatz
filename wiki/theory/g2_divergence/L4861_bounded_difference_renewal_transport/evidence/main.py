"""Exact odd-run separation and full-envelope finite controls for the renewal theorem.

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


def complete_pair(x, y):
    xs, ys = [], []
    while (x not in (1, 2)) or (y not in (1, 2)):
        need(len(xs) < 10000, 'complete finite-control history terminates')
        xs.append(x); ys.append(y)
        x, y = T(x), T(y)
    tail = len(xs)
    for _ in range(12):
        xs.append(x); ys.append(y)
        x, y = T(x), T(y)
    need(xs[tail:tail+2] == xs[tail+2:tail+4] and
         ys[tail:tail+2] == ys[tail+2:tail+4], 'exact periodic tails')
    return xs, ys, tail


def run_checks():
    positive = signed = envelopes = 0
    for p, sign in ((3, 1), (3, -1), (5, 1)):
        for x0 in range(1, 80):
            for m0 in range(1, 20):
                x, y, length = x0, x0+m0, 0
                while y % 2 and length < 20:
                    old = y-x
                    x, y = T(x, p, sign), T(y, p, sign)
                    need(F(y-x) >= F(p, 2)*old, 'positive odd-run growth')
                    length += 1; positive += 1
    for B in (1, 2, 3, 10):
        R = 1
        while 3**R <= B*2**R:
            R += 1
        for x0 in range(3*B, 3*B+80):
            for delta in range(-B, B+1):
                if not delta:
                    continue
                x, y, length = x0, x0+delta, 0
                while y % 2:
                    x, y = T(x), T(y)
                    length += 1; signed += 1
                    if length >= R:
                        need(abs(y-x) > B, 'signed separation at the threshold')
    # E and D below are complete, not truncated: once both tracks have
    # reached their verified period-two tails, positive unit cuts recur
    # every two steps. All later candidate scores decrease by four.
    for x0 in (3, 4, 5, 6, 11, 13, 27, 1819, 23547):
        for m0 in (1, 2, 3, 5):
            xs, ys, tail = complete_pair(x0, x0+m0)
            if xs[tail] == ys[tail]:
                continue
            for B in (1, 2, 5, 20):
                R = 1
                while 3**R <= B*2**R:
                    R += 1
                cuts = [t for t, (x, y) in enumerate(zip(xs, ys)) if 1 <= y-x <= B]
                need(cuts[-1]-cuts[-2] == cuts[-2]-cuts[-3] == 2,
                     'complete periodic positive-cut tail')
                gaps = [b-a for a, b in zip(cuts, cuts[1:])]
                for i, t in enumerate(cuts):
                    if t > tail+2:
                        break
                    E = max(7*gaps[j]-2*(cuts[j]-t) for j in range(i, len(gaps)))
                    D = max(3*v2(ys[u]+1)-2*(u-t) for u in range(t, len(ys)))
                    need(D <= F(48, 49)*E+F(27, 7)*R <= E+4*R,
                         'complete renewal-envelope inequality')
                    envelopes += 1
    x, y = -7, -3
    for _ in range(12):
        need(1 <= y-x <= 9, 'negative bounded positive differences')
        x, y = T(x), T(y)
    need(y == -1 and T(y) == -1, 'negative infinite output odd run')
    need(envelopes > 0, 'nonempty complete-envelope controls')
    return positive, signed, envelopes


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = run_checks()
        checker.check('positive and signed run controls', result[:2] == (4452, 2507))
        checker.check('complete periodic-envelope controls', result[2] > 0)
        print('Complete renewal-envelope comparisons:', result[2])
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checker.check('all exact obligations completed', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
