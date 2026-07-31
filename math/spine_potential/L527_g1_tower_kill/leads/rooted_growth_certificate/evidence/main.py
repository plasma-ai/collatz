#!/usr/bin/env python3
"""Exact evidence for the rooted-growth finite frontier and obstructions.

Checks, using only Python integers:

* every declared finite Collatz witness and its post-tape compliant-pd rows;
* the rooted paths, designed words, affine carry, and count-to-size data;
* the V=25 witness's exact V=26 blocker (not a V=26 nonexistence claim);
* the need for a separate odd-run exit register;
* loss of one ternary digit under an odd inverse; and
* failure of exact finite-cap D3 saturation.

The default run is full and normally takes well under one second.  The report
destination is configurable and defaults under evidence/output/.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent


class CertificateError(AssertionError):
    """A declared certificate or structural fixture is false."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateError(message)


def shortcut_T(x: int) -> int:
    require(isinstance(x, int) and x > 0, "T requires a positive integer")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    require(isinstance(x, int) and x > 0, "v2 requires a positive integer")
    return (x & -x).bit_length() - 1


def orbit_to_one(n: int, cap: int = 2_000_000) -> list[int]:
    """Return n,T(n),...,1, refusing an unverified nonterminating run."""
    require(isinstance(n, int) and n > 0, "seed must be a positive integer")
    values = [n]
    while values[-1] != 1:
        require(len(values) <= cap, f"orbit cap {cap} reached")
        values.append(shortcut_T(values[-1]))
    return values


def d3_profile(values: list[int]) -> list[int]:
    """Compute exact D3 before the first visit to 1.

    D3(1)=3 on the 1,2 cycle, and

        D3(x) = max(3*v2(x+1), D3(T(x))-2).
    """
    require(values and values[-1] == 1, "profile requires an orbit ending at 1")
    d3 = [0] * len(values)
    d3[-1] = 3
    for j in range(len(values) - 2, -1, -1):
        d3[j] = max(3 * v2(values[j] + 1), d3[j + 1] - 2)
    return d3


def full_anchor_profile(n: int, V: int) -> dict[str, Any]:
    """Reconstruct anchors, pd flags, clearances, and the compliant prefix."""
    require(isinstance(V, int) and V >= 1, "threshold must be positive")
    values = orbit_to_one(n)
    d3 = d3_profile(values)

    anchors: list[dict[str, Any]] = []
    for r, x in enumerate(values):
        d = v2(x + 1)
        is_anchor = d > 0 and (r == 0 or v2(values[r - 1] + 1) == 0)
        if not is_anchor:
            continue
        e = r + d
        # The terminal visit to 1 begins the known 1,2 cycle.  It is later
        # than every row used by these finite certificates.
        if e >= len(values):
            continue
        anchors.append(
            {
                "r": r,
                "d": d,
                "Q": d3[e],
                "pd": d3[r] == 3 * d,
                "x": x,
                "exit_clock": e,
                "exit": values[e],
            }
        )

    pd_rows = [a for a in anchors if a["pd"]]
    leading: list[dict[str, Any]] = []
    blocker: dict[str, Any] | None = None
    for a in pd_rows:
        if a["Q"] <= V:
            blocker = a
            break
        leading.append(a)

    tape = n.bit_length()
    post = [
        [a["r"], a["d"], a["Q"]]
        for a in leading
        if a["r"] >= tape
    ]
    return {
        "bitlength": tape,
        "convergence_clock": len(values) - 1,
        "D3_at_seed": d3[0],
        "post_tape": post,
        "leading_compliant_pd": [
            [a["r"], a["d"], a["Q"]] for a in leading
        ],
        "first_noncompliant_pd": (
            None if blocker is None
            else [blocker["r"], blocker["d"], blocker["Q"]]
        ),
        "anchors": anchors,
    }


def floor_log3(a: int) -> int:
    require(a >= 1, "floor_log3 requires a positive integer")
    power = 1
    exponent = 0
    while 3 * power <= a:
        power *= 3
        exponent += 1
    require(power <= a < 3 * power, "floor_log3 postcondition failed")
    return exponent


