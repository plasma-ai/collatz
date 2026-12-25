#!/usr/bin/env python3
"""Checks for L15006 (constant windows on the slope-one free ramp).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x, and
alpha = log2 3. The run lengths r_0, r_1, ... of a positive integer x write
its parity word as 1^(r_0) 0 1^(r_1) 0 ..., with r_l >= 0, and x_s is the
state at the start of run s. The ladder has r_(s+i) = d + kappa i. Every
quantity that the claim states exactly is checked exactly: integers and
fractions.Fraction, and quantities of the form p + q alpha are compared at
both ends of a rational enclosure of alpha.

Checks:

1. The enclosure 1.5849625007 < alpha < 1.5849625008, from rational bounds
   on ln 2 and ln 3, and 3^5 < 2^8, which gives 4 - 5 alpha/2 > 0.
2. The closed form. For d = 3..30, kappa = 1..4, n = 1..30 (smaller with
   --quick), the value V - H_up - 1 of L12060 at m = 0, as an exact pair
   (constant, coefficient of alpha), equals
   (n+1)[(2 - alpha) d + kappa (1 - (alpha - 3/2) n) + 1] - 1. On the same
   grid, J = 2n + 2 satisfies J + J d + kappa J (J-1)/2 - V
   = 1 + kappa n (n+1)/2 > 0, and the least J that satisfies the window
   condition is at least n + 2.
3. The shortened ladder (clause (2)), at d = 3..8, kappa = 1..3,
   n = 1..5 (fewer triples with --quick). For J the least admissible window and for
   J = 2n + 2, a start X is built that follows the ladder for J runs and
   then random runs, both the least such X and larger members of its class.
   For each X: the integers beta_k have v2 = C(n-k) and
   v3 = k (d + kappa (k+1)) and sum |beta_k| <= 2^n 3^(n A0); the number
   N = 3^d (B (X+1) + A) is a nonzero integer with v2(N) = V exactly and
   |N| <= 2^n 3^(d + n A0) (X + 2); and 2^(V-n-1) <= 3^(d + n A0) (X+1),
   which is the conclusion log2(X+1) >= V - H_up - 1.
4. The control. With J = n + 2, below the window condition, the same
   construction gives v2(N) != V in at least one case: the condition is
   used.
5. The free ramp (clauses (1) and (3)). For D = 0..6 and s = 1..5 with
   D + s >= 3 (fewer with --quick), every choice of eps_0..eps_(s-1) and
   both constants on {s, ..., 3s+1}: the least positive follower x of
   a_0..a_(3s+1), checked by iteration, satisfies the transport
   (x_s + 1) 2^S <= 3^S (x + 1) with S = a_0 + ... + a_(s-1), the ladder
   bound at x_s, and the explicit quadratic of clause (3) in the exact form
   (x+1)^2 3^(-2 P1) >= 2^(2 P0). The quadratic is also checked as a pair
   identity against the ladder bound at d = D + s minus
   (alpha - 1) s (2D + s + 1)/2. The sign of the quadratic: positive for
   every s >= 1 when D <= 18, not positive at some s for D = 19..200, and
   not positive exactly at s = 13..19, 10..27, 3..394 for D = 19, 20, 100.
6. The constants of clause (4): Q(c) = (alpha - 3/2) c^2 - (2 - alpha) c
   + (alpha - 1)/2 changes sign on (0.854013, 0.854014) for every alpha in
   the enclosure and is decreasing there, so c* lies in that interval;
   (1 + c)(1 + 3c) at its ends lies in (2.5698^2, 2.5699^2); 4 - 5 alpha/2
   lies in (0.03759, 0.03760); and the quadratic G of L3438 equals -4 Q as
   a polynomial with coefficients in Z[alpha].
7. The leading order of clause (4): with n = c s and J = (R - 1) s, the
   s^2 coefficients of the margin and of the window condition are -Q(c)
   and (R^2 - 1)/2 against ((1 + c)(1 + 3c) - 1)/2, read off by exact
   second differences in s at rational sample values of c, R, D and the
   constant bit. As an illustration at
   R = 2.6, c = 0.86 and D = 0..5: for every s from 200 to 3000 (to 600
   with --quick), n = ceil(c s) and J = floor(R s) - s + 1 meet the window
   condition for both constants and give a positive margin. As a control at
   R = 2.55 < R_0, D = 0, zero bits before the window and s = 4000, 8000:
   no n from 1 to 3s meets both.

Not checked: the 2-adic identity and the rearrangement in the proof, which
are algebra on the proof page; the deduction of clause (4) from the
inequalities as s tends to infinity, and the count of changes in clause
(5). No instance of clause (4) can be tested: no positive integer is known
to follow a free ramp, and a finite prefix is followed by many integers.
The tests of check 5 are weak, since a least follower of a word of length L
is close to 2^L; check 3 tests the core of the proof, the exact valuation.

Run from the repository root:
    uv run --no-sync python \
        wiki/theory/g1_tower/L15006_free_ramp_constant_windows/evidence/main.py
Runtime: a few seconds; --quick is faster.
"""

