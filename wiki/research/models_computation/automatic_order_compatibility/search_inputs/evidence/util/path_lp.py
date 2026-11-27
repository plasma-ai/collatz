"""Fast LP discovery with exact rational primal/circulation certificates.

Floating output has no standing unless the integer/rational checks succeed.
Parameters are independent nonnegative scalar weights. Every retained zero
edge has positive dual circulation, proving no weak scalar rank can pay it.
"""
from fractions import Fraction
import time
import warnings
import numpy as np
from scipy import sparse
from scipy.optimize import OptimizeWarning, linprog
import z3
from greedy_paths import trim
from linear_coefficients import coefficients

def repair_dual(rows, edges, selected, vertices, delta, floats, parameter_count):
    """Seek a smaller positive circulation, then check its fractions exactly."""
    unpaid = [i for i in selected if delta[i] == 0]
    if not unpaid:
        return ([Fraction(0)] * len(edges), 'empty')
    vindex = {v: j for j, v in enumerate(vertices)}
    cr, cc, cv, fr, fc, fv = ([], [], [], [], [], [])
    for j, i in enumerate(unpaid):
        u, v, _ = edges[i]
        for k, c in rows[i].items():
            cr.append(k)
            cc.append(j)
            cv.append(c)
        if u in vindex:
            fr.append(vindex[u])
            fc.append(j)
            fv.append(1)
        if v in vindex:
            fr.append(vindex[v])
            fc.append(j)
            fv.append(-1)
    C = sparse.csr_matrix((cv, (cr, cc)), shape=(parameter_count, len(unpaid)), dtype=float)
    D = sparse.csr_matrix((fv, (fr, fc)), shape=(len(vertices), len(unpaid)), dtype=float)
    for integral in (False, True):
        with warnings.catch_warnings():
            warnings.filterwarnings('ignore', category=OptimizeWarning, message='Unrecognized options detected')
            ans = linprog(np.ones(len(unpaid)), A_ub=C, b_ub=np.zeros(parameter_count), A_eq=D, b_eq=np.zeros(len(vertices)), bounds=[(1, None)] * len(unpaid), integrality=1 if integral else None, method='highs', options={'threads': 1, 'parallel': False, 'time_limit': 5})
        if ans.x is None:
            continue
        for limit in (1, 10, 100, 1000, 10000, 1000000):
            exact = [Fraction(0)] * len(edges)
            for i, x in zip(unpaid, ans.x):
                exact[i] = Fraction(float(x)).limit_denominator(limit)
            if any((exact[i] < 1 for i in unpaid)):
                continue
            flow = {v: Fraction(0) for v in vertices}
            coeff = [Fraction(0)] * parameter_count
            for i in unpaid:
                u, v, _ = edges[i]
                if u in flow:
                    flow[u] += exact[i]
                if v in flow:
                    flow[v] -= exact[i]
                for k, c in rows[i].items():
                    coeff[k] += c * exact[i]
            if all((x == 0 for x in flow.values())) and all((x <= 0 for x in coeff)):
                return (exact, 'minimum_mass_integer' if integral else 'minimum_mass_rational')
    return (None, None)

