#!/usr/bin/env python3
"""Verify whether a commissioned frozen artifact exists at its pin.

The two central routes use different Git primitives: direct object lookup and
archive pathspec resolution.  A named path known to exist is the negative
control: an always-absent bug must fail loudly on that input.  Every command is
scoped to the target path or that exact control path.
"""

from __future__ import annotations

import argparse
import io
import json
import subprocess
import tarfile
from pathlib import Path


def run(repo: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", *args], cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
    )


def object_exists(repo: Path, pin: str, path: str) -> bool:
    return run(repo, "cat-file", "-e", f"{pin}:{path}").returncode == 0


def archive_contains(repo: Path, pin: str, path: str) -> tuple[bool, int, str]:
    proc = run(repo, "archive", "--format=tar", pin, "--", path)
    if proc.returncode != 0:
        return False, proc.returncode, proc.stderr.decode(errors="replace").strip()
    if not proc.stdout:
        return False, proc.returncode, "empty tar stream"
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        names = archive.getnames()
    present = any(name == path or name.startswith(path.rstrip("/") + "/") for name in names)
    return present, proc.returncode, f"members={len(names)}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--pin", required=True)
    parser.add_argument("--missing-path", required=True)
    parser.add_argument("--control-path", required=True)
    parser.add_argument("--json-output")
    args = parser.parse_args()

    missing_object = object_exists(args.repo_root, args.pin, args.missing_path)
    missing_archive, missing_archive_rc, missing_archive_detail = archive_contains(
        args.repo_root, args.pin, args.missing_path
    )

    control_object = object_exists(args.repo_root, args.pin, args.control_path)
    control_archive, control_archive_rc, control_archive_detail = archive_contains(
        args.repo_root, args.pin, args.control_path
    )

    checks = {
        "direct_object_lookup_reports_target_absent": not missing_object,
        "independent_archive_pathspec_reports_target_absent": not missing_archive,
        "present_neighbor_object_control": control_object,
        "present_neighbor_archive_control": control_archive,
    }
    result = {
        "subject_pin": args.pin,
        "missing_path": args.missing_path,
        "control_path": args.control_path,
        "arithmetic": "not applicable; exact Git object names and tar members only",
        "structural_disjointness": (
            "Git cat-file object lookup versus Git archive pathspec resolution and tar-member inspection"
        ),
        "archive_diagnostics": {
            "missing": {"returncode": missing_archive_rc, "detail": missing_archive_detail},
            "control": {"returncode": control_archive_rc, "detail": control_archive_detail},
        },
        "checks": checks,
        "negative_control_input": args.control_path,
        "negative_control_meaning": (
            "If either absence algorithm always returned absent, the pinned present control path would fail: "
            + args.control_path
        ),
        "orbit_boundary_family": (
            "not consumed: the commissioned page and evidence tree are absent, so this is an artifact-existence leg, not an orbit-touching leg"
        ),
    }
    for name, ok in checks.items():
        print(("PASS " if ok else "FAIL ") + name)
    print(json.dumps(result, sort_keys=True))
    failures = [name for name, ok in checks.items() if not ok]
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    if args.json_output:
        Path(args.json_output).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
