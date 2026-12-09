#!/usr/bin/env python3
"""Evidence for L323 (the s5 bar verdict).

What this checks
----------------
1. Integer certificates: 3^19 < 2^31 (the V1 stopping-rule decay
   5 - 3 L3 > 2/19), 3^8 < 2^13 (L3 < 13/8, the generic-face
   margin), 3^17 < 2^27 (L3 < 27/17, the deep-face margin), the
   exact window identity 13/8 - 5/136 = 27/17 by integer
   cross-multiplication, and the control basis 3^8 > 2^5
   (L3 > 5/8, what beta_7 = 1/2 would need to fail).
2. Lemma V1: the certified shift-7 evaluator (exact sups, integer
   stopping rule) agrees with a horizon-capped evaluator at the
   certified cap on a mixed battery; the executed falsifier — the
   wrong stopping exponent 2 returns 6 < 7 on x = 133.
3. Lemma TQ7a: the exhaustion closed form
   v_2(x_{t-1} + 7) = 1 + v_2(3^{t-2} m + 1) on a (t, m) sweep
   (depth m-dependent, not bounded); the window-geography sweep
   (+7 read = 1 at every climb slot j <= t - 2, >= 2 exactly at
   j = t - 1, every slot walked); falsifiers: the closed form
   breaks at shift 5 and under a +1 perturbation.
4. TQ7(a), deep face: at (K, t) in {(2,120), (4,120), (8,120),
   (4,300)} the engineered class m == -3^{-(t-2)} mod 2^{v_ex}
   saturates — exhaustion term >= 2K + 3, D3_7(x_K) >= 2K + 3,
   response == 2K exact — with members to ~2^499; the generic lift
   m + 2 responds 0 (the 2-adic class, not size, carries it).
5. TQ7(b), generic face: the committed anchor grid (t in
   {31, 61, 121, 181, 241} x w in {0, 1, 2, 5, 17, 2^40 + 3},
   K = t//2, 30 members to ~2^281) and the deep grid (K in
   {2, 4, 8}, t to 600, members to ~2^600): D3_7 = 3 at both
   endpoints, response == 0 exact as certified sups; an
   independent same-(t, K) = (120, 4) contrast (generic w = 5
   responds 0, engineered class responds 2K).
6. TQ7(c), the class-exit pair at (K, t) = (4, 300): the generic
   member m = 3 and the least tail-quiet lift of the deep class
   (lift index 0) — identical reads on every probed fixed linear
   nu_2-form at both window endpoints (including the pointwise +7
   read), identical shift-1 responses -3K, +7 responses 0 vs 2K,
   both members == -1 mod 2^t.
7. Lemma JP: v_2(z + 7) == 2 on every realizable JUMP_X pre-image
   probed (spectrum exactly {2}; the refuted draft pin 1 never
   occurs); the shift-5 control pins {1}; the JUMP_X window
   identity D3_7(x_0) = max(0, 8 - 2K, D3_7(x_K) - 2K) and the
   JUMP_X1 identity D3_7(x_0) = max(0, D3_7(x_K) - 2K), exact.
8. Lemma AB: end-to-end response signs at beta_7 = 5/272 on a deep
   and a generic member at (t, K) = (60, 4): both NEGATIVE by
   exponent-816 integer power comparison, double-routed through an
   independent exact-rational evaluation; the control beta_7 = 1/2
   flips the deep-face sign POSITIVE (the window boundary is
   load-bearing).
9. The kill-only budget: on anchor-climb windows across a depth
   sweep the +7 reads are pinned = 1 and |Delta D3_7| <= 2K, so at
   beta_7 = 5/272 the s5 window ledger sits within (5/136) K of
   the first germ's.

Exact integer arithmetic only; every verdict is an integer (or
exact-rational) comparison. Deterministic. Exit 0 iff all checks
pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full; full extends
the TQ7a sweep, the deep grid to t = 600, and the battery sizes).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- maps


def v2(n: Any) -> Any:
    """Compute v2."""
    return (n & -n).bit_length() - 1


def T(x: Any) -> Any:
    """Compute T."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def window(x0: Any, K: Any) -> Any:
    """Compute window."""
    xs = [x0]
    for _ in range(K):
        xs.append(T(xs[-1]))
    return xs


def anchor_member(t: Any, w: Any) -> Any:
    """Compute anchor member."""
    return (1 << t) * (2 * w + 1) - 1


