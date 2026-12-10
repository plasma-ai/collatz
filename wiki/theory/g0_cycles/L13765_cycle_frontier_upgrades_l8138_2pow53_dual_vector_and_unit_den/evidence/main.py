#!/usr/bin/env python3
"""Exact integer, Fraction, and 1024-bit flint.arb verification suite for L13765.

Verifies:
  1. Clause (a): Sharp y >= 2^53 first-arrival credit cutoff (L = 54 PASS vs
     L = 53 FAIL), exact parity bijection and carry maximum through ell = 12,
     ballot prefix barrier and DP injection through ell = 14, and exact
     stopped-martingale first/second moment identities in both orientations.
  2. Clause (b): r-companion swap identity, pairwise gcd, and LCM product bound
     across n in {13, 18, 24}; 256 exhaustive unique-forbidden-cylinder tests;
     non-asymptotic growing-support budget at n = 114208327604 (s = 3,426,
     M = 33,335,764); zero-import t_0 U + L cell; and 1.46 / L13760 (57/40)
     height-envelope thresholds (x_min >= 478 and x_min >= 794).
  3. Clause (c1)-(c2): Exact 1024-bit one-sided mediant enumeration through
     2^128 certifying (19457, 12276) excluded and (20511, 12941) first survivor
     under L13628(1a), all nine H24/H68/H71 DEN floors, and the L328 tail.
  4. Clause (c3): Exact matched-cell (27, 17) Pade-divisor negative controls
     (Place 2 contents [5, 5] vs q in {5077565, 1015513}; Place 3 contents
     [7, 14] vs D == 3 mod 7; single-degree defect exception at (9, 4, 1, 5);
     full-word offset theta/3 > 1/2; zero-determinant Syracuse control).
"""

from __future__ import annotations

import time
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 1024
LN2 = arb(2).log()
LN3 = arb(3).log()
THETA = LN3 / LN2


def ball(q: Q) -> arb:
    """Convert exact Fraction to certified flint.arb ball."""
    return arb(q.numerator) / q.denominator


def unique_int(z: arb) -> int:
    """Extract uniquely certified integer from flint.arb ball."""
    v = z.unique_fmpz()
    if v is None:
        msg = f'ambiguous integer enclosure: {z}'
        raise RuntimeError(msg)
    return int(v)


def shortcut(z: int) -> int:
    """One step of the shortcut Collatz map T."""
    return (3 * z + 1) // 2 if z % 2 else z // 2


def coord(z: Q, parity: int) -> Q:
    """Rational shortcut map step with prescribed parity."""
    return (3 * z + 1) / 2 if parity else z / 2


def rho(word: tuple[int, ...] | list[int]) -> int:
    """Cycle numerator rho(w) = sum_(w_j = 1) 3^(K - 1 - o_j) 2^j."""
    total = 0
    for j, b in enumerate(word):
        if b:
            total = 3 * total + (1 << j)
    return total


