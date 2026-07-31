#!/usr/bin/env python3
"""Evidence entry point for the extreme_deep_finite_alphabet route.

Runs the route's two exact stdlib probes and fails if either departs
from its recorded verdict:

  util/deep_census.py       the scoped principal/twin census: embedded
                            certified factorizations (products and every
                            p-1 product re-checked), local and global
                            orders recomputed, every odd integer up to
                            the exact minimal-deep bound exhausted
                            (maximum 21,747), generalized-CRT
                            compatibility of local logs enforced, and
                            complete global orbit walks of lengths
                            609,180 and 16,775,556 for the two exact
                            S-unit killers.  Expected status: PASS --
                            nonanchor roots 463 at (149,94),
                            4571 = 7*653 at (233,147), 17787 at
                            (317,200), none at (401,253); at most one
                            nonanchor root per sign on all eleven cells;
                            killers (16,17) roots {35,119} and (29,8)
                            roots {19,21}; CRT collapse 13 -> 5 at
                            (149,94) and factor 1352 at (233,147).
  util/all_coset_probe.py   the generous coset-transport bridge tested
                            against every <2>-coset among odd units in
                            the minimal-deep interval at the recorded
                            rungs, one designated anchor chain allowed.
                            Expected status: FALSIFIED_AS_PROBED -- at
                            (65,41) the members {11,33,47,71} carry
                            three roots {11,47,71}; the transport of the
                            principal/twin root law to arbitrary
                            b-cosets is refuted, which is this route's
                            load-bearing inventory obligation.

Exit 0 = both probes reproduce their recorded verdicts.  Deterministic;
exact integers throughout; no floating-point value decides any verdict.
Expected runtime: 2-4 minutes (the two killer orbit walks dominate).
Machine tables are written under output/.
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(label, script, output, expected_status):
    print(f"== probe: {label}")
    sys.stdout.flush()
    rc = subprocess.run(
        [sys.executable, HERE / "util" / script, "--output", output],
        cwd=HERE,
    ).returncode
    if rc != 0:
        print(f"== probe {label}: FAIL (exit {rc})")
        return False
    status = json.loads(output.read_text())["status"]
    ok = status == expected_status
    print(f"== probe {label}: status {status} "
          f"({'as recorded' if ok else f'EXPECTED {expected_status}'})")
    return ok


def main():
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    ok = run("deep_census", "deep_census.py",
             out / "deep_census.json", "PASS")
    ok &= run("all_coset_probe", "all_coset_probe.py",
              out / "all_coset.json", "FALSIFIED_AS_PROBED")
    print("extreme_deep_finite_alphabet evidence: "
          f"{'ALL PROBES AS RECORDED' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