def climb(x0: Any, K: Any) -> Any:
    """x_K along the parity word 1^K (asserts the word)."""
    xs = window(x0, K)
    if not (all(x % 2 for x in xs[:-1])):
        raise AssertionError('word must be 1^K')
    return xs[-1]


# ------------------------------- certified shift-s order evaluators


def d3s(x: Any, s: Any, exp: Any = 3) -> Any:
    """D3_s(x) = max_{k>=0}(3 v_2(T^k x + s) - 2k), exact sup.

    Stopping rule (Lemma V1 at s = 7; the s = 1 instance is the
    lane's committed evaluator): every future term sits under the
    ceiling 3 log2(cur + s) - 2k, which decreases every step (even
    steps by >= 2 via (y + 2s)/2 <= y + s for y >= 0; odd steps by
    >= 5 - 3 L3 > 2/19 via 3^19 < 2^31, using
    (3y + 1)/2 + s <= 3(y + s)/2 for s >= 1), so once
    2^(best + 2k) >= (cur + s)^exp with exp = 3 no later term can
    win.  exp != 3 exists ONLY for the V1 falsifier control.
    Raises on cap exhaustion (never returns a cap artifact).
    """
    cap = 40 * (3 * x.bit_length() + 40)
    cur, k = x, 0
    best = 3 * v2(cur + s) - 2 * k
    for _ in range(cap):
        e = best + 2 * k
        if e >= 0 and (1 << e) >= (cur + s) ** exp:
            return best
        cur = T(cur)
        k += 1
        best = max(best, 3 * v2(cur + s) - 2 * k)
    raise RuntimeError(f'd3s cap exhausted (x ~ 2^{x.bit_length():d}, s = {s:d})')


def d37(x: Any, exp: Any = 3) -> Any:
    """Compute d37."""
    return d3s(x, 7, exp=exp)


def d3(x: Any) -> Any:
    """Compute d3."""
    return d3s(x, 1)


def d37_capped(x: Any, horizon: Any) -> Any:
    """Horizon-capped evaluator (no stopping rule) — the V1 agreement control only."""
    best = 3 * v2(x + 7)
    cur = x
    for k in range(1, horizon + 1):
        cur = T(cur)
        best = max(best, 3 * v2(cur + 7) - 2 * k)
    return best


def deep_face_m(t: Any, v_ex: Any) -> Any:
    """The odd unit residue m == -3^{-(t-2)} mod 2^{v_ex}: forces v_2(3^{t-2} m + 1) >= v_ex, i.e.

    exhaustion read >= v_ex + 1.
    """
    mod = 1 << v_ex
    m = (-pow(3, -(t - 2), mod)) % mod
    if not (m % 2 == 1):
        raise AssertionError('unit residue is odd')
    return m


