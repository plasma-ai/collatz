#!/usr/bin/env python3
"""Evidence for L194 (the R_A1 candidate through the admission bar).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. Integer certificates: 3^3 < 2^5 (L3 - 1 < 2/3: the discount rate
   dominates T's max log-growth rate, so D3 is total with a certified
   stopping rule); 3^8 < 2^13 (beta = 5/8 > L3 - 1: the ledger drop
   pays the climb gain); 3^19 < 2^31 (5 - 3 L3 > 2/19: the tail-quiet
   threshold slope); the exact rational identities 5/8 < 3/2 and
   -24K + 5(2K) = -14K (the -(7/12)K jump response, 24ths).
2. Lemma W0 (all-even windows): Delta D3 = min(D3(x_K), 2K), checked
   directly on every all-even window start below a sweep bound and on
   the DESC grid.
3. Lemma W1 (in-climb anchor windows x_0 = 2^t(2w+1) - 1, t >= K+6):
   the tropical formula Delta D3 = max(3(t-K), S3 + 2K) - max(3t, S3)
   exact on every grid member (t to 600, w to ~2^170); TAIL-QUIET
   members (S3 <= 3t - 5K) have Delta D3 = -3K exactly and negative
   response; the certified recession threshold
   2t >= 19(3 bitlen(2w+1) + 5K) implies tail-quiet at every grid
   member it covers.
4. Tail-loud face, stated loud: engineered members with
   3^t u == -1 mod 2^(2t+1) at t = 60 (x_0 ~ 2^181) are TAIL-LOUD
   (S3 >= 3t) with Delta D3 = +2K and POSITIVE response — the open
   validity face.
5. JUMP_X1 (x_0 = 2^K x_K into the climb): Delta D3 = +2K exactly at
   every member while the v_2(x+1) increment jumps by +t (unbounded);
   response -(7/12)K < 0 CONSTANT. F5 = JUMP_2K
   (x_0 = 2^{2K}(2^s v - 1)): same prepaid response. JUMP_X: bounded,
   negative on the grids, with the engineered deep-tail K = 2 member
   positive (recorded loud with the tail-loud face). DESC: W0 exact,
   response < 0 at every member.
6. Grid reach: the committed grids top out at max member bitlength
   608 (the JUMP_X1 tuple t = 600, K = 8), and the anchor grid
   reaches past the ~2^180 convention.
7. Non-(r, E)-factoring witness: the INTO-1 class (r, E) = (2, 11),
   c = +1 contains chains with head D3 = 6 (v_0 = 227, word (1, 10))
   and head D3 = 3 (v_0 = 213, word (7, 4)) — R_A1 does not factor
   through the (r, E) class data.
8. Mechanical gate, restated by content: two independently derived
   exact verdict routines for the sub-functional
   R_M = log2 x + (5/8) v_2(x+1), delta = 1/8 (threshold-algebra
   route vs 8-power ledger route) agree verdict-for-verdict on a
   420-window battery (anchor, jump, and dense small-odd windows).
9. Class-exit witness pair at (K, t) = (4, 60): two anchors, both
   == -1 mod 2^t, all eight probed nu2-coordinate increments
   IDENTICAL (including the scale-tuned x +- 2^K forms), same parity
   class, yet Delta D3 = -3K on one and +2K on the other — no fixed
   (alpha, beta, gamma) template at any (K, m, U) reproduces both.

Runtime: --quick < 1 s; full (default) < 1 s (the full mode widens
the W0 sweep and the anchor grid; both are cheap because D3's
certified stopping rule terminates in O(bitlen) steps).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L194 (R_A1 through the admission bar): certificates, '
    'W0/W1 window laws, recession, jump families, grid reach, the '
    'non-factoring witness, the two-route R_M gate, and the '
    'class-exit pair.'
).parse_args()
checker = Checker()

# Sweep fences (quick / full).
W0_SWEEP = 2**9 if arguments.quick else 2**12
BATTERY_ODD_STOP = 404  # battery size is part of the statement
ANCHOR_TW = ([(0, 0)] if arguments.quick else []) + [
    # (t, w) anchor tuples; t below is a floor raised to K + 6.
    (20, 0),
    (20, 5),
    (60, 1),
    (60, (1 << 170) // 2),
    (240, 0),
    (240, 5),
    (560, 2),
    (600, 0),
]
JUMP_TW = [(8, 0), (16, 1), (40, 5), (80, 0), (200, (1 << 170) // 2), (600, 0)]


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def window(x0: Any, K: Any) -> Any:
    """Compute window."""
    xs = [x0]
    for _ in range(K):
        xs.append(t_map(xs[-1]))
    return xs


def d3_tail(x_start: Any, k0: Any, cap_steps: Any) -> Any:
    """max_{j >= 0} (3 v_2(T^j(x_start) + 1) - 2(k0 + j)), exact.

    Stopping rule: T^j(x) + 1 <= (3/2)^j (x + 1), so every later term
    is < 3 log2(cur + 1) - 2k, a majorant that strictly decreases by
    at least 5 - 3 L3 > 2/19 per step (certificate 3^19 < 2^31); once
    the running best dominates it — decided by the integer comparison
    2^(best + 2k) >= (cur + 1)^3 — no later term can win. Raises on
    cap exhaustion, never returns a cap artifact.
    """
    cur, k = x_start, k0
    best = 3 * v2(cur + 1) - 2 * k
    for _ in range(cap_steps):
        exponent = best + 2 * k
        if exponent >= 0 and (1 << exponent) >= (cur + 1) ** 3:
            return best
        cur = t_map(cur)
        k += 1
        best = max(best, 3 * v2(cur + 1) - 2 * k)
    raise RuntimeError(
        f'd3_tail cap {cap_steps} exhausted (x_start ~ 2^{x_start.bit_length()})'
    )


def d3(x: Any) -> Any:
    """Compute d3."""
    return d3_tail(x, 0, 40 * (3 * x.bit_length() + 20))


def response_sign(x0: Any, xK: Any, dd3: Any) -> Any:
    """Sign of 24 Delta log2 x + 5 Delta D3 as the exact integer comparison x_K^24 2^(5 dd3) vs x_0^24; returns -1 / 0 / +1."""
    shift = 5 * dd3
    lhs, rhs = xK**24, x0**24
    if shift >= 0:
        lhs <<= shift
    else:
        rhs <<= -shift
    return (lhs > rhs) - (lhs < rhs)


def anchor_member(t: Any, w: Any) -> Any:
    """Compute anchor member."""
    return (1 << t) * (2 * w + 1) - 1


def engineered_tailloud_u(t: Any) -> Any:
    """Odd u with 3^t u == -1 mod 2^(2t+1): the post-climb point arrives at 2-adic depth >= 2t at k = t + 1, forcing S3 >= 6t - 2(t + 1) > 3t for t > 2."""
    mod = 1 << (2 * t + 1)
    u = (-pow(3, -t, mod)) % mod
    if u % 2 == 0:
        u += mod
    if not (u % 2 == 1):
        raise AssertionError('check failed: u % 2 == 1')
    return u


# 1. Integer certificates. ------------------------------------------
checker.check(
    'C1 rate certificate 3^3 < 2^5 (D3 total, certified stopping)', 3**3 < 2**5
)
checker.check('C2 margin certificate 3^8 < 2^13 (beta = 5/8 > L3 - 1)', 3**8 < 2**13)
checker.check('C3 slope certificate 3^19 < 2^31 (5 - 3 L3 > 2/19)', 3**19 < 2**31)
checker.check(
    'C4 absorption ceiling 5/8 < 3/2 and jump response '
    '24(-K) + 5(2K) = -14K (i.e. -(7/12)K) exact',
    5 * 2 < 3 * 8 and -24 + 10 == -14,
)

# 2. Lemma W0 sweep + derivation shape. -----------------------------
w0_ok = True
for K in (1, 2, 3, 4):
    for y in range(1, W0_SWEEP):
        x0 = y << K  # guarantees K even steps
        xs = window(x0, K)
        if any(x % 2 for x in xs[:-1]):
            w0_ok = False
            break
        dd3 = d3(xs[-1]) - d3(x0)
        if dd3 != min(d3(xs[-1]), 2 * K) or not 0 <= dd3 <= 2 * K:
            w0_ok = False
            break
checker.check(
    f'W0 all-even windows K <= 4, starts 2^K y, '
    f'y < {W0_SWEEP}: Delta D3 = min(D3(x_K), 2K) in '
    '[0, 2K] exactly',
    w0_ok,
)

# 3. Lemma W1 on the anchor grid + recession. -----------------------
max_bitlen = 0
anchor_ok, quiet_seen, certified_seen = True, 0, 0
for K in (2, 4, 8):
    for t_floor, w in ANCHOR_TW:
        t = max(t_floor, K + 6)
        x0 = anchor_member(t, w)
        max_bitlen = max(max_bitlen, x0.bit_length())
        xs = window(x0, K)
        anchor_ok = anchor_ok and all(x % 2 for x in xs[:-1])
        dd3 = d3(xs[-1]) - d3(x0)
        xt = x0
        for _ in range(t):
            xt = t_map(xt)
        s3 = d3_tail(xt, t, 40 * (3 * xt.bit_length() + 20))
        anchor_ok = anchor_ok and dd3 == (max(3 * (t - K), s3 + 2 * K) - max(3 * t, s3))
        quiet = s3 <= 3 * t - 5 * K
        certified = 2 * t >= 19 * (3 * (2 * w + 1).bit_length() + 5 * K)
        if certified:
            certified_seen += 1
            anchor_ok = anchor_ok and quiet
        if quiet:
            quiet_seen += 1
            anchor_ok = anchor_ok and dd3 == -3 * K
            anchor_ok = anchor_ok and response_sign(x0, xs[-1], dd3) < 0
checker.check(
    'W1 anchor grid: tropical formula exact at every member; '
    f'every certified-recession member ({certified_seen}) is '
    f'tail-quiet; every tail-quiet member ({quiet_seen}) has '
    'Delta D3 = -3K and negative response (gain absorbed)',
    anchor_ok and quiet_seen > 0 and certified_seen > 0,
)
checker.check('W1G anchor grid reaches past the ~2^180 convention', max_bitlen >= 180)

# 4. Tail-loud face (the open validity face), stated loud. ----------
loud_ok = True
for K in (2, 4):
    t = 60
    x0 = (1 << t) * engineered_tailloud_u(t) - 1
    max_bitlen = max(max_bitlen, x0.bit_length())
    xs = window(x0, K)
    dd3 = d3(xs[-1]) - d3(x0)
    xt = x0
    for _ in range(t):
        xt = t_map(xt)
    s3 = d3_tail(xt, t, 40 * (3 * xt.bit_length() + 20))
    loud_ok = (
        loud_ok
        and s3 >= 3 * t
        and dd3 == 2 * K
        and response_sign(x0, xs[-1], dd3) > 0
        and x0.bit_length() >= 181
    )
checker.check(
    'TL engineered tail-loud anchors (3^t u == -1 mod '
    '2^(2t+1), t = 60, x_0 ~ 2^181): S3 >= 3t, '
    'Delta D3 = +2K, response POSITIVE — the open validity '
    'face',
    loud_ok,
)

# 5. Jump families. -------------------------------------------------
jump_ok = True
for K in (2, 4, 8):
    for t, w in JUMP_TW:
        xK = anchor_member(t, w)
        x0 = (1 << K) * xK
        max_bitlen = max(max_bitlen, x0.bit_length())
        xs = window(x0, K)
        jump_ok = jump_ok and xs[-1] == xK
        jump_ok = jump_ok and all(x % 2 == 0 for x in xs[:-1])
        dd3 = d3(xK) - d3(x0)
        jump_ok = jump_ok and dd3 == 2 * K
        jump_ok = jump_ok and v2(xK + 1) - v2(x0 + 1) == t
        jump_ok = jump_ok and response_sign(x0, xK, dd3) < 0
checker.check(
    'JUMP_X1 grid: Delta D3 = +2K exactly at every member '
    'while the v_2(x+1) increment jumps by +t (unbounded); '
    'response -(7/12)K < 0 constant',
    jump_ok,
)

f5_ok = True
for K in (2, 4, 8):
    for s, v in [(3 * K, 1), (40, 3), (170, (1 << 8) + 1)]:
        xK = (1 << K) * ((1 << s) * v - 1)  # x_K == -2^K mod 2^{K+s}
        x0 = (1 << K) * xK
        xs = window(x0, K)
        f5_ok = f5_ok and xs[-1] == xK
        f5_ok = f5_ok and all(x % 2 == 0 for x in xs)
        dd3 = d3(xK) - d3(x0)
        f5_ok = f5_ok and dd3 == 2 * K
        f5_ok = f5_ok and response_sign(x0, xK, dd3) < 0
checker.check(
    'F5 = JUMP_2K (x_0 = 2^{2K}(2^s v - 1)): the scale-tuned '
    'deep-entry coordinate is PREPAID — Delta D3 = +2K, '
    'response -(7/12)K < 0',
    f5_ok,
)


def jump_x_member(t: Any, K: Any, wt_start: Any) -> Any:
    """First odd w~ >= wt_start making z = (2^{t+1} w~ - 1)/3 an odd integer; the K-window x_0 = 2^{K-1} z runs K - 1 even steps then one odd step into x_K = 2^t w~ (deep v_2(x))."""
    for cand in range(wt_start, wt_start + 12):
        if cand % 2 == 0:
            continue
        num = (1 << (t + 1)) * cand - 1
        if num % 3 == 0 and (num // 3) % 2 == 1:
            return (1 << (K - 1)) * (num // 3), (1 << t) * cand, cand
    raise RuntimeError('no w~ found')


jx_ok, jx_members = True, 0
for K in (4, 8):
    for t, wt in [(10, 1), (30, 5), (60, 1), (170, 3)]:
        x0, xK, _ = jump_x_member(t, K, wt)
        jx_members += 1
        xs = window(x0, K)
        jx_ok = jx_ok and xs[-1] == xK
        dd3 = d3(xK) - d3(x0)
        jx_ok = jx_ok and dd3 <= 2 * K
        jx_ok = jx_ok and response_sign(x0, xK, dd3) < 0
checker.check(
    f'JUMP_X grid ({jx_members} members, K in {{4, 8}}): '
    'Delta D3 <= 2K bounded, response < 0 at every member',
    jx_ok and jx_members == 8,
)

# Engineered deep-tail JUMP_X member at K = 2 (positive, loud).
K, t, d = 2, 12, 40
jx_loud = None
for m in range(1, 25):
    wt = (1 << d) * m - 1  # w~ == -1 mod 2^40, odd
    num = (1 << (t + 1)) * wt - 1
    if num % 3 == 0 and (num // 3) % 2 == 1:
        jx_loud = ((1 << (K - 1)) * (num // 3), (1 << t) * wt, wt)
        break
if not (jx_loud is not None):
    raise AssertionError('check failed: jx_loud is not None')
x0, xK, wt = jx_loud
jxl_ok = window(x0, K)[-1] == xK and v2(wt + 1) >= d
dd3 = d3(xK) - d3(x0)
checker.check(
    'JXL engineered deep-tail JUMP_X member (K = 2, t = 12, '
    'w~ == -1 mod 2^40): Delta D3 = +2K with POSITIVE '
    'response — the short-window approach face, recorded '
    'loud with the tail-loud face',
    jxl_ok and dd3 == 2 * K and response_sign(x0, xK, dd3) > 0,
)

desc_ok = True
for K in (2, 4, 8):
    for t, w in [(6, 0), (12, 3), (30, 1), (80, 5), (200, 0)]:
        x0 = (1 << t) * (2 * w + 1)
        xs = window(x0, K)
        dd3 = d3(xs[-1]) - d3(x0)
        desc_ok = desc_ok and dd3 == min(d3(xs[-1]), 2 * K)
        desc_ok = desc_ok and response_sign(x0, xs[-1], dd3) < 0
checker.check(
    'DESC grid (x_0 = 2^t(2w+1)): W0 exact, response < 0 at every member', desc_ok
)

# 6. Grid reach: the corrected figure. ------------------------------
checker.check(
    'GR committed grids top out at max member bitlength 608 '
    '(JUMP_X1 tuple t = 600, K = 8); ~2^180 convention '
    'exceeded',
    max_bitlen == 608,
)


# 7. Non-(r, E)-factoring witness. ----------------------------------
def into1_head(word: Any) -> Any:
    """Backward chain head v_0 for an INTO-1 ORBIT word (e_1, .., e_r): v_r = 1, v_{i-1} = (2^{e_i} v_i - 1)/3, or None."""
    v = 1
    for e in reversed(word):
        num = (1 << e) * v - 1
        if num % 3 != 0:
            return None
        v = num // 3
        if v % 2 == 0:
            return None
    return v


w227, w213 = into1_head((1, 10)), into1_head((7, 4))
checker.check(
    'NF the (r, E) = (2, 11), c = +1 class holds chains '
    'with different head D3: v_0 = 227 word (1, 10) has '
    'D3 = 6; v_0 = 213 word (7, 4) has D3 = 3 — R_A1 does '
    'not factor through (r, E)',
    w227 == 227 and w213 == 213 and d3(227) == 6 and d3(213) == 3,
)


# 8. Mechanical gate restated by content: two-route R_M verdicts. ---
def rm_verdict_threshold(x0: Any, K: Any) -> Any:
    """Route A: Delta R_M > -1/8 by threshold algebra.

    With dv = Delta v_2(x+1): violation iff 8 Delta log2 x > -1 - 5 dv, i.e. x_K^8 2^{1 + 5 dv} > x_0^8 after clearing the shift.
    """
    xK = window(x0, K)[-1]
    dv = v2(xK + 1) - v2(x0 + 1)
    p = -1 - 5 * dv
    lhs, rhs = xK**8, x0**8
    if p < 0:
        lhs <<= -p
    else:
        rhs <<= p
    return 'violates' if lhs > rhs else 'ok'


def rm_verdict_ledger(x0: Any, K: Any) -> Any:
    """Route B, derived independently: compare 8 R_M(x_K) + 1 - 8 R_M(x_0) > 0 through the single integer N = x_K^8 2^(5 v_2(x_K+1) + 1) vs D = x_0^8 2^(5 v_2(x_0+1))."""
    xK = window(x0, K)[-1]
    n = (xK**8) << (5 * v2(xK + 1) + 1)
    d = (x0**8) << (5 * v2(x0 + 1))
    return 'violates' if n > d else 'ok'


battery = []
for K in (2, 4):
    for t, w in [(K + 6, 0), (14, 1), (20, 5)]:
        battery.append((anchor_member(t, w), K))
        battery.append(((1 << K) * anchor_member(t, w), K))
        battery.append(((1 << t) * (2 * w + 1), K))
for x0 in range(3, BATTERY_ODD_STOP, 2):
    battery.append((x0, 2))
    battery.append((x0 + 1, 4))
both = [(rm_verdict_threshold(x0, K), rm_verdict_ledger(x0, K)) for x0, K in battery]
n_viol = sum(1 for a, _ in both if a == 'violates')
checker.check(
    f'MG {len(battery)}-window battery on R_M = log2 x + '
    '(5/8) v_2(x+1), delta = 1/8: the two independently '
    'derived exact verdict routes agree verdict-for-verdict '
    f'(both verdicts realized: {n_viol} violates)',
    len(battery) == 420 and all(a == b for a, b in both) and 0 < n_viol < len(battery),
)

# 9. Class-exit witness pair. ---------------------------------------
K, t = 4, 60
xq = anchor_member(t, 1)
xl = (1 << t) * engineered_tailloud_u(t) - 1
probe_forms = [
    (1, 0),
    (1, 1),
    (1, -1),
    (1, 3),
    (3, 1),
    (1, 1 << K),
    (1, -(1 << K)),
    (5, 7),
]
pair_ok = xq % (1 << t) == (1 << t) - 1 and xl % (1 << t) == (1 << t) - 1
wq, wl = window(xq, K), window(xl, K)
for cu, au in probe_forms:
    dq = v2(cu * wq[-1] + au) - v2(cu * wq[0] + au)
    dl = v2(cu * wl[-1] + au) - v2(cu * wl[0] + au)
    pair_ok = pair_ok and dq == dl
ddq = d3(wq[-1]) - d3(xq)
ddl = d3(wl[-1]) - d3(xl)
pair_ok = pair_ok and ddq == -3 * K and ddl == 2 * K and wq[0] % 2 == wl[0] % 2 == 1
checker.check(
    'CE class-exit pair (K, t) = (4, 60): both anchors '
    '== -1 mod 2^t, all eight probed nu2-coordinate '
    'increments identical (incl. x +- 2^K), same parity '
    'class, yet Delta D3 = -12 vs +8 — no fixed-(K, m, U) '
    'template reproduces both responses',
    pair_ok,
)

sys.exit(checker.finish())
