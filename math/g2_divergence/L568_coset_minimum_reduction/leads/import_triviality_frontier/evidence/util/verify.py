#!/usr/bin/env python3
"""Separate verifier for the combined FD-4 certificate."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate", type=Path)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text())
    with tempfile.TemporaryDirectory(prefix="fd4-verify-") as td_raw:
        td = Path(td_raw)
        bpath, dpath = td / "boundary.json", td / "demand.json"
        bpath.write_text(json.dumps(data["boundary"], indent=2, sort_keys=True) + "\n")
        dpath.write_text(json.dumps(data["generic_demand"], indent=2, sort_keys=True) + "\n")
        b = subprocess.run(
            [sys.executable, str(HERE / "verify_boundary.py"), str(bpath)],
            text=True,
            capture_output=True,
        )
        d = subprocess.run(
            [sys.executable, str(HERE / "verify_deepen.py"), str(dpath)],
            text=True,
            capture_output=True,
        )
    print(b.stdout, end="")
    print(d.stdout, end="")
    f = data["registered_figures"]
    checks = [
        ("boundary verifier", b.returncode == 0),
        ("demand certificate verifier", d.returncode == 0),
        (
            "combined verdict",
            data["verdict"] == "FD4_REPRODUCED_WITH_MUTATION_CONVENTION_CORRECTION",
        ),
        ("mixed conductors", f["mixed_conductors"] == [7153, 1015513]),
        ("overstatements", f["depth_overstatements_bits_rounded_6"] == [1.13089, 1.537437]),
        ("second gaps", (f["second_termwise_gap_rounded_6"], f["second_survey_gap_rounded_6"]) == (2.645951, 1.108514)),
        (
            "aggregate mutations corrected",
            (f["aggregate_mutation_changed_sign_cells"], f["mutation_total_sign_cells"])
            == (80, 88),
        ),
        (
            "structural mutations",
            (f["structural_mutation_changed_sign_cells"], f["mutation_total_sign_cells"])
            == (88, 88),
        ),
        ("eight aggregate cancellations", len(f["aggregate_mutation_unchanged_cells"]) == 8),
        ("head census", f["zone_ii_heads"] == 475),
        ("argmin diversity", f["distinct_argmin_exponents"] == 330),
        ("ladder incidence", f["ladder_union_hits"] == 1),
        ("advertised absent", f["advertised_hits"] == {"t_mediant": 0, "t_star": 0}),
        ("medians", f["coset_medians"] == [28446, 31136, 18215, 17602]),
        ("boundary rerun", data["reruns"]["boundary_byte_identical"]),
        ("demand rerun", data["reruns"]["generic_demand_byte_identical"]),
    ]
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {label}")
    good = all(ok for _, ok in checks)
    print(f"VERIFIER={'PASS' if good else 'FAIL'} combined_checks={len(checks)}")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
