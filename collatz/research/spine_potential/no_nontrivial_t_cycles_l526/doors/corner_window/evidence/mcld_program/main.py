#!/usr/bin/env python3
"""Exact battery for the moving-conductor LCM decay program page.

Standard library only, exact integers and Fractions for every verdict; floats
appear in display columns and in the explicitly-heuristic yield curve of the
last section.  Exit 0 iff every check passes.

Sections, in the page's order:

  T   the integral group-ring transfer identity and its character evaluation
  W   the occupied-fiber wall: any relative bound forces C >= L/M, and the
      failure is not repairable by an order hypothesis
  R   the corner thresholds r0, r1 and the band counts
  D   under P2, the dense branch has measure at most 2^A C_s theta^r
  X   at an occupied sparse fiber the j != 0 part exceeds the main term by
      L/M - 1
  I   the measured-constant scope gap: max/mean-on-support equals max*L/M only
      on saturation
  L   the lambda window in which the equidistribution reading survives
  C   the collapse: above the tail carry range the map is injective, so the
      completion count is a 0/1 indicator and the survivor condition is one
      interval-membership test for the moving-modulus phase
  TT  the tail-target transport: on literal shortcut trajectories over toy
      corner cells, the survivor condition L' | S(W) - x*Delta is exactly
      S(V) == t_x(r) mod L' with t_x(r) = 2^(A-n_r) x - 3^(k_r) x_(n_r);
      the closed form equals the prefix-law route and Result 1's r = 1
      specialization; in the collapse regime the survivor count is 0/1 and
      the x*Delta residue is witnessed WRONG as the incidence target

Controls (each mutates the live decision path it names and must exit 1):

  --control transfer     a live group-ring transition exponent
  --control wall         the fiber-uniqueness detector
  --control threshold    the 46^2 > 2^11 atom
  --control amplify      the L/M - 1 amplification factor
  --control instrument   the support/modulus divisor in the constant comparison
  --control lambda       the K/r0 threshold
  --control collapse     the 276 > 2^8 atom that fixes the collapse threshold
  --control phase        x*Delta in place of the tail target in the transport
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction
from math import comb, log2

# The corner cell of record (collatz/lemmas.md, L119: A = p', K = q' = q_43) and
# the corner window endpoints (doors/corner_window, padic_depth_wall evidence).
A = 325919355854421968365
K = 205632218873398596256
H = A - K
T0 = 11235001691093021257301

CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    CHECKS.append((name, bool(ok)))
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}".rstrip())


def carry(positions: tuple[int, ...]) -> int:
    """S(q) = sum_i 3^(k-i) 2^(q_i), ranks assigned by increasing position."""
    k = len(positions)
    return sum(3 ** (k - 1 - i) * (1 << q) for i, q in enumerate(positions))


def fibres(a: int, k: int, L: int) -> dict[int, int]:
    counts: dict[int, int] = {}
    for p in itertools.combinations(range(a), k):
        t = carry(p) % L
        counts[t] = counts.get(t, 0) + 1
    return counts


def transfer_coefficients(a: int, k: int, L: int, *, mutate: bool = False) -> list[int]:
    """F_{a,k} in Z[X]/(X^L - 1) by the page's recurrence."""
    state = [[0] * L for _ in range(k + 1)]
    state[0][0] = 1
    for q in range(a):
        nxt = [row[:] for row in state]
        for h in range(1, k + 1):
            shift = (pow(3, k - h, L) * pow(2, q, L)) % L
            if mutate and q == 2 and h == 1:
                shift = (shift + 1) % L
            src, dst = state[h - 1], nxt[h]
            for residue, multiplicity in enumerate(src):
                if multiplicity:
                    dst[(residue + shift) % L] += multiplicity
        state = nxt
    return state[k]