def synthesize(parameters, vertex_count, edges, start, finish, timeout=45):
    began = time.monotonic()
    rows = [coefficients(c, parameters) for _, _, c in edges]
    active, nonempty = trim(vertex_count, edges, [True] * len(edges), start, finish)
    stages = []
    while nonempty:
        selected = [i for i, yes in enumerate(active) if yes]
        vertices = sorted({v for i in selected for v in edges[i][:2]} - {start, finish})
        vertex_index = {v: j for j, v in enumerate(vertices)}
        P, V, E = (len(parameters), len(vertices), len(selected))
        rr, cc, vv = ([], [], [])
        for j, i in enumerate(selected):
            for k, c in rows[i].items():
                rr.append(j)
                cc.append(k)
                vv.append(-c)
            u, v, _ = edges[i]
            if u in vertex_index:
                rr.append(j)
                cc.append(P + vertex_index[u])
                vv.append(-1)
            if v in vertex_index:
                rr.append(j)
                cc.append(P + vertex_index[v])
                vv.append(1)
            rr.append(j)
            cc.append(P + V + j)
            vv.append(1)
        matrix = sparse.csr_matrix((vv, (rr, cc)), shape=(E, P + V + E), dtype=float)
        objective = np.array([0] * (P + V) + [-1] * E, dtype=float)
        remaining = timeout - (time.monotonic() - began)
        if remaining <= 0:
            return dict(verdict='unknown', reason='whole LP timeout', stages=stages)
        with warnings.catch_warnings():
            warnings.filterwarnings('ignore', category=OptimizeWarning, message='Unrecognized options detected')
            result = linprog(objective, A_ub=matrix, b_ub=np.zeros(E), bounds=[(0, None)] * P + [(None, None)] * V + [(0, 1)] * E, method='highs', options={'threads': 1, 'parallel': False, 'time_limit': remaining})
        if not result.success:
            return dict(verdict='unknown', reason=result.message, stages=stages)
        checked = None
        diagnostics = []
        first_primal = None
        for limit in (1, 10, 100, 1000, 10000, 1000000):
            rational = lambda x: Fraction(float(x)).limit_denominator(limit)
            theta = [rational(x) for x in result.x[:P]]
            potential = [Fraction(0)] * vertex_count
            for v, x in zip(vertices, result.x[P:P + V]):
                potential[v] = rational(x)
            dual = [Fraction(0)] * len(edges)
            for i, x in zip(selected, result.ineqlin.marginals):
                dual[i] = rational(-x)
            delta = [Fraction(0)] * len(edges)
            for i in selected:
                u, v, _ = edges[i]
                delta[i] = sum((c * theta[k] for k, c in rows[i].items()), Fraction(0)) + potential[u] - potential[v]
            flow = [Fraction(0)] * vertex_count
            coefficient_sum = [Fraction(0)] * P
            for i in selected:
                u, v, _ = edges[i]
                flow[u] += dual[i]
                flow[v] -= dual[i]
                for k, c in rows[i].items():
                    coefficient_sum[k] += c * dual[i]
            diagnostic = dict(limit=limit, negative_parameters=sum((x < 0 for x in theta)), negative_reduced=sum((delta[i] < 0 for i in selected)), negative_dual=sum((dual[i] < 0 for i in selected)), flow_errors=sum((flow[v] != 0 for v in vertices)), positive_dual_coefficients=sum((x > 0 for x in coefficient_sum)), support_errors=sum((delta[i] == 0 and dual[i] <= 0 or (delta[i] > 0 and dual[i] != 0) for i in selected)), positive_edges=sum((delta[i] > 0 for i in selected)))
            diagnostics.append(diagnostic)
            if first_primal is None and min(theta) >= 0 and all((delta[i] >= 0 for i in selected)):
                first_primal = (theta, potential, delta, limit)
            if min(theta) < 0 or any((delta[i] < 0 or dual[i] < 0 for i in selected)):
                continue
            if any((flow[v] != 0 for v in vertices)) or any((x > 0 for x in coefficient_sum)):
                continue
            if any((delta[i] == 0 and dual[i] <= 0 or (delta[i] > 0 and dual[i] != 0) for i in selected)):
                continue
            checked = (theta, potential, dual, delta, limit)
            break
        if checked is None and first_primal is not None:
            theta, potential, delta, limit = first_primal
            repaired, mode = repair_dual(rows, edges, selected, vertices, delta, [-x for x in result.ineqlin.marginals], P)
            if repaired is not None:
                flow = [Fraction(0)] * vertex_count
                coeff = [Fraction(0)] * P
                for i in selected:
                    u, v, _ = edges[i]
                    if not (delta[i] > 0 and repaired[i] == 0 or (delta[i] == 0 and repaired[i] >= 1)):
                        raise ValueError('Exact certificate obligation failed')
                    flow[u] += repaired[i]
                    flow[v] -= repaired[i]
                    for k, c in rows[i].items():
                        coeff[k] += c * repaired[i]
                if not (all((flow[v] == 0 for v in vertices)) and all((x <= 0 for x in coeff))):
                    raise ValueError('Exact certificate obligation failed')
                checked = (theta, potential, repaired, delta, limit)
                diagnostics.append(dict(exact_dual_repair=mode))
        if checked is None:
            return dict(verdict='unknown', reason='exact rational certificate reconstruction failed', stages=stages, floating_objective=float(result.fun), diagnostics=diagnostics)
        theta, potential, dual, delta, limit = checked
        paid = [active[i] and delta[i] > 0 for i in range(len(edges))]
        stage = dict(parameters=list(map(str, theta)), potentials=list(map(str, potential)), dual=list(map(str, dual)), paid_edges=[i for i, yes in enumerate(paid) if yes], active_edges=selected, denominator_limit=limit)
        stages.append(stage)
        if not any(paid):
            return dict(verdict='no_finite_lex_tuple_for_fixed_machine', stages=stages, active_edges=sum(active), seconds=time.monotonic() - began)
        active, nonempty = trim(vertex_count, edges, [yes and (not paid[i]) for i, yes in enumerate(active)], start, finish)
    return dict(verdict='certificate', stages=stages, active_edges=0, seconds=time.monotonic() - began)