def affine_path(n: int, h: int) -> dict[str, Any]:
    """Check 2^j x_j = 3^o n + C at every prefix of the path."""
    require(h >= 1, "rooted path depth must be positive")
    x = n
    odd = 0
    carry = 0
    parity: list[str] = []
    for j in range(h):
        bit = x & 1
        parity.append(str(bit))
        if bit:
            carry = 3 * carry + (1 << j)
            odd += 1
        x = shortcut_T(x)
        require(
            (1 << (j + 1)) * x == 3**odd * n + carry,
            f"affine identity failed at prefix {j + 1}",
        )
    return {
        "root": x,
        "odd_edges": odd,
        "carry": carry,
        "parities": "".join(parity),
        "floor_log3_root": floor_log3(x),
        "odd_power_beats_root": 3**odd > x,
        "past_tape": n < (1 << h),
    }


def check_rooted_path(n: int, V: int, path: dict[str, Any]) -> dict[str, Any]:
    h = path["reverse_depth"]
    affine = affine_path(n, h)
    require(affine["parities"] == path["prefix_parities"], "prefix word mismatch")
    require(affine["root"] == path["root"], "T^h(n) != declared root")
    require(affine["past_tape"], "root arrival is not past the tape horizon")
    require(path["prefix_parities"][-1] == "0", "root is not anchor-preserved")

    root = affine["root"]
    design = path["design_parities"]
    x = root
    got_design: list[str] = []
    for _ in design:
        got_design.append(str(x & 1))
        x = shortcut_T(x)
    require("".join(got_design) == design, "designed parity word mismatch")

    J = path["root_modulus_bits"]
    require(len(design) == J, "design length != root modulus bits")
    require(0 <= path["root_residue"] < (1 << J), "noncanonical root residue")
    require(
        root == path["root_residue"] + (path["root_parameter"] << J),
        "declared root cylinder is not inhabited",
    )

    require(
        affine["odd_edges"] == path["expected_odd_edges"],
        "odd-edge count mismatch",
    )
    require(
        affine["floor_log3_root"] == path["expected_floor_log3_root"],
        "floor(log_3(root)) mismatch",
    )
    require(
        affine["odd_edges"] == affine["floor_log3_root"] + 1,
        "concrete path does not cross the K-count size threshold",
    )
    require(affine["carry"] > 0, "odd affine carry is not positive")
    require(affine["odd_power_beats_root"], "3^o does not exceed the root")

    root_profile = full_anchor_profile(root, V)
    expected_targets = path["expected_root_targets"]
    require(
        root_profile["leading_compliant_pd"][: len(expected_targets)]
        == expected_targets,
        "root-future target anchors mismatch",
    )
    require(len(expected_targets) >= 2, "fewer than two rooted targets")
    return {
        "reverse_depth": h,
        "root": root,
        "design_length": J,
        "root_targets": expected_targets,
        **affine,
    }


def check_certificate(cert: dict[str, Any]) -> dict[str, Any]:
    name = cert["name"]
    n = cert["n"]
    V = cert["V"]
    profile = full_anchor_profile(n, V)
    require(profile["bitlength"] == cert["expected_bitlength"], f"{name}: bits")
    require(
        profile["convergence_clock"] == cert["expected_convergence_clock"],
        f"{name}: convergence clock",
    )
    expected = cert["expected_post_tape"]
    require(len(expected) >= 2, f"{name}: fewer than two declared anchors")
    require(
        profile["post_tape"][: len(expected)] == expected,
        f"{name}: post-tape compliant-pd rows mismatch",
    )
    require(
        all(r >= profile["bitlength"] and q > V for r, _d, q in expected),
        f"{name}: declared row violates a strict inequality",
    )
    if "expected_compliant_prefix" in cert:
        require(
            profile["leading_compliant_pd"]
            == cert["expected_compliant_prefix"],
            f"{name}: full compliant prefix mismatch",
        )
    if "expected_terminator" in cert:
        require(
            profile["first_noncompliant_pd"] == cert["expected_terminator"],
            f"{name}: terminator mismatch",
        )

    rooted = None
    if "rooted_path" in cert:
        rooted = check_rooted_path(n, V, cert["rooted_path"])
        offsets = [
            [r - rooted["reverse_depth"], d, q]
            for r, d, q in expected
        ]
        require(
            offsets == cert["rooted_path"]["expected_root_targets"],
            f"{name}: global/root target offset mismatch",
        )

    return {
        "name": name,
        "V": V,
        "n": n,
        "bitlength": profile["bitlength"],
        "convergence_clock": profile["convergence_clock"],
        "post_tape": profile["post_tape"],
        "first_noncompliant_pd": profile["first_noncompliant_pd"],
        "rooted_path": rooted,
    }


