#!/usr/bin/env python3
"""Exact integer, Fraction, and 800-bit flint.arb verification suite for L13764.

Verifies:
  1. Clause (a): Virtual-shell domain control (H = 101/100), exact ramp-box
     interval test, and direct first-hit minimality of the Farey mediant search.
  2. Clause (b): Cyclic difference-inequality duality through length 6 (with
     multi-wrap clocks), and sharp parametric geometric-ramp thresholds at
     H_0 = 143/2, mu = 1.40117 under both (theta - 1) and 117/200:
     125/138 for 1/(3 x_0 + 1) and 188/196 for 2^(-100).
  3. Clause (c): Flat height-143/2 family (states 167-170, sharp cap 15 < 106/7,
     negative control at rise 16, exact first lengths for both tolerances) and
     lower-product inequality 1/(3 x_0 + 1) <= ln(1 + 1/(3 x_0)).
  4. Clause (d): Complete check of frozen assets/c8_witness.json (278 phases,
     17,330 clock / 1,284 matrix / 525 pair comparisons, ramp falsification at
     (2, 72, 84), exact atanh + 800-bit flint.arb gap and 5.531e12..5.532e12
     violation factor), both literal and kappa_277 = 2 projected rise intervals
     with tight dual paths, and determinant-1 optimality over the ENTIRE
     unrestricted frozen height sum sum_(j=0)^277 floor(H_j).
"""

from __future__ import annotations

import json
import pathlib
import time
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor, gcd

from flint import arb, ctx

from tools import Checker, evidence_parser

ASSETS_PATH = pathlib.Path(__file__).resolve().parent / 'assets' / 'c8_witness.json'

ctx.prec = 800
LN2 = arb(2).log()
LN3 = arb(3).log()
THETA = LN3 / LN2


def frac_to_arb(x: Q) -> arb:
    """Convert exact Fraction to certified flint.arb ball."""
    return arb(x.numerator) / x.denominator


def unique_int(z: arb) -> int:
    """Extract uniquely certified integer from flint.arb ball."""
    v = z.unique_fmpz()
    if v is None:
        msg = f'ambiguous integer enclosure: {z}'
        raise RuntimeError(msg)
    return int(v)


