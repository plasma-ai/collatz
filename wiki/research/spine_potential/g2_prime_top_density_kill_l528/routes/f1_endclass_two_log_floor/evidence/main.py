#!/usr/bin/env python3
"""Base-rung windowed-coset-minima demand: exact-arithmetic probes.

All arithmetic is exact (int / Fraction). Sections:
  A. L561 sanity re-run at small n (full-period min 4, coset {4,5} mod 9,
     ord(8) = 2*3^(n-2)).  Cited as sanity replay, not re-proof.
  B. Bad-offset geometry at level B: S_B = {k : M_n(k) <= B}, size vs 2B/9,
     k-gap structure (the object a window must avoid).
  C. Windowed minima growth at polynomial index height: W(n,K) = min_{1<=k<=K}
     M_n(k) for K in {n, n^2, n^3}; log2 W / n table.
  D. Two-log floor calibration at the computed minima, using the corpus-quoted
     Bugeaud-Laurent Cor. 1 instantiation (p;a1,a2)=(3;2,m):
        nu_3(m 2^s -+ 1) <= 49.44 * B^2 * log 3 * max{log m, log 3},
        B = max{log(s / h'(m)) + 0.5, 10.99},  h'(m) := max{log m, log 3}.
     (Consumed at the prime_power_conductor_frontier lead's recorded standing;
     floats used ONLY for the calibration display, never for a verdict.)
  E. L557(b) f=1 identity weld verification + least-realizer floor comparison:
     m(G^{k0} F G^{k1}) + 5 == 3^(2k1+1) * rep_{3^(2k0)}(2^{-(3k1+1)}),
     with a forward-orbit valuation check, and the floor table
     (actual vs T3-chain 1.5(k0+k1+?) vs identity-with-true-M).
  F. Fence numbers: index height s* where the quoted floor goes trivial.
"""

from __future__ import annotations

import math

import flint

flint.ctx.dps = 50


def rep(z: int, M: int) -> int:
    """Return the least positive residue of ``z`` modulo ``M`` in ``{1, ..., M}``."""
    r = z % M
    return r if r != 0 else M


def v3(x: int) -> int | None:
    """Return the 3-adic valuation of ``x``, or ``None`` if ``x == 0``."""
    if x == 0:
        return None
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


print('=' * 72)
print('A. L561 sanity replay (small n)')
print('=' * 72)
for n in (4, 6, 8, 10):
    M3n = 3**n
    Pn = 2 * 3 ** (n - 2)
    # ord of 8 mod 3^n
    o, t = 1, 8 % M3n
    while t != 1:
        t = (t * 8) % M3n
        o += 1
    inv2 = pow(2, -1, M3n)
    x = inv2  # k = 0 : rep(2^{-1} 8^{0})
    inv8 = pow(8, -1, M3n)
    mins = None
    argmin = None
    mod9ok = True
    for k in range(Pn):
        r = rep(x, M3n)
        if r % 9 not in (4, 5):
            mod9ok = False
        if mins is None or r < mins:
            mins, argmin = r, k
        x = (x * inv8) % M3n
    if o != Pn:
        raise AssertionError((n, o, Pn))
    if mins != 4 or argmin != Pn - 1:
        raise AssertionError((n, mins, argmin))
    if not mod9ok:
        raise AssertionError(f'coset mod 9 left {{4, 5}} at n={n}')
    print(
        f'  n={n:2d}: ord(8)={o}=2*3^{n - 2}, full-period min={mins} '
        f'at k={argmin}=P_n-1, coset mod 9 in {{4,5}}: OK'
    )

print()
print('=' * 72)
print('B. Bad-offset geometry: S_B = {k in [0,P_n): M_n(k) <= B}')
print('=' * 72)
n = 12
M3n = 3**n
Pn = 2 * 3 ** (n - 2)
inv2 = pow(2, -1, M3n)
inv8 = pow(8, -1, M3n)
for B in (10, 100, 1000):
    # enumerate coset members y <= B (y = rep of 2^{-1} 8^{-k}), i.e. dlog side:
    bad = []
    x = inv2
    for k in range(Pn):
        if rep(x, M3n) <= B:
            bad.append(k)
        x = (x * inv8) % M3n
    gaps = (
        [(bad[(i + 1) % len(bad)] - bad[i]) % Pn for i in range(len(bad))]
        if bad
        else []
    )
    print(
        f'  n={n}, B={B:5d}: #S_B={len(bad):4d}  (2B/9={2 * B / 9:8.1f})  '
        f'min k-gap={min(gaps) if gaps else "-"}  max k-gap={max(gaps) if gaps else "-"}  P_n={Pn}'
    )