def d3_at_seed(n: int) -> int:
    values = orbit_to_one(n)
    return d3_profile(values)[0]


def initial_anchor_data(n: int) -> dict[str, Any]:
    values = orbit_to_one(n)
    d3 = d3_profile(values)
    d = v2(n + 1)
    require(d > 0 and d < len(values), "fixture is not an initial anchor")
    return {
        "n": n,
        "depth": d,
        "D3": d3[0],
        "exit": values[d],
        "Q": d3[d],
        "pd": d3[0] == 3 * d,
    }


def check_exit_register_obstruction() -> dict[str, Any]:
    low = initial_anchor_data(29)
    high = initial_anchor_data(61)
    require((low["depth"], low["D3"]) == (1, 3), "29 register fixture")
    require((high["depth"], high["D3"]) == (1, 3), "61 register fixture")
    require((low["Q"], high["Q"]) == (2, 5), "exit clearances changed")
    require(not (low["Q"] > 2) and high["Q"] > 2, "strict guard split failed")
    return {
        "threshold": 2,
        "same_depth_and_D3": [1, 3],
        "failing_anchor": low,
        "passing_anchor": high,
    }


def check_ternary_digit_loss() -> dict[str, Any]:
    cases: list[dict[str, Any]] = []
    for k in range(1, 13):
        for R in range(1, 7):
            modulus = (1 << R) * 3**k
            x0 = 2
            x1 = x0 + modulus
            require(x0 % modulus == x1 % modulus, "successor states differ")
            p0 = (2 * x0 - 1) // 3
            p1 = (2 * x1 - 1) // 3
            require(shortcut_T(p0) == x0, "first odd inverse invalid")
            require(shortcut_T(p1) == x1, "second odd inverse invalid")
            require(
                (p1 - p0) == (1 << (R + 1)) * 3 ** (k - 1),
                "odd-parent difference formula failed",
            )
            require(
                p0 % (3**k) != p1 % (3**k),
                "odd inverse did not lose a ternary digit",
            )
            cases.append(
                {
                    "k": k,
                    "R": R,
                    "successor_residue": x0 % modulus,
                    "odd_parent_residues_mod_3k": [
                        p0 % (3**k),
                        p1 % (3**k),
                    ],
                }
            )
    return {"case_count": len(cases), "cases": cases}


def check_saturation_obstruction() -> dict[str, Any]:
    cap = 3
    rows = [
        {"x": 1, "D3": d3_at_seed(1), "even_parent_D3": d3_at_seed(2)},
        {"x": 9, "D3": d3_at_seed(9), "even_parent_D3": d3_at_seed(18)},
    ]
    require([row["D3"] for row in rows] == [3, 5], "successor D3 fixture")
    require([min(cap, row["D3"]) for row in rows] == [3, 3], "clipping")
    require(
        [row["even_parent_D3"] for row in rows] == [1, 3],
        "clipped successor has no exact parent transition",
    )
    return {"cap": cap, "rows": rows}


