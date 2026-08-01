#!/usr/bin/env python3
"""Bounded concurrent rerun of both pinned extended-level instruments."""

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import time


LEVELS = [16, 18, 20, 22, 24, 26, 28, 30]


def without_seconds(value):
    if isinstance(value, dict):
        return {k: without_seconds(v) for k, v in value.items() if k != "seconds"}
    if isinstance(value, list):
        return [without_seconds(v) for v in value]
    return value


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout", type=int, default=2100)
    args = ap.parse_args()
    root = pathlib.Path(__file__).resolve().parents[4]
    node = root / ".fractal/main.collatz.g2p.verify_g2p_pool8"
    frozen = node / "tmp/frozen_a2bc488a/math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/extended_levels"
    out = node / "tmp/execute/lot_d_author"
    for name in ("rs", "class"):
        (out / name / "census").mkdir(parents=True, exist_ok=True)
    for script in ("rs_census.py", "rs_class_aggregates.py"):
        shutil.copy2(frozen / script, out / ("rs" if script.startswith("rs_census") else "class") / script)

    rs_cmd = [sys.executable, "rs_census.py", "--levels", *map(str, LEVELS),
              "--budget-seconds", str(args.timeout - 30), "--output-json", "out.json"]
    cl_cmd = [sys.executable, "rs_class_aggregates.py", *map(str, LEVELS)]
    jobs = [
        ("rs", subprocess.Popen(rs_cmd, cwd=out / "rs", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)),
        ("class", subprocess.Popen(cl_cmd, cwd=out / "class", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)),
    ]
    outputs = {}
    deadline = time.monotonic() + args.timeout
    try:
        for name, proc in jobs:
            outputs[name], _ = proc.communicate(timeout=max(0.1, deadline - time.monotonic()))
            (out / f"{name}.stdout").write_text(outputs[name])
            if proc.returncode != 0:
                raise RuntimeError(f"{name} returned {proc.returncode}")
    except BaseException:
        for _, proc in jobs:
            if proc.poll() is None:
                proc.kill()
        raise

    got_rs = json.loads((out / "rs/out.json").read_text())
    expected_rs = []
    for j in LEVELS:
        expected_rs.extend(json.loads((frozen / f"rs_{j}.json").read_text())["results"])
    assert got_rs["status"] == "complete"
    assert without_seconds(got_rs["results"]) == without_seconds(expected_rs)

    got_class = json.loads((out / "class/census/class_aggregates.json").read_text())
    expected_class = []
    for name in ("class_aggregates_to24.json", "class_aggregates_26_30.json"):
        expected_class.extend(r for r in json.loads((frozen / name).read_text()) if r["j"] in LEVELS)
    assert without_seconds(got_class) == without_seconds(expected_class)
    print("RS_CENSUS EXACT AGREEMENT j=16,18,...,30")
    print("RS_CLASS_AGGREGATES EXACT AGREEMENT j=16,18,...,30")
    print("AUTHOR TWO-INSTRUMENT RERUN PASS")


if __name__ == "__main__":
    main()
