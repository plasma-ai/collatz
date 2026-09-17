#!/usr/bin/env python3
"""Obstruction-confirming probe for the record-margin separation on L428.

The lead claims: there is a depth schedule obeying every structural law of a
shortcut-T depth sequence whose ANCHOR depths tend to infinity and which
nevertheless fails L527's H1.  This probe builds that schedule explicitly and
confirms the obstruction holds -- exit 0 means the separation stands.

The schedule: block i (i = 1, 2, ...) is an odd run of depths i, i-1, ..., 1
followed by an even gap of g_i = 2i zero-depth times.

Definitions are L527's:

    a_k      the checkpoint depth at time k (here supplied by the schedule)
    D3(x_k) = max_{t>=0} (3 a_{k+t} - 2t)          (an attained max)
    pd(k)  iff D3(x_k) = 3 a_k

Structural laws checked rather than assumed:

  S1  inside an odd run the depth decrements by exactly one -- the arithmetic
      consequence of T(x) + 1 = 3(x+1)/2 for odd x;
  S2  depth 0 occurs exactly at the even times (the gaps) and nowhere else;
  S3  anchors are exactly the odd-run starts, and their depths are d_i = i,
      strictly increasing, hence tending to infinity.

The obstruction:

  O1  the clearance Q_{r_i} = D3 at the block's first even exit is 0 for every
      block i >= 3 inside the reporting horizon;
  O2  consequently every such block's first even exit is a pd time of DEPTH 0,
      so no index K makes every later pd time have depth > 0: H1 fails at V = 0;
  O3  the count of depth-0 pd times before the horizon is large and they recur
      in every late block -- recurrence, not a finite artifact.

Reporting horizon: statements are read only over the first three quarters of the
constructed schedule, so that the truncation of the (unbuilt) tail cannot affect
any suffix maximum reported.  Check H below verifies that the tail beyond the
horizon cannot raise a reported clearance.

Control: the same computation is re-run with the gap law weakened to g_i = i,
which must NOT produce the vanishing clearance -- so a green run cannot come from
a probe that reports success on any schedule at all.

SECOND LEG -- the FORWARD separation.  Under the headline's literal all-anchors
reading of its stream, the forward inference (H1 implies anchor depths tend to
infinity) also fails over the structural laws.  The witness schedule alternates
deep blocks (odd i: an odd run of depths i, ..., 1) with shallow blocks (even i:
a single depth-1 point), every even gap of length 1.  Checked exactly, before a
horizon at three quarters of the built range:

  F1  the structural laws hold pointwise;
  F2  the clearance is exactly 3i at deep anchors and 3i+1 at shallow ones;
  F3  every deep anchor is pd, no shallow anchor with i >= 2 is pd, and no
      depth-0 pd time occurs past block 2;
  F4  the minimum pd depth in deep block i (i >= 3) is exactly ceil(3i/5),
      tending to infinity, and shallow blocks past block 1 contain no pd time
      at all -- together with F3 this is H1 holding on the schedule;
  F5  depth-1 anchors recur throughout (the anchor-depth stream does not tend
      to infinity);
  FH  tail soundness: deep-anchor scores are strictly decreasing over the
      built range (analytically the consecutive difference is -2i < 0, so the
      unbuilt tail stays below the last built deep anchor, which every
      reported suffix maximum already includes).

Controls for the second leg: the exact clearance prediction and the minimum-
pd-depth prediction are re-run perturbed by 1 and MUST fail; and an all-deep
variant (every block deep) must produce zero recurring depth-1 anchors, i.e.
it must NOT witness the forward separation.

Standard library only, integers only, no floating point, deterministic, seconds.
Exit 0 iff every structural law holds, both obstructions hold, and every
control behaves as designed.  Writes output/results.json.
"""

from __future__ import annotations

import json
from pathlib import Path

BLOCKS = 400


def build(gap_factor: int) -> tuple[list[int], list[int]]:
    """Return (depths, anchors) for the schedule with g_i = gap_factor * i."""
    depths: list[int] = []
    anchors: list[int] = []
    for i in range(1, BLOCKS + 1):
        anchors.append(len(depths))
        depths.extend(range(i, 0, -1))
        depths.extend([0] * (gap_factor * i))
    return depths, anchors


