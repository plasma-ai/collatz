#!/usr/bin/env python3
"""Evidence for g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor.

Deterministic, stdlib only. Checks, in order:
  (1) ingredient (R2) exactly on 3000 seeded random plus-form orbit segments;
      the mirrored twin recursion on the 17-cycle of (3n-1)/2; both product
      identities exactly in rationals (trivial cycle 4/3, twin 2048/2187);
  (2) cell constants: (K, A) = (q_43, p_43) of log2(3) by continued-fraction
      expansion at 300 digits; t0 = floor(Theta) equals the registry literal;
      frac(Theta); log2(Theta - F) < -1e19, establishing the (R0) floor chain
      x >= ceil(F) = t0 + 1 > Theta from L2(c)+(d);
  (3) the scan at Y = 2^84 - 1, per-step slack eps = 2^-70: every m in [1,91]
      excluded, m = 92 and 93 not excluded -- by BOTH the closed-form
      one-long-run allocation and an exact dynamic program over all
      compositions of m into nu run lengths; the two must agree on every
      verdict and satisfy shortcut >= DP everywhere (validating convexity);
  (4) the saturation table: cap(92, log2(t0+1))/K, cap(91, .)/K, the m >= 93
      threshold in bits, and robustness of both verdicts at the weaker
      self-contained floor (Theta-1)/2.
Exit 0 and a final `RESULT PASS` iff every check holds.
"""

from __future__ import annotations

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 300
random.seed(43)

K = 205632218873398596256
A = 325919355854421968365
T0_LIT = 11235001691093021257301

LN2 = Decimal(2).ln()
DL = Decimal(3).ln() / LN2  # delta = log2 3
C = DL - 1
THETA = 1 / ((A - K * DL) * LN2).exp().__add__(Decimal(-1))
LOGSUM = (1 + 1 / THETA).ln()
KD = Decimal(K)
EPS = Decimal(2) ** -70

failures: list[str] = []


def check(label: str, ok: bool) -> None:
    """Record one named check and print its status line."""
    print(f'{"ok  " if ok else "FAIL"} {label}')
    if not ok:
        failures.append(label)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    return (n & -n).bit_length() - 1


# ---------- (1) ingredients ----------
ok_r2 = True
for _ in range(3000):
    x = random.randrange(3, 2**44) | 1
    k1 = v2(x + 1)
    z1 = (x + 1) >> k1
    y = x
    for _ in range(k1):
        y = (3 * y + 1) // 2
    e1 = v2(y)
    y >>= e1
    k2 = v2(y + 1)
    z2 = (y + 1) >> k2
    ok_r2 = ok_r2 and (3**k1 * z1 + 2**e1 - 1 == 2 ** (e1 + k2) * z2)
check('(R2) exact on 3000 seeded random segments', ok_r2)

orbit = [17]
while True:
    z = orbit[-1]
    z = (3 * z - 1) // 2 if z % 2 == 1 else z // 2
    if z == 17:
        break
    orbit.append(z)
blocks = []
i = 0
while i < len(orbit):
    x0 = orbit[i]
    k = v2(x0 - 1)
    zz = (x0 - 1) >> k
    j = i + k
    e = 0
    while j + e < len(orbit) and orbit[j + e] % 2 == 0:
        e += 1
    blocks.append((k, e, zz))
    i = j + e
mirror_ok = True
prod_minus = Fraction(1)
for idx, (k, e, zz) in enumerate(blocks):
    kn, en, zn = blocks[(idx + 1) % len(blocks)]
    mirror_ok = mirror_ok and (3**k * zz - 2**e + 1 == 2 ** (e + kn) * zn)
    prod_minus *= 1 - Fraction(2**e - 1, 3**k * zz)
check('twin mirrored recursion exact on the 17-cycle', mirror_ok)
check('twin mirrored product == 2^11/3^7 exactly', prod_minus == Fraction(2**11, 3**7))
check(
    'trivial-cycle plus product == 2^2/3^1 exactly',
    1 + Fraction(2**1 - 1, 3**1 * 1) == Fraction(2**2, 3**1),
)

