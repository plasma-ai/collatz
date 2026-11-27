"""Check native Hankel counterfamilies, affine prices and carry comparisons.

Run: uv run --no-sync python
wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence/main.py

Exact Python integers/rationals and SymPy check the retained finite witnesses,
odd Hankel determinants at orders 1..32, local truth tables through width four,
and all reduced carry graphs with denominator at most 64. Expected runtime
under one minute, one thread within 4 GiB. --quick retains all checks.
The accompanying proofs, not the finite census, establish parameterized
claims. No one eternal source, source coverage or Collatz boundedness is
established by these checks.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import compilers, native, paired


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    asset = Path(__file__).resolve().parent / "assets" / "native_witnesses.json"
    expected = json.loads(asset.read_text())
    try:
        result = native.determinant_tests()
        seeds = [{"n": x["n"], "seed": x["seed"]} for x in result["zero_then_one_family"]]
        checker.check("32 exact native odd-Hankel witnesses", seeds == expected["hankel_sources"])
        affine = json.loads(json.dumps(native.finite_affine_test()))
        checker.check("source 56 rank-two image and its unaffordable bills", affine == expected["affine"])
        controls = native.coverage_controls()
        checker.check("literal record prefixes and native control cycles",
                      len(controls["native_literal_prefixes"]) == 6 and controls["control_cycles"] == 4)
    except Exception as exc:
        checker.check("native arithmetic witnesses", False, str(exc))
    try:
        rows = [compilers.local_codes(length) for length in range(1, 5)]
        checker.check("all 65812 local truth tables through width four",
                      [len(x["accepted"]) for x in rows] == [4, 6, 8, 10])
        result = compilers.analyze_carries(64)
        checker.check("all 1259 reduced bounded-carry graphs",
                      result["ratios"] == 1259 and
                      [(x["u"], x["v"]) for x in result["branching"]] ==
                      [(8, 9), (1, 17), (8, 17), (9, 17)])
        checker.check("native output guards and their finite omission",
                      result["ordinary_edge_checks"] == 320 and
                      result["missing_output_guard_examples"][0] ==
                      {"u": 1, "v": 2, "g0": 7, "h0": 3, "c0": -1,
                       "c1": -1, "e": 1, "eta": 1})
        checker.check("exact denominator-17 original-source recodings",
                      paired.recodings() == expected["recodings"])
        checker.check("finite carry lookahead at actual sources", paired.guard_tests() == 29)
    except Exception as exc:
        checker.check("local rules and guarded comparisons", False, str(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
