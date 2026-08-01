#!/usr/bin/env python3
"""RESOLVE 134.3: settle the two owed door figures on the full pd-time stream.

Draft 05 (tmp/converge/promote/05_door_census_recount.md) repairs the rank-1
door's census scope but leaves two figures owed:

  1. `:2076` / `fixed_point_return_composition:152` -- the score telescope
     "every gap anchor s has 2(t_{i+1} - s) < 3(L_{i+1} - 1); verified,
     binding at 39,299 of 54,423 pairs".  No committed harness computes it;
     the reading must be recovered by reproducing 39,299 on the filtered
     (depth >= 1) stream before the full-stream value is trusted.
  2. `:2065` -- the forced leading-zero identity
     Z_i = v2(3^{L_i} H_i - 1) = v2(y_{t_i + L_i}), filed at 54,423 pairs;
     the repaired sentence needs its full-stream count.

Stream convention: identical to the frozen census evidence and CONVERGE's
cv_door_census_coverage.py -- terminating prefix plus a 6-step 1<->2 tail,
T(x) = (3x+1)/2 on odd, x/2 on even, seeds 1..4095, boundary pair = consecutive
pd times (a, b) with b > a + L(a), gap word = parity word on [a+L, b).

Readings tried for the telescope quantifier (gap anchor = 1-run start s in the
gap region) and for "binding":
  reading A: s in [a+L, b)   (the gap proper)
  reading B: s in [a+L, b]   (b included when it is itself a 1-run start)
  binding m1: the pair has at least one gap anchor (the condition is
              non-vacuous at that pair)
  binding m2: minimum slack 3(L'-1) - 2(b-s) over gap anchors is <= 2
              (the constraint is active to within parity)
  binding m3: 2h > 3(L'-1) with h the gap length -- the constraint forbids a
              nonempty prefix of the gap from hosting anchors (the forbidden
              zone {s : 2(b-s) >= 3(L'-1)} meets the gap).  RECOVERED READING:
              m3 alone reproduces the filed 39,299 on the filtered stream
              (equality 2h = 3(L'-1) at 1,575 further pairs is not counted,
              matching the filed number only under strict >).

HARD GATES (exit 1 on failure): the stream totals must reproduce the
established counts -- 54,423 filtered / 72,630 full boundary pairs -- and the
Z-identity must hold at every pair on both streams (it is two lines of algebra;
a failure would mean the stream builder is wrong).  Telescope counts are
MEASUREMENTS reported for the record; the filtered-stream reproduction of
39,299 decides which reading (if any) is adopted.
"""

from __future__ import annotations

import argparse


