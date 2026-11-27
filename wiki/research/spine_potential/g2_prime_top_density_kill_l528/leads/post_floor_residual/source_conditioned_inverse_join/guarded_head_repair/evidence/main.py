"""Verify denominator prices, adaptive cylinders and finite-source exclusions.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence/main.py

Full in both modes. Requires Python, tools and a C11 compiler named cc.
Typically under one minute and under 1 GiB. Builds the retained C checker in
a temporary directory, checks first descents through 52221532, replays every
reported hit with arbitrary-precision rationals, and tests the exact word
identities. No downloaded inputs or persistent output. An overflow, an
unfinished first descent, or an incomplete source range fails the run.
The first-descent induction in the owning page explains the all-head-length
conclusion for these particular endpoints; there is no all-source theorem.
"""

from fractions import Fraction as F
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser
from util.adaptive_packet import first_gain
from util.paired_prefix import main as paired_prefix
from util.press_math import main as price_checks
from util.repair_checks import main as repair_checks
from util.suffix_pivots import main as suffix_pivots


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    repair = repair_checks()
    checker.check("clearing, coherent heights, suffix taxonomy and cycle controls",
                  len(repair["clearing_positive_tests"]) == 45
                  and repair["L5263_lift"]["deficit"] == 20)
    price = price_checks()
    checker.check("sharp price against seven independent legal inverse trees",
                  len(price["finite_envelopes"]) == 7
                  and all(r["words"] == 2047 for r in price["finite_envelopes"]))
    checker.check("arbitrary-prefix defect and price formula on failed W",
                  price["failed_word"]["incoming_prefix_tests"] == 127)
    checker.check("whole-cylinder identities, packet congruences and both controls",
                  len(price["adaptive_family"]) == 6
                  and price["controls"]["five"]["formal_one_odd_source"] == "117903/5")

    with TemporaryDirectory(prefix="collatz_guarded_heads_") as directory:
        executable = Path(directory) / "source_targets"
        source = Path(__file__).resolve().parent / "assets/source_targets.c"
        subprocess.run(["cc", "-std=c11", "-O3", str(source), "-o", str(executable)],
                       check=True)
        suffixes = suffix_pivots(executable)
        rows = suffixes["rows"]
        checker.check("all thirty integral W suffix states have no gaining prefix",
                      len(rows) == 30 and all(r["gain_hits"] == 0 for r in rows)
                      and all(r["hits"] == 0 for r in rows[:-1]))
        endpoint = rows[-1]
        checker.check("all-length tightness at 45077114, with no smaller tied source",
                      endpoint["state"] == 45077114 and endpoint["hits"] == 1
                      and endpoint["best"]["n"] == 26712363
                      and endpoint["best"]["word"] == "1101"
                      and endpoint["threshold"] == "27/16")
        checker.check("complete first-descent certificate, not a word-length cap",
                      suffixes["source_run"]["checked_sources"] == 26712362
                      and suffixes["source_run"]["steps"] == 93277452
                      and suffixes["source_run"]["max_time"] == 292)

        lifts = [first_gain(1203195 + 16*3**13*j, executable) for j in (0, 1, 2)]
        checker.check("selected coherent lifts first gain at times 4, 5 and 11",
                      [r["first_gain"]["t"] for r in lifts] == [4, 5, 11])
        checker.check("selected maximizing witnesses retain the entire guard",
                      [r["first_gain"]["gain"]["n"] for r in lifts]
                      == [900511, 22538557, 37177243]
                      and F(lifts[0]["first_gain"]["gain"]["gamma"])
                      == F(3**52, 2**82)
                      and lifts[2]["first_gain"]["gain"]["word"] == "1")

        paired = paired_prefix(executable)
        checker.check("all-length incoming clock at 8449 is exactly one",
                      paired["maxima"][2]["kappa"] == "1")
        checker.check("paired-prefix guard succeeds only with its full conductor",
                      len(paired["paired_positive_calibration"]) == 3)
        checker.check("the apparent paired success was already excluded at time zero",
                      [r["first_gain"]["t"] for r in paired["originals"]]
                      == [0, 13, 16])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
