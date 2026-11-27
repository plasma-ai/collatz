"""Exact primitive-source exits and native persistent-ray controls."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import json
from . import source_contexts as core
from .checks import require
from .source_rays import A, B, C, primitive_ray

def v2(z):
    require(z > 0, 'z > 0')
    return (z & -z).bit_length() - 1

def lifetime(w, j, ray, cap=64):
    d, z0, _, gmax = ray
    z = z0
    zs, future, seen = ([], [], {})
    period = None
    for t in range(cap):
        if z in seen:
            period = t - seen[z]
            break
        seen[z] = t
        k = v2(z)
        if k not in (422, 423):
            break
        zs.append(z)
        future.append(k - 422)
        z = A * 3 ** (k - 422) * (z // 2 ** k) + d
    else:
        raise AssertionError('Need a longer explicit lifetime test')
    require(future[:j + 2] == list(w[j:]) or period is not None, 'future[:j + 2] == list(w[j:]) or period is not None')
    if period is not None:
        require(d == B - A and z0 == B and (period == 1), 'd == B - A and z0 == B and (period == 1)')
        return {'period': 1, 'primitive_offset': str(d)}
    k = v2(z)
    require(k not in (422, 423), 'k not in (422, 423)')
    require(len(future) == j + 2, 'len(future) == j + 2')
    full = tuple(w[:j]) + tuple(future)
    core.C = d
    phases = []
    for i in range(len(future) - j):
        rho, M = core.rho(full[i:i + 2 * j + 1], j)
        carry, rem = divmod(zs[i] - rho, M)
        require(rem == 0 and carry >= 0, 'rem == 0 and carry >= 0')
        phases.append({'phase': i, 'primitive_carry': carry, 'max_odd_scale': min(gmax, (M - 1) // zs[i])})
    require(len(phases) == 2, 'len(phases) == 2')
    survived = (min((p['max_odd_scale'] for p in phases)) + 1) // 2
    return {'primitive_offset': str(d), 'primitive_source': str(z0), 'word': ''.join(map(str, w)), 'initial_scales': (gmax + 1) // 2, 'complete_zero_edge_scales': survived, 'valid_future_inputs': len(future), 'next_valuation': k, 'phases': phases}

def native_context(word, i, j, t, p, d):
    future = [word[k % len(word)] for k in range(i, i + j + t + 1)]
    past = [word[k % len(word)] for k in range(i - j, i)]
    r2, e2 = (2 ** future[-1], future[-1] + 1)
    for s in future[-2::-1]:
        r2 = (r2 - d) * pow(p, -1, 2 ** e2) % 2 ** e2 * 2 ** s
        e2 += s
    e3, r3 = (1, d % p)
    for s in past:
        e3 += 1
        m = p ** e3
        r3 = (p * r3 * pow(2, -s, m) + d) % m
    m2, m3 = (2 ** e2, p ** e3)
    return (r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3)

def check_all():
    rows = []
    for j in range(4):
        examples = []
        counts = Counter()
        for w in product((0, 1), repeat=2 * j + 2):
            core.C = 1
            R, L = core.rho(w, j)
            _, M = core.rho(w[:2 * j + 1], j)
            ray = primitive_ray(R, L, M, B - A)
            if ray is None:
                continue
            record = lifetime(w, j, ray)
            examples.append(record)
            if 'period' in record:
                counts['boundary_fixed_ray'] += 1
            else:
                counts['transient_rays'] += 1
                counts['initial_pairs'] += record['initial_scales']
                counts['complete_zero_edge_pairs'] += record['complete_zero_edge_scales']
                counts[f"next_v2_{record['next_valuation']}"] += 1
        row = {'radius': j, 'counts': dict(counts), 'examples': examples}
        rows.append(row)
    controls = []
    for p, d, cycle in [(3, -1, (14, 20)), (5, 1, (66, 166, 416)), (5, 1, (86, 216, 136))]:
        word = tuple(map(v2, cycle))
        j = len(cycle) - 1
        checks = 0
        for i, z in enumerate(cycle):
            require(p * (z // 2 ** word[i]) + d == cycle[(i + 1) % len(cycle)], 'p * (z // 2 ** word[i]) + d == cycle[(i + 1) % len(cycle)]')
            _, M = native_context(word, i, j, 0, p, d)
            require(z < M, 'z < M')
            for t in range(2, 2 * len(cycle) + 5):
                R, L = native_context(word, i, j, t, p, d)
                require(R == z, 'R == z')
                ray = primitive_ray(R, L, M, 1)
                require(ray == (1, z, 0, 1), 'ray == (1, z, 0, 1)')
                checks += 1
        controls.append({'p': p, 'offset': d, 'cycle': cycle, 'radius': j, 'ray_checks': checks, 'persistent_denominator': 1})
    out = {'finite_primitive_lifetimes': rows, 'native_controls': controls}
    expected = json.loads((Path(__file__).parents[1] / 'assets/source_path_witnesses.json').read_text())['lifetimes']
    require(json.loads(json.dumps(out)) == expected, 'exact lifetime witnesses and native controls')
    return out