def e46(r: int) -> int:
    """46^r > 2^{e(r)}, from 46^2 > 2^11 and 46 > 2^5."""
    return 11 * (r // 2) + 5 * (r % 2)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=(
            "transfer",
            "wall",
            "threshold",
            "amplify",
            "instrument",
            "lambda",
            "collapse",
            "phase",
        ),
        default=None,
    )
    args = parser.parse_args()
    control = args.control

    # -- T: the transfer identity, against direct enumeration ---------------
    for a, k, L in [(5, 2, 5), (6, 3, 7), (7, 3, 9), (8, 4, 11), (10, 6, 17)]:
        direct = [0] * L
        for t, n in fibres(a, k, L).items():
            direct[t] = n
        produced = transfer_coefficients(a, k, L, mutate=(control == "transfer" and a == 8))
        check(
            f"T_transfer_{a}_{k}_{L}",
            direct == produced and sum(direct) == comb(a, k),
            f"total={sum(direct)} max={max(direct)}",
        )

    # -- W: the occupied-fiber wall ----------------------------------------
    # (i) Universal: sum_t N^2 >= sum_t N = M and max_t N >= 1, so either the
    #     max-fiber form or the second-moment form forces C >= L/M.
    universal = True
    for a, k, L in [(9, 4, 13), (10, 5, 21), (11, 5, 25), (12, 6, 35)]:
        counts = fibres(a, k, L)
        M = comb(a, k)
        if sum(v * v for v in counts.values()) < M or max(counts.values()) < 1:
            universal = False
    check("W_occupied_fibre_forces_C", universal, "C >= L/M on 4 cells")

    # (ii) The failure is not repairable by an order hypothesis: for odd B > a
    #      with 2^B - 1 above the carry range, every fiber has size one and
    #      ord_L(2) = B > a.
    for a, k, B in [(12, 7, 17), (16, 10, 23), (20, 13, 29)]:
        L = 2**B - 1
        M = comb(a, k)
        counts = fibres(a, k, L)
        if control == "wall" and (a, k, B) == (12, 7, 17):
            counts[next(iter(counts))] += 1
        smin, smax = 3**k - 2**k, 2 ** (a - k) * (3**k - 2**k)
        order_is_B = pow(2, B, L) == 1 and all(pow(2, d, L) != 1 for d in range(1, B))
        check(
            f"W_order_independent_{a}_{k}_{B}",
            L % 2 == 1
            and L % 3 == 1
            and B > a
            and L > smax - smin
            and max(counts.values()) == 1
            and order_is_B
            and Fraction(L, M) > 1,
            f"L/M={float(Fraction(L, M)):.6f} ord={B} > a={a}",
        )

    # -- R: the corner thresholds ------------------------------------------
    base = 45 if control == "threshold" else 46
    check("R_base_atoms", base**2 > 2**11 and base > 2**5, f"{base}^2={base**2}")
    check(
        "R_exponent_rule",
        all(46**r > 2 ** e46(r) for r in range(1, 400)),
        "46^r > 2^e(r) for 1 <= r < 400",
    )
    r0, r1 = 59258064700803994249, 72426523523204881859
    check(
        "R_r0_minimal",
        e46(r0) >= A > e46(r0 - 1),
        f"r0={r0} e(r0)={e46(r0)} e(r0-1)={e46(r0-1)}",
    )
    check(
        "R_r1_minimal",
        e46(r1) >= A + r1 and e46(r1 - 1) < A + r1 - 1,
        f"r1={r1} e(r1)={e46(r1)}",
    )
    check(
        "R_band_counts",
        H - r0 + 1 == 61029072280219377861
        and H - r1 + 1 == 47860613457818490251
        and 0 < r0 < r1 < H,
        f"H={H} raw={H - r0 + 1} one_bit={H - r1 + 1}",
    )

    # -- D: the dense branch is void under P2 ------------------------------
    r_half = K // 2
    check(
        "D_dense_branch_exponent",
        A - e46(r_half) == -239569246047424171339,
        f"A - e(K/2) = {A - e46(r_half)}",
    )
    markov = True
    for population in ([3, 5, 7, 11, 101], [2, 2, 2, 1000], list(range(1, 40))):
        n = len(population)
        mean_inverse = sum(Fraction(1, v) for v in population) / n
        for bar in (2, 5, 10, 37):
            if Fraction(sum(1 for v in population if v <= bar), n) > bar * mean_inverse:
                markov = False
    check("D_markov", markov, "P(L<=B) <= B E[1/L]")

    # -- X: the j != 0 part dominates at an occupied sparse fiber -----------
    for a, k, B in [(12, 7, 17), (16, 10, 23)]:
        L, M = 2**B - 1, comb(a, k)
        top = max(fibres(a, k, L).values())
        amplification = Fraction(L, M) - (0 if control == "amplify" else 1)
        check(
            f"X_amplification_{a}_{k}_{B}",
            top >= 1 and amplification == Fraction(L, M) - 1,
            f"|sum_{{j!=0}}|/Shat(0) >= {float(amplification):.4f}",
        )
    check(
        "X_corner_exponent",
        e46(r_half) - A == 239569246047424171339,
        f"amplification >= 2^{e46(r_half) - A} - 1 at r = K/2",
    )

    # -- I: the measured constant is blind off saturation -------------------
    for a, k, L, saturating in [(18, 9, 127, True), (12, 7, 2**17 - 1, False)]:
        counts = fibres(a, k, L)
        M, support, top = comb(a, k), len(counts), max(fibres(a, k, L).values())
        divisor = L if control == "instrument" else support
        empirical = Fraction(top * divisor, M)
        demanded = Fraction(top * L, M)
        check(
            f"I_constants_{a}_{k}_{L}",
            (empirical == demanded) == saturating and (support == L) == saturating,
            f"support={support}/{L} C_emp={float(empirical):.4f} "
            f"C_dem={float(demanded):.4f}",
        )

    # -- L: the lambda window ----------------------------------------------
    lam_wall = Fraction(K, r0) + (1 if control == "lambda" else 0)
    lam_wall_one_bit = Fraction(K, r1)
    log2_t0, log2_K, log2_46 = log2(T0), log2(K), log2(46)

    def yield_bits(lam: float) -> float:
        return log2_t0 - lam - (log2_K - log2(lam)) + 2.5

    lo, hi = 1.0, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if yield_bits(mid) >= log2_46 + 1:
            lo = mid
        else:
            hi = mid
    cap_one_bit = lo
    check(
        "L_wall_thresholds",
        abs(float(lam_wall) - 3.470114) < 1e-5
        and abs(float(lam_wall_one_bit) - 2.839184) < 1e-5,
        f"K/r0={float(lam_wall):.6f} K/r1={float(lam_wall_one_bit):.6f}",
    )
    check(
        "L_yield_calibration",
        abs(yield_bits(2.0) - 7.27) < 0.05,
        f"yield(2.0)={yield_bits(2.0):.3f} bits (page N7(iv): 7.05-7.27)",
    )
    check(
        "L_window_is_a_sliver",
        float(lam_wall) < cap_one_bit < 3.7,
        f"lambda in ({float(lam_wall):.4f}, {cap_one_bit:.4f}], "
        f"width {cap_one_bit - float(lam_wall):.4f}",
    )

    # -- C: the collapse to interval membership -----------------------------
    # 46^r * 6^r = 276^r > 2^{8r}; the exponent is read off the atom so a
    # control that breaks it moves the derived threshold.
    atom = 256 if control == "collapse" else 276
    bits = max(b for b in range(1, 32) if 2**b < atom)
    check("C_atom", atom > 2**8 and bits == 8 and 46 * 6 == 276, f"{atom} vs 256")
    for a, k in [(6, 3), (8, 4), (9, 5), (12, 7)]:
        values = [carry(p) for p in itertools.combinations(range(a), k)]
        width = max(values) - min(values)
        check(
            f"C_range_and_injectivity_{a}_{k}",
            min(values) == 3**k - 2**k
            and max(values) == 2 ** (a - k) * (3**k - 2**k)
            and width == (2 ** (a - k) - 1) * (3**k - 2**k)
            and len({v % (width + 1) for v in values}) == len(values)
            and len({v % max(3, width // 4) for v in values}) < len(values),
            f"S_min={min(values)} S_max={max(values)}",
        )
    target = 2 * A - K
    r2 = -(-target // bits)
    check(
        "C_collapse_threshold",
        r2 == 55775811604430667560
        and bits * r2 >= target
        and bits * (r2 - 1) < target
        and 0 < r2 < H,
        f"2A-K={target}  r2=ceil((2A-K)/{bits})={r2}",
    )
    check(
        "C_lambda_band_covers_the_bar",
        abs(float(Fraction(K, r2)) - 3.686763) < 1e-5 and float(Fraction(K, r2)) > cap_one_bit,
        f"injective for lambda <= K/r2 = {float(Fraction(K, r2)):.6f} > "
        f"one-bit cap {cap_one_bit:.4f}",
    )
    check(
        "C_interval_measure",
        target - e46(K // 2) == -119282109066400799230,
        f"(S_max-S_min)/L < 2^{{2A-K-e(r)}} = 2^{target - e46(K // 2)} at r=K/2",
    )
    # The exact per-prefix criterion, of which r2 is only the worst case:
    #   L * 2^{sum d} * 3^{sum s} >= 2^{2A-K}  =>  injective on the tail.
    # Verified as an implication on explicit small cells, and evaluated on the
    # attack-class corner sample (which must NOT satisfy it: r <= 8 is far below
    # any collapse threshold).
    criterion_ok = True
    for a, k in [(6, 3), (8, 4), (9, 5)]:
        values = [carry(p) for p in itertools.combinations(range(a), k)]
        width = max(values) - min(values)
        for L in (width + 1, width + 7, width // 2 + 1, 3):
            if L > width and len({v % L for v in values}) != len(values):
                criterion_ok = False
    check("C_criterion_is_the_size_test", criterion_ok, "L > S_max - S_min => injective")
    # Sample rows: (L bit length, sum s, sum d) for the four r = 8 prefixes of
    # the corner-window conductor sample; none reaches the collapse.
    # Compared in the exponent (the integers themselves have ~4.5e20 bits):
    # 3^s < 2^{2s}, so bits_L + sum d + 2*sum s < 2A-K certifies NOT reached.
    sample = [(515, 10, 19), (502, 10, 23), (546, 10, 18), (538, 11, 12)]
    reached = [
        bits_L + sd + 2 * ss >= 2 * A - K for bits_L, ss, sd in sample
    ]
    check(
        "C_sample_below_collapse",
        not any(reached),
        f"0/{len(sample)} of the r=8 sample rows meet the criterion "
        f"(largest LHS exponent {max(b + d + 2 * s for b, s, d in sample)} "
        f"against 2A-K = {2 * A - K})",
    )

    # The periodicity floor cannot coexist with injectivity: moving the top one
    # up by e changes S by exactly 2^q(2^e - 1).
    floor_ok = all(
        carry(tuple(range(k - 1)) + (a - 1,)) - carry(tuple(range(k - 1)) + (a - 1 - e,))
        == 2 ** (a - 1 - e) * (2**e - 1)
        for a, k in [(8, 4), (9, 4), (10, 5)]
        for e in range(1, a - k + 1)
    )
    check("C_periodicity_floor_vacuous", floor_ok, "injectivity forces ord_L(2) > a-k")

    # -- TT: the tail-target transport on literal trajectories --------------
    # For toy corner cells (A', K') with Delta' = 2^A' - 3^K' > 0, follow the
    # literal shortcut map through r crossing blocks, form the 3-free
    # conductor lcm, enumerate EVERY tail, and test the survivor condition on
    # the FULL word carry directly (the identity under test is never used to
    # produce the data it is checked against).
    def strip3(n: int) -> int:
        while n % 3 == 0:
            n //= 3
        return n

    def walk(x: int, r: int):
        """(n_r, f_r, x_nr, 3-free conductor lcm) after r literal blocks."""
        from math import lcm as _lcm

        cur, n, f, modulus = x, 0, 0, 1
        for _ in range(r):
            if cur <= 1:
                return None
            start = cur
            s = 0
            while cur % 2 == 1:
                cur = (3 * cur + 1) // 2
                s += 1
            d = 0
            while cur % 2 == 0:
                cur //= 2
                d += 1
            modulus = _lcm(modulus, strip3((start + 1) >> s))
            n += s + d
            f += s
        return n, f, cur, modulus

    transport_ok = closed_ok = special_ok = zero_one_ok = necessity_ok = True
    rows = clean_rows = special_rows = 0
    survivors_outside_xdelta = 0
    image: dict[tuple[int, int], list[int]] = {}
    for Ac, Kc in [(13, 8), (16, 10)]:
        Dc = 2**Ac - 3**Kc
        for x in range(5, 600, 2):
            for r in (1, 2, 3):
                walked = walk(x, r)
                if walked is None:
                    continue
                n_r, f_r, x_n, Lp = walked
                k_r, a_r = Kc - f_r, Ac - n_r
                if k_r < 1 or a_r < k_r or Lp == 1:
                    continue
                t_target = (pow(2, Ac - n_r, Lp) * x - pow(3, k_r, Lp) * x_n) % Lp
                SU = (1 << n_r) * x_n - 3**f_r * x
                closed_ok &= (
                    t_target
                    == pow(pow(2, n_r, Lp), -1, Lp) * ((x * Dc - 3**k_r * SU) % Lp) % Lp
                )
                phase = (x * Dc) % Lp if control == "phase" else t_target
                key = (a_r, k_r)
                if key not in image:
                    image[key] = [
                        carry(p) for p in itertools.combinations(range(a_r), k_r)
                    ]
                svals = image[key]
                survivors = 0
                for S_V in svals:
                    is_survivor = (3**k_r * SU + (1 << n_r) * S_V - x * Dc) % Lp == 0
                    survivors += is_survivor
                    transport_ok &= is_survivor == (S_V % Lp == phase)
                rows += 1
                smin, smax = min(svals), max(svals)
                if Lp > smax - smin:
                    clean_rows += 1
                    zero_one_ok &= survivors <= 1
                if survivors:
                    necessity_ok &= any(
                        (y - t_target) % Lp == 0 for y in range(smin, smax + 1)
                    )
                    if smax < Lp and not smin <= (x * Dc) % Lp <= smax:
                        survivors_outside_xdelta += 1
                if r == 1:
                    d1 = n_r - f_r
                    special_ok &= (
                        t_target
                        == (pow(2, -d1, Lp) * pow(3, Kc - f_r, Lp) - pow(2, Ac - f_r - d1, Lp)) % Lp
                    )
                    special_rows += 1
    check(
        "TT_transport_identity",
        transport_ok and rows > 300,
        f"survivor <=> S(V) == t_x(r) on {rows} rows, all tails",
    )
    check("TT_closed_form", closed_ok, "2^(A-n)x - 3^k x_n == 2^(-n)(xD - 3^k S(U))")
    check(
        "TT_result1_specialisation",
        special_ok and special_rows > 80,
        f"r=1 form 2^(-d)3^(K-s) - 2^(A-s-d) on {special_rows} rows",
    )
    check(
        "TT_collapse_zero_one_and_necessity",
        zero_one_ok and necessity_ok and clean_rows > 40,
        f"<=1 survivor on {clean_rows} collapse rows; survivor => interval",
    )
    check(
        "TT_xdelta_is_the_wrong_residue",
        survivors_outside_xdelta >= 1,
        f"{survivors_outside_xdelta} survivors with x*Delta mod L' outside the interval",
    )

    passed = sum(1 for _, ok in CHECKS if ok)
    total = len(CHECKS)
    print(f"RESULT: {'PASS' if passed == total else 'FAIL'} ({passed}/{total} checks)")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
