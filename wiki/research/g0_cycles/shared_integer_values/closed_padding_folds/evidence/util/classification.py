"""Complete fixed-odd-length, previous-label chart classification."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

from .shared import P, comp, core6, decode, fold, identity, require, words


def candidates(first, second):
    _, b1, c1 = row1 = comp(*map(P, first))
    _, b2, c2 = row2 = comp(*map(P, second))
    d1, d2 = 2**b1-3**row1[0], 2**b2-3**row2[0]
    delta = c2*d1-c1*d2
    require(delta != 0, 'two loops determine the chart')
    modulus = core6(delta)
    table = defaultdict(list)
    for n2 in words(row2[0], b2):
        table[n2*d1 % modulus].append(n2)
    for n1 in words(row1[0], b1):
        for n2 in table[n1*d2 % modulus]:
            lam = F(n2*d1-n1*d2, delta)
            mu = F(n1*c2-n2*c1, delta)
            if (lam > 0 and core6(lam.denominator) == core6(mu.denominator) == 1
                    and 5*lam+mu > 0):
                yield lam, mu


def following_chart(h, a, word):
    k, total, c = P(a)
    prefix = word[:k]
    require(len(prefix) == k, 'forced odd-length cut')
    ew, cw = sum(prefix), sum_word(prefix)
    lam, mu = h
    return lam*F(2)**(total-ew), F(3**k*mu+cw-lam*c, 2**ew)


def sum_word(word):
    return comp(*[(1, e, 1) for e in word])[2]


def transition(h, hh, a):
    lam, mu = h
    ll, mm = hh
    ratio, shift = ll/lam, 0
    while ratio > 1 and ratio.numerator % 2 == 0:
        ratio /= 2
        shift += 1
    while ratio < 1 and ratio.denominator % 2 == 0:
        ratio *= 2
        shift -= 1
    if ratio != 1:
        return None
    k, total, c = P(a)
    ew = total-shift
    if ew < k:
        return None
    n = lam*c+2**ew*mm-3**k*mu
    word = decode(n.numerator, k, ew) if n.denominator == 1 else None
    if word is not None:
        identity(h, hh, [a], word)
    return word


def check():
    raw, reached = 0, [0]*5
    histogram = defaultdict(int)
    best_missing = []
    for h in candidates((3,), (2, 3)):
        raw += 1
        hs = [None]*5
        hs[3] = h
        for j, a in enumerate((0, 1, 4, 2)):
            word = fold(h, (a, 3))
            if word is None:
                break
            hh = following_chart(h, a, word)
            if 5*hh[0]+hh[1] <= 0:
                break
            hs[a] = hh
            reached[j] += 1
        if any(hh is None for hh in hs):
            continue
        reached[4] += 1
        missing = [(p, a) for p, a in product(range(5), repeat=2)
                   if transition(hs[p], hs[a], a) is None]
        require(bool(missing), 'no universal previous-label construction')
        histogram[len(missing)] += 1
        if len(missing) == 2:
            best_missing.append(missing)
    require(raw == 579620 and reached == [669, 80, 5, 5, 5], 'complete candidate counts')
    require(dict(histogram) == {2: 2, 8: 1, 4: 1, 6: 1}, 'complete transition failures')
    require(best_missing == [[(0, 4), (1, 4)]]*2, 'best missing pairs')
    print('Complete previous-label classification:', raw, reached, dict(histogram), flush=True)
