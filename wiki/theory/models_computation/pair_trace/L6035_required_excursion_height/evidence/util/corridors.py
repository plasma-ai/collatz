"""Finite anchor graphs and the explicit beyond-conductor family.

All checks are author evidence; no convergence or universal JOIN is assumed.
"""

from collections import deque
from fractions import Fraction as F
from .arithmetic import affine, actual, require


def complete_corridor(x, A, C, Y0=F(1), strict=False, unit=True, a=3):
    """Independent BFS: anchor computed from the full endpoint, not updated.

    All retained states satisfy z <= C*x/Y0. A completed queue certifies
    only this corridor. Large resource-free theoretical bounds are not used
    to claim actual completion of a run that hits the explicit brake.
    """
    Y0, C = F(Y0), F(C)
    require(x > 0 and a in (3, 5), 'positive endpoint and supported odd multiplier')
    require(not unit or x % a, 'unit-only graph starts at a unit endpoint')
    require(Y0 > 0 and (C > Y0 if strict else C >= Y0), 'initial negative corridor')
    states = {x: (0, 0)}
    todo = deque([x])
    boundary = []
    gains = []
    while todo:
        z = todo.popleft()
        M, P = states[z]
        k = F(a**P, 2**M)
        Y = F(x + Y0) / k - z
        eps = k * Y
        require(Y > 0 and eps == F(x + Y0) - k * z, 'negative anchor budget')
        require(Y <= C and z * Y0 <= C * x, 'finite integer bound')
        require(2**M * x - a**P * z >= 0, 'nonnegative full carry')
        if k > A:
            gains.append({'m': z, 'M': M, 'P': P, 'k': str(k), 'Y': str(Y)})
            continue
        if z % a == 0:
            continue
        cand = [(2 * z, M + 1, P)]
        if (2 * z - 1) % a == 0:
            y = (2 * z - 1) // a
            if y > 0 and (not unit or y % a):
                cand.append((y, M + 1, P + 1))
        for y, N, Q in cand:
            kk = F(a**Q, 2**N)
            YY = F(x + Y0) / kk - y
            require(YY > 0, 'negative invariance')
            if YY > C or (strict and YY == C):
                boundary.append((y, N, Q, str(YY)))
                continue
            if y not in states:
                states[y] = (N, Q)
                todo.append(y)
                require(len(states) < 1000000, 'resource brake is not a proof')
    return {
        'states': len(states),
        'boundary_edges': len(boundary),
        'gains': gains,
        'maximum_depth': max(m for m, p in states.values()),
        'maximum_odds': max(p for m, p in states.values()),
        'integer_bound': str(C * x / Y0),
        'strict': strict,
    }


def source_budget(C, b=7):
    """At b, epsilon=kY<b+1, regardless of the incoming clock."""
    r = 1 + F(1, 2 * C)
    K = 0
    power = F(1)
    while power < b + 1:
        K += 1
        power *= r
    require(power / r < b + 1 <= power, 'exact positive-source odd budget')
    if b == 7:
        require(K <= 6 * C and r ** (6 * C) > 8, 'linear conductor budget')
    return K


def base_tight():
    """Any k>1 incoming head to 7 has source <7, all of which miss 7."""
    traces = []
    for m in range(1, 7):
        x = m
        seen = set()
        w = ''
        while x not in seen:
            require(x != 7, 'smaller source reaches seven')
            seen.add(x)
            bit = str(x % 2)
            w += bit
            x = (3 * x + 1) // 2 if bit == '1' else x // 2
        require(x in (1, 2), 'known closed positive cycle')
        traces.append({'m': m, 'word': w, 'states': sorted(seen)})
    return traces


