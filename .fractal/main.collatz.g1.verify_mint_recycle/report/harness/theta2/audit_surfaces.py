#!/usr/bin/env python3
"""Mutation audit of the four repaired THETA2 evidence surfaces.

The input is a fresh `git archive` extraction rooted at ``--frozen-root``.
Every subprocess is bounded.  The script exits zero only when the three
filed ungated-result defects reproduce and the THETA pairs/D2/E2 repairs
actually make their aggregator go red.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import tempfile


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"mutation anchor count {text.count(old)} in {path}: {old!r}")
    path.write_text(text.replace(old, new))


def run(script: Path, cwd: Path) -> tuple[int, str]:
    proc = subprocess.run(
        ["nice", "-n", "15", "/Users/aturner/.pyenv/versions/plasma/bin/python3", str(script)],
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=180,
    )
    return proc.returncode, proc.stdout


def copied(source: Path, root: Path, name: str) -> Path:
    target = root / name
    shutil.copytree(source, target)
    return target


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", type=Path, required=True)
    args = parser.parse_args()
    frozen = args.frozen_root.resolve()
    pyroots = {
        "l600": frozen / "math/g1_tower/L600_post_tape_universality/evidence",
        "lift": frozen / "math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/evidence",
        "surplus": frozen / "math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/evidence",
        "theta": frozen / "math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence",
    }
    for name, path in pyroots.items():
        if not path.is_dir():
            raise SystemExit(f"missing frozen {name} root: {path}")

    checks: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory(prefix="theta2_surface_audit_") as td:
        tmp = Path(td)

        l600 = copied(pyroots["l600"], tmp, "l600")
        replace_once(l600 / "extended_post_tape2.py", "tot = sum(agree.values())",
                     "tot = 2 * sum(agree.values())  # verifier mutation")
        rc, out = run(l600 / "main.py", l600)
        checks.append(("L600 exact census result is ungated",
                       rc == 0 and "hops = 3562258" in out and "ALL CHECKS PASS" in out,
                       f"rc={rc}"))

        lift = copied(pyroots["lift"], tmp, "lift")
        replace_once(lift / "independent_converge_check.py", "n_alpha += 1",
                     "n_alpha += 2  # verifier mutation")
        rc, out = run(lift / "main.py", lift)
        checks.append(("LIFTBIT exact coverage result is ungated",
                       rc == 0 and "69004" in out and "all legs green" in out,
                       f"rc={rc}"))

        surplus = copied(pyroots["surplus"], tmp, "surplus")
        replace_once(
            surplus / "surplus_demand.py",
            "fires = gaps[-1] < gaps[0] and gaps[-1] < -1",
            "fires = False  # verifier mutation: falsify all classifications",
        )
        rc, out = run(surplus / "main.py", surplus)
        checks.append(("SURPLUS three-ray classification is ungated",
                       rc == 0 and "all legs green" in out and
                       "8/5 ray violates the surplus demand" in out,
                       f"rc={rc}"))

        # The repaired THETA checks are content-coupled: each false computed
        # result must propagate through the leaf and the author aggregator.
        theta_mutations = [
            ("pairs", "pairwise = h >= 1 and c >= 1", "pairwise = False"),
            ("D2", "d2_ok = (sqrt17_ok", "d2_ok = (False and sqrt17_ok"),
            ("E2", "e2_ok = e2_ok and gaps_grow and ratio_to_one and h_nonzero",
             "e2_ok = False"),
        ]
        for label, old, new in theta_mutations:
            theta = copied(pyroots["theta"], tmp, f"theta_{label}")
            replace_once(theta / "growing_gap_theta_check.py", old, new)
            rc, out = run(theta / "main.py", theta)
            checks.append((f"THETA repaired {label} result makes aggregator red",
                           rc != 0 and "all legs green" not in out,
                           f"rc={rc}"))

    # Two exact witnesses to the stale virtual_lock.py module claim [1/2,1].
    def ratio(d: int, g: int) -> Fraction:
        x = Fraction(2, 3) ** d
        return (2 - x) / (1 + 2**g * x)

    rlo, rhi = ratio(1, 5), ratio(6, 1)
    virtual_text = (pyroots["surplus"] / "virtual_lock.py").read_text()
    checks.append(("stale [1/2,1] bracket is false",
                   "(in [1/2, 1])" in virtual_text and rlo < Fraction(1, 2) and rhi > 1,
                   f"witnesses={rlo},{rhi}"))

    strata_text = (pyroots["surplus"] / "strata_and_rays.py").read_text()
    main_text = (pyroots["surplus"] / "main.py").read_text()
    float_decisions = "from math import log" in strata_text and "all(d * L3 >" in strata_text
    checks.append(("SURPLUS exact-arithmetic scope sentence is false",
                   float_decisions and "floats in\nreport lines only" in main_text,
                   "math.log values enter PASS booleans"))

    failures = 0
    for name, ok, detail in checks:
        print(("PASS " if ok else "FAIL ") + name + " -- " + detail)
        failures += not ok
    print(f"THETA2 SURFACE AUDIT: checks={len(checks)} failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