from __future__ import annotations

import math
import random
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

THIRD_TWO = F(2, 3)


def log_bounds(x: F) -> tuple[F, F]:
    """Bound ln x for x >= 1 by a positive series and a geometric tail."""
    y = (x - 1) / (x + 1)
    partial = 2 * sum((y**k / k for k in range(1, 121, 2)), F(0))
    return partial, partial + 2 * y**121 / (121 * (1 - y * y))


LN2 = log_bounds(F(2))
LN3 = log_bounds(F(3))
A_LO = F('1.5849625007')
A_HI = F('1.5849625008')


def pair_min(p: F, q: F) -> F:
    """Return the least value of p + q alpha over the enclosure of alpha."""
    return min(p + q * A_LO, p + q * A_HI)


def v2(x: int) -> int:
    """Return the exponent of 2 in a nonzero integer."""
    return (x & -x).bit_length() - 1


def v3(x: int) -> int:
    """Return the exponent of 3 in a nonzero integer."""
    e = 0
    while x % 3 == 0:
        x //= 3
        e += 1
    return e


def window_v(d: int, kappa: int, n: int) -> int:
    """Return V of L12060 at m = 0."""
    return (
        (d + kappa * (n + 1) + 1) * n
        + (n + 1)
        + (n + 2) * d
        + kappa * (n + 1) * (n + 2) // 2
    )


def window_ok(j: int, d: int, kappa: int, n: int) -> bool:
    """Return whether J runs of the ladder meet the window condition."""
    return j + j * d + kappa * j * (j - 1) // 2 > window_v(d, kappa, n)


def least_window(d: int, kappa: int, n: int) -> int:
    """Return the least J >= 1 that meets the window condition."""
    j = 1
    while not window_ok(j, d, kappa, n):
        j += 1
    return j


def bound_pair(d: int, kappa: int, n: int) -> tuple[F, F]:
    """Return the closed form of the ladder bound as (constant, alpha part)."""
    const = (n + 1) * (2 * d + kappa * (1 + F(3, 2) * n) + 1) - 1
    alpha = -(n + 1) * (d + kappa * n)
    return F(const), F(alpha)


def follower(runs: list[int]) -> tuple[int, int]:
    """Return the least positive x with the given first runs, and 2^L."""
    word = []
    for r in runs:
        word += [1] * r + [0]
    c, y, odd = 0, 0, 0
    for t, letter in enumerate(word):
        if y % 2 != letter:
            c += 1 << t
            y += 3**odd
        if letter:
            y, odd = (3 * y + 1) // 2, odd + 1
        else:
            y //= 2
    modulus = 1 << len(word)
    return (c if c > 0 else modulus), modulus


def runs_of(x: int, count: int) -> tuple[list[int], list[int]]:
    """Return the first run lengths of x and the states at the run starts."""
    runs, starts = [], []
    while len(runs) < count:
        starts.append(x)
        r = 0
        while x % 2 == 1:
            x = (3 * x + 1) // 2
            r += 1
        runs.append(r)
        x //= 2
    return runs, starts


