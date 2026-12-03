"""Clocks and counts on actual orbits (model tests for Sections 12 and 13).

(1) The two per-step inequalities the clocks rest on, on every odd step of the
    orbits of all odd n < 2*10^5: e log2 <= log(x/S(x)) + log(3 + 1/x) and
    3x + 1 <= 4x (exact integer forms), and the bridge bound I_e(u) >= 2^(e-2) u
    on every legal inverse step from every u < 3*10^4, e <= 40.
(2) For targets t in {1, 2, 5, 7, 10, 16}, the number of odd
    n < X = 2*10^5 that reach t within floor(10.46 log(n/t)) steps of C and reach
    the odd part of t within floor(3.4881 log(n/t)) steps of S, against the
    theorem's floor(X / (t^2.1 D_all)), which is 0 at every computable X.
"""

import math

# (1) per-step inequalities, exact integer forms
steps = 0
for n in range(3, 200001, 2):
    x = n
    while x != 1:
        y = 3 * x + 1
        e = (y & -y).bit_length() - 1
        nxt = y >> e
        # 2^e nxt = 3x + 1 <= 4x  and  2^e nxt = x (3 + 1/x)
        assert (nxt << e) == 3 * x + 1 <= 4 * x
        steps += 1
        x = nxt
legal = 0
for u in range(1, 30000):
    for e in range(1, 41):
        v = (1 << e) * u - 1
        if v % 3 == 0:
            # I_e(u) = v/3 >= 2^(e-2) u  <=>  4v >= 3 * 2^e u
            assert 4 * v >= 3 * (1 << e) * u, (u, e)
            legal += 1
print(f'(1) {steps} odd steps satisfy 3x+1 <= 4x exactly; {legal} legal inverse steps satisfy I_e(u) >= 2^(e-2) u')

# (2) counts of n < X meeting both clocks
X = 2 * 10 ** 5
targets = [1, 2, 5, 7, 10, 16]
for t in targets:
    todd = t
    while todd % 2 == 0:
        todd //= 2
    hit = both = 0
    for n in range(1, X, 2):
        if n <= t:
            continue
        lt = math.log(n / t)
        c_dead = math.floor(10.46 * lt)
        s_dead = math.floor(3.4881 * lt)
        # C-steps to first reach t
        x, k, reach_c = n, 0, None
        while k <= c_dead:
            if x == t:
                reach_c = k
                break
            if x == 1 and t != 1:
                break
            x = x // 2 if x % 2 == 0 else 3 * x + 1
            k += 1
        if reach_c is None:
            continue
        hit += 1
        # S-steps to reach the odd part of t
        x, k, ok = n, 0, False
        while k <= s_dead:
            if x == todd:
                ok = True
                break
            y = 3 * x + 1
            x = y >> ((y & -y).bit_length() - 1)
            k += 1
        both += ok
    print(f'(2) t={t:2d}: odd n<2*10^5 reaching t within the C-clock: {hit:6d}; also within the S-clock: {both:6d}'
          f'  (= {both / (X / 2):.4f} of odd n);  stated lower bound floor(X/(t^2.1 D_all)) = 0')
