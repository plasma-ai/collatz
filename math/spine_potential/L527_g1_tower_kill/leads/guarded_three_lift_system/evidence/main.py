#!/usr/bin/env python3
"""Re-run the guarded three-lift construction and all validation legs."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def run(command: list[str], log: Path) -> None:
    result = subprocess.run(
        command,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    log.write_text(result.stdout)
    print(result.stdout, end="")
    if result.returncode != 0:
        raise SystemExit(
            f"subcheck failed rc={result.returncode}: {' '.join(command)}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=HERE / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    operator_report = args.output_dir / "operator.json"
    operator_command = [
        sys.executable,
        str(HERE / "guarded_three_lift.py"),
        "--depths",
        "50",
        "--instance",
        "5,3,1,12,20,1",
        "--instance",
        "5,3,2,12,20,4",
        "--instance",
        "5,3,3,40,50,13",
        "--instance",
        "8,4,1,16,24,1",
        "--instance",
        "8,4,2,16,24,4",
        "--instance",
        "10,5,2,20,26,4",
        "--output",
        str(operator_report),
    ]
    run(operator_command, args.output_dir / "operator.log")

    cap_report = args.output_dir / "cap_sweep.json"
    run(
        [
            sys.executable,
            str(HERE / "guarded_three_lift.py"),
            "--depths",
            "20",
            "--instance",
            "5,3,3,12,50,13",
            "--instance",
            "5,3,3,20,50,13",
            "--instance",
            "5,3,3,30,50,13",
            "--instance",
            "5,3,3,40,50,13",
            "--output",
            str(cap_report),
        ],
        args.output_dir / "cap_sweep.log",
    )

    lift_report = args.output_dir / "independent_lifts.json"
    run(
        [
            sys.executable,
            str(HERE / "independent_three_lift_audit.py"),
            "--operator-report",
            str(operator_report),
            "--lift-digits",
            "8",
            "--instance-index",
            "0",
            "--instance-index",
            "1",
            "--output",
            str(lift_report),
        ],
        args.output_dir / "independent_lifts.log",
    )

    dominance_report = args.output_dir / "exact_dominance.json"
    run(
        [
            sys.executable,
            str(HERE / "exact_guard_dominance.py"),
            "--case",
            "5,3,1,9,1,9",
            "--case",
            "8,4,2,12,4,6",
            "--case",
            "10,5,2,14,4,5",
            "--output",
            str(dominance_report),
        ],
        args.output_dir / "exact_dominance.log",
    )

    source_report = args.output_dir / "saturated_mass_source.json"
    run(
        [
            sys.executable,
            str(HERE / "saturated_mass_source.py"),
            "--V",
            "5",
            "--min-d",
            "4",
            "--max-d",
            "20",
            "--cumulative-extra",
            "25",
            "--output",
            str(source_report),
        ],
        args.output_dir / "saturated_mass_source.log",
    )

    source_audit_report = args.output_dir / "independent_source_audit.json"
    run(
        [
            sys.executable,
            str(HERE / "independent_source_audit.py"),
            "--source-report",
            str(source_report),
            "--output",
            str(source_audit_report),
        ],
        args.output_dir / "independent_source_audit.log",
    )

    transport_report = args.output_dir / "residue_transport.json"
    run(
        [
            sys.executable,
            str(HERE / "residue_transport.py"),
            "--c",
            "3",
            "--d",
            "6",
            "--D",
            "4",
            "--output",
            str(transport_report),
        ],
        args.output_dir / "residue_transport.log",
    )

    transport_audit_report = (
        args.output_dir / "independent_transport_audit.json"
    )
    run(
        [
            sys.executable,
            str(HERE / "independent_transport_audit.py"),
            "--transport-report",
            str(transport_report),
            "--output",
            str(transport_audit_report),
        ],
        args.output_dir / "independent_transport_audit.log",
    )

    operator = json.loads(operator_report.read_text())
    cap_sweep = json.loads(cap_report.read_text())
    lifts = json.loads(lift_report.read_text())
    dominance = json.loads(dominance_report.read_text())
    source = json.loads(source_report.read_text())
    source_audit = json.loads(source_audit_report.read_text())
    transport = json.loads(transport_report.read_text())
    transport_audit = json.loads(transport_audit_report.read_text())
    assert operator["status"] == lifts["status"] == dominance["status"] == "PASS"
    assert source["status"] == source_audit["status"] == "PASS"
    assert transport["status"] == transport_audit["status"] == "PASS"
    assert {row["parameters"]["V"] for row in operator["instances"]} == {
        5,
        8,
        10,
    }
    assert {row["parameters"]["k"] for row in operator["instances"]} == {
        1,
        2,
        3,
    }
    assert cap_sweep["status"] == "PASS"
    cap_rows = []
    for report in cap_sweep["instances"]:
        blocks = report["all_components"]
        lower = Fraction(blocks["global_lower"])
        upper = Fraction(blocks["global_upper"])
        pass_upper = Fraction(blocks["pass_carrying_max_upper"])
        assert lower == upper == 1
        assert pass_upper < 1
        cap_rows.append(
            {
                "R": report["parameters"]["R"],
                "dmax": report["parameters"]["dmax"],
                "pass_component_upper": str(pass_upper),
            }
        )
    assert [row["R"] for row in cap_rows] == [12, 20, 30, 40]
    assert {row["dmax"] for row in cap_rows} == {50}
    assert all(
        Fraction(cap_rows[index]["pass_component_upper"])
        < Fraction(cap_rows[index + 1]["pass_component_upper"])
        for index in range(len(cap_rows) - 1)
    )

    rejected = [
        row for row in source["strict_guard_scan"] if not row["strict_guard"]
    ]
    constructed = [
        row for row in source["strict_guard_scan"] if row["strict_guard"]
    ]
    assert [row["d"] for row in rejected] == [4, 5]
    assert [row["d"] for row in constructed] == list(range(6, 21))
    assert all(
        row["exact_max_row_sum"] == f"4/{3 ** (row['d'] - 2)}"
        for row in source["shortest_return_matrix_bounds"]
    )
    assert all(
        row["spectral_radius_upper_lt_one"]
        for row in source["shortest_return_matrix_bounds"]
    )
    assert {row["d"] for row in source_audit["audited"]} == {6, 10, 15, 20}

    assert transport["fixed_mersenne_exit_residue"] == 10
    assert transport["theorem_W_depth"] == 4
    assert transport["theorem_W_steering_word"] == "11110"
    assert transport["shortest_post_steering_continuation"] == [0, 0, 1, 0]
    assert transport["transport_residue_trace"] == [
        10, 2, 17, 26, 26, 13, 20, 10, 2, 1
    ]
    assert transport["entry_residue"] == transport["terminal_entry_parity"] == 1
    assert transport["mersenne_q_residue_mod_2H"] == 131602343
    assert transport["verified_v2_q_minus_u_star"] == 4
    assert transport_audit["direct_continuation_trace"] == [13, 20, 10, 2, 1]

    enclosure_rows = []
    for report in operator["instances"]:
        assert all(row["width_identity"] for row in report["rows"])
        blocks = report["all_components"]
        assert blocks["all_upper_le_one"]
        assert blocks["pass_carrying_all_subcritical"]
        lower = Fraction(blocks["global_lower"])
        upper = Fraction(blocks["global_upper"])
        assert lower == 1
        assert upper == 1
        pass_upper_text = blocks["pass_carrying_max_upper"]
        pass_upper = (
            Fraction(pass_upper_text) if pass_upper_text is not None else None
        )
        if pass_upper is not None:
            assert pass_upper < 1
        enclosure_rows.append(
            {
                "parameters": report["parameters"],
                "reachable_states": report["reachable_states"],
                "global_rho": ["1", "1"],
                "pass_component_upper": pass_upper_text,
                "last_A_over_O": report["rows"][-1]["A_over_O"],
            }
        )

    # A mutation control: replacing the exact 1/3 split by one selected
    # ternary digit cannot match the exhaustive three-lift audit when an odd
    # branch occurs.  The first audited instance has O mass 1 at layer 1, so
    # its three raw lifted residue classes are all required.
    first_lift = lifts["audits"][0]
    assert int(first_lift["root_lifts"]) == 3**8
    assert any(Fraction(row["O"]) > 0 for row in first_lift["rows_checked"])

    summary = {
        "claim_scope": (
            "finite class-rooted saturated lower-bound system only; "
            "no uniform-in-V conclusion"
        ),
        "enclosures": enclosure_rows,
        "V5_k3_cap_sweep": cap_rows,
        "independent_lift_audits": len(lifts["audits"]),
        "pathwise_exact_dominance_cases": len(dominance["cases"]),
        "coded_source": {
            "constructed_caps": [row["R"] for row in constructed],
            "independent_audit_depths": sorted(
                row["d"] for row in source_audit["audited"]
            ),
            "shortest_return_all_subcritical": True,
            "scope": source["claim_scope"],
        },
        "compose_transport": {
            "modulus": transport["modulus"],
            "fixed_exit_residue": transport[
                "fixed_mersenne_exit_residue"
            ],
            "theorem_W_depth": transport["theorem_W_depth"],
            "steering_word": transport["theorem_W_steering_word"],
            "shortest_post_steering_continuation": transport[
                "shortest_post_steering_continuation"
            ],
            "entry_residue": transport["entry_residue"],
            "entry_parity": transport["terminal_entry_parity"],
            "q_residue_mod_2H": transport[
                "mersenne_q_residue_mod_2H"
            ],
            "scope": transport["scope"],
        },
        "status": "PASS",
    }
    summary_path = args.output_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"instances={len(enclosure_rows)}",
        f"lift_audits={len(lifts['audits'])}",
        f"dominance_cases={len(dominance['cases'])}",
        "global_rho=[1,1]",
        f"report={summary_path}",
    )


if __name__ == "__main__":
    main()
