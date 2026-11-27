"""Distinct-source hitting and first-dip counts with explicit unresolved starts."""

from __future__ import annotations

from collections import Counter

from .packet import T


def trace_dip(n, q, c):
    seen = {}
    p = []
    while n not in seen and len(p) < 2000 and (n < 2**100):
        seen[n] = len(p)
        p.append(n)
        n = T(n, q, c)
    return (p, n in seen, n)


def census(q, c, B=512):
    rows = {
        (a, Y): Counter()
        for a, Y in ((256, 16), (488, 16), (4616, 28), (4616, 56))
        if a <= B
    }
    E = [0] * (B + 1)
    early = [0] * (B + 1)
    missing = [0] * (B + 1)
    unresolved = []
    for n in range(1, B + 1):
        p, done, _last = trace_dip(n, q, c)
        hit = {v: i for i, v in enumerate(p)}
        for v, t in hit.items():
            if n <= v <= B:
                E[v] += 1
                early[v] += t <= 16
        if not done:
            unresolved.append(n)
            for a in range(n, B + 1):
                missing[a] += a not in hit
        for (a, Y), row in rows.items():
            if n > a:
                continue
            if a not in hit:
                row['resolved_nonhit' if done else 'unknown_hit'] += 1
                continue
            h = hit[a]
            dip = next((i for i, v in enumerate(p) if v < Y), None)
            if dip is not None:
                row['post_dip' if dip < h else 'pre_dip'] += 1
            else:
                row['never_dip' if done else 'hit_dip_unresolved'] += 1
    out = {
        'q': q,
        'c': c,
        'B': B,
        'unresolved': len(unresolved),
        'unresolved_starts': unresolved,
        'windows': [],
        'dip': [],
    }
    A = 256
    while 2 * A <= B + 1:
        a = max(range(A, 2 * A), key=lambda x: E[x])
        out['windows'].append(
            {
                'A': A,
                'argmax_lower': a,
                'E_lower': E[a],
                'E_upper': E[a] + missing[a],
                'horizon16': early[a],
            }
        )
        A *= 2
    for (a, Y), row in rows.items():
        if not sum(row.values()) == a:
            raise ValueError('sum(row.values()) == a')
        if not unresolved:
            if not row['post_dip'] + row['pre_dip'] + row['never_dip'] == E[a]:
                raise ValueError(
                    "row['post_dip'] + row['pre_dip'] + row['never_dip'] == E[a]"
                )
        out['dip'].append(
            {
                'a': a,
                'Y': Y,
                'E_lower': E[a],
                'E_upper': E[a] + missing[a],
                'horizon16': early[a],
                'classes': dict(row),
            }
        )
    return out
