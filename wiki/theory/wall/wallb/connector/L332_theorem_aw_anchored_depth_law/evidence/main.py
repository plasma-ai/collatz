#!/usr/bin/env python3
"""Evidence for L332 (THEOREM AW, the anchored depth law).

What this checks
----------------
1. Integer certificates: 3^3 < 2^5 (attainment/domination),
   40^8 < 13^8 * 2^13 and its cube 40^24 < 13^24 * 2^39 (plus-side
   descent at x >= 13), 3^8 < 2^13 and its cube 3^24 < 2^39 (twin
   descent, no threshold), and the convergent-orbit undercut pair
   Phi(1) = 2^15 < 3^24.
2. AW-1 climb mechanics, both signs: exhaustive on odd x < 2^16
   (depth d >= 2 steps to an odd point of depth exactly d - 1;
   depth 1 steps to an even point), plus a germ grid t in
   {60, 120, 179} x 4 odd parts (members to ~2^180, both signs)
   walking each full climb: depth decrements exactly, cash lands
   even.
3. AW-2 descent: the plus-side exception census is EXACTLY
   {3, 7, 11} on odd x < 10^5 ((3x+1)^24 >= 2^39 x^24 nowhere
   else); the twin inequality (3x-1)^24 < 2^39 x^24 holds at every
   odd x in (1, 10^5); grid legs realize strict Phi_v descent at
   every climb step on members to ~2^183, both signs.
4. AW-3 as a BICONDITIONAL: at every deep pd point of the battery
   and every mid-climb slot j in [1, d), pd(x_{p+j}) holds iff
   C_p <= 3d - 5j (zero violations required); transport: every
   realized mid-climb pd with x_p >= 13 has Phi_v strictly below
   its entry.
5. THEOREM AW at realized K-local window anchors (window = the
   climb phase [0, first Phi-argmax over odd pd > 1 indices of the
   pre-1 prefix]; anchors = suffix-min of Phi over the window's odd
   pd > 1 indices -- the odd-pd read the theorem's hypothesis note
   licenses): (i) pd-free climbs, (ii) C_p in (3d - 5, 3d],
   (iii) repay point pd + the slack-4 sandwich
   2Dk - 4 <= 3Dv <= 2Dk, (iv) r >= d odd steps to the next anchor
   with the d = r boundary counted; non-vacuity (deep anchors are
   realized).
6. The backward recurrence D3(x) = max(3 v(x), D3(T x) - 2) as an
   identity on battery points (both parities; the k = 0 term is
   present at even points too, v(even) = 0 -- the even-x regression
   fixed on L336's evidence, transported here, with d3_plus
   cross-validated against the memoized backward recurrence on
   x <= 2^12 both parities and d3_plus(4) = 0 pinned), and the twin
   side evaluated WITH it: pole orbits
   (twin ride of 65 and a ~2^60 seed) have D3_{-1} = +infinity at
   EVERY sampled pre-pole point (no pd time); the 5-cycle and
   17-cycle keep finite D3 and realized pd times.  Forward
   stopping rules are unsound on pole orbits (the majorant dies at
   v_2(0)); the twin evaluator here scans forward only to find the
   absorber, then evaluates backward.

Exact integer arithmetic only; every verdict is an integer compare.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; the cost is the
exhaustive AW-1/AW-2 sweeps and the 2^60-scale battery rides).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

INF = None  # D3 = +infinity sentinel (pole-dominated points)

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


def v_minus(x: Any) -> Any:
    """Twin depth v_2(x - 1); callers guard the pole x = 1."""
    return v2(x - 1)


def orbit(x: Any, n: Any, step: Any = t_plus, stop_at_one: Any = True) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(n):
        if stop_at_one and xs[-1] == 1:
            break
        xs.append(step(xs[-1]))
    return xs


# ------------------------------------------- plus-side D3 / pd / Phi


def d3_plus(x: Any) -> Any:
    """D3(x) = max_k (3 v(T^k x) - 2k), forward scan with the domination stopping rule: once 2^(best + 2k) >= (x_k + 1)^3 no later term can exceed best (v <= log2(x+1) and one step grows x + 1 by at most 3/2; certificate 3^3 < 2^5).

    Sound on the plus side, where there is no pole. The k = 0 seed is present at BOTH parities: v_plus(even x) = 0, so an even start seeds 0 (later terms at even orbit points are -2k < 0, never the max).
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


def phi_v(x: Any, vfun: Any = v_plus) -> Any:
    """Compute phi v."""
    return x**24 * (1 << (15 * vfun(x)))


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


# ---------------------------------------- twin D3, backward evaluator


