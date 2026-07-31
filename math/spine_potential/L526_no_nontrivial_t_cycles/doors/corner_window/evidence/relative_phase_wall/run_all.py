#!/usr/bin/env python3
"""Run the relative-phase wall engine and all verdict-flipping controls."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


CONTROLS = (
    "delta_sign",
    "count_power",
    "saturate_target",
    "exemplar_count",
)


def invoke(engine: Path, out: Path, control: str | None) -> dict:
    cmd = [sys.executable, str(engine), str(out)]
    if control is not None:
        cmd += ["--control", control]
    proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
    out.mkdir(parents=True, exist_ok=True)
    (out / "stdout.log").write_text(proc.stdout)
    (out / "stderr.log").write_text(proc.stderr)
    report_path = out / "report.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else None
    return {
        "control": control,
        "command": cmd,
        "returncode": proc.returncode,
        "report_status": None if report is None else report.get("status"),
        "report_failures": None if report is None else report.get("failures"),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().with_name("out"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    engine = Path(__file__).resolve().with_name("phase_wall.py")

    primary = invoke(engine, args.output_dir / "primary", None)
    controls = [
        invoke(engine, args.output_dir / f"control_{name}", name)
        for name in CONTROLS
    ]
    primary_ok = primary["returncode"] == 0 and primary["report_status"] == "pass"
    control_ok = all(
        row["returncode"] != 0
        and row["report_status"] == "fail"
        and (row["report_failures"] or 0) >= 1
        for row in controls
    )
    status = "pass" if primary_ok and control_ok else "fail"
    aggregate = {
        "status": status,
        "primary": primary,
        "controls": controls,
        "controls_rejected": sum(
            row["returncode"] != 0 and row["report_status"] == "fail"
            for row in controls
        ),
    }
    (args.output_dir / "aggregate.json").write_text(
        json.dumps(aggregate, indent=2, sort_keys=True) + "\n"
    )
    print(f"primary_pass={int(primary_ok)}")
    for row in controls:
        print(
            f"control={row['control']} rc={row['returncode']} "
            f"status={row['report_status']} failures={row['report_failures']}"
        )
    print(f"controls_rejected={aggregate['controls_rejected']}/{len(CONTROLS)}")
    print(f"status={status}")
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