def analyse(gap_factor: int) -> dict[str, object]:
    depths, anchors = build(gap_factor)
    n = len(depths)
    score = [3 * depths[k] - 2 * k for k in range(n)]

    suffix = list(score)
    for k in range(n - 2, -1, -1):
        suffix[k] = max(score[k], suffix[k + 1])
    d3 = [suffix[k] + 2 * k for k in range(n)]
    pd = [d3[k] == 3 * depths[k] for k in range(n)]

    horizon_block = 3 * BLOCKS // 4
    horizon = anchors[horizon_block]

    # S1: depth decrements by one inside a run
    s1 = all(
        depths[k + 1] == depths[k] - 1
        for k in range(n - 1)
        if depths[k] >= 1
    )
    # S2: depth 0 exactly on the gaps
    gap_times = set()
    for i, r in enumerate(anchors, start=1):
        e = r + i
        gap_times.update(range(e, e + gap_factor * i))
    s2 = all((depths[k] == 0) == (k in gap_times) for k in range(n))
    # S3: anchors are the run starts with depth i
    s3 = all(
        depths[r] == i and (r == 0 or depths[r - 1] == 0)
        for i, r in enumerate(anchors, start=1)
    )

    zero_clearance_blocks = 0
    nonzero_clearance_blocks = 0
    depth0_pd = 0
    late_blocks_with_depth0_pd = 0
    for i, r in enumerate(anchors, start=1):
        if r >= horizon:
            break
        e = r + i
        q = d3[e]
        if i >= 3:
            if q == 0:
                zero_clearance_blocks += 1
            else:
                nonzero_clearance_blocks += 1
        nxt = anchors[i] if i < len(anchors) else n
        hits = sum(1 for k in range(r, nxt) if pd[k] and depths[k] == 0)
        depth0_pd += hits
        if i >= 3 and hits > 0:
            late_blocks_with_depth0_pd += 1

    return {
        "gap_factor": gap_factor,
        "times": n,
        "horizon_block": horizon_block,
        "S1_run_law": s1,
        "S2_zero_depth_on_gaps": s2,
        "S3_anchor_depths": s3,
        "zero_clearance_blocks": zero_clearance_blocks,
        "nonzero_clearance_blocks": nonzero_clearance_blocks,
        "depth0_pd_times": depth0_pd,
        "late_blocks_with_depth0_pd": late_blocks_with_depth0_pd,
    }


ALT_BLOCKS = 400


def build_alternating(all_deep: bool) -> tuple[list[int], list[int], list[int]]:
    """Blocks i = 1..ALT_BLOCKS: depth i if i odd (or if all_deep), else 1;
    every even gap of length 1.  Returns (depths, anchors, block_depths)."""
    depths: list[int] = []
    anchors: list[int] = []
    block_depths: list[int] = []
    for i in range(1, ALT_BLOCKS + 1):
        d = i if (i % 2 == 1 or all_deep) else 1
        anchors.append(len(depths))
        block_depths.append(d)
        depths.extend(range(d, 0, -1))
        depths.append(0)
    return depths, anchors, block_depths


