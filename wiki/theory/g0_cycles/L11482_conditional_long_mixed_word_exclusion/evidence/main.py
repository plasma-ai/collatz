"""Rebuild exact RF intervals and the complete remaining congruence window.

No quick mode; expected runtime a few seconds. This checks the finite
obligations in L11482, not Matveev's theorem or the surrounding supplier.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    result = subprocess.run(
        [sys.executable, "-O", str(HERE / "util/rf_certificate.py")],
        text=True, capture_output=True, check=False,
    )
    if not checker.check("exact obligations survive optimized Python", result.returncode == 0):
        print(result.stderr, file=sys.stderr)
        return checker.finish()
    data = json.loads(result.stdout)
    checker.check("all 316 distinct exponent pairs", data["distinct_pairs"] == 316)
    checker.check("coefficient range includes r+j", data["M"] == 2 * 10**20)
    checker.check(
        "complete enlarged congruence box",
        data["finite_window"] == [201, 1200] and data["finite_checks"] == 884000,
    )
    checker.check(
        "every valuation fails the necessary congruence",
        data["max_valuation"] == 20 and data["worst_margin"][0] == -189,
    )
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "rf_certificate.json").write_text(json.dumps(data, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
