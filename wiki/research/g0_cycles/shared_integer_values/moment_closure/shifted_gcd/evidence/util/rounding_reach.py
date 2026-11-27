"""All-branch first descent, with no height cap, on structured test seeds.

The node cap only limits an inconclusive search; it never certifies descent.
Every odd return is computed with arbitrary precision and checked exactly.
"""
from .support import require
import json
import sys
from collections import Counter

def odd_edges(u, multiplier=3):
    require(u > 0 and u % 2, 'rounding_reach: u > 0 and u % 2')
    a = multiplier * u
    for e in range(3, a.bit_length() + 1):
        v = a + (1 << e) - 1 >> e
        rem = (v << e) - a
        if 0 < rem < (1 << e - 1) - 1:
            ell = (v & -v).bit_length() - 1
            nxt = (v >> ell) * multiplier ** ell
            require((v << e) - multiplier * u == rem, 'rounding_reach: (v << e) - multiplier * u == rem')
            yield (nxt, e, ell, rem)

def descent(seed, cap=200000):
    color = {seed: 1}
    stack = [(seed, iter(odd_edges(seed)))]
    where = {seed: 0}
    ranks = {}
    largest = seed
    n_edges = 0
    while stack:
        u, it = stack[-1]
        try:
            v, e, ell, rem = next(it)
        except StopIteration:
            color[u] = 2
            ranks[u] = 1 + max((ranks[v] for v, *_ in odd_edges(u) if v >= seed), default=-1)
            where.pop(u)
            stack.pop()
            continue
        n_edges += 1
        largest = max(largest, v)
        if v < seed:
            continue
        if color.get(v) == 1:
            cycle = [a for a, _ in stack[where[v]:]]
            return dict(seed=seed, standing='cycle', cycle=cycle)
        if v in color:
            continue
        if len(color) >= cap:
            return dict(seed=seed, standing='open_at_node_cap', explored=len(color), max_seen=largest, frontier=v, frontier_bits=v.bit_length())
        where[v] = len(stack)
        color[v] = 1
        stack.append((v, iter(odd_edges(v))))
    return dict(seed=seed, standing='all_branches_descend_or_stop', explored=len(color), edges=n_edges, max_seen=largest, max_bits=largest.bit_length(), longest_before_descent=ranks[seed])
