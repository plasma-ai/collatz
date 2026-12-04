"""Exact max-envelope tests and finite exceptions to bounded-switch lemmas.

This does not check the unbounded-switch floor. All inputs retain their
actual inverse root, native coset, composed parity, and halt guards.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from util.newton import differences, inverse_root
from util.normal_form import (
    SPECS,
    arc_cylinder,
    block,
    original,
    replay,
    require,
)
from util.root_reserve import J, extend

CONFIGS = {
    'ge': (F(8, 7), 3, 512),
    'nine': (F(16, 15), 5, 4096),
    'eleven': (F(51, 50), 4, 2048),
}


def evaluate(kind, path, ranks=False):
    p, q, coset = SPECS[kind]
    h, D, theta = p - q, 3 * q - p, F(7 * q, 16)
    require(D > 0 and theta >= 1, 'max envelope hypotheses')
    Ks, es = zip(*path)
    As = differences(Ks)
    Ms = [max(D * abs(a), 2**b) for b, a in enumerate(As)]
    r = 0
    vals, rs = [], []
    for b, (K, e) in enumerate(path):
        if b:
            r += e != es[b - 1]
        rs.append(r)
        vals.append(F(Ks[0] ** 5, q**b) * theta**r * Ms[b])
        require(K >= 1 and original(kind, K, e) > 1, 'ordinary positive source')
        if coset is not None:
            require((q * K - e) % h == coset, 'native coset')
        if b:
            require(Ms[b] <= 2 * Ms[b - 1], 'max carry contraction')
            require(vals[b] <= F(7, 8) * vals[b - 1], 'financed contraction')
            require(
                replay(original(kind, *path[b - 1]), block(kind, es[b - 1]))
                == original(kind, K, e),
                'literal block and halt guards',
            )
    result = {
        'root': path[0],
        'edges': len(path) - 1,
        'switches': rs,
        'min_nonterminal_floor': str(min(vals[:-1], default=F(2))),
        'floor_failures': [b for b in range(len(path) - 1) if vals[b] <= 1],
        'As': As if ranks else As[-4:],
    }
    if ranks:
        result['path'] = path
        result['Gamma'] = [str(v) for v in vals]
        result['ranks'] = [J(v, F(7, 8)) for v in vals]
        for b in range(len(path) - 1):
            require(
                (result['ranks'][b] > result['ranks'][b + 1]) == (vals[b] > 1),
                'payment iff source floor',
            )
    return result, vals, rs


def symbolic_constants(kind):
    p, q, _ = SPECS[kind]
    b, cap, cutoff = CONFIGS[kind]
    Q = q.bit_length() - 1
    require(q == 2**Q, 'dyadic denominator')
    require(p**b.denominator < q**b.numerator, 'exact rational beta upper bound')
    require(7**5 > 2**14, 'theta log lower bound')
    require(cutoff & (cutoff - 1) == 0, 'binary cutoff')
    kappa = F(cutoff.bit_length() - 1, Q)
    gamma, tau = F(Q - 1, Q), F(5 * Q - 6, 5 * Q)
    epsilon = F(1, q * cutoff)
    rows = []
    for r in range(cap + 1):
        S = sum((b**j for j in range(r + 1)), F(0))
        T = sum((b**j for j in range(r)), F(0))
        coefficient = 5 - gamma * S
        margin = coefficient * kappa + r * tau - gamma * (b + epsilon) * T
        require(coefficient > 0 and margin > 0, ('analytic floor margin', kind, r))
        rows.append(
            {
                'r': r,
                'root_exponent_margin': str(coefficient),
                'log_q_Gamma_lower_margin': str(margin),
            }
        )
    return {
        'beta_upper': str(b),
        'switch_cap': cap,
        'root_cutoff': cutoff,
        'analytic_margins': rows,
    }


def finite_exceptions(kind):
    p, q, coset = SPECS[kind]
    _, switch_cap, cutoff = CONFIGS[kind]
    roots = edges = covered_vertices = 0
    min_floor = None
    longest = None
    for k in range(1, cutoff):
        for e in (0, 1):
            if coset is not None and (q * k - e) % (p - q) != coset:
                continue
            if len(inverse_root(p, q, k, e)) != 1:
                continue
            roots += 1
            path = extend(p, q, k, e, 256)
            row, vals, switches = evaluate(kind, path)
            edges += len(path) - 1
            if longest is None or row['edges'] > longest['edges']:
                longest = row
            for B, value in enumerate(vals[:-1]):
                if switches[B] <= switch_cap:
                    require(
                        value > 1, ('bounded-switch finite exception', kind, path, B)
                    )
                    covered_vertices += 1
                    min_floor = value if min_floor is None else min(min_floor, value)
    return {
        'actual_roots': roots,
        'literal_edges': edges,
        'covered_nonterminal_vertices': covered_vertices,
        'min_covered_floor': str(min_floor),
        'longest_actual_path': longest,
    }


def first_tests(kind):
    p, q, coset = SPECS[kind]
    rows, seen = [], set()
    for size in range(2, 9):
        for es in product((0, 1), repeat=size):
            k = arc_cylinder(p, q, es, coset)[0]
            path = extend(p, q, k, es[0], 256)
            if path[0] in seen:
                continue
            seen.add(path[0])
            row, _, _ = evaluate(kind, path)
            require(not row['floor_failures'], 'finite first-test floor')
    for name, es in (
        ('constant', (0,) * 65),
        ('alternating', tuple(j % 2 for j in range(65))),
        ('thue_morse', tuple(j.bit_count() % 2 for j in range(65))),
        ('one_switch', (0,) + (1,) * 65),
        ('two_long_runs', (0,) * 33 + (1,) * 33 + (0,) * 33),
    ):
        k = arc_cylinder(p, q, es, coset)[0]
        path = extend(p, q, k, es[0], 256)
        row, _, _ = evaluate(kind, path)
        require(not row['floor_failures'], 'long native first-test floor')
        row['word'] = name
        rows.append(row)
    return {'distinct_short_roots': len(seen), 'long_prefixes': rows}


def run():
    out = {}
    for kind in SPECS:
        out[kind] = {
            'symbolic': symbolic_constants(kind),
            'finite_exceptions': finite_exceptions(kind),
            'first_tests': first_tests(kind),
        }
    out['native_ge_witnesses'] = []
    for t in (12888, 386520):
        d = {88: 8, 19: 9}[t % 128]
        path = extend(243, 128, (115 * t - d) // 128, 9 - d, 256)
        row, _, _ = evaluate('ge', path, True)
        row['t_path'] = [(128 * K - e + 9) // 115 for K, e in path]
        out['native_ge_witnesses'].append(row)
    require(56**16 < 2**93 and 3**12 > 2**19, 'signed-clock conditional bridge')
    loss, switch_log = F(325, 3), F(93, 16)
    case_a = [100 - loss * F(6, 7), 105 - loss * switch_log / 7, -205 - loss * F(9, 7)]
    case_b = [100 - loss * F(5, 6), 105 - loss * switch_log / 6, -205 - loss / 6]
    require(case_a == [F(50, 7), F(1685, 112), -F(2410, 7)], 'first clock case')
    require(case_b == [F(175, 18), F(5, 96), -F(4015, 18)], 'second clock case')
    require(min(case_a[2], case_b[2]) > -345, 'nonterminal conditional clock floor')
    out['conditional_ge_clock_floor'] = {
        'nonterminal_floor': -345,
        'all_native_floor': -745,
        'case_coefficients': [[str(x) for x in row] for row in (case_a, case_b)],
        'premise': 'max-reserve floor at every nonterminal GE arc state',
    }
    out['q2_control'] = {
        'unfinanced_contraction': '1',
        'theta': '7/8',
        'uniform_strict_contraction': False,
    }
    out['scope'] = (
        'Bounded-switch domains proved by analytic bounds plus exact finite exceptions; unbounded-switch floor open.'
    )
    return out
