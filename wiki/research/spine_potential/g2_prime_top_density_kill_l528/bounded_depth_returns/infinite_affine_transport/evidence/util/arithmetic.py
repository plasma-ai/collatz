"""Exact finite arithmetic and formal-tape construction. Infinite claims use the written proof."""

from fractions import Fraction as F

from .checks import require


def T(n, q=3, c=1):
    return (q * n + c) // 2 if n & 1 else n // 2


def v2(n):
    require(n, 'arithmetic invariant at source line 20')
    return (abs(n) & -abs(n)).bit_length() - 1


def lift(tape, q=3, c=1):
    """Parity cylinder representative in O(L) integer operations."""
    residue, endpoint, slope_numerator, power_two = 0, 0, 1, 1
    for bit in tape:
        next_digit = bit ^ (endpoint & 1)
        if next_digit:
            residue += power_two
            endpoint += slope_numerator
        require(endpoint & 1 == bit, 'arithmetic invariant at source line 32')
        endpoint = T(endpoint, q, c)
        if bit:
            slope_numerator *= q
        power_two *= 2
    return residue, power_two


def depths(tape):
    ds = [0] * (len(tape) + 1)
    env = [0] * (len(tape) + 1)
    for t in range(len(tape) - 1, -1, -1):
        ds[t] = ds[t + 1] + 1 if tape[t] else 0
        env[t] = max(3 * ds[t], env[t + 1] - 2)
    return ds, env


def replay(n, tape):
    vals = []
    for bit in tape:
        require(n & 1 == bit, 'arithmetic invariant at source line 52')
        vals.append(n)
        n = T(n)
    vals.append(n)
    return vals


def level_countermodel(first=40, last=52, prelude_blocks=12000):
    """x=1^(6i) 0 1^(10i) 0^(9(i+1)); y=1^(16i) 0^(9(i+1)+1).

    Insert the same short word halfway through the common zero interval.
    This is a FINITE replay, with the infinite estimates proved in the L9386 proof.
    """
    x = [1, 1, 0] * prelude_blocks
    y = x.copy()
    anchors, stages = [], []
    for i in range(first, last + 1):
        start = len(x)
        x.extend([1] * (6 * i) + [0] + [1] * (10 * i))
        y.extend([1] * (16 * i) + [0])
        require(len(x) == len(y), 'arithmetic invariant at source line 72')
        anchors.append(len(x))
        zeros = 9 * (i + 1)
        half = zeros // 2
        x.extend([0] * half)
        y.extend([0] * half)
        word = [int(b) for b in bin(i - first + 2)[3:]]
        # Recompute a small prefix cylinder only once per stage; the chosen
        # common bit forces a source digit to one, uniform in the estimates.
        r, _ = lift(x)
        endpoint = r
        for bit in x:
            endpoint = T(endpoint)
        forced_bit = 1 - (endpoint & 1)
        inserted = [forced_bit] + word + [0]
        x.extend(inserted)
        y.extend(inserted)
        x.extend([0] * (zeros - half))
        y.extend([0] * (zeros - half))
        stages.append((i, start, len(x), len(inserted)))

    dx, Dx = depths(x)
    dy, Dy = depths(y)
    k, kmin, kmax = 0, 0, 0
    for ex, ey in zip(x, y):
        k += ey - ex
        kmin, kmax = min(kmin, k), max(kmax, k)
    require((kmin, kmax, k) == (0, 1, 0), 'arithmetic invariant at source line 99')
    require(all(Dx[t] == 0 for t in anchors), 'arithmetic invariant at source line 100')
    # Exclude the last stage: its next run is beyond the finite tape.
    stage_y_min = [(i, min(Dy[a:b])) for i, a, b, _ in stages[:-1]]
    require(
        all(m > 10 * i for i, m in stage_y_min),
        'arithmetic invariant at source line 103',
    )
    rx, modulus = lift(x)
    ry, modulus_y = lift(y)
    require(modulus == modulus_y, 'arithmetic invariant at source line 106')
    # Positive ordinary lifts paid even in J_p, because both have depth two.
    m = ry + modulus
    n = rx + 3 * modulus
    while n % 3:
        n += modulus
    require(
        0 < m < n and v2(m + 1) == v2(n + 1) == 2,
        'arithmetic invariant at source line 112',
    )
    xv = replay(n, x)
    replay(m, y)
    u0 = (n + 1) // 4
    # All runs terminate in this finite tape; the endpoint is excluded.
    require(
        all((z + 1) >> d >= u0 for z, d in zip(xv[:-1], dx[:-1])),
        'arithmetic invariant at source line 116',
    )
    return {
        'length': len(x),
        'first': first,
        'last': last,
        'prelude_blocks': prelude_blocks,
        'level_range': [kmin, kmax],
        'source_anchor_envelopes': [Dx[t] for t in anchors],
        'output_stage_min_envelopes': stage_y_min,
        'n_bits': n.bit_length(),
        'm_bits': m.bit_length(),
        'paid_and_forward_minimum': True,
        'finite_scope': 'full infinite envelope assertions rest on the written proof',
    }


