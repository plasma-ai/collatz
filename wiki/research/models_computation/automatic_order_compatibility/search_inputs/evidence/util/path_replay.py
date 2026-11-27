"""Verify a retained maximal-payment certificate using exact fractions only."""
from collections import deque
from fractions import Fraction
from greedy_paths import trim
from linear_coefficients import coefficients

def verify(report, parameters, vertex_count, edges, start, finish):
    rows = [coefficients(c, parameters) for _, _, c in edges]
    active, nonempty = trim(vertex_count, edges, [True] * len(edges), start, finish)
    for number, stage in enumerate(report['stages']):
        if not nonempty:
            raise ValueError('Exact certificate obligation failed')
        theta = list(map(Fraction, stage['parameters']))
        potential = list(map(Fraction, stage['potentials']))
        dual = list(map(Fraction, stage['dual']))
        if not (len(theta) == len(parameters) and min(theta) >= 0):
            raise ValueError('Exact certificate obligation failed')
        if not (len(potential) == vertex_count and potential[start] == potential[finish] == 0):
            raise ValueError('Exact certificate obligation failed')
        if not len(dual) == len(edges):
            raise ValueError('Exact certificate obligation failed')
        if not stage['active_edges'] == [i for i, yes in enumerate(active) if yes]:
            raise ValueError('Exact certificate obligation failed')
        paid = [False] * len(edges)
        flow = [Fraction(0)] * vertex_count
        coeff = [Fraction(0)] * len(parameters)
        for i, (u, v, _) in enumerate(edges):
            if not active[i]:
                if not dual[i] == 0:
                    raise ValueError('Exact certificate obligation failed')
                continue
            delta = sum((c * theta[k] for k, c in rows[i].items()), Fraction(0)) + potential[u] - potential[v]
            if not delta >= 0:
                raise ValueError('Exact certificate obligation failed')
            paid[i] = delta > 0
            if not (paid[i] and dual[i] == 0 or (not paid[i] and dual[i] > 0)):
                raise ValueError('Exact certificate obligation failed')
            flow[u] += dual[i]
            flow[v] -= dual[i]
            for k, c in rows[i].items():
                coeff[k] += c * dual[i]
        if not all((flow[v] == 0 for v in range(vertex_count) if v not in (start, finish))):
            raise ValueError('Exact certificate obligation failed')
        if not max(coeff) <= 0:
            raise ValueError('Exact certificate obligation failed')
        if not stage['paid_edges'] == [i for i, yes in enumerate(paid) if yes]:
            raise ValueError('Exact certificate obligation failed')
        if not any(paid):
            if not number == len(report['stages']) - 1:
                raise ValueError('Exact certificate obligation failed')
            if not report['verdict'] == 'no_finite_lex_tuple_for_fixed_machine':
                raise ValueError('Exact certificate obligation failed')
            adjacency = [[] for _ in range(vertex_count)]
            for i, (u, v, _) in enumerate(edges):
                if active[i]:
                    adjacency[u].append((v, i))
            queue = deque([start])
            parents = {start: None}
            while finish not in parents:
                u = queue.popleft()
                for v, i in adjacency[u]:
                    if v not in parents:
                        parents[v] = (u, i)
                        queue.append(v)
            path, v = ([], finish)
            while v != start:
                u, i = parents[v]
                path.append(i)
                v = u
            return dict(verified=True, verdict=report['verdict'], stages=len(report['stages']), residual_path=path[::-1], residual_edges=sum(active))
        active, nonempty = trim(vertex_count, edges, [yes and (not paid[i]) for i, yes in enumerate(active)], start, finish)
    if not (not nonempty and report['verdict'] == 'certificate'):
        raise ValueError('Exact certificate obligation failed')
    return dict(verified=True, verdict='certificate', stages=len(report['stages']))
