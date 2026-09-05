#!/usr/bin/env python3
"""RESOLVE 4.3 — Theorem-Z b0-column extension at rung (1054, 665).

CONVERGENCE.md section 5 names this exact computation: re-run L261's
Z-cell certificate at rung (1054, 665) with the b0 column extended,
reading the ACTUAL per-phase defect counts d_phi (the L^2/(p_k p_{k+1})
supply bound is known to be too coarse: it mispredicts the committed
b0 = 1000 kills at L in {12000, 18000, 26000}).

Conventions are the committed ones (collatz/theory/wall/wallb/d1/L261_cf_ladder/
_proof.md "Theorem Z: per-cell kills" + evidence/main.py, both read this
session; REIMPLEMENTED here, not imported, so this is a second
implementation):

  - lower Christoffel word of slope k/p: w[i] = ((i+1)k)//p - (ik)//p;
  - affine constant c_w = sum over one-positions j of
    3^(ones strictly after j) * 2^j; D = 3^k - 2^p;
  - mechanical word W[n] = e(n+1) - e(n), e(n) = max{a : 3^a <= 2^n};
  - defects at phase phi = Hamming distance between W[:L] and the
    profile's periodic extension started at offset phi;
  - CELL FIRE TEST (Theorem A contrapositive, exact integers):
        2^(L - d_phi) > (D * 2^b0 + c_phi)^(d_phi + 1)
    for SOME phase phi  ==>  no integral T-orbit whose window word is
    W[:L] has all run-start values <= 2^b0.

FIDELITY GATE: the committed kill table (rungs (3,2), (19,12), (84,53),
(1054,665); b0 in {60, 180, 1000}; L in {600, 2400, 4200, 12000, 18000,
26000}) must be reproduced EXACTLY — including the coarse rungs never
firing — before any extension row is trusted. Any mismatch aborts.

EXPOSURE CONVERSION (corrected form — RESOLUTION.md section 2.1): a fired
cell (b0, L <= 531441) excludes the SLOW witness as a divergent-germ tail
for every base x_r <= floor(2^(b0+5)/3^28 * (1023/1024)) - 32
(stage-2 pad; prefactor (27/16) L_2^2 (3/2)^1 = 3^28/2^5; funding
corrections: value at pad start <= prefactor*(x_r + K), K < 32, and the
pad-internal funding ratio <= e^(3/4096) < 1 + 2^-10).

Bounded up front: L <= 52000, 1054 phases, ~16 lengths x 12 b0 values.
Stdlib only, exact integer arithmetic in every verdict path.

Usage:  z_extension.py [--l-max 52000] [--json-out z_extension.json]
"""

import argparse
import json
import sys
import time