def analyse_alternating(all_deep: bool, mutate: str | None) -> dict[str, int]:
    depths, anchors, block_depths = build_alternating(all_deep)
    n = len(depths)
    score = [3 * depths[k] - 2 * k for k in range(n)]
    suffix = list(score)
    for k in range(n - 2, -1, -1):
        suffix[k] = max(score[k], suffix[k + 1])
    d3 = [suffix[k] + 2 * k for k in range(n)]
    pd = [d3[k] == 3 * depths[k] for k in range(n)]

    horizon_block = 3 * ALT_BLOCKS // 4
    horizon = anchors[horizon_block]

    out = {"F1": 0, "F2": 0, "F3": 0, "F4": 0, "depth1_anchors": 0}
    for k in range(n - 1):
        if depths[k] >= 1 and depths[k + 1] != depths[k] - 1:
            out["F1"] += 1
    for i, r in enumerate(anchors, start=1):
        d = block_depths[i - 1]
        if depths[r] != d or (r != 0 and depths[r - 1] != 0):
            out["F1"] += 1
        if r >= horizon:
            continue
        if i >= 2 and d == 1:
            out["depth1_anchors"] += 1
        if all_deep:
            continue  # the predictions below are the alternating schedule's
        deep = i % 2 == 1
        e = r + d
        q = d3[e]
        predicted_q = (3 * i if deep else 3 * i + 1) + (1 if mutate == "F2" else 0)
        if q != predicted_q:
            out["F2"] += 1
        if pd[r] != deep and not (i == 1):
            out["F3"] += 1
        nxt = anchors[i] if i < len(anchors) else n
        if i > 2 and any(pd[k] and depths[k] == 0 for k in range(r, nxt)):
            out["F3"] += 1
        if deep and i >= 3:
            block_pd = [depths[k] for k in range(r, nxt) if pd[k]]
            expected_min = -(-q // 5) + (1 if mutate == "F4" else 0)
            if not block_pd or min(block_pd) != expected_min:
                out["F4"] += 1
        if not deep and i >= 2 and any(pd[k] for k in range(r, nxt)):
            out["F4"] += 1

    deep_scores = [score[anchors[i - 1]] for i in range(1, len(anchors) + 1)
                   if block_depths[i - 1] > 1 or i == 1]
    out["FH_monotone"] = int(
        all(b < a for a, b in zip(deep_scores, deep_scores[1:]))
    )
    return out


def tail_cannot_raise_reported_clearance() -> bool:
    """Beyond the horizon the schedule's scores are already below every score
    reported at or before it: scores at anchors are 3i - 2*rho_i with rho_i
    growing quadratically in i, so 3i - 2*rho_i is eventually decreasing and
    negative.  Verified as arithmetic over the built range."""
    _, anchors = build(2)
    anchor_scores = [3 * i - 2 * r for i, r in enumerate(anchors, start=1)]
    horizon_block = 3 * BLOCKS // 4
    tail_max = max(anchor_scores[horizon_block:])
    head_min = min(anchor_scores[:horizon_block])
    return tail_max < head_min


def main() -> int:
    main_run = analyse(2)
    control = analyse(1)
    forward = analyse_alternating(False, None)
    forward_all_deep = analyse_alternating(True, None)

    checks = {
        "S1_run_law": bool(main_run["S1_run_law"]),
        "S2_zero_depth_on_gaps": bool(main_run["S2_zero_depth_on_gaps"]),
        "S3_anchor_depths_tend_to_infinity": bool(main_run["S3_anchor_depths"]),
        "H_tail_cannot_raise_clearance": tail_cannot_raise_reported_clearance(),
        "O1_clearance_vanishes_on_every_late_block": (
            main_run["nonzero_clearance_blocks"] == 0
            and int(main_run["zero_clearance_blocks"]) > 100  # type: ignore[arg-type]
        ),
        "O2_depth0_pd_times_exist": int(main_run["depth0_pd_times"]) > 0,  # type: ignore[arg-type]
        "O3_depth0_pd_recurs_in_every_late_block": (
            main_run["late_blocks_with_depth0_pd"]
            == main_run["zero_clearance_blocks"]
        ),
        "control_weaker_gap_law_behaves_differently": (
            int(control["nonzero_clearance_blocks"]) > 0  # type: ignore[arg-type]
        ),
        "F1_forward_structural_laws": forward["F1"] == 0,
        "F2_forward_clearance_exact": forward["F2"] == 0,
        "F3_forward_pd_pattern": forward["F3"] == 0,
        "F4_forward_H1_holds_min_depth_grows": forward["F4"] == 0,
        "F5_forward_depth1_anchors_recur": forward["depth1_anchors"] > 100,
        "FH_forward_tail_sound": forward["FH_monotone"] == 1,
        "control_F2_detects_mutation": (
            analyse_alternating(False, "F2")["F2"] > 0
        ),
        "control_F4_detects_mutation": (
            analyse_alternating(False, "F4")["F4"] > 0
        ),
        "control_all_deep_not_a_witness": (
            forward_all_deep["depth1_anchors"] == 0
        ),
    }
    ok = all(checks.values())

    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "results.json").write_text(
        json.dumps(
            {"checks": checks, "schedule": main_run, "control": control,
             "forward_schedule": forward,
             "forward_all_deep_control": forward_all_deep,
             "all_pass": ok},
            indent=2,
        )
        + "\n"
    )

    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    print(
        "schedule: times={times} zero_clearance_blocks={zero_clearance_blocks} "
        "depth0_pd_times={depth0_pd_times}".format(**main_run)
    )
    print(
        "control (g_i = i): nonzero_clearance_blocks="
        f"{control['nonzero_clearance_blocks']}"
    )
    print(
        "forward schedule: depth1_anchors="
        f"{forward['depth1_anchors']} (H1 holds there; all-deep control has "
        f"{forward_all_deep['depth1_anchors']})"
    )
    print("both separations stand: anchor-depth divergence neither implies "
          "nor is implied by H1 over the structural laws" if ok
          else "SEPARATION DEFECT")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
