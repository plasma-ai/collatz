"""Exact primitive-word / AB endpoint-cylinder intersection search.

The endpoint cylinder of a suffix contains that of every word obtained by
prepending.  Thus disjointness from the AB inverse IFS is an exact prune.
Only a finite odd budget is asserted; no asymptotic classification is inferred.
"""
from pathlib import Path
import json
import sys
from ab_intersection import decode

def search(k):
    stack = [(1, 1, 0, 0, '')]
    result = []
    nodes = 0
    pow2 = [2 ** i for i in range(k + 1)]
    pow3 = [3 ** i for i in range(k + 1)]
    while stack:
        p, q, b, o, w = stack.pop()
        nodes += 1
        if nodes > 10000000:
            raise RuntimeError('Named finite search exceeded its 10-million-node ceiling')
        h = k - o
        if h == 0 or q * pow2[h] >= p * pow3[h]:
            continue
        stack.append((p, 2 * q, 2 * b, o, '0' + w))
        pp, qq, bb, oo = (3 * p, 2 * q, p + 2 * b, o + 1)
        rr = bb * pow(qq, -1, pp) % pp
        context = decode(rr, oo)
        if context is None:
            continue
        ww = '1' + w
        if pp > qq:
            result.append({'word': ww, 'o': oo, 'residue': rr, 'AB_context': context})
        else:
            stack.append((pp, qq, bb, oo, ww))
    return {'K': k, 'nodes': nodes, 'compatible': result}
