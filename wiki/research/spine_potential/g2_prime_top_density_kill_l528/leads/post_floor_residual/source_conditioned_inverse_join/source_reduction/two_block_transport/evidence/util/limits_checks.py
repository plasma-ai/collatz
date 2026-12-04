"""Finite cylinders and counterexamples used in the symbolic-limit discussion."""
from fractions import Fraction as F
from itertools import product
import random
from support import info, source, replay, require

def periodic_reductions():
    rows = []
    for w in ('1', '110', '101', '1110', '110101', '110110101'):
        ell, o, C = info(w)
        B = 3 ** o - 2 ** ell
        require(B > 0, 'expanding period')
        k = 1
        while (2 ** k - 1) % B:
            k += 1
        require(k < 10000, 'finite order witness')
        delta = F(C, B)
        shift = (2 ** k - 1) * delta
        require(shift.denominator == 1, 'dyadic affine intercept')
        K = max(k, 4)
        while True:
            r = -C * pow(B, -1, 2 ** K) % 2 ** K
            if r > shift:
                break
            K += 1
        N = max(K + 30, k + 30)
        word = (w * ((N + ell - 1) // ell))[:N]
        n = source(word)
        require(n > shift and (n - shift) % 2 ** k == 0, 'positive actual cylinder donor')
        y = int((n - shift) / 2 ** k)
        replay(n, word)
        replay(y, word[:N - k])
        dd = delta
        qs = []
        for a in map(int, w):
            qs.append(str((F(1, 2 ** k) - 1) * dd))
            dd = (3 * dd - 1) / 2 if a else dd / 2
        require(dd == delta, 'rational cycle closes')
        rows.append(dict(period=w, k=k, K=K, least_cylinder_source=r, delta=str(delta), shift=int(shift), state_offsets=qs))
    return rows

def two_sided_lifts():
    count = 0
    for N in range(2, 9):
        for eps in product((0, 1), repeat=N):
            modulus = 8 ** N
            z0 = -sum((e * 8 ** i * pow(9, -i - 1, modulus) for i, e in enumerate(eps))) % modulus
            if z0 == 0:
                z0 = modulus
            z = z0
            C = 0
            zs = [z]
            for i, e in enumerate(eps):
                require((9 * z + e) % 8 == 0, 'ceiling digit guard')
                require(z % 8 == (0 if e == 0 else 7), 'literal ceiling branch')
                z = (9 * z + e) // 8
                zs.append(z)
            for n in range(1, N):
                K = N - n
                C = sum((eps[i] * 8 ** i * 9 ** (n - 1 - i) for i in range(n)))
                require(8 ** n * zs[n] == 9 ** n * z0 + C, 'past identity')
                require(zs[n] % 9 ** n == C * pow(8, -n, 9 ** n) % 9 ** n, 'full ternary past')
                fut = -sum((eps[n + i] * 8 ** i * pow(9, -i - 1, 8 ** K) for i in range(K))) % 8 ** K
                require(zs[n] % 8 ** K == fut, 'full binary future')
                if any(eps):
                    require(0 < zs[n] < 9 ** n * 8 ** K, 'unique CRT-height window still inhabited')
                count += 1
    return dict(joint_checks=count, all_nonconstant_digit_cylinders_inhabit_strict_window=True)

def nearest_form():
    random.seed(71)
    checked = 0
    for _ in range(20):
        N = 60
        eps = [random.randrange(2) for _ in range(N)]
        mod = 8 ** N
        z = -sum((e * 8 ** i * pow(9, -i - 1, mod) for i, e in enumerate(eps))) % mod
        if z == 0:
            z = mod
        us = []
        for i, e in enumerate(eps):
            require((z + e) % 8 == 0, 'u integer')
            us.append((z + e) // 8)
            z = (9 * z + e) // 8
        for i in range(N - 1):
            require(8 * us[i + 1] - 9 * us[i] == eps[i + 1] - eps[i], 'alternating recurrence')
        ds = [eps[i + 1] - eps[i] for i in range(N - 1)]
        E0 = sum((F(d) * F(8, 9) ** i / 9 for i, d in enumerate(ds)))
        xi = F(us[0]) + E0
        for i, u in enumerate(us):
            E = sum((F(d) * F(8, 9) ** j / 9 for j, d in enumerate(ds[i:])))
            require(xi * F(9, 8) ** i - u == E, 'exact finite tail equality')
            require(abs(E) <= F(1, 9), 'real bound')
            checked += 1
    require(F(8, 9) >= F(1, 9), 'overlapping digit IFS')
    u = 1
    digits = []
    for _ in range(2):
        d = next((d for d in (-1, 0, 1) if (4 * u + d) % 3 == 0))
        digits.append(d)
        u = (4 * u + d) // 3
    require(digits == [-1, -1], 'q3 alternation failure')
    return dict(nearest_checks=checked, q3_forced_digits=digits, real_tail_set='[-1/9,1/9]')

def local_scope_checks():
    require(replay(3, '110') == 4 and replay(7, '111') == 26, 'unequal-count endpoint example')
    require(19 * 3 - 50 == 7 and 19 * 4 - 50 == 26, 'affine endpoint copy')
    require(19 * 5 + 50 == 145, 'unmatched carry')
    require(2 // 2 % 2 != 4 // 2 % 2, 'same input parity insufficient at p=1/2')
    return dict(endpoint_copy=dict(x=3, next=4, shadow=7, shadow_next=26, a=19, b=-50), missing_lookahead=dict(p='1/2', q=0, x_values=[2, 4], shadow_parities=[1, 0]))
