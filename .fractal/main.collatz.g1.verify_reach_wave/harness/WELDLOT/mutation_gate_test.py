#!/usr/bin/env python3
"""Mutation battery for every verdict-bearing WELDLOT fast checker."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise AssertionError(f"expected one mutation site in {path}: {old!r}")
    path.write_text(text.replace(old, new))


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, text=True, capture_output=True, check=False)


def require_red(name: str, proc: subprocess.CompletedProcess[str]) -> None:
    print(f"{name}: exit={proc.returncode}")
    if proc.returncode == 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise AssertionError(f"mutation stayed green: {name}")


def require_green(name: str, proc: subprocess.CompletedProcess[str]) -> None:
    print(f"{name}: exit={proc.returncode}")
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise AssertionError(f"unmodified checker went red: {name}")


def fresh(source: Path, work: Path, name: str) -> Path:
    target = work / name
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
    return target


def mutate_weld(weld_evidence: Path, work: Path) -> None:
    base = fresh(weld_evidence, work, "weld_base")
    require_green("weld/main unmodified", run([sys.executable, "main.py"], base))
    mutations = [
        (
            "witness_digit",
            "(173_715_739, 14, [(28, 8, 25)",
            "(173_715_737, 14, [(28, 8, 25)",
        ),
        ("declared_depth", "(28, 8, 25)", "(28, 7, 25)"),
        (
            "crossing_zero_removed",
            "finite_certificate(173_715_739, 14, 73, 37)",
            "finite_certificate(173_715_739, 14, 72, 37)",
        ),
    ]
    for name, old, new in mutations:
        case = fresh(weld_evidence, work, f"weld_{name}")
        replace_once(case / "main.py", old, new)
        require_red(f"weld/main {name}", run([sys.executable, "main.py"], case))


def mutate_fpt(fpt: Path, work: Path) -> None:
    base = fresh(fpt, work, "fpt_base")
    baseline = run([sys.executable, "main.py"], base)
    require_green("weld/fpt unmodified", baseline)
    pass_count = sum(line.startswith("[PASS]") for line in baseline.stdout.splitlines())
    if pass_count != 55 or "53 checks" not in (base / "_index.md").read_text():
        raise AssertionError(f"unexpected fpt inventory state: printed={pass_count}")
    print("FINDING weld/fpt inventory: index=53 printed_PASS_lines=55")
    source = (base / "main.py").read_text()
    if "if seen == 2:\n                return minQ - 1, i + 1" not in source:
        raise AssertionError("prefix-length early-return site moved")
    if "all(p == 2 for _, _, p in fpt_witness)" not in source:
        raise AssertionError("prefix-length tautology site moved")
    print("FINDING weld/fpt prefix-length leg returns at the second post-tape anchor and cannot inspect a third")

    # Widen only the author's own declared census domain far enough to include
    # the exact false input n=775835.  The claimed length-two line remains
    # green because max_threshold returns at the second post-tape anchor.
    blind = fresh(fpt, work, "fpt_false_input_blindness")
    replace_once(blind / "main.py", "LIMIT = 300_000", "LIMIT = 800_000")
    blind_run = run([sys.executable, "main.py"], blind)
    require_green("weld/fpt false input 775835 admitted but prefix leg", blind_run)
    if "775835" not in blind_run.stdout:
        raise AssertionError("widened author census did not print the target false input")
    if "[PASS] every FPT witness has compliant prefix of length exactly 2" not in blind_run.stdout:
        raise AssertionError("widened author prefix line did not remain green")
    print("BANNED_MOVE weld/fpt stays green after its domain includes false seed 775835")
    mutations = [
        (
            "census_count",
            'len(fpt) >= 4,',
            'len(fpt) >= 6,',
        ),
        (
            "least_witness",
            '(1, 795), (2, 889)',
            '(1, 797), (2, 889)',
        ),
        (
            "fact_A",
            'fp["clock"] != earliest:',
            'fp["clock"] != earliest + 1:',
        ),
        (
            "fact_B",
            'dstar >= floor_d,',
            'dstar >= floor_d + 100,',
        ),
    ]
    for name, old, new in mutations:
        case = fresh(fpt, work, f"fpt_{name}")
        replace_once(case / "main.py", old, new)
        require_red(f"weld/fpt {name}", run([sys.executable, "main.py"], case))


def mutate_rooted(rooted_evidence: Path, work: Path) -> None:
    base = fresh(rooted_evidence, work, "rooted_base")
    require_green("rooted/main unmodified", run([sys.executable, "main.py"], base))
    payload = json.loads((rooted_evidence / "certificates.json").read_text())
    cert_index = next(i for i, c in enumerate(payload["certificates"]) if c["name"] == "new-rooted-V25")

    def json_case(name: str, change) -> None:
        case = fresh(rooted_evidence, work, f"rooted_{name}")
        data = json.loads((case / "certificates.json").read_text())
        change(data["certificates"][cert_index])
        mutant = case / f"certificates_{name}.json"
        mutant.write_text(json.dumps(data, indent=2) + "\n")
        mutant = mutant.resolve()
        report = (case / "report.json").resolve()
        require_red(
            f"rooted/main {name}",
            run([sys.executable, "main.py", "--certificates", str(mutant), "--report", str(report)], case),
        )

    json_case("anchor_clock", lambda c: c["expected_post_tape"][0].__setitem__(0, c["expected_post_tape"][0][0] + 1))
    json_case("clearance", lambda c: c["expected_post_tape"][0].__setitem__(2, c["expected_post_tape"][0][2] + 1))
    json_case("tape_inequality", lambda c: c.__setitem__("n", 1 << c["rooted_path"]["reverse_depth"]))


def mutate_freeze(rooted_evidence: Path, work: Path) -> None:
    base = fresh(rooted_evidence, work, "freeze_base")
    require_green("rooted/freeze unmodified", run([sys.executable, "freeze.py"], base))
    mutations = [
        (
            "width_identity",
            'len(evens) != prev_even + passes:',
            'len(evens) != prev_even + passes + 1:',
        ),
        ("freeze_hypothesis", "ABSORB_DEPTH = 68", "ABSORB_DEPTH = 67"),
        (
            "control_enforcement",
            'out.append({"control": "terminal D3(1) forced to 4", "rejected": fired})',
            'out.append({"control": "terminal D3(1) forced to 4", "rejected": False})',
        ),
    ]
    for name, old, new in mutations:
        case = fresh(rooted_evidence, work, f"freeze_{name}")
        replace_once(case / "freeze.py", old, new)
        require_red(f"rooted/freeze {name}", run([sys.executable, "freeze.py"], case))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("subject_root", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--accept-green-mutation", action="store_true")
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    weld = args.subject_root / "weld_deficit_certificate" / "evidence"
    rooted = args.subject_root / "rooted_growth_certificate" / "evidence"
    mutate_weld(weld, args.work)
    mutate_fpt(weld / "fpt", args.work)
    mutate_rooted(rooted, args.work)
    mutate_freeze(rooted, args.work)
    if args.accept_green_mutation:
        raise SystemExit("control fired: no false declaration may be accepted green")
    print("RESULT PASS: ordinary false declarations went red; false-input blindness reproduced")


if __name__ == "__main__":
    main()
