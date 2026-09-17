#!/usr/bin/env python3
"""Evidence driver for the center_gate_descent_transfer route's probes.

Four lead probes, not proofs: each sibling script is the exact
pre-registered probe run verbatim at its registered domain (the scripts
refuse any other domain), and this driver asserts the decisive verdict
fields recorded on the route page.

  e1_admissible_repair.py  admissible-window descent-law check: the
                           D1/D2/D2f/D4 congruence chain, mutation teeth,
                           and position teeth (32 fixed-seed random arcs)
                           on every cell satisfying the admissibility
                           guard 2^T < D_{k-1}, T in {4,8,16,32,64}, at
                           the seven nontrivial spine pairs, both signs
                           (loads e1_descent_probe.py for the shared
                           displayed forms).
  e2_floor_probe.py        the monomial-window floor z*|u| >= D_k - 3^b 2^i
                           at (19,12)/(65,41)/(84,53), both signs, labels
                           u in {D_{k-1}, |e'_k|}, with the smooth-label
                           and twin-cycle mutations.
  e2_dock_audit.py         the independent D2 dock audit (odd seeds
                           < 2^16, N in [64,128], horizon 38): carry
                           ledger and pd recurrence verified on every
                           prefix; the driver asserts the DEATH read —
                           deduped docked events occupy > 0.9*7153 carry
                           classes, the pre-committed uniform-filling
                           threshold (the dock is dead as posed).
  e3_rung_events.py        exhaustive anchored-smallness enumeration at
                           (C,w) = (1000,10) on the nine spine rungs with
                           exact degeneracy classification; the driver
                           asserts zero events at every rung from (27,17)
                           on, no all-rung recurring tuple, and that every
                           principal y = 1 hit fails the window clause.
  e1_guard_boundary.py     the exact guard-boundary extension of the
                           descent law: the 46 registered admissible cells
                           plus the 16 exact largest-admissible-T boundary
                           cells, both D4 directions; the driver asserts
                           zero identity/normalized failures and that the
                           only recorded failures are the two pre-committed
                           M5-position-empty entries at the finite
                           (5,3)->(8,5), T = 2 calibration cell.
  e2_floor_exhaustive.py   the twelve-rung exhaustive floor scan
                           (19,12) through (1054,665), both signs, labels
                           u in {D_{k-1}, |e'_k|}, every monomial
                           3^b 2^i <= D_k/2 (616,240 monomials); the
                           driver asserts survival with zero failures.
  e2_dock_sign_states.py   source of record for the three sign-sensitive
                           dock candidate states S1/S2/S3 and the breadth
                           census rule (not driven here; superseded by the
                           two audits below, which carry the verdict).
  e2_dock_sign_null_audit.py
                           the null-calibrated adversarial audit at the
                           registered odd-seed domain < 2^16: the driver
                           asserts S2/S3 are constant map tags (added
                           datum cardinality 1) and S1's incremental TV
                           does not beat the eight-replica same-support
                           null battery (the dock candidates die).
  e2_dock_seam_fibres.py   the per-seam fiber census at the registered
                           odd-seed domain < 2^18: the driver asserts no
                           bulk seam fiber reaches the declared 169-class
                           dock target (0 of 6 pass; the rare deep-seam
                           fibers remain the recorded unforced loophole).

All arithmetic on decisive paths is exact int/Fraction inside the probes.
Exit 0 means every assertion below passed.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run_leg(script: str, args: list[str], output: Path,
            ok_exits: tuple[int, ...] = (0,)) -> dict:
    # falsified-as-probed legs exit 1 by design; their JSON verdict fields
    # are asserted below, so an expected nonzero exit is not a crash.
    cmd = [sys.executable, str(HERE / script), *args, "--output", str(output)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode not in ok_exits:
        sys.stderr.write(proc.stdout + proc.stderr)
        raise SystemExit(f"{script}: exit {proc.returncode}")
    return json.loads(output.read_text())


def main() -> int:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        e1 = run_leg(
            "e1_admissible_repair.py",
            ["--widths", "4,8,16,32,64", "--random-arcs", "32",
             "--source", str(HERE / "e1_descent_probe.py")],
            tmp / "e1.json",
        )
        for check, ok in [
            ("e1 outcome survived", e1["outcome"] == "survived-probe"),
            ("e1 admissible cells present", len(e1["cells"]) == 46),
            ("e1 zero law failures", not e1["law_failures"]),
            ("e1 zero mutation failures", not e1["mutation_failures"]),
            ("e1 zero position-empty cells", not e1["position_empty_cells"]),
        ]:
            if not ok:
                failures.append(check)

        e2f = run_leg(
            "e2_floor_probe.py",
            ["--max-rungs", "3", "--max-monomials-per-cell", "10000"],
            tmp / "e2f.json",
        )
        pin = e2f["principal_pin_D7153_u139"]
        for check, ok in [
            ("e2 floor cells all ok", e2f["all_floor_cells_ok"] is True),
            ("e2 mutations ok", e2f["mutations_ok"] is True),
            ("e2 principal pin ok", e2f["principal_pin_ok"] is True),
            ("e2 windowed minimum 361", pin["window_minimum"] == 361),
            ("e2 full-orbit collapse to 1", pin["full_orbit"]["minimum"] == 1),
        ]:
            if not ok:
                failures.append(check)

        e2a = run_leg(
            "e2_dock_audit.py",
            ["--seed-limit", "65536", "--n-min", "64", "--n-max", "128",
             "--horizon", "38", "--path-cap", "5000"],
            tmp / "e2a.json",
        )
        death_threshold = (9 * 7153 + 9) // 10  # the pre-committed 0.9 * 7153
        for check, ok in [
            ("e2 audit implementation sound", e2a["audit_pass"] is True),
            ("e2 dock death read (occupancy above threshold)",
             e2a["dedup_occupancy"] >= death_threshold),
        ]:
            if not ok:
                failures.append(check)

        e3 = run_leg(
            "e3_rung_events.py",
            ["--C", "1000", "--w", "10", "--max-rungs", "9",
             "--max-monomials-per-rung", "10000", "--max-events", "500000",
             "--random-seed", "2303"],
            tmp / "e3.json",
        )
        late_events = sum(
            r["event_count"] for r in e3["rung_summaries"]
            if r["current"][0] >= 27
        )
        for check, ok in [
            ("e3 outcome survived", e3["outcome"] == "survived-probe"),
            ("e3 zero identity failures", not e3["identity_failures"]),
            ("e3 zero equation failures", not e3["equation_failures"]),
            ("e3 zero sign failures", not e3["sign_failures"]),
            ("e3 no all-rung recurring tuple",
             not e3["systematic_all_rung_tuples"]),
            ("e3 zero events from (27,17) on", late_events == 0),
            ("e3 principal hits all fail window",
             e3["principal_hit_7153"]["all_hits_fail_window"] is True),
        ]:
            if not ok:
                failures.append(check)

        q1 = run_leg(
            "e1_guard_boundary.py",
            ["--source", str(HERE / "e1_descent_probe.py"),
             "--widths", "4,8,16,32,64", "--random-arcs", "32",
             "--depth-budget", "65536"],
            tmp / "q1.json",
            ok_exits=(0, 1),
        )
        q1_fail_kinds = [
            f["kind"] for row in q1["failures"] for f in row["failures"]
        ]
        for check, ok in [
            ("q1 registered cells 46", q1["registered_cell_count"] == 46),
            ("q1 boundary cells 16", q1["boundary_cell_count"] == 16),
            ("q1 only failures are the two calibration M5 rows",
             len(q1["failures"]) == 2
             and all(row["phase"] == "guard_boundary"
                     and row["pair"] == [[5, 3], [8, 5]] and row["T"] == 2
                     for row in q1["failures"])
             and set(q1_fail_kinds) == {"M5_position_empty"}),
        ]:
            if not ok:
                failures.append(check)

        q2 = run_leg(
            "e2_floor_exhaustive.py",
            ["--max-rungs", "12", "--max-monomials-per-rung", "1000000",
             "--max-total-monomials", "3000000"],
            tmp / "q2.json",
        )
        for check, ok in [
            ("q2 outcome survived", q2["outcome"] == "survived-probe"),
            ("q2 twelve rungs", len(q2["rungs"]) == 12),
            ("q2 exhaustive monomial count",
             q2["total_monomials"] == 616240),
            ("q2 zero failures", not q2["failures"]),
        ]:
            if not ok:
                failures.append(check)

        q3a = run_leg(
            "e2_dock_sign_null_audit.py",
            ["--seed-limit", "65536"],
            tmp / "q3a.json",
            ok_exits=(0, 1),
        )
        card = q3a["added_datum_cardinality"]
        obs_inc = q3a["observed"]["S1_increment_over_base"]
        null_max_inc = max(
            row["S1_increment_over_base"]["numerator"]
            for row in q3a["null_battery"]
        )
        for check, ok in [
            ("q3 audit outcome falsified", q3a["outcome"]
             == "falsified-as-probed"),
            ("q3 S2/S3 constant map tags",
             card["S2"] == 1 and card["S3"] == 1),
            ("q3 S1 nonconstant yet below null battery",
             card["S1"] >= 2
             and obs_inc["numerator"] <= null_max_inc),
        ]:
            if not ok:
                failures.append(check)

        q3f = run_leg(
            "e2_dock_seam_fibres.py",
            ["--seed-limit", "262144"],
            tmp / "q3f.json",
            ok_exits=(0, 1),
        )
        for check, ok in [
            ("q3 fibre outcome falsified", q3f["outcome"]
             == "falsified-as-probed"),
            ("q3 no bulk fibre reaches the 169-class target",
             q3f["bulk_fibre_count"] == 6
             and q3f["bulk_fibres_passing"] == 0),
        ]:
            if not ok:
                failures.append(check)

    for line in failures:
        print(f"FAIL: {line}")
    if failures:
        return 1
    print("all center-gate evidence legs passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
