#!/usr/bin/env python3
"""Show that the author evidence does not watch the false owner-grade clause.

Two scratch packages differ only by repairing ``TIF* class`` to
``TIF* counterexample class`` in the owner-grade sentence.  The author driver
is run independently on both.  Identical passing output proves the page clause
is outside the committed evidence's read surface.

Failing input: ``--expect-identical 0`` must fail check M3.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


PINNED_PAGE_SHA256 = "5033ef9794aa88d289bad2b35ff0c10da474c72176462877b17eab84e127a516"
LOT = Path(
    "math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif"
)
BAD = "record excludes\neventually periodic words from the TIF\\* class"
REPAIRED = (
    "record excludes\neventually periodic words from the "
    "TIF\\* counterexample class"
)
AUTHOR_SCRIPTS = ("main.py", "periodic_tif.py", "consequence_check.py")


def build_variant(source: Path, target: Path, page_text: str) -> None:
    (target / "evidence").mkdir(parents=True)
    (target / "_index.md").write_text(page_text)
    for name in AUTHOR_SCRIPTS:
        shutil.copy2(source / "evidence" / name, target / "evidence" / name)


def run_variant(target: Path) -> tuple[int, str, str]:
    output = target / "fresh_output"
    done = subprocess.run(
        [sys.executable, str(target / "evidence" / "main.py"), str(output)],
        text=True,
        capture_output=True,
        check=False,
    )
    console = done.stdout + done.stderr
    results = (output / "results.json").read_text() if (output / "results.json").is_file() else ""
    return done.returncode, console, results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--expect-identical", type=int, choices=(0, 1), default=1)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    source = args.root / LOT
    raw = (source / "_index.md").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    occurrence_count = text.count(BAD)
    repaired_text = text.replace(BAD, REPAIRED)
    repaired_hash = hashlib.sha256(repaired_text.encode("utf-8")).hexdigest()

    failures: list[str] = []
    checks: list[dict[str, object]] = []

    def check(label: str, ok: bool, detail: dict[str, int | str]) -> None:
        checks.append({"label": label, "ok": ok, "detail": detail})
        fields = " ".join(f"{key}={value}" for key, value in detail.items())
        print(("PASS " if ok else "FAIL ") + label + " :: " + fields)
        if not ok:
            failures.append(label)

    check(
        "M1 frozen page and unique repair anchor",
        digest == PINNED_PAGE_SHA256 and occurrence_count == 1,
        {
            "sha_match": int(digest == PINNED_PAGE_SHA256),
            "anchor_count": occurrence_count,
            "page_changed": int(digest != repaired_hash),
        },
    )

    with tempfile.TemporaryDirectory(dir=args.output_dir) as temporary:
        scratch = Path(temporary)
        base = scratch / "base"
        repaired = scratch / "repaired"
        build_variant(source, base, text)
        build_variant(source, repaired, repaired_text)
        base_rc, base_console, base_results = run_variant(base)
        repaired_rc, repaired_console, repaired_results = run_variant(repaired)

    base_pass = base_rc == 0 and base_console.rstrip().endswith("PASS")
    repaired_pass = repaired_rc == 0 and repaired_console.rstrip().endswith("PASS")
    check(
        "M2 author driver passes both false and repaired page variants",
        base_pass and repaired_pass,
        {
            "false_page_rc": base_rc,
            "repaired_page_rc": repaired_rc,
            "false_page_pass": int(base_pass),
            "repaired_page_pass": int(repaired_pass),
        },
    )

    console_equal = base_console == repaired_console
    results_equal = base_results == repaired_results and bool(base_results)
    identical = console_equal and results_equal
    check(
        "M3 owner-grade class noun is invisible to author evidence",
        identical == bool(args.expect_identical),
        {
            "expected_identical": args.expect_identical,
            "console_identical": int(console_equal),
            "results_identical": int(results_equal),
            "actual_identical": int(identical),
        },
    )

    (args.output_dir / "false_page_console.log").write_text(base_console)
    (args.output_dir / "repaired_page_console.log").write_text(repaired_console)
    (args.output_dir / "false_page_results.json").write_text(base_results)
    (args.output_dir / "repaired_page_results.json").write_text(repaired_results)
    result = {
        "checks": checks,
        "failures": failures,
        "false_page_sha256": digest,
        "repaired_page_sha256": repaired_hash,
        "result": "PASS" if not failures else "FAIL",
    }
    target = args.output_dir / "page_mutation_blindness.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != result:
        print("FAIL M4 output read-back")
        return 1
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    print("RESULT " + result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
