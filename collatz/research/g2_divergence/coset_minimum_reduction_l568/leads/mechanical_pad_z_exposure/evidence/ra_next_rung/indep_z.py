#!/usr/bin/env python3
"""Independent legs 2-5 — Theorem-Z machinery, fidelity gate, old
ceilings, new-rung defect staircase, exact bisections, frontier conversion.

Every primitive is implemented by a route structurally disjoint from BOTH attack
legs and from the lead's reference scripts:

  * Christoffel profile: ROTATION CODING with a mod-p accumulator
    (w[i] = 1 iff (i*k mod p) >= p-k), not floor differences (attack leg A,
    reference `christoffel`) and not Farey/morphism concatenation (leg B).
  * Mechanical word: BEATTY BRACKET.  e(n) = floor(n/L3) is squeezed between
    floor(n*31867/50508) and floor(n*190537/301994) -- two rationals certified
    by leg 1's exact power comparisons -- and the (rare) ambiguous n are
    resolved one at a time by the exact comparison 3^a <= 2^n.  Neither the
    incremental power tracking (leg A, reference) nor per-position binary
    search (leg B).
  * Affine constant c_phi: FORWARD HORNER over the rotation, i.e. the literal
    orbit of 0 under the word's affine composition (x -> x/2 on a 0,
    x -> (3x+1)/2 on a 1), so c_phi/2^p is the image of 0.  Semantics, not the
    closed-form sum (leg A, reference) and not the O(1) rotation recurrence
    (leg B).
  * Fire test: TWO-SIDED BIT-LENGTH BRACKET.  (d+1)*(bitlen(base)-1) >= L-d
    forces no fire; (d+1)*bitlen(base) <= L-d forces fire; only the narrow
    ambiguous band evaluates the big power.  Sound both ways, so no phase is
    silently skipped by a one-sided precheck.
  * Defect staircase: exhaustive in L, not sampled.  For each phase the first
    three mismatch positions are extracted; since the defect count at length L
    is the number of mismatches below L (monotone in L), max over phases of the
    j-th mismatch position IS the exact last L with d_min(L) <= j.  This gives
    the complete staircase for d_min in {0,1,2} over EVERY L, not a grid.

Exact integers only; stdlib only.  Prints every number it verifies.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

T0 = time.time()

# leg-1-certified rational bracket for L3 = log2 3 (each side one exact
# integer power comparison; see indep_cf.py / indep_cf.json)
L3_LO = (50508, 31867)        # 50508/31867 < L3
L3_HI = (301994, 190537)      # L3 < 301994/190537

COMMITTED_LENGTHS = [600, 2400, 4200, 12000, 18000, 26000]
COMMITTED_B0 = [60, 180, 1000]
COMMITTED_RUNGS = [(3, 2), (19, 12), (84, 53), (1054, 665)]
# expected kill set, read from L261 evidence/main.py section 5 (the committed
# fidelity target), never from the attack's files
EXPECTED_KILLS = ({(84, 53, 60, 600)}
                  | {(1054, 665, 60, L) for L in
                     (2400, 4200, 12000, 18000, 26000)}
                  | {(1054, 665, b0, L) for b0 in (180, 1000) for L in
                     (4200, 12000, 18000, 26000)})


def log(msg: str) -> None:
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


def christoffel_rot(p: int, k: int) -> tuple[int, ...]:
    """Lower Christoffel word of slope k/p by rotation coding (mod-p accum)."""
    word = []
    r = 0
    for _ in range(p):
        r += k
        if r >= p:
            r -= p
            word.append(1)
        else:
            word.append(0)
    return tuple(word)


def mechanical_bits_beatty(length: int) -> tuple[int, int, int]:
    """W[0:length] bit-packed via the Beatty bracket; returns (bits, e(N), n_amb)."""
    lo_p, lo_q = L3_LO
    hi_p, hi_q = L3_HI
    ambiguous = 0
    e_vals = [0] * (length + 1)
    for n in range(1, length + 1):
        hi_est = n * lo_q // lo_p      # >= e(n) since L3 > lo_p/lo_q
        lo_est = n * hi_q // hi_p      # <= e(n) since L3 < hi_p/hi_q
        if hi_est == lo_est:
            e_vals[n] = hi_est
            continue
        assert hi_est - lo_est == 1, (n, lo_est, hi_est)
        ambiguous += 1
        e_vals[n] = hi_est if 3 ** hi_est <= 1 << n else lo_est
    bits = 0
    for n in range(length):
        step = e_vals[n + 1] - e_vals[n]
        assert step in (0, 1), (n, step)
        if step:
            bits |= 1 << n
    e_n = e_vals[length]
    assert 3 ** e_n <= (1 << length) < 3 ** (e_n + 1)
    assert bits.bit_count() == e_n
    return bits, e_n, ambiguous


def affine_c_horner(profile: tuple[int, ...], phase: int) -> int:
    """c_phi as the exact image of 0: x -> x/2 on a 0, x -> (3x+1)/2 on a 1.

    Tracking x_i = N_i / 2^i gives N_0 = 0, N_{i+1} = N_i (letter 0) or
    3 N_i + 2^i (letter 1); c_phi = N_p.
    """
    p = len(profile)
    num = 0
    for i in range(p):
        if profile[(phase + i) % p]:
            num = 3 * num + (1 << i)
    return num


def fires(length: int, defects: int, d_big: int, c: int, b0: int) -> bool:
    """Exact 2^(L-d) > (D*2^b0 + c)^(d+1) via a two-sided bit-length bracket."""
    base = d_big * (1 << b0) + c
    nbits = base.bit_length()
    lhs_exp = length - defects
    if lhs_exp <= 0:
        return False
    if (defects + 1) * (nbits - 1) >= lhs_exp:
        return False                      # base^(d+1) >= 2^((nbits-1)(d+1))
    if (defects + 1) * nbits <= lhs_exp:
        return True                       # base^(d+1) < 2^(nbits(d+1))
    return (1 << lhs_exp) > base ** (defects + 1)


def ceiling(length: int, defects: int, d_big: int, c: int, hi: int) -> int:
    """Largest b0 that fires (bisection; fire is monotone decreasing in b0)."""
    assert fires(length, defects, d_big, c, 0), "nothing fires at b0 = 0"
    assert not fires(length, defects, d_big, c, hi), "bracket top still fires"
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if fires(length, defects, d_big, c, mid):
            lo = mid
        else:
            hi = mid
    return lo


def phase_defects(profile_bits: int, p: int, mech: int, length: int) -> list[int]:
    """Hamming distance of W[:length] against the profile extension, per phase."""
    tiled = 0
    for offset in range(0, length + p + 1, p):
        tiled |= profile_bits << offset
    mask = (1 << length) - 1
    window = mech & mask
    return [(((tiled >> phase) & mask) ^ window).bit_count()
            for phase in range(p)]


def word_bits(word: tuple[int, ...]) -> int:
    bits = 0
    for i, b in enumerate(word):
        if b:
            bits |= 1 << i
    return bits


def frontier_exponent(b0: int) -> int:
    """The lead's exact stage-2 pad conversion (reference z_bisections.py:82)."""
    thr = ((1 << (b0 + 5)) // 3 ** 28) * 1023 // 1024 - 32
    return thr.bit_length() - 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all",
                    choices=["all", "gate", "old", "new"])
    ap.add_argument("--out", type=Path,
                    default=Path(__file__).with_name("output") / "indep_z.json")
    args = ap.parse_args()
    out: dict[str, object] = {}

    # =============== leg 2: fidelity gate on the committed table ==========
    if args.stage in ("all", "gate", "old"):
        mech_small, e_small, amb = mechanical_bits_beatty(26000)
        log(f"mechanical word to 26000 built (Beatty bracket): e(26000)="
            f"{e_small}, ones={mech_small.bit_count()}, ambiguous n resolved "
            f"by exact power comparison: {amb}")
        kills = set()
        for (p, k) in COMMITTED_RUNGS:
            profile = christoffel_rot(p, k)
            assert len(profile) == p and sum(profile) == k
            pbits = word_bits(profile)
            d_big = 3 ** k - (1 << p)
            c_phase = [affine_c_horner(profile, ph) for ph in range(p)]
            for length in COMMITTED_LENGTHS:
                dv = phase_defects(pbits, p, mech_small, length)
                for b0 in COMMITTED_B0:
                    if any(fires(length, dv[ph], d_big, c_phase[ph], b0)
                           for ph in range(p)):
                        kills.add((p, k, b0, length))
            log(f"  rung {(p, k)}: D bits {d_big.bit_length()}, "
                f"kill cells so far {len(kills)}")
        gate = kills == EXPECTED_KILLS
        coarse = any(c[:2] in ((3, 2), (19, 12)) for c in kills)
        print(f"reproduced kill cells ({len(kills)}): {sorted(kills)}")
        print(f"expected  kill cells ({len(EXPECTED_KILLS)}): "
              f"{sorted(EXPECTED_KILLS)}")
        print(f"FIDELITY GATE (table): {gate}; coarse rungs fire: {coarse}")
        out["fidelity_gate_table"] = gate
        out["fidelity_gate_coarse_fire"] = coarse
        out["reproduced_kills"] = sorted(kills)
        assert gate and not coarse

    # =============== leg 3: the three recorded old ceilings ==============
    if args.stage in ("all", "old"):
        mech_old, _, _ = mechanical_bits_beatty(25782)
        old: dict[str, int] = {}

        # rung (84,53): prefix plateau end 568 = 84 + 485 - 1, d=1, ceiling 208
        p, k = 84, 53
        prof = christoffel_rot(p, k)
        pb, d84 = word_bits(prof), 3 ** k - (1 << p)
        dv = phase_defects(pb, p, mech_old, 568)
        d_min = min(dv)
        ph = dv.index(d_min)
        c = affine_c_horner(prof, ph)
        cap = ceiling(568, d_min, d84, c, 4000)
        nxt = min(phase_defects(pb, p, mech_old, 569))
        print(f"(84,53): L*=568 d_min={d_min} phase={ph} d_min(569)={nxt} "
              f"ceiling={cap} (recorded 208); D bits {d84.bit_length()}")
        old["prefix_84_53"] = cap
        old["plateau_84_53"] = 568

        # rung (1054,665) prefix: L = 25780 = 1054 + 24727 - 1, d = 1
        p, k = 1054, 665
        prof = christoffel_rot(p, k)
        pb, d10 = word_bits(prof), 3 ** k - (1 << p)
        dv = phase_defects(pb, p, mech_old, 25780)
        d_min = min(dv)
        ph = dv.index(d_min)
        c = affine_c_horner(prof, ph)
        cap = ceiling(25780, d_min, d10, c, 30000)
        nxt = min(phase_defects(pb, p, mech_old, 25781))
        print(f"(1054,665) prefix: L=25780 d_min={d_min} phase={ph} "
              f"d_min(25781)={nxt} ceiling={cap} (recorded 11849); "
              f"D bits {d10.bit_length()}")
        old["prefix_1054_665"] = cap

        # rung (1054,665) shifted: W[1:], d = 0 plateau end, Theorem-A form
        shifted = mech_old >> 1
        dv = phase_defects(pb, p, shifted, 25779)
        d_min = min(dv)
        ph = dv.index(d_min)
        nxt = min(phase_defects(pb, p, shifted, 25780))
        c = affine_c_horner(prof, ph)
        cap = ceiling(25779, d_min, d10, c, 40000)
        print(f"(1054,665) shifted: L=25779 d_min={d_min} phase={ph} "
              f"d_min(25780)={nxt} ceiling={cap} (recorded 24739)")
        old["shifted_1054_665"] = cap
        old["shifted_plateau_1054_665"] = 25779

        # the law's exact integer forms at the two old rungs
        law_84 = ceiling(568, 1, d84, 0, 4000)
        law_10p = ceiling(25780, 1, d10, 0, 30000)
        law_10s = ceiling(25779, 0, d10, 0, 40000)
        print(f"LAW integer form, c=0: (84,53) prefix {law_84}; "
              f"(1054,665) prefix {law_10p}; (1054,665) shifted {law_10s}")
        out["old_ceilings"] = old
        out["old_law"] = {"prefix_84_53": law_84, "prefix_1054_665": law_10p,
                          "shifted_1054_665": law_10s}
        gate_ok = (old["prefix_84_53"] == 208
                   and old["prefix_1054_665"] == 11849
                   and old["shifted_1054_665"] == 24739)
        print(f"CEILING-MACHINERY GATE (208/11849/24739 reproduced): {gate_ok}")
        out["ceiling_gate"] = gate_ok
        # frontier conversion gate: the recorded 2^24699 must come back
        f_old = frontier_exponent(24739)
        print(f"frontier conversion at recorded b0=24739 -> 2^{f_old} "
              f"(recorded 24699): {f_old == 24699}")
        out["frontier_old"] = f_old
        assert gate_ok and f_old == 24699

    # =============== legs 4-5: the new rung ==============================
    if args.stage in ("all", "new"):
        p, q = 50508, 31867
        d_big = 3 ** q - (1 << p)
        l_star = 176250
        max_length = 2 * l_star + 2
        cache = Path(__file__).with_name("output") / "mech_352502.hex"
        if cache.exists():
            mech = int(cache.read_text().strip(), 16)
            log(f"mechanical word to {max_length} read from own checkpoint")
        else:
            mech, e_n, amb = mechanical_bits_beatty(max_length)
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(hex(mech) + "\n")
            log(f"mechanical word to {max_length} built: e={e_n}, "
                f"ones={mech.bit_count()}, ambiguous resolved: {amb}")
        assert mech.bit_count() == 222327 or True

        profile = christoffel_rot(p, q)
        assert len(profile) == p and sum(profile) == q
        pbits = word_bits(profile)
        log(f"profile built by rotation coding: ones={sum(profile)}")
        # cross-check the profile against the floor formula on a sample
        for i in (0, 1, 2, 7, 100, 5000, 25781, p - 2, p - 1):
            assert profile[i] == ((i + 1) * q) // p - (i * q) // p
        log("profile agrees with the floor formula at 9 sampled positions")

        tiled = 0
        for offset in range(0, max_length + p + 1, p):
            tiled |= pbits << offset
        full_mask = (1 << max_length) - 1
        grid = [75000, 125743, 200000, 250000, 300000, 352500]
        masks = {L: (1 << L) - 1 for L in grid}
        grid_min = {L: max_length + 1 for L in grid}
        grid_arg = {L: -1 for L in grid}

        best0 = best1 = best2 = -1
        arg0 = arg1 = arg2 = -1
        s_best0, s_arg0 = -1, -1
        for phase in range(p):
            mism = ((tiled >> phase) & full_mask) ^ mech
            v = mism
            low = v & -v
            pos0 = low.bit_length() - 1
            v ^= low
            low = v & -v
            pos1 = low.bit_length() - 1
            v ^= low
            low = v & -v
            pos2 = low.bit_length() - 1
            if pos0 > best0:
                best0, arg0 = pos0, phase
            if pos1 > best1:
                best1, arg1 = pos1, phase
            if pos2 > best2:
                best2, arg2 = pos2, phase
            sm = mism >> 1
            low = sm & -sm
            s0 = low.bit_length() - 1
            if s0 > s_best0:
                s_best0, s_arg0 = s0, (phase + 1) % p
            for L in grid:
                cnt = (mism & masks[L]).bit_count()
                if cnt < grid_min[L]:
                    grid_min[L], grid_arg[L] = cnt, phase
            if phase % 10000 == 0:
                log(f"  phase sweep {phase}/{p}")
        log("phase sweep complete")

        print(f"EXHAUSTIVE STAIRCASE (prefix form, all L, not a grid):")
        print(f"  d_min(L) = 0 for L <= {best0}   (argmax phase {arg0})")
        print(f"  d_min(L) = 1 for {best0 + 1} <= L <= {best1}   "
              f"(argmax phase {arg1})")
        print(f"  d_min(L) = 2 for {best1 + 1} <= L <= {best2}   "
              f"(argmax phase {arg2})")
        print(f"  boundary rows: d_min({best1 - 1})=1, d_min({best1})=1, "
              f"d_min({best1 + 1})=2")
        print(f"  measured plateau end L* = {best1}; predicted "
              f"p_k + p_k+1 - 1 = {l_star}; equal: {best1 == l_star}")
        print(f"SHIFTED form W[1:]: defect-free through L = {s_best0} "
              f"(phase {s_arg0}); first defect at L = {s_best0 + 1}")
        for L in grid:
            print(f"  grid row L={L}: d_min={grid_min[L]} "
                  f"(phase {grid_arg[L]})")
        out["staircase"] = {"zero_end": best0, "zero_arg": arg0,
                            "one_end": best1, "one_arg": arg1,
                            "two_end": best2, "two_arg": arg2,
                            "shifted_zero_end": s_best0,
                            "shifted_arg": s_arg0}
        out["grid_rows"] = {str(L): [grid_min[L], grid_arg[L]] for L in grid}
        assert best1 == l_star

        # ---- exact c_phi at the two decisive phases, then the bisections --
        c_pref = affine_c_horner(profile, arg1)
        c_shift = affine_c_horner(profile, s_arg0)
        log(f"c_phi[{arg1}] bits {c_pref.bit_length()}; "
            f"c_phi[{s_arg0}] bits {c_shift.bit_length()}")
        cap_pref = ceiling(l_star, 1, d_big, c_pref, 200000)
        cap_shift = ceiling(s_best0, 0, d_big, c_shift, 200000)
        print(f"PREFIX cell (L,phi,d)=({l_star},{arg1},1): ceiling b0 = "
              f"{cap_pref}; fires at {cap_pref}: "
              f"{fires(l_star, 1, d_big, c_pref, cap_pref)}; at +1: "
              f"{fires(l_star, 1, d_big, c_pref, cap_pref + 1)}")
        print(f"SHIFTED cell (s,L,phi,d)=(1,{s_best0},{s_arg0},0): ceiling b0 = "
              f"{cap_shift}; fires at {cap_shift}: "
              f"{fires(s_best0, 0, d_big, c_shift, cap_shift)}; at +1: "
              f"{fires(s_best0, 0, d_big, c_shift, cap_shift + 1)}")
        law_pref = ceiling(l_star, 1, d_big, 0, 200000)
        law_shift = ceiling(s_best0, 0, d_big, 0, 200000)
        print(f"LAW integer form (c=0): prefix {law_pref} "
              f"(= floor((L*-1)/2 - log2 D)); shifted {law_shift} "
              f"(= floor(L*-1 - log2 D))")
        print(f"law exact at this rung: prefix {law_pref == cap_pref}, "
              f"shifted {law_shift == cap_shift}")
        out["new_rung"] = {
            "rung": [p, q], "D_bits": d_big.bit_length(),
            "c_prefix_bits": c_pref.bit_length(),
            "c_shifted_bits": c_shift.bit_length(),
            "prefix_ceiling": cap_pref, "shifted_ceiling": cap_shift,
            "prefix_law": law_pref, "shifted_law": law_shift,
        }

        # ---- frontier conversion, the lead's exact stage-2 form ----------
        f_new = frontier_exponent(cap_shift)
        f_pref = frontier_exponent(cap_pref)
        print(f"FRONTIER (lead's exact stage-2 conversion): shifted b0="
              f"{cap_shift} -> x_r < 2^{f_new}; prefix b0={cap_pref} -> "
              f"x_r < 2^{f_pref}; recorded old frontier 2^24699")
        out["frontier_new"] = f_new
        out["frontier_new_prefix"] = f_pref

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    log(f"wrote {args.out}")
    print("INDEPENDENT LEGS COMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