def first_gap(eps: arb) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return (U, L) with U_P L_K - U_K L_P = 1 and least U_K hitting 0 < gap < eps."""
    lo, up = (1, 1), (2, 1)
    while arb(up[0]) * LN2 - arb(up[1]) * LN3 > eps:
        if up[0] * lo[1] - up[1] * lo[0] != 1:
            msg = 'unimodular determinant invariant failed'
            raise RuntimeError(msg)
        mid = (lo[0] + up[0], lo[1] + up[1])
        gap = arb(mid[0]) * LN2 - arb(mid[1]) * LN3
        if gap > 0:
            up = mid
        elif gap < 0:
            lo = mid
        else:
            msg = f'ambiguous mediant sign at {mid}'
            raise RuntimeError(msg)
    gap_u = arb(up[0]) * LN2 - arb(up[1]) * LN3
    if not (bool(gap_u > 0) and bool(gap_u < eps)):
        msg = f'first_gap target check failed at {up}'
        raise RuntimeError(msg)
    return up, lo


def sharp_ramp_thresholds(eps: arb, slope_coeff: arb) -> tuple[int, int, int, int]:
    """Compute exact (first_m, every_m_from, grid_m, grid_q) for H_0 = 143/2, mu = 1.40117."""
    delta = eps / LN2
    t = THETA
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    while arb(q1) * delta <= 3:
        a = unique_int(t.floor())
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        t = 1 / (t - a)
    if gcd(p1, q1) != 1 or not bool(abs(THETA * q1 - p1) * q1 < 1):
        msg = 'grid convergent certificate failed'
        raise RuntimeError(msg)

    up, lo = first_gap(eps)
    eu = arb(up[0]) - THETA * up[1]
    el = arb(lo[0]) - THETA * lo[1]

    h_cur = Q(143, 2)
    mu = Q(140117, 100000)
    low = high = 2
    m = 1
    boxes: list[tuple[int, int, int]] = []
    while high - low + 1 < q1:
        boxes.append((m, low, high))
        r = max(
            2, unique_int(((frac_to_arb(h_cur * (mu - 1)) + 1) / slope_coeff).ceil())
        )
        if r > floor(h_cur):
            msg = f'empty ramp box at m={m}'
            raise RuntimeError(msg)
        low += r
        high += floor(h_cur)
        h_cur *= mu
        m += 1

    cap = boxes[-1][2]
    a_max = unique_int((arb(lo[1]) * delta - arb(cap) * el).ceil())
    b_min = unique_int((-arb(up[1]) * delta).floor())
    b_max = unique_int((arb(cap) * eu).ceil())
    hits: set[int] = set()
    for a in range(1, a_max + 1):
        for b in range(b_min, b_max + 1):
            p_val = a * up[0] + b * lo[0]
            k_val = a * up[1] + b * lo[1]
            if not (1 <= k_val <= cap):
                continue
            gap = arb(p_val) * LN2 - arb(k_val) * LN3
            if gap > 0 and gap < eps:
                hits.add(k_val)
            elif not (bool(gap < 0) or bool(gap > eps)):
                msg = f'unresolved boundary at ({p_val}, {k_val})'
                raise RuntimeError(msg)

    succeeds = [any(lo_k <= k <= hi_k for k in hits) for _, lo_k, hi_k in boxes]
    first_m = next((i + 1 for i, ok in enumerate(succeeds) if ok), m)
    last_fail = max((i + 1 for i, ok in enumerate(succeeds) if not ok), default=0)
    return first_m, last_fail + 1, m, q1


def check_clause_a_domain_and_farey(chk: Checker) -> None:
    """Verify domain counterexample, small rational ramp intervals, and Farey minimality."""
    ok_dom = bool((arb(2) ** (arb(101) / 100) - 1) < 2)

    ok_ramp = True
    hh, mu0 = Q(7), Q(6, 5)
    for m in range(2, 6):
        heights = [hh * (mu0**j) for j in range(m)]
        box = [
            range(
                max(
                    2,
                    unique_int(
                        ((frac_to_arb(heights[j + 1] - x) + 1) / (THETA - 1)).ceil()
                    ),
                ),
                floor(x) + 1,
            )
            for j, x in enumerate(heights[:-1])
        ]
        sums = {sum(s) + 2 for s in product(*box)}
        expected = set(
            range(2 + sum(v.start for v in box), 3 + sum(v.stop - 1 for v in box))
        )
        if sums != expected:
            ok_ramp = False

    ok_farey = True
    for den in (8, 30, 100, 300, 1000):
        eps = arb(1) / den
        (_, kk), _ = first_gap(eps)
        for i in range(1, kk):
            pi = unique_int((THETA * i).ceil())
            if not bool(arb(pi) * LN2 - arb(i) * LN3 > eps):
                ok_farey = False

    chk.check(
        'Clause (a) virtual-shell domain control (101/100), small ramp intervals, and Farey first-hit minimality',
        ok_dom and ok_ramp and ok_farey,
    )


def check_clause_b_projection_and_ramps(chk: Checker) -> None:
    """Verify cyclic difference-inequality duality and sharp ramp thresholds."""
    proj_ok = True
    for m in range(2, 7):
        upper = [2 + j % 3 for j in range(m)]
        rows = [(j, 2 + j % 2, 5 + j % 3) for j in range(m)] + [
            (m - 1, m + 2, 2 * m + 3)
        ]
        feasible = {
            sum(r)
            for r in product(*(range(1, h + 1) for h in upper))
            if all(sum(r[(j + t) % m] for t in range(w)) <= cap for j, w, cap in rows)
        }
        edges: list[list[tuple[int, int, int]]] = [[] for _ in upper]
        for j, w, cap in rows + [(j, 1, h) for j, h in enumerate(upper)]:
            t_wrap, dest = divmod(j + w, m)
            edges[j].append((dest, cap, t_wrap))
        for j in range(m):
            t_wrap, dest = divmod(j + 1, m)
            edges[dest].append((j, -1, -t_wrap))
        cycles: set[tuple[int, int]] = set()

        def walk(
            start: int,
            cur: int,
            seen: set[int],
            cap_s: int,
            wind: int,
            adj: list[list[tuple[int, int, int]]] = edges,
            out: set[tuple[int, int]] = cycles,
        ) -> None:
            for nxt, c_val, t_val in adj[cur]:
                if nxt == start:
                    out.add((cap_s + c_val, wind + t_val))
                elif nxt not in seen:
                    walk(
                        start, nxt, seen | {nxt}, cap_s + c_val, wind + t_val, adj, out
                    )

        for j in range(m):
            walk(j, j, {j}, 0, 0)
        predicted = {
            k_val
            for k_val in range(sum(upper) + 1)
            if all(t_val * k_val <= c_val for c_val, t_val in cycles)
        }
        if predicted != feasible:
            proj_ok = False
    chk.check(
        'Clause (b1) cyclic difference-inequality duality vs Cartesian enumeration through length 6',
        proj_ok,
    )

    x0 = arb(2) ** (arb(143) / 2) - 1
    eps_recip = 1 / (3 * x0 + 1)
    eps_100 = arb(2) ** (-100)
    t_rec_exact = sharp_ramp_thresholds(eps_recip, THETA - 1)
    t_rec_117 = sharp_ramp_thresholds(eps_recip, arb(117) / 200)
    t_100_exact = sharp_ramp_thresholds(eps_100, THETA - 1)
    t_100_117 = sharp_ramp_thresholds(eps_100, arb(117) / 200)
    ramps_ok = (
        t_rec_exact == (125, 138, 143, 31150961018190238869556)
        and t_rec_117 == (125, 138, 143, 31150961018190238869556)
        and t_100_exact == (188, 196, 205, 35270892459770675836042178475339)
        and t_100_117 == (188, 196, 205, 35270892459770675836042178475339)
    )
    chk.check(
        'Clause (b2) sharp geometric-ramp thresholds 125/138 and 188/196 under both (theta - 1) and 117/200',
        ramps_ok,
        f'recip={t_rec_exact[:3]}, pow100={t_100_exact[:3]}',
    )


def projected_interval(
    phases: list[list[int]], rows: list[list[int]], *, pin_last_two: bool
) -> tuple[int, int, int]:
    """Compute exact projected rise interval [K_min, K_max] and count wrapping rows."""
    m = len(phases)
    heights = [Q(a, b) for a, b, *_ in phases]
    lower: list[int] = []
    upper: list[int] = []
    for j, (_, __, rise, lo, ld, hi, hd, ___) in enumerate(phases):
        x, y = heights[j], heights[(j + 1) % m]
        low_j = max(2, ceil(x * (1 - Q(hi, 100 * hd))), ceil((y - x + 1) / Q(117, 200)))
        high_j = min(
            floor(x), floor(x * (1 - Q(lo, 100 * ld))), floor(72 * (199**2) * y)
        )
        if not (low_j <= rise <= high_j):
            msg = f'published rise outside local interval at j={j}'
            raise RuntimeError(msg)
        lower.append(low_j)
        upper.append(high_j)
    if pin_last_two:
        lower[-1] = upper[-1] = 2

    edges: dict[tuple[int, int], int] = {(j, j + 1): v for j, v in enumerate(upper)}
    edges.update({(j + 1, j): -v for j, v in enumerate(lower)})
    wrap_count = 0
    for w, cap, rhs in rows:
        for j, x in enumerate(heights):
            if x > cap:
                continue
            if j + w > m:
                wrap_count += 1
            else:
                edge = (j, j + w)
                edges[edge] = min(rhs, edges.get(edge, rhs))

    dist = [0]
    for v in upper:
        dist.append(dist[-1] + v)
    for _ in range(m):
        changed = False
        for (i, j), c_val in edges.items():
            if dist[j] > dist[i] + c_val:
                dist[j] = dist[i] + c_val
                changed = True
        if not changed:
            break
    if dist[0] != 0 or not all(
        dist[j] <= dist[i] + c_val for (i, j), c_val in edges.items()
    ):
        msg = 'primal feasibility failed in projected_interval'
        raise RuntimeError(msg)

    reached = {0}
    while True:
        nxt = reached | {
            j
            for (i, j), c_val in edges.items()
            if i in reached and dist[j] == dist[i] + c_val
        }
        if nxt == reached:
            break
        reached = nxt
    if m not in reached:
        msg = 'tight dual path missing in projected_interval'
        raise RuntimeError(msg)

    return sum(lower), dist[m], wrap_count


def atanh_sum(x: Q, n_terms: int) -> Q:
    """Truncated power series sum_(i=0)^(n_terms-1) x^(2i + 1) / (2i + 1)."""
    total = Q(0)
    xp = x
    x2 = x * x
    for i in range(n_terms):
        total += xp / (2 * i + 1)
        xp *= x2
    return total


def check_clauses_c_and_d_witness(chk: Checker) -> None:
    """Verify the flat height-143/2 family, L13578 separation, and full 278-phase witness."""
    data = json.loads(ASSETS_PATH.read_text(encoding='utf-8'))
    phases: list[list[int]] = data['phases']
    rows: list[list[int]] = data['rows']
    mats: list[list[int]] = data['matrices']
    pairs: list[list[int]] = data['pairs']
    p_val: int = data['P']
    k_val: int = data['K']

    inv_ok = (len(phases), len(rows), len(mats), len(pairs)) == (278, 508, 1946, 834)
    inv_ok = inv_ok and [7, 76, 105] not in rows

    heights = [Q(a, b) for a, b, *_ in phases]
    rises = [ph[2] for ph in phases]
    mu = Q(140117, 100000)
    h0 = Q(143, 2)
    prof_ok = (
        min(heights) == h0
        and heights[0] == h0
        and heights[1] == Q(907, 10)
        and heights[1] != mu * h0
        and rises[-1] == 2
        and sum(rises) == k_val
    )
    for j, (_num, den, rise, lo, ld, hi, hd, _) in enumerate(phases):
        x, y, z = heights[j], heights[(j + 1) % 278], heights[(j + 2) % 278]
        if not (
            den > 0
            and ld > 0
            and hd > 0
            and 2 <= rise <= x
            and Q(lo, ld) <= 100 * (1 - rise / x) <= Q(hi, hd)
            and x >= h0
            and y <= x + Q(117, 200) * rise - 1
            and rises[j - 1] <= 72 * (199**2) * x
            and z <= (mu**2) * x
            and y <= Q(23313, 20000) * mu * x
        ):
            prof_ok = False

    counts = [0, 0, 0]
    tables_ok = True
    for w, cap, rhs in rows:
        for j, x in enumerate(heights):
            if x <= cap:
                counts[0] += 1
                if sum(rises[(j + t) % 278] for t in range(w)) > rhs:
                    tables_ok = False
    for j, thresh, coeff in mats:
        if min(heights[j], heights[(j + 1) % 278]) >= thresh:
            counts[1] += 1
            if heights[(j + 1) % 278] * (1 << 40) > heights[j] * coeff:
                tables_ok = False
    for j, coeff, w_src, w_tgt in pairs:
        if (
            min(heights[j], heights[(j + 1) % 278], heights[(j + 2) % 278])
            >= 500_000_000
        ):
            counts[2] += 1
            if heights[(j + 2) % 278] * w_tgt * 40000 > heights[j] * w_src * coeff:
                tables_ok = False

    x0 = arb(2) ** frac_to_arb(h0) - 1
    lam = arb(p_val) * LN2 - arb(k_val) * LN3
    lower_prod = 1 / (3 * x0 + 1)
    log_lower_prod = (1 + 1 / (3 * x0)).log()
    ratio = lower_prod / lam

    # Cross-check gap via exact rational atanh series bounds.
    lo2 = 2 * atanh_sum(Q(1, 3), 100)
    hi2 = 2 * (atanh_sum(Q(1, 3), 100) + Q(1, 3) ** 201 / (1 - Q(1, 9)))
    lo3 = 2 * atanh_sum(Q(1, 2), 140)
    hi3 = 2 * (atanh_sum(Q(1, 2), 140) + Q(1, 2) ** 281 / (1 - Q(1, 4)))
    gap_ok = (
        bool(arb(2) ** 71 < x0)
        and bool(x0 < arb(2) ** 72)
        and bool(lam > arb(2) ** (-116))
        and bool(lam < arb(2) ** (-115))
        and bool(lam < arb(2) ** (-100))
        and bool(lower_prod <= log_lower_prod)
        and bool(ratio > arb(5531) * (10**9))
        and bool(ratio < arb(5532) * (10**9))
        and p_val * lo2 - k_val * hi3 > 0
        and p_val * hi2 - k_val * lo3 < Q(1, 1 << 100)
    )
    ramp_falsified = (
        [2, 72, 84] in rows
        and ceil(((mu - 1) * h0 + 1) / Q(117, 200)) == 51
        and ceil(((mu - 1) * mu * h0 + 1) / Q(117, 200)) == 71
    )
    chk.check(
        'Clause (d1) 278-phase witness (17,330 clock / 1,284 matrix / 525 pair), Lambda < 2^(-100), 5.531e12x violation, ramp falsified',
        inv_ok
        and prof_ok
        and tables_ok
        and counts == [17330, 1284, 525]
        and gap_ok
        and ramp_falsified,
        f'counts={counts}',
    )

    # Clause (c1): Flat height-143/2 family and negative control at rise 16.
    min_rate = min(Q(rhs, w) for w, cap, rhs in rows if h0 <= cap)
    flat_cells_ok = all(
        any(
            Q(lo, ld) <= 100 * (1 - rise / h0) <= Q(hi, hd)
            and state in (167, 168, 169, 170)
            for _, __, ___, lo, ld, hi, hd, state in phases
        )
        for rise in range(2, 16)
    )
    flat_neg_ctrl = any(16 * w > rhs for w, cap, rhs in rows if h0 <= cap)
    (pp_r, kk_r), _ = first_gap(lower_prod)
    (pp_100, kk_100), _ = first_gap(arb(2) ** (-100))
    m_flat_r = (kk_r + 13 + 14) // 15
    m_flat_100 = (kk_100 + 13 + 14) // 15
    flat_ok = (
        min_rate == Q(106, 7)
        and [7, 80, 106] in rows
        and min(thresh for _, thresh, _ in mats) == 20000
        and flat_cells_ok
        and flat_neg_ctrl
        and (pp_r, kk_r) == (325919355854421968365, 205632218873398596256)
        and m_flat_r == 13708814591559906418
        and 2 * m_flat_r <= kk_r <= 15 * m_flat_r - 13
        and 15 * (m_flat_r - 1) - 13 < kk_r
        and (pp_100, kk_100)
        == (599362460113865624518687902158, 378155609259623725703103696043)
        and m_flat_100 == 25210373950641581713540246404
        and 2 * m_flat_100 <= kk_100 <= 15 * m_flat_100 - 13
        and 15 * (m_flat_100 - 1) - 13 < kk_100
    )
    chk.check(
        'Clause (c) flat height-143/2 family (sharp cap 15 < 106/7, exact first lengths) & lower-product bound',
        flat_ok,
    )

    # Clause (d2): Literal projected rise interval vs kappa_277 = 2 pinned interval.
    lit_lo, lit_hi, lit_wraps = projected_interval(phases, rows, pin_last_two=False)
    pin_lo, pin_hi, pin_wraps = projected_interval(phases, rows, pin_last_two=True)
    incoming_cap_277 = floor(72 * (199**2) * h0)
    max_trig_j = max(
        j for j, x in enumerate(heights) if x <= max(cap for _, cap, _ in rows)
    )
    proj_int_ok = (
        incoming_cap_277 == 203865948
        and max_trig_j == 112
        and lit_wraps == 0
        and pin_wraps == 0
        and lit_lo == 13404889324064656160898841379619366
        and lit_hi == 13477052394414347996192613754199754
        and pin_lo == lit_lo
        and pin_hi == 13477052394414347996192613550333808
        and lit_hi - pin_hi == incoming_cap_277 - 2
        and lit_lo <= k_val <= pin_hi < lit_hi
    )
    chk.check(
        'Clause (d2) exact literal projected rise interval (and kappa_277 = 2 comparison, 0 wrapping rows)',
        proj_int_ok,
    )

    # Clause (d3): Determinant-1 lower neighbor optimality over ENTIRE unrestricted frozen height sum!
    cap_all = sum(floor(x) for x in heights)
    cap_pin = sum(floor(x) for x in heights[:-1]) + 2
    q_d = pow(p_val, -1, k_val)
    while k_val + q_d <= cap_all:
        q_d += k_val
    p_d = (p_val * q_d - 1) // k_val
    opt_ok = (
        cap_all == 26616654430342583437212071849902203
        and cap_pin == 20580212370364333249007712610831534
        and p_d == 25093273470630224375724752033753782
        and q_d == 15832092847125917965674500891074695
        and p_val * q_d - k_val * p_d == 1
        and q_d > 0
        and bool(arb(p_d) * LN2 - arb(q_d) * LN3 < 0)
        and k_val + q_d == 29273063706365420044220228429739542
        and k_val + q_d > cap_all
    )
    chk.check(
        'Clause (d3) determinant-1 lower neighbor optimality over entire unrestricted frozen capacity sum floor(H_j)',
        opt_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13764 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13764: upper-relaxation barrier, ramp thresholds, flat family, and 278-phase frozen-height optimality.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13764 checks [{"quick" if quick else "full"}]')

    check_clause_a_domain_and_farey(chk)
    check_clause_b_projection_and_ramps(chk)
    check_clauses_c_and_d_witness(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
