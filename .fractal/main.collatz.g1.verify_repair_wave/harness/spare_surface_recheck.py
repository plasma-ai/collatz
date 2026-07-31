#!/usr/bin/env python3
"""Ordered s1 surface rechecks for repaired L578, L579, and L580."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


def run(
    argv: list[str], cwd: Path | None, timeout: int
) -> tuple[int, str]:
    completed = subprocess.run(
        argv,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )
    return completed.returncode, completed.stdout


def json_prefix(output: str) -> dict[str, Any]:
    start = output.find("{")
    if start < 0:
        raise AssertionError("no JSON object found in stdout")
    value, _end = json.JSONDecoder().raw_decode(output[start:])
    if not isinstance(value, dict):
        raise AssertionError("expected JSON object at stdout start")
    return value


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise AssertionError(("mutation target count", path, text.count(old)))
    path.write_text(text.replace(old, new))


def l578(pin: Path, timeout: int, scratch: Path) -> dict[str, Any]:
    evidence = pin / "math/g1_tower/L578_clearance_financing_cap/evidence"
    source = (evidence / "main.py").read_text()
    start = source.index("# (21) the mantissa/record-margin pinch")
    end = source.index("\n\n", source.index("report[\"eq21_pinch\"]", start))
    block = source[start:end]
    if "or True" in block:
        raise AssertionError("L578 eq21 decorative bypass remains")
    required = (
        "2 ** ((5 * d - (S_n - S_n1)) + 5 * tau) * 6 ** (3 * O)\n"
        "                    <= 8 * xs[e] ** 3 * 19 ** (3 * O)"
    )
    if required not in block:
        raise AssertionError("L578 repaired eq21 predicate not found")

    code, output = run([sys.executable, str(evidence / "main.py")], None, timeout)
    parsed = json_prefix(output)
    eq21 = parsed["S2_route_and_targets"]["eq21_pinch"]
    if code != 0 or eq21 is not True or "ALL INDEPENDENT CHECKS PASS" not in output:
        raise AssertionError(("L578 original run", code, eq21))

    with tempfile.TemporaryDirectory(prefix="l578_eq21_") as raw:
        copy = Path(raw) / "evidence"
        shutil.copytree(evidence, copy)
        replace_once(
            copy / "main.py",
            "<= 8 * xs[e] ** 3 * 19 ** (3 * O)",
            "> 8 * xs[e] ** 3 * 19 ** (3 * O)",
        )
        mutation_code, mutation_output = run(
            [sys.executable, str(copy / "main.py")], None, timeout
        )
    if not (
        mutation_code != 0
        and "S2_route_and_targets.eq21_pinch" in mutation_output
        and "FAILED CHECKS:" in mutation_output
    ):
        raise AssertionError(("L578 eq21 mutation not exit-determining", mutation_code))

    keeper_json = scratch / "L578_keeper.json"
    keeper_code, keeper_output = run(
        [
            sys.executable,
            str(evidence / "verify/main.py"),
            "--seed-limit",
            "3000",
            "--hop-cap",
            "20000",
            "--output",
            str(keeper_json),
        ],
        None,
        timeout,
    )
    if not (
        keeper_code == 0
        and keeper_output.count("seed=") >= 12
        and "PASS all L578 finite identity" in keeper_output
    ):
        raise AssertionError(("L578 keeper", keeper_code))
    return {
        "author_exit": code,
        "eq21_true": eq21,
        "eq21_block_has_or_true": False,
        "eq21_reversed_comparison_exit": mutation_code,
        "eq21_reversed_comparison_named_failure": True,
        "keeper_exit": keeper_code,
        "keeper_skeleton_lines": keeper_output.count("seed="),
        "author_counts": {
            key: parsed["S2_route_and_targets"][key]
            for key in ("orbits", "times", "anchors", "A1_windows",
                        "A2_windows", "A3_windows")
        },
    }


def l579(pin: Path, timeout: int, scratch: Path) -> dict[str, Any]:
    evidence = pin / "math/g1_tower/L579_bounded_recycling_exclusion/evidence"
    author_json = scratch / "L579_author.json"
    code, output = run(
        [sys.executable, str(evidence / "main.py"), str(author_json)],
        None,
        timeout,
    )
    parsed = json_prefix(output)
    n3 = parsed["checks"]["S7_N3_mutation_carry_plus_one_fires"]
    n3_map = parsed["mutations_fire"]["N3_carry_plus_one"]
    witness = parsed["notes"]["N3_mutation_witness"]
    if not (
        code == 0
        and n3 is True
        and n3_map is True
        and witness["seed"] == 23
        and witness["gcd"] == 3
        and witness["carry_plus_one"] == 17
        and "ALL CHECKS PASS" in output
    ):
        raise AssertionError(("L579 repaired N3", code, n3, n3_map, witness))

    with tempfile.TemporaryDirectory(prefix="l579_n3_") as raw:
        copy = Path(raw) / "evidence"
        shutil.copytree(evidence, copy)
        replace_once(
            copy / "main.py",
            "if (2 ** g + 1) % sgcd != 0:",
            "if (2 ** g - 1) % sgcd != 0:",
        )
        mutation_code, mutation_output = run(
            [sys.executable, str(copy / "main.py")], None, timeout
        )
    if not (
        mutation_code != 0
        and "FAIL S7_N3_mutation_carry_plus_one_fires" in mutation_output
        and "FAILURES:" in mutation_output
    ):
        raise AssertionError(("L579 N3 mutation not exit-determining", mutation_code))

    # The card promises byte identity under this exact documented output path.
    documented = Path("/tmp/L579_verify_results.json")
    keeper_code, keeper_output = run(
        [
            sys.executable,
            str(evidence / "verify/main.py"),
            "--seed-limit",
            "1500",
            "--hop-cap",
            "20000",
            "--a-max",
            "60",
            "--b-max",
            "60",
            "--odd-max",
            "15",
            "--carry-max",
            "15",
            "--threshold-search-cap",
            "1000",
            "--output",
            str(documented),
        ],
        None,
        timeout,
    )
    committed = (evidence / "verify/results.json").read_bytes()
    fresh = documented.read_bytes()
    (scratch / "L579_keeper_documented.json").write_bytes(fresh)
    byte_match = fresh == committed
    if not (
        keeper_code == 0
        and byte_match
        and keeper_output.count("\n  seed=") == 12
        and "PASS all L579 finite arithmetic" in keeper_output
    ):
        raise AssertionError(("L579 keeper/path", keeper_code, byte_match))
    return {
        "author_exit": code,
        "N3_check_true": n3,
        "N3_mutation_map_true": n3_map,
        "N3_witness": witness,
        "N3_real_carry_divisible": ((1 << witness["g"]) - 1) % witness["gcd"] == 0,
        "N3_plus_carry_not_divisible": witness["carry_plus_one"] % witness["gcd"] != 0,
        "N3_disabled_control_exit": mutation_code,
        "N3_disabled_control_named_failure": True,
        "keeper_exit": keeper_code,
        "keeper_documented_byte_match": byte_match,
        "keeper_skeleton_lines": keeper_output.count("\n  seed="),
    }


def l580(pin: Path, timeout: int, scratch: Path) -> dict[str, Any]:
    root = pin / "math/g1_tower/L580_bounded_bank_sunit_exclusion"
    evidence = root / "evidence"
    card = (root / "_index.md").read_text()
    flat = " ".join(card.split())
    old_notes = (
        "arrives with the next scout merge",
        "claim its fifth row",
        "docket's fifth row",
    )
    present_old = [phrase for phrase in old_notes if phrase in flat]
    repaired = (
        "no frozen copy carried; the import is cited by locator only" in flat
        and "claim its fourth row" in flat
        and (root / "leads/evertse_primary_pass/_index.md").is_file()
    )
    if present_old or not repaired:
        raise AssertionError(("L580 card-note repair", present_old, repaired))

    author_json = scratch / "L580_author.json"
    code, output = run(
        [sys.executable, str(evidence / "main.py"), str(author_json)],
        None,
        timeout,
    )
    byte_match = author_json.read_bytes() == (evidence / "results.json").read_bytes()
    pass_lines = output.count("PASS  ")
    if not (
        code == 0
        and byte_match
        and pass_lines == 11
        and '"cases": 2069' in output
        and '"hops": 334324' in output
        and '"bridge_windows": 1650930' in output
    ):
        raise AssertionError(("L580 author evidence", code, byte_match, pass_lines))
    return {
        "author_exit": code,
        "author_byte_match": byte_match,
        "pass_lines": pass_lines,
        "old_note_phrases_present": present_old,
        "source_note_says_locator_only": True,
        "primary_pass_lead_present": True,
        "docket_note_says_fourth_row": True,
        "work": {
            "cases": 2069,
            "hops": 334324,
            "bridge_windows": 1650930,
            "saturation_members": 513,
        },
        "note_failing_inputs": list(old_notes),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin-root", type=Path, required=True)
    parser.add_argument("--subprocess-timeout", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 30 <= args.subprocess_timeout <= 600:
        parser.error("--subprocess-timeout must lie in [30,600]")
    return args


def main() -> int:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="spare_surface_") as raw:
        scratch = Path(raw)
        result = {
            "arithmetic": "author and keeper checks use integers/Fraction only",
            "L578": l578(args.pin_root, args.subprocess_timeout, scratch),
            "L579": l579(args.pin_root, args.subprocess_timeout, scratch),
            "L580": l580(args.pin_root, args.subprocess_timeout, scratch),
            "all_pass": True,
        }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("L578 SPARE PASS repaired eq21 is real and exit-determining")
    print("L579 SPARE PASS repaired N3 and documented results path reproduce")
    print("L580 SPARE PASS two card notes and author evidence reproduce")
    print(f"json={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
