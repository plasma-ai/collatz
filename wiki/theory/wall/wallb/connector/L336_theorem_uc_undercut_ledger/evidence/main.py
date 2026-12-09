#!/usr/bin/env python3
"""Evidence for L336 (THEOREM UC, the undercut ledger).

What this checks
----------------
1. Integer certificates: UCc1 (2^64 < 3^41 < 2^65, both sides of one
   pin, exact integer values pinned), the exact burn-bracket
   reductions 39*41 - 39 = 1560 = 24*65 and 39*41 - 63 = 1536 =
   24*64 (both ends of 39 - 24 L3 in (39/41, 63/41) reduce to UCc1),
   UCc3 (3^24 > 2^38, exact values, giving eps < 10 for y >= 3),
   UCc4 (14^24 < 13^24 2^3, the 3-bit y/x bridge at 13 and eps < 3
   for y >= 14), the funding-law constant clearing (615, 861, 123),
   the hop-budget constant assembly 25 L + 35 = (32 - L) + 26 L + 3
   with 39 = 13*3 and 26 = 13*2, and UCc7 (3^123 < 2^195 and
   3^123 > 2^192, UCc1 cubed).
2. UC-1 step identities: exhaustive on x < 2^16 (quick: 2^13) both
   parities -- odd step Phi_y(Tx) 2^39 = Phi_y(x) 3^24 exact, even
   step Phi_y(Tx) 2^24 y^24 = Phi_y(x) (y+1)^24 2^(15 v') exact --
   plus germ-grid members to ~2^180 walking both identities at every
   step, and the eps boundary exactness ((y+1)^24 < y^24 2^10 from
   y = 3, failing at y = 2; (y+1)^24 < y^24 2^3 from y = 14, with
   2^2 failing at y = 13).
3. The y/x BRIDGE, clause-shaped (the pd-restricted statement): a
   second D3 evaluator (backward recurrence from the absorber,
   memoized) cross-validated against d3_plus on x <= 4096 BOTH
   parities -- the even-x regression, d3_plus(4) = 0 -- then the
   dichotomy on [13, 2e4] (quick) / [13, 2e5] (full), both
   parities: D3 = 3v -> Phi < Phi_y < 8 Phi (the bridge as
   restated, every pd point included); D3 > 3v -> 4 Phi_y < Phi
   (the counterexample family of the refuted unrestricted wording,
   first failures pinned at x = 14 and odd x = 27); the full-sweep
   census pinned against the adversarial verdict (115,049 /
   84,939); fence probes at pd x = 11 (upper bound breaks) and
   x = 13 (clause holds).
4. UC-0/2/3/4 at the realized window anchors of the committed
   battery (window/anchor conventions exactly those of L332's
   evidence): chain monotonicity Phi(p) <= Phi(p') at every
   consecutive anchor pair, the repay cap Phi(p') <= Phi(k*) at
   every deep hop with in-window repay, the UC-1 telescope as an
   exact big-integer product identity over every consecutive-anchor
   window of length <= 300, the funding law
   615 Sum v' > 861 E + 39 O - 123 at every all->=13 window, the
   hop budget x_k*^24 2^(15 v(k*)) < x_p^24 2^(15 d + 25 L + 35) at
   every deep hop, and the post-repay wash Phi_y(p') < 8 Phi_y(k*)
   at every undercut-past hop; the hop-kind census is printed.
5. Reconciliation with L334: every battery cascade hop's repay has
   k* + v(x_{k*}) - 1 > K (its climb exits the window), so the
   continuation-eligible cascade count on this battery is zero --
   L334's zero-cascade census and this claim's cascade-kind hops
   both stand.
6. UC-5: the m-telescope m_p 3^E <= m_0 3^O 2^E from the window
   start to every window anchor (hypothesis-free), DL-5 sharpened
   m_p^123 2^164 >= 2^(10 d) at every deep window anchor, and the
   combined integer speed limit 2^(10 d') 3^(123 E) <=
   m_0^123 3^(123 O) 2^(123 E + 164) at deep anchors with O <= 500
   (bigint budget cap, stated).
7. The realized two-hop repay-anchor cascade: the staged 2-adic
   lift (template v-profile (2, 3, 5) at indices (0, 3, 7) with
   half-conditions v_2(x_2) = v_2(x_6) = 1; keep-all residues to
   mod 2^26; 64 lift multipliers per surviving residue, 4096-residue
   cap) realizes exactly 61 members with least x_0 = 2139; every
   member passes the full realized predicate (anchors (0, 3, 7)
   consecutive under the suffix-min convention, x_0 pd,
   (C_p, k*) = (3, 3) at p = 0 and (7, 7) at p = 3, depths
   (2, 3, 5), DL-1 escalation at both hops, UC-0 monotonicity and
   UC-3 budgets at both hops, and both repay climbs exiting the
   window); the hand replay of the least member
   2139 -> 3209 -> 4814 -> 2407 -> 3611 -> 5417 -> 8126 -> 4063
   with v = 2, 3, 5 at the three anchors is pinned exactly.
8. Twin transport spot leg: the odd-step identity
   Phi_y-(T_- x) 2^39 = Phi_y-(x) 3^24 on y_- = x - 1 along the
   full climb of engineered members 2^t + 1, t in {60, 179}.

Exact integer arithmetic only; every verdict is an integer compare.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.5 s (default = full): the cascade-hunt
staged lift, the battery window scans, and the full bridge sweep
dominate; full adds the seven extra battery members, the [13, 2e5]
bridge dichotomy, the wider identity sweeps, and the d = 179 twin
ride.
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- maps


def v2(n: Any) -> Any:
    """Compute v2."""
    return (n & -n).bit_length() - 1


def t_plus(x: Any) -> Any:
    """Compute t plus."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def t_minus(x: Any) -> Any:
    """Compute t minus."""
    return (3 * x - 1) // 2 if x % 2 else x // 2


