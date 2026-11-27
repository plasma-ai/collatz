"""Search complete bounded-ratio inverse components by one shared ternary root.
Beam search is a discovery tool; each saved finished component is fully replayed.
The beam neither supplies a universal estimate nor samples independent branches.
"""

from __future__ import annotations

from util.branch_distance import quantities
from util.graph import step
from util.pairs import odd_path


def replay(r, den):
    mod = 3 ** r['depth']
    res = int(r['residue'])
    if res % 2 == 0:
        res += mod
    H = 1 << 2 * mod.bit_length() + 30
    v0 = res + (4 * H // 5 - res) // (2 * mod) * (2 * mod)
    a = (3 * v0 + 1) // 2
    if not H <= a < 3 * H // 2:
        raise ValueError('H <= a < 3 * H // 2')
    stack = [v0]
    vertices = set()
    while stack:
        v = stack.pop()
        if not v not in vertices:
            raise ValueError('v not in vertices')
        vertices.add(v)
        if not den * v > H:
            raise ValueError('den * v > H')
        if v % 3 == 0:
            continue
        e = 1 if v % 3 == 2 else 2
        while (1 << e - 1) * v < H:
            u = ((1 << e) * v - 1) // 3
            if not ((1 << e) * v - 1) % 3 == 0:
                raise ValueError('((1 << e) * v - 1) % 3 == 0')
            stack.append(u)
            e += 2
    if not len(vertices) == r['nodes']:
        raise ValueError("len(vertices) == r['nodes']")
    src = [
        n for n in vertices if H // 2 <= n < H and n % 4 == 1 and (3 * n + 1 < 2 * H)
    ]
    support = set()
    for n in src:
        v = n
        while H // 4 <= v < H:
            v = step(v, 3, 1)
        if 0 < v < H // 4:
            support.add(v)
    paths = {}
    labels = {}
    for b in support:
        p, _, a1 = odd_path(b, H, 3, 1)
        if not a1 == a:
            raise ValueError('a1 == a')
        paths[b] = p
        labels[b] = a
    out = quantities(paths, labels, H)
    if not (
        out['sources'] >= r['sources']
        and out['ordered_branch_pairs'] >= 2 * r['branch_pairs']
    ):
        raise ValueError(
            "out['sources'] >= r['sources'] and out['ordered_branch_pairs'] >= 2 * r['branch_pairs']"
        )
    return dict(
        **r,
        den=den,
        H=str(H),
        H_bits=H.bit_length() - 1,
        root=str(v0),
        exit=str(a),
        odd_vertices=len(vertices),
        actual=out,
    )
