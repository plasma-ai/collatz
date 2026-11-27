"""Exact finite arithmetic checks for the inverse transport construction."""

from fractions import Fraction
from util.common import require, shortcut


def fixed_cuts(j, v, root, even_budget=None):
    h = root['a'] - j
    b = root['b']
    c0 = Fraction(root['c'])
    require(c0.denominator == 2**h, 'full dyadic denominator')
    hits = []
    checked = 0
    for q in range(min(b, h) + 1):
        d = h - q
        if even_budget is not None and d > even_budget:
            continue
        k = b - q
        n = 3**k * v - 1
        if n <= 0:
            continue
        checked += 1
        initial = n
        word = ''
        c = Fraction(1)
        for _ in range(h):
            letter = n % 2
            word += str(letter)
            n = shortcut(n)
            c = (3*c-1)/2 if letter else c/2
        if n == root['n'] and word.count('1') == q:
            require(c == c0, 'exact fixed shadow')
            p = 2**k * v - 1
            hits.append({'k': k, 'q': q, 'd': d, 'cut': initial,
                         'canonical': p, 'smaller': p < 2**j*v-1,
                         'word': word})
    return {'checked': checked, 'hits': hits}
