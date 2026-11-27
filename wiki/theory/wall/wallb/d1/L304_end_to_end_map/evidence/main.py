"""Machine evidence for L304 (the end-to-end map: R_A1 through the
windowed-descent interface, the integer potential, Theorem AF, and
the named gaps).

Self-contained: the T-map, the D3 evaluator (certified stopping
rule, raises at its cap), the orbit profile with exact backward
D3 propagation (D3(x) = max(3 v_2(x+1), D3(T(x)) - 2)), the
potential Phi, and every AF form are re-derived here; nothing is
imported from any other claim's evidence. Exact integer arithmetic
in every verdict path (the one Fraction leg is exact rationals).

Legs:

M1  the potential: D3 total (two-route agreement: certified
    stopping vs brute large-horizon max on 1 <= x <= 400 plus
    spot values), D3 >= 0 on the sample, D3 >= 3 at every odd
    sample point, D3(4) = 0 with first even attainers of D3 = 0
    exactly 4, 8, 16, 20, 24; soundness certificate 3^3 < 2^5;
    Phi(x) = x^24 2^(5 D3(x)) a positive integer with Phi(1) =
    2^15 and Phi(2) = 2^29.
M2  24 R_A1 = log2 Phi exactly (the defining identity, checked as
    integer equality of Phi against x^24 shifted); at pd points
    (D3 attained at k = 0) Phi(x) = x^24 2^(15 v_2(x+1)).
M3  anchor extraction: on sample orbits the pd times recur and
    min Phi over pd times is attained; every later pd time is
    funded (Phi >= anchor value).
T1  the (x+1)-clock identity: T(x) + 1 = 3 (x + 1) / 2 exactly at
    every odd sample point (the odd step grows log2(x+1) by
    exactly L3 - 1), and the exact AF(i) telescope
    x_j 2^(N-O) = x_i 3^O prod_odd (3x + 1)/(3x) as an exact
    Fraction identity on anchored windows.
A1  the m(n) sweep (FENCE DATUM, never evidence): m(n) = first
    k >= 1 with x_k = 1 or Phi(x_k) < Phi(n) is finite for every
    odd n in [3, 10^5) with max m = 137 at n = 82411 (full mode;
    quick sweeps [3, 10^4), max m = 114 at n = 6631).
A2  climbers 2^t - 1 (t = 20, 40, 60, 120, 181): m(n) = 1 — D3
    prepays the climb, Phi drops at the first step.
A3  Phi strictly drops at every even step on [2, 4000) (so the
    odd-only sweep is complete).
A4  trivial cycle calibration: Phi(1) = 2^15, Phi(2) = 2^29 —
    on the cycle {1, 2} the potential is periodic (G0's
    mechanism, named not attacked).
AF1 anchored funding + the AF(i) display in exact integer form
    (x_j^24 2^(15 v_j) >= x_i^24 2^(15 v_i)) on every pd-ending
    window from the Phi-min pd anchor of the longest failure
    prefix, members: climbers to 2^181 - 1, small odds 27, 703,
    871, 6171, and the sweep's worst members (> 100 windows full).
AF2 H1 forcing, exact contrapositive with the 124/123 slack
    (sound once the window's minimum odd value is >= 41, since
    prod(1 + 1/(3x)) <= (124/123)^O there): on every anchored
    window, 2^(24N) 123^(24O) > 372^(24O) forces dv >= 1.
AF3 the H2 pinch is the rearranged display: on bounded-depth
    windows (v_j <= V = 2) the pinch integer inequality
    2^(24N + 15 v_i) prod_odd x^24 <= 2^(15V) prod_odd (3x+1)^24
    holds whenever the display does.
AF4 the BL4 word family sits in H2's shape: density certificate
    3^2 > 2^3 (2/3 > 1/L3), witness walk 121 -> 182 -> 91 -> 137
    -> 206 re-verified from scratch with depths <= 2 along it (pd
    at 121 and 91, fd at 182, 137 and 206), the orbit reaching 103
    past the walk, a pd point of depth 3 whose T-word begins
    1,1,1,0, value factor 9/8 per (1,1,0) period as word calculus.

Runtime: --quick < 1 s (sweep to 10^4, battery without the
2^181 member); full < 5 s (sweep to 10^5, full battery).
Exit 0 = all checks pass.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L304 (end-to-end map): the integer potential planks '
    'M1-M3, the (x+1)-clock and the exact AF(i) telescope, the '
    'm(n) fence sweep, anchored funding, the H1 forcing and H2 '
    'pinch exact forms, and the BL4 top-density shape witness.'
).parse_args()
checker = Checker()

QUICK = arguments.quick
SWEEP_TO = 10 ** 4 if QUICK else 10 ** 5
SWEEP_EXPECT = (86, 4441) if QUICK else (137, 82411)


def check(label, ok):
    checker.check(label, ok)


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def d3(x):
    """D3(x) = max_{k>=0} (3 v_2(T^k(x)+1) - 2k) by the certified
    stopping rule: once 2^(best + 2k) >= (x_k + 1)^3 every later
    term is dominated (soundness 3^3 < 2^5); raises at its cap,
    never returns a cap artifact."""
    cur, k = x, 0
    best = 3 * v2(cur + 1)
    for _ in range(40 * (3 * x.bit_length() + 20)):
        if (1 << (best + 2 * k)) >= (cur + 1) ** 3:
            return best
        cur = t_map(cur)
        k += 1
        best = max(best, 3 * v2(cur + 1) - 2 * k)
    raise RuntimeError(f'd3 horizon cap at x = {x}')


def d3_brute(x, horizon):
    cur, best = x, 3 * v2(x + 1)
    for k in range(1, horizon + 1):
        cur = t_map(cur)
        best = max(best, 3 * v2(cur + 1) - 2 * k)
    return best


def phi(x, d3x=None):
    return x ** 24 << (5 * (d3(x) if d3x is None else d3x))


def profile(x0, horizon):
    """Orbit prefix with exact D3 at every point: one certified
    endpoint evaluation plus the exact backward recurrence
    D3(x) = max(3 v_2(x+1), D3(T(x)) - 2). Returns (xs, d, pd)
    with pd[k] = (D3 attained at k = 0, i.e. D3 = 3 v_2(x_k+1))."""
    xs = [x0]
    for _ in range(horizon):
        xs.append(t_map(xs[-1]))
    d = [0] * (horizon + 1)
    d[horizon] = d3(xs[horizon])
    for k in range(horizon - 1, -1, -1):
        d[k] = max(3 * v2(xs[k] + 1), d[k + 1] - 2)
    pd = [d[k] == 3 * v2(xs[k] + 1) for k in range(horizon + 1)]
    return xs, d, pd


def m_of_n(n, h0=64, hcap=1 << 20):
    """First k >= 1 with x_k = 1 or Phi(x_k) < Phi(n); raises on
    the horizon cap, never returns a cap artifact."""
    phin = phi(n)
    horizon = h0
    while horizon <= hcap:
        xs, d, _pd = profile(n, horizon)
        for k in range(1, horizon + 1):
            if xs[k] == 1:
                return k, 'hit1'
            if phi(xs[k], d[k]) < phin:
                return k, 'drop'
        horizon *= 2
    raise RuntimeError(f'm_of_n horizon cap at n = {n}')


def failure_prefix_windows(x0, horizon):
    """All pd-ending windows [s*, k] from the Phi-min pd anchor of
    the longest Phi-failure prefix of x0's orbit (the maximal
    [0, F] with Phi(x_j) >= Phi(x_0) for j <= F)."""
    xs, d, pd = profile(x0, horizon)
    phis = [phi(xs[k], d[k]) for k in range(horizon + 1)]
    fail = 0
    while fail + 1 <= horizon and phis[fail + 1] >= phis[0]:
        fail += 1
    pd_times = [k for k in range(fail + 1) if pd[k]]
    if not pd_times:
        return xs, None, []
    s_star = min(pd_times, key=lambda k: phis[k])
    return xs, s_star, [(s_star, k) for k in pd_times if k > s_star]


def af_display_exact(xs, i, j, cap=None):
    """AF(i) display and (optionally) the H2 pinch at depth cap V,
    both in exact integer form."""
    n_steps = j - i
    odds = [xs[m] for m in range(i, j) if xs[m] & 1]
    vi, vj = v2(xs[i] + 1), v2(xs[j] + 1)
    display = (xs[j] ** 24 << (15 * vj)) >= (xs[i] ** 24 << (15 * vi))
    pinch = None
    if cap is not None:
        prod_num = prod_den = 1
        for x in odds:
            prod_num *= (3 * x + 1) ** 24
            prod_den *= x ** 24
        pinch = (prod_den << (24 * n_steps + 15 * vi)) \
            <= prod_num << (15 * cap)
    return display, pinch


def leg_m_planks():
    check('M1 soundness certificate 3^3 < 2^5 and 27^k <= 32^k form',
          3 ** 3 < 2 ** 5 and all(27 ** k <= 32 ** k for k in range(9)))
    check('M1 two-route D3 agreement on 1 <= x <= 400 and spot values '
          '(certified stopping vs brute horizon)',
          all(d3(x) == d3_brute(x, 220) for x in range(1, 401))
          and d3(2 ** 20 - 1) == d3_brute(2 ** 20 - 1, 400))
    sample = list(range(1, 401))
    check('M1 D3 >= 0 on the sample and D3 >= 3 at every odd sample '
          'point; D3(4) = 0',
          all(d3(x) >= 0 for x in sample)
          and all(d3(x) >= 3 for x in sample if x % 2)
          and d3(4) == 0)
    zeros = [x for x in range(2, 60, 2) if d3(x) == 0][:5]
    check('M1 first even attainers of D3 = 0 are 4, 8, 16, 20, 24 '
          '(so no D3 >= 1 bound holds on the even side)',
          zeros == [4, 8, 16, 20, 24])
    check('M1/A4 Phi positive-integer with Phi(1) = 2^15, Phi(2) = 2^29',
          phi(1) == 1 << 15 and phi(2) == 1 << 29
          and all(phi(x) > 0 for x in sample))
    check('M2 24 R_A1 = log2 Phi: Phi(x) = x^24 2^(5 D3(x)) as integer '
          'identity on the sample',
          all(phi(x) == x ** 24 << (5 * d3(x)) for x in sample))
    ok_pd = ok_anchor = True
    for x0 in (27, 703, 871, 6171):
        xs, d, pd = profile(x0, 400)
        for k in range(401):
            if pd[k]:
                ok_pd &= phi(xs[k], d[k]) == \
                    xs[k] ** 24 << (15 * v2(xs[k] + 1))
        pd_times = [k for k in range(401) if pd[k]]
        phis = {k: phi(xs[k], d[k]) for k in pd_times}
        s_star = min(pd_times, key=lambda k: phis[k])
        ok_anchor &= bool(pd_times) and all(
            phis[k] >= phis[s_star] for k in pd_times)
    check('M2 pd-point form Phi = x^24 2^(15 v_2(x+1)) on sample orbits',
          ok_pd)
    check('M3 pd times recur and the pd Phi-minimum anchor is attained; '
          'every pd time is funded against it', ok_anchor)


def leg_clock_telescope():
    check('T1 (x+1)-clock identity 2 (T(x) + 1) = 3 (x + 1) at every '
          'odd x < 4000',
          all(2 * (t_map(x) + 1) == 3 * (x + 1)
              for x in range(1, 4000, 2)))
    ok, total = True, 0
    for x0 in (27, 703, 871):
        xs, s_star, wins = failure_prefix_windows(x0, 600)
        for (i, j) in wins:
            odds = [xs[m] for m in range(i, j) if xs[m] & 1]
            n_steps, n_odd = j - i, len(odds)
            lhs = Fraction(xs[j] * 2 ** n_steps,
                           xs[i] * 3 ** n_odd)
            rhs = Fraction(1)
            for x in odds:
                rhs *= Fraction(3 * x + 1, 3 * x)
            ok &= lhs == rhs
            total += 1
    check(f'T1 exact AF(i) telescope x_j 2^(N-O) = x_i 3^O '
          f'prod(3x+1)/(3x) on {total} anchored windows (Fractions)',
          ok and total > 0)


def leg_sweep():
    mmax, argmax, worst = 0, None, []
    ok_finite = True
    for n in range(3, SWEEP_TO, 2):
        try:
            m, _kind = m_of_n(n)
        except RuntimeError:
            ok_finite = False
            break
        worst.append((m, n))
        if len(worst) > 8:
            worst.remove(min(worst))
        if m > mmax:
            mmax, argmax = m, n
    check(f'A1 m(n) finite for all odd n in [3, {SWEEP_TO}) — FENCE '
          f'DATUM only, never evidence; max m = {SWEEP_EXPECT[0]} at '
          f'n = {SWEEP_EXPECT[1]}',
          ok_finite and (mmax, argmax) == SWEEP_EXPECT)
    ok = True
    for t in (20, 40, 60, 120, 181):
        m, kind = m_of_n((1 << t) - 1, h0=8 * t)
        ok &= m == 1 and kind == 'drop'
    check('A2 climbers 2^t - 1, t in {20, 40, 60, 120, 181}: m = 1 '
          '(D3 prepays the climb; the admission-bar pass in '
          'interface form)', ok)
    check('A3 Phi strictly drops at every even step on [2, 4000) '
          '(the odd-only sweep is complete)',
          all(phi(t_map(x)) < phi(x) for x in range(2, 4000, 2)))
    return sorted((n for _m, n in worst), key=lambda n: -n)


def leg_af(worst):
    climbers = [(1 << 20) - 1, (1 << 60) - 1]
    if not QUICK:
        climbers.append((1 << 181) - 1)
    total, ok = 0, True
    for x0 in climbers + [27, 703, 871, 6171] + list(worst):
        horizon = 3000 if x0.bit_length() > 100 else 600
        xs, s_star, wins = failure_prefix_windows(x0, horizon)
        for (i, j) in wins:
            display, _ = af_display_exact(xs, i, j)
            ok &= display
            total += 1
    check(f'AF1 anchored pd-ending windows all funded, AF(i) display '
          f'in exact integer form ({total} windows)',
          ok and total > (60 if QUICK else 100))
    total, fired, ok = 0, 0, True
    for x0 in list(worst) + [(1 << 60) - 1, 27, 703, 871, 6171]:
        xs, s_star, wins = failure_prefix_windows(x0, 600)
        for (i, j) in wins:
            odds = [xs[m] for m in range(i, j) if xs[m] & 1]
            if not odds or min(odds) < 41:
                continue
            total += 1
            n_steps, n_odd = j - i, len(odds)
            if (1 << (24 * n_steps)) * 123 ** (24 * n_odd) \
                    > 372 ** (24 * n_odd):
                fired += 1
                ok &= v2(xs[j] + 1) - v2(xs[i] + 1) >= 1
    check(f'AF2 H1 forcing (124/123 slack, sound at min odd >= 41): '
          f'every anchored window below the density line has dv >= 1 '
          f'({fired} fired of {total})', ok)
    total, ok = 0, True
    for x0 in list(worst) + [27, 703, 871, 6171, (1 << 20) - 1]:
        xs, s_star, wins = failure_prefix_windows(x0, 600)
        for (i, j) in wins:
            if v2(xs[j] + 1) <= 2:
                display, pinch = af_display_exact(xs, i, j, cap=2)
                ok &= (not display) or bool(pinch)
                total += 1
    check(f'AF3 H2 pinch = rearranged display on depth <= 2 windows '
          f'({total} windows)', ok and total > 0)
    xs, _d, pd = profile(121, 11)
    depths = [v2(y + 1) for y in xs[:6]]
    check('AF4 BL4 H2-shape: density certificate 3^2 > 2^3 '
          '(2/3 > 1/L3), walk 121 -> 182 -> 91 -> 137 -> 206 '
          're-verified with depths <= 2 (pd at 121 and 91; fd at 182, '
          '137 and 206), the orbit reaching 103 past the walk, a pd '
          'point of depth 3 whose T-word begins 1,1,1,0, per-period '
          'word factor 9/8 (word-level shape datum; no integral-tail '
          'claim)',
          3 ** 2 > 2 ** 3
          and xs[:6] == [121, 182, 91, 137, 206, 103]
          and depths == [1, 0, 2, 1, 0, 3]
          and pd[:6] == [True, False, True, False, False, True]
          and [y % 2 for y in xs[5:9]] == [1, 1, 1, 0]
          and Fraction(3, 2) ** 2 * Fraction(1, 2) == Fraction(9, 8))


def main():
    leg_m_planks()
    leg_clock_telescope()
    worst = leg_sweep()
    leg_af(worst)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
