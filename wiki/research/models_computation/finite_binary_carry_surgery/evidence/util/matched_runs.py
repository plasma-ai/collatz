"""Minimize matched runs in a two-sided, full-cap balanced replacement."""

from __future__ import annotations

from collections import deque
from math import gcd

from util.arithmetic import require
from util.balanced_words import returns
from util.global_seams import get_cycle, report


def short_schedule(source, target):
    p, z = len(source), len(target)
    require(max(target) < max(source), 'full cap')
    sw, tw = [n % 2 for n in source], [n % 2 for n in target]
    sr = [[(i, 0)] + returns(sw, i) for i in range(p)]
    tr = [[(j, 0)] + returns(tw, j) for j in range(z)]
    verts = [(i, j) for i in range(p) for j in range(z) if sw[i] == tw[j]]
    ids = {v: a for a, v in enumerate(verts)}
    graph = [dict() for _ in verts]
    H = (max(source) - 1).bit_length() - 1
    for u, (i, j) in enumerate(verts):
        a, b = i, j
        for run in range(1, H + 1):
            if sw[a] != tw[b]:
                break
            a, b = (a + 1) % p, (b + 1) % z
            for aa, dl in sr[a]:
                for bb, il in tr[b]:
                    if not il and not dl:
                        continue
                    if (aa, bb) in ids:
                        graph[u].setdefault(ids[aa, bb], (run, il, dl))
    best = None
    for root in range(len(verts)):
        prev = {root: None}
        depth = {root: 0}
        queue = deque([root])
        while queue:
            u = queue.popleft()
            if best is not None and depth[u] + 1 >= len(best):
                continue
            if root in graph[u]:
                walk = [(u, root, graph[u][root])]
                while prev[u] is not None:
                    v = prev[u]
                    walk.append((v, u, graph[v][u]))
                    u = v
                best = walk[::-1]
                break
            for v in graph[u]:
                if v not in prev:
                    prev[v] = u
                    depth[v] = depth[u] + 1
                    queue.append(v)
    require(best is not None, 'cycle survives full-cap matched-run compression')
    consumed = emitted = 0
    schedule = []
    for u, v, (r, il, dl) in best:
        i, j = verts[u]
        ii, jj = verts[v]
        require(((i + r + dl) % p, (j + r + il) % z) == (ii, jj), 'block endpoints')
        require(
            sum(2 * sw[(i + r + h) % p] - 1 for h in range(dl)) == 0,
            'balanced deletion',
        )
        require(
            sum(2 * tw[(j + r + h) % z] - 1 for h in range(il)) == 0,
            'balanced insertion',
        )
        require(
            all(sw[(i + h) % p] == tw[(j + h) % z] for h in range(r)), 'matched run'
        )
        schedule.append(
            {
                'source_phase': i,
                'target_phase': j,
                'source_label': source[i],
                'target_label': target[j],
                'match': r,
                'insert': il,
                'delete': dl,
            }
        )
        consumed += r + dl
        emitted += r + il
    require(consumed % p == 0 and emitted % z == 0, 'closed windings')
    es, et = 2 * sum(sw) - p, 2 * sum(tw) - z
    q, r = consumed // p, emitted // z
    require(q * es == r * et and q > 0, 'excess conserved')
    bound = (es * (et // gcd(es, et)) + H - 1) // H
    require(len(best) >= bound, 'matched-run lower bound')
    return {
        'runs': len(best),
        'minimum_winding_run_bound': bound,
        'q': q,
        'r': r,
        'H': H,
        'states': len(verts),
        'edges': sum(map(len, graph)),
        'schedule': schedule,
    }


def run_checks():
    for s, a, b in ((119, 125, 161), (13, 131, 211), (35, 133, 161)):
        result = short_schedule(get_cycle(a, s), get_cycle(b, s))
        report(
            'short_full_cap_schedule',
            {'s': s, 'source_min': a, 'target_min': b, **result},
        )
    source = get_cycle(821, 283)
    target = get_cycle(53, 283)
    es = 2 * sum(n % 2 for n in source) - len(source)
    et = 2 * sum(n % 2 for n in target) - len(target)
    H = (max(source) - 1).bit_length() - 1
    require((es, et, H) == (17, 13, 15), 'one-run obstruction fixture')
    report(
        'one_run_impossible',
        {
            's': 283,
            'source_excess': es,
            'target_excess': et,
            'H': H,
            'one_run_any_target': False,
            'runs_needed_for_target53': (es * et + H - 1) // H,
        },
    )