print()
print('=' * 72)
print('C. Windowed minima at polynomial index height (k=1..K; k=0 anchor excluded)')
print('=' * 72)
print(
    f'  {"n":>3} {"K":>8} {"W(n,K)=min M_n(k)":>26} {"log2 W":>9} '
    f'{"log2 W / n":>11} {"log2(3^n/K)":>12}'
)
rows: list[tuple[int, int, int, int]] = []
for n in (10, 14, 18, 22, 26, 30, 34, 38):
    M3n = 3**n
    inv2 = pow(2, -1, M3n)
    inv8 = pow(8, -1, M3n)
    for K in (n, n * n):
        x = inv2
        best: int | None = None
        bestk: int | None = None
        for k in range(1, K + 1):
            # iterate incrementally
            if k == 1:
                x = (inv2 * inv8) % M3n
            else:
                x = (x * inv8) % M3n
            r = rep(x, M3n)
            if best is None or r < best:
                best, bestk = r, k
        if best is None or bestk is None:
            raise AssertionError(f'empty window for n={n}, K={K}')
        l2 = math.log2(best)
        print(
            f'  {n:3d} {K:8d} {best:26d} {l2:9.2f} {l2 / n:11.3f} '
            f'{n * math.log2(3) - math.log2(K):12.2f}'
        )
        rows.append((n, K, best, bestk))

# one deeper window for n=38
n = 38
M3n = 3**n
inv2 = pow(2, -1, M3n)
inv8 = pow(8, -1, M3n)
K = n**3
x = inv2
best = None
for _ in range(1, K + 1):
    x = (x * inv8) % M3n
    r = rep(x, M3n)
    if best is None or r < best:
        best = r
if best is None:
    raise AssertionError(f'empty window for n={n}, K={K}')
print(
    f'  {n:3d} {K:8d} {best:26d} {math.log2(best):9.2f} '
    f'{math.log2(best) / n:11.3f} {n * math.log2(3) - math.log2(K):12.2f}'
)

print()
print('=' * 72)
print('D. Two-log floor calibration at computed minima (quoted BL96 Cor.1 shape)')
print('=' * 72)
LOG3 = math.log(3)
LOG3_ARB = flint.arb(3).log()


def bl96_rhs(y: int, s: int) -> flint.arb:
    """Compute a certified ``flint.arb`` enclosure for the BL96 Cor. 1 RHS."""
    log_y = flint.arb(y).log()
    if log_y > LOG3_ARB:
        hprime = log_y
    elif log_y <= LOG3_ARB:
        hprime = LOG3_ARB
    else:
        raise AssertionError(f'undecided ball comparison log({y}) vs log(3)')
    b_cand = (flint.arb(s) / hprime).log() + flint.arb(1) / flint.arb(2)
    b_floor = flint.arb(1099) / flint.arb(100)
    if b_cand > b_floor:
        b_val = b_cand
    elif b_cand <= b_floor:
        b_val = b_floor
    else:
        raise AssertionError(f'undecided ball comparison for B at y={y}, s={s}')
    return (flint.arb(4944) / flint.arb(100)) * b_val * b_val * LOG3_ARB * hprime


print(
    f'  {"n":>3} {"K":>8} {"argmin k":>9} {"y=W(n,K)":>24} '
    f'{"nu_3(y*2^(3k+1)-1)":>19} {"BL96 RHS":>12} {"n<=RHS?":>8}'
)
for n, K, y, bestk in rows:
    s = 3 * bestk + 1
    lhs = v3(y * pow(2, s) - 1)
    if lhs is None:
        raise AssertionError(f'unexpected zero in v3 at n={n}, y={y}, s={s}')
    rhs = bl96_rhs(y, s)
    n_arb = flint.arb(n)
    if n_arb <= rhs:
        below_rhs = True
    elif n_arb > rhs:
        below_rhs = False
    else:
        raise AssertionError(f'undecided ball comparison n={n} vs BL96 RHS')
    print(
        f'  {n:3d} {K:8d} {bestk:9d} {y:24d} {lhs:19d} '
        f'{float(rhs):12.1f} {below_rhs!s:>8}'
    )
print('  (identity nu_3 >= n is definitional; the calibration shows the published')
print("   floor's slack: RHS/n ratio is the gap between theorem and truth)")

print()
print('=' * 72)
print('E. L557(b) f=1 identity weld + least-realizer floor comparison')
print('=' * 72)


