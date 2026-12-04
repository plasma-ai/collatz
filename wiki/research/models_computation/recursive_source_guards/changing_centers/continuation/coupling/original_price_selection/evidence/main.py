"""Check the exact prefixes, early payer, and complete inverse components.

Run without options for all retained inputs. Every check remains active under -O.
"""

import json
from pathlib import Path

from util.avoiding import construct
from util.common import CHECKER, need
from util.early import GUARD, INVERSE, JSTAR, PERIOD, C, verify
from util.virtual import orbit, run
from util.word_rewrite import inverse_rewrite

from tools import evidence_parser

ASSETS = Path(__file__).resolve().parent / "assets"


def load(name):
    return json.loads((ASSETS / name).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    height = 10**14
    need(
        "exact optional logarithmic threshold",
        (3 * (2**664 - 10)) ** 10 > (60 + height) ** 10 * height**133,
    )
    rewrites = load("word_rewrite.json")
    need(
        "exact substitution domains",
        [r["length"] for r in rewrites] == list(range(12, 79, 6)),
    )
    for expected in rewrites:
        length = expected["length"]
        n = (17 * 2**30 * pow(3**23, -1, 2**length) - 5) % 2**length
        actual = inverse_rewrite(n, length)
        need(
            "complete substitution enumeration",
            actual["complete"] and actual == expected,
        )
        need("only original endpoint", [r["head"] for r in actual["endpoints"]] == [n])
    prefixes = load("avoiding_prefixes.json")
    need("three prescribed controller inputs", len(prefixes) == 3)
    for expected in prefixes:
        need(
            "forty binary choices",
            len(expected["choices"]) == expected["stages"] == 40
            and all(b in (0, 1) for b in expected["choices"]),
        )
        actual = construct(expected["stages"], expected["choices"])
        need("exact controller and CRT witness", actual == expected)

    early = load("early_fixture.json")
    need(
        "inverse length and odd count", len(INVERSE) == 54 and INVERSE.count("1") == 35
    )
    need(
        "exact early guard",
        early["guard_residue"] == GUARD and early["guard_modulus"] == PERIOD,
    )
    need(
        "exact early word",
        early["inverse_word"] == INVERSE and early["forward_word"] == INVERSE[::-1],
    )
    need(
        "exact early price",
        early["raw_price_numerator"] == f"2^50 R - {C}"
        and early["raw_price_denominator"] == 3**32,
    )
    need("fixture inside early guard", JSTAR % 3**32 == GUARD)
    need(
        "fixture outside earlier small guards", JSTAR % 27 == 20 and JSTAR % 243 == 128
    )
    need(
        "early witness domains",
        len(early["representatives"]) == 5 and len(early["normalization_lifts"]) == 8,
    )
    for expected in early["representatives"] + early["normalization_lifts"]:
        need("full canonical native early replay", verify(expected["j"]) == expected)
    for desired, row in enumerate(early["normalization_lifts"], 1):
        need("specified normalization lift", row["normalization"] >= desired)

    virtual = load("virtual_obstruction.json")
    small = {str(q - 1): orbit(q - 1) for q in range(2, 28, 2) if q % 3}
    need("complete nine-head domain", len(small) == 9)
    need("retained smaller orbits", small == virtual["smaller_canonical_orbits"])
    need(
        "all smaller heads avoid target",
        all(1 in w and 47 not in w for w in small.values()),
    )
    need(
        "nonperiodic virtual target",
        orbit(47) == virtual["virtual_target_orbit"] and 1 in orbit(47),
    )
    need("component input domain", [r["peak"] for r in virtual["rows"]] == [32, 1024])
    for expected in virtual["rows"]:
        need(
            "complete tree and fixed positive original",
            run(expected["peak"]) == expected,
        )

    for a, c, cycles in (
        (3, -1, ((5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34))),
        (5, 1, ((13, 33, 83, 208, 104, 52, 26), (17, 43, 108, 54, 27, 68, 34))),
    ):
        for cycle in cycles:
            for x, y in zip(cycle, cycle[1:] + cycle[:1]):
                need(
                    "positive control cycle",
                    x > 0 and ((a * x + c) // 2 if x % 2 else x // 2) == y,
                )
    for a, c, expected in ((3, 1, "1101"), (3, -1, "1000"), (5, 1, "1001")):
        x, bits = 27, ""
        for _ in range(4):
            bits += str(x % 2)
            x = (a * x + c) // 2 if x % 2 else x // 2
        need("map-specific native prefix", bits == expected)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
