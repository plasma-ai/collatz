"""Complete least-residue search below 2^64, capped beyond a first violation."""
import json
from .common import require
from .local_checks import HERE, in_d, replay

D = (2, 3)

def dfs(B, sign=1, Tcap=None):
    """Yield (T, r) for every node with representative below B.

    sign=+1: least positive representative r.  sign=-1: control, the
    representative r-2^T of largest value below zero, reported as |.|.
    """
    stack = [(0, 0, 0, 0)]
    prof = {}
    hits = []
    nodes = 0
    while stack:
        T, O, r, z = stack.pop()
        nodes += 1
        p3 = 3 ** O
        for d in D:
            m = 1 << d + 1
            k = ((1 << d) - z) * pow(p3, -1, m) % m
            r2 = r + (k << T)
            z2 = z + p3 * k
            T2 = T + d + 1
            if Tcap is not None and T2 > Tcap:
                continue
            if sign == 1:
                if r2 >= B or z2 < 4:
                    continue
                rep = r2
            else:
                rep = (1 << T2) - r2
                if r2 >= B and rep >= B:
                    continue
            zn = 3 ** d * z2 + 2 ** d >> d + 1
            stack.append((T2, O + d, r2, zn))
            if sign == 1:
                if T2 not in prof or r2 < prof[T2]:
                    prof[T2] = r2
                if r2 < 1 << T2 and T2 >= 2 * (r2.bit_length() - 1):
                    hits.append((r2, T2))
            elif rep >= 4 and rep < B:
                if T2 not in prof or rep < prof[T2]:
                    prof[T2] = rep
                if T2 > 2 * rep.bit_length():
                    hits.append((rep, T2))
    return (prof, hits, nodes)

def check():
    profile, hits, nodes = dfs(1 << 64, 1, Tcap=132)
    require(not hits, 'no 2-logarithm hits below 2^64')
    require(all(r**163 > (1 << (100*t)) for t,r in profile.items()),
            'exact 163/100 inequality at every prefix time')
    require(nodes == 720095 and max(profile) == 87, 'complete DFS scope')
    brute = 0
    for r in range(4, 1 << 18, 4):
        if not in_d(r):
            continue
        _, f, _, _ = replay(r)
        require(r**163 > (1 << (100*f)), 'direct ordinary exit-time bound')
        brute += 1
    records = json.loads((HERE/'ordinary_roots.json').read_text())
    for row in records:
        r = row['root']
        accepted, exit_time, word, _ = replay(r)
        require(exit_time == row['exit_time'], 'record exit time')
        require(row['word_including_exit'].startswith(word)
                and len(row['word_including_exit']) == len(word)+1, 'record word')
        require(r**163 > (1 << (100*exit_time)), 'record rational bound')
        if r == 136674472:
            require((accepted, exit_time, word) == (41,44,'323222322323'),
                    'accepted versus exit convention')
    require(brute == 49152 and len(records) == 30, 'direct and record scope')
    return dict(bound_bits=64,nodes=nodes,maximum_prefix_time=max(profile),
                direct_anchors=brute,individual_records=len(records))
