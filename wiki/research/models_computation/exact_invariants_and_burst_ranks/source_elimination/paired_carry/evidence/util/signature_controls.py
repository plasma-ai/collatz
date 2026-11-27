"""Exact, small supporting tests for signature-crossing algebra.

No universal admission claim. One job, no external dependencies.
"""
from fractions import Fraction as Q
from math import gcd
from .common import need

def step(x, m, c):
    parity = x.numerator % 2
    return ((m * x + c) / 2 if parity else x / 2, 'O' if parity else 'E')

def cycle(x, m, c, q0):
    start, q, data, odd = (x, Q(q0), [], 0)
    while not data or x != start:
        need(len(data) < 100, 'Signature crossing: len(data) < 100')
        data.append({'x': x, 'q': q, 'H': q * (x - 1), 'odd': odd})
        x, letter = step(x, m, c)
        q *= Q(2, m) if letter == 'O' else 2
        odd += letter == 'O'
    return (data, len(data), odd)

def unit_valuation(x, p):
    a = 0
    while x.numerator % p == 0:
        x /= p
        a += 1
    while x.denominator % p == 0:
        x *= p
        a -= 1
    return (a, x)

def all_cycle_matches(m, c, x, y):
    u, lam = (x - 1, (y - 1) / (x - 1))
    left, L, A = cycle(x, m, c, 1)
    right, M, B = cycle(y, m, c, 1 / lam)
    matches, exclusions = ([], [])
    det = L * B - M * A
    need(det, 'Signature crossing: det')
    for i, p in enumerate(left):
        for j, q in enumerate(right):
            if p['H'] == 0 or q['H'] == 0:
                need(p['H'] != q['H'], "Signature crossing: p['H'] != q['H']")
                exclusions.append([i, j, 'one zero displacement'])
                continue
            ratio = p['H'] / q['H']
            alpha, unit = unit_valuation(ratio, 2)
            beta, unit = unit_valuation(unit, m)
            if unit != 1:
                exclusions.append([i, j, 'nonunit', str(unit)])
                continue
            k = Q(-alpha * B - M * beta, det)
            ell = Q(-L * beta - alpha * A, det)
            if k.denominator != 1 or ell.denominator != 1 or min(k, ell) < 0:
                exclusions.append([i, j, 'no nonnegative integer cycles', str(k), str(ell)])
                continue
            k, ell = (int(k), int(ell))
            h = p['H'] * Q(2 ** L, m ** A) ** k
            need(h == q['H'] * Q(2 ** M, m ** B) ** ell, "Signature crossing: h == q['H'] * Q(2 ** M, m ** B) ** ell")
            matches.append({'source_clock': L * k + i, 'head_clock': M * ell + j, 'source_endpoint': str(p['x']), 'head_endpoint': str(q['x']), 'root': str(u - h)})
    return {'m': m, 'c': c, 'source': str(x), 'head': str(y), 'source_cycle': [str(p['x']) for p in left], 'head_cycle': [str(p['x']) for p in right], 'source_phase_H': [str(p['H']) for p in left], 'head_phase_H': [str(p['H']) for p in right], 'source_period': [L, A], 'head_period': [M, B], 'all_prefix_matches': matches, 'excluded_phase_pairs': exclusions}

def residual(x, y, U, V):
    need(gcd(U, V) == 1, 'Signature crossing: gcd(U, V) == 1')
    n = U * (y - 1) - V * (x - 1)
    need(n.denominator == 1, 'Signature crossing: n.denominator == 1')
    return int(n)

