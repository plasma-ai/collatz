"""Exact finite checks for return shortening; no asymptotic inference."""

from __future__ import annotations

from .induced_returns import pair
from .native import require
from .ordered_returns import (
    domain,
    first_returns,
    free_basis_check,
    phase_words,
    word_cell,
)


def shortcut(M, full_drop=False):
    w = ()
    cur = {z: z for z in range(3, M + 1)}
    rows = []
    while cur:
        rs = first_returns(w)
        require(free_basis_check(rs), 'return_shortening: free_basis_check(rs)')
        opts = []
        for r in rs:
            v = r + w
            require(v[: len(w)] == w, 'return_shortening: v[:len(w)] == w')
            d = cur.copy()
            for j in range(len(w), len(v)):
                d = {
                    x: y
                    for x, z in d.items()
                    if (y := pair(z, v[j])) is not None and 3 <= y <= M
                }
                if len(d) < len(cur) and (not full_drop or len(d) * 2 <= len(cur)):
                    opts.append((j + 1, len(d), v[: j + 1], d, len(r)))
                    break
            else:
                if len(d) < len(cur):
                    opts.append((len(v), len(d), v, d, len(r)))
        require(opts, 'return_shortening: opts')
        L, N, v, d, rl = min(opts, key=lambda a: (a[0], a[1]))
        require(d == domain(M, v), 'return_shortening: d == domain(M, v)')
        rows.append(
            {
                'length': len(w),
                'rank': len(cur),
                'wait': L - len(w),
                'new_rank': N,
                'full_return': rl,
                'originals': list(cur) if len(cur) <= 4 else None,
            }
        )
        w, cur = (v, d)
    return {
        'M': M,
        'halve_target': full_drop,
        'rows': rows,
        'dead_length': len(w),
        'word': ''.join(('U' if k == 1 else 'V' for k in w)),
        'phase': list(map(str, word_cell(w))),
    }


def run():
    out = [shortcut(M, mode) for M in [24, 96, 384, 1536] for mode in [False, True]]
    level = []
    for n in range(1, 10):
        good = []
        for w in phase_words(n):
            for z0 in (8, 9, 10):
                z = z0
                for k in w:
                    z = pair(z, k)
                    if z not in (8, 9, 10):
                        break
                else:
                    good.append([z0, list(w)])
        level.append([n, good])
        if not good:
            break
    require(level[-1] == [7, []], 'return_shortening: level[-1] == [7, []]')
    require(
        [9, [1, 2, 1, 1, 2, 1]] in level[-2][1],
        'return_shortening: [9, [1, 2, 1, 1, 2, 1]] in level[-2][1]',
    )
    require(
        [r['dead_length'] for r in out] == [56, 56, 56, 56, 56, 46, 61, 46],
        "return_shortening: [r['dead_length'] for r in out] == [56, 56, 56, 56, 56, 46, 61, 46]",
    )
    summary = {'shortened_rank': out, 'quotient3_plateau': level}
    return summary
