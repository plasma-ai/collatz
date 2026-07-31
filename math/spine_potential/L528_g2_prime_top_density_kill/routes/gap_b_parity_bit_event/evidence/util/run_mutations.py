#!/usr/bin/env python3
"""Run every 126.1 mutation tooth and require an exact named failure."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


DRIVERS = {
    "bank_driver.py": (
        "drop_epsilon",
        "halve_d_scale",
        "current_prefix_rate",
        "flip_deposit_sign",
        "erase_plus_one_shift",
    ),
    "increment_driver.py": (
        "excess_reverse",
        "excess_wrong_clock",
        "mac_reduced_shift",
        "mac_reduced_drop_one",
        "repunit_base16",
    ),
    "burst_driver.py": (
        "burst_repunit_base16",
        "burst_twin_transport",
        "burst_drop_correction",
        "burst_wrong_y_scale",
    ),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("mutation_outputs"))
    args = ap.parse_args()
    here = Path(__file__).resolve().parent
    args.output_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    for driver, mutations in DRIVERS.items():
        for mutation in mutations:
            output = args.output_dir / f"{mutation}.json"
            proc = subprocess.run(
                [sys.executable, str(here / driver), "--mutation", mutation, "--output", str(output)],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            payload = json.loads(output.read_text()) if output.exists() else {}
            ok = (
                proc.returncode == 1
                and payload.get("result") == "MUTATION_FIRED"
                and f"MUTATION {mutation} fired" in str(payload.get("failure", ""))
            )
            row = {
                "driver": driver,
                "mutation": mutation,
                "returncode": proc.returncode,
                "ok": ok,
                "stdout": proc.stdout.strip(),
                "failure": payload.get("failure"),
            }
            rows.append(row)
            print(f"{'PASS' if ok else 'FAIL'} {driver}::{mutation}")
            if not ok:
                (args.output_dir / "battery.json").write_text(
                    json.dumps({"stamp": "126.1", "result": "FAIL", "rows": rows}, indent=2, sort_keys=True) + "\n"
                )
                return 1
    (args.output_dir / "battery.json").write_text(
        json.dumps({"stamp": "126.1", "result": "PASS", "teeth_fired": len(rows), "rows": rows}, indent=2, sort_keys=True) + "\n"
    )
    print(f"MUTATION BATTERY PASS: {len(rows)}/{len(rows)} teeth fired")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