def check_frontier(payload: dict[str, Any]) -> dict[str, Any]:
    by_name = {c["name"]: c for c in payload["certificates"]}
    v24 = by_name["new-rooted-V22"]
    v25 = by_name["new-rooted-V25"]

    p24 = full_anchor_profile(v24["n"], 24)
    p24_fail = full_anchor_profile(v24["n"], 25)
    require(len(p24["post_tape"]) >= 2, "V=24 witness failed")
    require(p24_fail["post_tape"] == [], "V=22 seed unexpectedly passes V=25")
    require(
        p24_fail["first_noncompliant_pd"] == [31, 24, 25],
        "V=22 seed blocker mismatch",
    )

    p25 = full_anchor_profile(v25["n"], 25)
    p26 = full_anchor_profile(v25["n"], 26)
    require(len(p25["post_tape"]) >= 2, "V=25 witness failed")
    require(p26["post_tape"] == [], "V=25 seed unexpectedly passes V=26")
    require(
        p26["first_noncompliant_pd"] == [33, 25, 26],
        "V=25 seed's V=26 blocker mismatch",
    )

    v26 = by_name["new-rooted-V26"]
    p26w = full_anchor_profile(v26["n"], 26)
    p27 = full_anchor_profile(v26["n"], 27)
    p28 = full_anchor_profile(v26["n"], 28)
    require(
        p26w["post_tape"] == [[57, 11, 31], [69, 11, 31]],
        "V=26 witness failed",
    )
    require(p27["post_tape"] == [], "V=26 seed unexpectedly passes V=27")
    require(p28["post_tape"] == [], "V=26 seed unexpectedly passes V=28")
    for profile in (p27, p28):
        require(
            profile["first_noncompliant_pd"] == [0, 12, 27],
            "V=26 seed's V=27/28 blocker mismatch",
        )
    # n26 alone carries the whole settled range: >= 2 post-tape compliant
    # pd anchors at every integer threshold 1 <= V <= 26.
    for threshold in range(1, 27):
        require(
            len(full_anchor_profile(v26["n"], threshold)["post_tape"]) >= 2,
            f"V=26 seed fails the all-thresholds sweep at V={threshold}",
        )

    v27 = by_name["new-rooted-V27"]
    p27w = full_anchor_profile(v27["n"], 27)
    p28w = full_anchor_profile(v27["n"], 28)
    require(
        p27w["leading_compliant_pd"]
        == [[54, 39, 28], [94, 10, 28], [105, 10, 28]],
        "V=27 full compliant prefix mismatch",
    )
    require(
        p27w["post_tape"] == [[94, 10, 28], [105, 10, 28]],
        "V=27 witness failed",
    )
    require(
        p27w["first_noncompliant_pd"] == [116, 10, 4],
        "V=27 terminator mismatch",
    )
    require(p28w["post_tape"] == [], "V=27 seed unexpectedly passes V=28")
    require(
        p28w["first_noncompliant_pd"] == v27["expected_V28_blocker"],
        "V=27 seed's V=28 blocker mismatch",
    )
    sweep = {
        threshold: len(full_anchor_profile(v27["n"], threshold)["post_tape"])
        for threshold in range(1, 31)
    }
    require(
        all((sweep[V] >= 2) == (V <= 27) for V in range(1, 31)),
        "V=27 all-threshold sweep mismatch",
    )
    require(
        sum(r >= 95 for r, _d, _q in p27w["leading_compliant_pd"]) == 1,
        "tape-boundary mutation did not leave exactly one target",
    )
    return {
        "settled_by_monotonicity": [1, 27],
        "first_unsettled_threshold": 28,
        "V24_seed": v24["n"],
        "V25_seed": v25["n"],
        "V26_seed": v26["n"],
        "V27_seed": v27["n"],
        "V25_seed_at_V26": {
            "post_tape_compliant_count": len(p26["post_tape"]),
            "blocking_pd_anchor": p26["first_noncompliant_pd"],
            "scope": "failure of this seed only; not nonexistence at V=26",
        },
        "V26_seed_at_V27": {
            "post_tape_compliant_count": len(p27["post_tape"]),
            "blocking_pd_anchor": p27["first_noncompliant_pd"],
            "scope": "failure of this seed only; not nonexistence at V=27",
        },
        "V27_seed_at_V28": {
            "post_tape_compliant_count": len(p28w["post_tape"]),
            "blocking_pd_anchor": p28w["first_noncompliant_pd"],
            "scope": "failure of this seed only; not nonexistence at V=28",
        },
        "V27_threshold_sweep_1_to_30": sweep,
    }