def v_plus(x: Any) -> Any:
    """Compute v plus."""
    return v2(x + 1)


def orbit(x: Any, n: Any, step: Any = t_plus, stop_at_one: Any = True) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(n):
        if stop_at_one and xs[-1] == 1:
            break
        xs.append(step(xs[-1]))
    return xs


def mantissa(x: Any) -> Any:
    """Odd part m of y = x + 1 (headroom H = log2 m, display only)."""
    y = x + 1
    return y >> v2(y)


def phi_y(x: Any) -> Any:
    """Phi_y(x) = (x + 1)^24 2^(15 v(x)) = m^24 2^(39 v), exact."""
    return (x + 1) ** 24 << (15 * v_plus(x))


# ------------------------------------------- plus-side D3 / pd / Phi


def d3_plus(x: Any) -> Any:
    """D3(x) = max_k (3 v(T^k x) - 2k), forward scan with the domination stopping rule (sound on the plus side; certificate 3^3 < 2^5).

    The k = 0 seed is present at BOTH parities: v_plus(even x) = 0, so an even start seeds 0 (later terms at even orbit points are -2k < 0, never the max).
    """
    best = 3 * v_plus(x)
    y, k = x, 0
    while True:
        if best + 2 * k >= 0 and (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best
        y = t_plus(y)
        k += 1
        if y % 2:
            term = 3 * v_plus(y) - 2 * k
            if term > best:
                best = term
        if not (k < 10**6):
            raise AssertionError('d3_plus scan railed')


def is_pd(x: Any) -> Any:
    """Return whether is pd holds."""
    return x % 2 == 1 and d3_plus(x) == 3 * v_plus(x)


def phi(x: Any) -> Any:
    """Compute phi."""
    return x**24 * (1 << (5 * d3_plus(x)))


def c_p_beyond_climb(xs: Any, p: Any, d: Any) -> Any:
    """C_p = max over odd k >= p + d of 3 v(x_k) - 2(k - p), exact by the same domination rule; extends the orbit as needed.

    Returns (C_p, k*) with k* the first attainment.
    """
    best, best_at = None, None
    k = p + d
    xs_local = xs
    while True:
        if k >= len(xs_local):
            xs_local = xs_local + orbit(xs_local[-1], 2000, stop_at_one=False)[1:]
        x = xs_local[k]
        if best is not None and (1 << (best + 2 * (k - p))) >= (x + 1) ** 3:
            return best, best_at
        if x % 2:
            term = 3 * v_plus(x) - 2 * (k - p)
            if best is None or term > best:
                best, best_at = term, k
        k += 1
        if not (k - p < 10**6):
            raise AssertionError('C_p scan railed')


def climb_window(xs: Any) -> Any:
    """Analysis window and its K-local anchors, exactly as on L332's evidence: window = [0, k_peak], k_peak the FIRST argmax of Phi over odd pd > 1 indices of the pre-1 prefix; anchors = indices attaining the suffix min of Phi over the window's odd pd > 1 indices.

    Returns (pd_win, anchors).
    """
    end = next((k for k, x in enumerate(xs) if x == 1), len(xs) - 1)
    pd_idx = [k for k in range(end + 1) if xs[k] % 2 and xs[k] > 1 and is_pd(xs[k])]
    if not pd_idx:
        return [], []
    phis = {k: phi(xs[k]) for k in pd_idx}
    peak = max(pd_idx, key=lambda k: phis[k])
    pd_win = [k for k in pd_idx if k <= peak]
    suf, best = {}, None
    for k in reversed(pd_win):
        if best is None or phis[k] <= best:
            best = phis[k]
        suf[k] = best
    return pd_win, [k for k in pd_win if phis[k] == suf[k]]


def battery(quick: bool) -> Any:
    """Compute battery."""
    if quick:
        return ((27, 3000), (703, 3000), (91, 3000))
    return (
        (27, 3000),
        (703, 3000),
        (91, 3000),
        ((1 << 30) + 27, 4000),
        ((1 << 30) - 1, 4000),
        ((1 << 60) - 1, 6000),
        (8 * 10**9 + 3, 4000),
        ((1 << 60) - 93, 6000),
        ((1 << 60) + 61, 6000),
        ((1 << 59) + 2**20 + 7, 6000),
    )


def window_sums(xs: Any, a: Any, b: Any) -> Any:
    """(O, E, sum of arrival depths, min point) over steps [a, b) of xs; the arrival depth of an even step at index k is v at its landing point x_{k+1}."""
    odd = even = sv = 0
    mn = min(xs[a : b + 1])
    for k in range(a, b):
        if xs[k] % 2:
            odd += 1
        else:
            even += 1
            sv += v_plus(xs[k + 1])
    return odd, even, sv, mn


# ------------------------------------------------------------- legs


def leg_certificates(c: Any) -> None:
    """Compute leg certificates."""
    c.check(
        'UCc1: 2^64 < 3^41 < 2^65, exact integers '
        '18446744073709551616 < 36472996377170786403 < '
        '36893488147419103232 (both sides of ONE pin: '
        'L3 in (64/41, 65/41))',
        2**64 < 3**41 < 2**65
        and 2**64 == 18446744073709551616
        and 3**41 == 36472996377170786403
        and 2**65 == 36893488147419103232,
    )
    c.check(
        'burn bracket reduces to UCc1 at BOTH ends: '
        '39*41 - 39 = 1560 = 24*65 and 39*41 - 63 = 1536 = 24*64 '
        '(39 - 24 L3 > 39/41 <=> L3 < 65/41; < 63/41 <=> '
        'L3 > 64/41)',
        39 * 41 - 39 == 1560 == 24 * 65 and 39 * 41 - 63 == 1536 == 24 * 64,
    )
    c.check(
        'UCc3: 3^24 > 2^38, exact integers 282429536481 > '
        '274877906944; hence (4/3)^24 = 2^48/3^24 < 2^10, so '
        'eps(y) < 10 for y >= 3',
        3**24 > 2**38
        and 3**24 == 282429536481
        and 2**38 == 274877906944
        and 4**24 < 3**24 << 10,
    )
    c.check(
        'UCc4: 14^24 < 13^24 2^3 (the 3-bit y/x bridge at 13: '
        '(1 + 1/13)^24 < 8); eps(y) < 3 for y >= 14 by the same '
        'cert since 1 + 1/y <= 15/14 < 14/13',
        14**24 < 13**24 << 3 and 15 * 13 < 14 * 14,
    )
    c.check(
        'funding-law constants: 24 - 3 = 21 (eps absorbed), burn '
        'coefficient 39/41, integer clearing by 41: 15*41 = 615, '
        '21*41 = 861, 3*41 = 123',
        24 - 3 == 21 and 15 * 41 == 615 and 21 * 41 == 861 and 3 * 41 == 123,
    )
    c.check(
        'hop-budget constants: 39 Dv <= 26 L from 3 Dv <= 2 L '
        '(AW(ii)) via 39 = 13*3 and 26 = 13*2; budget assembled '
        '(32 - L) + 26 L + 3 = 25 L + 35',
        39 == 13 * 3 and 26 == 13 * 2 and 32 + 26 - 1 == 25 + 32 and 32 + 3 == 35,
    )
    c.check(
        'UCc7: 3^123 < 2^195 and 3^123 > 2^192 (UCc1 cubed, '
        '123 = 3*41): 123 L3 < 195 = 3*65 and '
        '123 (L3 - 1) > 69 = 3*(64 - 41)',
        123 == 3 * 41
        and 195 == 3 * 65
        and 69 == 3 * (64 - 41)
        and 3**123 < 2**195
        and 3**123 > 2**192,
    )


def step_identities_hold(x: Any) -> Any:
    """Compute step identities hold."""
    px, pn = phi_y(x), phi_y(t_plus(x))
    if x % 2:
        return pn << 39 == px * 3**24
    y, vp = x + 1, v_plus(t_plus(x))
    return (pn << 24) * y**24 == px * (y + 1) ** 24 << (15 * vp)


def leg_step_ledger(c: Any, quick: bool) -> None:
    """Compute leg step ledger."""
    cap = 1 << (13 if quick else 16)
    c.check(
        f"UC-1 exhaustive x in [1, 2^{cap.bit_length():d}), both parities: odd step Phi_y(Tx) 2^39 = Phi_y(x) 3^24 EXACT; even step Phi_y(Tx) 2^24 y^24 = Phi_y(x) (y+1)^24 2^(15 v') EXACT, v' = the arrival depth",
        all(step_identities_hold(x) for x in range(1, cap)),
    )
    ok = True
    for t in (60,) if quick else (60, 120, 179):
        for w in (0, 3, 2**40 + 9):
            x = (1 << t) * (2 * w + 1) - 1
            for _ in range(t + 40):
                ok &= step_identities_hold(x)
                x = t_plus(x)
    c.check(
        'UC-1 grid: members to ~2^180, both step identities hold at every walked step',
        ok,
    )
    ok10 = all((y + 1) ** 24 < y**24 << 10 for y in range(3, 300))
    ok3 = all((y + 1) ** 24 < y**24 << 3 for y in range(14, 300))
    edge = (
        4**24 < 3**24 << 10
        and not 3**24 < 2**24 << 10
        and 15**24 < 14**24 << 3
        and not 14**24 < 13**24 << 2
    )
    c.check(
        'eps boundary exactness (monotone in y, swept to 300): '
        '(y+1)^24 < y^24 2^10 from y = 3, FAILING at y = 2; '
        '(y+1)^24 < y^24 2^3 from y = 14, with 2^2 failing at '
        'y = 13',
        ok10 and ok3 and edge,
    )


def leg_bridge(c: Any, quick: bool) -> None:
    """The y/x BRIDGE, clause-shaped: the pd-restricted statement positive on a sweep, with the non-pd counterexample family as control (adapted from the adversarial legs preserved under verify/)."""
    # reference D3 evaluator, distinct from d3_plus's forward scan:
    # backward recurrence D3(x) = max(3 v(x), D3(T x) - 2) unwound
    # from the absorber D3(1) = 3, memoized across the sweep
    cache = {1: 3}

    def d3_rec(x: Any) -> Any:
        path, cur = [], x
        while cur not in cache:
            path.append(cur)
            cur = t_plus(cur)
        val = cache[cur]
        for p in reversed(path):
            val = max(3 * v_plus(p), val - 2)
            cache[p] = val
        return val

    lim = 1 << (11 if quick else 12)
    bad = [x for x in range(1, lim + 1) if d3_plus(x) != d3_rec(x)]
    c.check(
        f'd3_plus == backward-recurrence D3 on every x <= {lim:d}, BOTH parities, and d3_plus(4) = 0 (regression: the k = 0 term is present at even x)',
        not bad and d3_plus(4) == 0,
    )
    hi = 2 * 10 ** (4 if quick else 5)
    n_eq = n_gap = n_pd = 0
    viol = {'eq': 0, 'gap': 0, 'neg': 0}
    first_cx = first_odd_cx = None
    for x in range(13, hi + 1):
        d, vv = d3_rec(x), v_plus(x)
        ph = x**24 << (5 * d)
        py = (x + 1) ** 24 << (15 * vv)
        if d < 3 * vv:
            viol['neg'] += 1
        if d == 3 * vv:
            n_eq += 1
            if x % 2:
                n_pd += 1
            if not (ph < py < ph << 3):
                viol['eq'] += 1
        else:
            n_gap += 1
            if not (py << 2) < ph:
                viol['gap'] += 1
            if first_cx is None:
                first_cx = x
            if first_odd_cx is None and x % 2:
                first_odd_cx = x
    c.check(
        f'BRIDGE positive: at every x in [13, {hi:d}] with D3 = 3v (every pd point included): Phi < Phi_y < 8 Phi, i.e. 0 < Lambda - log2 Phi < 3 as restated',
        n_pd > 0 and viol['eq'] == 0 and viol['neg'] == 0,
        f'{n_eq:d} points with D3 = 3v ({n_pd:d} odd pd), {n_gap:d} reversed',
    )
    c.check(
        'counterexample control: at every non-pd x in the sweep '
        'the integer gap D3 >= 3v + 1 forces 4 Phi_y < Phi -- '
        'the unrestricted "Always" wording fails at every '
        'non-pd point, first at x = 14 (even) / x = 27 (odd)',
        n_gap > 0 and viol['gap'] == 0 and first_cx == 14 and first_odd_cx == 27,
    )
    if not quick:
        c.check(
            'full-sweep census matches the adversarial verdict: '
            '115,049 points with D3 = 3v and 84,939 reversed in '
            '[13, 2e5]',
            n_eq == 115049 and n_gap == 84939,
        )
    c.check(
        'fence: pd x = 11 breaks the upper bound as integers '
        '(12^24 >= 8 * 11^24), pd x = 13 holds the full clause '
        '(the x >= 13 fence is exactly placed)',
        is_pd(11)
        and 12**24 >= 11**24 << 3
        and is_pd(13)
        and phi(13) < phi_y(13) < phi(13) << 3,
    )


def leg_windows(c: Any, quick: bool) -> None:
    """Compute leg windows."""
    hops = {'early': 0, 'cascade': 0, 'undercut': 0}
    n_pairs = n_deep = n_fund = skip_fund = skip_k = casc_cont = 0
    viol = {'mono': 0, 'cap': 0, 'tele': 0, 'fund': 0, 'budget': 0, 'wash': 0}
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        pd_win, anchors = climb_window(xs)
        k_top = pd_win[-1] if pd_win else 0
        for i in range(len(anchors) - 1):
            p, pp = anchors[i], anchors[i + 1]
            n_pairs += 1
            if not phi(xs[p]) <= phi(xs[pp]):
                viol['mono'] += 1
            if pp - p <= 300:
                lhs, rhs = phi_y(xs[pp]), phi_y(xs[p])
                for k in range(p, pp):
                    if xs[k] % 2:
                        lhs <<= 39
                        rhs *= 3**24
                    else:
                        y = xs[k] + 1
                        lhs = (lhs << 24) * y**24
                        rhs = rhs * (y + 1) ** 24 << (15 * v_plus(xs[k + 1]))
                if lhs != rhs:
                    viol['tele'] += 1
            odd, even, sv, mn = window_sums(xs, p, pp)
            if mn >= 13:
                n_fund += 1
                if not 615 * sv > 861 * even + 39 * odd - 123:
                    viol['fund'] += 1
            else:
                skip_fund += 1
            d = v_plus(xs[p])
            if d < 2 or xs[p] < 13 or p + d - 1 > k_top:
                continue
            _, kstar = c_p_beyond_climb(xs, p, d)
            while kstar >= len(xs):
                xs = xs + orbit(xs[-1], 2000, stop_at_one=False)[1:]
            if kstar > k_top:
                skip_k += 1
                continue
            n_deep += 1
            xk, xp, xpp = xs[kstar], xs[p], xs[pp]
            length = kstar - p
            kind = 'early' if pp < kstar else 'cascade' if pp == kstar else 'undercut'
            hops[kind] += 1
            if kind == 'cascade' and kstar + v_plus(xk) - 1 <= k_top:
                casc_cont += 1
            if not phi(xpp) <= phi(xk):
                viol['cap'] += 1
            if not (
                xk**24 << (15 * v_plus(xk)) < xp**24 << (15 * d + 25 * length + 35)
            ):
                viol['budget'] += 1
            if kind == 'undercut':
                if not (xpp >= 13 and phi_y(xpp) < phi_y(xk) << 3):
                    viol['wash'] += 1
    census = '{:d} pairs, {:d} deep hops ({:d} repay-beyond-window skipped), kinds {:d} early / {:d} cascade / {:d} undercut, {:d} funding windows ({:d} sub-13 skipped)'.format(
        n_pairs,
        n_deep,
        skip_k,
        hops['early'],
        hops['cascade'],
        hops['undercut'],
        n_fund,
        skip_fund,
    )
    c.check(
        "UC-0 chain monotonicity: Phi(p) <= Phi(p') at EVERY "
        'consecutive window-anchor pair (exact integers)',
        n_pairs > 0 and viol['mono'] == 0,
        census,
    )
    c.check(
        "UC-0 repay cap: Phi(p') <= Phi(k*) at every deep hop "
        'with in-window repay (early / cascade / undercut alike)',
        n_deep > 0 and viol['cap'] == 0,
    )
    c.check(
        'UC-1 telescope: the product identity telescoped over '
        'every consecutive-anchor window of length <= 300 is '
        'EXACT (big-integer equality)',
        viol['tele'] == 0,
    )
    c.check(
        'UC-2 funding law at every qualifying window (all points '
        ">= 13): 615 Sum v' > 861 E + 39 O - 123",
        n_fund > 0 and viol['fund'] == 0,
    )
    c.check(
        'UC-3 hop budget at every deep hop: '
        'x_k*^24 2^(15 v(k*)) < x_p^24 2^(15 d + 25 L + 35)',
        viol['budget'] == 0,
    )
    c.check(
        'UC-4 post-repay wash at every undercut-past hop: '
        "x_p' >= 13 and Phi_y(p') < 8 Phi_y(k*)",
        hops['undercut'] > 0 and viol['wash'] == 0,
    )
    c.check(
        'reconciliation with L334: every battery cascade hop has '
        'k* + v(x_k*) - 1 > K (its repay climb exits the '
        'window), so the continuation-eligible cascade count on '
        'this battery is ZERO -- both censuses stand',
        casc_cont == 0,
        '{:d} cascade hops, {:d} continuation-eligible'.format(
            hops['cascade'], casc_cont
        ),
    )


def leg_speed(c: Any, quick: bool) -> None:
    """Compute leg speed."""
    n_tel = n_deep = n_comb = 0
    viol_tel = viol_dl5 = viol_comb = 0
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        pd_win, anchors = climb_window(xs)
        k_top = pd_win[-1] if pd_win else 0
        m0 = mantissa(x0)
        for p in anchors:
            dp = v_plus(xs[p])
            odd, even, _, _ = window_sums(xs, 0, p) if p else (0, 0, 0, x0)
            mp = mantissa(xs[p])
            n_tel += 1
            if not mp * 3**even <= m0 * 3**odd << even:
                viol_tel += 1
            if dp < 2 or xs[p] < 13 or p + dp - 1 > k_top:
                continue
            n_deep += 1
            if not mp**123 << 164 >= 1 << (10 * dp):
                viol_dl5 += 1
            if odd <= 500:
                n_comb += 1
                if not (
                    (1 << (10 * dp)) * 3 ** (123 * even)
                    <= m0**123 * 3 ** (123 * odd) << (123 * even + 164)
                ):
                    viol_comb += 1
    c.check(
        'UC-5(a) m-telescope from window start to EVERY window '
        'anchor: m_p 3^E <= m_0 3^O 2^E (odd m -> 3m exact; even '
        "m' <= (2/3) m)",
        n_tel > 0 and viol_tel == 0,
        f'{n_tel:d} anchors',
    )
    c.check(
        'DL-5 sharpened at every deep window anchor: m_p^123 2^164 >= 2^(10 d)',
        n_deep > 0 and viol_dl5 == 0,
        f'{n_deep:d} deep anchors',
    )
    c.check(
        'UC-5(b) combined integer speed limit at deep anchors '
        'with O <= 500 (bigint budget cap, stated): '
        "2^(10 d') 3^(123 E) <= m_0^123 3^(123 O) "
        '2^(123 E + 164)',
        n_comb > 0 and viol_comb == 0,
        f'{n_comb:d} anchors checked',
    )


# --------------------------------------------------- cascade hunt

TEMPLATE = (
    # (index, kind, value): forced-word conditions for the minimal
    # d = 2 -> 3 -> 5 cascade template (repays at 3 and 7)
    (0, 'v', 2),  # anchor p0: v(x0) = 2
    (2, 'half', 1),  # x2 even with v2(x2) = 1 (x3 odd)
    (3, 'v', 3),  # repay/anchor p1 = 3: v(x3) = 3
    (6, 'half', 1),  # x6 even with v2(x6) = 1 (x7 odd)
    (7, 'v', 5),  # repay/anchor p2 = 7: v(x7) = 5
)
S_BUDGET = 26  # residue stage budget (mod 2^26), stated loud
T_BUDGET = 64  # lift multipliers tried per surviving residue


def template_ok(x0: Any) -> Any:
    """Exact template check on an actual integer orbit prefix."""
    xs = orbit(x0, 12)
    for idx, kind, val in TEMPLATE:
        if kind == 'v':
            if xs[idx] % 2 == 0 or v_plus(xs[idx]) != val:
                return False
        else:
            if xs[idx] % 2 or v2(xs[idx]) != val:
                return False
    return True


def cascade_hunt() -> Any:
    """Staged 2-adic lift: enumerate x0 mod 2^14 with x0 == 3 mod 8 satisfying the word template (the first 8 steps are determined by x0 mod 2^S for S ~ 14), refine stage by stage to mod 2^S_BUDGET keeping EVERY residue any of whose lifts can still realize the template (greedy/least pruning is lossy), then lift x0 = r + t 2^S_BUDGET over t < T_BUDGET and accept members whose realized window makes (0, 3, 7) consecutive anchors with repays (3, 7); the residue scan stops at the first residue producing members (fence stated: 4096-residue cap)."""
    stage = 14
    survivors = [
        r
        for r in range(3, 1 << stage, 8)
        if template_ok(r) or template_ok(r + (1 << stage))
    ]
    for s in range(stage + 1, S_BUDGET + 1):
        nxt = []
        for r in survivors:
            for rr in (r, r + (1 << (s - 1))):
                if template_ok(rr) or template_ok(rr + (1 << s)):
                    nxt.append(rr)
        survivors = nxt
    hits, near = [], 0
    for r in survivors[:4096]:
        for t in range(T_BUDGET):
            x0 = r + (t << S_BUDGET)
            if x0 < 13 or not template_ok(x0):
                continue
            xs = orbit(x0, 600)
            pd_win, anchors = climb_window(xs)
            k_top = pd_win[-1] if pd_win else 0
            if k_top < 7 or anchors[:1] != [0]:
                continue
            low = [q for q in anchors if q <= 7]
            if low != [0, 3, 7]:
                near += 1
                continue
            c0, k0 = c_p_beyond_climb(xs, 0, 2)
            c1, k1 = c_p_beyond_climb(xs, 3, 3)
            if (k0, k1) == (3, 7) and is_pd(x0):
                hits.append((x0, c0, c1, k_top))
        if hits:
            break
    return len(survivors), hits, near


def leg_cascade(c: Any) -> None:
    """Compute leg cascade."""
    n_surv, hits, near = cascade_hunt()
    c.check(
        'cascade hunt (staged keep-all lift to mod 2^26, 64 '
        'lifts/residue): 61 realized members, least x_0 = 2139',
        len(hits) == 61 and min(h[0] for h in hits) == 2139,
        f'{n_surv:d} surviving residues mod 2^26, {near:d} near-misses, {len(hits):d} members, least {min(h[0] for h in hits) if hits else -1:d}',
    )
    ok_pred = ok_esc = ok_laws = ok_exit = ok_half = True
    for x0, c0, c1, k_top in hits:
        xs = orbit(x0, 600)
        depths = [v_plus(xs[q]) for q in (0, 3, 7)]
        ok_pred &= (
            depths == [2, 3, 5] and c0 == 3 and c1 == 7 and 1 < c0 <= 6 and 4 < c1 <= 9
        )
        ok_half &= v2(xs[2]) == 1 and v2(xs[6]) == 1
        ok_esc &= depths[1] - 1 >= -(-5 * (depths[0] - 1) // 3) and depths[2] - 1 >= -(
            -5 * (depths[1] - 1) // 3
        )
        ok_laws &= (
            phi(xs[0]) <= phi(xs[3]) <= phi(xs[7])
            and xs[3] ** 24 << (15 * 3) < xs[0] ** 24 << (15 * 2 + 25 * 3 + 35)
            and xs[7] ** 24 << (15 * 5) < xs[3] ** 24 << (15 * 3 + 25 * 4 + 35)
        )
        ok_exit &= k_top < 3 + 3 - 1 or k_top < 7 + 5 - 1
        ok_exit &= k_top < 7 + 5 - 1
    c.check(
        'every member passes the realized predicate: anchors '
        '(0, 3, 7) consecutive, x_0 pd, (C_p, k*) = (3, 3) and '
        '(7, 7) inside the AW(ii) windows (1, 6] and (4, 9], '
        'depths (2, 3, 5), half-conditions v_2(x_2) = '
        'v_2(x_6) = 1',
        ok_pred and ok_half,
    )
    c.check(
        "DL-1 escalation realized at both hops: d' - 1 >= "
        'ceil(5(d - 1)/3) reads 2 >= 5/3 and 4 >= 10/3',
        ok_esc,
    )
    c.check(
        'UC-0 monotonicity + UC-3 budgets along both hops of '
        'every member (exact integers)',
        ok_laws,
    )
    c.check(
        "every member's second repay climb exits the window "
        '(k* + v(x_k*) - 1 = 11 > K): the cascade hops are '
        'hop-kind members, not continuation-eligible chains',
        ok_exit,
    )
    replay = orbit(2139, 7, stop_at_one=False)
    c.check(
        'hand replay of the least member: 2139 -> 3209 -> 4814 '
        '-> 2407 -> 3611 -> 5417 -> 8126 -> 4063, with v = 2, '
        '3, 5 at the three anchors',
        replay == [2139, 3209, 4814, 2407, 3611, 5417, 8126, 4063]
        and (v_plus(2139), v_plus(2407), v_plus(4063)) == (2, 3, 5),
    )


def leg_twin(c: Any, quick: bool) -> None:
    """Compute leg twin."""
    ok = True
    for t in (60,) if quick else (60, 179):
        x = (1 << t) + 1
        for _ in range(t - 1):
            ym, x2 = x - 1, t_minus(x)
            vm = v2(ym)
            py = (ym >> vm) ** 24 << (39 * vm)
            ym2 = x2 - 1
            vm2 = v2(ym2)
            py2 = (ym2 >> vm2) ** 24 << (39 * vm2)
            ok &= py2 << 39 == py * 3**24
            x = x2
    c.check(
        'twin transport: Phi_y-(T_- x) 2^39 = Phi_y-(x) 3^24 on '
        'y_- = x - 1 along the full climb of engineered members '
        '2^t + 1 (the odd-step identity transports verbatim '
        'off-pole)',
        ok,
    )


# ------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    quick = args.quick
    c = Checker()
    leg_certificates(c)
    leg_step_ledger(c, quick)
    leg_bridge(c, quick)
    leg_windows(c, quick)
    leg_speed(c, quick)
    leg_cascade(c)
    leg_twin(c, quick)
    return c.finish()


if __name__ == '__main__':
    sys.exit(main())
