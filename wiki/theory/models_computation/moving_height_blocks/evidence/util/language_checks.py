"""Rebuild specified finite first tests of two expanding native languages.

The experiment uses one explicit lift per word. Capped answers remain
undecided. This code does not claim coverage of longer words or other lifts.
"""
from fractions import Fraction

from .blocks import require
from .credit_checks import step
from .exact_inverse import query


def coefficients(word):
    A = C = 0
    for a in word:
        C = 3*C+(1 << A)
        A += a
    return A, C


def native(word):
    A, C = coefficients(word)
    modulus = 1 << (A+1)
    residue = ((1 << A)-C)*pow(3**len(word), -1, modulus) % modulus
    x = residue+modulus*10**6
    points = [x]
    n = x
    for a in word:
        n, actual = step(n)
        require(a == actual, 'full native language word')
        points.append(n)
    require((n << A) == 3**len(word)*x+C, 'full native language carry')
    return x, n, points


def replay_hit(word, x, y, answer):
    p, depth = answer[1:3]
    n, incoming = p, []
    while n != y:
        require(n != 1 and len(incoming) < depth, 'incoming hit within reported depth')
        n, a = step(n)
        incoming.append(a)
    A, C = coefficients(word)
    B, E = coefficients(incoming)
    denominator = (1 << A)*3**len(incoming)
    slope = Fraction((1 << B)*3**len(word), denominator)
    intercept = Fraction((1 << B)*C-(1 << A)*E, denominator)
    require(slope*x+intercept == p < x, 'unchanged original affine price')
    require(len(incoming) <= len(word), 'same-depth language hit')


def experiment(alphabet, maxletters, cap):
    live, rows, payments = [()], [], []
    for k in range(1, maxletters+1):
        next_live = []
        counts = {'hit':0, 'none':0, 'undecided':0}
        for prefix in live:
            for bit in (0, 1):
                bits = prefix+(bit,)
                word = sum((alphabet[b] for b in bits), ())
                x, y, points = native(word)
                small = next((i for i, n in enumerate(points) if n < x), None)
                answer = (('hit', points[small], len(word)-small, 0)
                          if small is not None else query(y, len(word), x, cap=cap))
                counts[answer[0]] += 1
                if answer[0] == 'hit':
                    replay_hit(word, x, y, answer)
                    payments.append(bits)
                else:
                    next_live.append(bits)
        rows.append(counts)
        print(f'  language length {k}: {counts}', flush=True)
        live = next_live
    return rows, live, payments


def checks():
    nine = ((1, 2), (2, 1))
    large = ((1, 1, 1, 2, 1, 1, 4), (1, 1, 1, 2, 1, 2, 3))
    require([Fraction(3**len(w), 1 << sum(w)) for w in nine] == [Fraction(9,8)]*2,
            '9/8 alphabet multiplier')
    require([Fraction(3**len(w), 1 << sum(w)) for w in large] == [Fraction(2187,2048)]*2,
            '2187/2048 alphabet multiplier')
    rows, live, paid = experiment(nine, 14, 30000)
    require(paid == [(1,), (0,1), (0,0,1)], 'early ordinary language payments')
    require(rows[-1] == {'hit':0, 'none':2048, 'undecided':0}, 'complete specified length-14 panel')
    require(all(bits[:3] == (0,0,0) for bits in live), 'unpaid tested language prefix')
    rows, live, paid = experiment(large, 8, 30000)
    require(paid == [(0,)*k+(1,) for k in range(6)], 'early switch payments')
    require(rows[6] == {'hit':0, 'none':0, 'undecided':2}, 'length seven remains undecided')
    require(rows[7] == {'hit':0, 'none':0, 'undecided':4}, 'length eight remains undecided')
    require(len(live) == 4, 'retain capped cases as unresolved')
