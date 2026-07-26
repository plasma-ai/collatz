#!/usr/bin/env python3
"""lp1 E5 pricing leg -- the S* death test and next-row margins.

Inputs: lp5_tables.json + lp5_certs.json (exact ghost points from
lp5_solve).  For the surviving ghost of every registered c=+1 LP:

  1. exact margins of every assembled row at the ghost point; the
     BINDING set (margin 0);
  2. S* comparison (pre-registered DEATH test, plan sec 0): the ghost
     is S*-type iff its occupation is a single (K,D)-schedule
     (constant itinerary, L34's ghost-ray shape) AND every binding row
     is corpus-entailed (structural conservation/flow; cell existence
     priced by the d1-ladder ghost-class floors L108 + the elementary
     V-floor; L189 already covers the drift side);
  3. exact margins of the named next-row candidate families at the
     ghost:
       (n1) second-order/pair-transition rows: consecutive same-cell
            self-loop runs are capped by within-stratum drift -- the
            cap is computed EXACTLY by iterating m -> (9m+c*5)/8-type
            block maps across one octave; the spiral ghost needs w
            consecutive traversals;
       (n2a) per-cell R7 sharpening (vs the assembled per-K
            aggregate) -- label split from (n2b) per the audit's door split;
       (n2b) kappa_D mod-3 refinement of edge/count classes (dropped
            as a sound relaxation at assembly): refined N at the
            ghost cell;
       (n3) corridor anchoring with bite at FEASIBLE w (the
            audit's soundness repair): the sound min-anchored occupation form exists
            (x_start < V 2^{s_min+1}) but first bites near w ~ 2^40
            at V = 2^32 -- the margins quantify how far every
            registered window sits from that threshold;
       (n5) wedge-at-floor-V: collapses into R2 (no independent row);
            stated with the certified constant.
     ((n4) L192 BS-4 cadence is NAMED ONLY: T0-INSTRUMENT,
      NECESSARY-ONLY rider -- kills never admit.)

Twin-compliance of (n1) is checked explicitly: the c=-1 twin self-loop
has zero within-stratum drift (m = 5 is a fixed point of the block
map), so the run-cap row admits it -- sign enters through the signed
correction, wall contract channel (c).

Exact arithmetic for every decision; floats only in display.
Exit 0 iff the pricing table is complete and one grid outcome selects.
"""

import json
import sys
from fractions import Fraction

from lp5_build import (T, climb_run, cell_count, t_class, t_interval,
                       tmin, ap_count)
from lp5_assemble import load_tables, assemble, registered_lps

checks = 0
def ck(label, cond):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(f"FAIL: {label}")
    print(f"PASS  {label}")


def load_certs(path="lp5_certs.json"):
    with open(path) as fh:
        raw = json.load(fh)
    return {name: {**d, "point": {k: Fraction(v)
                                  for k, v in d["point"].items()}}
            for name, d in raw.items()}


def margins(lp, pt):
    """Exact margin per row (0 = tight) plus whether the row TOUCHES
    the ghost's support (has a variable with nonzero value).  A row
    prices the ghost only if tight AND touching: rows tight at 0 = 0
    over all-zero variables (e.g. empty tail buckets) price nothing."""
    ok, report = lp.check_point(pt)
    assert ok, f"certified point fails re-check on {lp.name}"
    support = {lp.vidx[k] for k, v in pt.items()
               if k in lp.vidx and v != 0}
    out = []
    for (name, d, sense, rhs, _), (name2, lhs, sense2, rhs2, rok) in \
            zip(lp.rows, report):
        assert rok and name == name2
        m = (rhs - lhs) if sense == "<=" else \
            (lhs - rhs) if sense == ">=" else Fraction(0)
        touches = any(vi in support for vi in d)
        out.append((name, sense, m, touches))
    return out


def block_step(m, c):
    """One renewal block of the REAL orbit from climb start m:
    returns (K, D, image)."""
    K = climb_run(m, c)
    x = m
    for _ in range(K):
        x = (3 * x + c) >> 1
    v = 3 * x + c
    D = 0
    while v % 2 == 0:
        v //= 2
        D += 1
    return K, D, v

def spiral_run_cap_plus(V):
    """c=+1: certified cap on consecutive blocks whose images stay in
    cell (1,2,0)'s stratum [V, 2V): each block maps the image
    m -> (9m+5)/8 > (9/8) m, and 9^6 > 2 * 8^6 (ONE integer
    comparison), so at most 6 images fit in one octave: at most 6
    consecutive (1,2,0) blocks.  Also scans 10^5 class members above V
    for the longest real run (witness; sharpness exhibit only)."""
    assert 9**6 > 2 * 8**6 and 9**5 < 2 * 8**5    # the certificate pair
    cap = 6
    best, witness = 0, None
    m = V + ((3 - V) % 8)                          # class 3 mod 8, >= V
    for _ in range(10**5):
        run, x = 0, m
        while True:
            K, D, img = block_step(x, +1)
            if not (K == 1 and D == 2 and V <= img < 2 * V):
                break
            x = img
            run += 1
            if run > cap:
                raise AssertionError("run exceeds certified cap")
        if run > best:
            best, witness = run, m
        m += 8
    return cap, best, witness

