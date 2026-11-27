"""First test of all uniformly descending odd boundary representatives.

The original U boundary is n=55 mod256, n>=55.  For even
-1924<=j<=846 the integral boundary (35n+j)/59 is positive and
strictly below every state inside its source tile.
"""

from audit import need, OUT
from collections import defaultdict, deque
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from phase_rules import carry, decode, word, comparison


def tail_certificate(j):
    """An upper bound on A for any decoded six-row edge at this j.

    For A beyond the accumulated prefix exponent, the five exact
    2-adic valuations of (39235-729*j)/59 decide the first five
    target exponents.  The final residual must equal one.
    """
    N, S = (39235 - 729 * j, 0)
    vals = []
    for i in range(5):
        M = N - 59 * 3 ** (5 - i)
        need(M % 3 and M, 'M % 3 and M')
        a = (abs(M) & -abs(M)).bit_length() - 1
        vals.append(a)
        if not a:
            return dict(j=j, valuations=vals, A_bound=S, early_odd=True)
        N = M // 2**a
        S += a
    R = 59 - N
    need(R and N % 59, 'R and N % 59')
    extra = (abs(R) & -abs(R)).bit_length() - 1
    return dict(j=j, valuations=vals, N=N, S=S, A_bound=S + extra, early_odd=False)


def graph(max_b):
    js = [j for j in range(-1924, 848, 2) if j % 59]
    lifts = defaultdict(list)
    for j in js:
        lifts[j % 59].append(j)
    out = []
    for b in range(1, max_b + 1):
        for j in js:
            for jp in lifts[j * pow(2, 3 - b, 59) % 59]:
                numerator = 35 * 1121 + 2 ** (b + 7) * jp - 729 * j
                need(numerator % 59 == 0, 'numerator % 59 == 0')
                target = decode(numerator // 59, 6, b + 7)
                if target is not None:
                    out.append(dict(j=j, jp=jp, b=b, delta=3 - b, target=target))
    return (js, out)


def scc(vertices, edges):
    adj, rev = (defaultdict(list), defaultdict(list))
    for e in edges:
        adj[e['j']].append(e['jp'])
        rev[e['jp']].append(e['j'])
    seen, order = (set(), [])
    for v in vertices:
        if v in seen:
            continue
        stack = [(v, False)]
        while stack:
            v, done = stack.pop()
            if done:
                order.append(v)
            elif v not in seen:
                seen.add(v)
                stack.append((v, True))
                stack.extend(((u, False) for u in adj[v] if u not in seen))
    seen.clear()
    parts = []
    for v in reversed(order):
        if v in seen:
            continue
        seen.add(v)
        stack = [v]
        part = []
        while stack:
            x = stack.pop()
            part.append(x)
            for u in rev[x]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        parts.append(sorted(part))
    return parts


def analyse(js, edges):
    parts = scc(js, edges)
    component_of = {v: i for i, part in enumerate(parts) for v in part}
    internal = defaultdict(list)
    for e in edges:
        if component_of[e['j']] == component_of[e['jp']]:
            internal[component_of[e['j']]].append(e)
    records = []
    for ci, ee in internal.items():
        vs = parts[ci]
        adj = defaultdict(list)
        for e in ee:
            adj[e['j']].append(e)
        potentials = {vs[0]: 0}
        queue = deque([vs[0]])
        while queue:
            v = queue.popleft()
            for e in adj[v]:
                if e['jp'] not in potentials:
                    potentials[e['jp']] = potentials[v] + e['delta']
                    queue.append(e['jp'])
        need(len(potentials) == len(vs), 'len(potentials) == len(vs)')
        bad = [e for e in ee if potentials[e['j']] + e['delta'] != potentials[e['jp']]]
        for e in ee:
            need(
                (potentials[e['j']] + e['delta'] - potentials[e['jp']]) % 58 == 0,
                "(potentials[e['j']] + e['delta'] - potentials[e['jp']]) % 58 == 0",
            )
        records.append(
            dict(vertices=vs, edges=len(ee), potential=potentials, discrepant_edges=bad)
        )
    return records


def main():
    bounds = [tail_certificate(j) for j in range(-1924, 848, 2) if j % 59]
    max_A = max((r['A_bound'] for r in bounds))
    max_b = max_A - 7
    need(max_A == 28, 'max_A == 28')
    js, edges = graph(max_b)
    bound_at = {r['j']: r['A_bound'] for r in bounds}
    need(
        all((e['b'] + 7 <= bound_at[e['j']] for e in edges)),
        "all((e['b'] + 7 <= bound_at[e['j']] for e in edges))",
    )
    records = analyse(js, edges)
    summary = dict(
        vertices=len(js),
        edges=len(edges),
        max_b=max_b,
        cyclic_components=len(records),
        component_sizes=sorted([len(r['vertices']) for r in records], reverse=True),
        nonzero_winding_components=sum((bool(r['discrepant_edges']) for r in records)),
    )
    (OUT / 'uniform_shifts.json').write_text(
        json.dumps(
            dict(
                summary=summary,
                tail_certificates=bounds,
                edges=edges,
                components=records,
            ),
            indent=2,
        )
        + '\n'
    )
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
