"""Exact finite max-transfer closures; all native plus cycles are retained.

The graph is the full R^N-forward closure of the stated seeds, with v at
every vertex of that finite graph. This is a lower enclosure of the global
maximal envelope, not an upper bound on omitted sources or endpoints.
All comparisons and source contributions use rational fourth powers.
Printed masses and ratios are diagnostics, except the explicit rational
fourth-root enclosure of total mass. Cycle multipliers must be below one.
"""
from collections import Counter, deque
from fractions import Fraction
from math import exp, isqrt, log
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / 'assets'


def need(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def a(m):
    x, z = m + 1, 1
    while x % 3 == 0:
        x //= 3
        z *= 2
    return z


def v4(m):
    return Fraction(a(m) ** 4, (m + 1) ** 5)


def jump(m, N=1, multiplier=3, sign=1):
    x, O, T = m, 0, 0
    points = [m]
    for _ in range(N):
        t = max(1, x.bit_length() - 1)
        for _ in range(t):
            odd = x & 1
            x = (multiplier * x + sign) // 2 if odd else x // 2
            O += odd
        T += t
        points.append(x)
    return x, O, T, points


def log4(q):
    return (log(q.numerator) - log(q.denominator)) / 4


def root_floor(q, denominator=2**256):
    # floor(D*q^(1/4)), with no floating comparisons.
    n = (q.numerator * denominator**4) // q.denominator
    r = isqrt(isqrt(n))
    need(r**4 * q.denominator <= q.numerator * denominator**4,
         "invalid lower fourth root")
    need((r+1)**4 * q.denominator > q.numerator * denominator**4,
         "invalid upper fourth root")
    return r


def recertify():
    rows = json.loads((ASSETS / 'single_term_witnesses.json').read_text())
    counts = Counter()
    for row in rows:
        m, N = int(row['m']), row['N']
        y, O, T, pts = jump(m, N)
        need(min(pts) >= 3, (m, N, 'non-exterior certificate'))
        need((y, O, T, a(m), a(y)) ==
             (int(row['y']), row['O'], row['T'], row['a_m'], row['a_y']),
             (m, N, 'bad orbit fields'))
        need(3**O * a(m)**4 * (y+1)**5 >
             2**T * a(y)**4 * (m+1)**5, (m, N, 'no violation'))
        counts[N] += 1
    print(json.dumps(dict(test='recertify', sources=len(rows), by_depth=counts)), flush=True)
    return [int(row['m']) for row in rows]


def make_graph(seeds, N, multiplier=3, sign=1, node_cap=500000, bit_cap=20000):
    edges = {}
    for m in seeds:
        x = m
        for _ in range(2000):
            if x in edges:
                break
            need(len(edges) < node_cap and x.bit_length() < bit_cap,
                 ('finite construction cap exhausted', m, x.bit_length()))
            y, O, T, _ = jump(x, N, multiplier, sign)
            edges[x] = (y, Fraction(multiplier**O, 2**T))
            x = y
        else:
            raise RuntimeError(('forward closure cap exhausted', m))
    return edges


def close_max(edges, states=None):
    # Remove incoming trees, propagating exact max values toward the cycles.
    h = {x: v4(x) for x in edges}
    owner = {x: x for x in edges}
    indeg = {x: 0 for x in edges}
    for y, _ in edges.values():
        need(y in edges, 'unclosed graph')
        indeg[y] += 1
    queue = deque(x for x in edges if indeg[x] == 0)
    while queue:
        x = queue.popleft()
        y, q = edges[x]
        term = q*h[x]
        if term > h[y]:
            h[y], owner[y] = term, owner[x]
        indeg[y] -= 1
        if indeg[y] == 0:
            queue.append(y)
    cycles = []
    unseen = {x for x in edges if indeg[x] > 0}
    while unseen:
        x = min(unseen)
        cycle = [x]
        y, prod = edges[x]
        while y != x:
            cycle.append(y)
            z, q = edges[y]
            prod *= q
            y = z
        if prod >= 1:
            return dict(expanding_cycle=cycle, fourth_product=str(prod))
        # A second full turn only diminishes each originating contribution.
        for z in cycle:
            y, term, source = z, h[z], owner[z]
            for _ in range(len(cycle)):
                y, q = edges[y]
                term *= q
                if term > h[y]:
                    h[y], owner[y] = term, source
        unseen.difference_update(cycle)
        cycles.append(dict(vertices=cycle, fourth_product=str(prod)))
    for x, (y, q) in edges.items():
        need(h[x] >= v4(x) and h[y] >= q*h[x], ('max closure', x, y))
    if states is not None:
        states.update(h)
    # Lower-bound witnesses establish minimality: every h[y] has a source
    # path that attains it, checked independently below at the changed nodes.
    changed = [y for y in edges if h[y] > v4(y)]
    for y in changed:
        x, q = owner[y], Fraction(1)
        for _ in range(len(edges) + 1):
            if x == y and q*v4(owner[y]) == h[y]:
                break
            x, qstep = edges[x]
            q *= qstep
        else:
            raise RuntimeError(('no attaining path', y, owner[y]))
    D = 2**256
    lower = sum(root_floor(q, D) for q in h.values())
    vlo = sum(root_floor(v4(x), D) for x in edges)
    upper = lower + len(h)
    worst = sorted(changed, key=lambda x: h[x]/v4(x), reverse=True)[:8]
    return dict(vertices=len(edges), changed=len(changed), cycles=cycles,
                total_mass_lower=f'{lower}/{D}', total_mass_upper=f'{upper}/{D}',
                excess_mass_lower=f'{max(0,lower-vlo-len(h))}/{D}',
                excess_mass_upper=f'{upper-vlo}/{D}',
                mass_diagnostic=lower/D, baseline_diagnostic=vlo/D,
                excess_diagnostic=(lower-vlo)/D,
                top=[dict(y=str(y), owner=str(owner[y]),
                          ratio_diagnostic=exp(log4(h[y]/v4(y))),
                          fourth=str(h[y])) for y in worst])


def pulse_repair(edges, expected):
    h = {x:v4(x) for x in edges}
    initial_bad = {x for x,(y,q) in edges.items() if q*h[x] > h[y]}
    pulses=[]
    for m in sorted(initial_bad):
        y,q=edges[m]
        if q*h[m] <= h[y]:
            continue
        need(h[m] == v4(m), ('pulse source is no longer an original atom',m))
        x=m
        changed=[]
        for _ in range(len(edges)+1):
            y,q=edges[x]
            if q*h[x] <= h[y]:
                break
            h[y]=q*h[x]
            changed.append(y)
            x=y
        else:
            raise RuntimeError(('pulse has not terminated in finite graph',m))
        # This is the finite boundary check. Every changed vertex's outgoing
        # edge is paid; every other outgoing edge only gains at its target.
        for x in [m]+changed:
            y,q=edges[x]
            need(q*h[x] <= h[y], ('unpaid completed-pulse boundary',m,x,y))
        pulses.append(dict(m=str(m),raised=len(changed),end=str(y)))
    need(h==expected,'pulse order does not give the least envelope')
    return dict(initial_bad_sources=len(initial_bad),pulses=len(pulses),
                changed_events=sum(p['raised'] for p in pulses),
                longest_pulse=max((p['raised'] for p in pulses),default=0),
                pulse_sources=[p['m'] for p in pulses],
                pulse_records=pulses)


def analytic_controls():
    need(2**279 > 20**64, 'two-renewal ell-p constant')
    m = 193750432677795965819
    y, O, T, _ = jump(m, 16)
    need(y > m and Fraction(3**O, 2**T) > 1 and
         v4(m)*Fraction(3**O, 2**T) > v4(y),
         'nonincreasing-correction obstruction')
    for J in (3, 5, 9, 17, 33, 65, 129):
        m, y = 3*2**(J-1)-1, (3**J-1)//2
        z, O, T, _ = jump(m)
        term = v4(m)*Fraction(3**O, 2**T)
        need((z, O, T) == (y, J-1, J), 'moving correction spike')
        need(term > 16*v4(y), 'first correction exceeds half the source term')
        if J >= 5:
            need(term*Fraction(y**4,16) > 1, 'eventual smooth-power obstruction test')
    # A cardinality-only abstraction can keep its one atom in the one
    # all-odd slot at each band. It must relabel the actual endpoint to do
    # so; this explicitly records the native information it discarded.
    k, coefficient, labels = 4, Fraction(1), []
    for _ in range(6):
        source = 2**(k+1)-1
        y, O, T, _ = jump(source)
        need(O == T == k and y == 2*3**k-1, 'all-odd counting slot')
        next_k = y.bit_length()-1
        relabeled = 2**(next_k+1)-1
        need(next_k > k and relabeled != y, 'count-only abstraction discards endpoint identity')
        coefficient *= Fraction(3,2)**k
        labels.append([k,next_k])
        k = next_k
    need(coefficient > 1, 'growing atom in the comparison abstraction')
    print(json.dumps(dict(test='exact_analytic_controls', count_only_height_steps=labels)),flush=True)


def run():
    analytic_controls()
    witnesses = recertify()
    panel = json.loads((ASSETS / 'structured_sources.json').read_text())
    panel += witnesses + [13, 20, 63728127]
    for j in (3, 5, 9, 17, 33, 65):
        panel += [(3**j-1)//2, (3**(j+1)-1)//4]
    panel += [2**(j+1)-1 for j in (8, 16, 32, 64, 128)]
    results = []
    for N in (1, 2, 4, 8, 12, 16, 24, 32):
        graph = make_graph(sorted(set(panel) | set(range(1, 4097))), N)
        states={}
        r = close_max(graph,states)
        pulse=pulse_repair(graph,states)
        r['pulses']=pulse
        r.update(test='finite_max_closure', N=N, initial_seeds=4096+len(set(panel)-set(range(1,4097))))
        results.append(r)
        if N == 16:
            need(r['vertices'] == 4259 and r['changed'] == 3 and
                 pulse['initial_bad_sources'] == 20 and pulse['pulses'] == 8,
                 'declared depth-16 finite-patch coverage')
            need(Fraction(8,10**25) < Fraction(r['excess_mass_lower']) and
                 Fraction(r['excess_mass_upper']) < Fraction(9,10**25),
                 'declared depth-16 correction mass enclosure')
        if N == 1:
            need(r['vertices'] == 5263 and r['changed'] == 761 and pulse['pulses'] == 480,
                 'declared one-renewal finite-patch coverage')
        print(json.dumps({k:v for k,v in r.items() if k not in ('top','pulses','total_mass_lower','total_mass_upper','excess_mass_lower','excess_mass_upper')} |
                         {'pulse_summary':{k:v for k,v in pulse.items() if k not in ('pulse_sources','pulse_records')}}),flush=True)
    minus = close_max(make_graph([10],16,3,-1))
    need(minus.get('expanding_cycle') == [10] and
         Fraction(minus['fourth_product']) == Fraction(9,8)**16,
         ('minus control', minus))
    print(json.dumps(dict(test='minus_control', **minus)), flush=True)
    results.append(dict(test='minus_control', **minus))
    return results


if __name__ == '__main__':
    run()
