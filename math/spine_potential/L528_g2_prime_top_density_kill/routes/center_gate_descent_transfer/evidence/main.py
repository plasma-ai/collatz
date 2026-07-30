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


def run_leg(script: str, args: list[str], output: Path) -> dict:
    cmd = [sys.executable, str(HERE / script), *args, "--output", str(output)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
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

    for line in failures:
        print(f"FAIL: {line}")
    if failures:
        return 1
    print("all center-gate evidence legs passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
