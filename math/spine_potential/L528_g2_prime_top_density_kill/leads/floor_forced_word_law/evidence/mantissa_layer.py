#!/usr/bin/env python3
"""Exact evidence for the witness word's mantissa layer.

The raw map is the Lagarias T (x -> x/2 on even, (3x+1)/2 on odd); anchors
and their data are read off genuine orbits, never off algebraic surrogates.
Exact integer / Fraction arithmetic throughout; every check is an assert, so
exit 0 is the verdict.  Expected runtime: about one to two minutes at the
default parameters.

Sections:

  A  the mantissa hop law and its exact matching condition, on genuine orbits
  B  the anchor-layer lifting cylinder, by exhaustive orbit walk, with
     two-sided modulus minimality (the +1 endpoint-parity bit is forced)
  C  the one-hop counterexample against the one-bit-smaller modulus
  D  constant word d=2,g=1: the 2-adic seed is -1, and the prefix-length cap
  E  twin lane: 8m' = 9m - 1 has seed +1, realized by the 3x-1 cycle
  F  greedy witness word: band base case + induction constants
  G  endpoint coset statistics
  H  eventually periodic anchor words are uniformly dead (sign dichotomy)
  I  corner seed-counting bound (per-hop seed-entropy deficit)
  J  the rationality-kill line, and exactly why it fails
  K  sign mutation: cylinder residues never realize under the flipped carry
  L  the coset-floor identity at every bite index
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path



def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    """Lagarias T on the integers."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def anchor_word(x0: int, hops: int) -> tuple[list[int], list[int], list[int], int]:
    """Walk the raw T orbit and read (depths, gaps, mantissas, endpoint)."""
    assert x0 > 0 and x0 % 2 == 1
    x = x0
    ds: list[int] = []
    gs: list[int] = []
    ms: list[int] = []
    for _ in range(hops):
        d = v2(x + 1)
        ds.append(d)
        ms.append((x + 1) >> d)
        for _ in range(d):          # d odd-type T steps
            assert x % 2 == 1
            x = T(x)
        assert x % 2 == 0           # the reset lands even
        g = v2(x)
        gs.append(g)
        for _ in range(g):          # g halvings
            x = T(x)
        assert x % 2 == 1
    d = v2(x + 1)
    ds.append(d)
    ms.append((x + 1) >> d)
    return ds, gs, ms, x


def carry(ds: list[int], gs: list[int]) -> tuple[int, int, int]:
    """H_N, D_N, C_N with 2^H m_N = 3^D m_0 + C."""
    h = d = c = 0
    for j, g in enumerate(gs):
        c = 3 ** ds[j] * c + (1 << h) * ((1 << g) - 1)
        h += g + ds[j + 1]
        d += ds[j]
    return h, d, c


def cylinder(ds: list[int], gs: list[int]) -> tuple[int, int]:
    h, d, c = carry(ds, gs)
    mod = 1 << (h + 1)
    return ((1 << h) - c) * pow(3, -d, mod) % mod, mod


def word_of(m0: int, d0: int, hops: int) -> tuple[list[int], list[int]]:
    ds, gs, _, _ = anchor_word((1 << d0) * m0 - 1, hops)
    return ds, gs


# --------------------------------------------------------------- A: hop law
def section_a(seed_limit: int, hops: int) -> dict[str, object]:
    hops_checked = 0
    for x0 in range(1, seed_limit, 2):
        ds, gs, ms, _ = anchor_word(x0, hops)
        for j, g in enumerate(gs):
            # (1) the hop law, read off the raw orbit
            assert (1 << (g + ds[j + 1])) * ms[j + 1] == 3 ** ds[j] * ms[j] + (1 << g) - 1
            # (2) exact matching, and that it forces the gap
            assert v2(3 ** ds[j] * ms[j] + (1 << g) - 1) == g + ds[j + 1]
            assert v2(3 ** ds[j] * ms[j] - 1) == g
            # the unrolled form (4)
            h, d, c = carry(ds[: j + 2], gs[: j + 1])
            assert (1 << h) * ms[j + 1] == 3 ** d * ms[0] + c
            hops_checked += 1
    # Proposition 1's converse is vacuous nowhere: exhibit a state where the
    # matching condition fails, so (2) is a real hypothesis and not automatic.
    fails = 0
    for m in range(1, 200, 2):
        if v2(3 ** 1 * m + 2 ** 1 - 1) != 1 + 1:
            fails += 1
    assert fails
    return {
        "orbit_hops_checked": hops_checked,
        "matching_condition_is_restrictive": fails,
    }


