"""Check exact source strata, finite survivor counts and close-pair controls.

Run: uv run --no-sync python
wiki/research/record_depth_duality/characteristic_hard_factors/source_strata/evidence/main.py

Python integers and exact rational arithmetic check every word through length
six, first/last correction slices, and the retained standard-word survivors
through 2^36. NumPy int64 enumeration has explicit range guards. Dependencies:
repository NumPy, python-flint and Z3. Expected runtime under one minute,
one thread within 4 GiB. --quick retains the full check. No asymptotic floor,
large solver exclusion, or arbitrary-path coverage is established.
"""

import itertools
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import checks, gaps, pairs, strata


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    asset = Path(__file__).resolve().parent / "assets" / "finite_survivors.json"
    expected = json.loads(asset.read_text())
    operations = [
        ("signed residues including the positive zero class",
         lambda: checks.st_boundary_tests() == {"exhaustive_words": 126,
                                               "zero_class_example": {"word": "A", "mu": 3}}),
        ("first nonzero valuation retains the exact tail dilation",
         lambda: checks.zero_valuation_test()["cases"] == 126),
        ("642 first and 1404 first/last source slices",
         lambda: strata.validate_small() == {"first_slices": 642, "first_last_slices": 1404}),
        ("complete bounded survivor sets and the five source/image failures",
         lambda: json.loads(json.dumps(checks.count_tests())) == expected),
    ]
    for label, operation in operations:
        try:
            result = operation()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, result)
    try:
        count = 0
        for k in range(1, 9):
            for w in itertools.product("AB", repeat=k):
                word = "".join(w)
                if "AA" not in word:
                    pairs.small_separation(word)
                    count += 1
        standards = gaps.standard_words(8)
        for n in range(4, 9):
            pairs.small_separation(standards[n])
        checker.check("held close-pair construction: 141 words and five characteristic scales", count == 141)
    except Exception as exc:
        checker.check("held close-pair construction", False, str(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
