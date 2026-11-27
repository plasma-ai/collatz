"""(d) corrected: at uncovered joint-tree nodes (level 14), does some prefix admit a
NON-trivial return to -3/-4 (W differs from the formal inverse of w) without surplus?"""
import json
from fractions import Fraction as F
import shadow
from classes import det_word
from collections import Counter
def v2(d): return d.bit_length() - 1
INV = {'o': 'V', 'u': 'U', 'p': 'P'}
def returns(z, triv):
    stack = [(z, '')]; out = []
    while stack:
        x, W = stack.pop()
        if x.denominator == 1:
            if x in (-3, -4) and W != triv and W + 'V' != triv: out.append(W)
            continue
        d = v2(x.denominator)
        if abs(x+1)*2**d > 4*3**d: continue
        r = shadow.mod3(x)
        stack.append((4*x+2, W+'P'))
        if r == 0: stack.append((4*x/3, W+'U'))
        if r == 2: stack.append(((2*x-1)/3, W+'V'))
    return out