# ---------- (2) cell constants ----------
xcf = DL
terms = []
for _ in range(50):
    a_i = int(xcf)
    terms.append(a_i)
    frac = xcf - a_i
    if frac == 0:
        break
    xcf = 1 / frac
h1, h2, k1_, k2_ = 1, 0, 0, 1
hits = []
for n, a_i in enumerate(terms):
    h, kq = a_i * h1 + h2, a_i * k1_ + k2_
    if kq == K:
        hits.append((n, h))
    h2, h1, k2_, k1_ = h1, h, k1_, kq
check('(K, A) == (q_43, p_43) of log2(3)', hits == [(43, A)])

t0 = int(THETA)
check('t0 == floor(Theta) == registry literal', t0 == T0_LIT)
frac_theta = THETA - t0
check('frac(Theta) in (0.4, 0.5)', Decimal('0.4') < frac_theta < Decimal('0.5'))
log2_theta = THETA.ln() / LN2
log2_delta = K * DL - log2_theta  # Delta = 3^K/Theta exactly
gap_exp = K - log2_delta  # log2(Theta - F), F = (3^K-2^K)/Delta
check(
    'log2(Theta - F) < -1e19 (floor chain: x >= t0+1 > Theta)',
    gap_exp < Decimal(-10) ** 19 or gap_exp < -(Decimal(10) ** 19),
)

# ---------- the climb machinery ----------
GCACHE: dict[int, Decimal] = {}


def G(n: int) -> Decimal:
    """Return (delta^n - 1) / (delta - 1) cached at working Decimal precision."""
    if n not in GCACHE:
        GCACHE[n] = (DL**n - 1) / C
    return GCACHE[n]


def cap(w: Decimal, n: int, eps: Decimal | int = EPS) -> Decimal:
    """Return the climb capacity for initial width w, run length n, and slack eps."""
    if n <= 0:
        return Decimal(0)
    return w * G(n) - (G(n) - n) * (1 - eps) / C


# exit-determining controls on the proof's slack constant and directions:
# (a) the page's per-step budget is valid and the tighter 2^-73 is NOT --
#     log2(1 + 2^-73) lies strictly in (2^-73, 2^-72);
u73 = Decimal(2) ** -73
log2_1p = (1 + u73).ln() / LN2
check(
    'log2(1+2^-73) in (2^-73, 2^-72): budget valid, 2^-73 is not',
    u73 < log2_1p < Decimal(2) ** -72,
)
# (b) the slack enters the cap with positive sign and its exact n=2 weight
#     (a zeroed or sign-flipped slack mutation flips this check);
slack_gap = cap(Decimal(84), 2, EPS) - cap(Decimal(84), 2, 0)
slack_expect = EPS * (G(2) - 2) / C
check(
    'slack sign and exact n=2 weight in cap_eps',
    slack_gap > 0 and abs(slack_gap - slack_expect) < Decimal(10) ** -280,
)
# (c) cap is increasing in W1 -- why a floor-evaluated row is a best-case
#     capacity comparison, never an exclusion by itself.
check(
    'cap increasing in W1 (floor row is best-case only)',
    cap(Decimal(74), 91, 0) > cap(Decimal(73), 91, 0),
)


M_MAX = 93
WS = Decimal(84)
Y = Decimal(2) ** 84 - 1

# DP over compositions for runs all starting at WS:
# best[r][t] = max over compositions of t into r parts of sum cap(WS, part)
best: list[list[Decimal]] = [[Decimal(0)] * (M_MAX + 1) for _ in range(M_MAX + 1)]
for t in range(1, M_MAX + 1):
    best[1][t] = cap(WS, t)
for r in range(2, M_MAX + 1):
    for t in range(r, M_MAX + 1):
        best[r][t] = max(
            cap(WS, part) + best[r - 1][t - part] for part in range(1, t - r + 2)
        )