def check_v27_independent_legs(output_dir: Path) -> dict[str, Any]:
    """Run three structurally separate V=27 replays from the staged home."""
    n = 14_083_839_511_624_275_732_040_723_641
    util = HERE / "util"
    output_dir.mkdir(parents=True, exist_ok=True)
    jobs = [
        (
            "direct",
            [
                sys.executable,
                str(util / "direct_attained_replay.py"),
                "--n", str(n), "--V", "27", "--sweep-max", "30",
                "--output", str(output_dir / "v27_direct.json"),
            ],
            output_dir / "v27_direct.json",
        ),
        (
            "streaming",
            [
                sys.executable,
                str(util / "streaming_witness_replay.py"),
                "--n", str(n), "--V", "27", "--sweep-max", "30",
                "--output", str(output_dir / "v27_streaming.json"),
            ],
            output_dir / "v27_streaming.json",
        ),
        (
            "run_sequence",
            [
                sys.executable,
                str(util / "rs_verify_v27.py"),
                "--cases", "v27",
                "--output", str(output_dir / "v27_run_sequence.json"),
            ],
            output_dir / "v27_run_sequence.json",
        ),
    ]
    reports: dict[str, Any] = {}
    printed_pass: dict[str, bool] = {}
    for name, command, destination in jobs:
        proc = subprocess.run(command, text=True, capture_output=True)
        require(proc.returncode == 0, f"{name} verifier failed: {proc.stderr}")
        require(destination.exists(), f"{name} verifier wrote no report")
        reports[name] = json.loads(destination.read_text())
        printed_pass[name] = (
            "PASS" in proc.stdout or "RESULT: ALL OK" in proc.stdout
        )
        require(printed_pass[name], f"{name} printed no success verdict")
    direct = reports["direct"]
    streaming = reports["streaming"]
    run_sequence = reports["run_sequence"]
    require(direct["status"] == streaming["status"] == "PASS", "replay status")
    require(run_sequence["all_ok"] is True, "run-sequence verifier status")
    expected_prefix = [[54, 39, 28], [94, 10, 28], [105, 10, 28]]
    expected_post = [[94, 10, 28], [105, 10, 28]]
    require(
        [[r["r"], r["d"], r["Q"]] for r in direct["compliant_pd_prefix"]]
        == expected_prefix,
        "direct independent prefix",
    )
    require(
        [[r["r"], r["d"], r["Q"]] for r in streaming["compliant_pd_prefix"]]
        == expected_prefix,
        "streaming independent prefix",
    )
    require(
        [[r["r"], r["d"], r["Q"]] for r in direct["post_tape"]]
        == expected_post,
        "direct independent post-tape rows",
    )
    require(
        direct["sweep_post_tape_k"] == streaming["sweep_post_tape_k"],
        "independent threshold sweeps disagree",
    )
    return {
        "status": "PASS",
        "reports": {name: path.name for name, _cmd, path in jobs},
        "printed_pass": printed_pass,
    }


