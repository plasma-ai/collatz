"""Exact finite ternary covering test with the original prefix conditioning.

Each input source residue is tested at all GE prefix endpoints up to J blocks.
Heads have at most O_j + S odd steps, any length allowed by strict gain.
No physical positivity is inferred for arbitrary ternary residues.
"""
from support import require
from pathlib import Path
import itertools
import json
import sys
import time
HERE = Path(__file__).resolve().parent
BLOCKS = ('1101110', '1110110')

def prefix_data(word):
    ans = [(0, 0, 0)]
    O = C = 0
    for j, b in enumerate(word):
        if b == '1':
            C = 3 * C + 2 ** j
            O += 1
        ans.append((j + 1, O, C))
    return ans

def gain(z, O, j, S):
    cap = O + S
    p3 = [3 ** i for i in range(cap + 1)]
    target = p3[O]
    max_even = 0
    while p3[cap] * 2 ** j > target * 2 ** (cap + max_even):
        max_even += 1
    max_even -= 1
    stack = [(z % p3[cap], cap, 0, 0, '')]
    nodes = 0
    while stack:
        z, p, o, e, word = stack.pop()
        nodes += 1
        if p3[o] * 2 ** j > target * 2 ** (o + e):
            return ((o, o + e, word[::-1]), nodes)
        if e < max_even:
            stack.append((2 * z % p3[p], p, o, e + 1, word + '0'))
        if p and z % 3 == 2:
            stack.append(((2 * z - 1) // 3 % p3[p - 1], p - 1, o + 1, e, word + '1'))
    return (None, nodes)