def word_f1(k0: int, k1: int) -> list[int]:
    """Build valuation word ``G^{k0} F G^{k1}`` with ``G = (1, 2)`` and ``F = (2)``."""
    return [1, 2] * k0 + [2] + [1, 2] * k1


def gamma_and_m(w: list[int]) -> tuple[int, int, int]:
    """Return ``(m(w), tau, A)`` for valuation word ``w``."""
    tau = len(w)
    A = 0
    Apart = [0]
    for a in w:
        A += a
        Apart.append(A)
    M = 3**tau
    c = 0
    for i in range(1, tau + 1):
        c = (c + pow(3, tau - i, M) * pow(2, Apart[i - 1], M)) % M
    gamma = (c * pow(2, -A, M)) % M
    return rep(gamma, M), tau, A


def follows_end(w: list[int]) -> tuple[int | None, int | None]:
    """Compute a small positive odd seed following ``w`` and its end value.

    Uses the exact 2-adic cylinder ``x == -c_tau 3^{-tau} (mod 2^{A_tau})``;
    ``m(w)`` is the end-class least representative (L548/L557 reading).
    """
    tau = len(w)
    A = sum(w)
    mod2 = 2 ** (A + 1)
    c = 0  # integer carry c_tau
    Ai = 0
    for a in w:
        c = 3 * c + 2**Ai  # deposit at the odd step, then A grows
        Ai += a
    # exact cylinder: 3^tau x + c ≡ 2^A (mod 2^{A+1}) — one class mod 2^{A+1}
    x0 = ((2**A - c) * pow(3, -tau, mod2)) % mod2
    x = x0
    for a in w:
        t = 3 * x + 1
        v = (t & -t).bit_length() - 1
        if v != a:
            return None, None
        x = t >> v
    return x0, x


print(
    f'  {"k0":>3} {"k1":>3} {"m(w)":>22} {"identity ok":>11} {"endclass ok":>11} '
    f'{"log2(m+5)":>10} {"log2 end":>9} {"log2 seed":>9} {"log2 M":>8}'
)
for k0, k1 in [(2, 2), (3, 5), (5, 3), (4, 8), (8, 4), (6, 6), (3, 12), (12, 3)]:
    w = word_f1(k0, k1)
    m, tau, _a = gamma_and_m(w)
    Mn = 3 ** (2 * k0)
    Mval = rep(pow(2, -(3 * k1 + 1), Mn), Mn)
    ident = m + 5 == 3 ** (2 * k1 + 1) * Mval
    seed, end = follows_end(w)
    endok = (end is not None) and (end % 3**tau == m % 3**tau) and (end >= m)
    if seed is None or end is None:
        raise AssertionError(f'follows_end failed at (k0, k1) = ({k0}, {k1})')
    print(
        f'  {k0:3d} {k1:3d} {m:22d} {ident!s:>11} {endok!s:>11} '
        f'{math.log2(m + 5):10.2f} {math.log2(end):9.2f} '
        f'{math.log2(seed):9.2f} {math.log2(Mval):8.2f}'
    )

print()
print('=' * 72)
print('F. Fence numbers: index height where the quoted two-log floor dies')
print('=' * 72)
# Floor nontrivial iff n > 49.44 * B^2 * log3 * log3 at y ~ 3 (weakest y):
# constant-B regime: y >= exp(n / (49.44 * 10.99^2 * log3)) whenever
# log(s/h'(y)) + 0.5 <= 10.99, i.e. s <= h'(y) * e^{10.49}.
c0 = 49.44 * 10.99**2 * LOG3
print(
    f'  constant-B regime floor: log y >= n / {c0:.1f}  (i.e. log2 y >= n/{c0 * math.log(2):.1f})'
)
for n in (100, 1000, 10000, 100000):
    logy = n / c0
    smax = max(logy, LOG3) * math.exp(10.49)
    print(
        f'  n={n:6d}: floor log2 y >= {logy / math.log(2):10.2f}; valid while s=3k+1 <= {smax:.3e} '
        f'(k height ~ e^{{10.49}} * n/{c0:.0f})'
    )
# variable-B: for s beyond, floor log y >= n/(49.44*log3*(log(s/h')+.5)^2), dies ~ s = exp(sqrt(n/(49.44*log3)))
for n in (100, 1000, 10000):
    sdie = math.exp(math.sqrt(n / (49.44 * LOG3)))
    print(
        f'  n={n:6d}: variable-B floor trivial (log y ~ 1) once log s ~ sqrt(n/{49.44 * LOG3:.1f}): s ~ {sdie:.3e}'
    )
print()
print('ALL CHECKS PASSED (assertions raised none)')