def check_auxiliary_instruments(
    output_dir: Path, witness_report: Path
) -> dict[str, Any]:
    """Run the D4 repair, pinned beam-ledger audit, and exact calibration."""
    util = HERE / "util"
    assets = HERE / "assets" / "beam_records"
    beams = sorted(assets.glob("beam_*.json"))
    require(len(beams) == 28, "expected 28 pinned beam records")
    manifest = json.loads((assets / "MANIFEST.json").read_text())
    require(
        manifest["schema"] == "pinned-heuristic-beam-assets-v1",
        "bad beam asset manifest schema",
    )
    manifest_rows = {row["file"]: row for row in manifest["files"]}
    require(set(manifest_rows) == {path.name for path in beams}, "beam manifest set")
    for path in beams:
        payload = path.read_bytes()
        row = manifest_rows[path.name]
        require(len(payload) == row["bytes"], f"{path.name}: byte count")
        require(
            hashlib.sha256(payload).hexdigest() == row["sha256"],
            f"{path.name}: checksum",
        )
    jobs = [
        (
            "d4_repaired_floor",
            [
                sys.executable,
                str(util / "test_repaired_floor.py"),
                *sum((["--beam-output", str(path)] for path in beams), []),
                "--output", str(output_dir / "d4_repaired_floor.json"),
            ],
            output_dir / "d4_repaired_floor.json",
        ),
        (
            "v28_boundary",
            [
                sys.executable,
                str(util / "compile_v28_boundary.py"),
                "--witness-report", str(witness_report),
                "--beam-dir", str(assets),
                "--output", str(output_dir / "v28_boundary.json"),
            ],
            output_dir / "v28_boundary.json",
        ),
        (
            "free_zone_calibration",
            [
                sys.executable,
                str(util / "free_zone_calibration.py"),
                "--output", str(output_dir / "free_zone_calibration.json"),
            ],
            output_dir / "free_zone_calibration.json",
        ),
    ]
    reports: dict[str, Any] = {}
    for name, command, destination in jobs:
        proc = subprocess.run(command, text=True, capture_output=True)
        require(proc.returncode == 0, f"{name} failed: {proc.stderr}")
        require("PASS" in proc.stdout, f"{name} printed no PASS verdict")
        require(destination.exists(), f"{name} wrote no report")
        reports[name] = json.loads(destination.read_text())
        require(reports[name]["status"] == "PASS", f"{name} report status")
    return {
        "status": "PASS",
        "beam_asset_count": len(beams),
        "beam_asset_manifest": "MANIFEST.json",
        "d4_fixture": reports["d4_repaired_floor"]["fixture"],
        "d4_audited_beam_count": len(
            reports["d4_repaired_floor"]["audited_beam_outputs"]
        ),
        "v28_boundary": {
            "first_unsettled_threshold": reports["v28_boundary"][
                "first_unsettled_threshold"
            ],
            "completed_heuristic_envelopes": len(
                reports["v28_boundary"]["completed_heuristic_envelopes"]
            ),
            "fixed_checkpoints": len(
                reports["v28_boundary"]["fixed_checkpoints"]
            ),
        },
        "calibration_cases": [
            row["name"] for row in reports["free_zone_calibration"]["cases"]
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificates",
        type=Path,
        default=HERE / "certificates.json",
        help="certificate input (default: evidence/certificates.json)",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=HERE / "output" / "last_run.json",
        help="JSON report destination",
    )
    args = parser.parse_args()

    payload = json.loads(args.certificates.read_text())
    require(payload["schema"] == "rooted-growth-certificate-v2", "bad schema")
    checked = [check_certificate(cert) for cert in payload["certificates"]]
    independent = check_v27_independent_legs(args.report.parent)
    auxiliary = check_auxiliary_instruments(
        args.report.parent, args.report.parent / "v27_direct.json"
    )
    report = {
        "arithmetic": "exact Python integers",
        "certificates": checked,
        "frontier": check_frontier(payload),
        "exit_register_obstruction": check_exit_register_obstruction(),
        "ternary_digit_loss": check_ternary_digit_loss(),
        "saturation_obstruction": check_saturation_obstruction(),
        "v27_independent_legs": independent,
        "auxiliary_instruments": auxiliary,
        "status": "PASS",
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS "
        f"certificates={len(checked)} "
        f"digit_loss_cases={report['ternary_digit_loss']['case_count']} "
        f"report={args.report}"
    )


if __name__ == "__main__":
    main()