def collatzT(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def orbit_prefix(seed: int, tail: int = 6) -> list[int]:
    vals, x = [], seed
    while x != 1:
        vals.append(x)
        x = collatzT(x)
    for _ in range(tail):
        vals.append(x)
        x = collatzT(x)
    return vals


def is_pd(x: int) -> bool:
    """d3 x == pdVal x, via the certified decreasing horizon bound
    (3000 bitlen - 244 k <= 1000 best uses the exact certificate
    3^1000 < 2^1585, i.e. log2 3 < 1.585)."""
    target = best = 3 * v2(x + 1)
    k, y = 0, x
    while True:
        term = 3 * v2(y + 1) - 2 * k
        best = max(best, term)
        if best > target:
            return False
        kk = k + 1
        if 3000 * (x + 1).bit_length() - 244 * kk <= 1000 * best:
            return best == target
        y = collatzT(y)
        k = kk


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=4095)
    args = ap.parse_args()

    # per stream: totals, telescope tallies per (reading, binding), Z tally
    def fresh():
        return {
            "pairs": 0,
            "z_ok": 0,
            "m3": 0,            # binding as filed: 2h > 3(L'-1)
            "m3_eq": 0,         # the parity-boundary cases 2h == 3(L'-1)
            "A": {"anchored": 0, "ok_all": 0, "viol_pairs": 0, "m2": 0},
            "B": {"anchored": 0, "ok_all": 0, "viol_pairs": 0, "m2": 0},
            "viol_by_Lp": {},   # successor window length -> violating pairs (reading A)
            "witness": [],      # first few reading-A violations
        }

    streams = {"filtered": fresh(), "full": fresh()}

    for seed in range(1, args.seed_max + 1):
        vals = orbit_prefix(seed)
        depth = [v2(y + 1) for y in vals]
        word = [y % 2 for y in vals]
        run_start = [
            j for j, w in enumerate(word) if w == 1 and (j == 0 or word[j - 1] == 0)
        ]
        run_start_set = set(run_start)
        full_times = [j for j, y in enumerate(vals) if is_pd(y)]
        filt_times = [j for j in full_times if depth[j] >= 1]

        for key, times in (("filtered", filt_times), ("full", full_times)):
            st = streams[key]
            for a, b in zip(times, times[1:]):
                L, Lp = depth[a], depth[b]
                if b <= a + L:          # nested pair, not a boundary pair
                    continue
                st["pairs"] += 1

                # --- Z identity: v2(3^L H - 1) == v2(y_{a+L}), H = (y_a+1)/2^L
                H = (vals[a] + 1) >> L
                assert (vals[a] + 1) == (H << L)
                if v2(3**L * H - 1) == v2(vals[a + L]):
                    st["z_ok"] += 1

                # --- binding as filed (m3): the forbidden zone meets the gap
                h_gap = b - (a + L)
                st["m3"] += 2 * h_gap > 3 * (Lp - 1)
                st["m3_eq"] += 2 * h_gap == 3 * (Lp - 1)

                # --- score telescope, both readings
                gapA = [s for s in run_start if a + L <= s < b]
                gapB = gapA + ([b] if b in run_start_set else [])
                rhs = 3 * (Lp - 1)
                for rk, anchors in (("A", gapA), ("B", gapB)):
                    tt = st[rk]
                    if not anchors:
                        tt["ok_all"] += 1      # vacuously verified
                        continue
                    tt["anchored"] += 1
                    slacks = [rhs - 2 * (b - s) for s in anchors]
                    if min(slacks) > 0:
                        tt["ok_all"] += 1
                        if min(slacks) <= 2:
                            tt["m2"] += 1
                    else:
                        tt["viol_pairs"] += 1
                        if rk == "A":
                            st["viol_by_Lp"][Lp] = st["viol_by_Lp"].get(Lp, 0) + 1
                            if len(st["witness"]) < 5:
                                st["witness"].append(
                                    (seed, a, b, L, Lp,
                                     [(s, rhs - 2 * (b - s)) for s in anchors]))

    failures = []
    exp = {"filtered": 54423, "full": 72630}
    for key, st in streams.items():
        print(f"== {key} stream (seeds 1..{args.seed_max}) ==")
        print(f"  boundary pairs               = {st['pairs']}")
        print(f"  Z-identity holds             = {st['z_ok']}"
              f"  ({'ALL' if st['z_ok'] == st['pairs'] else 'NOT ALL'})")
        print(f"  binding as filed (m3: 2h > 3(L'-1))          = {st['m3']}")
        print(f"  parity-boundary cases (2h == 3(L'-1))        = {st['m3_eq']}")
        for rk in ("A", "B"):
            tt = st[rk]
            print(f"  reading {rk}: pairs with >=1 gap anchor (binding m1) = "
                  f"{tt['anchored']}")
            print(f"  reading {rk}: inequality holds at every gap anchor   = "
                  f"{tt['ok_all']} of {st['pairs']}"
                  f"  ({'ALL' if tt['ok_all'] == st['pairs'] else 'NOT ALL'})")
            print(f"  reading {rk}: anchored pairs with min slack <= 2 (m2) = "
                  f"{tt['m2']}")
            print(f"  reading {rk}: violating pairs                        = "
                  f"{tt['viol_pairs']}")
        if st["viol_by_Lp"]:
            print(f"  reading A violations by successor L' = {st['viol_by_Lp']}")
        for w in st["witness"]:
            print(f"    witness: seed={w[0]} pair=({w[1]},{w[2]}) L={w[3]} "
                  f"L'={w[4]} (anchor, slack)={w[5]}")
        if args.seed_max == 4095:
            if st["pairs"] != exp[key]:
                failures.append(f"{key}: pairs {st['pairs']} != {exp[key]}")
            if st["z_ok"] != st["pairs"]:
                failures.append(f"{key}: Z-identity failed somewhere")

    if failures:
        print("HARD-GATE FAILURES:", failures)
        return 1
    print("STREAM TOTALS AND Z-IDENTITY GATES: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