def nonpaying_ray(K):
    z = 7
    U = ''
    M = 0
    blocks = []
    for _ in range(K):
        e = next(
            e
            for e in range(3, 7)
            if (2**e * z - 1) % 3 == 0 and ((2**e * z - 1) // 3) % 3
        )
        y = (2**e * z - 1) // 3
        require(y > 2 * z, 'expanding unit ray')
        U = '1' + '0' * (e - 1) + U
        M += e
        blocks.append(e)
        z = y
    require(actual(z, U) == 7 and len(U) == M and U.count('1') == K, 'ray word')
    require(3 * K <= M <= 6 * K and 3**K < 2**M, 'ray clock bounds')
    return z, U, blocks


def family(C):
    K = source_budget(C)
    require(K >= 1, 'nontrivial conductor budget')
    y0, U, blocks = nonpaying_ray(K)
    M = len(U)
    h = 0
    while 3 ** (K + h) <= 2 ** (M + h):
        h += 1
    require(2 <= h <= 8 * K, 'explicit donor odd-burst bound')
    modulus = 3**h
    j0 = (-(y0 + 1) * pow(2**M, -1, modulus)) % modulus
    result = None
    for lift in range(3):
        j = j0 + modulus * lift
        n = 7 + 3**K * j
        y = y0 + 2**M * j
        require((y + 1) % modulus == 0, 'entire added ternary conductor')
        m = 2**h * ((y + 1) // modulus) - 1
        if m > 0 and m % 3:
            result = n, m, y, j
            break
    require(result is not None, 'at least two unit cofactor cells')
    n, m, y, j = result
    V = '1' * h + U
    p, c, d = affine(V)
    require(n > 7 and n % 3 and m < n and m % 3, 'actual smaller unit donor')
    require(n % 3**K == 7 % 3**K and j > 0, 'tight base cylinder')
    require(actual(m, V) == n, 'complete positive head')
    require(d * n - c == p * m and p == 3 ** (K + h), 'full final conductor')
    require(n < 3 ** (9 * K + 2), 'explicit source-height bound')
    require(3**9 > 2**14, 'h<=8K coefficient comparison')
    # The actual head's endpoint anchor is -1. Stop at its first gain.
    z = n
    Y = F(1)
    k = F(1)
    peak = Y
    P = 0
    first = None
    for i, bit in enumerate(reversed(V), 1):
        if bit == '0':
            z *= 2
            Y *= 2
            k /= 2
        else:
            require(z % 3 == 2, 'each inverse odd guard')
            z = (2 * z - 1) // 3
            Y = (2 * Y + 1) / 3
            k *= F(3, 2)
            P += 1
        require(k * (z + Y) == n + 1, 'paired dynamic endpoint anchor')
        peak = max(peak, Y)
        if k > 1 and first is None:
            first = {
                'length': i,
                'odds': P,
                'source': str(z),
                'clock': str(k),
                'peak_anchor': str(peak),
            }
            require(peak > C and P > K, 'genuine escape from bounded corridor')
    require(z == m and k == F(p, d), 'whole backward replay')
    require(0 < Y < 9, 'small final anchor does not bound intermediate anchors')
    # The exact new head has >=2 initial odd symbols from 3 mod4.
    # Both controls have an even second input, so these heads do not transplant.
    require(
        m % 4 == 3 and ((5 * m + 1) // 2) % 2 == 0 and ((3 * m - 1) // 2) % 2 == 0,
        'five and minus literal-word control',
    )
    return {
        'C': C,
        'K': K,
        'source_budget': True,
        'ray_blocks': blocks,
        'ray_length': M,
        'h': h,
        'source': str(n),
        'donor': str(m),
        'original_time': 0,
        'word': V,
        'carry': str(c),
        'gain': str(F(p, d)),
        'source_bits': n.bit_length(),
        'n_height_bound_power_three': 9 * K + 2,
        'final_anchor': str(-Y),
        'whole_peak_anchor': str(peak),
        'first_gain': first,
    }


def prefix_lift(row, D=63):
    """Keep the full head and shadow conductor, prescribe actual 1^D0."""
    n0, m0 = int(row['source']), int(row['donor'])
    V = row['word']
    P, L = V.count('1'), len(V)
    step = 3 ** (P + 1)
    binary = 2 ** (D + 1)
    j = ((2**D - 1 - n0) * pow(step, -1, binary)) % binary
    n = n0 + step * j
    m = m0 + 3 * 2**L * j
    require(n % (3 ** row['K']) == 7 % (3 ** row['K']), 'retained full tight cylinder')
    require(n % binary == 2**D - 1, 'original initial run and first zero')
    require(m % 3 and n % 3 and 0 < m < n, 'unit positive smaller source')
    require(actual(m, V) == n, 'retained complete incoming word')
    W = '1' * D + '0'
    actual(n, W)
    A = F(1)
    for bit in W:
        A *= F(3, 2) if bit == '1' else F(1, 2)
        require(A >= 1, 'literal original prefix noncontracting')
    require(
        row['h'] > D and n % (2**D) == m % (2**D) == 2**D - 1, 'initial matching bits'
    )
    require((n >> D) % 2 == 0 and (m >> D) % 2 == 1, 'early source bit changes at D')
    return {
        'base_C': row['C'],
        'K': row['K'],
        'D': D,
        'source': str(n),
        'donor': str(m),
        'source_bits': n.bit_length(),
        'word': V,
        'original_word': W,
        'gain': row['gain'],
        'first_changed_source_bit': D,
        'original_step_power_three': P + 1,
        'donor_step_power_two': L,
        'lift': str(j),
    }
