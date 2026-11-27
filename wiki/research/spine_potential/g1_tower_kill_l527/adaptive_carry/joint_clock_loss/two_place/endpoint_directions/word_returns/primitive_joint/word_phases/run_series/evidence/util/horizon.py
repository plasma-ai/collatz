"""Exact residue-tree census of ALL odd M<2^28 for specified initial depths.

Only single-zero gaps, d>=4 and 3d_next<5d+2 are retained. This is a
local qualification; an extremal orbit is also run to 1 to inspect global pd.
Enumeration uses complete-source residues, not 2^28 separate trajectories.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math
BOUND = 1 << 28

def v2(x):
    return (x & -x).bit_length() - 1

def terminal_check(d0, M, depths):
    x = (1 << d0) * M - 1
    trace = []
    t = 0
    while x != 1 and t < 20000:
        trace.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        t += 1
    if x != 1:
        return {'censored': True, 'steps': t}
    trace += [1, 2, 1]
    future = -10 ** 100
    pd = set()
    for k in range(len(trace) - 1, -1, -1):
        f = 3 * v2(trace[k] + 1) - 2 * k
        if f >= future:
            pd.add(k)
        future = max(future, f)
    t = 0
    anchors = []
    for d in depths:
        require(v2(trace[t] + 1) == d, 'horizon: v2(trace[t] + 1) == d')
        anchors.append(t)
        t += d + 1
    return {'terminates': True, 'steps': len(trace) - 3, 'all_anchors_globally_pd': all((t in pd for t in anchors)), 'anchors': anchors}

def census(d0):
    stack = [(0, 0, 0, [d0])]
    visited = 0
    longest = (0, None)
    best = (-1000000000.0, None)
    c2fail = []
    max_N = 0
    upper_frontier = []
    while stack:
        N, S, T, depths = stack.pop()
        d = depths[-1]
        if len(depths) > 1000:
            upper_frontier.append(depths)
            continue
        for dp in range(4, (5 * d + 1) // 3 + 1):
            Nn = N + dp + 1
            Sn = S + d
            Tn = 3 ** d * T + (1 << N)
            mod = 1 << Nn + 1
            M = ((1 << Nn) - Tn) * pow(3 ** Sn, -1, mod) % mod
            require(M % 2 == 1, 'horizon: M % 2 == 1')
            if M >= BOUND:
                continue
            ds = depths + [dp]
            visited += 1
            max_N = max(max_N, Nn)
            mj = (3 ** Sn * M + Tn) // (1 << Nn)
            require(3 ** Sn * M + Tn == (1 << Nn) * mj and mj % 2 == 1, 'horizon: 3 ** Sn * M + Tn == (1 << Nn) * mj and mj % 2 == 1')
            loss = sum((math.log2(3 + x + y) for x, y in zip(ds, ds[1:])))
            score = (Nn - math.log2(M)) / loss
            data = {'M': M, 'depths': ds, 'N': Nn, 'S': Sn, 'score': score, 'represented_sources': (BOUND - 1 - M) // mod + 1}
            if score > best[0]:
                best = (score, data)
            if len(ds) > longest[0]:
                longest = (len(ds), data)
            prod = math.prod((3 + x + y for x, y in zip(ds, ds[1:])))
            if 1 << Nn > M * prod ** 2:
                c2fail.append(data)
            stack.append((Nn, Sn, Tn, ds))
    for row in (best[1], longest[1]):
        if row:
            row['global_pd'] = terminal_check(d0, row['M'], row['depths'])
    return {'d0': d0, 'M_bound': BOUND, 'nodes': visited, 'max_N': max_N, 'best': best[1], 'longest': longest[1], 'C2_failures': c2fail, 'unresolved_branches': len(upper_frontier)}
if __name__ == '__main__':
    out = []
    for d0 in (4, 8, 16, 32):
        row = census(d0)
        out.append(row)
        print(json.dumps(row), flush=True)
        (OUT / 'horizon.json').write_text(json.dumps(out, indent=1))
