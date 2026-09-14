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

BINDINGS_SHA256 = "ec217dcf3d8b88ded0dfdd270990d1d2faa0b37053404c8ce0b87ec459043710"
SUBPROCESS_TIMEOUT_SECONDS = 180


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def identity(data: bytes) -> dict[str, object]:
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def check_identity(path: Path, expected: dict[str, object]) -> bytes:
    data = path.read_bytes()
    require(identity(data) == expected, f"Identity mismatch: {path}")
    return data


def repository_root(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit.resolve()
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").is_file() and (
            parent / "lean/Manifest.json"
        ).is_file():
            return parent
    raise ValueError("Cannot locate repository; supply --repo-root")


def checked_bundle(home: Path) -> dict:
    assets = home / "assets"
    raw = (assets / "BINDINGS.json").read_bytes()
    require(
        hashlib.sha256(raw).hexdigest() == BINDINGS_SHA256,
        "The binding inventory differs from the retained edition",
    )
    bindings = json.loads(raw)
    expected = bindings["retained_assets"]
    observed = {
        str(path.relative_to(assets))
        for path in assets.rglob("*")
        if path.is_file() and path != assets / "BINDINGS.json"
    }
    require(observed == set(expected), "Retained asset file set differs")
    for relative, record in expected.items():
        check_identity(assets / relative, record)
    check_graded_original(assets)
    return bindings


def original_command_text(change: dict, retention: dict) -> str:
    """Render historical provenance for hashing only; never execute this text."""
    rendered = []
    for argv in change["original_commands"]:
        words = []
        for argument in argv:
            if isinstance(argument, str):
                words.append(argument)
                continue
            require(argument["kind"] == "role_output_artifact", "Unknown command role")
            layout = retention["historical_role_layouts"][argument["role"]]
            components = [
                layout["workspace_namespace"],
                layout["role_identity"],
                layout["scratch_collection"],
                layout["output_bundle"],
                layout["output_directory"],
                argument["artifact"],
            ]
            words.append("../" * argument["parent_levels"] + "/".join(components))
        rendered.append(" ".join(words))
    text = "\n".join(rendered)
    require(
        identity(text.encode()) == change["original_command_text_identity"],
        "Historical command descriptor does not reconstruct its recorded identity",
    )
    return text


def check_graded_original(assets: Path) -> None:
    retention = json.loads((assets / "examiner/RETENTION.json").read_bytes())
    text = (assets / "examiner/REPORT.md").read_text(encoding="utf-8")
    for change in reversed(retention["transformations"]):
        if "old" in change or "original_commands" in change:
            require(
                text.count(change["new"]) == 1,
                "Ambiguous inverse report edition change",
            )
            old_text = (
                original_command_text(change, retention)
                if "original_commands" in change
                else change["old"]
            )
            text = text.replace(change["new"], old_text)
        else:
            require(
                text.count(change["added"]) == 1,
                "Ambiguous inverse report filing notice",
            )
            text = text.replace(change["added"], "", 1)
    original = identity(text.encode())
    require(
        original == retention["originals"]["REPORT.md"],
        "Portable report does not reconstruct the sealed original",
    )
    grade = json.loads((assets / "grader/GRADING.json").read_bytes())
    require(
        grade["report_graded"]["REPORT.md_sha256"] == original["sha256"]
        and grade["report_graded"]["REPORT.json_sha256"]
        == retention["originals"]["REPORT.json"]["sha256"],
        "The grade identifies a different original examination",
    )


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
    origin = json.loads(
        (assets / "examiner/keeper/subject/SUBJECT_ORIGIN.json").read_bytes()
    )
    source_bytes = {
        path: check_identity(root / path, expected)
        for path, expected in bindings["defining_source_files"].items()
    }
    # Whole-file identities also guard namespace, import, and surrounding drift.
    for declaration in origin["formal_declarations"]:
        body = declaration_body(
            source_bytes[declaration["source_path"]], declaration["name"]
        )
        require(
            identity(body)
            == {
                "bytes": declaration["bytes"],
                "sha256": declaration["declaration_sha256"],
            },
            f"Declaration differs: {declaration['name']}",
        )
    prose = origin["prose_source"]
    field = statement_field((root / prose["path"]).read_bytes())
    require(
        identity(field) == {"bytes": prose["bytes"], "sha256": prose["sha256"]},
        "The current L3 statement field differs from the examined subject",
    )
    for relative, expected in bindings["lean_environment_files"].items():
        check_identity(root / relative, expected)
    current = json.loads((root / "lean/Manifest.json").read_bytes())
    rows = [row for row in current["claims"] if row.get("id") == "L3"]
    frozen = json.loads(
        (assets / "grading_inputs/KERNEL_SURFACE.json").read_bytes()
    )["row"]
    require(rows == [frozen], "The recorded L3 kernel-surface row differs")
    # Matching a generated row is an identity check, not a fresh kernel audit.


def stage_keeper(assets: Path, destination: Path) -> Path:
    """Restore original keeper filenames and bytes in an owned temporary tree."""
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
        expected = retention["originals"]["keeper/" + name]
        require(record["original_identity"] == expected, "Keeper identity map differs")
        data = check_identity(assets / record["filed_path"], expected)
        target = keeper / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        check_identity(target, expected)
    return keeper


def run_existing(argv: list[str], cwd: Path) -> None:
    result = subprocess.run(
        argv, cwd=cwd, check=False, timeout=SUBPROCESS_TIMEOUT_SECONDS
    )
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
        bindings = checked_bundle(home)
        root = repository_root(args.repo_root)
        check_current_subject(root, home, bindings)
        print(
            "PASS: retained assets, current prose, eleven declarations, "
            "defining files, environment pins and recorded L3 row match",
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
