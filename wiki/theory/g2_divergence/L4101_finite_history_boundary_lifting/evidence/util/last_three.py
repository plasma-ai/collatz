"""A last-depth-three boundary family, with independent dyadic and real phases.

W_a=(3**(2*a+4)-25)/4, root=12*8**a-4, past word 2**a,3.
No huge power is materialized. Rational logarithm intervals certify the band.
"""

import itertools
from fractions import Fraction as F

from .prefix import affine, require


def log_interval(x, terms=90):
    t = F(x - 1, x + 1)
    low = 2 * sum((t ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    error = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return low, low + error


L2, U2 = log_interval(2)
L3, U3 = log_interval(3)
LOG3 = L3 / U2, U3 / L2


def log9(target, M):
    a = 0
    for j in range(M - 1):
        mod = 2 ** (j + 4)
        if pow(9, a, mod) != target % mod:
            a += 2**j
        require(pow(9, a, mod) == target % mod, ('log9', M, j))
    return a


def certificate(a, delta):
    low, high = ((2 * a + 3) * x for x in LOG3)
    B = low.numerator // low.denominator
    if high >= B + 1:
        return None
    # These compact interior intervals imply W has band B-1 and the
    # predecessor has band B-1-delta. They avoid endpoint rounding.
    lo, hi = (F(1, 32), F(1, 8)) if delta else (F(1, 4), F(3, 8))
    if not (B + lo < low <= high < B + hi):
        return None
    return B


def lift(word, e, delta):
    T, O, E = affine(word)
    M = T + e + 1
    r = ((2 ** (T + e) - E) * pow(3, -O, 2**M)) % 2**M
    target = ((4 * r + 25) * pow(81, -1, 2 ** (M + 2))) % 2 ** (M + 2)
    a0 = log9(target, M)
    period = 2 ** (M - 1)
    for t in range(10000):
        a = a0 + t * period
        if a < 3:
            continue
        B = certificate(a, delta)
        if B is not None:
            break
    else:
        raise AssertionError(
            ('finite phase search did not find witness', word, e, delta)
        )
    mod = 2 ** (M + 2)
    numerator = (pow(3, 2 * a + 4, mod) - 25) % mod
    require(numerator % 4 == 0 and numerator // 4 == r, ('future residue', word, e, a))
    # rho = 12*8**a-4 has v3(2*rho-1)=1, so it is a good root.
    require((24 * pow(8, a, 9) - 9) % 9 in (3, 6), ('root', a))
    return dict(
        word=list(word),
        terminal_depth=e,
        delta=delta,
        a=a,
        parameter_residue=a0,
        parameter_period=period,
        b=B - 1,
        K=2 * a + 3,
        s=0,
        d=3,
        kappa=0,
        future_time=T,
        future_precision=M,
        future_residue=r,
        phase_steps=t,
    )


def fixed_m_test():
    rows = []
    for m in (1, 2):
        H = 9**m
        seen = {}
        for n in range(1, 5 * 3 ** (2 * m - 1) + 1):
            q = (-36 * pow(16, -n, 11 * H)) % (11 * H)
            if q in seen:
                continue
            seen[q] = n
            z = (27**n * q - 8) // 11
            depth = (z & -z).bit_length() - 1
            if depth in (2, 3):
                y = (3**depth * z + 2**depth) // 2 ** (depth + 1)
                require(
                    (y & -y).bit_length() - 1 not in (2, 3), ('fixed m survivor', m, n)
                )
                rows.append(
                    dict(
                        m=m, n=n, q=q, depth=depth, exit_depth=(y & -y).bit_length() - 1
                    )
                )
        # The residue mod 64 determines the next exit for all n in
        # each q-class; test the complete odd/even period modulo 32.
        for q, n in seen.items():
            for offset in range(8):
                nn = n + len(seen) * offset
                z64 = ((q * pow(27, nn, 704) - 8) % 704) // 11
                if z64 % 16 == 8:
                    require((27 * z64 + 8) // 16 % 4 != 0, ('q class', m, q, nn, z64))
                elif z64 % 8 == 4:
                    require((9 * z64 + 4) // 8 % 4 != 0, ('q class', m, q, nn, z64))
    return rows


def run():
    records = []
    for n in range(5):
        for word in itertools.product((2, 3), repeat=n):
            for e in (2, 3):
                for delta in (0, 1):
                    records.append(lift(word, e, delta))
    rows = fixed_m_test()
    require(len(records) == 124, 'last-three coverage')
    return dict(
        constructions=len(records),
        max_a=max(r['a'] for r in records),
        fixed_m_D_rows=rows,
    )
