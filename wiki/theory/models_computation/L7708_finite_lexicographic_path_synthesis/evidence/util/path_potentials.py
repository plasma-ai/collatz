"""Finite, complete lexicographic path certificate for a trimmed finite graph.

Edges have integer vector costs. Every vertex must be reachable from start
and able to reach the absorbing finish. The constraints are satisfiable iff
every start-to-finish path has strictly positive lexicographic total cost.
Unknown edge costs may themselves be affine expressions in integer variables.
"""
import z3

def constrain(solver, vertex_count, edges, start, finish, dimension, prefix='lp'):
    active = [z3.BoolVal(True) for _ in edges]
    records = []
    for h in range(dimension):
        potential = [z3.Int(f'{prefix}_p_{h}_{v}') for v in range(vertex_count)]
        reachable = [z3.Bool(f'{prefix}_r_{h}_{v}') for v in range(vertex_count)]
        coaccessible = [z3.Bool(f'{prefix}_c_{h}_{v}') for v in range(vertex_count)]
        solver.add(potential[start] == 0, potential[finish] == 0, reachable[start], coaccessible[finish])
        next_active = []
        for i, (u, v, cost) in enumerate(edges):
            reduced = cost[h] + potential[u] - potential[v]
            solver.add(z3.Implies(active[i], reduced >= 0))
            tight = z3.And(active[i], reduced == 0)
            solver.add(z3.Implies(z3.And(tight, reachable[u]), reachable[v]), z3.Implies(z3.And(tight, coaccessible[v]), coaccessible[u]))
            next_edge = z3.Bool(f'{prefix}_a_{h + 1}_{i}')
            solver.add(next_edge == z3.And(tight, reachable[u], coaccessible[v]))
            next_active.append(next_edge)
        records.append({'potentials': potential, 'reachable': reachable, 'coaccessible': coaccessible, 'active': active})
        active = next_active
    solver.add(z3.Not(records[-1]['reachable'][finish]))
    return records

def replay(values, edges, start, finish):
    """Check extracted integers and exact reachability, not solver booleans."""
    active = [True for _ in edges]
    for potential in values:
        if not potential[start] == potential[finish] == 0:
            raise ValueError('Exact certificate obligation failed')
    for h, potential in enumerate(values):
        tight = []
        for enabled, (u, v, costs) in zip(active, edges):
            reduced = costs[h] + potential[u] - potential[v]
            if not (not enabled or reduced >= 0):
                raise ValueError('Exact certificate obligation failed')
            tight.append(enabled and reduced == 0)
        reached, coreached = ({start}, {finish})
        changed = True
        while changed:
            changed = False
            for enabled, (u, v, _) in zip(tight, edges):
                if enabled and u in reached and (v not in reached):
                    reached.add(v)
                    changed = True
                if enabled and v in coreached and (u not in coreached):
                    coreached.add(u)
                    changed = True
        active = [enabled and u in reached and (v in coreached) for enabled, (u, v, _) in zip(tight, edges)]
    if not finish not in reached:
        raise ValueError('Exact certificate obligation failed')
