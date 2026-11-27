"""Exact native-word arithmetic for the orientation-changing clause."""
from fractions import Fraction as F
import json
from pathlib import Path

def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

def wm(word):
    a, c, h = (1, 0, 1)
    for ch in word:
        if ch == 'O':
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (a, c, h)

def play(word, x):
    path = [x]
    for ch in word:
        require(x & 1 == (ch == 'O'), 'native word')
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        path.append(x)
    return path

def word_residue(word):
    r, a, c, h = (0, 1, 0, 1)
    for ch in word:
        require((a * r + c) % h == 0, 'residue integrality')
        if (a * r + c) // h & 1 != (ch == 'O'):
            r += h
        if ch == 'O':
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (r, h)

def v3(x):
    require(x != 0, 'nonzero valuation argument')
    v = 0
    while not x % 3:
        x //= 3
        v += 1
    return v
A = 'EEEEEEOOOOOEOEOOE'
