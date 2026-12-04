"""First test of a history-dependent natural reserve, with its floor left open.

For q*K'=p*K+delta, A_B is the Bth forward difference of the actual
inverse-root history. V_B=(|A_B|+2^B)/q^B contracts by
rho=max(p-q,2*q+1)/q^2. When rho<1, J_rho(C*V_B) is total natural and
pays exactly on nonterminal states where C*V_B>1.

The script tests C=K_root^2 on finite literal native paths. It separately
retains the failure of C=K_root and the failure at the 4/3 control.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from util.newton import differences, inverse_root
from util.normal_form import (
    SPECS,
    arc_cylinder,
    arc_step,
    block,
    original,
    replay,
    require,
)


def J(value, rho):
    require(0 < rho < 1, 'quantizer requires contraction')
    answer = 0
    while value > 1:
        value *= rho
        answer += 1
    return answer


def extend(p, q, K, e, cap):
    path = inverse_root(p, q, K, e)
    while len(path) < cap:
        nx = arc_step(p, q, *path[-1])
        if nx is None:
            return path
        path.append(nx)
    raise ValueError(('explicit finite test cap reached', p, q, K, e))


def analyze(p, q, path, power, switch_factor=1):
    h = p - q
    Ks = [z[0] for z in path]
    es = [z[1] for z in path]
    As = differences(Ks)
    ds = [ep - e for e, ep in zip(es, es[1:])]
    cs = differences(ds)
    rho = F(max(h, 2 * q + 1), q * q)
    require(0 < rho < 1, 'no contraction at this control')
    Vs = [F(abs(a) + 2**j, q**j) for j, a in enumerate(As)]
    for j, c in enumerate(cs):
        require(q * As[j + 1] == h * As[j] + c, 'actual history recurrence')
        require(abs(c) <= 2**j, 'coupled binary difference')
        require(Vs[j + 1] <= rho * Vs[j], 'all-edge rational contraction')
    require(switch_factor >= 1, 'nonnegative switch financing')
    contraction = rho * switch_factor
    require(contraction < 1, 'switch creation is paid')
    switches = [0]
    for e, ep in zip(es, es[1:]):
        switches.append(switches[-1] + (e != ep))
    C = Ks[0] ** power
    vals = [C * switch_factor**r * v for r, v in zip(switches, Vs)]
    ranks = [J(v, contraction) for v in vals]
    bad = []
    for j, (a, b) in enumerate(zip(ranks, ranks[1:])):
        require(vals[j + 1] <= contraction * vals[j], 'financed switch contraction')
        require((a > b) == (vals[j] > 1), 'exact remaining floor equivalence')
        if a <= b:
            bad.append(j)
    return {
        'root': path[0],
        'length': len(path) - 1,
        'root_bits': Ks[0].bit_length(),
        'rho': str(rho),
        'power': power,
        'switch_factor': switch_factor,
        'financed_contraction': str(contraction),
        'rank_values': ranks,
        'min_nonterminal_scaled_reserve': str(min(vals[:-1], default=F(2))),
        'failed_edges': bad,
        'last_carries': As[-4:],
    }


def run():
    output = {}
    for kind, (p, q, coset) in SPECS.items():
        roots = set()
        rows = []
        edges = 0
        min_floor = None
        powers = {1: [], 2: [], 5: []}
        financed_min = None
        for size in range(2, 11):
            for es in product((0, 1), repeat=size):
                K = arc_cylinder(p, q, es, coset)[0]
                path = extend(p, q, K, es[0], 200)
                if path[0] in roots:
                    continue
                roots.add(path[0])
                for j in range(len(path) - 1):
                    require(
                        replay(original(kind, *path[j]), block(kind, path[j][1]))
                        == original(kind, *path[j + 1]),
                        'native replay',
                    )
                    edges += 1
                for power in (1, 2):
                    result = analyze(p, q, path, power)
                    if result['failed_edges']:
                        powers[power].append(result)
                    if power == 2:
                        f = F(result['min_nonterminal_scaled_reserve'])
                        min_floor = f if min_floor is None else min(f, min_floor)
                financed = analyze(p, q, path, 5, q // 4)
                fv = F(financed['min_nonterminal_scaled_reserve'])
                financed_min = fv if financed_min is None else min(fv, financed_min)
                if financed['failed_edges']:
                    powers[5].append(financed)
                if len(rows) < 2:
                    rows.append(result)

        # Long constructed words exercise constant, alternating, and aperiodic
        # prefixes at large heights; they all retain one source and its quotient.
        for name, es in (
            ('constant', (0,) * 65),
            ('alternating', tuple(j % 2 for j in range(65))),
            ('thue_morse', tuple(j.bit_count() % 2 for j in range(65))),
            ('switch_creation', (0,) + (1,) * 65),
        ):
            K = arc_cylinder(p, q, es, coset)[0]
            path = extend(p, q, K, es[0], 200)
            for j in range(len(path) - 1):
                require(
                    replay(original(kind, *path[j]), block(kind, path[j][1]))
                    == original(kind, *path[j + 1]),
                    'long native replay',
                )
                edges += 1
            result = analyze(p, q, path, 2)
            result['kind'] = name
            rows.append(result)
            if result['failed_edges']:
                powers[2].append(result)
            financed = analyze(p, q, path, 5, q // 4)
            if financed['failed_edges']:
                powers[5].append(financed)

        require(not powers[2], 'retained native power-two finite first test')
        require(not powers[5], 'retained native financed finite first test')
        output[kind] = {
            'distinct_short_roots': len(roots),
            'literal_edges': edges,
            'power1_failure_count': len(powers[1]),
            'power1_first_failure': powers[1][:1],
            'power2_failure_count': len(powers[2]),
            'power2_failures': powers[2][:2],
            'financed_power5_failure_count': len(powers[5]),
            'financed_power5_failures': powers[5][:2],
            'min_short_financed_value': str(financed_min),
            'min_short_nonterminal_power2_value': str(min_floor),
            'selected_power2_rows': rows,
        }

    supplied = []
    for t in (12888, 24467, 386520, 733784, 1393043):
        d = {88: 8, 19: 9}[t % 128]
        K, e = (115 * t - d) // 128, 9 - d
        path = extend(243, 128, K, e, 200)
        row = analyze(243, 128, path, 2)
        row['supplied_t'] = t
        row['t_path'] = [(128 * k - bit + 9) // 115 for k, bit in path]
        row['financed_power5'] = analyze(243, 128, path, 5, 32)
        supplied.append(row)
    output['supplied_ge_chains'] = supplied

    path4 = extend(4, 3, 2, 0, 200)
    output['four_thirds_control'] = {'path': path4, 'result': analyze(4, 3, path4, 2)}
    require(
        bool(output['four_thirds_control']['result']['failed_edges']),
        '4/3 expected counterexample',
    )
    output['q2_control'] = {
        'p': 3,
        'q': 2,
        'rho': '5/4',
        'contraction_hypothesis': False,
    }
    output['scope'] = (
        'Native power-two floor is open. Passing finite cases proves no lower bound.'
    )
    return output
