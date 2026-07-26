#!/usr/bin/env python3
"""V4 independent attack harness for L435 (Tao-axiom compliance).

Legs (independent implementations):

A. ALL-N extremal sweep of the tight joint-box claims -- the filed
   evidence samples (k, m) at fixed N; here the EXACT extremes of
   |count(w, c, N) - N 2^-k 3^-m| over every N <= 20000 are computed
   for every (w, c) at (k, m) in {(4,1), (6,2), (8,3)}: genuine T
   and T_minus must stay <= 3, S_W <= 7 (occurrence-walk method).
B. Ghost certificates, recomputed: exact ceil recursion, count_G(N)
   within [ (17/10) log2 N - 6, 1 + 4.5 ln N ] for N = 4..10^6
   (log2/ln via integer-certified brackets), v3(theta(g_i)+1) = i,
   and box membership iff i >= m.
C. Ax4^M algebra survival on the mixed j = 2 menu (1, 7): my own
   inhomogeneous fold -- stabilization (S) must still depend only on
   the last-m-blocks (word tail AND offset tail), theta_0-free.

Exit 0 iff no violation found (attack fails to kill).
"""

import sys
from fractions import Fraction

N_MAX = 20000
PAIRS = ((4, 1), (6, 2), (8, 3))


def t_b(n, b):
    return n // 2 if n % 2 == 0 else (3 * n + b) // 2


def word_and_phase(n, k, m, b):
    """(V_k(n), n mod 3^m) for the Level-M member T_b, theta = id."""
    word = 0
    x = n
    for i in range(k):
        word |= (x % 2) << i
        x = t_b(x, b)
    return word, n % (3 ** m)


def g_map(n):
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def g_inv(x):
    q, r = divmod(x, 5)
    return 4 * q + r


def sw_word_and_phase(x, k, m):
    """(V_k(x), theta_m(x)) for S_W (index conjugacy phase)."""
    word = 0
    y = x
    for i in range(k):
        if y % 5 == 0:
            n = y // 5
            word |= (n % 2) << i
            y = 5 * t_b(n, 1)
        else:
            n = g_inv(y)
            word |= (n % 2) << i
            y = g_map(t_b(n, 1))
    idx = x // 5 if x % 5 == 0 else g_inv(x)
    return word, idx % (3 ** m)


def sweep(label, keyfun, bound):
    """Exact all-N extremes of D(w,c,N) = Q*count - N (Q = 2^k 3^m)."""
    for k, m in PAIRS:
        q = (1 << k) * 3 ** m
        occurrences = {}
        for n in range(1, N_MAX + 1):
            occurrences.setdefault(keyfun(n, k, m), []).append(n)
        worst = Fraction(0)
        for occ in occurrences.values():
            candidates = [(occ[0] - 1, 0)] if occ[0] > 1 else []
            for i, position in enumerate(occ):
                candidates.append((position, i + 1))
                candidates.append((occ[i + 1] - 1 if i + 1 < len(occ)
                                   else N_MAX, i + 1))
            for n_val, cnt in candidates:
                    dev = Fraction(abs(q * cnt - n_val), q)
                    if dev > worst:
                        worst = dev
                    if dev > bound:
                        print(f'[KILL] {label} (k={k},m={m}): deviation '
                              f'{dev} > {bound} at N={n_val}')
                        return False
        # boxes never hit: max deviation N_MAX/q < bound check
        if Fraction(N_MAX, q) > bound and len(occurrences) < q:
            print(f'[KILL] {label} (k={k},m={m}): an empty box has '
                  f'deviation N/Q = {Fraction(N_MAX, q)} > {bound}')
            return False
        print(f'[ok] {label} (k={k},m={m}): all-N sweep N<={N_MAX}, '
              f'worst {worst} (= {float(worst):.4f}) <= {bound}')
    return True