def check_clause_a_l13751_upgrades(chk: Checker) -> None:
    """Verify sharp y >= 2^53 cutoff, parity bijection, and ballot/martingale identities."""
    tail = 4 * 33 * (Q(32, 33) ** 512) + Q(4 * 513, 1 << 512)

    def shell_sum(start_l: int) -> Q:
        mass = Q(0)
        for ell in range(start_l, 512):
            thr = next(
                a
                for a in range(ell + 1)
                if (3**a) * ((1 << a) + 1) > (1 << (ell - 1 + a))
            )
            mass += Q(
                ell + sum(comb(ell, a) for a in range(thr, ell + 1)), 1 << (ell - 1)
            )
        return mass + tail

    sum54 = shell_sum(54)
    sum53 = shell_sum(53)
    chernoff_ok = (
        Q(5, 3) ** 5 < 16
        and Q(4, 3) ** 8 < (Q(32, 33) ** 8) * (Q(5, 3) ** 5)
        and (3**5) < (1 << 8)
    )
    cutoff_ok = (
        chernoff_ok
        and bool(ball(sum54) < arb(201) / 100)
        and bool(arb(201) / 100 < 3 * LN2)
        and bool(ball(sum53) > 3 * LN2)
    )

    parity_ok = True
    for ell in range(1, 13):
        masks: set[int] = set()
        for z in range(1 << ell):
            x = z
            bits = 0
            k = 0
            for j in range(ell):
                bits |= (x % 2) << j
                k += x % 2
                x = shortcut(x)
            masks.add(bits)
            if x * (1 << ell) > (3**k) * z + (1 << (ell - k)) * (3**k) - (1 << ell):
                parity_ok = False
            if x >= (1 << (ell - 1)) and (3**k) * ((1 << k) + 1) <= (
                1 << (ell - 1 + k)
            ):
                parity_ok = False
        if len(masks) != (1 << ell):
            parity_ok = False

    chk.check(
        'Clause (a1) sharp y >= 2^53 shell credit (L = 54 < 2.01 < 3 ln 2; L = 53 fails) & parity bijection (ell <= 12)',
        cutoff_ok and parity_ok,
    )

    # Ballot prefix injection through level 14 and exact stopped first/second moment identities.
    ballot_ok = True
    for ell in range(1, 15):
        bad_cnt = 0
        for z in range(1 << (ell - 1), 1 << ell):
            x = z
            a = 0
            allowed = True
            survives = True
            for i in range(1, ell + 1):
                a += x % 2
                x = shortcut(x)
                allowed = allowed and (9 * (3**a) >= (1 << i))
                survives = survives and (x >= (1 << (ell - 1)))
            if survives:
                if not allowed:
                    ballot_ok = False
                bad_cnt += 1
        dp = {0: 1}
        for i in range(1, ell + 1):
            dp = {
                k: dp.get(k, 0) + dp.get(k - 1, 0)
                for k in range(i + 1)
                if 9 * (3**k) >= (1 << i)
            }
        if sum(dp.values()) < bad_cnt:
            ballot_ok = False

    p_rat = Q(5, 8)
    x_start = Q(1)
    cap = 4
    horizon = 16
    mart_ok = True
    for sign in (-1, 1):
        live = {x_start: Q(1)}
        stopped: dict[Q, Q] = {}
        exp_time = Q(0)
        for i in range(horizon):
            exp_time += sum(live.values())
            nxt: dict[Q, Q] = {}
            for y_val, pr in live.items():
                for step, wt in ((1 - p_rat, p_rat), (-p_rat, 1 - p_rat)):
                    v = y_val + sign * step
                    dest = stopped if (v < 0 or v >= cap or i + 1 == horizon) else nxt
                    dest[v] = dest.get(v, Q(0)) + pr * wt
            live = nxt
        f_val = lambda u: (u + 1) * (cap + 1 - u)
        if not (
            sum(stopped.values()) == 1
            and sum(v * w for v, w in stopped.items()) == x_start
            and sum(f_val(v) * w for v, w in stopped.items())
            == f_val(x_start) - p_rat * (1 - p_rat) * exp_time
        ):
            mart_ok = False

    p_true = 1 / THETA
    h_true = -(p_true * p_true.log() + (1 - p_true) * (1 - p_true).log()) / LN2
    const_ok = (
        bool(h_true > arb('0.949955'))
        and bool(h_true < arb('0.949956'))
        and bool(1 / (2 * h_true) > arb('0.526340'))
        and bool(1 / (2 * h_true) < arb('0.526341'))
    )
    chk.check(
        'Clause (a2) ballot prefix injection (ell <= 14), exact stopped-martingale identities, and 1/(2h) constant',
        ballot_ok and mart_ok and const_ok,
    )


