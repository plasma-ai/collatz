"""First tests of the spatial circulation and finite FAST shadow repairs."""

from __future__ import annotations

from fractions import Fraction as F

from .native import require


def spatial():
    x = [12, 14, 16, 18, 21]
    a, b = (2, 3)
    p, m = (len(x), x[0])
    g = [2 * m - x[-1]] + [x[i] - x[i - 1] for i in range(1, p)]
    defects = []
    for i in range(p):
        e = 2 if 1 <= i <= b else 1
        target = (i + a) % p
        defects.append(3 * g[target] - 2**e * g[i])
    require(g == [3, 2, 2, 2, 3], 'g == [3, 2, 2, 2, 3]')
    require(defects == [0, -2, 1, 1, 0], 'defects == [0, -2, 1, 1, 0]')
    require(sum(defects) == 0 and sum(g) == m, 'sum(defects) == 0 and sum(g) == m')
    require(
        all(defects[i] == 0 for i in [0, 4]), 'all((defects[i] == 0 for i in [0, 4]))'
    )
    require(
        all(abs(defects[i]) <= 2 for i in [1, 2, 3]),
        'all((abs(defects[i]) <= 2 for i in [1, 2, 3]))',
    )
    residual = [3 * x[i + a] - 4 * x[i] for i in range(b)]
    require(residual == [0, -2, -1], 'residual == [0, -2, -1]')
    actual = [(4 * d + 1) // 3 for d in x[:b]]
    require(actual == [16, 19, 21], 'actual == [16, 19, 21]')
    require(
        [2 * d // 3 for d in x[b:]] == x[:a], '[2 * d // 3 for d in x[b:]] == x[:a]'
    )
    require(
        x[b] == 3 * m // 2 and x[-1] < 2 * m, 'x[b] == 3 * m // 2 and x[-1] < 2 * m'
    )
    require((0, -1, 1)[14 % 3] == 1, '(0, -1, 1)[14 % 3] == 1')
    native = [2, 3]
    gn = [2 * native[0] - native[-1], native[-1] - native[0]]
    dn = [3 * gn[1] - 2 * gn[0], 3 * gn[0] - 4 * gn[1]]
    require(
        gn == [1, 1] and dn == [1, -1] and (sum(dn) == 0),
        'gn == [1, 1] and dn == [1, -1] and (sum(dn) == 0)',
    )
    return {
        'false_relaxed_cycle': {
            'states': x,
            'gaps': g,
            'gap_defects': defects,
            'required_B_residuals': residual,
            'native_B_images': actual,
        },
        'native_exception': {'states': native, 'gaps': gn, 'gap_defects': dn},
    }


def fast():
    bits = []
    troughs = []
    for j in range(1, 6):
        length = 4**j
        zeroes = (3**length).bit_length() - 1 - length
        bits += [1] * length + [0] * zeroes
        troughs.append((j, len(bits)))
    K = [0]
    for bit in bits:
        K.append(K[-1] + bit)
    P = [F(3**k, 2**n) for n, k in enumerate(K)]
    records, peak = ([], F(1))
    for n in range(1, len(P)):
        if P[n] > peak:
            require(3 ** (8 * K[n]) >= 2 ** (9 * n), ('pure record rate 1/8', n))
            records.append(n)
            peak = P[n]
    for j, n in troughs:
        require(1 < P[n] < 2**j, '1 < P[n] < 2 ** j')
        require(n >= 4**j, 'n >= 4 ** j')
    require(24**16 < 2 * 23**16, '24 ** 16 < 2 * 23 ** 16')
    checks = []
    for N in [records[20], records[len(records) // 2], records[-1]]:
        values = [F(3 ** (16 * K[n]), 2 ** (17 * n)) for n in range(N + 1)]
        least = values[N]
        good = [N]
        for n in range(N - 1, -1, -1):
            if values[n] <= least:
                least = values[n]
                good.append(n)
        good.sort()
        require(43 * (len(good) - 1) >= 5 * N, '43 * (len(good) - 1) >= 5 * N')
        require(43 * (N - good[0]) >= 5 * N, '43 * (N - good[0]) >= 5 * N')
        shadow = [F(0)] * (N + 1)
        for n in range(N - 1, -1, -1):
            shadow[n] = (2 * shadow[n + 1] + 1) / 3 if bits[n] else 2 * shadow[n + 1]
        require(
            all(shadow[n] < 8 for n in good), 'all((shadow[n] < 8 for n in good))'
        )
        theta = F(1) + sum((F(bits[j], 3) / P[j] for j in range(N)), F(0))
        states = [F(1)]
        for bit in bits[:N]:
            states.append((3 * states[-1] + 1) / 2 if bit else states[-1] / 2)
        require(
            all(states[n] + shadow[n] == theta * P[n] for n in good),
            'all((states[n] + shadow[n] == theta * P[n] for n in good))',
        )
        checks.append(
            {
                'record_time': N,
                'good_times': len(good) - 1,
                'earliest': good[0],
                'shadow_bound': '<8',
            }
        )
    cylinders = []
    for a, sign in [(3, 1), (3, -1), (5, 1)]:
        r, mod = (0, 1)
        for i, bit in enumerate(bits[:60]):
            allowed = []
            for n in [r, r + mod]:
                d = n
                for old in bits[:i]:
                    require(d % 2 == old, 'd % 2 == old')
                    d = (a * d + sign) // 2 if old else d // 2
                if d % 2 == bit:
                    allowed.append(n)
            require(len(allowed) == 1, 'len(allowed) == 1')
            r = allowed[0]
            mod *= 2
        initial = r + mod
        d = initial
        for bit in bits[:60]:
            require(d > 0 and d % 2 == bit, 'd > 0 and d % 2 == bit')
            d = (a * d + sign) // 2 if bit else d // 2
        cylinders.append({'a': a, 'sign': sign, 'length': 60, 'input': initial})
    return {
        'word': 'blocks 1^(4^j)0^floor((log2(3)-1)4^j)',
        'length': len(bits),
        'pure_records': len(records),
        'troughs': [{'j': j, 'time': n, 'log_height_bound': j} for j, n in troughs],
        'finite_shadow_checks': checks,
        'native_prefix_controls': cylinders,
        'scope': 'symbolic counterexample and finite shadows; no infinite orbit',
    }
