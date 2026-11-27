"""Exact normalized-denominator tests for finite equal-budget block families."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import gcd

from .block_graph import graph, rotations
from .repeated_blocks import certificate
from .transfer_checks import data, require


def smooth_part(n, base):
    result = 1
    while (common := gcd(n, base)) > 1:
        n //= common
        result *= common
    return result


def parameters(blocks, m, q):
    cs = [data(w, m)[0] for w in blocks]
    x, y = (1 << sum(blocks[0]), m ** len(blocks[0]))
    low, high = (min(cs), max(cs))
    require(low < high)
    g = reduce(gcd, (c - low for c in cs), 0)
    gs = smooth_part(g, x * y)
    qs = smooth_part(abs(q), x * y)
    effective = Fraction(abs(q) * (high - low), qs * gs)
    return dict(
        X=x,
        Y=y,
        D=x - y,
        C=cs,
        C0=low,
        g=g,
        g_smooth=gs,
        q_smooth=qs,
        H=(high - low) // g,
        effective_spread=str(effective),
        rigid=effective < max(x, y),
    )


def inspect(record):
    p = parameters(record['blocks'], record['m'], record['q'])
    q = record['q']
    ts = [
        Fraction(p['D'] * n - q * p['C0'], q * p['g'])
        for n in record['boundary_states']
    ]
    rs = {t.denominator for t in ts}
    require(len(rs) == 1, (record, ts))
    r = rs.pop()
    require(gcd(r, p['X'] * p['Y']) == 1)
    require(q * p['g'] % r == 0)
    require(all((0 <= t <= p['H'] for t in ts)))
    require(r * p['H'] <= Fraction(p['effective_spread']))
    for i, j in enumerate(record['indices']):
        c = (p['C'][j] - p['C0']) // p['g']
        a, b = (int(ts[i] * r), int(ts[(i + 1) % len(ts)] * r))
        require(p['X'] * (b - r * c) == p['Y'] * (a - r * c))
        require((a - r * c) % p['X'] == 0 and (b - r * c) % p['Y'] == 0)
        if p['rigid']:
            require(a == b == r * c)
    return dict(**p, t=[str(t) for t in ts], r=r)


def inspect_graph(blocks, m, q):
    gr = graph(blocks, m, q)
    if len(set(blocks)) == 1:
        gr['law'] = 'one block'
        return gr
    law = parameters(blocks, m, q)
    gr['law'] = law
    for cy in gr['cycles']:
        words = {e['x']: tuple(e['word']) for e in gr['edges']}
        rec = dict(
            blocks=blocks,
            m=m,
            q=q,
            boundary_states=cy['boundaries'],
            indices=[blocks.index(words[n]) for n in cy['boundaries']],
        )
        inspect(rec)
        if law['rigid']:
            require(len(cy['boundaries']) == 1)
    return gr


def run(earlier):
    generated = {
        name: inspect(earlier[name])
        for name in ('alternating', 'nonalternating_binary', 'ternary')
    }
    u, v = ((1, 2, 2), (2, 2, 1))
    local = (u + u, u + v)
    offset = certificate(local, (0, 1))
    local_offset = inspect(offset)
    require(not local_offset['rigid'])
    local_unit = inspect_graph(local, 3, 1)
    require(local_unit['law']['rigid'])
    require(not local_unit['cycles'])
    fixtures = [
        ('M5', (1, 2), 3, -1),
        ('M17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('F13', (1, 1, 5), 5, 1),
        ('F17', (1, 3, 3), 5, 1),
        ('R47', (1, 1, 1, 4), 3, 1),
        ('O47', (1, 1, 1, 4), 3, 47),
    ]
    windows = {}
    for name, w, m, q in fixtures:
        blocks = tuple(sorted({w + v for v in rotations(w)}))
        windows[name] = inspect_graph(blocks, m, q)
    seeded = {}
    for name, rec in earlier['seeded'].items():
        blocks = tuple((tuple(w) for w in rec['blocks']))
        seeded[name] = inspect_graph(blocks, rec['m'], rec['q'])
    result = dict(
        generated=generated,
        local_offset_cycle=offset,
        local_offset_law=local_offset,
        local_unit=local_unit,
        half_budget_windows=windows,
        all_seed_cuts=seeded,
    )
    return result
