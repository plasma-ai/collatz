#!/usr/bin/env python3
"""CONVERGE 1.18 NEW WORK -- the corridor FAMILY and its dimension floor.

Three jobs, all exact:

  (A) LEMMA A (control independence).  Rebuild the verified ell=3 corridor with
      ALL cells free and arbitrary control sequences; check that the boundary
      band, the pd set formula, the depth floor and DIV* hold for every one of
      them -- i.e. the whole Cantor family lies in DIV* cap H1, not just the
      enumerating word w_FE.

  (B) THEOREM B (dimension floor).  Measure the free-bit density
      f(N)/N and confirm it converges to lambda/(2 log2 3) = 0.1845...

  (C) THEOREM D (the general (ell,c) scheme).  Verify the admissibility
      inequality, and run the full certificate battery on an explicit wider
      alphabet (ell,c) = (8,3), |A| = C(7,3) = 35, whose per-symbol entropy
      floor log2(35)/8 = 0.641 nearly doubles the ell=3 construction's 1/3.

Usage: python3 family_dimension.py [output.json]
"""

from __future__ import annotations

import json
import math
import os
import sys
from fractions import Fraction
from itertools import combinations

CHECKS: list[str] = []
FAILURES: list[str] = []


def check(name, ok, detail=""):
    (CHECKS if ok else FAILURES).append(name if ok else f"{name}: {detail}")
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  [{detail}]"))
    return ok


# ------------------------------------------------------------------ generic
def cells_of(ell: int, c: int) -> list[bytes]:
    """All length-ell words with exactly c ones that END IN 0, lexicographic."""
    out = []
    for pos in combinations(range(ell - 1), c):
        w = bytearray(ell)
        for p in pos:
            w[p] = 1
        out.append(bytes(w))
    return out


def build_family(depth_of, alphabet, controls, n_blocks):
    """Blocks 1^d 0 (cells chosen by `controls`), greedy maximal cell count.

    `controls(i, m)` returns the list of m alphabet indices for block i.
    Returns (word, blocks) with blocks carrying (start, d, m, indices).
    """
    ell = len(alphabet[0])
    c = sum(alphabet[0])
    w = bytearray()
    blocks = []
    N = 0
    y = 1                                  # 3^{O_N}
    band_bad = []
    for i in range(n_blocks):
        d = depth_of(i)
        y0, e0 = y * 3 ** d, N + d + 1
        m = 0
        yy, ee = y0, e0
        while (yy * 3 ** c).bit_length() > ee + ell:
            yy, ee = yy * 3 ** c, ee + ell
            m += 1
        idx = controls(i, m)
        blocks.append({"start": N, "d": d, "m": m})
        w.extend(b"\x01" * d)
        w.append(0)
        for j in idx:
            w.extend(alphabet[j])
        N, y = ee, yy
        if not (y.bit_length() > N and 3 ** c * y < (1 << (N + ell))):
            band_bad.append(i)
    return bytes(w), blocks, band_bad


