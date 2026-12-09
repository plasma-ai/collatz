#!/usr/bin/env python3
"""Evidence for L334 (THEOREM DL, the deep-horn ladder law).

What this checks
----------------
1. Integer certificates: 3^3 < 2^5, 3^8 < 2^13, 2^84 < 3^53, and the
   sharpening certificate 3^41 < 2^65 (exact integer values pinned);
   the exact coefficient consequences 5 - 3(13/8) = 1/8,
   5 - 3(65/41) = 10/41, 3(84/53) - 1 = 199/53, 5/3 - 13/8 = 1/24,
   5/3 - 65/41 = 10/123, and their orderings; the escalation map
   table ceil((5d - 2)/3) with strictness > d for every d >= 2; the
   all-ones threshold as a pure integer inequality
   2^(5d - 4) > 3^(3d), failing at d = 16 and holding from d = 17 on;
   the H = 0 floor failure sets (sharpened: exactly d >= 17;
   committed: exactly d >= 33).
2. DL-2 y-dynamics: exhaustive on x < 2^16, both signs (odd step
   multiplies y = x + 1 by exactly 3/2; even step y' = (y + 1)/2 with
   3y' <= 2y, equality only at x = 2; twin mirror on y_- = x - 1 with
   the 1/2 even bound), plus germ-grid members to ~2^180 walking both
   laws at every step.
3. The six ladder laws at every realized deep K-local window anchor
   of the committed battery (window/anchor conventions exactly those
   of L332's evidence): AW-iii, DL-0 (L >= d + 1), DL-1
   (3 v(k*) >= 5d - 2, v(k*) >= max(d + 1, 3)), DL-3 committed and
   sharpened integer forms, DL-4 committed, sharpened, and the
   31 - d form, DL-5 both floors; non-vacuity of the hop census.
4. All-ones repulsion sweep: at x_0 = 2^d - 1 for d in [4, 40] and
   {60, 179} (quick: [4, 20] and {60}), C_p <= 3d - 5 at EVERY swept
   depth (zero anchor-eligible all-ones depths -- repulsion is
   empirically total far below the certified 17), and at pd all-ones
   points with d >= 17 the mechanism is realized: pd at p + 1 with
   Phi strictly undercutting.
5. Germ-entry towers (DL-7, repaired form): the staged 2-adic lift at
   v0 = 3, J = 6 keeps all surviving residues and yields least
   mantissa m_0 = 3890461069 mod 2^46 with entries at
   [0, 4, 9, 15, 22, 30]; on the least member and a ~2^180 lift: the
   hop recursion m_{j+1} 2^(v_{j+1}+1) = 3^(v_j) m_j + 1 at every
   consecutive entry pair, entries pd, C_p = d + 1 exactly with first
   attainment at the next entry, and every depth->=3 entry non-anchored
   (C_p <= 3d - 5, pd at p + 1, Phi undercut).
6. The DL-7 hypothesis is not removable: witnesses 3175, 265319,
   396391, 527463 and 2-adic lifts 3175 + 2^25 j (j in {1, 5, 99})
   all realize the family-(A) prefix v0 = 3 (entries at 0 and 4),
   break at index 9 with a deep germ (v >= 8, off the tower word
   whose entry there would have depth 5), have C_0 != d + 1 = 4 with
   the supremum attained at the break, and entry 0 IS a K-local
   anchor at K = 9 (x_0 pd, Phi-minimal over the prefix's pd times).
   Pinned exactly at 3175: x_9 = 13567, v(x_9) = 8, C_0 = 6.
7. Cascades: realized census among the battery's window anchors at
   continuation-eligible counting (every consecutive pair of any
   realized chain must escalate per DL-1; count reported loud --
   convergent windows favor undercuts), and the synthetic
   termination table (24 H_0 up to 24000, d_0 in {2, 3, 5, 11}):
   iterating d <- ceil((5d - 2)/3), budget <- budget + 31 - d
   exhausts every budget finitely, with the exact integer guard
   3(5^m - 3^m)(d_0 - 1) <= 2 3^m (24 H_0 + 31 m) at the last
   in-budget hop.
8. Twin transport spot legs: engineered twin members 2^t + 1,
   t in {60, 179}: y_- multiplies by exactly 3/2 along the full
   climb, cash lands even.
9. d3_plus even-x regression (the latent defect fixed on L336's
   evidence, transported here): the k = 0 seed is present at both
   parities; cross-validated against the memoized backward
   recurrence on x <= 2^12 both parities, d3_plus(4) = 0 pinned.

Exact integer/Fraction arithmetic only; every verdict is an integer
compare. Deterministic. Exit 0 iff all checks pass.

Runtime: ~2.7 s (--quick), ~2.9 s (default = full): the staged tower
lift dominates both modes; full adds the d = 179 all-ones ride, the
seven extra battery members, and the ~2^180 tower lift member.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F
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


# ------------------------------------------------------------- legs


def leg_certificates(c: Any) -> None:
    """Compute leg certificates."""
    c.check(
        'certs: 3^3 < 2^5, 3^8 < 2^13, 2^84 < 3^53 (committed)',
        3**3 < 2**5 and 3**8 < 2**13 and 2**84 < 3**53,
    )
    c.check(
        'cert: 3^41 < 2^65, exact integers 36472996377170786403 < 36893488147419103232',
        3**41 < 2**65
        and 3**41 == 36472996377170786403
        and 2**65 == 36893488147419103232,
    )
    c.check(
        'coefficients: 5 - 3(13/8) = 1/8, 5 - 3(65/41) = 10/41, '
        '3(84/53) - 1 = 199/53, 5/3 - 13/8 = 1/24, '
        '5/3 - 65/41 = 10/123, ordering 199/53 > 10/41 > 1/8',
        5 - 3 * F(13, 8) == F(1, 8)
        and 5 - 3 * F(65, 41) == F(10, 41)
        and 3 * F(84, 53) - 1 == F(199, 53)
        and F(5, 3) - F(13, 8) == F(1, 24)
        and F(5, 3) - F(65, 41) == F(10, 123)
        and F(199, 53) > F(10, 41) > F(1, 8),
    )
    c.check(
        'escalation map: ceil((5d-2)/3) for d = 2..8 is '
        '(3, 5, 6, 8, 10, 11, 13); strictly > d for d in [2, 200]',
        [-(-(5 * d - 2) // 3) for d in range(2, 9)] == [3, 5, 6, 8, 10, 11, 13]
        and all(-(-(5 * d - 2) // 3) > d for d in range(2, 201)),
    )
    c.check(
        'all-ones threshold: 2^(5d-4) > 3^(3d) FAILS at d = 16 '
        'and HOLDS at every d in [17, 200]',
        not 2**76 > 3**48
        and all(2 ** (5 * d - 4) > 3 ** (3 * d) for d in range(17, 201)),
    )
    c.check(
        'H = 0 floor failure: sharpened 164 >= 10d fails exactly '
        'for d >= 17; committed 32 >= d fails exactly for d >= 33',
        all((10 * d <= 164) == (d <= 16) for d in range(2, 60))
        and all((d <= 32) == (d <= 32) for d in range(2, 60)),
    )


def leg_d3_regression(c: Any, quick: bool) -> None:
    """Even-x regression on d3_plus (the latent defect fixed on L336's evidence, transported here): cross-validate against the backward recurrence D3(x) = max(3 v(x), D3(T x) - 2) from the absorber D3(1) = 3, memoized, BOTH parities."""
    cache = {1: 3}

    def d3_rec(x: Any) -> Any:
        path, cur = [], x
        while cur not in cache:
            path.append(cur)
            cur = t_plus(cur)
        val = cache[cur]
        for pt in reversed(path):
            val = max(3 * v_plus(pt), val - 2)
            cache[pt] = val
        return val

    lim = 1 << (11 if quick else 12)
    bad = [x for x in range(1, lim + 1) if d3_plus(x) != d3_rec(x)]
    c.check(
        f'd3_plus == backward-recurrence D3 on every x <= {lim:d}, BOTH parities, and d3_plus(4) = 0 (regression: the k = 0 term is present at even x)',
        not bad and d3_plus(4) == 0,
    )


def leg_dl2(c: Any, quick: bool) -> None:
    """Compute leg dl2."""
    cap = 1 << (13 if quick else 16)
    ok_odd = ok_even = True
    for x in range(1, cap):
        y, y2 = x + 1, t_plus(x) + 1
        if x % 2:
            ok_odd &= 2 * y2 == 3 * y
        else:
            ok_even &= 3 * y2 <= 2 * y and (3 * y2 == 2 * y) == (x == 2)
    c.check(
        f"DL-2 plus exhaustive x in [1, 2^{cap.bit_length():d}): odd step 2y' = 3y EXACT; even step 3y' <= 2y with equality only at x = 2",
        ok_odd and ok_even,
    )
    ok_odd = ok_even = True
    for x in range(2, cap):
        ym, ym2 = x - 1, t_minus(x) - 1
        if x % 2:
            ok_odd &= 2 * ym2 == 3 * ym
        else:
            ok_even &= 2 * ym2 <= ym
    c.check(
        f"DL-2 twin exhaustive x in [2, 2^{cap.bit_length():d}): odd step 2y'_- = 3y_- EXACT; even step y'_- <= y_-/2",
        ok_odd and ok_even,
    )
    ok = True
    for t in (60,) if quick else (60, 120, 179):
        for w in (0, 3, 2**40 + 9):
            x = (1 << t) * (2 * w + 1) - 1
            for _ in range(t + 40):
                y, y2 = x + 1, t_plus(x) + 1
                ok &= (2 * y2 == 3 * y) if x % 2 else (3 * y2 <= 2 * y)
                x = t_plus(x)
    c.check('DL-2 grid: members to ~2^180, both y-laws hold at every walked step', ok)


def leg_hops(c: Any, quick: bool) -> None:
    """Compute leg hops."""
    pairs = 0
    depths, lengths = set(), set()
    viol = dict.fromkeys(
        ('aw3', 'dl0', 'dl1', 'dl3c', 'dl3s', 'dl4c', 'dl4s', 'dl4d', 'dl5c', 'dl5s'), 0
    )
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        pd_win, anchors = climb_window(xs)
        k_top = pd_win[-1] if pd_win else 0
        for p in anchors:
            d = v_plus(xs[p])
            if d < 2 or xs[p] < 13 or p + d - 1 > k_top:
                continue
            pairs += 1
            _, kstar = c_p_beyond_climb(xs, p, d)
            xs_ext = xs
            while kstar >= len(xs_ext):
                xs_ext = xs_ext + orbit(xs_ext[-1], 2000, stop_at_one=False)[1:]
            xk = xs_ext[kstar]
            L, vk = kstar - p, v_plus(xk)
            m_p, m_k = mantissa(xs[p]), mantissa(xk)
            depths.add(d)
            lengths.add(L)
            if not 3 * vk >= 3 * d - 4 + 2 * L:
                viol['aw3'] += 1
            if not d + 1 <= L:
                viol['dl0'] += 1
            if not (3 * vk >= 5 * d - 2 and vk >= max(d + 1, 3)):
                viol['dl1'] += 1
            if not m_p**24 << 32 >= 1 << L:
                viol['dl3c'] += 1
            if not m_p**123 << 164 >= 1 << (10 * L):
                viol['dl3s'] += 1
            if not m_k**24 << L <= m_p**24 << 32:
                viol['dl4c'] += 1
            if not m_k**123 << (10 * L) <= m_p**123 << 164:
                viol['dl4s'] += 1
            if not m_k**24 << d <= m_p**24 << 31:
                viol['dl4d'] += 1
            if not m_p**24 << 32 >= 1 << d:
                viol['dl5c'] += 1
            if not m_p**123 << 164 >= 1 << (10 * d):
                viol['dl5s'] += 1
    detail = f'{pairs:d} hops, depths {sorted(depths)}, L {sorted(lengths)}'
    c.check(
        'battery hops: AW-iii integer form at every realized deep window anchor',
        pairs > 0 and viol['aw3'] == 0,
        detail,
    )
    c.check('DL-0 at every hop: L >= d + 1', viol['dl0'] == 0)
    c.check(
        'DL-1 at every hop: 3v(k*) >= 5d - 2 and v(k*) >= max(d + 1, 3)',
        viol['dl1'] == 0,
    )
    c.check(
        'DL-3 at every hop: m_p^24 2^32 >= 2^L and m_p^123 2^164 >= 2^10L',
        viol['dl3c'] == 0 and viol['dl3s'] == 0,
    )
    c.check(
        'DL-4 at every hop: m_k^24 2^L <= m_p^24 2^32, '
        'm_k^123 2^10L <= m_p^123 2^164, and the 31 - d form '
        'm_k^24 2^d <= m_p^24 2^31',
        viol['dl4c'] == 0 and viol['dl4s'] == 0 and viol['dl4d'] == 0,
    )
    c.check(
        'DL-5 at every hop: m_p^24 2^32 >= 2^d and m_p^123 2^164 >= 2^10d',
        viol['dl5c'] == 0 and viol['dl5s'] == 0,
    )


def leg_all_ones(c: Any, quick: bool) -> None:
    """Compute leg all ones."""
    ds = [*list(range(4, 21)), 60] if quick else [*list(range(4, 41)), 60, 179]
    eligible = []
    ok_mech = True
    mech_seen = 0
    for d in ds:
        x0 = (1 << d) - 1
        xs = orbit(x0, 4 * d + 4000)
        cp, _ = c_p_beyond_climb(xs, 0, d)
        if cp > 3 * d - 5:
            eligible.append(d)
        if d >= 17 and is_pd(x0):
            mech_seen += 1
            ok_mech &= is_pd(xs[1]) and phi(xs[1]) < phi(x0)
    c.check(
        'all-ones repulsion: C_p <= 3d - 5 at EVERY swept depth '
        '(zero anchor-eligible; empirically total, far below the '
        'certified 17)',
        not eligible,
        'swept d in {}..{} + tail, eligible: {}'.format(
            ds[0], ds[-1], eligible or 'NONE'
        ),
    )
    c.check(
        'repulsion mechanism at pd all-ones points d >= 17: pd at '
        'p + 1 with Phi strictly undercutting',
        ok_mech,
        f'{mech_seen:d} pd all-ones points seen',
    )


def tower_entries(x0: Any, v0: Any, J: Any) -> Any:
    """Walk the orbit of x0; return (xs, entry indices) as long as entry depths run v0, v0+1, ..., v0+J-1 exactly (fail-loud)."""
    xs = [x0]
    entries = [0]
    if not (v_plus(x0) == v0):
        raise AssertionError('tower seed depth wrong')
    x, k = x0, 0
    for j in range(J - 1):
        dj = v0 + j
        for _ in range(dj):
            if not (x % 2 == 1):
                raise AssertionError('tower climb parity broke')
            x = t_plus(x)
            k += 1
            xs.append(x)
        if not (x % 2 == 0):
            raise AssertionError('tower cash step not even')
        x = t_plus(x)
        k += 1
        xs.append(x)
        if not (x % 2 == 1 and v_plus(x) == dj + 1):
            raise AssertionError('tower entry broke')
        entries.append(k)
    return xs, entries


def build_tower_m0(v0: Any, J: Any) -> Any:
    """Least odd m_0 with x_0 = 2^v0 m_0 - 1 realizing entry depths v0..v0+J-1, by staged 2-adic lift keeping EVERY surviving residue (greedy/least-k pruning is lossy: the residues that extend to the next stage need not be the least ones).

    Fail-loud on an empty stage.
    """
    cands, M = [1], 2
    for j in range(J - 1):
        s = v0 + j + 4
        nxt = []
        for r in cands:
            for i in range(1 << s):
                m0 = r + i * M
                try:
                    tower_entries((1 << v0) * m0 - 1, v0, j + 2)
                    nxt.append(m0)
                except AssertionError:
                    continue
        M <<= s
        cands = sorted(nxt)
        if not (cands):
            raise AssertionError('tower lift railed')
    return cands[0], M


def leg_towers(c: Any, quick: bool) -> None:
    """Compute leg towers."""
    v0, J = 3, 6
    r, mod = build_tower_m0(v0, J)
    c.check(
        'tower lift: least mantissa m_0 = 3890461069 mod 2^46 '
        '(v0 = 3, J = 6, keep-all staged lift)',
        r == 3890461069 and mod == 1 << 46,
        f'm_0 = {r:d} mod 2^{mod.bit_length() - 1:d}',
    )
    members = [r]  # least member
    if not quick:
        members.append(r + ((1 << 177) // mod) * mod)  # ~2^180 lift
    ok_ent = ok_rec = ok_pd = ok_cp = ok_na = True
    for m0 in members:
        x0 = (1 << v0) * m0 - 1
        xs, entries = tower_entries(x0, v0, J)
        xs = xs + orbit(xs[-1], 6000, stop_at_one=False)[1:]
        ok_ent &= entries == [0, 4, 9, 15, 22, 30]
        for j in range(J - 1):
            yj, yj1 = xs[entries[j]] + 1, xs[entries[j + 1]] + 1
            vj, vj1 = v2(yj), v2(yj1)
            mj, mj1 = yj >> vj, yj1 >> vj1
            ok_rec &= mj1 * (1 << (vj1 + 1)) == 3**vj * mj + 1
        for j in range(J - 1):
            p, dj = entries[j], v0 + j
            ok_pd &= is_pd(xs[p])
            cp, kstar = c_p_beyond_climb(xs, p, dj)
            ok_cp &= cp == dj + 1 and kstar == entries[j + 1]
            if dj >= 3:
                ok_na &= (
                    cp <= 3 * dj - 5
                    and is_pd(xs[p + 1])
                    and phi(xs[p + 1]) < phi(xs[p])
                )
    c.check('tower entries at [0, 4, 9, 15, 22, 30] on every member', ok_ent)
    c.check(
        'tower hop recursion m_(j+1) 2^(v_(j+1)+1) = 3^(v_j) m_j '
        '+ 1 at every consecutive entry pair',
        ok_rec,
    )
    c.check('tower entries are pd', ok_pd)
    c.check(
        'C_p = d + 1 EXACTLY at every entry with realized '
        'successor, first attained at the next entry',
        ok_cp,
    )
    c.check(
        'DL-7 (repaired form realized): every depth->=3 entry has '
        'C_p <= 3d - 5, pd at p + 1, Phi undercut -- not a '
        'K-local anchor',
        ok_na,
    )


def leg_dl7_false(c: Any, quick: bool) -> None:
    """Compute leg dl7 false."""
    witnesses = [3175, 265319, 396391, 527463]
    lifts = [3175 + (1 << 25) * j for j in ((1,) if quick else (1, 5, 99))]
    ok_pref = ok_break = ok_cens = ok_anchor = True
    pinned = None
    for x0 in witnesses + lifts:
        xs = orbit(x0, 6000, stop_at_one=False)
        ok_pref &= (
            v_plus(xs[0]) == 3
            and all(xs[i] % 2 == 1 for i in (1, 2))
            and xs[3] % 2 == 0
            and xs[4] % 2 == 1
            and v_plus(xs[4]) == 4
            and all(xs[i] % 2 == 1 for i in (5, 6, 7))
            and xs[8] % 2 == 0
        )
        ok_break &= xs[9] % 2 == 1 and v_plus(xs[9]) >= 8
        c0, at = c_p_beyond_climb(xs, 0, 3)
        ok_cens &= c0 != 4 and at == 9
        pd_pref = [k for k in range(10) if xs[k] % 2 and is_pd(xs[k])]
        ok_anchor &= is_pd(x0) and all(phi(x0) <= phi(xs[k]) for k in pd_pref)
        if x0 == 3175:
            pinned = (xs[9], v_plus(xs[9]), c0)
    c.check(
        'DL-7 witnesses + 2-adic lifts: family-(A) prefix v0 = 3 '
        'realized (entries at 0 and 4, depths 3 and 4)',
        ok_pref,
        f'{len(witnesses) + len(lifts):d} members',
    )
    c.check(
        'the tower breaks at index 9 with a deep germ (v >= 8; '
        'the tower word demands depth 5 there -- attainment off '
        'the word, so the repaired hypothesis excludes these '
        'members)',
        ok_break,
    )
    c.check('census failure: C_0 != d + 1 = 4, supremum attained at the break', ok_cens)
    c.check(
        'entry 0 IS a K-local anchor at K = 9 (x_0 pd, Phi '
        'suffix-minimal over the prefix pd times) -- the '
        'unrepaired DL-7 conclusion fails, not just its bound',
        ok_anchor,
    )
    c.check(
        'pinned at 3175: x_9 = 13567, v(x_9) = 8, C_0 = 6',
        pinned == (13567, 8, 6),
        str(pinned),
    )


def leg_cascades(c: Any, quick: bool) -> None:
    """Compute leg cascades."""
    total, chains = 0, []
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        pd_win, anchors = climb_window(xs)
        k_top = pd_win[-1] if pd_win else 0
        aset = set(anchors)
        for p in anchors:
            d = v_plus(xs[p])
            if d < 2 or xs[p] < 13 or p + d - 1 > k_top:
                continue
            chain = [p]
            while True:
                d_i = v_plus(xs[chain[-1]])
                _, kstar = c_p_beyond_climb(xs, chain[-1], d_i)
                if (
                    kstar in aset
                    and v_plus(xs[kstar]) >= 2
                    and xs[kstar] >= 13
                    and kstar + v_plus(xs[kstar]) - 1 <= k_top
                    and kstar not in chain
                ):
                    chain.append(kstar)
                else:
                    break
            if len(chain) > 1:
                chains.append([v_plus(xs[q]) for q in chain])
            total += 1
    ok_esc = all(
        b >= -(-(5 * a - 2) // 3)
        for depths in chains
        for a, b in itertools.pairwise(depths)
    )
    c.check(
        'realized cascades: every consecutive pair of every '
        'realized chain escalates per DL-1 (vacuous if none: '
        'convergent windows favor undercuts -- stated loud)',
        ok_esc,
        f'{total:d} deep window anchors scanned, {len(chains):d} multi-hop chains at continuation-eligible counting',
    )
    ok_term = True
    table = []
    for h24 in (0, 24, 240, 2400) if quick else (0, 24, 240, 2400, 24000):
        for d0 in (2, 3, 5, 11):
            budget, d_i, n = h24, d0, 0
            while budget >= 0 and n < 10**4:
                budget += 31 - d_i
                d_i = -(-(5 * d_i - 2) // 3)
                n += 1
            table.append(n)
            m = n - 1
            ok_term &= n < 10**4 and 3 * (5**m - 3**m) * (d0 - 1) <= 2 * 3**m * (
                h24 + 31 * m
            )
    c.check(
        f'synthetic termination: every budget (24 H_0 up to {2400 if quick else 24000:d}) exhausts finitely under d <- ceil((5d-2)/3), budget <- budget + 31 - d, and the exact integer guard 3(5^m - 3^m)(d_0 - 1) <= 2 3^m (24 H_0 + 31m) holds at the last in-budget hop',
        ok_term,
        f'hop counts {min(table):d}..{max(table):d}',
    )


def leg_twin(c: Any, quick: bool) -> None:
    """Compute leg twin."""
    ok = True
    for t in (60,) if quick else (60, 179):
        x = (1 << t) + 1
        ym = x - 1
        for _ in range(t - 1):
            x2 = t_minus(x)
            ok &= 2 * (x2 - 1) == 3 * ym
            x, ym = x2, x2 - 1
        ok &= t_minus(x) % 2 == 0
    c.check(
        'twin transport: engineered members 2^t + 1, y_- '
        'multiplies by exactly 3/2 along the full climb, cash '
        'lands even',
        ok,
    )


# ------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    quick = args.quick
    c = Checker()
    leg_certificates(c)
    leg_d3_regression(c, quick)
    leg_dl2(c, quick)
    leg_hops(c, quick)
    leg_all_ones(c, quick)
    leg_towers(c, quick)
    leg_dl7_false(c, quick)
    leg_cascades(c, quick)
    leg_twin(c, quick)
    return c.finish()


if __name__ == '__main__':
    sys.exit(main())