def check_clause_b_l13739_upgrades(chk: Checker) -> None:
    """Verify many-companion gcds, forbidden parity cylinders, large-cell budget, and height envelopes."""
    comp_ok = True
    for n_len in (13, 18, 24):
        r = 5
        for suffix in product((0, 1), repeat=6):
            base = (0,) * (r + 2) + suffix + (0,) * (n_len - r - 8)
            k_wt = 1 + sum(base)
            d_full = (1 << n_len) - (3**k_wt)
            words = [(*base[:i], 1, *base[i + 1 :]) for i in range(1, r + 1)]
            ds = [gcd(d_full, rho(w)) for w in words]
            for i, j in combinations(range(r), 2):
                if rho(words[j]) - rho(words[i]) != (3 ** (k_wt - 1)) * (
                    1 << (i + 1)
                ) * ((1 << (j - i)) - 1):
                    comp_ok = False
                if ((1 << (j - i)) - 1) % gcd(ds[i], ds[j]) != 0:
                    comp_ok = False
            if prod(ds) > d_full * prod(
                gcd(ds[i], ds[j]) for i, j in combinations(range(r), 2)
            ):
                comp_ok = False

    cyl_ok = True
    n_c, m_c, j_c = 10, 4, 8
    arc = [(j_c + i) % n_c for i in range(m_c)]
    outside = [i for i in range(n_c) if i not in arc]
    for out in product((0, 1), repeat=len(outside)):
        for signs in product((-1, 1), repeat=2):
            hits = 0
            for inside in product((0, 1), repeat=m_c):
                w = [0] * n_c
                for idxs, vals in ((outside, out), (arc, inside)):
                    for idx, b in zip(idxs, vals):
                        w[idx] = b
                val = rho(w[j_c:] + w[:j_c]) + sum(
                    c * rho(w[pos:] + w[:pos]) for c, pos in zip(signs, (3, 5))
                )
                if val % (1 << m_c) == 0:
                    hits += 1
            if hits != 1:
                cyl_ok = False

    # Small rational cycle control for recurrence and product identity.
    w_ctrl = (1, 1, 0, 1, 0)
    d_ctrl = (1 << len(w_ctrl)) - (3 ** sum(w_ctrl))
    xs = [Q(rho(w_ctrl[j:] + w_ctrl[:j]), d_ctrl) for j in range(len(w_ctrl))]
    rec_ok = all(
        coord(x, b) == xs[(i + 1) % len(w_ctrl)]
        for i, (x, b) in enumerate(zip(xs, w_ctrl))
    ) and prod(1 + 1 / (3 * x) for x, b in zip(xs, w_ctrl) if b) == Q(
        1 << len(w_ctrl), 3 ** sum(w_ctrl)
    )

    # Large cell n = 114208327604, K = 72057431991 non-asymptotic budget (s = 3426, M = 33335764).
    n_big, k_big = 114208327604, 72057431991
    ell = (2 * n_big - 1).bit_length()
    r_big = 1
    while (r_big + 1) ** 3 <= n_big:
        r_big += 1
    s_big = isqrt(n_big // (256 * ell))
    m_big = n_big // s_big
    half = n_big // 2
    pins = lambda a, b: (b - 1) // 8 - (a - 1) // 8
    f1 = half - (r_big + 2) - pins(r_big + 2, half)
    f2 = n_big - half - pins(half, n_big)
    k1 = (3 * half) // 4
    log2_events = (
        arb(r_big).log()
        + arb(s_big).log()
        + arb(s_big) * arb(2 * n_big).log()
        + 2 * arb(n_big + 1).log()
    ) / LN2
    free_min = (7 * m_big) // 8 - r_big - 5
    log2_prob_half = -(arb(m_big // 2) * (arb(9) / 10).log() / LN2)
    log2_prob_free = -(arb(free_min) * (arb(9) / 10).log() / LN2)
    budget_ok = (
        s_big == 3426
        and m_big == 33335764
        and all(Q(1, 10) < pp < Q(9, 10) for pp in (Q(k1 - 1, f1), Q(k_big - k1, f2)))
        and free_min >= m_big // 2
        and m_big // 20 > (s_big + 5) * ell
        and bool(log2_prob_half - log2_events > arb(2_400_000))
        and bool(log2_prob_free - log2_events > arb(4_300_000))
        and m_big < (9 * n_big) // 100
        and bool(arb(n_big) - THETA * k_big > 0)
        and Q(9, 10) ** 10 < Q(1, 2)
        and bool(arb(3) * THETA / 8 - arb(1) / 2 > arb(9) / 100)
    )

    # Zero-import t_0 U + L cell and 1.46 / L13760 (57/40) height-envelope thresholds.
    up, lo = (65, 41), (19, 12)
    eu = arb(up[0]) - THETA * up[1]
    el = arb(lo[0]) - THETA * lo[1]
    h_gap = 1 / arb(up[1]).sqrt()
    t0 = unique_int(((h_gap - el) / eu).ceil())
    pp, kk = t0 * up[0] + lo[0], t0 * up[1] + lo[1]
    c7 = 7 * (THETA - 1)
    env_ok = (
        gcd(pp, kk) == 1
        and kk >= up[1]
        and bool(h_gap <= arb(pp) - THETA * kk)
        and bool(arb(pp) - THETA * kk < h_gap + 1 / arb(up[1]))
        and bool(c7 < arb('0.46') * arb(478 + 1).log() / LN2)
        and bool(c7 > arb('0.46') * arb(477 + 1).log() / LN2)
        and bool(c7 < arb('0.425') * arb(794 + 1).log() / LN2)
        and bool(c7 > arb('0.425') * arb(793 + 1).log() / LN2)
    )
    chk.check(
        'Clause (b) r-companion LCM bound, 256 forbidden cylinders, n = 114208327604 (s = 3,426), t_0 U + L, and 1.46 / 57/40 envelopes',
        comp_ok and cyl_ok and rec_ok and budget_ok and env_ok,
    )


def check_clause_c_den_and_pade_controls(chk: Checker) -> None:
    """Verify one-sided mediant DEN spine with L328 tail and (27, 17) Pade controls."""
    ceiling = 1 << 128
    lo, up = (1, 1), (2, 1)
    records = [up]
    farey_ok = True
    while up[0] < ceiling:
        if up[0] * lo[1] - up[1] * lo[0] != 1:
            farey_ok = False
            break
        mid = (lo[0] + up[0], lo[1] + up[1])
        err = arb(mid[0]) - arb(mid[1]) * THETA
        if err > 0:
            up = mid
            records.append(mid)
        elif err < 0:
            lo = mid
        else:
            farey_ok = False
            break

    # Explicitly confirm (19457, 12276) fails the unit-valuation test at 2^24 while (20511, 12941) passes.
    cut_old = arb(19457 + 12276) / (9 * LN2 * (arb(19457) - arb(12276) * THETA))
    cut_new = arb(20511 + 12941) / (9 * LN2 * (arb(20511) - arb(12941) * THETA))
    step_ok = bool(cut_old < arb(1 << 24)) and bool(cut_new > arb(1 << 24))

    expected_regimes = [
        (
            24,
            Q(99254, 100000),
            (20511, 12941),
            3568,
            [
                (7561656, (20511, 12941, 3568)),
                (260651, (24727, 15601, 37812)),
                (274, (24727, 15601, 37812)),
            ],
        ),
        (
            68,
            Q(15091, 100000),
            (114208327604, 72057431991),
            18981115427,
            [
                (15889473454667, (114208327604, 72057431991, 18981115427)),
                (221065636773, (114208327604, 72057431991, 18981115427)),
                (42790238, (114208327604, 72057431991, 18981115427)),
            ],
        ),
        (
            71,
            Q(13363, 100000),
            (114208327604, 72057431991),
            16807676460,
            [
                (15928353101734, (114208327604, 72057431991, 16807676460)),
                (222148802855, (114208327604, 72057431991, 16807676460)),
                (43210588, (114208327604, 72057431991, 16807676460)),
            ],
        ),
    ]
    den_ok = farey_ok and step_ok
    for bits, eta_max, exp_first, exp_g0, exp_floors in expected_regimes:
        survivors: list[tuple[int, int, int]] = []
        for p_rec, k_rec in records:
            err = arb(p_rec) - arb(k_rec) * THETA
            cut = arb(p_rec + k_rec) / (9 * LN2 * err)
            if cut > arb(1 << bits):
                survivors.append(
                    (p_rec, k_rec, unique_int((ball(eta_max) / err).floor()))
                )
            elif not bool(cut < arb(1 << bits)):
                den_ok = False
        if not survivors or survivors[0][:2] != exp_first or survivors[0][2] != exp_g0:
            den_ok = False
            continue
        got_floors: list[tuple[int, tuple[int, int, int]]] = []
        for d_exp in (1, 2, 4):
            p0, k0, g0 = survivors[0]
            best = arb(p0) / ((arb(2 * g0 * p0).log() / LN2) ** d_exp)
            arg = (p0, k0, g0)
            for p_rec, k_rec, g_rec in survivors[1:]:
                val = arb(p_rec) / ((arb(2 * g_rec * p_rec).log() / LN2) ** d_exp)
                if val < best:
                    best = val
                    arg = (p_rec, k_rec, g_rec)
                elif not bool(val > best):
                    den_ok = False
            b_tail = arb(720).log() / LN2 + arb(143) * 128 / 10
            if not (
                bool(b_tail > arb(143 * d_exp) / (10 * LN2))
                and bool(arb(ceiling) / (b_tail**d_exp) > best)
            ):
                den_ok = False
            got_floors.append((unique_int((best * 10000).floor()), arg))
        if got_floors != exp_floors:
            den_ok = False

    chk.check(
        'Clause (c1)-(c2) one-sided mediant DEN spine (H24: 756.1656 at (20511, 12941); H68: 1.5889e9; H71: 1.5928e9) + L328 tail',
        den_ok,
    )

    # Clause (c3): Matched-cell (27, 17) Pade-divisor negative controls and Syracuse controls.
    def contents(n_deg: int, p_deg: int, q_deg: int) -> tuple[int, list[int]]:
        p_coeffs = [
            ((-1) ** i) * comb(p_deg + q_deg - i, q_deg) * comb(n_deg + q_deg, i)
            for i in range(p_deg + 1)
        ]
        q_coeffs = [
            comb(p_deg + q_deg - i, p_deg) * comb(n_deg - p_deg - 1 + i, i)
            for i in range(q_deg + 1)
        ]
        return gcd(*p_coeffs, *q_coeffs), q_coeffs

    d27 = (1 << 27) - (3**17)
    w_sets = [set(range(17)), (set(range(17)) - {1}) | {20}]
    qs = [
        d27 // gcd(d27, rho([int(j in s_set) for j in range(27)])) for s_set in w_sets
    ]
    q_951 = contents(9, 5, 1)[1]
    pade_ok = (
        [contents(8, p_deg, 2)[0] for p_deg in (3, 4)] == [5, 5]
        and [contents(9, p_deg, 5)[0] for p_deg in (2, 3)] == [7, 14]
        and qs == [5077565, 1015513]
        and d27 % 7 == 3
        and q_951 == [6, 4]
        and (10 // 5) >= (4 // 5) + (1 // 5) + (4 // 5) + 2
        and (q_951[0] + q_951[1] * (-8)) % 5 != 0
        and (q_951[0] + q_951[1] * 9) % 5 != 0
        and bool(arb(1) / 2 < THETA / 3)
        and all(
            ((3 * x + 1) >> (((3 * x + 1) & -(3 * x + 1)).bit_length() - 1)) == y
            for x, y in ((195, 293), (293, 55), (55, 83), (83, 125), (125, 47), (13, 5))
        )
        and 49 * (3**2) + 7 == 7 * (1 << 6)
        and 7 * (3**3) + 3 == 3 * (1 << 6)
        and 7 * 7 * 3 - 49 * 3 == 0
    )
    chk.check(
        'Clause (c3) matched-cell (27, 17) Pade negative controls, (9, 4, 1, 5) defect exception, offset > 1/2, and Syracuse control',
        pade_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13765 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13765: L13751 y >= 2^53 & ballot bound, L13739 growing support & near-full-bit q, and L13740 unit-valuation DEN spine.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13765 checks [{"quick" if quick else "full"}]')

    check_clause_a_l13751_upgrades(chk)
    check_clause_b_l13739_upgrades(chk)
    check_clause_c_den_and_pade_controls(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
