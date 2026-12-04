"""Rational witnesses for paid escape, without a numerical optimizer.

All conditions survive python -O. Inputs are original-source discounts;
payment rows and the forward first-exit costs are reconstructed afresh.
"""
import heapq
import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from . import adjoint_formula, cohort_cuts, coupled_repayment, coupled_test, full_repayment
from .allocation_lp import build as basic_build
from .cohort_compression import geometry, priority, stocks
from .full_slack import build as full_build
from util.clipped_records import forest, step

ASSETS = Path(__file__).resolve().parents[2] / 'assets' / 'paid'


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def source_witness(Y, N, full=False, zero=False):
    suffix = '_full' if full else ''
    data = json.loads((ASSETS / f'escape_{Y}_{N}_{int(zero)}{suffix}.json').read_text())
    variables, rows, records = (full_build if full else basic_build)(N)
    saved = {(d['source'], d['record']): F(d['q']) for d in data['discounts']}
    require(len(saved) == len(variables), 'complete original-source vector')
    q = [saved[y, z] for y, z, _ in variables]
    require(all(0 <= v <= 1 for v in q), 'discount interval')
    require(all(p is None or q[i] <= q[p]
                for i, (_, _, p) in enumerate(variables)), 'source order')
    normalized = []
    for coeff, k, z in rows:
        require(k + sum((a*q[i] for i, a in coeff.items()), F(0)) <= 0,
                ('exact original-source payment', z))
        normalized.append(({i: a/F(z*z) for i, a in coeff.items()}, -k/F(z*z)))
    for i, (_, _, p) in enumerate(variables):
        if p is not None:
            normalized.append(({i: F(1), p: F(-1)}, F(0)))
    position = {(y, z): i for i, (y, z, _) in enumerate(variables)}
    cost = defaultdict(F)
    constant = F(0)
    escaping = []
    for y in range(1, Y+1):
        x, peak, h, peak_h, seen = y, y, F(1), F(1), set()
        while x <= N and x not in seen:
            seen.add(x)
            h *= F(3 if x & 1 else 1, 2)
            x = step(x)
            if peak < x <= N:
                peak, peak_h = x, h
        if x > N:
            escaping.append(y)
            a = peak_h**2/F(peak*peak)
            i = position.get((y, peak))
            if i is None:
                constant += a
            else:
                cost[i] += a
    C = constant + sum((a*q[i] for i, a in cost.items()), F(0))
    require(escaping == data['escaping_originals'], 'literal crossing source set')
    require(C <= F(data['escape_charge_upper']), 'exact cut upper enclosure')
    if zero:
        require(C == 0 and escaping == [27, 31], 'zero paid cut with actual crossings')
    else:
        aty = [F(0)]*len(variables)
        lower = constant
        for item in data['dual_support']:
            d = F(item['value'])
            require(d <= 0, 'dual price sign')
            coeff, rhs = normalized[item['row']]
            lower += rhs*d
            for i, a in coeff.items():
                aty[i] += a*d
        lower -= sum((max(aty[i]-cost[i], F(0)) for i in range(len(q))), F(0))
        require(0 < F(data['dual_lower']) <= lower <= C, 'exact box-corrected dual')

        # An independent weak dual minimizes each whole source order simplex.
        edges = forest(N)
        r, P, spine = 27, F(1), []
        while edges[r] and edges[r][0] <= N:
            z, o, m, _ = edges[r]
            P *= F(3**(2*o), 1 << (2*m))*F(2*z-1, 2*z)**6
            spine.append((z, P))
            r = z
        prices = {z: P/F(r*r)/p for z, p in spine}
        coefficients = [cost[i] for i in range(len(q))]
        source_dual = constant
        for coeff, k, z in rows:
            p = prices.get(z, F(0))
            source_dual += p*k
            for i, a in coeff.items():
                coefficients[i] += p*a
        source_indices = defaultdict(list)
        for i, (y, _, _) in enumerate(variables):
            source_indices[y].append(i)
        for indices in source_indices.values():
            partial = minimum = F(0)
            for i in indices:
                partial += coefficients[i]
                minimum = min(minimum, partial)
            require(sum((coefficients[i]*q[i] for i in indices), F(0)) >= minimum,
                    'whole source prefix minimum')
            source_dual += minimum
        require(F(data['dual_lower']) <= source_dual <= C, 'exact spine-prefix dual')
    return C


