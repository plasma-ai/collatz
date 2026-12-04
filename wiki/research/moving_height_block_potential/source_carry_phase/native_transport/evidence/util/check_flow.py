"""Independent exact integer maxflow replay and a shared-supply cut.
Reads generated capacities, reconstructs graph, and uses Python integer flow.
"""
from pathlib import Path
import json, sys
import networkx as nx
from common import OUT, EVIDENCE, need, capacities
h = 12
f = (OUT / f'flow_h{h}.txt').open()
n, depths, e = map(int, f.readline().split())
xs = list(map(int, f.readline().split()))
pairs = [tuple(map(int, f.readline().split())) for _ in range(e)]
reported = {(z['r'], z['mode']): z for z in json.loads((OUT / f'flow_h{h}.json').read_text())}
witness = json.loads((EVIDENCE / 'assets/shared_supply_cut.json').read_text())
checks = 0
for r in range(1, depths + 1):
    d = list(map(int, f.readline().split()))
    types = list(map(int, f.readline().split()))
    widths = {}
    for tp in set(types):
        lo, hi = capacities(tp & 255, tp >> 8 & 255, tp >> 16 & 255)
        widths[tp] = hi - lo
    for u, z in enumerate(d):
        if z:
            lo, hi = capacities(types[u] & 255, types[u] >> 8 & 255, types[u] >> 16 & 255)
            need(z == (hi if z > 0 else -lo), 'z == (hi if z > 0 else -lo)')
    for mode in range(3):
        graph = nx.DiGraph()
        graph.add_nodes_from(range(n + 2))
        total = sum((max(0, z) for z in d))
        nbr = {u: set() for u in range(n) if d[u] > 0}
        for u, z in enumerate(d):
            if z > 0:
                graph.add_edge(n, u, capacity=z)
            if z < 0:
                graph.add_edge(u, n + 1, capacity=-z)
        for u, v, adj in pairs:
            if mode == 1 and (not adj):
                continue
            if mode == 2 and types[u] != types[v]:
                continue
            if d[u] < 0 and d[v] > 0:
                u, v = (v, u)
            if d[u] > 0 and d[v] < 0:
                graph.add_edge(u, v, capacity=total + 1)
                nbr[u].add(v)
        value, flows = nx.maximum_flow(graph, n, n + 1, flow_func=nx.algorithms.flow.preflow_push)
        need(total - value == reported[r, mode]['optimal_residual'], "total - value == reported[r, mode]['optimal_residual']")
        checks += 1
        if mode == 0 and r == witness['r']:
            selected = {xs.index(x) for x in witness['positives']}
            neighbors = set().union(*(nbr[u] for u in selected))
            need({xs[v] for v in neighbors} == set(witness['negatives']), 'complete negative neighborhood of retained cut')
            need((len(selected), len(neighbors)) == (57, 68), 'retained shared cut sizes')
            need(sum(d[u] for u in selected) == 92759334078, 'shared cut positive upper units')
            need(sum(-d[v] for v in neighbors) == 92487141560, 'shared cut negative lower units')
            gap = sum((d[u] for u in selected)) + sum((d[v] for v in neighbors))
            error = sum((widths[types[u]] for u in selected | neighbors))
            need(gap - error >= 272192393, 'strict true shared-supply deficit')
            individual = min((sum((-d[v] for v in nbr[u])) - d[u] for u in selected))
            need(individual >= 1706542796, 'each retained positive is individually coverable')
            witness['true_deficit_lower_units'] = gap - error
            witness['individual_surplus_min_units'] = individual
need(checks == 54, 'all 54 depth/mode comparisons')
out = {'h': h, 'independent_python_integer_flow_checks': checks, 'shared_supply_cut': witness}
(OUT / 'independent_flow_check.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out), flush=True)
