"""Exact finite GE_bin window, run, guard and control checks.

Called by the owning evidence/main.py. No infinite exclusion is inferred.
"""

from fractions import Fraction as Q
from itertools import product


P, R = 243, 128
C = (287, 251)
D = (107, 106)
G = (91, 39)
WORDS = ('1101110', '1110110')


def need(condition, detail):
    if not condition:
        raise AssertionError(detail)


def prefix_start(code, constants=D):
    modulus = R ** len(code)
    inv = pow(P, -1, modulus)
    value = 0
    for bit in reversed(code):
        value = ((R * value - constants[bit]) * inv) % modulus
    return value or modulus


def replay(code):
    z = prefix_start(code)
    x = 36 * z + 31
    original = x
    zs = [z]
    ys = [z + 1]
    for bit in code:
        need(x % 128 == G[bit], ('guard', bit, x))
        y = x
        for parity in WORDS[bit]:
            need(y % 2 == int(parity), ('literal parity', bit, y))
            y = (3 * y + 1) // 2 if y % 2 else y // 2
        need((P * z + D[bit]) % R == 0, ('normalized guard', z, bit))
        z = (P * z + D[bit]) // R
        need(y == (P * x + C[bit]) // R == 36 * z + 31, ('conjugacy', x, z, y))
        need(y > x, ('positive expansion', x, y))
        x = y
        zs.append(z)
        ys.append(z + 1)
        need(ys[-1] == (243 * ys[-2]) // 128, 'floor-map dictionary')
        need(243 * ys[-2] - 128 * ys[-1] == 8 + bit, 'floor remainder')
    # Every repeated length-m block uses the same affine map. Test the exact
    # divisibility and the positive height bound before using its asymptotic corollary.
    for m in range(1, min(8, len(code)) + 1):
        for i in range(len(code) - m + 1):
            for j in range(i + 1, len(code) - m + 1):
                if code[i : i + m] == code[j : j + m]:
                    need((ys[j] - ys[i]) % (128**m) == 0, 'repetition divisibility')
                    need(
                        0 < ys[j] - ys[i] < ys[0] * Q(243, 128) ** j,
                        'repetition height',
                    )
    return {'code': ''.join(map(str, code)), 'z0': zs[0], 'x0': original, 'z_end': z}


def affine_word(word, multiplier=3, offset=1):
    a, b, denominator = 1, 0, 1
    for parity in word:
        if parity == '1':
            a *= multiplier
            b = multiplier * b + offset * denominator
        denominator *= 2
    guards = []
    for x in range(128):
        y, got = x, ''
        for _ in range(7):
            got += str(y % 2)
            y = (multiplier * y + offset) // 2 if y % 2 else y // 2
        if got == word:
            need(denominator * y == a * x + b, 'control affine map')
            guards.append(x)
    need(len(guards) == 1, 'unique control guard')
    return {'a': a, 'c': b, 'denominator': denominator, 'guard': guards[0]}


def circular_width(intervals):
    # Called only for multipliers 1,2,3; no individual arc wraps more than once.
    arcs = []
    for lo, hi in intervals:
        k = lo.numerator // lo.denominator
        lo, hi = lo - k, hi - k
        if hi <= 1:
            arcs.append((lo, hi))
        else:
            arcs.extend(((lo, Q(1)), (Q(0), hi - 1)))
    arcs.sort()
    merged = []
    for lo, hi in arcs:
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))
    gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
    gaps.append(1 + merged[0][0] - merged[-1][1])
    return 1 - max(gaps)


