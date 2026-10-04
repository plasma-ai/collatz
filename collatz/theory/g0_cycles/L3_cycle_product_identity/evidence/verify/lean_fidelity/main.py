# evidence: historical 2026-09-14
# Not rerun since the identity sweep: this driver bound its subject through
# git at the revision of 2026-09-14, whose records now name that state by
# date and carry no digests of repository files; a rewrite that reads the
# retained copies precedes any rerun (see _index.md).
"""Bind the retained L3 fidelity subject and rerun its unchanged keepers.

This is an integrator-written evidence driver, not a new fidelity examination.
It runs no repository build or claim axiom audit. See _index.md for coverage.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

GIT_TIMEOUT_SECONDS = 180


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def repository_root(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit.resolve()
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").is_file() and (
            parent / "lean/Manifest.json"
        ).is_file():
            return parent
    raise ValueError("Cannot locate repository; supply --repo-root")


def committed_bytes(root: Path, revision: str, path: str) -> bytes:
    git = shutil.which("git")
    require(git is not None, "git is required to read the bound revision")
    result = subprocess.run(
        [git, "-C", str(root), "show", f"{revision}:{path}"],
        check=False,
        capture_output=True,
        # Hang guard on the git helper, not on the mathematics.
        timeout=GIT_TIMEOUT_SECONDS,
    )
    require(result.returncode == 0, f"Cannot read {path} at {revision}")
    return result.stdout


def check_unchanged_since(root: Path, revision: str, path: str) -> bytes:
    data = (root / path).read_bytes()
    require(
        data == committed_bytes(root, revision, path),
        f"Differs from revision {revision}: {path}",
    )
    return data


def statement_field(data: bytes) -> bytes:
    lines = data.splitlines(keepends=True)
    require(lines and lines[0] == b"---\n", "Missing YAML frontmatter")
    end = next(
        (i for i, line in enumerate(lines[1:], 1) if line == b"---\n"),
        None,
    )
    require(end is not None, "Unclosed YAML frontmatter")
    front = lines[1:end]
    starts = [i for i, line in enumerate(front) if line == b"statement: |\n"]
    require(len(starts) == 1, "Expected one literal statement field")
    start = starts[0]
    stop = start + 1
    while stop < len(front) and front[stop].startswith(b"  "):
        stop += 1
    return b"".join(front[start:stop])


def declaration_body(data: bytes, name: str) -> bytes:
    pattern = rb"(?m)^(?:def|abbrev) " + re.escape(name.encode()) + rb"(?=\s|:)"
    starts = list(re.finditer(pattern, data))
    require(len(starts) == 1, f"Expected one bare declaration named {name}")
    start = starts[0].start()
    end = data.find(b"\n\n", start)
    require(end >= 0, f"Missing blank-line declaration boundary for {name}")
    return data[start : end + 1]


def check_current_subject(root: Path, home: Path, bindings: dict) -> None:
    assets = home / "assets"
    subject = assets / "examiner/keeper/subject"
    origin = json.loads((subject / "SUBJECT_ORIGIN.json").read_bytes())
    revision = bindings["source_origin_revision"]
    require(origin["revision"] == revision, "Subject origin revision differs")
    source_bytes = {
        path: check_unchanged_since(root, revision, path)
        for path in bindings["defining_source_files"]
    }
    # Whole-file comparison also guards namespace, import, and surrounding drift.
    for declaration in origin["formal_declarations"]:
        body = declaration_body(
            source_bytes[declaration["source_path"]], declaration["name"]
        )
        require(
            len(body) == declaration["bytes"],
            f"Declaration differs: {declaration['name']}",
        )
    prose = origin["prose_source"]
    field = statement_field((root / prose["path"]).read_bytes())
    require(
        field == (subject / "PROSE_STATEMENT.yaml").read_bytes()
        and field == statement_field(committed_bytes(root, revision, prose["path"])),
        "The current L3 statement field differs from the examined subject",
    )
    for path in bindings["lean_environment_files"]:
        check_unchanged_since(root, revision, path)
    current = json.loads((root / "lean/Manifest.json").read_bytes())
    rows = [row for row in current["claims"] if row.get("id") == "L3"]
    frozen = json.loads(
        (assets / "grading_inputs/KERNEL_SURFACE.json").read_bytes()
    )["row"]
    require(rows == [frozen], "The recorded L3 kernel-surface row differs")
    # Matching a generated row is an identity check, not a fresh kernel audit.


def check_graded_original(assets: Path) -> None:
    """Compare the two preserved sealed reports with the digests the grade names."""
    grade = json.loads((assets / "grader/GRADING.json").read_bytes())
    for name, retained in (
        ("REPORT.md", "examiner/REPORT_ORIGINAL.md"),
        ("REPORT.json", "examiner/REPORT.json"),
    ):
        digest = hashlib.sha256((assets / retained).read_bytes()).hexdigest()
        require(
            digest == grade["report_graded"][f"{name}_sha256"],
            f"The grade identifies a different sealed {name}",
        )


def stage_keeper(assets: Path, destination: Path) -> Path:
    """Restore original keeper filenames in an owned temporary tree."""
    filing = json.loads((assets / "FILING.json").read_bytes())
    retention = json.loads((assets / "examiner/RETENTION.json").read_bytes())
    expected_names = {
        name.removeprefix("keeper/")
        for name in retention["originals"]
        if name.startswith("keeper/")
    }
    require(
        set(filing["keeper_files"]) == expected_names,
        "Keeper filing map does not cover the ten original keeper files",
    )
    keeper = destination / "keeper"
    for name, record in filing["keeper_files"].items():
        relative = Path(name)
        require(
            not relative.is_absolute() and ".." not in relative.parts,
            "Keeper filing name escapes the reconstructed tree",
        )
        target = keeper / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((assets / record["filed_path"]).read_bytes())
    return keeper


def run_existing(argv: list[str], cwd: Path) -> None:
    result = subprocess.run(argv, cwd=cwd, check=False)
    require(result.returncode == 0, f"Existing keeper command failed: {argv}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        help="Repository whose source and recorded kernel surface are bound",
    )
    parser.add_argument(
        "--inputs",
        type=Path,
        help="Optional witness file passed to the unchanged Python keeper",
    )
    args = parser.parse_args()
    home = Path(__file__).resolve().parent
    try:
        bindings = json.loads((home / "assets/BINDINGS.json").read_bytes())
        root = repository_root(args.repo_root)
        check_current_subject(root, home, bindings)
        check_graded_original(home / "assets")
        print(
            "PASS: current prose, eleven declarations, defining files and "
            "environment files match the examined origin revision; the "
            "recorded L3 row matches; the preserved sealed reports carry the "
            "digests the grade names",
            flush=True,
        )
        with TemporaryDirectory(prefix="collatz-l3-fidelity-") as temporary:
            keeper = stage_keeper(home / "assets", Path(temporary))
            python_argv = [sys.executable, str(keeper / "check.py")]
            if args.inputs is not None:
                python_argv += ["--inputs", str(args.inputs.resolve())]
            run_existing(python_argv, root)
            lake = shutil.which("lake")
            require(lake is not None, "lake is required for the two Lean keeper checks")
            for source in (
                keeper / "subject/FORMAL_SURFACE.lean",
                keeper / "FidelityChecks.lean",
            ):
                run_existing([lake, "env", "lean", str(source)], root / "lean")
        print(
            "PASS: unchanged Python keeper and both standalone Lean checks. "
            "This does not run the repository build or claim axiom audit.",
            flush=True,
        )
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
