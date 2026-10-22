"""Evidence driver for the band escape/entropy pinch route.

Runs the four probe legs of the 1 < c < c_* band composition and the
greedy polynomial-complexity normal form, each exact-integer/Fraction,
and fails if any leg fails:

1. band_probe -- certifies the greedy c=2 band word (band membership,
   window balance law with planted mutation, Theorem-A injectivity on
   genuine bounded orbits with tau+1 boundary mutation, x0=27 control,
   exact T-word complexities).
2. constant_interval_check -- exact rational enclosure of
   h_0 = H2(gamma)/(2+gamma) and c_* = (2+gamma)/H2(gamma), certifying
   0.3208518 < h_0 < 0.3208520 and 3.11670 < c_* < 3.11671 (so the
   canonical c = 2 word lies strictly inside the excluded range).
3. counting_parser_check -- the four-boundary-letter block parser behind
   the binomial counting cap, exhaustive over all local anchor words at
   the stated bounds, with a firing three-letter mutation.
4. greedy_polynomial_complexity_check -- the greedy floor-difference
   normal form and the late rotation-language stabilization, with a
   firing wrong-slope mutation.

Default run = the full registered bounds of the probe record (expected
runtime: ~15 s). --quick reduces the band probe's anchor and orbit
bounds for a smoke run, which leaves the survey's complexity fixture
(recorded at the full 60,000 anchors) unchecked; the checker legs always
run at their registered defaults (they are cheap).

Exit 0 = all legs green.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
OUT = HERE / "output"


def run_leg(name: str, args: list[str]) -> None:
    print(f"== leg: {name} ==", flush=True)
    proc = subprocess.run(
        [sys.executable, str(UTIL / name), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    log = OUT / f"{Path(name).stem}.log"
    log.write_text(proc.stdout)
    print(proc.stdout[-2000:])
    if proc.returncode != 0:
        raise SystemExit(f"FAIL: leg {name} exited {proc.returncode}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ns = ap.parse_args()
    OUT.mkdir(exist_ok=True)

    anchors = "6000" if ns.quick else "60000"
    seed_max = "120" if ns.quick else "500"
    run_leg(
        "band_probe.py",
        [
            "--anchors", anchors,
            "--complexity-lengths", "8,16,32,64,128",
            "--balance-lengths", "32,64,128,256,512",
            "--orbit-seed-max", seed_max,
            "--orbit-step-cap", "5000",
            "--orbit-n-max", "16",
            "--output", str(OUT / "band_probe_result.json"),
        ],
    )
    run_leg(
        "constant_interval_check.py",
        ["--output", str(OUT / "constant_interval_result.json")],
    )
    run_leg(
        "counting_parser_check.py",
        ["--output", str(OUT / "counting_parser_result.json")],
    )
    run_leg(
        "greedy_polynomial_complexity_check.py",
        [
            "--anchors", "60000",
            "--output", str(OUT / "greedy_poly_result.json"),
        ],
    )
    print("ALL LEGS GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