def window_checks():
    results = {}
    count = 0
    for length in range(1, 11):
        for code in product((0, 1), repeat=length):
            replay(code)
            count += 1
    results['normalized_prefixes_checked'] = count
    # 0011 has both 00 and 11: a direct finite failure of forced balancedness.
    results['unbalanced_actual_witness'] = replay((0, 0, 1, 1))
    results['arbitrary_runs_witness'] = replay(
        tuple([0] + [1] * 8 + [0] + [1] * 20 + [0, 1])
    )
    results['two_switch_witness'] = replay(tuple([0] * 4 + [1] * 3 + [0] * 5))
    results['three_switch_witness'] = replay(
        tuple([0] * 4 + [1] * 3 + [0] * 5 + [1] * 2)
    )
    # Each later start of a hypothetical surviving code lies in 31 mod 36.
    count = 0
    for residue in range(R**2):
        e = next((e for e in (0, 1) if residue % R == G[e]), None)
        if e is None:
            continue
        nxt = (P * residue + C[e]) // R
        if nxt % R in G:
            need(nxt % 36 == 31, ('forced 36 lattice', residue, nxt))
            count += 1
    results['two_block_classes_checked'] = count
    results['normalized_guards'] = [(-d * pow(P, -1, R)) % R for d in D]

    lo, hi = Q(251, 115), Q(287, 115)
    windows = [
        ((G[e] + Q(C[e], P) + Q(R, P) * lo) / R, (G[e] + Q(C[e], P) + Q(R, P) * hi) / R)
        for e in (0, 1)
    ]
    results['windows'] = [[str(a), str(b)] for a, b in windows]
    transitions = []
    for a, b in product((0, 1), repeat=2):
        low = P * windows[a][0] - R * windows[b][1]
        high = P * windows[a][1] - R * windows[b][0]
        integers = [n for n in range(-100, 200) if low <= n <= high]
        digit = (C[a] + P * G[a]) // R - G[b]
        need(integers == [digit], ('N3 transition', a, b))
        transitions.append([a, b, str(low), str(high), digit])
    results['window_transitions'] = transitions
    results['scalar_multiplier_arc_widths'] = {
        str(k): str(circular_width([(k * a, k * b) for a, b in windows]))
        for k in (1, 2, 3)
    }
    for width in results['scalar_multiplier_arc_widths'].values():
        need(Q(width) > Q(1, P), 'scalar repair unexpectedly succeeds')
    need(4 * (windows[0][1] - windows[0][0]) > Q(1, P), 'exclude larger scalars')

    # Real shadow maps on the normalized error interval overlap and cover it.
    A, B = Q(106, 115), Q(107, 115)
    J106 = ((106 + R * A) / P, (106 + R * B) / P)
    J107 = ((107 + R * A) / P, (107 + R * B) / P)
    need(J106[0] == A and J107[1] == B and J106[1] > J107[0], 'IFS coverage')
    results['normalized_error_interval'] = [str(A), str(B)]
    results['normalized_ifs_overlap'] = str(J106[1] - J107[0])
    # Direct successor recursion from the normalized floor states.
    run_checks = []
    for lengths in ((1, 1, 1, 1), (1, 8, 1, 20, 1), (4, 3, 5, 2)):
        code = tuple(
            bit for i, length in enumerate(lengths) for bit in [i % 2] * length
        )
        v = prefix_start(code) + 1
        start = v
        run_records = []
        position = 0
        for i, ell in enumerate(lengths[:-1]):
            bit = i % 2
            d = 8 + bit
            U = 115 * v - d
            need(U % (128**ell) == 0, 'run divisibility')
            s = U // (128**ell)
            need(s % 2 == 1, 'exact switched run valuation')
            need(
                128**ell <= U < 115 * start * Q(243, 128) ** position,
                'run height bound',
            )
            run_records.append((ell, s, -1 if bit == 0 else 1))
            for _ in range(ell):
                v = (243 * v - d) // 128
            position += ell
        for (ell, s, sigma), (nxt, sn, _) in zip(run_records, run_records[1:]):
            need(128**nxt * sn == 243**ell * s + sigma, 'N1 exact recursion')
        run_checks.append({'lengths': lengths, 'v0': start, 'runs': run_records})
    results['run_recursion_tests'] = run_checks
    # The unshifted 0011 stream already has both extremal same-letter pairs.
    # Every finite binary stream is realized above, so finite guards do not force balance.
    for bit in (0, 1):
        want = D[bit]
        const_error = Q(want, P - R)
        need((want + R * const_error) / P == const_error, 'constant shadow')

    # A counterexample to the unrestricted two-window (<1/p) proposal, p/q=5/2.
    # n_(j+1)=ceil(5*n_j/2) exists for every positive integer n_0. The exact
    # infinite error is sum c_j*2^j/5^(j+1), c_j=0 or 1. Check finite tail bounds.
    n = 1
    digits, values = [], []
    for _ in range(100):
        values.append(n)
        nxt = (5 * n + 1) // 2
        digits.append(2 * nxt - 5 * n)
        n = nxt
    tail_lo, tail_hi = Q(0), Q(1, 3)
    for j in range(99, -1, -1):
        tail_lo = (digits[j] + 2 * tail_lo) / 5
        tail_hi = (digits[j] + 2 * tail_hi) / 5
        bounds = (Q(0), Q(2, 15)) if digits[j] == 0 else (Q(1, 5), Q(1, 3))
        need(bounds[0] <= tail_lo <= tail_hi <= bounds[1], ('5/2 shadow', j))
    results['two_window_countermodel'] = {
        'ratio': '5/2',
        'windows': [['0', '2/15'], ['1/5', '1/3']],
        'initial_values': values[:10],
        'eta_bounds': [str(1 + tail_lo), str(1 + tail_hi)],
        'narrowness': '2/15 < 1/5',
        'rho_times_total_length': '2/3',
    }

    results['native_controls'] = {
        f'{a}x{b:+}': [affine_word(w, a, b) for w in WORDS]
        for a, b in ((3, 1), (3, -1), (5, 1))
    }
    cycles = [
        (3, -1, [5, 7, 10]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]
    for a, b, cycle in cycles:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            need(((a * x + b) // 2 if x % 2 else x // 2) == y, 'native control cycle')
    results['native_control_cycles_checked'] = cycles
    need(results['normalized_prefixes_checked'] == 2046, 'complete prefix domain')