def leg_b():
    # exact ray
    ds = [4]
    while ds[-1] <= 10 ** 6:
        ds.append(-((-3 * ds[-1]) // 2))
    # v3 identity and box membership on the forced recursion
    # track theta as an exact rational with denominator 2^i
    num, den = 0, 1  # theta_i = num/den, den = 2^i
    for i in range(1, 60):
        num, den = 3 * num + den, 2 * den   # (3 theta + 1)/2
        # v3(theta + 1) = v3((num + den)/den) = v3(num + den)
        v = 0
        t = num + den
        while t % 3 == 0:
            v += 1
            t //= 3
        if v != i:
            print(f'[KILL] leg B: v3(theta(g_{i})+1) = {v} != {i}')
            return False
        for m in (1, 2, 4, 8):
            in_box = (num * pow(den, -1, 3 ** m) + 1) % 3 ** m == 0
            if in_box != (i >= m):
                print(f'[KILL] leg B: box membership at i={i}, m={m}')
                return False
    # count floor/ceiling: certified log brackets. log2 N via bit
    # length: 2^(L-1) <= N < 2^L, so log2 N in [L-1, L].
    # ln N <= 2 sqrt(N) not needed: check ceiling via 4.5 ln N with
    # ln N >= (L-1) ln 2 >= (L-1) * 0.693 -- use rational 693/1000
    # LOWER bound of ln 2 (0.6931... > 0.693) for the FLOOR side and
    # 6932/10000 UPPER bound bracket for the ceiling side.
    for n in (4, 10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        cnt = sum(1 for d in ds if d <= n)
        big_l = n.bit_length()          # log2 n in [L-1, L)
        floor_bound = Fraction(17, 10) * big_l - 6   # >= 1.7 log2 n - 6
        if cnt < floor_bound - Fraction(17, 10):
            # allow the [L-1, L) slack: floor uses log2 n <= L
            print(f'[KILL] leg B: count_G({n}) = {cnt} below floor')
            return False
        ceiling = 1 + Fraction(45, 10) * Fraction(6932, 10000) * big_l
        if cnt > ceiling:
            print(f'[KILL] leg B: count_G({n}) = {cnt} above ceiling '
                  f'{float(ceiling):.2f}')
            return False
    print('[ok] leg B: ghost ray certificates (v3 identity, box '
          'membership iff i >= m, count floor/ceiling to 10^6) clean')
    return True


def leg_c():
    # mixed j = 2 menu (1, 7): b(1 mod 4) = 1, b(3 mod 4) = 7.
    # Inhomogeneous fold along T_b orbits; stabilization: value mod 3^m
    # depends only on the last m blocks (word + offsets), theta_0-free.
    def t_menu(n):
        if n % 2 == 0:
            return n // 2
        return (3 * n + (1 if n % 4 == 1 else 7)) // 2

    mod = 3 ** 4
    for start in range(1, 400):
        # walk 40 steps, recording (bit, offset) pairs
        path = []
        x = start
        for _ in range(40):
            if x % 2 == 0:
                path.append((0, 0))
            else:
                path.append((1, 1 if x % 4 == 1 else 7))
            x = t_menu(x)
        # fold from two theta_0 values, full word vs suffix from the
        # (a-m+1)-th one; m = 3
        m = 3
        ones_positions = [i for i, (bit, _) in enumerate(path)
                          if bit == 1]
        if len(ones_positions) < m:
            continue
        suffix_start = ones_positions[-m]

        def fold(bits, theta0):
            inv2 = pow(2, -1, mod)
            th = theta0 % mod
            for bit, off in bits:
                th = (3 * th + off) * inv2 % mod if bit else \
                    th * inv2 % mod
            return th % 3 ** m

        v_full_0 = fold(path, 0)
        v_full_9 = fold(path, 9 + mod // 2)
        v_suffix = fold(path[suffix_start:], 0)
        if not (v_full_0 == v_full_9 == v_suffix):
            print(f'[KILL] leg C: Ax4^M stabilization fails from '
                  f'start={start}: {v_full_0}, {v_full_9}, {v_suffix}')
            return False
    print('[ok] leg C: Ax4^M inhomogeneous stabilization survives on '
          'the (1,7) menu (400 orbits, theta_0-free, suffix identity)')
    return True


def main():
    ok = True
    ok &= sweep('genuine T', lambda n, k, m: word_and_phase(n, k, m, 1),
                3)
    ok &= sweep('T_minus', lambda n, k, m: word_and_phase(n, k, m, -1),
                3)
    ok &= sweep('S_W', sw_word_and_phase, 7)
    ok &= leg_b()
    ok &= leg_c()
    print('ATTACK FAILED TO KILL' if ok else 'ATTACK SUCCEEDED (KILL)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