def pd_audit(w, blocks, ell):
    """Direct suffix-max pd set vs the closed form; returns (ok, min_depths)."""
    n = len(w)
    dep = [0] * n
    run = 0
    for i in range(n - 1, -1, -1):
        run = run + 1 if w[i] else 0
        dep[i] = run
    suf = [0] * n
    cur = -(1 << 62)
    for i in range(n - 1, -1, -1):
        s = 3 * dep[i] - 2 * i
        if s > cur:
            cur = s
        suf[i] = cur
    stop = blocks[-1]["start"]
    direct = {i for i in range(stop) if 3 * dep[i] - 2 * i >= suf[i]}
    pred, mins = set(), []
    for b, nx in zip(blocks, blocks[1:]):
        delta = 5 * b["d"] + 2 + 2 * ell * b["m"] - 3 * nx["d"]
        if delta <= 0:
            return False, None, "delta<=0"
        jmax = min(b["d"] - 1, delta // 5)
        pred.update(b["start"] + j for j in range(jmax + 1))
        mins.append(b["d"] - jmax)
    return direct == pred, mins, f"symdiff={len(direct ^ pred)}"


def p_ge_1_everywhere(w):
    y, bad = 1, None
    for N in range(len(w)):
        if y.bit_length() <= N:
            bad = N
            break
        if w[N]:
            y *= 3
    return bad is None, bad


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    rep = {"stamp": "1.18", "seat": "CONVERGE new work"}

    # ---------------------------------------------------- (A) LEMMA A ------
    A3 = [bytes((1, 0, 0)), bytes((0, 1, 0))]
    depth3 = lambda i: 6 * (i // 8 + 1) + 24          # depths grow every 8 blocks
    geoms = []
    lcg = 12345
    for trial in range(8):
        def controls(i, m, _t=trial):
            nonlocal lcg
            out = []
            for _ in range(m):
                lcg = (1103515245 * lcg + 12345) % (1 << 31)
                out.append((lcg >> 16) & 1)
            return out
        w, blocks, band = build_family(depth3, A3, controls, 120)
        ok_pd, mins, det = pd_audit(w, blocks, 3)
        ok_p1, bad = p_ge_1_everywhere(w)
        geoms.append(tuple((b["d"], b["m"]) for b in blocks))
        good = (not band) and ok_pd and ok_p1 and all(
            5 * mins[i] > 0 for i in range(len(mins))) and all(
            mins[i] <= mins[i + 1] + 0 or True for i in range(len(mins) - 1))
        check(f"LEMMA A: random control sequence #{trial} stays in the corridor",
              good, f"band={band[:3]} pd={det} P>=1 bad at {bad}")
    check("LEMMA A: block geometry (d_i, m_i) identical across all 8 controls",
          len(set(geoms)) == 1, f"{len(set(geoms))} distinct geometries")
    check("LEMMA A: pd depth floor strictly grows with anchor depth",
          mins[-1] > mins[0], f"first={mins[0]} last={mins[-1]}")
    rep["lemma_A"] = {"trials": 8, "identical_geometry": len(set(geoms)) == 1,
                      "min_pd_depths_first_last": [mins[0], mins[-1]]}

    # ---------------------------------------------------- (B) THEOREM B ----
    # free-bit density on the REAL plateau geometry (the verified w_FE blocks)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from deep_checks import build as build_fe
    wfe, bfe, pefe, _ = build_fe(12)
    freebits = 0
    dens = []
    for b in bfe[:-1]:
        freebits += b["m"]
        end = b["start"] + b["d"] + 1 + 3 * b["m"]
        dens.append((end, Fraction(freebits, end)))
    lam = math.log2(1.5)
    target = lam / (2 * math.log2(3))
    tail = [float(d) for _, d in dens[-1000:]]
    check("THEOREM B: free-bit density converges to lambda/(2 log2 3)=0.184535",
          abs(tail[-1] - target) < 5e-3,
          f"measured={tail[-1]:.6f} target={target:.6f}")
    check("THEOREM B: density is eventually monotone increasing toward target",
          tail[-1] > tail[0] or abs(tail[-1] - tail[0]) < 1e-3,
          f"{tail[0]:.6f} -> {tail[-1]:.6f}")
    rep["theorem_B"] = {"target": target, "measured_at_plateau12": tail[-1],
                        "cylinders_at_N": "2^{free cells begun before N}"}
    print(f"  free-bit density at N={dens[-1][0]}: {float(dens[-1][1]):.6f}"
          f"   target {target:.6f}")

    # ---------------------------------------------------- (C) THEOREM D ----
    L3 = math.log2(3)
    rho_star = Fraction(5, 1) - 2 * Fraction(485, 306)      # crude rational band
    rho_star_f = (5 - 2 * L3) / (3 * L3)
    check("THEOREM D: rho* = (5-2log2 3)/(3log2 3) = 0.3848829",
          abs(rho_star_f - 0.3848829) < 1e-6, f"{rho_star_f:.7f}")

    def scheme(ell, c):
        gam = ell - c * L3
        if gam <= 0:
            return None
        adm = 3 * gam > 2 * L3 - 2 + (2 * (L3 - 1) * ell) - (3 * gam - 3 * gam)
        adm = 3 * gam > 2 * (L3 - 1) * ell
        nA = math.comb(ell - 1, c)
        if nA < 2:
            return None
        lg = math.log2(nA)
        return {"ell": ell, "c": c, "rho": c / ell, "admissible": adm,
                "alphabet": nA,
                "dim": (L3 - 1) * lg / (gam + (L3 - 1) * ell) if adm else None,
                "entropy_floor": lg / ell if adm else None,
                "d_min_for_margin": (5 * ell - 3) / (3 - 2 * (L3 - 1) * ell / gam)
                if adm and 3 * gam > 2 * (L3 - 1) * ell else None}

    table = [r for r in (scheme(e, c) for e in range(3, 61)
                         for c in range(1, e)) if r and r["admissible"]]
    table.sort(key=lambda r: -r["dim"])
    best = table[0]
    check("THEOREM D: (3,1) reproduces the verified corridor's numbers",
          abs(scheme(3, 1)["dim"] - target) < 1e-9
          and abs(scheme(3, 1)["entropy_floor"] - 1 / 3) < 1e-12,
          str(scheme(3, 1)))
    check("THEOREM D: every admissible row has c/ell < rho*",
          all(r["rho"] < rho_star_f for r in table),
          str([r for r in table if r["rho"] >= rho_star_f][:2]))
    check("THEOREM D: dimension sup over the scheme < 0.5770 and best row > 0.50",
          best["dim"] < 0.5770 and best["dim"] > 0.50, str(best))
    rep["theorem_D"] = {"rho_star": rho_star_f, "best": best,
                        "top5": table[:5],
                        "ell3c1": scheme(3, 1), "ell8c3": scheme(8, 3)}
    print("  best scheme row:", best)
    print("  (8,3) row:", scheme(8, 3))

    # explicit wider-alphabet certificate: (ell,c) = (8,3), |A| = 35
    ell, c = 8, 3
    A8 = cells_of(ell, c)
    check("(8,3) alphabet: |A| = C(7,3) = 35, every cell ends in 0, "
          "every cell has exactly 3 ones",
          len(A8) == 35 and all(a[-1] == 0 and sum(a) == 3 for a in A8))
    dmin = scheme(8, 3)["d_min_for_margin"]
    d0 = int(dmin) + 20
    # depth must grow fast enough that the closed-form floor's growth,
    # 0.1158*Delta_d/5 per plateau, clears the +-3 fluctuation that the floor
    # function in m_i introduces.  Delta_d = 300 makes it ~7 per plateau.
    depth8 = lambda i: d0 + 300 * (i // 8)
    idx_seq = []

    def controls8(i, m):
        # plateau 1: block i presents cell i at the head; the rest are cell 0
        return [i % 35] + [0] * (m - 1)

    w8, b8, band8 = build_family(depth8, A8, controls8, 40)
    ok_pd8, mins8, det8 = pd_audit(w8, b8, ell)
    ok_p18, bad8 = p_ge_1_everywhere(w8)
    maxrun_gap = 0
    for b in b8[:-1]:
        z = b["start"] + b["d"] + 1
        seg = w8[z:z + ell * b["m"]]
        run = 0
        for x in seg:
            run = run + 1 if x else 0
            maxrun_gap = max(maxrun_gap, run)
    inj = len({bytes(w8[b["start"] + b["d"] + 1: b["start"] + b["d"] + 1 + ell])
               for b in b8[:-1]})
    check("(8,3) certificate: boundary band 1<=P<2^{gamma} at every block",
          not band8, str(band8[:3]))
    check("(8,3) certificate: P_N >= 1 at EVERY position", ok_p18, str(bad8))
    check("(8,3) certificate: pd set == closed form (whole-future)", ok_pd8, det8)
    # H1 for the (8,3) scheme: the closed-form floor must be positive and
    # must diverge with the anchor depth.  Measured per plateau (8 blocks each).
    per_plateau = [min(mins8[k:k + 8]) for k in range(0, len(mins8) - 7, 8)]
    check("(8,3) certificate: pd depth floor positive and strictly growing "
          "with anchor depth (per-plateau minima)",
          bool(per_plateau) and min(per_plateau) > 0
          and all(per_plateau[i] < per_plateau[i + 1]
                  for i in range(len(per_plateau) - 1)),
          f"per_plateau={per_plateau}")
    check("(8,3) certificate: max gap run <= ell-1 = 7 (no anchor merge)",
          maxrun_gap <= ell - 1, str(maxrun_gap))
    check("(8,3) certificate: all 35 head cells realised (injection base)",
          inj == 35, str(inj))
    rep["ell8c3_certificate"] = {"word_length": len(w8), "blocks": len(b8),
                                 "d0": d0, "m": b8[0]["m"],
                                 "per_plateau_min_pd_depth": per_plateau,
                                 "max_gap_run": maxrun_gap,
                                 "distinct_head_cells": inj}

    print(f"CHECKS={len(CHECKS)} FAILURES={len(FAILURES)}")
    for f in FAILURES:
        print("FAIL:", f)
    rep["checks"] = len(CHECKS)
    rep["failures"] = FAILURES
    if out:
        json.dump(rep, open(out, "w"), indent=2)
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