def fixed_cohorts():
    for args in ((32, 512, False, True), (64, 512), (64, 2048),
                 (64, 512, True), (64, 2048, True)):
        source_witness(*args)
    for Y, N in ((64, 2048), (256, 512)):
        data = json.loads((ASSETS / f'compressed_solve_{Y}_{N}_full.json').read_text())
        g = geometry(N, True)
        U = {d['record']: F(d['U']) for d in data['aggregate_excess']}
        C, W, O, q = priority(Y, N, g, U)
        saved = {(d['source'], d['record']): F(d['q']) for d in data['discounts']}
        require(q == [saved[y, z] for y, z, _ in g[0]], 'two-class source expansion')
        require(C <= F(data['escape_charge_upper']), 'compressed rational enclosure')
        require(C < F(1, Y), 'paid cohort tolerance')
        cohort_cuts.antichain(Y, N)
    cohort_cuts.controls()


def greedy(N):
    g = geometry(N, True)
    variables, rows, incoming, active, aggregate, edges, parents, _ = g
    equation = {z: (c, k) for c, k, z in aggregate}
    dependencies = {
        z: {r for r, a in equation[z][0].items() if r != z and a}
        | {n for n, _ in parents[z] if n in equation}
        for z in active
    }
    dependents = {z: set() for z in active}
    for z, ds in dependencies.items():
        for r in ds:
            dependents[r].add(z)
    ready = [z for z in active if not dependencies[z]]
    heapq.heapify(ready)
    U, order = {}, []
    while ready:
        z = heapq.heappop(ready)
        c, k = equation[z]
        require(c[z] == -1, 'own retention coefficient')
        U[z] = max(F(0), k+sum((a*U[r] for r, a in c.items() if r != z), F(0)))
        order.append(z)
        for target in dependents[z]:
            dependencies[target].remove(z)
            if not dependencies[target]:
                heapq.heappush(ready, target)
    require(len(U) == len(active), 'complete finite causal order')
    W, A = stocks(N, active, parents, U)
    for c, k, z in aggregate:
        require(k+sum((a*U[r] for r, a in c.items()), F(0)) <= 0, ('payment', z))
    K = sum((W[r]/F(r*r) for r in range(1, N+1)
             if edges[r] and edges[r][0] > N), F(0))
    if N <= 2048:
        expanded, _, _, _ = priority(N, N, g, U)
        require(expanded == K, 'explicit source expansion of greedy stock')
    adjoint = {z: F(int(bool(edges[z]) and edges[z][0] > N), z*z) for z in active}
    prices = {}
    for z in reversed(order):
        require(adjoint[z] >= 0, ('nonnegative exact adjoint', z))
        prices[z] = adjoint[z] if U[z] > 0 else F(0)
        for r, a in equation[z][0].items():
            if r != z:
                adjoint[r] += prices[z]*a
    constant = sum((F(1, r*r) for r in range(1, N+1)
                    if edges[r] and edges[r][0] > N), F(0))
    dual = constant + sum((prices[z]*equation[z][1] for z in active), F(0))
    require(dual == K, 'exact primal equals exact feasible dual')
    require(len(variables) == {512: 544, 2048: 2766, 8192: 11163}[N],
            'complete original-source column coverage')
    require(len(active) == {512: 170, 2048: 682, 8192: 2730}[N],
            'complete aggregate record coverage')
    return K, U


def complete_escape():
    # The finite noncyclic hypothesis is checked by actual integer paths.
    adjoint_formula.noncyclic_scope(8192)
    adjoint_formula.check(512, False)
    adjoint_formula.check(512, True)
    results = {N: greedy(N) for N in (512, 2048, 8192)}
    require(results[2048][0] > results[512][0], 'uncompleted escape is not monotone')
    for N, lo, hi in ((512, '0.00276151408954828', '0.00276151408954831'),
                      (2048, '0.00289169701538330', '0.00289169701538333'),
                      (8192, '0.00009022019490189', '0.00009022019490190')):
        require(F(lo) < results[N][0] < F(hi), 'stated exact optimum enclosure')
    # Freeze the old discounts, retain every new birth, and test the tail bound.
    N, M = 512, 2048
    U = results[N][1]
    edges = forest(M)
    A = [F(0)]*(M+1)
    old = new = F(0)
    for z in range(1, M+1):
        W = 1+(U[z] if z in U else A[z])
        if edges[z]:
            r, o, m, _ = edges[z]
            if z <= N < r:
                old += W/F(z*z)
            if r > M:
                new += W/F(z*z)
            else:
                A[r] += F(3**(2*o), 1 << (2*m))*W
    require(old == results[N][0], 'same old source allocation')
    require(new <= old+sum((F(1, y*y) for y in range(N+1, M+1)), F(0)),
            'extension pays every new original source once')


