"""Exact fast arithmetic for optional discovery; final evidence uses direct sums."""

from model import core, primitive, rho

sixfree = core


def nums(word):
    w = tuple(word)
    n, s = len(w), sum(w)
    if not w or any(not isinstance(e,int) or e < 1 for e in w):
        raise ValueError('positive exponent word required')
    denominator = 2**s-3**n
    if denominator <= 0:
        raise ValueError('positive closed source required')
    values = [rho(w)]
    for e in w[:-1]:
        value, remainder = divmod(3*values[-1]+denominator, 2**e)
        if remainder or value % 2 != 1:
            raise ValueError('literal odd-step reconstruction failed')
        values.append(value)
    if 3*values[-1]+denominator != 2**w[-1]*values[0]:
        raise ValueError('cyclic reconstruction failed')
    return values, denominator


def heights(word):
    n, t, a = len(word), len(word)//2, sum(word)//2
    if n % 2 or sum(word) % 2:
        raise ValueError('even-even word required')
    return [sum(word[(i+j) % n] for j in range(t))-a for i in range(n)]