def merger_correction():
    # Different odd counts at a synchronous meeting: (3,20) -> (5,10)
    # -> (8,5) -> (4,8) -> (2,4) -> (1,2) do not meet. Search tiny pairs.
    for n in range(2, 80):
        for m in range(1, n):
            x, y, k = n, m, 0
            for t in range(60):
                if x == y:
                    if k:
                        A = F(3) ** k
                        return {
                            'n': n,
                            'm': m,
                            't': t,
                            'x_y': x,
                            'k': k,
                            'A': str(A),
                            'beta': str((1 - A) * (x + 1)),
                        }
                    break
                k += (y & 1) - (x & 1)
                x, y = T(x), T(y)
    raise ValueError('expected a nonidentity-gauge merger')


def delayed_swaps(n, m, horizon):
    """All output changes must replace disjoint source 10 by 01.

    State at block boundaries: A=1, B=m_t-n_t integer. The unchanged
    one-bit step or swapped two-bit step is forced by parity.
    """
    x, y, b, t, swaps, agreements = n, m, n - m, 0, 0, 0
    while t < horizon:
        require(b == x - y and b > 0, 'arithmetic invariant at source line 156')
        if (x & 1) == (y & 1):
            require(b % 2 == 0, 'arithmetic invariant at source line 158')
            ex = x & 1
            x, y = T(x), T(y)
            b = (3**ex * b) // 2
            t += 1
            agreements += 1
        else:
            if not (x % 4 == 1 and b % 4 == 3):
                return t, swaps, [x, y, b]
            # source 10, output 01, b'=(3b-1)/4.
            old_b = b
            x, y = T(T(x)), T(T(y))
            b = (3 * old_b - 1) // 4
            swaps += 1
            t += 2
    return t, swaps, None


def swap_first_tests():
    records = []
    for n in (27, 31, 255, 703, 871, 1023, 4095, 8**5 - 5):
        best = (0, 0, 0, None)
        # Exhaust every proper ordinary output, not random samples.
        for m in range(1, n):
            t, swaps, state = delayed_swaps(n, m, 400)
            if (t, swaps) > best[:2]:
                best = (t, swaps, m, state)
        initial_order = ((n + 1) >> v2(n + 1), v2(n + 1))
        z, first_min_failure = n, None
        for t in range(1, 1001):
            z = T(z)
            dz = v2(z + 1)
            if ((z + 1) >> dz, dz) < initial_order:
                first_min_failure = t
                break
        records.append(
            {
                'n': n,
                'best_steps': best[0],
                'swaps': best[1],
                'm': best[2],
                'failure_state': best[3],
                'first_forward_min_failure': first_min_failure,
            }
        )
    # A real replenishment path: at every allowed swap v2 of b can increase,
    # while the one original m is retained. Show longest case above exactly.
    return records


def swap_replenishment():
    result = []
    for N in (3, 5, 11, 21, 41):
        n, m = 8**N - 5, 8**N - 7
        t, count, failure = delayed_swaps(n, m, 3 * N)
        require(
            t == 3 * N and count == N and failure is None,
            'arithmetic invariant at source line 206',
        )
        result.append(
            {
                'N': N,
                'horizon': t,
                'swaps': count,
                'same_initial_output_through_horizon': True,
                'ordinary_payment': True,
                'stable_order_payment': False,
            }
        )
    return result


def native_controls():
    rows = []
    for Q, c, n, m, period in (
        (3, 1, 2, 1, 2),
        (3, -1, 10, 5, 3),
        (5, 1, 26, 13, 7),
        (5, 1, 17, 13, 7),
    ):
        x, y, A, B, k = n, m, F(1), F(m - n), 0
        states = []
        for _ in range(period):
            states.append([x, y, str(A), str(B), k])
            ex, ey = x & 1, y & 1
            A2 = A * F(Q) ** (ey - ex)
            B2 = (Q**ey * B + c * ey - c * ex * A2) / 2
            x, y, A, B = T(x, Q, c), T(y, Q, c), A2, B2
            k += ey - ex
            require(y == A * x + B, 'arithmetic invariant at source line 227')
        require(
            (x, y, A, B, k) == (n, m, F(1), F(m - n), 0),
            'arithmetic invariant at source line 228',
        )
        rows.append({'map': [Q, c], 'n': n, 'm': m, 'states': states})
    return rows


def finite_credit():
    rows = []
    for L in (8, 32, 128, 512):
        tape = ([1, 1, 0] * ((L + 2) // 3))[:L]
        r, mod = lift(tape)
        n = r + mod
        m = mod - 1
        xv, yv = replay(n, tape), replay(m, [1] * L)
        k = sum(z & 1 for z in yv[:-1]) - sum(z & 1 for z in xv[:-1])
        require(0 < m < n and k >= 0, 'arithmetic invariant at source line 242')
        rows.append(
            {'L': L, 'n_bits': n.bit_length(), 'm_bits': m.bit_length(), 'k_final': k}
        )
    return rows
