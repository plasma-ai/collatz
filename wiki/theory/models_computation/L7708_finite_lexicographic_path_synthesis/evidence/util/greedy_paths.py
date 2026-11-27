"""Complete arbitrary-dimension synthesis in a homogeneous scalar rank cone.

Each scalar candidate is an integer point of a rational homogeneous cone.
The edge costs depend linearly and homogeneously on its parameters. Sum all
possible positive reduced-edge witnesses, remove the resulting paid paths,
and repeat. Each stage deletes an edge. Unknown solver calls stay unknown.
"""
import time
import z3

def trim(vertex_count, edges, active, start, finish):
    reached, coreached = ({start}, {finish})
    changed = True
    while changed:
        changed = False
        for enabled, (u, v, _) in zip(active, edges):
            if enabled and u in reached and (v not in reached):
                reached.add(v)
                changed = True
            if enabled and v in coreached and (u not in coreached):
                coreached.add(u)
                changed = True
    return ([enabled and u in reached and (v in coreached) for enabled, (u, v, _) in zip(active, edges)], finish in reached)

def synthesize(base_constraints, parameters, vertex_count, edges, start, finish, timeout):
    began = time.monotonic()
    active, nonempty = trim(vertex_count, edges, [True] * len(edges), start, finish)
    stages = []
    calls = 0
    while nonempty:
        solver = z3.Solver()
        solver.add(*base_constraints)
        ps = [z3.Int(f'gp_{len(stages)}_{v}') for v in range(vertex_count)]
        solver.add(ps[start] == 0, ps[finish] == 0)
        reduced = [cost + ps[u] - ps[v] for u, v, cost in edges]
        for enabled, value in zip(active, reduced):
            if enabled:
                solver.add(value >= 0)
        total_params = [0 for _ in parameters]
        total_potential = [0 for _ in ps]
        total_costs = [0 for _ in edges]
        paid = [False for _ in edges]
        while True:
            unpaid = [i for i, enabled in enumerate(active) if enabled and (not paid[i])]
            if not unpaid:
                break
            remaining = timeout - 1000 * (time.monotonic() - began)
            if remaining <= 0:
                return dict(verdict='unknown', reason='whole synthesis timeout', stages=stages, calls=calls, active_edges=sum(active))
            solver.set(timeout=max(1, int(remaining)))
            solver.push()
            solver.add(z3.Sum([reduced[i] for i in unpaid]) >= 1)
            result = solver.check()
            calls += 1
            if result == z3.unknown:
                return dict(verdict='unknown', reason=solver.reason_unknown(), stages=stages, calls=calls, active_edges=sum(active))
            if result == z3.sat:
                model = solver.model()
                take = lambda x: model.eval(x, model_completion=True).as_long()
                total_params = [v + take(p) for v, p in zip(total_params, parameters)]
                total_potential = [v + take(p) for v, p in zip(total_potential, ps)]
                total_costs = [v + take(c) for v, (_, _, c) in zip(total_costs, edges)]
                for j, (u, v, _) in enumerate(edges):
                    if active[j]:
                        delta = total_costs[j] + total_potential[u] - total_potential[v]
                        if not delta >= 0:
                            raise ValueError('Exact certificate obligation failed')
                        paid[j] = delta > 0
            solver.pop()
            if result == z3.unsat:
                break
            if not any((paid[i] for i in unpaid)):
                raise ValueError('Exact certificate obligation failed')
        if not any(paid):
            return dict(verdict='no_finite_lex_tuple_for_fixed_machine', stages=stages, calls=calls, active_edges=sum(active))
        if not total_potential[start] == total_potential[finish] == 0:
            raise ValueError('Exact certificate obligation failed')
        stages.append(dict(parameters=total_params, potentials=total_potential, costs=total_costs, paid_edges=[i for i, yes in enumerate(paid) if yes], active_edges=sum(active)))
        active, nonempty = trim(vertex_count, edges, [enabled and (not yes) for enabled, yes in zip(active, paid)], start, finish)
    return dict(verdict='certificate', stages=stages, calls=calls, active_edges=0)