# ------------------------------------------------- B: Proposition 2 lifting
def section_b(maxdg: int) -> dict[str, object]:
    words = seeds = 0
    minimality_confirmations = 0
    for d0 in range(1, maxdg + 1):
        for g0 in range(1, maxdg + 1):
            for d1 in range(1, maxdg + 1):
                for tail in [None] + [(g1, d2) for g1 in range(1, maxdg + 1)
                                      for d2 in range(1, maxdg + 1)]:
                    ds = [d0, d1] if tail is None else [d0, d1, tail[1]]
                    gs = [g0] if tail is None else [g0, tail[0]]
                    res, mod = cylinder(ds, gs)
                    h, _, _ = carry(ds, gs)
                    assert mod == 1 << (h + 1) and res % 2 == 1
                    # exhaustive: every odd m0 below two full moduli, by ORBIT
                    for m0 in range(1, 2 * mod, 2):
                        got = word_of(m0, d0, len(gs)) == (ds, gs)
                        assert got == (m0 % mod == res), (ds, gs, m0)
                        seeds += 1
                    # minimality of the modulus: the class translate still
                    # realizes, so no larger modulus is forced ...
                    assert word_of(res + mod, d0, len(gs)) == (ds, gs)
                    # ... and the planned-modulus translate does not, so no
                    # smaller modulus suffices.
                    assert word_of(res + (1 << h), d0, len(gs)) != (ds, gs)
                    minimality_confirmations += 1
                    words += 1
    return {
        "words_exhausted_by_orbit": words,
        "odd_seeds_walked": seeds,
        "modulus_minimality_both_sides": minimality_confirmations,
    }


# ------------------------------------------------------- C: counterexample
def section_c() -> dict[str, object]:
    # the planned modulus for (d0,g0,d1)=(1,1,1) is 2^(g0+d1) = 4
    ds, gs = [1, 1], [1]
    res, mod = cylinder(ds, gs)
    assert (res, mod) == (1, 8)
    rows = []
    for m0 in (1, 5):
        x0 = 2 * m0 - 1
        w = word_of(m0, 1, 1)
        rows.append({"m0": m0, "x0": x0, "word": [w[0][0], w[1][0], w[0][1]],
                     "realizes_(1,1,1)": w == (ds, gs)})
    assert rows[0]["realizes_(1,1,1)"] and not rows[1]["realizes_(1,1,1)"]
    assert 1 % 4 == 5 % 4 and v2(3 * 5 + 1) == 4
    return {"corrected_cylinder": "1 mod 8", "planned_modulus": 4, "rows": rows}