def repeated_repayment():
    report = full_repayment.verify()
    require(report['matched_sources'] == 327, 'source-marked repayments')
    require(report['sources_with_repeated_charges'] == 15130, 'grouped repeated debits')
    require(report['outstanding_finite_sources'] == 22742, 'finite outstanding labels')
    require(report['infinite_tail_odd_parts'] == 17, 'grouped infinite tails')
    fixture = next(row for row in report['fixtures'] if row['source'] == 1053)
    require(fixture['past_maximum'] == 1580 and fixture['repayment_endpoint'] == 1619,
            'actual nonfree interval endpoints')
    require(fixture['unit_charge_equals_unit_repayment'], '1053 full repayment equality')
    report = coupled_repayment.verify()
    require(report['matched_free_sources'] == 142 and report['matched_nonfree_sources'] == 131,
            'LP source-marked free and nonfree repayments')
    require(report['unreturned_finite_sources'] == 203, 'LP outstanding original labels')


def coupled_fixtures():
    small = coupled_test.run(128)
    large = coupled_test.run(8192)
    require(F(small['watch']['59']['lambda']) == 0, 'small active-set reset')
    require(F(large['watch']['59']['lambda']) > F(1, 10), 'larger active-set nonreset')
    require(large['numeric_reversals'] == 10587, 'actual causal order is not numeric order')
    fixture = next(f for f in large['fixtures'] if f['source'] == 1053)
    require(fixture['peak'] == 1580 and fixture['endpoint'] == 395
            and F(fixture['h2']) == F(9, 64), 'literal nonfree physical path')
    require(F(fixture['q']) == F(1597540626205395370412825926797713,
                                 7882333733540286868231500595200000),
            'same endogenous donor discount')


def band_witnesses():
    for N, lo, hi in ((2048, 256, 512), (8192, 4096, 8192)):
        data = json.loads((ASSETS / f'allocation_{N}_{lo}_{hi}.json').read_text())
        variables, rows, records = basic_build(N)
        saved = {(d['source'], d['record']): F(d['q']) for d in data['discounts']}
        require(len(saved) == len(variables), 'complete band source vector')
        q = [saved[y, z] for y, z, _ in variables]
        require(all(0 <= v <= 1 for v in q), 'band source discount range')
        exact_rows = []
        for c, k, z in rows:
            require(k+sum((a*q[i] for i, a in c.items()), F(0)) <= 0, ('band payment', z))
            exact_rows.append(({i: a/F(z*z) for i, a in c.items()}, -k/F(z*z)))
        for i, (_, _, p) in enumerate(variables):
            if p is not None:
                require(q[i] <= q[p], 'band source order')
                exact_rows.append(({i: F(1), p: F(-1)}, F(0)))
        nv = len(q)
        values = [(F(1, z*z), z) for z in range(lo, hi+1) if z % 3 != 2]
        for z, sources in records:
            if lo <= z <= hi:
                c = {i: h2/F(z*z) for h2, p, i in sources.values()}
                c[nv] = F(-1)
                exact_rows.append((c, -F(1, z*z)))
                values.append(((1+sum((h2*q[i] for h2, p, i in sources.values()), F(0)))/F(z*z), z))
        upper, worst = max(values)
        require(worst == data['worst_endpoint'], 'literal worst band endpoint')
        aty = [F(0)]*(nv+1)
        lower = F(0)
        for item in data['dual_support']:
            d = F(item['value'])
            require(d <= 0, 'band dual sign')
            c, b = exact_rows[item['row']]
            lower += d*b
            for i, a in c.items():
                aty[i] += d*a
        require(aty[nv] <= 1, 'unbounded objective column dual')
        lower -= sum((max(v, F(0)) for v in aty[:nv]), F(0))
        require(F(data['certified_dual_lower']) <= lower <= upper <= F(data['certified_max']),
                'rational band primal-dual enclosure')