def scan_m(m: int) -> tuple[bool, bool, Decimal, bool]:
    """Return (excluded_dp, excluded_sc, worst_dp, agree_and_dominated)."""
    x0cap = Decimal(m) / LOGSUM
    if x0cap > Y:
        raise AssertionError(f'Y < x0cap at m={m}: {Y} < {x0cap}')
    worst_dp = Decimal(0)
    worst_sc = Decimal(0)
    dominated = True
    for nu in range(1, m + 1):
        den = LOGSUM - Decimal(m - nu) / Y
        xcap = x0cap if den <= 0 else min(x0cap, Decimal(nu) / den)
        w1 = min(WS, (xcap + 1).ln() / LN2)
        if nu == 1:
            dp = sc = cap(w1, m)
        else:
            dp = max(cap(w1, l1) + best[nu - 1][m - l1] for l1 in range(1, m - nu + 2))
            sc = max(
                cap(WS, m - nu + 1) + w1 + (nu - 2) * WS,
                cap(w1, m - nu + 1) + (nu - 1) * WS,
            )
        dominated = dominated and (sc >= dp - Decimal(10) ** -150)
        worst_dp = max(worst_dp, dp / KD)
        worst_sc = max(worst_sc, sc / KD)
    return worst_dp < 1, worst_sc < 1, worst_dp, dominated


all_excluded = True
dominated_all = True
verdicts_agree = True
for m in range(1, 92):
    exc_dp, exc_sc, _, dom = scan_m(m)
    all_excluded = all_excluded and exc_dp and exc_sc
    verdicts_agree = verdicts_agree and (exc_dp == exc_sc)
    dominated_all = dominated_all and dom
check(
    'every m in [1, 91] excluded (DP and closed form agree)',
    all_excluded and verdicts_agree,
)
exc92_dp, exc92_sc, worst92, dom92 = scan_m(92)
exc93_dp, exc93_sc, worst93, dom93 = scan_m(93)
check(
    f'm = 92 NOT excluded (survives at {worst92:.6f} K)',
    (not exc92_dp) and (not exc92_sc),
)
check('m = 93 NOT excluded', (not exc93_dp) and (not exc93_sc))
check(
    'closed-form allocation dominates the exact DP everywhere',
    dominated_all and dom92 and dom93,
)

# ---------- (4) saturation table ----------
w_floor = (Decimal(t0) + 1).ln() / LN2
r92 = cap(w_floor, 92, 0) / KD
r91 = cap(w_floor, 91, 0) / KD
w_needed = (KD + (G(92) - 92) / C) / G(92)
half_floor_w = ((THETA - 1) / 2).ln() / LN2
r92h = cap(half_floor_w, 92, 0) / KD
r91h = cap(half_floor_w, 91, 0) / KD
print(f'     cap(92, log2(t0+1))/K = {r92:.6f}   cap(91, .)/K = {r91:.6f}')
print(
    f'     W1 to exclude m=92: {w_needed:.6f} bits; floor is {w_floor:.6f}'
    f' (deficit {w_floor - w_needed:.6f} bits)'
)
print(f'     at (Theta-1)/2: cap(92)/K = {r92h:.6f}, cap(91)/K = {r91h:.6f}')
check(
    'saturation: m = 92 unexcludable at the forced floor',
    r92 > 1 and Decimal('1.4999') < r92 < Decimal('1.5001'),
)
check(
    'm = 91 capacity below K at the forced floor (best-case row; '
    'the exclusion is the full scan)',
    r91 < Decimal('0.9464'),
)
check(
    'm >= 93 threshold 23.8+ bits under the floor',
    Decimal('23.8') < w_floor - w_needed < Decimal('23.9'),
)
check('verdicts robust at the weaker self-contained floor', r92h > 1 and r91h < 1)

if failures:
    print(f'RESULT FAIL ({len(failures)} failed)')
    sys.exit(1)
print('RESULT PASS')