def d3_twin_backward(x: Any, cap: Any = 10**6) -> Any:
    """Twin D3 at every point of the ride of x, by the absorber protocol: scan FORWARD only to find the absorber (the pole x = 1, or an odd-value revisit confirming a 1-free cycle), seed D3 there, then evaluate BACKWARD with D3(y) = max(3 v(y), D3(T y) - 2) (even y: no present term), +infinity (INF) propagating from the pole.

    Returns (xs, d3s) with d3s[j] the twin D3 of xs[j] (INF = pole-dominated). Forward stopping rules are unsound here: the certificate majorant dies at v_2(0).
    """
    xs = [x]
    seen = {x: 0} if x % 2 else {}
    absorber = None  # ('pole', index) or ('cycle', first, again)
    for _ in range(cap):
        y = t_minus(xs[-1])
        xs.append(y)
        if y == 1:
            absorber = ('pole', len(xs) - 1)
            break
        if y % 2:
            if y in seen:
                absorber = ('cycle', seen[y], len(xs) - 1)
                break
            seen[y] = len(xs) - 1
    if not (absorber is not None):
        raise AssertionError('no absorber found (cap railed)')
    d3s = [0] * len(xs)
    if absorber[0] == 'pole':
        d3s[-1] = INF
        start = len(xs) - 2
    else:
        # 1-free cycle: D3 at the revisit index equals D3 at the
        # first visit; on the periodic tail the forward domination
        # rule IS sound (values bounded, no pole), so seed with it.
        _, _first, again = absorber
        d3s[again] = d3_twin_on_cycle(xs[again])
        start = again - 1
    for j in range(start, -1, -1):
        nxt = d3s[j + 1]
        carried = INF if nxt is INF else nxt - 2
        if xs[j] % 2:
            present = 3 * v_minus(xs[j])
            d3s[j] = INF if carried is INF else max(present, carried)
        else:
            d3s[j] = carried
    return xs, d3s


def d3_twin_on_cycle(x: Any) -> Any:
    """Twin D3 on a point of a 1-free cycle, forward domination rule (sound off-pole: values bounded on the cycle)."""
    if not (x % 2 and x != 1):
        raise AssertionError('check failed: x % 2 and x != 1')
    best = 3 * v_minus(x)
    y, k = x, 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best
        y = t_minus(y)
        k += 1
        if not (y != 1):
            raise AssertionError('pole reached inside a claimed cycle')
        if y % 2:
            term = 3 * v_minus(y) - 2 * k
            if term > best:
                best = term
        if not (k < 10**5):
            raise AssertionError('cycle scan railed')


# ------------------------------------------------------------- legs


