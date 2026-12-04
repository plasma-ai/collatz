"""Targeted tests of the proposed subspace induction; no path census.

All integer claims below use exact arithmetic. Logarithms are diagnostics.
Required witnesses are corpus assets; no discovery search is replayed.
"""

import itertools
import json
import math
from pathlib import Path
import gmpy2 as gp
from gmpy2 import mpz, mpq


def require(checker, condition, name):
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def unit(x):
    return x > 0 and gp.gcd(x, 6) == 1


def lg(x):
    x = mpz(x)
    shift = max(0, x.bit_length() - 64)
    return math.log2(int(x >> shift)) + shift


def prod(xs):
    out = mpz(1)
    for x in xs:
        out *= x
    return out


def path(checker, source, edges, floor=True):
    m = [mpz(source)]
    B, E = ([0], [0])
    require(checker, unit(m[0]), 'source unit')
    for d, k, c in edges:
        c = mpz(c)
        require(checker, d >= 2 and k >= 2 and unit(c), 'edge domain')
        q, rem = divmod(3**d * m[-1] + c, mpz(1) << k)
        require(checker, rem == 0 and unit(q), 'integral unit bank')
        if floor:
            require(checker, c**1000 <= mpz(1) << 951 * k, 'exact floor')
        m.append(q)
        B.append(B[-1] + k)
        E.append(E[-1] + d)
    xs = [mpz(3) ** E[-1] * m[0]]
    xs += [
        mpz(3) ** (E[-1] - E[i + 1]) * c << B[i] for i, (d, k, c) in enumerate(edges)
    ]
    X = m[-1] << B[-1]
    require(checker, sum(xs) == X, 'full positive sum')
    return {'m': m, 'B': B, 'E': E, 'x': xs, 'X': X, 'edges': edges}


def crt_ones(checker, ks):
    N = sum(ks)
    Y, B = (mpz(0), 0)
    for k in ks:
        Y = mpz(3) ** k * Y + (mpz(1) << B)
        B += k
    modulus = mpz(1) << N + 1
    source = ((mpz(1) << N) - Y) * gp.invert(mpz(3) ** N, modulus) % modulus
    if source % 3 == 0:
        source += modulus
    return path(checker, source, [(k, k, mpz(1)) for k in ks])


def witness(checker, source, edges):
    p = path(checker, source, edges, floor=False)
    N = p['B'][-1]
    raw = p['m'][0] * prod((c for d, k, c in edges))
    return {
        'source': str(source),
        'edges': [[d, k, str(c)] for d, k, c in edges],
        'banks': [str(x) for x in p['m']],
        'floor_exact': all((mpz(c) ** 1000 <= mpz(1) << 951 * k for d, k, c in edges)),
        'floor_bit_surrogate': all(
            (int(c).bit_length() <= 0.951 * k + 1 for d, k, c in edges)
        ),
        'positive_excess_exact': {
            str(q): mpz(1) << q * N > raw**q * p['X'] * mpz(len(edges) + 1) ** q
            for q in (50, 100, 200)
        },
        'gain': N - lg(raw),
        'logX': lg(p['X']),
    }


