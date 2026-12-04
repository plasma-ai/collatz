"""Exact record-forest cut witnesses for priority allocation and its controls."""
import json, sys
from fractions import Fraction as F
from pathlib import Path
from .cohort_compression import geometry, priority
from util.clipped_records import forest, step
ROOT = Path(__file__).resolve().parents[2] / 'assets' / 'paid'
sys.set_int_max_str_digits(100000)

def antichain(Y, N):
    data = json.loads((ROOT / f'compressed_solve_{Y}_{N}_full.json').read_text())
    g = geometry(N, True)
    variables, rows, incoming, active, aggregate, edges, parents, counts = g
    U = {d['record']: F(d['U']) for d in data['aggregate_excess']}
    C, W, O, q = priority(Y, N, g, U)
    cuts = []
    for root in range(1, N + 1):
        if not edges[root] or edges[root][0] <= N:
            continue
        stack = [(root, F(1))]
        birth_charge = capacity_charge = F(0)
        births = []
        stopped = []
        visited = set()
        while stack:
            z, clock2 = stack.pop()
            if not z not in visited:
                raise ValueError('exact mathematical obligation failed')
            visited.add(z)
            if z > Y:
                birth_charge += clock2
                births.append((z, str(clock2)))
            incoming_outside = sum((k * O[n] for n, k in parents[z]), F(0))
            capacity = W[z] - 1
            if capacity <= incoming_outside:
                capacity_charge += clock2 * capacity
                stopped.append((z, str(clock2), str(capacity)))
            else:
                stack.extend(((n, clock2 * k) for n, k in parents[z]))
        if not birth_charge + capacity_charge == O[root]:
            raise ValueError('exact mathematical obligation failed')
        chosen = {z for z, a, c in stopped}
        for z in chosen:
            n = z
            while n != root:
                n = edges[n][0]
                if not n not in chosen:
                    raise ValueError('exact mathematical obligation failed')
        if W[root] > O[root]:
            cuts.append({'boundary_record': root, 'first_exterior_record': edges[root][0], 'target_charge': str((W[root] - O[root]) / F(root * root)), 'outside_births': births, 'retention_cut': stopped, 'outside_mass': str(O[root]), 'total_mass': str(W[root]), 'visited_record_vertices': len(visited)})
    if not sum((F(c['target_charge']) for c in cuts), F(0)) == C:
        raise ValueError('exact mathematical obligation failed')
    out = {'Y': Y, 'N': N, 'escape_charge_decimal': float(C), 'positive_boundary_count': len(cuts), 'cuts': cuts}

def controls():
    baseline = []
    for Y, N in ((64, 512), (64, 2048), (256, 512), (4096, 4096), (4096, 8192)):
        edges = forest(N)
        mass = [F(int(0 < n <= Y)) for n in range(N + 1)]
        C = F(0)
        for n in range(1, N + 1):
            if edges[n]:
                z, o, m, b = edges[n]
                if z <= N:
                    mass[z] += F(3 ** (2 * o), 1 << 2 * m) * mass[n]
                else:
                    C += mass[n] / F(n * n)
        baseline.append({'Y': Y, 'N': N, 'exact_unaged_charge': str(C), 'unaged_charge_decimal': float(C), 'passes_cut': C <= F(1, Y)})
    x, h = (27, F(1))
    seen = set()
    while x != 4616:
        if not x not in seen:
            raise ValueError('exact mathematical obligation failed')
        seen.add(x)
        h *= F(3 if x & 1 else 1, 2)
        x = step(x)
    pin = (h * 27 / F(4616)) ** 8 / F(27 * 27)
    while x != 1:
        if not x not in seen:
            raise ValueError('exact mathematical obligation failed')
        seen.add(x)
        x = step(x)
    if not pin > F(2, 4096):
        raise ValueError('exact mathematical obligation failed')
    affine_limit = F(729, 65536)
    if not affine_limit > F(2, 180):
        raise ValueError('exact mathematical obligation failed')
    affine = []
    for k in range(1, 20):
        z = (1 << k + 2) - 1
        bound = F(1, 9) * F(3 * (1 << k), z) ** 8
        if not bound > affine_limit:
            raise ValueError('exact mathematical obligation failed')
        affine.append({'step_from_three': k, 'endpoint': z, 'pinning_lower': str(bound)})
    cycle_rows = []
    for a, b, y in ((3, -1, 5), (5, 1, 1)):
        x = y
        seen = set()
        cycle = []
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = step(x, a, b)
        peak = max(cycle)
        if not forest(peak, a, b)[peak] is None:
            raise ValueError('exact mathematical obligation failed')
        cycle_rows.append({'a': a, 'b': b, 'cycle': cycle, 'cemetery_peak': peak})
    out = {'baselines': baseline, 'collatz_4096_obstruction': {'source': 27, 'endpoint': 4616, 'lower': str(pin), 'lower_decimal': float(pin), 'required_upper': '1/2048'}, 'affine_all_N_obstruction': {'limiting_lower': str(affine_limit), 'all_source_cutoffs_Y_at_least': 180, 'samples': affine}, 'control_cycles': cycle_rows}
