"""Complete odd-bounded primitive parent search at named retained endpoints.

This is a first-passage inverse search, with exact integer debt pruning.
It does not enumerate endpoints or extend the prior positive graph census.
"""
from pathlib import Path
import json
import sys
from locations import ROOT, PAID, OUT, ASSETS
from repetition_audit import path

def primitive_parents(z, k):
    stack = [(z, 1, 1, 0, '')]
    result = []
    nodes = 0
    powers2 = [2 ** i for i in range(k + 1)]
    powers3 = [3 ** i for i in range(k + 1)]
    while stack:
        y, p, q, o, w = stack.pop()
        nodes += 1
        h = k - o
        if h == 0 or q * powers2[h] >= p * powers3[h]:
            continue
        stack.append((2 * y, p, 2 * q, o, '0' + w))
        if y % 3 == 2:
            yy, pp, qq = ((2 * y - 1) // 3, 3 * p, 2 * q)
            ww = '1' + w
            if pp > qq:
                if not 0 < yy < z:
                    raise AssertionError('Exact obligation failed: 0 < yy < z')
                xs, cs, bd, ws = path(yy, len(ww))
                if not (xs[-1] == z and ws == [ww]):
                    raise AssertionError('Exact obligation failed: xs[-1] == z and ws == [ww]')
                result.append((yy, ww))
            else:
                stack.append((yy, pp, qq, o + 1, ww))
    return (result, nodes)
