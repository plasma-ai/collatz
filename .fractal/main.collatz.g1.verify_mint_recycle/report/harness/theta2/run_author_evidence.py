#!/usr/bin/env python3
"""Bounded fresh rerun of every executable named by the THETA2 docket row.

The input must be a targeted ``git archive`` extraction.  Each complete
stdout/stderr stream and a machine-readable command manifest are preserved in
``--output-dir``.  This is a reproducibility runner, not the structurally
disjoint proof leg; see ``check_core.py`` for that leg.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys
import time


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    frozen = args.frozen_root.resolve()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)

    l600 = frozen / "math/g1_tower/L600_post_tape_universality/evidence"
    lift = frozen / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "lift_bit_law_of_record/evidence"
    )
    surplus = frozen / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "surplus_demand_law/evidence"
    )
    theta = frozen / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "tschakaloff_ramp_seed_irrationality/evidence"
    )
    for root in (l600, lift, surplus, theta):
        if not root.is_dir():
            raise SystemExit(f"missing frozen evidence root: {root}")

    commands: list[tuple[str, Path, list[str]]] = []

    def add(name: str, cwd: Path, script: str | Path, *extra: object) -> None:
        commands.append((
            name,
            cwd,
            [sys.executable, str(script), *(str(item) for item in extra)],
        ))

    add("l600_main", l600, "main.py")
    add("l600_indep", l600, "indep_post_tape.py")
    add("l600_extended1", l600, "extended_post_tape.py")
    add("l600_extended2", l600, "extended_post_tape2.py")
    add("l600_extended3", l600, "extended_post_tape3.py")
    add("l600_verify_reproduction", l600,
        l600 / "verify/l600_reproduction.py",
        "--max-h", "8", "--boundary-max-n", "64")
    add("l600_verify_clearance", l600,
        l600 / "verify/l600_clearance_refutation.py",
        "--max-depth", "64")

    add("lift_main", lift, "main.py")
    add("lift_independent_converge", lift, "independent_converge_check.py")
    add("lift_grammar", lift, "lift_bit_grammar_check.py",
        output / "lift_grammar.json")
    add("lift_forced", lift, "independent_forced_window_audit.py",
        output / "lift_forced.json")

    add("surplus_main", surplus, "main.py")
    add("surplus_block_height", surplus, "block_height_check.py",
        output / "surplus_block_height.json")
    add("surplus_strata", surplus, "strata_and_rays.py")
    add("surplus_mantissa", surplus, "mantissa_identity.py")
    add("surplus_demand", surplus, "surplus_demand.py")
    add("surplus_virtual_lock", surplus, "virtual_lock.py")

    add("theta_main", theta, "main.py")
    add("theta_growing_gap", theta, "growing_gap_theta_check.py",
        output / "theta_growing_gap.json")
    add("theta_probe", theta, theta / "util/probe.py",
        "--output", output / "theta_probe.json")
    add("theta_deep_probe", theta, theta / "util/deep_probe.py",
        "--output", output / "theta_deep_probe.json")
    add("theta_audit_forms", theta, theta / "util/audit_forms.py",
        "--output", output / "theta_audit_forms.json")
    add("theta_literature_window", theta, theta / "util/literature_window.py",
        "--output", output / "theta_literature_window.json")

    manifest: list[dict[str, object]] = []
    for index, (name, cwd, command) in enumerate(commands, 1):
        print(f"[{index}/{len(commands)}] {name}", flush=True)
        started = time.monotonic()
        try:
            proc = subprocess.run(
                ["nice", "-n", "15", *command],
                cwd=cwd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=600,
            )
            returncode = proc.returncode
            printed = proc.stdout
            timed_out = False
        except subprocess.TimeoutExpired as exc:
            returncode = 124
            printed = (exc.stdout or "") + (exc.stderr or "")
            timed_out = True
        elapsed = time.monotonic() - started
        log = output / f"{name}.out"
        log.write_text(printed)
        lines = printed.splitlines()
        print(
            f"  rc={returncode} seconds={elapsed:.2f} "
            f"lines={len(lines)} log={log}",
            flush=True,
        )
        if lines:
            print(f"  first: {lines[0][:240]}", flush=True)
            print(f"  last:  {lines[-1][:240]}", flush=True)
        manifest.append({
            "name": name,
            "cwd": str(cwd),
            "command": ["nice", "-n", "15", *command],
            "returncode": returncode,
            "seconds": elapsed,
            "timed_out": timed_out,
            "log": str(log),
            "lines": len(lines),
        })

    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    failures = [item["name"] for item in manifest if item["returncode"] != 0]
    print(
        f"THETA2 AUTHOR EVIDENCE: scripts={len(manifest)} failures={len(failures)}"
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
