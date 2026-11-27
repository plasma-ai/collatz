"""Replay minimum-seam certificates, closing norms, pencils and native jets.

Run: uv run --no-sync python
wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/main.py
Both default and --quick run the entire declared finite domain. Python exact
integers, Fraction and SymPy are the only arithmetic dependencies. Expected
runtime is several minutes and memory below four GiB. Inputs are declared by
the adjacent evidence page. No search optimizer or cached successful output
is a premise. Long-source resultants and any uniform selection theorem are
outside the checked scope. Every failure remains a failure under python -O.
"""

from pathlib import Path
import json
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
UTIL = HERE / "util"


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    for name in ("depth_audit", "seams", "cross_norms", "full_resultants",
                 "matched_components", "pencils", "repair_witnesses", "jet_replay"):
        command = [sys.executable, *(["-O"] if sys.flags.optimize else []), str(UTIL / (name + ".py"))]
        started = time.monotonic()
        log = OUTPUT / (name + ".txt")
        with log.open("w") as stream:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, check=False)
        checker.check(name, result.returncode == 0, f"{time.monotonic() - started:.1f}s")
        if result.returncode:
            print(log.read_text()[-6000:])
            return checker.finish()
    def read(name):
        return json.loads((OUTPUT / (name + ".json")).read_text())
    seams = read("transition_basis")
    checker.check("all five paid source certificates", [r["coefficient_bits"] for r in seams["sources"]] == [40, 279, 288, 648, 92])
    checker.check("all 155 seam controls", len(seams["controls"]) == 155 and not any(r.get("independent") for r in seams["controls"]))
    coprime = read("cross_norms")
    checker.check("2941 coprime necklaces", coprime["tested"] == 2941 and coprime["counts"]["gcd_strict"] == 2941)
    unsplit = read("full_resultants")["noncoprime_first_test"]
    checker.check("1389 noncoprime necklaces and eight failures", unsplit["tested"] == 1389 and len(unsplit["failures"]) == 8)
    paired = read("matched_components")
    checker.check("seven strict component repairs", sum(r["excluded"] for r in paired["repairs"]) == 7)
    checker.check("eight divisibility repairs", all(r["excluded_by_divisibility"] for r in paired["repairs"]))
    checker.check("all 31 component controls", len(paired["controls"]) == 31 and not any(r["excluded_by_divisibility"] for r in paired["controls"]))
    return checker.finish()


if __name__ == "__main__":
    sys.set_int_max_str_digits(0)
    raise SystemExit(main())