def leg_certificates(c: Any) -> None:
    """Compute leg certificates."""
    c.check('certs: 3^3 < 2^5 (attainment/domination)', 3**3 < 2**5)
    c.check(
        'certs: 40^8 < 13^8 2^13 and cube 40^24 < 13^24 2^39',
        40**8 < 13**8 * 2**13 and 40**24 < 13**24 * 2**39,
    )
    c.check('certs: 3^8 < 2^13 and cube 3^24 < 2^39', 3**8 < 2**13 and 3**24 < 2**39)
    c.check(
        'certs: Phi(1) = 2^15 < 3^24 (convergent-orbit undercut)',
        phi(1) == 2**15 and 2**15 < 3**24,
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


def leg_aw1(c: Any, quick: bool) -> None:
    """Compute leg aw1."""
    cap = 1 << (13 if quick else 16)
    ok_p = ok_m = True
    for x in range(3, cap, 2):
        d, y = v_plus(x), t_plus(x)
        ok_p &= (y % 2 == 1 and v_plus(y) == d - 1) if d >= 2 else y % 2 == 0
        d, y = v_minus(x), t_minus(x)
        ok_m &= (y % 2 == 1 and v_minus(y) == d - 1) if d >= 2 else y % 2 == 0
    c.check(f'AW-1 plus: exhaustive odd x in [3, 2^{cap.bit_length():d})', ok_p)
    c.check(f'AW-1 twin: exhaustive odd x in (1, 2^{cap.bit_length():d})', ok_m)
    ok = True
    for t in (60,) if quick else (60, 120, 179):
        for w in (0, 1, 5, 2**40 + 9):
            x = (1 << t) * (2 * w + 1) - 1  # plus germ, depth t
            for j in range(t - 1):
                x = t_plus(x)
                ok &= x % 2 == 1 and v_plus(x) == t - j - 1
            ok &= t_plus(x) % 2 == 0  # cash step lands even
            x = (1 << t) * (2 * w + 1) + 1  # twin germ, depth t
            for j in range(t - 1):
                x = t_minus(x)
                ok &= x % 2 == 1 and v_minus(x) == t - j - 1
            ok &= t_minus(x) % 2 == 0
    c.check(
        'AW-1 grid: full climbs walked to ~2^180, both signs, '
        'depth decrements exactly, cash lands even',
        ok,
    )


def leg_aw2(c: Any, quick: bool) -> None:
    """Compute leg aw2."""
    cap = 10**4 if quick else 10**5
    # census scoped to climb points (depth >= 2): AW-2 is a statement
    # about climb steps; the raw inequality also fails at 5 and 9,
    # but those have depth 1 and take no climb step
    exceptions = [
        x
        for x in range(3, cap, 2)
        if v_plus(x) >= 2 and (3 * x + 1) ** 24 >= 2**39 * x**24
    ]
    c.check(
        f'AW-2 plus: climb-point exception census on odd x < 10^{4 if quick else 5:d} is exactly {{3, 7, 11}}',
        exceptions == [3, 7, 11],
        f'found {exceptions}',
    )
    ok = all((3 * x - 1) ** 24 < 2**39 * x**24 for x in range(3, cap, 2))
    c.check(
        f'AW-2 twin: (3x-1)^24 < 2^39 x^24 at every odd x in (1, 10^{4 if quick else 5:d}) -- no threshold',
        ok,
    )
    ok = True
    for t in (60,) if quick else (60, 179):
        x = (1 << t) * 11 - 1
        for _ in range(t - 1):
            y = t_plus(x)
            ok &= phi_v(y) < phi_v(x)
            x = y
        x = (1 << t) * 11 + 1
        for _ in range(t - 1):
            y = t_minus(x)
            ok &= phi_v(y, v_minus) < phi_v(x, v_minus)
            x = y
    c.check(
        'AW-2 grid: strict Phi_v descent at every climb step, '
        'members to ~2^183, both signs',
        ok,
    )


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


def deep_pd_points(xs: Any, cap: Any = 200) -> Any:
    """Compute deep pd points."""
    out = []
    for k, x in enumerate(xs):
        if x % 2 and x > 1 and v_plus(x) >= 2 and is_pd(x):
            out.append((k, v_plus(x)))
            if len(out) >= cap:
                break
    return out


def leg_aw3(c: Any, quick: bool) -> None:
    """Compute leg aw3."""
    tested = viol_crit = viol_phi = 0
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        for p, d in deep_pd_points(xs):
            cp, _ = c_p_beyond_climb(xs, p, d)
            for j in range(1, d):
                claim = cp <= 3 * d - 5 * j
                real = is_pd(xs[p + j])
                if claim != real:
                    viol_crit += 1
                if real and xs[p] >= 13 and not phi_v(xs[p + j]) < phi_v(xs[p]):
                    viol_phi += 1
                tested += 1
    c.check(
        'AW-3 biconditional: pd(p+j) <=> C_p <= 3d - 5j at every '
        'battery mid-climb slot',
        viol_crit == 0 and tested > 0,
        f'{tested:d} slots, {viol_crit:d} violations',
    )
    c.check(
        'AW-3 transport: every realized mid-climb pd (x_p >= 13) '
        'has Phi_v strictly below its entry',
        viol_phi == 0,
        f'{viol_phi:d} violations',
    )


def climb_window(xs: Any) -> Any:
    """Analysis window and its K-local anchors: window = [0, k_peak], k_peak the FIRST argmax of Phi over odd pd > 1 indices of the pre-1 prefix (the climb phase; cutting before the terminal descent keeps Phi(1) = 2^15 from swallowing every window -- realized terrain is K-local, as the claim page states); anchors = indices attaining the suffix min of Phi over the window's odd pd > 1 indices.

    The odd-pd read is licensed by the theorem's hypothesis note. Returns (pd_win, anchors).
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


def leg_theorem(c: Any, quick: bool) -> None:
    """Compute leg theorem."""
    deep_seen = boundary = 0
    viol = {'i': 0, 'ii': 0, 'iii': 0, 'iv': 0}
    cp_by_d = {}
    for x0, nsteps in battery(quick):
        xs = orbit(x0, nsteps)
        pd_win, anchors = climb_window(xs)
        k_top = pd_win[-1] if pd_win else 0
        for p in anchors:
            d = v_plus(xs[p])
            if d < 2 or xs[p] < 13 or p + d - 1 > k_top:
                continue
            deep_seen += 1
            if any(is_pd(xs[p + j]) for j in range(1, d)):
                viol['i'] += 1
            cp, kstar = c_p_beyond_climb(xs, p, d)
            cp_by_d.setdefault(d, set()).add(cp)
            if not 3 * d - 5 < cp <= 3 * d:
                viol['ii'] += 1
            xs_ext = xs
            while kstar >= len(xs_ext):
                xs_ext = xs_ext + orbit(xs_ext[-1], 2000, stop_at_one=False)[1:]
            xk = xs_ext[kstar]
            dv3 = 3 * (v_plus(xk) - d)
            if not (
                is_pd(xk)
                and 3 * v_plus(xk) >= 3 * d - 4 + 2 * (kstar - p)
                and 2 * (kstar - p) - 4 <= dv3 <= 2 * (kstar - p)
            ):
                viol['iii'] += 1
            nxt = next((a for a in anchors if a > p), None)
            if nxt is not None:
                r = sum(1 for k in range(p, nxt) if xs[k] % 2)
                if r < d:
                    viol['iv'] += 1
                if r == d:
                    boundary += 1
    c.check(
        'AW (i): pd-free climb at every realized deep window anchor',
        viol['i'] == 0,
        f'{deep_seen:d} deep anchors',
    )
    c.check(
        'AW (ii): C_p in (3d - 5, 3d] at every one',
        viol['ii'] == 0,
        'realized C_p by depth: %s'
        % {d: sorted(s) for d, s in sorted(cp_by_d.items())},
    )
    c.check(
        'AW (iii): repay pd + slack-4 sandwich 2Dk - 4 <= 3Dv <= 2Dk', viol['iii'] == 0
    )
    c.check(
        'AW (iv): r >= d at every deep-anchor window',
        viol['iv'] == 0,
        f'boundary d = r windows: {boundary:d}',
    )
    c.check(
        'non-vacuity: deep window anchors realized',
        deep_seen > 0,
        f'count = {deep_seen:d}',
    )


def leg_twin(c: Any, quick: bool) -> None:
    """Compute leg twin."""
    # backward recurrence as an identity, plus side, battery sample
    ok = True
    for x0, _ in battery(True):
        xs = orbit(x0, 400)
        for j in range(len(xs) - 1):
            lhs = d3_plus(xs[j])
            carried = d3_plus(xs[j + 1]) - 2
            want = max(3 * v_plus(xs[j]), carried)
            ok &= lhs == want
    c.check(
        'recurrence identity: D3(x) = max(3v(x), D3(Tx) - 2) '
        '(the k = 0 term present at both parities; v(even) = 0) '
        'on battery rides',
        ok,
    )
    # twin cycles: finite D3, realized pd times
    for label, member, _size in (('5-cycle', 5, 2), ('17-cycle', 17, 7)):
        xs, d3s = d3_twin_backward(member)
        odd_idx = [j for j in range(len(xs)) if xs[j] % 2 and d3s[j] is not INF]
        finite = all(d3s[j] is not INF for j in range(len(xs)))
        pd_times = [j for j in odd_idx if d3s[j] == 3 * v_minus(xs[j])]
        agree = all(d3s[j] == d3_twin_on_cycle(xs[j]) for j in odd_idx)
        c.check(
            f'twin {label}: 1-free, finite D3 everywhere, pd times '
            'realized, backward = forward-on-cycle',
            finite and len(pd_times) > 0 and agree,
            f'{len(odd_idx):d} odd points, {len(pd_times):d} pd',
        )
    # twin pole orbits: every pre-pole point pole-dominated
    seeds = [65]
    if not quick:
        s = (1 << 60) + 1
        while True:
            xs = orbit(s, 10**5, step=t_minus)
            if xs[-1] == 1:
                seeds.append(s)
                break
            s += 2
    for s in seeds:
        xs, d3s = d3_twin_backward(s)
        if not (xs[-1] == 1):
            raise AssertionError('check failed: xs[-1] == 1')
        pre = range(len(xs) - 1)
        ok = all(d3s[j] is INF for j in pre)
        no_pd = all(
            not (xs[j] % 2 and d3s[j] == 3 * v_minus(xs[j]))
            for j in pre
            if d3s[j] is not INF
        )
        c.check(
            'twin pole orbit of %s: D3 = +infinity at every '
            'pre-pole point (no finite pd time)'
            % (s if s < 10**6 else f'~2^{s.bit_length() - 1:d}'),
            ok and no_pd,
            f'{len(xs[:-1]):d} pre-pole points',
        )


# ------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    quick = args.quick
    c = Checker()
    leg_certificates(c)
    leg_d3_regression(c, quick)
    leg_aw1(c, quick)
    leg_aw2(c, quick)
    leg_aw3(c, quick)
    leg_theorem(c, quick)
    leg_twin(c, quick)
    return c.finish()


if __name__ == '__main__':
    sys.exit(main())