def christoffel(p, k):
    """Lower Christoffel word of slope k/p (mechanical, intercept 0)."""
    return tuple(((i + 1) * k) // p - (i * k) // p for i in range(p))


def affine(w):
    """(k, c_w): following w maps x to (3^k x + c_w)/2^p."""
    k, c, pw3 = sum(w), 0, 1
    for j in range(len(w) - 1, -1, -1):
        if w[j]:
            c += pw3 << j
            pw3 *= 3
    return k, c


def rotations(w):
    return [w[r:] + w[:r] for r in range(len(w))]


def mechanical_bits(length):
    """Bit-packed mechanical word W[0:length], W[n] = e(n+1) - e(n)."""
    bits = 0
    e_prev, power3, power2 = 0, 1, 1
    for n in range(1, length + 1):
        power2 *= 2
        e = e_prev
        while power3 * 3 <= power2:
            power3 *= 3
            e += 1
        if e - e_prev:
            bits |= 1 << (n - 1)
        e_prev = e
    # exactness of the bracket at the endpoint (defining property)
    assert 3 ** e_prev <= (1 << length) < 3 ** (e_prev + 1)
    return bits


def phase_defect_counts(profile, length, mech_bits):
    """Hamming distance of W[:length] vs the profile extension, per phase."""
    p = len(profile)
    reps = (length + p) // p + 1
    profile_bits = 0
    for i, b in enumerate(profile * reps):
        if b:
            profile_bits |= 1 << i
    mask = (1 << length) - 1
    window = mech_bits & mask
    return [((profile_bits >> phase) & mask ^ window).bit_count()
            for phase in range(p)]


def cell_verdict(defect_vector, c_phase, d_big, b0, length):
    """(fires, best) with best = the firing phase of least defects, or the
    least-defect phase overall when nothing fires."""
    big = 1 << b0
    firing = []
    for phase, defects in enumerate(defect_vector):
        base = d_big * big + c_phase[phase]
        # cheap necessary precheck before the big power (committed form)
        if (defects + 1) * (base.bit_length() - 1) >= length - defects:
            continue
        if 1 << (length - defects) > base ** (defects + 1):
            firing.append((defects, phase))
    if firing:
        d, phase = min(firing)
        return True, {"phase": phase, "defects": d}
    d = min(defect_vector)
    return False, {"phase": defect_vector.index(d), "defects": d}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--l-max", type=int, default=52000)
    ap.add_argument("--json-out", default="z_extension.json")
    args = ap.parse_args()

    t0 = time.time()
    out = {"l_max": args.l_max}

    committed_lengths = [600, 2400, 4200, 12000, 18000, 26000]
    committed_b0 = [60, 180, 1000]
    rungs = [(3, 2), (19, 12), (84, 53), (1054, 665)]

    ext_lengths = [2400, 4200, 6000, 9000, 12000, 15000, 18000, 21000,
                   24000, 26000, 30000, 34000, 38000, 42000, 46000, 52000]
    ext_lengths = [L for L in ext_lengths if L <= args.l_max]
    ext_b0 = [2000, 3000, 4000, 6000, 8000, 12000, 16000, 20000, 23000]

    mech = mechanical_bits(max(args.l_max, max(committed_lengths)))
    print(f"[{time.time()-t0:7.1f}s] mechanical word built to "
          f"{max(args.l_max, max(committed_lengths))}")

    # ---- fidelity gate: reproduce the committed kill table exactly ------
    kill_cells = set()
    defect_cache = {}
    for (p, k) in rungs:
        profile = christoffel(p, k)
        d_big = 3 ** k - (1 << p)
        c_phase = [affine(rot)[1] for rot in rotations(profile)]
        for length in committed_lengths:
            dv = phase_defect_counts(profile, length, mech)
            if (p, k) == (1054, 665):
                defect_cache[length] = dv
            for b0 in committed_b0:
                fires, _ = cell_verdict(dv, c_phase, d_big, b0, length)
                if fires:
                    kill_cells.add((p, k, b0, length))
    expected = ({(84, 53, 60, 600)}
                | {(1054, 665, 60, L) for L in
                   (2400, 4200, 12000, 18000, 26000)}
                | {(1054, 665, b0, L) for b0 in (180, 1000) for L in
                   (4200, 12000, 18000, 26000)})
    gate_ok = (kill_cells == expected
               and not any(c[:2] in [(3, 2), (19, 12)] for c in kill_cells))
    out["fidelity_gate"] = {"pass": gate_ok,
                            "reproduced_cells": sorted(kill_cells),
                            "expected_cells": sorted(expected)}
    print(f"[{time.time()-t0:7.1f}s] fidelity gate: "
          f"{'PASS — committed kill table reproduced exactly' if gate_ok else 'FAIL'}")
    if not gate_ok:
        print("  reproduced:", sorted(kill_cells))
        print("  expected  :", sorted(expected))
        json.dump(out, open(args.json_out, "w"), indent=1, sort_keys=True)
        sys.exit(1)

    # ---- extension at rung (1054, 665) ----------------------------------
    p, k = 1054, 665
    profile = christoffel(p, k)
    d_big = 3 ** k - (1 << p)
    c_phase = [affine(rot)[1] for rot in rotations(profile)]
    pad_num, pad_den = 3 ** 28, 1 << 5      # stage-2 pad prefactor 3^28/2^5

    ext_rows = []
    best_defect_curve = []
    for length in ext_lengths:
        dv = defect_cache.get(length) or phase_defect_counts(
            profile, length, mech)
        d_min = min(dv)
        best_defect_curve.append(
            {"L": length, "min_defects": d_min,
             "argmin_phase": dv.index(d_min),
             "supply_estimate": round(length * length / (2 * 1054 * 24727), 2)})
        for b0 in ext_b0:
            fires, best = cell_verdict(dv, c_phase, d_big, b0, length)
            row = {"L": length, "b0": b0, "fires": fires, **best}
            if fires:
                # corrected exposure threshold (stage-2 pad, L <= 531441):
                # x_r <= floor(2^(b0+5)/3^28 * 1023/1024) - 32
                thr = ((1 << (b0 + 5)) // pad_num) * 1023 // 1024 - 32
                row["slow_excluded_x_r_below_2pow"] = thr.bit_length() - 1
            ext_rows.append(row)
        fired = sorted({r["b0"] for r in ext_rows
                        if r["L"] == length and r["fires"]})
        print(f"[{time.time()-t0:7.1f}s] L={length:6d}: min defects {d_min:3d} "
              f"(phase {dv.index(d_min):4d}); fires at b0 in {fired}")

    out["extension_rows"] = ext_rows
    out["best_defect_curve"] = best_defect_curve

    # headline: largest b0 that fires anywhere, per b0 the L window
    summary = {}
    for b0 in ext_b0:
        fl = [r["L"] for r in ext_rows if r["b0"] == b0 and r["fires"]]
        summary[str(b0)] = {"fires": bool(fl), "L_window": fl,
                            "widest_exclusion_2pow": max(
                                (r["slow_excluded_x_r_below_2pow"]
                                 for r in ext_rows
                                 if r["b0"] == b0 and r["fires"]),
                                default=None)}
    out["summary_by_b0"] = summary
    top = max((int(b) for b, s in summary.items() if s["fires"]), default=None)
    out["largest_firing_b0"] = top
    print(f"[{time.time()-t0:7.1f}s] largest firing b0: {top}")
    print(json.dumps(summary, indent=1, sort_keys=True))

    json.dump(out, open(args.json_out, "w"), indent=1, sort_keys=True)
    print(f"[{time.time()-t0:7.1f}s] wrote {args.json_out}")


if __name__ == "__main__":
    main()