def update(x, y, U, V, side, m, c):
    N = residual(x, y, U, V)
    beta = m + c - 2
    if side == 'source':
        x1, letter = step(x, m, c)
        y1 = y
        if letter == 'E':
            g = gcd(U, 2 * V)
            u1, v1, n1 = (U // g, 2 * V // g, (N + V) // g)
            need((N + V) % g == 0, 'Signature crossing: (N + V) % g == 0')
        else:
            g = gcd(m * U, 2 * V)
            u1, v1, n1 = (m * U // g, 2 * V // g, (m * N - beta * V) // g)
            need((m * N - beta * V) % g == 0, 'Signature crossing: (m * N - beta * V) % g == 0')
    else:
        x1 = x
        y1, letter = step(y, m, c)
        if letter == 'E':
            g = gcd(2 * U, V)
            u1, v1, n1 = (2 * U // g, V // g, (N - U) // g)
            need((N - U) % g == 0, 'Signature crossing: (N - U) % g == 0')
        else:
            g = gcd(2 * U, m * V)
            u1, v1, n1 = (2 * U // g, m * V // g, (m * N + beta * U) // g)
            need((m * N + beta * U) % g == 0, 'Signature crossing: (m * N + beta * U) % g == 0')
    need(n1 == residual(x1, y1, u1, v1), 'Signature crossing: n1 == residual(x1, y1, u1, v1)')
    return (x1, y1, u1, v1, n1)

def prefix_table(x, q, root, m, c, limit):
    out = []
    word = ''
    for i in range(limit + 1):
        out.append({'clock': i, 'x': x, 'q': q, 'root': root, 'word': word})
        x, letter = step(x, m, c)
        word += letter
        if letter == 'E':
            root += q
            q *= 2
        else:
            root -= Q(m + c - 2, m) * q
            q *= Q(2, m)
    return out

def main():
    out = {}
    out['5x+1_all_prefixes'] = all_cycle_matches(5, 1, Q(13), Q(3))
    need([(p['source_clock'], p['head_clock']) for p in out['5x+1_all_prefixes']['all_prefix_matches']] == [(0, 0), (7, 8)], "Signature crossing: [(p['source_clock'], p['head_clock']) for p in out['5x+1_all_prefixes']['all_prefix_matches']] == [(0, 0), (7, 8)]")
    out['3x-1_all_prefixes'] = all_cycle_matches(3, -1, Q(17), Q(5))
    need([(p['source_clock'], p['head_clock']) for p in out['3x-1_all_prefixes']['all_prefix_matches']] == [(i, j) for i in range(5) for j in range(3)], "Signature crossing: [(p['source_clock'], p['head_clock']) for p in out['3x-1_all_prefixes']['all_prefix_matches']] == [(i, j) for i in range(5) for j in range(3)]")
    out['3x+1_positive_rational_cycles'] = all_cycle_matches(3, 1, Q(19, 5), Q(211, 13))
    count = 0
    for m, c in [(3, 1), (3, -1), (5, 1)]:
        for x in range(2, 21):
            for y in range(2, x):
                kap = Q(x - 1, y - 1)
                state = (Q(x), Q(y), kap.numerator, kap.denominator)
                for side in ['source', 'head'] * 4:
                    got = update(*state, side, m, c)
                    state = got[:4]
                    count += 1
    out['integer_recurrence_checks'] = count
    stall = []
    for side in ['source', 'head']:
        state = (Q(41), Q(3), 39, 2)
        vals = []
        for _ in range(100):
            got = update(*state, side, 3, 1)
            state = got[:4]
            need(got[4] and got[4] % 2 == 0 and (abs(got[4]) >= 2), 'Signature crossing: got[4] and got[4] % 2 == 0 and (abs(got[4]) >= 2)')
            vals.append(got[4])
        stall.append({'side': side, 'first_8_N': vals[:8], 'tested_blocks': 100})
    out['27_3_one_sided_stall'] = stall
    smooth_stall = []
    for side in ['source', 'head']:
        state = (Q(11), Q(4), 3, 1)
        vals = []
        for _ in range(100):
            got = update(*state, side, 3, 1)
            state = got[:4]
            need(got[4] != 0, 'Signature crossing: got[4] != 0')
            vals.append(got[4])
        smooth_stall.append({'side': side, 'first_8_N': vals[:8], 'tested_blocks': 100})
    out['7_4_smooth_one_sided_stall'] = smooth_stall
    smooth_left = prefix_table(Q(7), Q(1), Q(0), 3, 1, 15)
    smooth_right = prefix_table(Q(4), Q(2), Q(0), 3, 1, 20)
    smooth_matches = []
    for p in smooth_left[1:]:
        for q in smooth_right[1:]:
            if p['root'] == q['root']:
                smooth_matches.append({'source_clock': p['clock'], 'head_clock': q['clock'], 'source_endpoint': str(p['x']), 'head_endpoint': str(q['x']), 'root': str(p['root']), 'source_word': p['word'], 'head_word': q['word']})
    out['7_4_first_two_sided_matches'] = smooth_matches[:8]
    need((smooth_matches[0]['source_clock'], smooth_matches[0]['head_clock']) == (2, 5), "Signature crossing: (smooth_matches[0]['source_clock'], smooth_matches[0]['head_clock']) == (2, 5)")
    left = prefix_table(Q(27), Q(1), Q(0), 3, 1, 80)
    right = prefix_table(Q(3), Q(13), Q(0), 3, 1, 80)
    matches = []
    for p in left[1:]:
        for q in right[1:]:
            if p['root'] == q['root']:
                matches.append({'source_clock': p['clock'], 'head_clock': q['clock'], 'source_endpoint': str(p['x']), 'head_endpoint': str(q['x']), 'root': str(p['root']), 'source_word': p['word'], 'head_word': q['word']})
    out['27_3_first_two_sided_matches'] = matches[:8]
    need(matches, 'Signature crossing: matches')
    one_residuals = []
    for p in left[1:70]:
        for q in right[1:]:
            kap = q['q'] / p['q']
            N = residual(p['x'], q['x'], kap.numerator, kap.denominator)
            if abs(N) == 1:
                one_residuals.append({'source_clock': p['clock'], 'head_clock': q['clock'], 'source_endpoint': str(p['x']), 'head_endpoint': str(q['x']), 'N': N})
    out['27_3_two_sided_absN1'] = one_residuals[:8]
    h = Q(1, 4)
    rows = prefix_table(Q(2), 1 / h, Q(0), 3, 1, 31)
    need(all((p['root'] != 0 for p in rows[1:])), "Signature crossing: all((p['root'] != 0 for p in rows[1:]))")
    out['5_2_head_only_crossings'] = [{'clock': p['clock'], 'root': str(p['root']), 'head': str(p['x'])} for p in rows[:10]]
    x = -19682
    seen, odd, even = ({}, 0, 0)
    while x not in seen:
        seen[x] = len(seen)
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            x //= 2
            even += 1
        need(len(seen) < 10000, 'Signature crossing: len(seen) < 10000')
    out['negative_virtual_head'] = {'first_repeat': x, 'preperiod': seen[x], 'distinct_prefix': len(seen), 'odd': odd, 'even': even, 'distinct_native_prefix': list(seen), 'cycle': list(seen)[seen[x]:]}
    need(-2 not in seen and -1 not in seen, 'Signature crossing: -2 not in seen and -1 not in seen')
    need(set(out['negative_virtual_head']['cycle']) == {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}, "Signature crossing: set(out['negative_virtual_head']['cycle']) == {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}")
    return out