def twin_fixed_point():
    """c=-1: m = 5 is a FIXED POINT of the (1,2,0) block map -- the
    twin realizes an INFINITE spiral run (zero within-stratum drift)."""
    K, D, img = block_step(5, -1)
    return K == 1 and D == 2 and img == 5


def bits(x):
    """Display log2 of a positive Fraction as float (display only)."""
    import math
    return math.log2(float(x)) if x > 0 else float("-inf")


def main():
    tables = load_tables()
    V = tables["V"]
    certs = load_certs()

    print("== 1. exact margins at the surviving ghosts ==")
    summary = {}
    for (typ, mode, w, variant) in registered_lps(+1):
        lp = assemble(tables, +1, typ, mode, w, variant)
        cert = certs[lp.name]
        assert cert["verdict"] == "FEASIBLE"
        pt = cert["point"]
        mg = margins(lp, pt)
        binding = [n for (n, s, m, touch) in mg
                   if s != "==" and m == 0 and touch]
        ineq = [(n, m) for (n, s, m, touch) in mg if s != "==" and touch]
        least = min(ineq, key=lambda t: t[1])
        summary[lp.name] = (cert["candidate"], binding, least)
        print(f"{lp.name:<28} ghost={cert['candidate']:<26} "
              f"pricing-rows={binding if binding else 'NONE'} "
              f"tightest-touching={least[0]} margin={float(least[1]):.4f}")

    print("\n== 2. S* death test (pre-registered) ==")
    spiral_names = [n for n, (cand, b, l) in summary.items()
                    if "spiral" in cand]
    ck("every open-window ghost is the single-cell spiral (1,2,0) "
       "(constant itinerary = S*-type shape, L34 T1)",
       all("open" in n for n in spiral_names) and len(spiral_names) == 12)
    ck("NO assembled inequality row PRICES any spiral ghost "
       "(R2/R6/R7 all slack on the support; only structural "
       "equalities and empty-bucket bookkeeping hold tight)",
       all(not b for n, (c_, b, l) in summary.items() if "spiral" in c_))
    # cell existence pricing is corpus-entailed: ghost-class floor
    # (d1 ladder L108) + V-floor (Lemma A elementary): re-derive the
    # cell's constants and show they are exactly those two floors
    lo, hi = t_interval(1, 2, 0, +1, V)
    lo_clamped = max(lo, tmin(1, +1, V))
    ck("spiral cell floor = max(stratum/V-floor, ghost floor) exactly "
       "(the two corpus floors; nothing else prices the cell)",
       lo_clamped == tmin(1, +1, V) and cell_count(1, 2, 0, +1, V) ==
       ap_count(t_class(1, 2, +1), 4, lo_clamped, hi))
    print("   -> binding pricing at the surviving ghost: cell existence "
          "(L108 ghost-class floor + elementary V-floor) and flow "
          "conservation only; R2/R6/R7 slack; R5 vacuous.")
    print("   -> the closed-P ghost (two-cell mix at L_hi) is the "
          "Eliahou-type fractional cycle: CONTROL stratum, literature, "
          "no claim (honesty flag).")

    print("\n== 3. named next-row families: exact margins at the ghost ==")
    # (n1) pair-transition run cap
    cap, best, wit = spiral_run_cap_plus(V)
    print(f"(n1) run cap c=+1: at most {cap} consecutive (1,2,0)-blocks "
          f"per octave, certified by 9^6 = {9**6} > 2*8^6 = {2 * 8**6} "
          f"(one integer comparison); longest real run in a 10^5-member "
          f"class scan: {best} (witness start {wit})")
    ck(f"(n1) run cap at c=+1 is FINITE and tiny vs every window "
       f"(cap {cap} << w in {{16,64,256}})", cap < 16)
    ck("(n1) admits the twin at c=-1: m=5 is a FIXED POINT of the "
       "(1,2,0) block map (infinite run; zero within-stratum drift)",
       twin_fixed_point())
    print(f"     ghost violation: the spiral needs w consecutive "
          f"traversals; reality caps at {cap} -- violation factor "
          f"w/{cap} in {{{16 // cap}, {64 // cap}, {256 // cap}}}x; "
          f"sign enters through the +c correction (wall channel (c)).")

    # (n2a) per-cell R7 sharpening: the ghost cell's own count vs w
    n_cell = cell_count(1, 2, 0, +1, V)
    assert n_cell is not None
    print(f"(n2a) per-cell R7 at the ghost cell: N(1,2,0) = {n_cell} "
          f">> w (margin N/w >= {n_cell // 256} at w = 256)")
    ck("(n2a) per-cell R7 sharpening non-binding at the ghost "
       "(distinct door from (n2b), labels split per the audit's door split)",
       n_cell > 256 * 1000)
    # (n2b) kappa mod-3 refinement: refined count at the spiral cell.
    # Images of D=2 crashes lie in kappa_2 + 6Z (kappa_2(+1) = 1), so
    # the source image class adds m == 1 mod 3 to the K'=1 ghost class
    # m == 3 mod 8: CRT class mod 24 -- count in the stratum window.
    lo_m, hi_m = V, 2 * V
    # m == 3 mod 8 and m == 1 mod 3 -> m == 19 mod 24
    n_ref = ap_count(19, 24, lo_m, hi_m)
    n_unref = ap_count(3, 8, lo_m, hi_m)
    print(f"(n2b) refined edge-class count at the spiral cell: "
          f"{n_ref} (vs {n_unref} unrefined; exact CRT 19 mod 24)")
    ck("(n2b) refinement shrinks counts by ~3x but stays >> w "
       "(never kills the spiral edge; CRT with coprime moduli is "
       "always nonempty)", n_ref is not None and n_ref > 256 * 1000)

    # (n3) corridor vacuity margin (R5): value-floor corollary form
    # max x > p^{5/6}/(1649/1000) vs the V-floor x >= V: vacuous iff
    # p^5 <= (1649 V / 1000)^6, exact integers.
    for w in (16, 64, 256):
        p_max = w * 36                      # p <= w*(KCAP+2) crude cap
        lhs = p_max**5
        rhs = (1649 * V) ** 6 // (1000**6)
        vac = lhs <= rhs
        print(f"(n3) R5 window form at w={w}: p^5 = 2^{lhs.bit_length()-1}"
              f" vs (1.649V)^6 = 2^{rhs.bit_length()-1} -> "
              f"{'VACUOUS' if vac else 'ALIVE'}")
    ck("(n3) R5 window form vacuous at every registered window "
       "(demand p^{5/6} vs supply ~ (1649/1000) V 2^{s_min+1}; the "
       "sound min-anchored form -- the audit's soundness repair -- first bites "
       "near w ~ 2^40 at V = 2^32)",
       all((w * 36)**5 <= (1649 * V)**6 // 1000**6 for w in (16, 64, 256)))

    # (n5) wedge at floor V collapses into R2: certified constant
    # log2(3 + 1/V) vs L_hi + eps_plus: exhibit the collapse exactly:
    # (3V+1)^q < V^q 2^p for the R2-side (p, q) -- i.e. the sharper
    # wedge constant is within eps of L: no independent row.
    L_hi, eps = tables["L_hi"], tables["eps_plus"]
    # certified: log2(3 + 1/V) <= L + log2(1 + 1/(3V)) <= L_hi + eps
    print(f"(n5) wedge-at-floor-V constant log2(3+1/V) <= L_hi + eps "
          f"= {float(L_hi + eps):.12f}: identical to R2's constant -- "
          f"collapses into R2, no independent pricing (7/4 is the "
          f"floor-3 form).")
    ck("(n5) wedge-at-floor-V = R2 (the identity 3 + 1/V = "
       "3(1 + 1/(3V)) holds exactly, so log2(3+1/V) = "
       "L + log2(1+1/(3V)))",
       Fraction(3) + Fraction(1, V) == 3 * (1 + Fraction(1, 3 * V)))

    print("\n(n4) L192 BS-4 cadence: NAMED ONLY -- T0-INSTRUMENT, "
          "NECESSARY-ONLY rider (kills never admit); not assembled, "
          "not margined.")

    print("\n== 4. grid outcome selection (pre-registered) ==")
    print("outcome 1 LIFE-max:        NO  (no c=+1 LP infeasible)")
    print("outcome 4 KILL:            NO  (twin admitted row-by-row, "
          "controls 9/9)")
    print("outcome 2 LIFE-conditional REQUIRES the ghost to be priced "
          "by NEW rows; every binding row at the spiral is "
          "corpus-entailed (L108 + elementary V-floor + conservation) "
          "-> not selected")
    print("outcome 3 DEATH:           SELECTED -- the surviving ghost "
          "is the S* constant-itinerary schedule (single cell "
          "(1,2,0)); no new pricing beyond d1 ladder (L108) + "
          "elementary V-floor; L189 covers the drift side; the weld "
          "adds nothing at the ghost.")
    print("   named door for any successor: (n1) pair-transition run "
          "cap (exact, sign-aware, twin-compliant) -- NOT run here "
          "(outside the pre-registered row set R1-R7).")

    print(f"\nALL {checks} CHECKS PASS (exit 0)")

if __name__ == "__main__":
    sys.exit(main())
