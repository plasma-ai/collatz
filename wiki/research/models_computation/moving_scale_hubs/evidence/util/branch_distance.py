"""Complete branch-only first-meeting distance, independently replayed as pairs.
Subtract source-ancestry pairs from the statistic, not from its old identity.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from util.graph import boundary_graph
from util.pairs import odd_path


def quantities(paths, labels, H, direct=True):
    visit = Counter(v for p in paths.values() for v in p)
    s = Counter(p[0] for p in paths.values())
    if not all(n == 1 for n in s.values()):
        raise ValueError('all((n == 1 for n in s.values()))')
    ell = Counter()
    children = defaultdict(set)
    groups = defaultdict(list)
    for b, p in paths.items():
        groups[labels[b]].append(b)
        length = 0
        for i, v in enumerate(p):
            ell[v] += length
            if i + 1 < len(p):
                children[p[i + 1]].add(v)
                length += H // (1 << v.bit_length() - 1)
    masses = {a: len(bs) for a, bs in groups.items()}
    vlabels = {v: labels[b] for b, p in paths.items() for v in p}
    z = 2 * sum(
        (
            H // (1 << v.bit_length() - 1) * h * (masses[vlabels[v]] - h)
            for v, h in visit.items()
        )
    )
    anc = 2 * sum(ell[v] for v in s)
    branch = 0
    branch_vertices = 0
    for v, h in visit.items():
        if not h == s[v] + sum(visit[u] for u in children[v]):
            raise ValueError('h == s[v] + sum((visit[u] for u in children[v]))')
        if len(children[v]) >= 2:
            branch_vertices += 1
        for u in children[v]:
            branch += (
                2
                * (h - s[v] - visit[u])
                * (ell[u] + visit[u] * (H // (1 << u.bit_length() - 1)))
            )
    if not branch + anc == z:
        raise ValueError('branch + anc == z')
    count_anc = count_br = 0
    if direct:
        check_anc = check_br = 0
        for bs in groups.values():
            for i, b in enumerate(bs):
                pb = paths[b]
                for c in bs[i + 1 :]:
                    pc = paths[c]
                    index = {v: j for j, v in enumerate(pc)}
                    j = next((j for j, v in enumerate(pb) if v in index))
                    k = index[pb[j]]
                    d = 2 * sum(H // (1 << v.bit_length() - 1) for v in pb[:j] + pc[:k])
                    if j and k:
                        check_br += d
                        count_br += 2
                    else:
                        check_anc += d
                        count_anc += 2
        if not (check_br == branch and check_anc == anc):
            raise ValueError('check_br == branch and check_anc == anc')
    mu = {a: min(v for b in bs for v in paths[b]) for a, bs in groups.items()}
    G = max(masses.values(), default=0)
    if visit:
        r0 = min(visit).bit_length() - 1
        bands = H.bit_length() - 1 - r0 + int(r0 == 0)
        if 4 * z > H * bands * G**2:
            raise ValueError('largest-hub band bound fails')
    elif z or G:
        raise ValueError('nonzero empty population')
    tu_log = all(
        (g * mu[a] <= H // 2 * (H.bit_length() - 2) for a, g in masses.items())
    )
    return dict(
        TU_log_constant_one=tu_log,
        Z=str(Fraction(z, H)),
        Z_ancestry=str(Fraction(anc, H)),
        Z_branch=str(Fraction(branch, H)),
        ordered_branch_pairs=count_br,
        ordered_ancestry_pairs=count_anc,
        branch_vertices=branch_vertices,
        G=max(masses.values(), default=0),
        sources=len(paths),
        branch_bound_163_128=Fraction(branch, H) ** 128 <= (H // 2) ** 163,
    )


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
    for b in support:
        if full[b] < H:
            continue
        p, _, a = odd_path(b, H, q, c)
        if not a == full[b]:
            raise ValueError('a == full[b]')
        paths[b] = p
        labels[b] = a
    return dict(A=A, map=[q, c], selected=selected, **quantities(paths, labels, H))