def betas(d: int, kappa: int, n: int) -> list[F]:
    """Return beta_0..beta_n of the construction at m = 0."""
    q = THIRD_TWO**kappa
    poly = [F(1)]
    for j in range(1, n + 1):
        root = -(q ** (-j))
        new = [F(0)] * (len(poly) + 1)
        for i, coef in enumerate(poly):
            new[i] += coef
            new[i + 1] += coef * root
        poly = new
    z = 2 * THIRD_TWO ** (d + kappa)
    cc = d + kappa * (n + 1) + 1
    return [
        2 ** (cc * n) * poly[k] * z ** (-k) * q ** (-(k * (k - 1) // 2))
        for k in range(n + 1)
    ]


def lemma_case(
    x: int, d: int, kappa: int, n: int, beta: list[F]
) -> tuple[bool, bool, str]:
    """Return (valuation exact, other checks hold, detail) for one start."""
    a0 = d + kappa * (n + 1)
    big = 2**n * 3 ** (d + n * a0)
    runs, _ = runs_of(x, n + 1)
    total, partial, sigma = F(0), [], 0
    for ell in range(n + 1):
        sigma += runs[ell]
        total += F(2 ** (ell + sigma), 3**sigma)
        partial.append(total)
    b_sum = sum(beta)
    a_sum = sum(beta[k] * partial[k] for k in range(n + 1))
    value = 3**d * (b_sum * (x + 1) + a_sum)
    if value.denominator != 1 or value == 0:
        return False, False, 'N not a nonzero integer'
    num = value.numerator
    vv = window_v(d, kappa, n)
    exact = v2(num) == vv
    size = abs(num) <= big * (x + 2)
    floor = 2 ** (vv - n - 1) <= 3 ** (d + n * a0) * (x + 1)
    return exact, size and floor, f'v2={v2(num)} V={vv}'


def check_constants(checker: Checker) -> None:
    """Check the enclosure of alpha and the constants of clause (4)."""
    lo, hi = LN3[0] / LN2[1], LN3[1] / LN2[0]
    checker.check('alpha enclosure', lo > A_LO and hi < A_HI)
    checker.check('3^5 < 2^8, so 4 - 5 alpha/2 > 0', 3**5 < 2**8)
    lo_k, hi_k = 4 - F(5, 2) * A_HI, 4 - F(5, 2) * A_LO
    checker.check(
        '4 - 5 alpha/2 in (0.03759, 0.03760)',
        F('0.03759') < lo_k and hi_k < F('0.03760'),
    )

    def q_pair(c: F) -> tuple[F, F]:
        return -F(3, 2) * c * c - 2 * c - F(1, 2), c * c + c + F(1, 2)

    c_lo, c_hi = F('0.854013'), F('0.854014')
    p, q = q_pair(c_lo)
    checker.check('Q(0.854013) > 0', pair_min(p, q) > 0)
    p, q = q_pair(c_hi)
    checker.check('Q(0.854014) < 0', pair_min(-p, -q) > 0)
    # Q'(c) = 2 (alpha - 3/2) c - (2 - alpha) < 0 on [0, c_hi]
    checker.check(
        'Q decreasing on [0, 0.854014]',
        pair_min(-(-3 * c_hi - 2), -(2 * c_hi + 1)) > 0,
    )
    checker.check(
        'R_0^2 in (2.5698^2, 2.5699^2)',
        F('2.5698') ** 2 < (1 + c_lo) * (1 + 3 * c_lo)
        and (1 + c_hi) * (1 + 3 * c_hi) < F('2.5699') ** 2,
    )
    # G(v) = 2 - 2a + (8 - 4a) v + (6 - 4a) v^2 against -4 Q(v), by the
    # coefficients of 1, v, v^2 in Z[alpha] written as (constant, alpha)
    g = [(2, -2), (8, -4), (6, -4)]
    neg4q = [(-4 * F(-1, 2), -4 * F(1, 2)), (-4 * -2, -4 * 1), (-4 * F(-3, 2), -4)]
    checker.check('G of L3438 equals -4 Q', g == neg4q)


def check_closed_form(checker: Checker, quick: bool) -> None:
    """Check the closed form and the window identities on a grid."""
    top = 12 if quick else 30
    bad, cases = [], 0
    for d, kappa, n in product(range(3, top + 1), range(1, 5), range(1, top + 1)):
        cases += 1
        a0 = d + kappa * (n + 1)
        sigma0 = d
        vv = window_v(d, kappa, n)
        # L12060 at m = 0: V - H_up - 1 with H_up = alpha (sigma_m + n A0) + n
        l12060 = (F(vv - n - 1), F(-(sigma0 + n * a0)))
        if l12060 != bound_pair(d, kappa, n):
            bad.append(('closed form', d, kappa, n))
        j = 2 * n + 2
        if j + j * d + kappa * j * (j - 1) // 2 - vv != 1 + kappa * n * (n + 1) // 2:
            bad.append(('J = 2n+2', d, kappa, n))
        if least_window(d, kappa, n) < n + 2:
            bad.append(('least J', d, kappa, n))
    checker.check(
        f'closed form, J = 2n + 2 and least J >= n + 2 on {cases} cells',
        not bad,
        str(bad[:3]),
    )


def check_lemma(checker: Checker, quick: bool) -> None:
    """Check the exact valuation of the shortened ladder and the control."""
    rng = random.Random(99008)
    d_top, k_top, n_top = (5, 2, 5) if quick else (8, 3, 5)
    conts = 1 if quick else 2
    lifts = 1 if quick else 2
    beta_bad, bad, control_miss, cases, controls = [], [], 0, 0, 0
    shortened = 0
    for d, kappa, n in product(
        range(3, d_top + 1), range(1, k_top + 1), range(1, n_top + 1)
    ):
        beta = betas(d, kappa, n)
        cc = d + kappa * (n + 1) + 1
        a0 = cc - 1
        for k, b in enumerate(beta):
            ok = (
                b.denominator == 1
                and v2(b.numerator) == cc * (n - k)
                and v3(b.numerator) == k * (d + kappa * (k + 1))
            )
            if not ok:
                beta_bad.append((d, kappa, n, k))
        if sum(abs(b) for b in beta) > 2**n * 3 ** (n * a0):
            beta_bad.append((d, kappa, n, 'norm'))
        windows = sorted({least_window(d, kappa, n), 2 * n + 2})
        for j in [*windows, n + 2]:
            control = j == n + 2
            for _ in range(conts):
                ladder = [d + kappa * i for i in range(j)]
                tail = [rng.randrange(0, 7) for _ in range(3)]
                if control:
                    # force the first unknown run off the ladder value
                    if tail[0] == d + kappa * j:
                        tail[0] += 1
                least, modulus = follower(ladder + tail)
                starts = [least] + [
                    least + rng.randrange(1, 2**20) * modulus for _ in range(lifts)
                ]
                for x in starts:
                    if runs_of(x, j)[0] != ladder:
                        bad.append(('follower', d, kappa, n, j))
                        continue
                    exact, rest, detail = lemma_case(x, d, kappa, n, beta)
                    if control:
                        controls += 1
                        control_miss += 0 if exact else 1
                    else:
                        cases += 1
                        shortened += j < 2 * n + 2
                        if not (exact and rest):
                            bad.append((d, kappa, n, j, detail))
    checker.check(
        'beta_k: integral, exact v2 and v3, norm', not beta_bad, str(beta_bad[:3])
    )
    checker.check(
        f'shortened ladder: v2(N) = V, size and floor on {cases} starts',
        not bad and shortened > 0,
        str(bad[:3]),
    )
    checker.check(
        f'control J = n + 2: v2(N) != V in {control_miss} of {controls} starts',
        control_miss > 0,
    )


def check_free_ramp(checker: Checker, quick: bool) -> None:
    """Check clauses (1) and (3) on least followers of free-ramp prefixes."""
    d_top, s_top = (4, 3) if quick else (6, 5)
    bad, cases = [], 0
    for big_d, s in product(range(d_top + 1), range(1, s_top + 1)):
        if big_d + s < 3:
            continue
        # clause (3) as a pair identity: the ladder bound at d = D + s minus
        # (alpha - 1) P with P = s (2D + s + 1)/2, written (constant, alpha)
        lad = bound_pair(big_d + s, 1, s)
        pre = F(s * (2 * big_d + s + 1), 2)
        quad = quad_pair(big_d, s)
        if (lad[0] + pre, lad[1] - pre) != quad:
            bad.append(('pair identity', big_d, s))
        two_p0 = int(2 * quad[0])
        minus_two_p1 = int(-2 * quad[1])
        for head in product((0, 1), repeat=s):
            for const in (0, 1):
                eps = [*head] + [const] * (2 * s + 2)
                tape = [big_d + j + eps[j] for j in range(3 * s + 2)]
                x, _ = follower(tape)
                runs, starts = runs_of(x, 3 * s + 2)
                if runs != tape:
                    bad.append(('follower', big_d, s, head, const))
                    continue
                cases += 1
                xs = starts[s]
                total = sum(tape[:s])
                if (xs + 1) * 2**total > 3**total * (x + 1):
                    bad.append(('transport', big_d, s, head, const))
                d, n = big_d + s + const, s
                a0 = d + n + 1
                if 2 ** (window_v(d, 1, n) - n - 1) > 3 ** (d + n * a0) * (xs + 1):
                    bad.append(('ladder bound', big_d, s, head, const))
                if (x + 1) ** 2 * 3**minus_two_p1 < 2**two_p0:
                    bad.append(('quadratic', big_d, s, head, const))
    checker.check(
        f'free ramp: transport, ladder bound and quadratic on {cases} followers',
        not bad and cases > 0,
        str(bad[:3]),
    )


def quad_pair(big_d: int, s: int) -> tuple[F, F]:
    """Return the quadratic of clause (3) as (constant, alpha part)."""
    return (
        F(4 * s * s + 6 * s + 3 * big_d * s + 2 * big_d + 1),
        F(-5 * s * s - 5 * s - 4 * big_d * s - 2 * big_d, 2),
    )


def check_quadratic_sign(checker: Checker) -> None:
    """Check where the quadratic of clause (3) is positive."""
    bad = []
    lead_lo = 4 - F(5, 2) * A_HI
    for big_d in range(19):
        # the coefficient of s is (6 + 3D) - (5/2 + 2D) alpha
        mid = [6 + 3 * big_d - (F(5, 2) + 2 * big_d) * a for a in (A_LO, A_HI)]
        if min(mid) > 0:
            continue
        square = max(m * m for m in mid)
        if square >= 4 * lead_lo * ((2 - A_HI) * big_d + 1):
            bad.append(('discriminant', big_d))
    # the quadratic is convex, so the scan stops at the first positive value
    # past its vertex
    ranges = {}
    for big_d in range(19, 201):
        slope_lo = min(6 + 3 * big_d - (F(5, 2) + 2 * big_d) * a for a in (A_LO, A_HI))
        low = []
        s = 1
        while True:
            p, q = quad_pair(big_d, s)
            sure_pos = pair_min(p, q) > 0
            if not sure_pos and pair_min(-p, -q) < 0:
                bad.append(('undecided', big_d, s))
            if not sure_pos:
                low.append(s)
            if sure_pos and 2 * s * lead_lo > -slope_lo:
                break
            s += 1
        if not low or low != list(range(low[0], low[-1] + 1)):
            bad.append(('range', big_d))
            continue
        ranges[big_d] = (low[0], low[-1])
    if [ranges.get(d) for d in (19, 20, 100)] != [(13, 19), (10, 27), (3, 394)]:
        bad.append(('values', [ranges.get(d) for d in (19, 20, 100)]))
    checker.check(
        'sign of the clause (3) quadratic: positive for D <= 18, not for D = 19..200',
        lead_lo > 0 and not bad,
        str(bad[:3]),
    )


def check_leading_order(checker: Checker, quick: bool) -> None:
    """Check the s^2 coefficients and illustrate the window of clause (4)."""
    bad = []

    def margin_pair(s: int, n: int, big_d: int, e: int) -> tuple[F, F]:
        # the ladder bound at d = D + s + e minus (alpha - 1) s (2D + s + 1)/2
        lad = bound_pair(big_d + s + e, 1, n)
        pre = F(s * (2 * big_d + s + 1), 2)
        return lad[0] + pre, lad[1] - pre

    def j_side(s: int, j: int, big_d: int, e: int) -> int:
        d = big_d + s + e
        return j + j * d + j * (j - 1) // 2

    for c, r, big_d, e in product(
        (F(1, 2), F(17, 20), F(1), F(3, 2)), (F(5, 2), F(13, 5), F(3)), (0, 3), (0, 1)
    ):
        # sizes s = S, 2S, 3S with c S and (R - 1) S integers: the second
        # difference of a quadratic in s is 2 S^2 times its s^2 coefficient
        step = math.lcm(c.denominator, r.denominator)
        sizes = [step, 2 * step, 3 * step]
        m = [margin_pair(s, int(c * s), big_d, e) for s in sizes]
        lead = tuple(
            (m[2][i] - 2 * m[1][i] + m[0][i]) / (2 * step * step) for i in (0, 1)
        )
        neg_q = (F(3, 2) * c * c + 2 * c + F(1, 2), -(c * c) - c - F(1, 2))
        if lead != neg_q:
            bad.append(('margin', c, big_d, e))
        js = [j_side(s, int((r - 1) * s), big_d, e) for s in sizes]
        vs = [window_v(big_d + s + e, 1, int(c * s)) for s in sizes]
        j_lead = F(js[2] - 2 * js[1] + js[0], 2 * step * step)
        v_lead = F(vs[2] - 2 * vs[1] + vs[0], 2 * step * step)
        if j_lead != (r * r - 1) / 2 or v_lead != ((1 + c) * (1 + 3 * c) - 1) / 2:
            bad.append(('window', c, r, big_d, e))
    checker.check('leading coefficients of clause (4)', not bad, str(bad[:3]))

    s_top = 600 if quick else 3000
    r, c = F(13, 5), F(43, 50)
    fails = []
    for big_d, s in product(range(6), range(200, s_top + 1)):
        n = math.ceil(c * s)
        j = math.floor(r * s) - s + 1
        if not all(window_ok(j, big_d + s + e, 1, n) for e in (0, 1)):
            fails.append(('window', big_d, s))
            continue
        # the margin at d = D + s, the smaller depth, against the largest
        # prefix sum s (2D + s + 1)/2
        p, q = margin_pair(s, n, big_d, 0)
        if pair_min(p, q) <= 0:
            fails.append(('margin', big_d, s))
    checker.check(
        f'illustration R = 2.6, c = 0.86: window and margin for s = 200..{s_top}',
        not fails,
        str(fails[:3]),
    )

    r = F(51, 20)
    hits = []
    for s, e in product((4000, 8000), (0, 1)):
        # D = 0, eps = 0 before the window (the smallest prefix sum) and
        # the constant e on the window; the margin is tested at the alpha
        # of the enclosure that favors it
        j = math.floor(r * s) - s + 1
        for n in range(1, 3 * s + 1):
            lad = bound_pair(s + e, 1, n)
            p = lad[0] + F(s * (s - 1), 2)
            q = lad[1] - F(s * (s - 1), 2)
            if window_ok(j, s + e, 1, n) and pair_min(-p, -q) < 0:
                hits.append((s, e, n))
                break
    checker.check(
        'control R = 2.55: no n meets both at s = 4000, 8000', not hits, str(hits)
    )


def main() -> int:
    """Run every check and return the exit code."""
    args = evidence_parser(
        'Check the constant-window exclusion on the free ramp.'
    ).parse_args()
    checker = Checker()
    check_constants(checker)
    check_closed_form(checker, args.quick)
    check_lemma(checker, args.quick)
    check_free_ramp(checker, args.quick)
    check_quadratic_sign(checker)
    check_leading_order(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