# ---------------------------------------------------------- D: constant word
def section_d(nmax: int) -> dict[str, object]:
    rows = []
    for n in (1, 2, 5, 20, 100, nmax):
        ds, gs = [2] * (n + 1), [1] * n
        res, mod = cylinder(ds, gs)
        assert mod == 1 << (3 * n + 1) and res == mod - 1
        rows.append({"N": n, "modulus_exponent": 3 * n + 1, "residue": "-1"})
    # closed form, exactly
    for m0 in (1, 3, 15, 4095):
        m = Fraction(m0)
        for _ in range(20):
            m = (9 * m + 1) / 8
        assert m + 1 == Fraction(9 ** 20, 8 ** 20) * (m0 + 1)
    # the prefix-length cap: v2(m0+1) >= 3N+1 is exactly the cylinder
    caps = []
    for m0 in range(1, 4096, 2):
        n = 0
        while True:
            ds, gs = [2] * (n + 2), [1] * (n + 1)
            if word_of(m0, 2, n + 1) != (ds, gs):
                break
            n += 1
        assert n == max(0, (v2(m0 + 1) - 1) // 3)
        caps.append(n)
    return {"rows": rows, "max_prefix_len_below_4096": max(caps),
            "cap_formula": "N_max = floor((v2(m0+1)-1)/3)"}


# ------------------------------------------------------------- E: twin lane
def section_e() -> dict[str, object]:
    """3x-1 lane: completion is (x-1), carry is -(2^g-1)."""
    def Tm(x: int) -> int:
        return (3 * x - 1) // 2 if x % 2 else x // 2

    def twin_hop(x: int) -> tuple[int, int, int, int]:
        d = v2(x - 1)
        m = (x - 1) >> d
        for _ in range(d):
            assert x % 2 == 1
            x = Tm(x)
        assert x % 2 == 0
        g = v2(x)
        for _ in range(g):
            x = Tm(x)
        return d, m, g, x

    # the twin hop law, on the genuine 3x-1 orbit.  x=1 is the twin's
    # degenerate point (its completion x-1 vanishes), so such orbits stop.
    checked = 0
    degenerate = 0
    for m0 in range(1, 400, 2):
        x = (1 << 2) * m0 + 1
        for _ in range(6):
            if x == 1:
                degenerate += 1
                break
            d, m, g, xp = twin_hop(x)
            if xp == 1:
                degenerate += 1
                break
            dp = v2(xp - 1)
            mp = (xp - 1) >> dp
            assert (1 << (g + dp)) * mp == 3 ** d * m - ((1 << g) - 1)
            x = xp
            checked += 1
    # the constant word d=2,g=1 IS realized on the twin: m=1, the 5<->7 cycle
    x, seen = 5, []
    for _ in range(8):
        d, m, g, xp = twin_hop(x)
        seen.append({"x": x, "d": d, "m": m, "g": g})
        assert (d, m, g) == (2, 1, 1)
        x = xp
    assert x == 5
    fixed_plus = Fraction(1, 1)      # 8f = 9f - 1  =>  f = 1
    assert 8 * fixed_plus == 9 * fixed_plus - 1
    fixed_minus = Fraction(-1, 1)    # 8f = 9f + 1  =>  f = -1
    assert 8 * fixed_minus == 9 * fixed_minus + 1
    return {
        "twin_hops_checked": checked,
        "twin_degenerate_stops_at_x_eq_1": degenerate,
        "twin_constant_word_realized_by": 5,
        "twin_cycle": [r["x"] for r in seen[:2]],
        "plus_lane_fixed_point": -1,
        "twin_fixed_point": 1,
    }


# ------------------------------------------------- F: greedy word, band proof
def greedy_depths(count: int) -> list[int]:
    """d_j for the target rho_j ~ 2 log2(j+2) greedy gap-one word."""
    ds: list[int] = []
    dsum = 0
    for j in range(count):
        if j < 74:
            d = 2
        else:
            # rho_j < 2 log2(j+2)  <=>  3^D_j < 2^(D_j+j) (j+2)^2
            d = 2 if 3 ** dsum < (1 << (dsum + j)) * (j + 2) ** 2 else 1
        ds.append(d)
        dsum += d
    return ds


def section_f(limit: int) -> dict[str, object]:
    ds = greedy_depths(limit + 1)
    dsum = 0
    band = 0
    terms = 0
    for j, d in enumerate(ds):
        if j >= 74:
            centre = (1 << (dsum + j)) * (j + 2) ** 2
            # rho_j > 2log2(j+2) - 1  <=>  2*3^D > 2^(D+j)(j+2)^2
            assert 2 * 3 ** dsum > centre
            # rho_j < 2log2(j+2) + 1  <=>  3^D < 2*2^(D+j)(j+2)^2
            assert 3 ** dsum < 2 * centre
            band += 1
            h_j = j + dsum - ds[0] + d
            assert 3 * (j + 2) ** 2 * (1 << h_j) < 3 ** (dsum + d)
            terms += 1
        dsum += d
    # The band is not merely observed: it is an induction.  Step sizes, exact.
    #   d=2:  rho increases by  2 log2 3 - 3   = log2(9/8) > 0
    #   d=1:  rho changes by      log2 3 - 2   = log2(3/4) < 0
    # Invariant |rho_j - tau_j| < 1 propagates once
    #   tau_{j+1} - tau_j = 2 log2((j+3)/(j+2)) <= log2(9/8),  i.e.
    #   (j+3)^2 * 8 <= (j+2)^2 * 9   <=>   j >= 8*(1+sqrt(2)) - 3 ~= 16.3
    j_ind = None
    for j in range(1, 200):
        if 8 * (j + 3) ** 2 <= 9 * (j + 2) ** 2:
            j_ind = j
            break
    assert j_ind is not None and j_ind <= 74
    # both induction branches, as exact rational inequalities on 2^rho
    #   up-branch  : rho_j < tau_j        =>  rho_{j+1} < tau_{j+1} + 1 needs
    #                log2(9/8) <= 1                              (true)
    #                rho_{j+1} > tau_{j+1} - 1 needs
    #                log2(9/8) >= tau_{j+1} - tau_j              (j >= j_ind)
    #   down-branch: rho_j >= tau_j       =>  rho_{j+1} < tau_{j+1} + 1 needs
    #                log2(3/4) <= 1                              (true)
    #                rho_{j+1} > tau_{j+1} - 1 needs
    #                log2(4/3) + (tau_{j+1} - tau_j) <= 1, i.e.
    #                (4/3) * ((j+3)/(j+2))^2 <= 2                (j >= 1)
    assert Fraction(9, 8) <= 2
    assert Fraction(3, 4) <= 2
    for j in range(j_ind, 5000):
        assert Fraction(4, 3) * Fraction((j + 3) ** 2, (j + 2) ** 2) <= 2
        assert 8 * (j + 3) ** 2 <= 9 * (j + 2) ** 2
    return {
        "band_indices_verified": band,
        "series_majorants_verified": terms,
        "induction_valid_from_index": j_ind,
        "band_status": "proved for all j>=74 by induction off the verified base",
        "depth_mean_2000": str(Fraction(sum(ds[:2000]), 2000)),
    }


# ------------------------------------------------------ G: endpoint cosets
def section_g(limit: int) -> dict[str, object]:
    ds = greedy_depths(limit + 1)
    rows = []
    for n in sorted({min(n, limit) for n in (74, 100, 200, 500, 1000, limit)}):
        pre, gs = ds[: n + 1], [1] * n
        h, d, c = carry(pre, gs)
        mod3 = 3 ** d
        b_n = c * pow(2, -h, mod3) % mod3
        rows.append({
            "N": n, "H": h, "D": d,
            "b_N_bits": b_n.bit_length(),
            "3^D_bits": mod3.bit_length(),
            "quadratic_target_bits": int(4 * (n + 2) ** 2).bit_length(),
        })
    return {"rows": rows,
            "reading": "b_N sits at nearly full 3^D length; the realization "
                       "requirement is b_N = m_N = O(N^2)"}


# --------------------------------------- H: eventually periodic words, dead
def section_h(period_limit: int) -> dict[str, object]:
    """m_q is forced to the period's rational fixed point; sign decides."""
    expanding_killed = 0
    contracting_cycles = 0
    rows = []
    # all periodic gap-one words with depths in {1,2} up to period 4, plus a
    # sweep with general gaps, to confirm the dichotomy has no third case
    tested = 0
    for p in range(1, period_limit + 1):
        for mask in range(4 ** p):
            depths = [(mask >> (2 * i)) % 4 + 1 for i in range(p)]
            for gmask in range(3 ** p):
                gaps = [(gmask // 3 ** i) % 3 + 1 for i in range(p)]
                ds = depths + [depths[0]]
                gs = gaps
                h, d, c = carry(ds, gs)
                assert c % 2 == 1                     # carry odd
                assert (1 << h) != 3 ** d             # no critical case
                fixed = Fraction(c, (1 << h) - 3 ** d)
                integral = fixed.denominator == 1
                if 3 ** d > (1 << h):
                    assert fixed < 0
                    expanding_killed += 1
                else:
                    assert fixed > 0
                    if integral:
                        contracting_cycles += 1
                # the 2-adic forcing: cylinder residues converge to `fixed`
                reps = []
                for k in (1, 2, 3, 6):
                    dsk = depths * k + [depths[0]]
                    gsk = gaps * k
                    res, mod = cylinder(dsk, gsk)
                    reps.append((res, mod))
                    # `fixed` lies in every cylinder (odd denominator)
                    den = ((1 << h) - 3 ** d) % mod
                    assert (fixed.numerator * pow(fixed.denominator, -1, mod)
                            - res) % mod == 0, (depths, gaps, k)
                    assert den % 2 == 1
                tested += 1
                if len(rows) < 6:
                    rows.append({"depths": depths, "gaps": gaps,
                                 "H": h, "D": d, "C": c,
                                 "fixed_point": str(fixed),
                                 "integral": integral,
                                 "expanding": 3 ** d > (1 << h)})
    # the constant corner word is the p=1 expanding instance
    h, d, c = carry([2, 2], [1])
    assert (h, d, c) == (3, 2, 1) and Fraction(c, (1 << h) - 3 ** d) == -1
    # and a contracting instance really is a cycle: d=1,g=1 -> m=1, x=1, the
    # trivial cycle -- mean depth 1 < 1/(log2 3 - 1), so it lands contracting
    h1, d1, c1 = carry([1, 1], [1])
    f1 = Fraction(c1, (1 << h1) - 3 ** d1)
    assert f1 == 1
    ds1, gs1 = word_of(1, 1, 4)
    assert ds1 == [1] * 5 and gs1 == [1] * 4      # x=1 is the trivial cycle
    # Mutation control: contracting does not imply integral.  This period has
    # 8m' = 3m + 3 and positive rational fixed point 3/5.
    hn, dn, cn = carry([1, 1], [2])
    nonintegral = Fraction(cn, (1 << hn) - 3 ** dn)
    assert (hn, dn, cn, nonintegral) == (3, 1, 3, Fraction(3, 5))
    return {
        "periodic_words_tested": tested,
        "expanding_words_killed": expanding_killed,
        "contracting_integral_cycles": contracting_cycles,
        "contracting_nonintegral_control": str(nonintegral),
        "sample": rows,
        "constant_corner_is_p1_expanding": True,
        "trivial_cycle_word": "d=1,g=1 repeated, m=1, x=1",
    }


# ---------------------------------------- I: corner seed-counting bound
def section_i(check_len: int, count_len: int, count_bound: int) -> dict[str, object]:
    # exact identities.  In mantissa coordinates each corner word owns one
    # class mod 2^{H_N+1}; in seed coordinates (x_0 = 2^{d_0} m_0 - 1) it owns
    # one class mod 2^{d_0+H_N+1}.  Hence the two cylinder-mass identities:
    for n in range(1, check_len + 1):
        mant = Fraction(0)
        seed = Fraction(0)
        for mask in range(1 << (n + 1)):
            depths = [1 + ((mask >> i) & 1) for i in range(n + 1)]
            ds, gs = depths, [1] * n
            h, _, _ = carry(ds, gs)
            mant += Fraction(1, 1 << h)
            seed += Fraction(1, 1 << (depths[0] + h))
        assert mant == 2 * Fraction(3, 8) ** n, (n, mant)
        assert seed == Fraction(3, 4) * Fraction(3, 8) ** n, (n, seed)
    # empirical count against the bound  M (3/8)^N + 2^(N+1)
    observed = 0
    for x0 in range(1, count_bound, 2):
        dsw, gsw, _, _ = anchor_word(x0, count_len)
        if all(g == 1 for g in gsw) and all(dd in (1, 2) for dd in dsw):
            observed += 1
    bound = (Fraction(3 * count_bound, 8) * Fraction(3, 8) ** count_len
             + (1 << (count_len + 1)))
    assert observed <= bound
    return {
        "mantissa_identity": "sum_{w in W_N} 2^{-H_N} = 2 (3/8)^N",
        "seed_identity": "sum_{w in W_N} 2^{-(d_0+H_N)} = (3/4) (3/8)^N",
        "identities_checked_to_N": check_len,
        "per_hop_seed_entropy_deficit_bits": "log2(4/3) = 0.41504",
        "count_len": count_len,
        "odd_x0_below": count_bound,
        "observed_corner_prefix_seeds": observed,
        "bound_fraction": [bound.numerator, bound.denominator],
        "exponent": "corner seeds below M number at most 2 M^(1/2.41504) = 2 M^0.41407",
    }


# ------------------------------- J: the rationality kill, and why it fails
def section_j() -> dict[str, object]:
    """A periodic word's 2-adic seed is rational because the seed series is
    geometric with a rational closed form valid in every completion where it
    converges.  The tempting extension -- 'aperiodic word => m_* irrational
    => never a positive integer' -- is FALSE: a divergent integer orbit would
    have m_* = m_0 in Z_{>0} with an aperiodic word.  Exhibited here on a
    finite surrogate: an aperiodic-prefix word whose 2-adic seed IS a small
    positive integer at every checked length."""
    # constant word: geometric sum equals 1 in R and in Q_2 alike
    s = sum(Fraction(8 ** k, 9 ** (k + 1)) for k in range(400))
    assert Fraction(1) - s == Fraction(8 ** 400, 9 ** 400)
    # a genuine integer seed with a non-periodic (long, varied) word: its
    # cylinder residue IS that integer, so rationality of m_* proves nothing
    x0 = 27
    ds, gs, ms, _ = anchor_word(x0, 12)
    assert len(set(zip(ds, gs + [0]))) > 2      # word is varied, not constant
    res, mod = cylinder(ds, gs)
    assert ms[0] % mod == res % mod
    return {
        "geometric_sums_agree_across_completions": True,
        "rationality_kill": "REFUTED",
        "reason": ("m_* rational does not force eventual periodicity: a "
                   "divergent integer orbit has m_* = m_0 in Z_{>0} with an "
                   "aperiodic word.  Only eventual periodicity of the WORD "
                   "(section H) yields a closed-form m_*."),
        "witness_seed": x0,
        "witness_word_depths": ds,
        "witness_word_gaps": gs,
    }



# --------------------------------- K: sign mutation on the cylinder residues
def realize_by_orbit(m0: int, d0: int, hops: int, ds: list[int], gs: list[int]) -> bool:
    return word_of(m0, d0, hops) == (ds, gs)


def section_k(maxdg: int) -> dict[str, int]:
    """The carry sign is load-bearing: under the sign-flipped recursion
    z = 3^d m - (2^g - 1) the corrected cylinder residue must FAIL to
    realize its word, for every word.  The failure is forced at the first
    hop: the true residue has v_2(3^d m + 2^g - 1) = g + d' >= 2 exactly,
    so the mutant value differs by 2(2^g - 1) and has v_2 = 1 < g + d'."""
    fired = 0
    for d0 in range(1, maxdg + 1):
        for g0 in range(1, maxdg + 1):
            for d1 in range(1, maxdg + 1):
                for tail in [None] + [(g1, d2) for g1 in range(1, maxdg + 1)
                                      for d2 in range(1, maxdg + 1)]:
                    ds = [d0, d1] if tail is None else [d0, d1, tail[1]]
                    gs = [g0] if tail is None else [g0, tail[0]]
                    res, _ = cylinder(ds, gs)
                    assert realize_by_orbit(res, d0, len(gs), ds, gs)
                    # the sign-mutant walk
                    m, ok = res, True
                    for j, g in enumerate(gs):
                        z = 3 ** ds[j] * m - ((1 << g) - 1)
                        h = g + ds[j + 1]
                        if z <= 0 or v2(z) != h or v2(3 ** ds[j] * m - 1) != g:
                            ok = False
                            break
                        m = z >> h
                        if m % 2 == 0:
                            ok = False
                            break
                    assert not ok, (ds, gs)
                    fired += 1
    assert fired
    return {"sign_mutations_fired": fired}


# ------------------------------------- L: the coset-floor identity, checked
def section_l(limit: int) -> dict[str, object]:
    """For any word prefix, at most one cylinder seed has endpoint mantissa
    below 3^{D_N} -- the least positive representative r_N, exactly when
    (3^{D_N} r_N + C_N)/2^{H_N} < 3^{D_N} -- and in that case that endpoint
    IS b_N.  So the endpoint-coset comparison is an identity on the one
    admissible candidate and can exclude no seed at any finite index; its
    refutable content is the boundedness of (r_N)."""
    ds = greedy_depths(limit + 1)
    rows = []
    bites = 0
    for n in sorted({min(n, limit) for n in (74, 100, 200, 500, 1000, limit)}):
        pre, gs = ds[: n + 1], [1] * n
        h, d, c = carry(pre, gs)
        mod2 = 1 << (h + 1)
        r = ((1 << h) - c) * pow(3, -d, mod2) % mod2
        mod3 = 3 ** d
        b_n = c * pow(2, -h, mod3) % mod3
        num = 3 ** d * r + c
        assert num % (1 << h) == 0          # r_N lies in the cylinder
        m_end = num >> h
        # successive cylinder seeds differ in endpoint by 2 * 3^D, so at
        # most one endpoint is below 3^D
        assert (3 ** d * (r + mod2) + c) >> h == m_end + 2 * mod3
        bite = m_end < mod3
        if bite:
            assert m_end == b_n, n          # the identity
            bites += 1
        rows.append({"N": n, "bite": bite, "m_end_bits": m_end.bit_length(),
                     "b_N_bits": b_n.bit_length()})
    assert bites                            # the identity regime is exercised
    # the constant word never enters the bite regime: its floor is the
    # full modulus
    for n in (5, 20, 100):
        h, d, c = carry([2] * (n + 1), [1] * n)
        mod2 = 1 << (h + 1)
        r = ((1 << h) - c) * pow(3, -d, mod2) % mod2
        assert r == mod2 - 1
        assert (3 ** d * r + c) >> h >= 3 ** d
    return {"rows": rows, "bite_indices_checked": bites,
            "reading": "the endpoint-coset route is an identity at every "
                       "bite index; its refutable content is boundedness "
                       "of (r_N)"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path,
                    default=Path(__file__).parent / "output" / "mantissa_layer")
    ap.add_argument("--seed-limit", type=int, default=4001)
    ap.add_argument("--hops", type=int, default=8)
    ap.add_argument("--lift-maxdg", type=int, default=4)
    ap.add_argument("--band-limit", type=int, default=2000)
    ap.add_argument("--period-limit", type=int, default=3)
    ap.add_argument("--count-len", type=int, default=6)
    ap.add_argument("--count-bound", type=int, default=200000)
    args = ap.parse_args()

    report: dict[str, object] = {"python": sys.version,
                                 "arithmetic": "exact int/Fraction, no floats"}
    report["A_hop_law"] = section_a(args.seed_limit, args.hops)
    report["B_lifting"] = section_b(args.lift_maxdg)
    report["C_counterexample"] = section_c()
    report["D_constant_word"] = section_d(300)
    report["E_twin"] = section_e()
    report["F_band"] = section_f(args.band_limit)
    report["G_endpoint_coset"] = section_g(args.band_limit)
    report["H_periodic_words"] = section_h(args.period_limit)
    report["I_seed_counting"] = section_i(8, args.count_len, args.count_bound)
    report["J_rationality_kill"] = section_j()
    report["K_sign_mutation"] = section_k(args.lift_maxdg)
    report["L_coset_floor_identity"] = section_l(args.band_limit)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    lines = [
        "WITNESS-WORD MANTISSA LAYER: EXACT EVIDENCE",
        f"A  orbit hops re-derived: {report['A_hop_law']['orbit_hops_checked']}",
        f"B  words exhausted by ORBIT walk: {report['B_lifting']['words_exhausted_by_orbit']}"
        f"  odd seeds: {report['B_lifting']['odd_seeds_walked']}",
        f"B  modulus minimal both sides: {report['B_lifting']['modulus_minimality_both_sides']}",
        "C  planned modulus 4 vs corrected 1 mod 8: m0=5 realizes (1,1,d1=3) -> REFUTED",
        f"D  constant word cylinder = -1; longest prefix below 4096: "
        f"{report['D_constant_word']['max_prefix_len_below_4096']}",
        f"E  twin lane: constant word REALIZED by x=5 (3x-1 cycle), fixed point +1",
        f"F  band verified {report['F_band']['band_indices_verified']} indices; "
        f"{report['F_band']['band_status']}",
        f"G  b_N bits vs 3^D bits: "
        f"{report['G_endpoint_coset']['rows'][-1]['b_N_bits']} vs "
        f"{report['G_endpoint_coset']['rows'][-1]['3^D_bits']}",
        f"H  periodic words tested {report['H_periodic_words']['periodic_words_tested']}: "
        f"expanding killed {report['H_periodic_words']['expanding_words_killed']}, "
        f"contracting integral cycles {report['H_periodic_words']['contracting_integral_cycles']}; "
        f"nonintegral control {report['H_periodic_words']['contracting_nonintegral_control']}",
        f"I  seed identity 2(3/8)^N verified to N=8; corner seeds below M are "
        f"O(M^0.4141); observed {report['I_seed_counting']['observed_corner_prefix_seeds']} "
        f"<= exact bound "
        f"{report['I_seed_counting']['bound_fraction'][0]}/"
        f"{report['I_seed_counting']['bound_fraction'][1]}",
        "J  rationality kill: REFUTED (m_* rational does not force periodicity)",
        f"K  sign mutations fired per word: "
        f"{report['K_sign_mutation']['sign_mutations_fired']}",
        f"L  coset-floor identity holds at "
        f"{report['L_coset_floor_identity']['bite_indices_checked']} bite indices",
        "ALL CHECKS PASSED",
    ]
    (args.output_dir / "REPORT.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
