"""Finite compressed-profile graph; exact central first tests.

For dyadic d, every central source above forcing has K <= 4d-5 and
an ordered odd profile 7 <= H < 12d, with Hmax <= 2K+4d-1.
An exponent-one edge rises in H; every higher-exponent edge falls.
For min(y)>1, sum e < 2K bounds every label. These are necessary
conditions only. Each surviving word is reconstructed over Q.
"""
from .checks import need
from fractions import Fraction as F
import argparse
import json
from pathlib import Path
from .clearing import reduced

def search(d, node_cap=0):
    M = 12 * d
    Kmax = 4 * d - 5
    if Kmax < 1:
        return dict(d=d, complete=True, visits=0, cycles=0, above=0, primitive_hits=[], unit_floor_hits=[])
    vertices = [h for h in range(7, M, 2) if h % 3]
    edges = {h: [] for h in vertices}
    for h in vertices:
        for nxt in vertices:
            if nxt == h:
                continue
            labels = []
            for e in range(1, 2 * Kmax):
                if (e == 1) != (nxt > h):
                    continue
                if ((1 << e) * nxt - 3 * h - 1) % M == 0:
                    labels.append(e)
            if labels:
                edges[h].append((nxt, labels))
    stats = dict(d=d, vertices=len(vertices), edges=sum(map(len, edges.values())), visits=0, cycles=0, height_pass=0, above=0, order_pass=0, primitive_hits=[], unit_floor_hits=[], complete=True, vertex_cycles=0, low_exponent_cycles=0, best_height_slack=None)
    seen_words = set()
    stopped = False

    def close(path, word):
        K = len(word)
        E = sum(word)
        if not 3 ** K < 2 ** E < 4 ** K:
            return
        stats['cycles'] += 1
        if max(path) > 2 * K + 4 * d - 1:
            return
        stats['height_pass'] += 1
        key = tuple(word)
        if key in seen_words:
            return
        seen_words.add(key)
        z, q, g, D = reduced(word)
        if min(z) <= q or len(set(z)) != K:
            return
        stats['above'] += 1
        order = sorted(range(K), key=z.__getitem__)
        if order != sorted(range(K), key=path.__getitem__):
            return
        stats['order_pass'] += 1
        need(all(((z[i] * pow(q, -1, M) - path[i]) % M == 0 for i in range(K))), 'all(((z[i] * pow(q, -1, M) - path[i]) % M == 0 for i in range(K)))')
        y = [F(x, q) for x in z]
        tail = [(y[i] - path[i]) / M for i in order]
        rec = dict(word=word, H=path, z=z, q=q, g=g, E=E, unit_floor=tail[0] >= 0 and all((x <= y for x, y in zip(tail, tail[1:]))))
        if q % M == 1:
            stats['primitive_hits'].append(rec)
        if rec['unit_floor']:
            stats['unit_floor_hits'].append(rec)

    def labelled_close(path, choices):
        K = len(path)
        stats['vertex_cycles'] += 1
        mins = [min(es) for es in choices]
        if sum(mins) >= 2 * K:
            return
        stats['low_exponent_cycles'] += 1
        slack = 2 * K + 4 * d - 1 - max(path)
        if stats['best_height_slack'] is None or slack > stats['best_height_slack']:
            stats['best_height_slack'] = slack
            stats['closest_profile'] = path
            stats['closest_min_word'] = mins
        if slack < 0:
            return

        def expand(pos, word, total):
            if pos == K:
                close(path, word)
                return
            tailmin = sum(mins[pos + 1:])
            for e in choices[pos]:
                if total + e + tailmin >= 2 * K:
                    break
                expand(pos + 1, word + [e], total + e)
        expand(0, [], 0)

    def dfs(start, path, choices, total, used, can_return):
        nonlocal stopped
        stats['visits'] += 1
        if node_cap and stats['visits'] >= node_cap:
            stopped = True
            stats['complete'] = False
            return
        h = path[-1]
        for nxt, labels in edges[h]:
            if nxt not in can_return:
                continue
            if total + labels[0] >= 2 * Kmax:
                continue
            if nxt == start and len(path) >= 2:
                labelled_close(path, choices + [labels])
            elif nxt > start and nxt not in used and (len(path) < Kmax):
                dfs(start, path + [nxt], choices + [labels], total + labels[0], used | {nxt}, can_return)
            if stopped:
                return
    for start in vertices:
        can_return = {start}
        while True:
            grew = {h for h in vertices if h >= start and h not in can_return and any((nxt in can_return for nxt, _ in edges[h]))}
            if not grew:
                break
            can_return |= grew
        dfs(start, [start], [], 0, {start}, can_return)
        if stopped:
            break
    stats['distinct_words'] = len(seen_words)
    return stats
