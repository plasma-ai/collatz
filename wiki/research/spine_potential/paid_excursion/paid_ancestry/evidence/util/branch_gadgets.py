"""Exact short primitive inverse gadgets, at retained endpoints only.

This enumerates WORDS, not an interval of positive endpoint graphs.  The
bounded catalogue is complete by the first-passage inequality.  A short
alternative parent is counted only after its native admission is checked.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
import sys
from locations import ROOT, PAID, OUT, ASSETS
from repetition_audit import affine, path

def primitives(k):
    answer = []
    stack = [(1, 1, 0, 0, '')]
    while stack:
        p, q, b, o, w = stack.pop()
        h = k - o
        if h == 0 or q * 2 ** h >= p * 3 ** h:
            continue
        for bit in (0, 1):
            pp, qq, bb, oo = (3 * p, 2 * q, p + 2 * b, o + 1) if bit else (p, 2 * q, 2 * b, o)
            ww = str(bit) + w
            if pp > qq:
                if not (bit == 1 and Fraction(pp, qq) <= Fraction(3, 2)):
                    raise AssertionError('Exact obligation failed: bit == 1 and Fraction(pp, qq) <= Fraction(3, 2)')
                answer.append((ww, pp, qq, bb, oo, bb * pow(qq, -1, pp) % pp))
            else:
                stack.append((pp, qq, bb, oo, ww))
    return answer
