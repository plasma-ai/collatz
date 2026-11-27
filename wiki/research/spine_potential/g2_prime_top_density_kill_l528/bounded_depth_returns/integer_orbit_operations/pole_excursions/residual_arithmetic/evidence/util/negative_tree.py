"""Exact first test of negative-landing scarcity after residual jumps.

Only finite cylinders are selected. No path claims an infinite integer source.
Each output odd burst is followed by one even step; at each such even step
the input bit is forced by the pole because v2(a)=-1. Fractions are exact.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from .arithmetic import need, OUT
import json

def p3(j):
    return F(3 ** j) if j >= 0 else F(1, 3 ** (-j))

def step(j, c, f):
    e = c.numerator & 1
    j1 = j + f - e
    c1 = (3 * c + 1) / 2 if e else c / 2
    if not f:
        c1 -= 103 * p3(e - j)
    need(c1.denominator & 1, 'c1.denominator & 1')
    return (j1, c1, e)

@lru_cache(maxsize=None)
def shadow(c):
    """Stop at first crossing or first negative integer, no cycle conjecture."""
    start = c
    word = ''
    while c <= -1 and c.denominator != 1:
        e = c.numerator & 1
        word += str(e)
        old_num = -c.numerator
        c = (3 * c + 1) / 2 if e else c / 2
        if c < 0:
            need(-c.numerator * 2 <= old_num, '-c.numerator * 2 <= old_num')
        need(len(word) <= (-start.numerator).bit_length(), 'len(word) <= (-start.numerator).bit_length()')
    return ('negative_integer' if c <= -1 else 'crossing', len(word), c, word)

def children(j, c):
    """All R before a crossing or clearing; include clearing boundary itself."""
    kind, length, _, _ = shadow(c)
    res = []
    for r in range(length + 1):
        j1, c1, _ = step(j, c, 0)
        res.append((r, j1, c1))
        j, c, _ = step(j, c, 1)
    return res

def main():
    summary = {'domain': '12 <= J <= 120, c* = -5,-7,-10; at most two jumps', 'levels': [], 'examples': [], 'excluded_crossed': 0}
    all_roots = [(j, cs, F(cs) - F(103, 3 ** j)) for j in range(12, 121) for cs in (-5, -7, -10)]
    for depth in range(3):
        nstates = nhits = roots_with_hit = 0
        missing = []
        for j, cs, c in all_roots:
            layer = [(j, c, ())]
            for _ in range(depth):
                new = []
                for jj, cc, path in layer:
                    if cc > -1:
                        summary['excluded_crossed'] += 1
                        continue
                    for r, j1, c1 in children(jj, cc):
                        if c1 <= -1:
                            new.append((j1, c1, path + (r,)))
                layer = new
            found = False
            for jj, cc, path in layer:
                kind, length, end, word = shadow(cc)
                nstates += 1
                if kind == 'negative_integer':
                    nhits += 1
                    found = True
                    if len(summary['examples']) < 20 and depth > 0:
                        summary['examples'].append(dict(root_J=j, cstar=cs, jumps=path, final_J=jj, pole=str(cc), clear=length, land=str(end), word=word))
            if found:
                roots_with_hit += 1
            else:
                missing.append([j, cs])
        summary['levels'].append(dict(depth=depth, states=nstates, hits=nhits, roots_with_hit=roots_with_hit, missing=missing))
        print({k: v for k, v in summary['levels'][-1].items() if k != 'missing'}, flush=True)
    need([(row['states'], row['hits'], row['roots_with_hit']) for row in summary['levels']] == [(327,3,3),(3772,49,26),(39897,391,66)], 'complete bounded jump counts')
    (OUT / 'negative_tree.json').write_text(json.dumps(summary, indent=2))
    print('examples:', summary['examples'][:4])
if __name__ == '__main__':
    main()