def v_ex_of(t: Any) -> Any:
    """Compute v ex of."""
    return -((-(2 * t - 2)) // 3)  # ceil((2t - 2)/3)


def jump_x_member(t: Any, K: Any, wt: Any) -> Any:
    """JUMP_X member: z = (2^{t+1} w~ - 1)/3 odd; returns (x_0 = 2^{K-1} z, x_K = 2^t w~, w~ used); scans up from wt for a realizable odd w~."""
    for cand in range(wt, wt + 12):
        if cand % 2 == 0:
            continue
        num = (1 << (t + 1)) * cand - 1
        if num % 3 == 0 and (num // 3) % 2 == 1:
            z = num // 3
            return (1 << (K - 1)) * z, (1 << t) * cand, cand
    raise RuntimeError('no realizable w~ found')


# ------------------------------------------ exact response signs


def s5_sign_816(x0: Any, xK: Any, dd3: Any, dd37: Any) -> Any:
    """Sign of 816 Delta log2 x + 170 Delta D3 + 15 Delta D3_7, i.e.

    the s5 response at beta_7 = 5/272 at the common denominator 816 (170 = (5/24) 816, 15 = (5/272) 816): one integer power comparison.
    """
    g = 170 * dd3 + 15 * dd37
    lhs, rhs = xK**816, x0**816
    if g >= 0:
        lhs <<= g
    else:
        rhs <<= -g
    return (lhs > rhs) - (lhs < rhs)


def s5_sign_fraction(x0: Any, xK: Any, dd3: Any, dd37: Any) -> Any:
    """The same sign through an independent exact-rational route: (xK/x0)^816 * 2^(170 dd3 + 15 dd37) compared with 1."""
    q = Fraction(xK, x0) ** 816 * Fraction(2) ** (170 * dd3 + 15 * dd37)
    return (q > 1) - (q < 1)


def s5_sign_half(x0: Any, xK: Any, dd3: Any, dd37: Any) -> Any:
    """Sign of the s5 response at beta_7 = 1/2, denominator 24: 24 Delta log2 x + 5 Delta D3 + 12 Delta D3_7."""
    g = 5 * dd3 + 12 * dd37
    lhs, rhs = xK**24, x0**24
    if g >= 0:
        lhs <<= g
    else:
        rhs <<= -g
    return (lhs > rhs) - (lhs < rhs)


# ------------------------------------------------------------- legs


def leg_certificates(c: Any) -> None:
    """Compute leg certificates."""
    c.check(
        'certs: 3^19 < 2^31 (V1 odd-step ceiling decay 5 - 3 L3 > 2/19)', 3**19 < 2**31
    )
    c.check('certs: 3^8 < 2^13 (L3 < 13/8, generic-face margin)', 3**8 < 2**13)
    c.check('certs: 3^17 < 2^27 (L3 < 27/17, deep-face margin)', 3**17 < 2**27)
    c.check(
        'certs: 13/8 - 5/136 == 27/17 EXACT (13*136 - 8*5 == '
        '1728, 1728*17 == 27*1088) and 2*(5/272) == 5/136',
        13 * 136 - 8 * 5 == 1728 and 1728 * 17 == 27 * 1088 and 2 * 5 * 136 == 5 * 272,
    )
    c.check(
        'certs: 3^8 > 2^5 (L3 > 5/8: the beta_7 = 1/2 control must fail)', 3**8 > 2**5
    )


def leg_v1(c: Any, quick: bool) -> None:
    """Compute leg v1."""
    battery = [anchor_member(20, 5), anchor_member(60, 1), 27, 41, 703, (1 << 25) * 11]
    if not quick:
        battery += [anchor_member(120, 7), (1 << 40) * 9 - 1]
    ok = all(d37(x) == d37_capped(x, 40 * (3 * x.bit_length() + 40)) for x in battery)
    c.check(
        f'V1: certified d3s(., 7) == horizon-capped evaluator at the certified cap on a {len(battery):d}-member battery (anchors, small odds, deep-v2 evens): the rule never truncates a winning term',
        ok,
    )
    c.check(
        'V1 falsifier executed: the WRONG stopping exponent 2 '
        'returns 6 < 7 on x = 133 (the exponent is '
        'load-bearing)',
        d37(133, exp=2) == 6 and d37(133) == 7,
    )


def leg_tq7a(c: Any, quick: bool) -> None:
    """Compute leg tq7a."""
    tmax = 24 if quick else 44
    ms = (1, 3, 5, 7, 9, 11, 101, 1001, (1 << 30) + 1, (1 << 60) + 3)
    ok, depth = True, 0
    for t in range(3, tmax):
        for m in ms:
            lhs = v2(2 * 3 ** (t - 1) * m - 1 + 7)
            rhs = 1 + v2(3 ** (t - 2) * m + 1)
            ok = ok and lhs == rhs
            depth = max(depth, lhs)
    c.check(
        f'TQ7a closed form exact on the (t, m) sweep t = 3..{tmax - 1:d} x {len(ms):d} m-values (max depth seen {depth:d}: m-dependent, not bounded)',
        ok and depth >= 4,
    )
    ok = True
    for t in (5, 9, 14) if quick else (5, 9, 14, 23):
        for m in (1, 3, 5, 101, (1 << 20) + 9):
            x = (1 << t) * m - 1
            for j in range(t):
                read = v2(x + 7)
                ok = ok and (read == 1 if j <= t - 2 else read >= 2)
                x = T(x)
    c.check(
        'TQ7a window geography: +7 read = 1 at every climb slot '
        'j <= t - 2 and >= 2 exactly at the exhaustion slot '
        'j = t - 1, every slot walked',
        ok,
    )
    bad5 = any(
        v2(2 * 3 ** (t - 1) * m - 1 + 5) != 1 + v2(3 ** (t - 2) * m + 1)
        for t in range(3, 24)
        for m in (1, 3, 5, 101)
    )
    bad_pert = any(
        v2(2 * 3 ** (t - 1) * m - 1 + 7) != 2 + v2(3 ** (t - 2) * m + 1)
        for t in range(3, 24)
        for m in (1, 3, 5, 101)
    )
    c.check(
        'TQ7a falsifiers executed: the closed form breaks at '
        'shift 5 and under a +1 perturbation (shift-7-specific '
        'and tight)',
        bad5 and bad_pert,
    )


def leg_deep_face(c: Any, quick: bool) -> None:
    """Compute leg deep face."""
    biggest = 0
    for K, t in [(2, 120), (4, 120), (8, 120), (4, 300)]:
        v_ex = v_ex_of(t)
        m = deep_face_m(t, v_ex)
        x0 = (1 << t) * m - 1
        biggest = max(biggest, x0.bit_length())
        xK = climb(x0, K)
        if not (xK == (1 << (t - K)) * 3**K * m - 1):
            raise AssertionError('check failed: xK == (1 << (t - K)) * 3 ** K * m - 1')
        v_act = 1 + v2(3 ** (t - 2) * m + 1)
        term = 3 * v_act - 2 * (t - 1 - K)
        d0, dK = d37(x0), d37(xK)
        c.check(
            f'TQ7(a) (K, t) = ({K:d}, {t:d}): engineered class (v_ex = {v_ex:d}) saturates: exhaustion term {term:d} >= 2K + 3 = {2 * K + 3:d}, D3_7(x_K) = {dK:d} >= 2K + 3, response == 2K = {2 * K:d} EXACT (member ~2^{x0.bit_length():d})',
            v_act >= v_ex + 1
            and term >= 2 * K + 3
            and dK >= 2 * K + 3
            and d0 == max(3, dK - 2 * K)
            and dK - d0 == 2 * K,
        )
    c.check(
        f'TQ7(a) grid reaches members ~2^499 (max bit length {biggest:d} >= 180)',
        biggest >= 180,
    )
    K, t = 4, 120
    m_g = deep_face_m(t, v_ex_of(t)) + 2
    x0 = (1 << t) * m_g - 1
    xK = climb(x0, K)
    c.check(
        f'TQ7(a) falsifier executed: the generic lift m + 2 (one step off the engineered class) reads exhaustion depth {1 + v2(3 ** (t - 2) * m_g + 1):d} <= 3 and responds 0 -- the 2-adic class, not size, carries the response',
        1 + v2(3 ** (t - 2) * m_g + 1) <= 3 and d37(xK) - d37(x0) == 0,
    )


def leg_generic_face(c: Any, quick: bool) -> None:
    """Compute leg generic face."""
    grid_t = [31, 61, 121, 181, 241]
    grid_w = [0, 1, 2, 5, 17, (1 << 40) + 3]
    n, big, ok = 0, 0, True
    for t in grid_t:
        for w in grid_w:
            x0 = anchor_member(t, w)
            xK = climb(x0, t // 2)
            big = max(big, x0.bit_length())
            d0, dK = d37(x0), d37(xK)
            ok = ok and dK == 3 and d0 == 3
            n += 1
    c.check(
        f'TQ7(b) the committed anchor grid (t in {{31..241}} x 6 odd parts, K = t//2, all {n:d} members to ~2^{big:d}): D3_7 == 3 at both endpoints, response == 0 EXACT as certified sups',
        ok and n == 30 and big >= 281,
    )
    tmax = 300 if quick else 600
    n, big, ok = 0, 0, True
    for K in (2, 4, 8):
        for t, w in [
            (K + 6, 0),
            (20, 0),
            (20, 5),
            (60, 1),
            (60, (1 << 170) // 2),
            (240, 0),
            (240, 5),
            (min(560, tmax), 2),
            (tmax, 0),
        ]:
            if t < K + 6:
                continue
            x0 = anchor_member(t, w)
            xK = climb(x0, K)
            big = max(big, x0.bit_length())
            ok = ok and d37(xK) == 3 and d37(x0) == 3
            n += 1
    c.check(
        f'TQ7(b) the deep grid (K in {{2, 4, 8}}, {n:d} members to ~2^{big:d}): response == 0 EXACT as certified sups',
        ok and n >= 25 and big >= tmax,
    )
    K, t = 4, 120
    xg0 = anchor_member(t, 5)
    xl0 = (1 << t) * deep_face_m(t, v_ex_of(t)) - 1
    rg = d37(climb(xg0, K)) - d37(xg0)
    rl = d37(climb(xl0, K)) - d37(xl0)
    c.check(
        f'TQ7(b) same-(t, K) = (120, 4) contrast: generic w = 5 responds {rg:d} == 0, engineered class responds {rl:d} == 2K',
        rg == 0 and rl == 2 * K,
    )


def leg_class_exit(c: Any) -> None:
    """Compute leg class exit."""
    K, t = 4, 300
    v_ex = v_ex_of(t)  # ceil(598/3) = 200
    xq0 = (1 << t) * 3 - 1  # generic m = 3
    xqK = climb(xq0, K)
    m_l, xl0, xlK, j_found = None, None, None, None
    for j in range(64):
        cand = deep_face_m(t, v_ex) + (j << v_ex)
        x0 = (1 << t) * cand - 1
        xK = climb(x0, K)
        if d3(xK) - d3(x0) == -3 * K:
            m_l, xl0, xlK, j_found = cand, x0, xK, j
            break
    c.check(
        'TQ7(c) v_ex == 200 at t = 300 and a shift-1 tail-quiet '
        f'deep lift exists (lift index j = {j_found}: the engineered +7 '
        'class leaves the shift-1 tail free)',
        v_ex == 200 and m_l is not None and j_found == 0,
    )
    if m_l is None:
        return
    dq1, dl1 = d3(xqK) - d3(xq0), d3(xlK) - d3(xl0)
    dq7, dl7 = d37(xqK) - d37(xq0), d37(xlK) - d37(xl0)
    c.check(
        f'TQ7(c) shift-1 responses IDENTICAL: Delta D3 = {dq1:d} == {dl1:d} == -3K (both tail-quiet: the first-germ arithmetic is face-blind)',
        dq1 == dl1 == -3 * K,
    )
    c.check(
        f'TQ7(c) +7 responses SPLIT: Delta D3_7 = {dq7:d} vs {dl7:d} (0 vs 2K EXACT at the same (t, K))',
        dq7 == 0 and dl7 == 2 * K,
    )
    probe_forms = [
        (1, 0),
        (1, 1),
        (1, -1),
        (1, 3),
        (3, 1),
        (1, 1 << K),
        (1, -(1 << K)),
        (5, 7),
        (1, 7),
        (3, 7),
        (1, 5),
    ]
    wq, wl = window(xq0, K), window(xl0, K)
    ok = True
    for cu, au in probe_forms:
        for j in (0, K):
            vq = cu * wq[j] + au
            vl = cu * wl[j] + au
            rq = v2(vq) if vq else -1
            rl = v2(vl) if vl else -1
            ok = ok and rq == rl
    c.check(
        f'TQ7(c) every probed fixed nu_2-atom ({len(probe_forms):d} forms x both window endpoints) agrees across the pair -- INCLUDING the pointwise +7 read: the split lives in the ORDER atom D3_7, not in any fixed linear form',
        ok,
    )
    c.check(
        'TQ7(c) class exit: both members == -1 mod 2^t, '
        'identical probed data, identical shift-1 response, +7 '
        'responses split -- no fixed finite atom menu reproduces '
        'both s5 responses',
        xq0 % (1 << t) == (1 << t) - 1
        and xl0 % (1 << t) == (1 << t) - 1
        and dq7 != dl7,
    )


def leg_jump_pins(c: Any, quick: bool) -> None:
    """Compute leg jump pins."""
    ts = (10, 11, 30, 60) if quick else (10, 11, 30, 60, 170, 241)
    ok, n, spectrum = True, 0, set()
    for t in ts:
        for wt in (1, 3, 5, 7, 21, 1001, (1 << 20) + 5):
            try:
                x0, xK, w_used = jump_x_member(t, 4, wt)
            except RuntimeError:
                continue
            z = window(x0, 4)[-2]
            if not (T(z) == xK and z % 2):
                raise AssertionError('check failed: T(z) == xK and z % 2')
            spectrum.add(v2(z + 7))
            ok = ok and v2(z + 7) == 2 and v2((1 << (t - 1)) * w_used + 5) == 0
            n += 1
    c.check(
        f'JP(a) v_2(z + 7) == 2 on all {n:d} realizable JUMP_X pre-images probed (spectrum {sorted(spectrum)} == {{2}}); the inner factor 2^(t-1) w~ + 5 is odd at every member: the pin is symbolic for t >= 2',
        ok and spectrum == {2},
    )
    c.check(
        'JP(a) the refuted draft pin v_2(z + 7) = 1 fails on '
        'EVERY member (spectrum never contains 1)',
        1 not in spectrum,
    )
    ok5 = True
    for t in (10, 30, 60):
        for wt in (1, 5, 21):
            try:
                x0, xK, _w = jump_x_member(t, 4, wt)
            except RuntimeError:
                continue
            ok5 = ok5 and v2(window(x0, 4)[-2] + 5) == 1
    c.check(
        'JP(a) shift-5 control: v_2(z + 5) == 1 identically '
        '(pin {1} vs the +7 pin {2}: shift-specific, not an '
        'artifact)',
        ok5,
    )
    okf = True
    for t, K, wt in [(30, 4, 1), (60, 8, 3), (170, 4, 5)]:
        x0, xK, _w = jump_x_member(t, K, wt)
        okf = okf and d37(x0) == max(0, 8 - 2 * K, d37(xK) - 2 * K)
    c.check(
        'JP(b) JUMP_X window identity D3_7(x_0) == max(0, '
        '8 - 2K, D3_7(x_K) - 2K) exact on the probe grid',
        okf,
    )
    ok1 = True
    for t, w, K in [(20, 5, 4), (60, 1, 8)]:
        xK = anchor_member(t, w)
        x0 = (1 << K) * xK
        ok1 = ok1 and d37(x0) == max(0, d37(xK) - 2 * K)
    c.check(
        'JP(b) JUMP_X1 identity D3_7(x_0) == max(0, D3_7(x_K) '
        '- 2K) exact (all-even approach reads 0)',
        ok1,
    )


def leg_absorption(c: Any) -> None:
    """Compute leg absorption."""
    K, t = 4, 60
    xl0 = (1 << t) * deep_face_m(t, v_ex_of(t)) - 1
    xlK = climb(xl0, K)
    xq0 = anchor_member(t, 1)
    xqK = climb(xq0, K)
    pairs = [('deep', xl0, xlK), ('generic', xq0, xqK)]
    vals = {}
    ok_neg, ok_route = True, True
    for tag, x0, xK in pairs:
        dd3, dd37 = d3(xK) - d3(x0), d37(xK) - d37(x0)
        s_int = s5_sign_816(x0, xK, dd3, dd37)
        s_frac = s5_sign_fraction(x0, xK, dd3, dd37)
        vals[tag] = (dd3, dd37, s_int)
        ok_neg = ok_neg and s_int < 0
        ok_route = ok_route and s_int == s_frac
    c.check(
        'AB end-to-end signs at beta_7 = 5/272, (t, K) = (60, 4): deep member (Delta D3 = {:d}, Delta D3_7 = {:d}) and generic member (Delta D3 = {:d}, Delta D3_7 = {:d}) both NEGATIVE at exponent 816'.format(
            vals['deep'][0], vals['deep'][1], vals['generic'][0], vals['generic'][1]
        ),
        ok_neg,
    )
    c.check(
        'AB double route: the integer-shift comparison and the '
        'exact-rational route agree on both members',
        ok_route,
    )
    dd3, dd37 = (d3(xlK) - d3(xl0)), (d37(xlK) - d37(xl0))
    c.check(
        'AB falsifier executed: beta_7 = 1/2 flips the deep '
        'member POSITIVE (needs L3 < 5/8; 3^8 > 2^5 kills it)',
        s5_sign_half(xl0, xlK, dd3, dd37) > 0,
    )


def leg_kill_only_budget(c: Any, quick: bool) -> None:
    """Compute leg kill only budget."""
    ok = True
    for t in (12, 20, 31) if quick else (12, 20, 31, 45, 60):
        for K in (4, 8):
            x0 = anchor_member(t, 1)
            xs = window(x0, K)
            ok = ok and all(v2(x + 7) == 1 for x in xs)
            ok = ok and abs(d37(xs[-1]) - d37(x0)) <= 2 * K
    c.check(
        'kill-only budget: on anchor-climb windows (depth sweep '
        'x K in {4, 8}) the +7 reads are pinned = 1 and '
        '|Delta D3_7| <= 2K: at beta_7 = 5/272 the s5 window '
        "ledger sits within (5/136) K of the first germ's",
        ok,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    quick = args.quick
    c = Checker()
    leg_certificates(c)
    leg_v1(c, quick)
    leg_tq7a(c, quick)
    leg_deep_face(c, quick)
    leg_generic_face(c, quick)
    leg_class_exit(c)
    leg_jump_pins(c, quick)
    leg_absorption(c)
    leg_kill_only_budget(c, quick)
    return c.finish()


if __name__ == '__main__':
    sys.exit(main())
