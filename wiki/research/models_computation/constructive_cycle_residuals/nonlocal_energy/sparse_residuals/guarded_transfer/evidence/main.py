# evidence: full
"""Author evidence for L9660--L9663 and guarded source selection.

Rebuilds the original 15601-letter source, exhausts every pair and every
odd-sum height-two form of support at most three, and cross-checks those
decisions with a second implementation. Checks the two-fibre count, literal
vectors and costs, native controls, smooth division and the finite guarded
selection tests. Full default: about 25 minutes, standard library, NumPy
and tools; integer arithmetic except exactly certified outward enclosures
in the second bounded-form checker. No universal source supplier or L526
is proved by these finite checks. All inputs resolve relative to this file;
fresh products go only to ignored output/.
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
WORD = HERE / "assets/near_critical_word.json"
CHECKER = Checker()


def require(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)


def read(name):
    return json.loads((OUTPUT / name).read_text())


def probe(name, *arguments):
    start = time.monotonic()
    print(f"START {name}", flush=True)
    flags = ["-O"] if sys.flags.optimize else []
    with (OUTPUT / f"{name}.log").open("w") as log:
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / "util" / f"{name}.py"), *map(str, arguments)],
            stdout=log, stderr=subprocess.STDOUT, check=False,
        )
    if result.returncode:
        print((OUTPUT / f"{name}.log").read_text()[-8000:])
    require(f"{name}: active obligations, {time.monotonic()-start:.1f}s", result.returncode == 0)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    print(f"pid {os.getpid()}", flush=True)
    word = json.loads(WORD.read_text())
    require("retained word domain and dimensions", len(word) == 15601 and sum(word) == 24727
            and all(type(e) is int and e in (1, 2, 3) for e in word))
    # No verdict from a previous run can discharge a check.
    for file in OUTPUT.glob("*.json"):
        file.unlink()
    probe("replay_integer", WORD, "--T", 17, "--out", OUTPUT / "triples_integer.json")
    r = read("triples_integer.json")
    require("integer triple exclusion covers the full source", r["complete"] and not r["PS_3"]
            and r["n"] == 24646 and r["Dbits"] == 24712)
    probe("replay_pairs", WORD, OUTPUT / "pairs_integer.json")
    r = read("pairs_integer.json")
    require("integer pair exclusion with no equality", r["complete"] and not r["PS"]
            and r["zeros"] == 0 and r["pairs"] == 303700335)
    probe("checks")
    probe("verify", WORD, "--T", 17, "--out", OUTPUT / "bounded_enclosures.json")
    r = read("bounded_enclosures.json")
    require("second full bounded-form decision", r["g"] == 1 and all(
            r[k]["complete"] and not r[k]["exists"] for k in ("pairs", "triples")))
    probe("controls")
    r = read("controls.json")
    require("unique source factors and unequal two-adic guards",
            r["source_geometry"]["Lstar"] == 156 and r["source_geometry"]["guard_v2"] == [1, 2]
            and r["oneblock_count"] == 17)
    probe("balanced")
    probe("transfer_test")
    r = read("transfer_test.json")
    require("exact zero fibre and strict band", r["ordered_zero_fibre"] == 80266
            and r["ordered_strict_band"] == 2 and r["distinct_pair_images"] == 80167
            and r["residue_buckets"] == 2166)
    probe("guarded_orbit")
    r = read("guarded_orbit.json")
    require("first guarded large-source certificate", r["near_critical"]["exists"]
            and r["near_critical"]["j"] == 418 and r["near_critical"]["label"] == "q160")
    probe("local_division")
    probe("guarded_short")
    r = read("guarded_short.json")
    require("first centered band and literal cost", r["selected"]["j"] == 137
            and r["selected"]["label"] == "q164" and r["literal"]["literal_mass_bits"] == 345)
    probe("guarded_replay")
    probe("guarded_source_checks")
    probe("guarded_tests")
    r = read("guarded_tests.json")
    require("finite cyclic census, not a universal theorem", r["cycle_cases"] == 3264
            and r["success"] == 3264 and r["truncated"] == 0 and r["complete_failures"] == 0)
    require("pointwise two-shift counterexample", r["two_channel_point_failure"]["N"] == 151
            and r["two_channel_point_failure"]["D"] == 5)
    probe("horizon_test")
    r = read("horizon_test.json")
    require("deterministic finite horizon tests", r["count"] == r["passed"] == 240)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
