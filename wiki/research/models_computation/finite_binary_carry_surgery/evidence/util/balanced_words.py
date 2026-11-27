"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from util.arithmetic import require
from util.seam_words import path, sccs


def returns(word, i, ell=2, kt=1):
    """Distinct endpoints of nonempty zero-weight periodic prefixes.

    The returned length is a shortest positive representative for that
    endpoint. Weight is ell*number_of_ones-kt*length.
    """
    p = len(word)
    total = ell * sum(word) - kt * p
    out = []
    h = 0
    for r in range(p):
        if total:
            if -h % total == 0:
                q = -h // total
                length = q * p + r
                if q >= 0 and length > 0:
                    out.append(((i + r) % p, length))
        elif h == 0:
            out.append(((i + r) % p, r or p))
        h += ell * word[(i + r) % p] - kt
    return out


def graph(source, target, balanced=False, ell=2, kt=1):
    p, z = (len(source), len(target))
    sw, tw = ([n % 2 for n in source], [n % 2 for n in target])
    vertices = [
        (i, j) for i, n in enumerate(source) for j, x in enumerate(target) if x < n
    ]
    ids = {v: a for a, v in enumerate(vertices)}
    g = [[] for _ in vertices]
    if balanced:
        sr = [returns(sw, i, ell, kt) for i in range(p)]
        tr = [returns(tw, j, ell, kt) for j in range(z)]
    else:
        sr = [
            [((i + ell) % p, ell)]
            if sum((sw[(i + h) % p] for h in range(ell))) == kt
            else []
            for i in range(p)
        ]
        tr = [
            [((j + ell) % z, ell)]
            if sum((tw[(j + h) % z] for h in range(ell))) == kt
            else []
            for j in range(z)
        ]
    for u, (i, j) in enumerate(vertices):
        if sw[i] == tw[j]:
            g[u].append((ids[(i + 1) % p, (j + 1) % z], ('M', 1)))
        for h, length in sr[i]:
            if (h, j) in ids:
                g[u].append((ids[h, j], ('D', length)))
        for h, length in tr[j]:
            if (i, h) in ids:
                g[u].append((ids[i, h], ('I', length)))
    return (vertices, g)


def compare(source, target, balanced=False, ell=2, kt=1):
    require(max(target) < max(source), 'Failed obligation: max(target) < max(source)')
    vertices, g = graph(source, target, balanced, ell, kt)
    comps, owner = sccs(g)
    for u, edges in enumerate(g):
        for v, label in edges:
            if label[0] != 'I' and owner[u] == owner[v]:
                keep = set(comps[owner[u]])
                walk = [(u, v, label)] + path(g, v, u, keep)
                consumed = emitted = 0
                decoded = []
                for a, b, (kind, length) in walk:
                    i, j = vertices[a]
                    decoded.append([i, j, kind, length])
                    if kind != 'I':
                        consumed += length
                    if kind != 'D':
                        emitted += length
                require(
                    consumed > 0 and consumed % len(source) == 0,
                    'Failed obligation: consumed > 0 and consumed % len(source) == 0',
                )
                require(
                    emitted > 0 and emitted % len(target) == 0,
                    'Failed obligation: emitted > 0 and emitted % len(target) == 0',
                )
                q, r = (consumed // len(source), emitted // len(target))
                require(
                    q * (ell * sum((n % 2 for n in source)) - kt * len(source))
                    == r * (ell * sum((n % 2 for n in target)) - kt * len(target)),
                    'Failed obligation: q * (ell * sum((n % 2 for n in source)) - kt * len(source)) == r * (ell * sum((n % 2 for n in target)) - kt * len(target))',
                )
                return {
                    'q': q,
                    'r': r,
                    'walk': decoded,
                    'vertices': len(vertices),
                    'edges': sum(map(len, g)),
                }
    return None
