#!/usr/bin/env python3
# evidence: entry historical 2026-08-01
"""Independent exact audit and scalar counterexample for THEOREM R2.

Unlike the frozen linear-time suffix-maximum driver, the pd leg below compares
every audited score with every later score (quadratic enumeration) and checks it
against a separately generated analytic interval inventory.  It also computes
the carry-aware and carry-free deficits from their definitions.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


# Not rerun; the text of that date is not retained.
PIN = "2026-08-01T00:37:47Z"
PAGE = "math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/_index.md"
A = 64


def ceil_ratio(num: int, den: int, x: int) -> int:
    return (num * x + den - 1) // den


def build_endpoint(blocks: int, num: int, den: int, gaps: tuple[int, ...]) -> tuple[list[int], list[tuple[int, int, int]]]:
    w = [1] * (A - 1) + [0]
    t = A
    sched: list[tuple[int, int, int]] = []
    for i in range(blocks):
        L = ceil_ratio(num, den, t)
        w.extend([1] * L)
        gap = gaps[i % len(gaps)]
        w.extend([0] * gap)
        sched.append((t, L, t + L))
        t += L + gap
    return w, sched


def carries(w: list[int]) -> tuple[list[int], list[int]]:
    O = [0]
    C = [0]
    for n, b in enumerate(w):
        O.append(O[-1] + b)
        C.append((3 if b else 1) * C[-1] + (1 << n if b else 0))
    return O, C


def floor_log2_pow3(o: int) -> int:
    return (3**o).bit_length() - 1


def direct_pd_inventory(w: list[int], horizon: int) -> tuple[list[int], list[int], list[int]]:
    # Literal depths; no recurrence or suffix-maximum cache is used.
    depth = [0] * len(w)
    for k in range(len(w)):
        j = k
        while j < len(w) and w[j] == 1:
            j += 1
        depth[k] = j - k if w[k] else 0
    score = [3 * depth[k] - 2 * k for k in range(len(w))]
    pd = []
    for k in range(horizon):
        pd.append(k) if all(score[k] >= score[j] for j in range(k + 1, len(w))) else None
    return pd, depth, score


def analytic_inventory(sched: list[tuple[int, int, int]], score: list[int], audited: int) -> set[int]:
    claimed: set[int] = set()
    first_score = score[sched[0][0]]
    for j in range(A - 1):
        if score[j] >= first_score:
            claimed.add(j)
    for i, (t, L, _N) in enumerate(sched[:audited]):
        next_score = score[sched[i + 1][0]]
        for j in range(L):
            if score[t] - 5 * j >= next_score:
                claimed.add(t + j)
    return claimed


def byte_scalar_check() -> tuple[bool, bool, bool]:
    page = subprocess.check_output(["git", "show", f"{PIN}:{PAGE}"], text=True)
    definition = "δ̂(t,L) = ⌊O_t log₂3⌋ − t − L ,      δ(t,L) = ⌊log₂Λ_t⌋ − t − L ≥ δ̂(t,L) ."
    vacuity = "If `δ̂(t,L) ≥ 1`"
    partition = "`limsup_i −δ(t_i,L_i) = +∞`"
    return definition in page, vacuity in page, partition in page


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--erase-carry-gap", action="store_true")
    args = ap.parse_args()

    # Eight audited blocks plus one lookahead.  This is large enough to make a
    # genuinely quadratic pd comparison while remaining a bounded run.
    w, sched = build_endpoint(9, 5, 8, (1,))
    horizon = sched[7][2] + 1
    pd, depth, score = direct_pd_inventory(w, horizon)
    analytic = analytic_inventory(sched, score, 8)
    pd_symdiff = len(set(pd) ^ analytic)
    anchors_bad = sum(t not in pd for t, _L, _N in sched[:8])
    zeros_pd = sum(w[k] == 0 for k in pd)

    # Direct finite check of the published linear K(V) bound on the audited
    # exact inventory.  The report supplies the all-block inequality.
    threshold_bad = 0
    for V in range(0, 1001):
        shallow = [k for k in pd if depth[k] <= V]
        K_actual = max(shallow) + 1 if shallow else 0
        # Exact rational comparison K(V) <= 8(V+1)/3 + 2.
        threshold_bad += int(3 * (K_actual - 2) > 8 * (V + 1))

    O, C = carries(w)
    endpoint_rows: list[tuple[int, int, int, int]] = []
    endpoint_bad = 0
    for t, L, _N in sched[:8]:
        dhat = floor_log2_pow3(O[t]) - t - L
        delta = (3 ** O[t] + C[t]).bit_length() - 1 - t - L
        endpoint_rows.append((t, L, dhat, delta))
        endpoint_bad += int(delta < dhat)

    # New threshold/gap family: 3/5 and 2/3 were not among the frozen driver's
    # c=1/2 and c=5/8 controls; alternating 1,2 zero gaps changes the primitive.
    perturb_rows = []
    perturb_bad = 0
    for num, den in ((1, 2), (3, 5), (5, 8), (2, 3)):
        ww, ss = build_endpoint(8, num, den, (1, 2))
        OO, CC = carries(ww)
        deltas = []
        for t, L, _N in ss:
            dh = floor_log2_pow3(OO[t]) - t - L
            de = (3 ** OO[t] + CC[t]).bit_length() - 1 - t - L
            deltas.append((dh, de))
            perturb_bad += int(de < dh)
        perturb_rows.append((f"{num}/{den}", deltas[-1]))

    # The named scalar seam: this family lies on N1(4)'s own maximal,
    # zero-flanked window domain and makes the two signs disagree forever.
    scalar_bad = 0
    scalar_rows = []
    for t in range(10, 81):
        past = [0] * (t - 8) + [1] * 7 + [0]
        OO, CC = carries(past)
        L = 2
        dhat = floor_log2_pow3(OO[t]) - t - L
        delta = (3 ** OO[t] + CC[t]).bit_length() - 1 - t - L
        observed_delta = dhat if args.erase_carry_gap else delta
        scalar_bad += int(not (observed_delta == 1 and dhat == 9 - t))
        if t in (10, 20, 40, 80):
            scalar_rows.append((t, OO[t], CC[t], dhat, delta, delta - dhat))

    definition_ok, vacuity_ok, partition_ok = byte_scalar_check()
    byte_bad = int(not (definition_ok and vacuity_ok and partition_ok))
    # All three byte checks landing means the mismatch is present: vacuity is
    # hat-delta while the partition is exact delta.
    scalar_mismatch_exhibited = int(definition_ok and vacuity_ok and partition_ok)

    total_bad = (
        pd_symdiff + anchors_bad + zeros_pd + threshold_bad + endpoint_bad
        + perturb_bad + scalar_bad + byte_bad
    )
    print(f"PD_HORIZON={horizon} PD_COUNT={len(pd)} PD_SYMDIFF={pd_symdiff}")
    print(f"ANCHORS_BAD={anchors_bad} ZEROS_PD={zeros_pd} THRESHOLD_BAD={threshold_bad}")
    print(f"ENDPOINT_ROWS={endpoint_rows} ENDPOINT_BAD={endpoint_bad}")
    print(f"PERTURBED_LAST_DEFICITS={perturb_rows} PERTURB_BAD={perturb_bad}")
    print(f"SCALAR_ROWS={scalar_rows} SCALAR_FAMILY_BAD={scalar_bad}")
    print(
        f"PINNED_DEFINITION_FOUND={int(definition_ok)} "
        f"VACUITY_USES_HAT_DELTA={int(vacuity_ok)} "
        f"PARTITION_USES_DELTA={int(partition_ok)} "
        f"SAME_SCALAR_BYTE_FOR_BYTE=0 MISMATCH_EXHIBITED={scalar_mismatch_exhibited}"
    )
    print("REFUTING_R2_ONE_FUNCTIONAL_CLAIM=1")
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--erase-carry-gap")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