def run(checker, here):
    results = {}
    p = path(checker, 1, [(2, 4, 7)])
    require(checker, p['m'][-1] == 1 and mpz(3) ** 2 < mpz(1) << 4, 'S2 counterexample')
    results['S2_counterexample'] = witness(checker, 1, [(2, 4, 7)])
    tails = []
    for K, k in [(1000, 2), (2000, 40)]:
        p = crt_ones(checker, [K, k])
        r0 = mpq(mpz(3) ** k + (mpz(1) << K), mpz(3) ** (K + k))
        ratio = r0 * mpq(mpz(3) ** K, mpz(1) << K)
        require(
            checker, ratio**1000 * (mpz(1) << 49 * K) > 1, 'sharp-drop tail inequality'
        )
        tails.append(
            {
                'K': K,
                'next_K': k,
                'source': str(p['m'][0]),
                'banks': [str(v) for v in p['m']],
                'ratio_log2': lg(ratio.numerator) - lg(ratio.denominator) + 0.049 * K,
            }
        )
    results['sharp_drop'] = tails
    p = crt_ones(checker, [3, 4, 5])
    relations = 0
    for coeff in itertools.product(range(-3, 4), repeat=4):
        if any(coeff) and sum((a * x for a, x in zip(coeff, p['x']))) == 0:
            relations += 1
    require(checker, relations == 0, 'chain lemma finite test')
    results['chain_lemma'] = {
        'clock_word': [3, 4, 5],
        'A': 3,
        'vectors': 7**4 - 1,
        'relations': relations,
    }
    inputs = json.loads((here / 'assets/threshold_witnesses.json').read_text())
    for key in ('one_edge', 'two_edge'):
        results[key] = [
            witness(
                checker,
                mpz(row['source']),
                [(d, k, mpz(c)) for d, k, c in row['edges']],
            )
            for row in inputs[key]
        ]
    for key, clocks, length in (
        ('one_edge', [196, 589, 1061], 1),
        ('two_edge', [160, 272, 384], 2),
    ):
        require(
            checker,
            [row['edges'][0][1] for row in results[key]] == clocks,
            key + ': stated witness clocks',
        )
        require(
            checker,
            all(len(row['edges']) == length for row in results[key]),
            key + ': stated witness lengths',
        )
        if length == 2:
            require(
                checker,
                all(
                    d == k == row['edges'][0][1]
                    for row in results[key]
                    for d, k, _ in row['edges']
                ),
                'two-edge witnesses have the stated equal clocks',
            )
    for key, floors, signs in (
        (
            'one_edge',
            [True, False, False],
            [[True, True, True], [False, True, True], [False, False, True]],
        ),
        (
            'two_edge',
            [True, True, False],
            [[False, True, True], [False, True, True], [False, False, True]],
        ),
    ):
        require(checker, len(results[key]) == 3, key + ': three exact witnesses')
        for i, row in enumerate(results[key]):
            require(
                checker,
                row['floor_exact'] == floors[i],
                key + ': exact floor classification',
            )
            require(
                checker,
                list(row['positive_excess_exact'].values()) == signs[i],
                key + ': exact excess signs',
            )
    K = 200
    C = (mpz(1) << 191) - 1
    modulus = mpz(1) << K + 1
    M = ((mpz(1) << K) - C) * gp.invert(mpz(3) ** K, modulus) % modulus
    if M % 3 == 0:
        M += modulus
    surrogate = witness(checker, M, [(K, K, C)])
    require(
        checker,
        surrogate['floor_bit_surrogate'] and (not surrogate['floor_exact']),
        'the bit-length surrogate has an actual false positive',
    )
    results['floor_surrogate_false_positive'] = surrogate
    periodic = []
    for K, r in [(3, 3), (12, 10), (40, 4), (40, 101)]:
        p = crt_ones(checker, [K] * r)
        A, B = (mpz(3) ** K, mpz(1) << K)
        U = (A - B) * p['m'][0] + 1
        require(checker, U > 0 and U % B**r == 0, 'periodic divisibility')
        require(checker, U < 2 * A * p['m'][0], 'periodic source height')
        periodic.append(
            {
                'K': K,
                'repetitions': r,
                'source': str(p['m'][0]),
                'quotient': str(U // B**r),
                'gain': r * K - lg(p['m'][0]),
            }
        )
    results['periodic_expanding'] = periodic
    assets = here / 'assets'
    raw = json.loads((assets / 'slow_256.json').read_text())
    edges = [(x['D'], x['K'], mpz(x['C'])) for x in raw['sequence']]
    p = path(checker, raw['source'], edges)
    swaps, small_J, source_first_fail, all_price = ([], [], [], 0.0)
    J_product = mpz(1)
    for i, (e0, e1) in enumerate(zip(edges, edges[1:])):
        d0, k0, c0 = e0
        d1, k1, c1 = e1
        a0, a1 = (mpz(3) ** d0, mpz(3) ** d1)
        b0, b1 = (mpz(1) << k0, mpz(1) << k1)
        J = c0 * (a1 - b1) - c1 * (a0 - b0)
        full = a0 * a1 * p['m'][i] + a0 * c1 + b1 * c0
        require(checker, full + J == b0 * b1 * p['m'][i + 2], 'commutator identity')
        if abs(J) < b0 * b1:
            small_J.append(i)
        q, rem = divmod(a1 * p['m'][i] + c1, b1)
        if rem:
            source_first_fail.append(i)
        if rem == 0 and unit(q):
            q2, rem2 = divmod(a0 * q + c0, b0)
            if rem2 == 0 and unit(q2):
                swaps.append(i)
                require(checker, J % (b0 * b1) == 0, 'double-order divisibility')
        if J:
            core = gp.remove(abs(J) >> gp.bit_scan1(abs(J)), 3)[0]
            all_price += lg(core)
            J_product *= core
    raw_price = p['m'][0] * prod((c for d, k, c in edges))
    complete_charge_exceeds_margin = (
        J_product**100 * p['X'] * raw_price**100 > mpz(1) << 100 * p['B'][-1]
    )
    require(
        checker,
        complete_charge_exceeds_margin,
        'direct commutator price exceeds available margin',
    )
    results['adjacent_swaps'] = {
        'pairs': len(edges) - 1,
        'legal_swaps': swaps,
        'small_commutator': small_J,
        'first_edge_nonintegral_count': len(source_first_fail),
        'all_nonzero_commutator_outside_logsum': all_price,
        'direct_charge_exceeds_margin_exact': complete_charge_exceeds_margin,
        'available_margin': p['B'][-1]
        - lg(p['m'][0])
        - sum((lg(c) for d, k, c in edges))
        - lg(p['X']) / 100,
        'first_pair': {
            'source': str(p['m'][0]),
            'edge0': [int(v) for v in edges[0]],
            'edge1': [int(v) for v in edges[1]],
            'swapped_first_remainder': str(
                (mpz(3) ** edges[1][0] * p['m'][0] + edges[1][2])
                % (mpz(1) << edges[1][1])
            ),
        },
    }
    controls = []
    for row in json.loads((assets / 'floor_cycle_controls.json').read_text()):
        bank = mpz(1)
        seq = []
        for d, k in row['edges_D_K']:
            base = mpz(3) ** d * bank
            nxt = base + (mpz(1) << k) - 1 >> k
            c = (nxt << k) - base
            seq.append((d, k, c))
            bank = nxt
        p0 = path(checker, 1, seq)
        N = p0['B'][-1]
        E = p0['E'][-1]
        require(
            checker, bank == 1 and mpz(3) ** E < mpz(1) << N, 'actual contracting cycle'
        )
        require(
            checker,
            mpz(1) << 99 * N > prod((c for d, k, c in seq)) ** 100,
            'positive cycle excess',
        )
        A = mpz(3) ** E
        B = mpz(1) << N
        T = p0['X'] - A
        require(checker, A - B + T == 0, 'cycle shifted source vanishes')
        controls.append(
            {
                'length': len(seq),
                'minD': min((d for d, k, c in seq)),
                'minK': min((k for d, k, c in seq)),
                'N': N,
                'E': E,
                'carry': N - E * math.log2(3),
                'shifted_source_U': 0,
            }
        )
    results['cycles'] = controls
    require(
        checker,
        len(source_first_fail) == 255 and (not swaps) and (len(small_J) == 32),
        'exact adjacent-order scope',
    )
    return results
