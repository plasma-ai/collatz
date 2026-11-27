"""Paid unbounded-scale prefixes from the signed 5,7 shadow cycle.

Every row is one fixed ordinary positive source, continued independently.
The family is not an infinite realization or a divergent orbit claim.
"""
from .checks import require
from fractions import Fraction as F
from .histories import pair, v2, power2
from .returns import A, E, affine, source, complete

def run():
    plateaus = []
    for h in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
        n = 9 * 2 ** (3 * h + 1) - 5
        y = 2 * n + 9
        m = 2 ** (3 * h + 4) - 1
        require(9 * m == 8 * n + 31 and 0 < m < n, '9 * m == 8 * n + 31 and 0 < m < n')
        z = m
        for _ in range(2):
            require(v2(3 * z + 1) == 1, 'v2(3 * z + 1) == 1')
            z = (3 * z + 1) // 2
        require(z == y, 'z == y')
        require(n % 3 == 1 and n % 8 == 3, 'n % 3 == 1 and n % 8 == 3')
        hist = pair(n, y, 1, cap=2 * h)
        require(len(hist) == 2 * h, 'len(hist) == 2 * h')
        for j, row in enumerate(hist):
            x, yj, s, q, a, e, nq, ns = row
            p = q + 1 / power2(s)
            require(p == (5 if j % 2 == 0 else 7), 'p == (5 if j % 2 == 0 else 7)')
            require(a == (1 if j % 2 == 0 else 2) and e == 1, 'a == (1 if j % 2 == 0 else 2) and e == 1')
            require(s == 1 + j // 2, 's == 1 + j // 2')
            require(v2(x + 1) == (2 if j % 2 == 0 else 1), 'v2(x + 1) == (2 if j % 2 == 0 else 1)')
            require(1 <= q < 7, '1 <= q < 7')
            require(nq + 1 / power2(ns) == (7 if j % 2 == 0 else 5), 'nq + 1 / power2(ns) == (7 if j % 2 == 0 else 5)')
        require(v2(y + 1) == 3 * h + 2, 'v2(y + 1) == 3 * h + 2')
        endpoint = (3 * hist[-1][0] + 1) // 2 ** hist[-1][4]
        require(endpoint == 2 * 9 ** (h + 1) - 5, 'endpoint == 2 * 9 ** (h + 1) - 5')
        reset_y = 2 * endpoint + 9
        reset_m = 2 ** (2 * h + 4) - 1
        reset_word_length = 2 * h + 2
        z = reset_m
        for _ in range(reset_word_length):
            require(v2(3 * z + 1) == 1, 'v2(3 * z + 1) == 1')
            z = (3 * z + 1) // 2
        require(z == reset_y, 'z == reset_y')
        original_price = F(9, 8) ** h
        reset_price = F(3, 2) ** reset_word_length
        reset_gain = reset_price / (2 * original_price)
        require(reset_gain == F(9, 8) * 2 ** h and reset_gain > 1, 'reset_gain == F(9, 8) * 2 ** h and reset_gain > 1')
        reset = pair(endpoint, reset_y, 1, cap=20000)
        reset_merger = next(({'j': j, 'state': r[0]} for j, r in enumerate(reset) if r[0] == r[1] and r[2] == 0), None)
        reset_exit = next(({'j': j, 's': r[2], 'q': r[3]} for j, r in enumerate(reset) if abs(r[3]) > 7), None)
        reset_record = {'original_anchor_clock': 2 * h, 'original_price': original_price, 'companion': reset_y, 'smaller_source': reset_m, 'all_one_tail_length': reset_word_length, 'Q': reset_price, 'fully_paid_gain': reset_gain, 'steps': len(reset), 'first_normalized_merge': reset_merger, 'first_bound7_exit': reset_exit, 'max_abs_q': max((abs(r[3]) for r in reset)), 'min_s': min((r[2] for r in reset)), 'max_s': max((r[2] for r in reset))}
        whole = pair(n, y, 1, cap=20000)
        merger = next(({'j': j, 'state': r[0]} for j, r in enumerate(whole) if r[0] == r[1] and r[2] == 0), None)
        cap_exit = next(({'j': j, 's': r[2], 'q': r[3], 'x': r[0], 'y': r[1]} for j, r in enumerate(whole) if abs(r[3]) > 7), None)
        minimum_guard_exit = next(({'j': j, 's': r[2], 'q': r[3]} for j, r in enumerate(whole) if r[2] < 0 or r[3] < 0), None)
        plateaus.append({'h': h, 'source': n, 'companion': y, 'smaller_source': m, 'Q': F(9, 4), 'gain': F(9, 8), 'prefix_steps': 2 * h, 'companion_initial_depth': 3 * h + 2, 'prefix_max_original_depth': 2, 'end_s': h + 1, 'end_original': endpoint, 'paid_reset': reset_record, 'continued_steps': len(whole), 'first_normalized_merge': merger, 'first_bound7_exit': cap_exit, 'first_nonnegative_guard_exit': minimum_guard_exit, 'complete_max_abs_q': max((abs(r[3]) for r in whole)), 'complete_min_s': min((r[2] for r in whole)), 'complete_max_s': max((r[2] for r in whole)), 'source_complete': complete(n), 'companion_complete': complete(y)})
    rewrites = []
    for h in [1, 2, 9, 10, 16, 32]:
        n = source((1,) * h + A, (1,) * h + E)
        d = v2(n + 1)
        require(d == h + 1, 'd == h + 1')
        require((3 * n - 1) % 4 == 0, '(3 * n - 1) % 4 == 0')
        m = (3 * n - 1) // 4
        require(0 < m < n, '0 < m < n')
        x = n
        for bit in [1] * d + [0, 0]:
            require(x % 2 == bit, 'x % 2 == bit')
            x = (3 * x + 1) // 2 if bit else x // 2
        z = m
        for bit in [1] * (d - 2) + [0, 1]:
            require(z % 2 == bit, 'z % 2 == bit')
            z = (3 * z + 1) // 2 if bit else z // 2
        require(x == z, 'x == z')
        rewrites.append({'h': h, 'n': n, 'm': m, 'common_state': x, 'price_gain': F(4, 3)})
    repaired = []
    for h in [1, 2, 3, 4, 8, 16, 32, 64, 128, 256]:
        residue = pow(pow(9, h - 1, 128), -1, 128)
        for lift in [0, 1, 7]:
            oddpart = residue + 128 * lift
            n = 2 ** (3 * h + 1) * oddpart - 5
            m = 2 ** (2 * h + 1) * oddpart - 1
            require(m == (n + 5) // 2 ** h - 1 and 0 < m < n, 'm == (n + 5) // 2 ** h - 1 and 0 < m < n')
            x = n
            for a in (1, 2) * h:
                require(v2(3 * x + 1) == a, 'v2(3 * x + 1) == a')
                x = (3 * x + 1) // 2 ** a
            require(x == 2 * 9 ** h * oddpart - 5 and x % 256 == 13, 'x == 2 * 9 ** h * oddpart - 5 and x % 256 == 13')
            y = x + 4
            z = m
            for _ in range(2 * h):
                require(v2(3 * z + 1) == 1, 'v2(3 * z + 1) == 1')
                z = (3 * z + 1) // 2
            require(z == y, 'z == y')
            rows = pair(x, y, 0, cap=4)
            require(rows[0][4:6] == (3, 2), 'rows[0][4:6] == (3, 2)')
            require(rows[1][4:6] == (4, 3), 'rows[1][4:6] == (4, 3)')
            require(rows[2][2:4] == (2, F(1, 4)), 'rows[2][2:4] == (2, F(1, 4))')
            require(rows[2][7] == 0 and rows[2][6] == 0, 'rows[2][7] == 0 and rows[2][6] == 0')
            merge_state = (3 * rows[2][0] + 1) // 2 ** rows[2][4]
            require((3 * rows[2][1] + 1) // 2 ** rows[2][5] == merge_state, '(3 * rows[2][1] + 1) // 2 ** rows[2][5] == merge_state')
            original_price = F(9, 8) ** h
            tail_price = F(9, 4) ** h
            require(tail_price / original_price == 2 ** h, 'tail_price / original_price == 2 ** h')
            repaired.append({'h': h, 'oddpart': oddpart, 'source': n, 'smaller_source': m, 'anchor': x, 'companion': y, 'normalized_merge': merge_state, 'full_price_gain': 2 ** h, 'prefix_tail_lengths': [2 * h, 2 * h]})
    result = {'plateaus': plateaus, 'signed_kernel_rewrites': rewrites, 'repaired_paid_packets': repaired, 'scope': 'actual finite histories and exact algebra, not infinite occurrence'}
    return result
