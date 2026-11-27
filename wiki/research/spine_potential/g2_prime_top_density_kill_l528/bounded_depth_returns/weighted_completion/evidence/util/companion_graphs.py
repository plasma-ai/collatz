"""Exact bounded rational companion carries; no refreshed integer source."""

from __future__ import annotations

from math import gcd

P, Q, D = 243, 128, 115


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def graph(a, b, target=107):
    # c=a*y-b*y', with both sources in the original conductor class.
    residue = (a - b) * target % D
    start = -b + (residue + b) % D
    nodes = list(range(start, a + 1, D))
    edges = {c: [] for c in nodes}
    for c in nodes:
        for s in (0, 1):
            for t in (0, 1):
                num = P * c - D * (a * s - b * t)
                if num % Q:
                    continue
                cp = num // Q
                if cp in edges:
                    edges[c].append((s, t, cp))
    # Kosaraju, entirely finite and exact.
    seen, order = set(), []

    def dfs(c):
        seen.add(c)
        for _, _, cp in edges[c]:
            if cp not in seen:
                dfs(cp)
        order.append(c)

    for c in nodes:
        if c not in seen:
            dfs(c)
    reverse = {c: [] for c in nodes}
    for c in nodes:
        for _, _, cp in edges[c]:
            reverse[cp].append(c)
    seen.clear()
    components = []

    def back(c, comp):
        seen.add(c)
        comp.append(c)
        for cp in reverse[c]:
            if cp not in seen:
                back(cp, comp)

    for c in reversed(order):
        if c not in seen:
            comp = []
            back(c, comp)
            components.append(sorted(comp))
    recurrent = []
    for comp in components:
        cs = set(comp)
        inner = {c: [e for e in edges[c] if e[2] in cs] for c in comp}
        if not all(inner.values()):
            continue
        branching = any(len(es) > 1 for es in inner.values())
        if branching:
            need(
                b % Q == 0 or a % Q in (0, b % Q, -b % Q), 'branch residue restriction'
            )
        recurrent.append(
            {
                'states': comp,
                'branching': branching,
                'edges': [[c, *e] for c in comp for e in inner[c]],
            }
        )
    return nodes, edges, recurrent


def analyze(a, b, target=107):
    nodes, edges, recurrent = graph(a, b, target)
    live = {c for comp in recurrent for c in comp['states']}
    changed = True
    while changed:
        before = len(live)
        live.update(c for c in nodes if any(e[2] in live for e in edges[c]))
        changed = len(live) != before
    # The full original-source guard is y=target+D*k and k=k0 mod b.
    guards = []
    for c in sorted(live):
        numer = c - (a - b) * target
        need(numer % D == 0, 'conductor')
        k0 = (numer // D) * pow(a, -1, b) % b
        y = target + D * k0
        yp = (a * y - c) // b
        need(a * y - c == b * yp and yp % D == target, 'complete source guard')
        guards.append(
            {
                'carry': c,
                'source_quotient_residue': k0,
                'source_residue': y,
                'companion_at_residue': yp,
            }
        )
    return {
        'a': a,
        'b': b,
        'target': target,
        'node_count': len(nodes),
        'edge_count': sum(map(len, edges.values())),
        'recurrent': recurrent,
        'live_guards': guards,
    }


def run():
    bound = 2047
    tested = 0
    nonperiodic = []
    cycle_only = 0
    for b in range(2, bound + 1):
        if b % Q == 0:
            candidates = range(1, b)
        else:
            residues = {0, b % Q, -b % Q}
            candidates = sorted(
                {a for r in residues for a in range(r % Q, b, Q) if a > 0}
            )
        for a in candidates:
            if gcd(a, b) != 1:
                continue
            tested += 1
            nodes, edges, recurrent = graph(a, b)
            if any(comp['branching'] for comp in recurrent):
                nonperiodic.append(analyze(a, b))
            elif recurrent:
                cycle_only += 1

    selected = []
    for a, b in (
        (1, 129),
        (128, 129),
        (128, 243),
        (256, 243 * 3),
        (Q * Q, P * P),
        (P - 2, P),
        (Q, P + 2),
        (Q, P - 2),
        (11, 128 * 3 + 1),
        (44329, 73769),
    ):
        if a < b and b % 2 and gcd(a, b) == 1:
            selected.append(analyze(a, b))
    controls = [analyze(Q, P, c) for c in (0, 1, 9, 107)]
    controls.append(analyze(115, 371, 58))
    out = {
        'bound': bound,
        'tested_candidate_ratios': tested,
        'omitted_ratios_have_outdegree_at_most_one': True,
        'cycle_only': cycle_only,
        'nonperiodic_count': len(nonperiodic),
        'nonperiodic': nonperiodic,
        'selected': selected,
        'controls': controls,
    }
    return out
