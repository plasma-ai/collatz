"""Exact affine constants of the parity walls (110)^K 10."""
from checking import require, OUTPUT
from fractions import Fraction
import numpy as np

def wall_constants(K):
    word = '110' * K + '10'
    k = word.count('1')
    m = len(word)
    A, c = (1, 0)
    t = 0
    for p in word:
        if p == '1':
            A, c = (3 * A, 3 * c + 2 ** t)
        t += 1
    require(A == 3 ** k, 'A == 3 ** k')
    D = 3 ** k - 2 ** m
    return (word, k, m, c, D)
