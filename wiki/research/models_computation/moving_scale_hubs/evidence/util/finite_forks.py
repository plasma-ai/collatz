"""Actual first-meeting mass, with finite arms and a complete future mask.

The short-arm statistic is new, not a truncation claimed equal to old energy.
Every path in these tests has a fully resolved first boundary or cycle label.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from util.graph import boundary_graph, step
from util.pairs import odd_path


def measure(paths, labels, H, cutoff, direct=True):
    incoming = defaultdict(Counter)
    groups = defaultdict(list)
    for b, p in paths.items():
        groups[labels[b]].append(b)
        for j in range(1, min(len(p), cutoff + 1)):
            incoming[p[j]][p[j - 1]] += 1
    total = 0
    terms = {}
    for v, masses in incoming.items():
        h = sum(masses.values())
        pairs = h * h - sum(m * m for m in masses.values())
        if pairs:
            terms[v] = pairs
            total += H // (1 << v.bit_length() - 1) * pairs
    largest_arm = 0 if direct else None
    if direct:
        check = 0
        local = Counter()
        for bs in groups.values():
            for i, b in enumerate(bs):
                p = paths[b]
                for d in bs[i + 1 :]:
                    q = paths[d]
                    qi = {v: j for j, v in enumerate(q)}
                    j = next((j for j, v in enumerate(p) if v in qi))
                    k = qi[p[j]]
                    if not j or not k:
                        continue
                    largest_arm = max(largest_arm, j, k)
                    if max(j, k) <= cutoff:
                        check += 2 * (H // (1 << p[j].bit_length() - 1))
                        local[p[j]] += 2
        if not check == total:
            raise ValueError('check == total')
        if not local == terms:
            raise ValueError('local == terms')
    return dict(
        W=str(Fraction(total, H)),
        ordered_pairs=sum(terms.values()),
        branch_vertices=len(terms),
        largest_branch_arm=largest_arm,
        bound_163_128=Fraction(total, H) ** 128 <= (H // 2) ** 163,
    )


def path_to_one(n, H, q, c):
    p = []
    seen = set()
    while n != 1:
        if not (0 < n < H and n not in seen):
            raise ValueError('0 < n < H and n not in seen')
        seen.add(n)
        if n % 2:
            p.append(n)
        n = step(n, q, c)
    p.append(1)
    return p


def run(A, q, c, selected):
    H = 2 * A
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    src = [
        n
        for n in range(A + 1 if selected else A // 2 + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = {ann[n] for n in src if 0 < ann[n] < A // 2}
    paths = {}
    labels = {}
    killed = {}
    for b in support:
        if full[b] >= H:
            p, _, a = odd_path(b, H, q, c)
            if not a == full[b]:
                raise ValueError('a == full[b]')
            paths[b] = p
            labels[b] = a
        elif full[b] == -1:
            killed[b] = path_to_one(b, H, q, c)
    K = 32 * (A.bit_length() - 1) + 7
    k = 0
    while 3 ** (k + 1) <= H:
        k += 1
    return dict(
        A=A,
        map=[q, c],
        selected=selected,
        sources=len(paths),
        K=K,
        modulus_depth=k,
        full=measure(paths, labels, H, H),
        finite=measure(paths, labels, H, K),
        modulus=measure(paths, labels, H, k),
        killed_one_sources=len(killed),
        killed_one=measure(killed, dict.fromkeys(killed, 1), H, K, direct=A <= 4096),
    )


def component_paths(root, H):
    stack = [root]
    vertices = set()
    while stack:
        v = stack.pop()
        if not v not in vertices:
            raise ValueError('v not in vertices')
        vertices.add(v)
        if v % 3 == 0:
            continue
        e = 1 if v % 3 == 2 else 2
        while (1 << e - 1) * v < H:
            u = ((1 << e) * v - 1) // 3
            if not (u > 0 and u % 2 and ((1 << e) * v == 3 * u + 1)):
                raise ValueError('u > 0 and u % 2 and ((1 << e) * v == 3 * u + 1)')
            stack.append(u)
            e += 2
    sources = [
        n for n in vertices if H // 2 <= n < H and n % 4 == 1 and (3 * n + 1 < 2 * H)
    ]
    support = set()
    for n in sources:
        v = n
        while H // 4 <= v < H:
            v = step(v, 3, 1)
        if 0 < v < H // 4:
            support.add(v)
    paths = {}
    labels = {}
    for b in support:
        paths[b], _, labels[b] = odd_path(b, H, 3, 1)
    return (paths, labels)
