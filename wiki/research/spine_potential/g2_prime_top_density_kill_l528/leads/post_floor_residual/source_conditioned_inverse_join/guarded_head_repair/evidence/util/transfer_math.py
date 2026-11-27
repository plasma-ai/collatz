"""Exact author checks for the transfer audit; no asymptotic inference."""

from __future__ import annotations

from fractions import Fraction as F
from math import comb


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def data(word, a=3):
    p = c = 0
    for i, bit in enumerate(word):
        if bit == '1':
            p += 1
            c = a * c + 2**i
    return len(word), p, c


def run(n, word, a=3):
    x = n
    for bit in word:
        require(x % 2 == int(bit), 'actual parity')
        x = (a * x + 1) // 2 if x % 2 else x // 2
    return x


def five_seven(horizon=20000):
    pool = set()
    for y in range(1, 7):
        seen = set()
        x = y
        while x not in seen:
            seen.add(x)
            pool.add(x)
            x = (5 * x + 1) // 2 if x % 2 else x // 2
    require(pool == {1, 2, 3, 4, 5, 6, 8, 13, 26, 33, 52, 83, 104, 208}, 'closed pool')
    x = 7
    power5 = power2 = 1
    odds = 0
    seen = {7}
    min_clock = None
    min_times = []
    for t in range(1, horizon + 1):
        odd = x % 2
        old_x, old_p, old_q = x, power5, power2
        x = (5 * x + 1) // 2 if odd else x // 2
        power5 *= 5 if odd else 1
        power2 *= 2
        odds += odd
        require(power5 > power2, 'noncontracting at every prefix')
        require(x not in pool and x not in seen, 'pool avoidance and no finite repeat')
        require(x * power2 * old_p >= old_x * old_q * power5, 'increasing completion')
        # J=(x+1/3)/A is unchanged on odd steps, increases by 1/(3A) on even.
        difference = (3 * x + 1) * power2 * old_p - (3 * old_x + 1) * old_q * power5
        require(difference == (0 if odd else old_q * power5), 'general J increment')
        seen.add(x)
        if min_clock is None or power5 * min_clock[1] < min_clock[0] * power2:
            min_clock = (power5, power2)
            min_times = [t]
        elif power5 * min_clock[1] == min_clock[0] * power2:
            min_times.append(t)
    require(F(*min_clock) == F(5, 4) and min_times == [2], 'exact minimum clock')
    require(75158 * power5 < 10000 * x * power2 < 75159 * power5, 'completion bracket')
    require(odds == 9950 and len(str(x)) == 936, 'endpoint and odd count')
    return {
        'horizon': horizon,
        'odds': odds,
        'digits': len(str(x)),
        'minimum_clock': '5/4',
        'minimum_at': 2,
        'completion_interval': ['7.5158', '7.5159'],
        'complete_possible_gain_sources': [1, 2, 3, 4, 5, 6, 7],
        'finite_checks': 'passed',
    }


def cancellation():
    rows = []
    for k in range(2, 25):
        w = '1' * k + '00'
        v = '1' * (k - 1) + '01'
        for a in (3, 5):
            N, O, cw = data(w, a)
            M, P, cv = data(v, a)
            require(
                (a - 2) * (cw - 2 * cv) == -(a**k) - (a - 3) * 2**k, 'carry identity'
            )
            r = -cw * pow(a**O, -1, 2**N) % 2**N
            for lift in (0, 1, 17, 2**40 + 3):
                n = r + 2**N * lift
                x = run(n, w, a)
                y = F(2**M * x - cv, a**P)
                require(F(a**P, 2**M) / F(a**O, 2**N) == 2, 'formal gain')
                if a == 3:
                    require(
                        y == F(n - 1, 2) and y.denominator == 1 and 0 < y < n,
                        'full source',
                    )
                    require(run(int(y), v, a) == x, 'legal gain-two head')
                else:
                    require(
                        (2**M * x - cv) % 5 != 0,
                        'five-map full guard already fails mod five',
                    )
            if k == 4:
                rows.append(
                    {
                        'a': a,
                        'k': k,
                        'original_source': r,
                        'endpoint': run(r, w, a),
                        'formal_source': str(F(2**M * run(r, w, a) - cv, a**P)),
                    }
                )
    threshold = next(p for p in range(41) if 5**p >= 2**40)
    count = sum(comb(40, p) for p in range(threshold, 41))
    require(count > 2**39, 'L6009 non-transfer witness')
    return {
        'whole_cylinder_cases': 23 * 2 * 4,
        'examples': rows,
        'five_threshold_at_40': threshold,
        'five_words_at_40': count,
        'claimed_three_bound': 2**39,
    }
