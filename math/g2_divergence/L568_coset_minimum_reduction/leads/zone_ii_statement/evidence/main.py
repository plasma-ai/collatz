#!/usr/bin/env python3
"""Evidence entry point for the zone_ii_statement lead.

Runs the lead's five exact stdlib probes and fails if any fails:

  util/two_rung_block.py         exhaustive enumeration of all 3,984
                                 (j,v,W) cells at (19,12) and (27,17):
                                 profiles, dlog lattice, zones, S2 table,
                                 dictionary/twin/covariance/creature
                                 fixtures; 15 exit-determining check
                                 families, each with a named content
                                 mutation that must fire.
  util/independent_critical.py   structurally separate recheck of the
                                 critical pins (Euler-order reduction,
                                 BSGS dlogs; no code shared with the
                                 enumeration probe).
  util/s2_refutation.py          the four-rung refutation certificate:
                                 S2 fails at k = 5, 6, 7, 8 (certified
                                 factorizations and orders, exhaustive
                                 finite anchor-membership tests; no
                                 discrete log, no enumeration).
  util/rung5_exact_deep.py       exact deep-threshold cells at (46,29):
                                 the repaired bound also fails, and
                                 M = W * N^II in every deep cell.
  util/rung5_bsgs_crosscheck.py  independent BSGS recomputation of those
                                 rung-5 cells (complete baby-step/
                                 giant-step; shares no code with the
                                 probe above).

Exit 0 = every probe green.  Deterministic; exact integers throughout; no
floating-point value decides any verdict.  Expected runtime: 6-10 minutes
for the full run (the two-rung enumeration dominates); --quick runs only
the three refutation probes (about 90 seconds), which carry the lead's
central verdict.  Machine tables are written under output/.
"""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(label, argv):
    print(f"== probe: {label}")
    sys.stdout.flush()
    rc = subprocess.run([sys.executable, *argv], cwd=HERE).returncode
    print(f"== probe {label}: {'PASS' if rc == 0 else f'FAIL (exit {rc})'}")
    return rc == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true",
                        help="run only the three refutation probes")
    args = parser.parse_args()

    out = HERE / "output"
    out.mkdir(exist_ok=True)
    ok = True
    if not args.quick:
        ok &= run("two_rung_block",
                  [HERE / "util" / "two_rung_block.py",
                   "--output-dir", out / "two_rung"])
        ok &= run("independent_critical",
                  [HERE / "util" / "independent_critical.py",
                   "--output", out / "independent_critical.json"])
    ok &= run("s2_refutation", [HERE / "util" / "s2_refutation.py"])
    ok &= run("rung5_exact_deep", [HERE / "util" / "rung5_exact_deep.py"])
    ok &= run("rung5_bsgs_crosscheck",
              [HERE / "util" / "rung5_bsgs_crosscheck.py"])

    print(f"zone_ii_statement evidence: {'ALL PROBES PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
