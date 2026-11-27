"""Exact finite evidence for cyclotomic clearing and paid odd inputs.

Run from the repository root with uv run --no-sync python and this path.
Requires Python integers, single-threaded python-flint, and tools.Checker.
Rebuilds the original matrices for sixteen literal inputs; checks all rows,
odd characters, full specialization prices, five/seven independent constant
directions, the pole and degree counterexamples, and native cycle controls.
Also recomputes the periodic products and their complete normalized pairs at
n=6,12,18,30. Default runtime below five minutes and memory below 2 GiB.
--quick retains every literal input but tests the periodic product only at n=6.
Writes no files. All obligations remain active under Python -O. These checks
are finite author evidence, not a cofinal theorem or independent review.
"""

import gzip
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import controls, degree_check, input_check, pole_check, require
from util.periodic import periodic_pair

ASSETS = Path(__file__).resolve().parent / "assets"


def load(name):
    return json.loads(gzip.decompress((ASSETS / f"{name}.json.gz").read_bytes()))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls()
    checker.check("native cycles, multiplier margin, and clearing multiplier", True)
    pole_check(load("pole_at_one"))
    checker.check("exact pole at one refutes automatic full divisibility", True)
    degree_check(load("period_ten_n6"))
    checker.check("reconstructed degree exceeds free degree plus multiplier", True)
    for label, count, heights, expected in [
        ("thue_morse", 5, [299, 304, 300, 301, 301], (2777, 1565, 8)),
        ("period_ten", 7, [265, 271, 270, 270, 270, 270, 268], (2743, 1530, 9)),
    ]:
        pivots = {}
        for j in range(count):
            name = f"{label}_n18_{j}"
            result = input_check(load(name), need_odd=(j == 0))
            word = "tm" if label == "thue_morse" else "p1010010101"
            require(result["word"] == word and result["n"] == 18
                    and result["degree"] == 400 and result["strict"],
                    "strict degree and free-height bounds")
            require(result["free_height_bits"] == heights[j], "stated free coefficient height")
            if j == 0:
                require((result["graph_price_bits"], result["actual_bits"], result["ambient"])
                        == expected and result["allowance_bits"] == 6215,
                        "full chosen-input prices and ambient dimension")
                print(json.dumps(result, sort_keys=True))
            bits = result["constants"]
            while bits and bits.bit_length()-1 in pivots:
                bits ^= pivots[bits.bit_length()-1]
            require(bool(bits), "constant directions independent modulo two")
            pivots[bits.bit_length()-1] = bits
            checker.check(f"{name}: original rows, complete price, independent constant", True)
        require(len(pivots) == count, "required partial frame cardinality")
    for name, expected in [
        ("thue_morse_n6", (45, 78, 365, 222, True)),
        ("period_ten_n6", (43, 81, 355, 217, True)),
        ("thue_morse_n12", (216, 1257, 2599, 1935, False)),
    ]:
        result = input_check(load(name))
        require(tuple(result[k] for k in ("degree", "free_height_bits", "graph_price_bits",
                                          "actual_bits", "strict")) == expected,
                "additional finite input values")
        checker.check(f"{name}: paid original relation and first tail", True)
    expected_periodic = {
        6: (1600, 19985, 20011), 12: (6490, 78073, 77923),
        18: (14640, 174276, 173746), 30: (40770, 480998, 479110),
    }
    for n in ([6] if args.quick else [6, 12, 18, 30]):
        result = periodic_pair(n)
        require(tuple(result[k] for k in ("degree", "normalized_pair_height_bits",
                                          "normalized_remainder_valuation"))
                == expected_periodic[n], "exact full normalized periodic pair")
        print(json.dumps(result, sort_keys=True))
        checker.check(f"period ten n={n}: original rows, entire pair, exact gcd and valuation", True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
