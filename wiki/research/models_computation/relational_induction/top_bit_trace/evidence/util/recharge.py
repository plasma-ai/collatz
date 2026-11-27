"""An unbounded recharge after the actual shared top-bit prefix."""

from .common import affine, require, step, stopping, v2


def dlog9(z, bits):
    require(bits >= 3 and z % 8 == 1, 'discrete logarithm domain')
    q = 0
    for j in range(bits - 3):
        if pow(9, q, 1 << (j + 4)) != z % (1 << (j + 4)):
            q += 1 << j
    require(pow(9, q, 1 << bits) == z, 'exact lifted discrete logarithm')
    return q


def head_certificate(h, source_prefix):
    """Construct compressed runs, then independently replay all their letters.

    The prefix dictionary contains every source point under consideration.
    The replay checks the entire finite head orbit through 1 for a merger;
    its future is then the already included cycle {1,2}. No assumed global
    convergence or bounded surrogate for a head certificate is used.
    """
    x, clock, runs, A, C = h, 0, [], 1, 0
    while x != 1 and clock < 2_000_000:
        a = v2(x + 1)
        y = 3**a * ((x + 1) >> a) - 1
        e = v2(y)
        x = y >> e
        A, C = 3**a * A, 3**a * C + (3**a - 2**a) * (1 << clock)
        runs.append((a, e))
        clock += a + e
    require(x == 1, 'head certificate cap is not exhausted')
    require(A * h + C == 1 << clock, 'compressed head affine certificate')
    x, replay_clock = h, 0
    require(x not in source_prefix, 'no initial head merger')
    for a, e in runs:
        for bit, count in ((1, a), (0, e)):
            for _ in range(count):
                require(x & 1 == bit, 'literal head-certificate guard')
                x = step(x)
                replay_clock += 1
                require(x not in source_prefix, 'no merger with any displayed source point')
    require(x == 1 and replay_clock == clock, 'independent literal head terminal')
    # The last E is 2->1; deleting it leaves the same numerator and ends at 2.
    return clock - 1, A, C


def recharge_checks(quick=False):
    fixtures = (
        (1, 33, 103, 627, 151, 51),
        (2, 385, 1159, 7121, 1636, 504),
        (3, 1153, 3463, 20905, 4448, 1400),
        (4, 11393, 34183, 207417, 44295, 13935),
    )
    rows = []
    for r, expected_q, bits, expected_tau, expected_sigma, expected_runs in fixtures[:2 if quick else 4]:
        K = 3 * r + 6
        target = ((1 << (K - 1)) - 17) * pow(567, -1, 1 << K) % (1 << K)
        q = dlog9(target, K)
        if q < 3:
            q += 1 << (K - 3)
        require(q == expected_q, 'retained exact q witness')
        require(v2(567 * 9**q + 17) == 3 * r + 5, 'exact recharge guard')
        n, b, h = 14 * (1 << (3 * q)) - 5, 3 * q + 3, 6 * (1 << (3 * q)) - 5
        require(n.bit_length() == bits and n.bit_length() - 1 == b,
                'true original bit length')
        require(n - (1 << b) == h and 1 < h < n, 'true original smaller head')
        x, y, source_clock = n, h, 0
        source_prefix = {n: 0}
        for bit in 'OOE' * q + 'OEO':
            require((x & 1) == (y & 1) == (bit == 'O'), 'actual shared native word')
            x, y = step(x), step(y)
            source_clock += 1
            source_prefix.setdefault(x, source_clock)
            require(x >= n, 'physical nonpayment during shared prefix')
        p = x
        require(source_clock == b, 'recharge begins at the split clock')
        require(p == (63 * 9**q - 19) // 4 and y == (27 * 9**q - 19) // 4,
                'exact split endpoints')
        require(p - y == 9**(q + 1), 'odd split difference')
        require((v2(p + 5), v2(p + 7)) == (1, 4), 'pre-switch center valuations')
        for bit in 'OEO':
            require((x & 1) == (bit == 'O'), 'post-prefix recharge guard')
            x = step(x)
            source_clock += 1
            source_prefix.setdefault(x, source_clock)
            require(x >= n, 'post-prefix original price')
        z = x
        require((v2(z + 5), v2(z + 7)) == (3 * r, 1), 'recharged center valuations')
        require(z + 5 == (567 * 9**q + 17) // 32, 'exact recharged endpoint')
        for bit in 'OOE' * r:
            require((x & 1) == (bit == 'O'), 'every recharged copy is native')
            x = step(x)
            source_clock += 1
            source_prefix.setdefault(x, source_clock)
            require(x >= n, 'recharged copies retain the original price')
        A, C, D = affine('OOE')
        require((A * x + C) % D != 0, 'next complete OOE is nonnative')
        tau, AG, CG = head_certificate(h, source_prefix)
        require(tau == expected_tau, 'actual original head first-arrival time')
        for ell, AF, CF, CW, endpoint, valuation in (
            (b, 9**(q + 1), 5 * 9**(q + 1) - 38 * 8**q, 7, p, 4),
            (b + 3, 9**(q + 2), 5 * 9**(q + 2) - 286 * 8**q, 5, z, 3 * r),
        ):
            DF = 1 << ell
            require(AF * n + CF == DF * endpoint, 'actual source prefix carry')
            N = AF * (AG * (1 << b) + (1 << (tau + 1)) - CG) + AG * CF + AG * CW * DF
            require(N == AG * DF * (endpoint + CW), 'full original-conditioned displacement')
            require(v2(N) - ell == valuation, 'conditioned valuation across the split')
        sigma, x, runs = stopping(n, 2 * tau)
        require(x < n and sigma > b and (sigma, runs) == (expected_sigma, expected_runs),
                'recharge fixture passes physical B2')
        rows.append((r, q, bits, tau, sigma, runs))
    return rows
