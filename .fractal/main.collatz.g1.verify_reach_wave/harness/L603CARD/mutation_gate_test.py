#!/usr/bin/env python3
"""Mutation tests for both frozen L603 evidence entry points."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Case:
    name: str
    mutations: tuple[tuple[str, str, str], ...]
    command: tuple[str, ...]
    needles: tuple[str, ...]


def mutate_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{path}: expected one mutation site, found {count}")
    path.write_text(text.replace(old, new, 1))


def portable(text: str) -> str:
    root = str(Path.cwd().resolve()) + "/"
    return text.replace(root, "<WORKTREE>/")


def run_case(case: Case, source: Path, scratch: Path, out: Path) -> bool:
    root = scratch / case.name
    if root.exists():
        shutil.rmtree(root)
    shutil.copytree(source, root)
    for target, old, new in case.mutations:
        mutate_once(root / target, old, new)
    output_path = root / "mutated_output.txt"
    command = [
        sys.executable,
        str(root / case.command[0]),
        *(
            str(output_path) if argument == "{output}" else argument
            for argument in case.command[1:]
        ),
    ]
    process = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    generated = output_path.read_text() if output_path.exists() else ""
    combined = process.stdout + generated
    transcript = portable(
        f"case={case.name}\n"
        f"command={' '.join(command)}\n"
        f"returncode={process.returncode}\n"
        "--- stdout+stderr ---\n"
        f"{process.stdout}"
        "--- generated output ---\n"
        f"{generated}"
    )
    (out / f"mutation_{case.name}.txt").write_text(transcript)
    passed = process.returncode != 0 and all(item in combined for item in case.needles)
    print(
        f"{case.name}: rc={process.returncode}; expected=RED; "
        f"required_text={all(item in combined for item in case.needles)}; "
        f"expectation_met={passed}"
    )
    return passed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)

    small_box = (
        "[\"--kmax\", \"3\", \"--slope\", \"3\", \"--intercept\", \"3\"]",
        "[\"--kmax\", \"1\", \"--slope\", \"1\", \"--intercept\", \"1\"]",
    )
    counter_mutation = (
        "no_cancellation_proof.py",
        "    lines = [\n",
        "    vanished += 1  # verifier mutation of a computed counter\n    lines = [\n",
    )
    cases = (
        Case(
            "driver_counter",
            (counter_mutation,),
            (
                "no_cancellation_proof.py",
                "--kmax",
                "1",
                "--slope",
                "1",
                "--intercept",
                "1",
                "--output",
                "{output}",
            ),
            ("vanishing aggregated orbits: 1", "CHECKS=VIOLATIONS PRESENT"),
        ),
        Case(
            "main_rejects_child_counter",
            (counter_mutation, ("main.py", *small_box)),
            ("main.py",),
            ("FAIL: no_cancellation_proof.py exited 1",),
        ),
        Case(
            "main_computed_closing",
            (
                ("main.py", *small_box),
                (
                    "main.py",
                    '        last = dest.read_text().rstrip("\\n").splitlines()[-1]\n',
                    '        last = dest.read_text().rstrip("\\n").splitlines()[-1] + " [MUTATED]"\n',
                ),
            ),
            ("main.py",),
            ("closing line", "[MUTATED]"),
        ),
    )
    results = [run_case(case, args.source, args.scratch, args.out) for case in cases]
    passed = all(results)
    summary = "MUTATION_GATES_ALL_RED=" + str(passed)
    print(summary)
    (args.out / "mutation_summary.txt").write_text(
        "\n".join(f"{case.name}={result}" for case, result in zip(cases, results))
        + "\n"
        + summary
        + "\n"
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
