"""Map controls for the algebraic unit price, with exact rational arithmetic."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def source(x, word, a, c):
    z = F(x)
    for b in word[::-1]:
        z = (2 * z - c) / a if b == '1' else 2 * z
    return z


def clock(word, a):
    return F(a ** word.count('1'), 2 ** len(word))


def price(x, word, a, c):
    q = source(x, word, a, c)
    den = q.denominator
    e = 0
    while den % a == 0:
        den //= a
        e += 1
    need(den == 1, 'prime multiplier denominator')
    h = 0
    while word[:h].count('1') < e:
        h += 1
    z = source(x, word[h:], a, c)
    need(z.denominator == 1 and z > 0, 'positive first integer')
    delta = int(z.numerator % a == 0)
    k = h
    if delta:
        while word[k] != '1':
            k += 1
        k += 1
    need(word[:k].count('1') == e + delta, 'unit clearing count')
    value = clock(word, a) * F(2, a) ** (e + delta)
    need(clock(word[k:], a) == value * 2 ** (k - e - delta), 'exact price on control')
    for j in range(len(word) + 1):
        y = source(x, word[j:], a, c)
        legal = y.denominator == 1 and y.numerator % a != 0
        need(legal == (j >= k), 'unit-tail legality on control')
    return value


def control_checks():
    report = []
    for a, c in ((3, -1), (5, 1)):
        tested = 0
        for x in range(1, 21):
            if x % a == 0:
                continue
            priced = actual = F(0)
            for m in range(7):
                for bits in product('01', repeat=m):
                    word = ''.join(bits)
                    value = price(x, word, a, c)
                    y = source(x, word, a, c)
                    priced = max(priced, value)
                    if y.denominator == 1 and y.numerator % a != 0:
                        actual = max(actual, clock(word, a))
                    tested += 1
            need(priced == actual, 'finite-cap envelope equality on control')
            if a == 5 and x == 7:
                need(actual == 1, 'unit price does not manufacture a five-map gain')
        report.append({'multiplier': a, 'constant': c, 'words_checked': tested})
    for r in range(1, 9):
        word = '110' * r
        need(source(5, word, 3, -1) == 5, 'minus-cycle unit source')
        need(price(5, word, 3, -1) == F(9, 8) ** r, 'unbounded minus unit envelope')
    need(
        source(7, '1', 5, 1) == F(13, 5) and price(7, '1', 5, 1) == 1,
        'five-map fractional head clears without gain',
    )
    result = {
        'controls': report,
        'minus_cycle': '5--110-->5; E_U=(9/8)^r, unbounded',
        'five_endpoint_7': 'unit envelope=1 through cap6; all-length proof uses closed smaller-source pool',
        'scope': 'identities do not supply convergence or donors',
    }
    return result
