"""Verify the finite source-cylinder and conductor tests.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/main.py

Full coverage: complete guarded C census of (2^27,2^28] through time 259;
all selected terms in the 16/6/22, 16/6/55 and 2^27/231/259 windows;
integer-grid comparison with exact branch recursion; cylinder boundaries;
the two control maps; reduced rational centers and affine prefix lattices.
Arithmetic: Python integers/Fractions and bounded uint64 fair-word counts.
Dependencies: repository tools, NumPy and cc with __uint128_t. Usually
under a minute; outputs are disposable JSON and the compiled census in output/.
Quick mode omits only the complete census, retaining the survivor-row replay.
No computation establishes an infinite-horizon supplier or a verification tier.
"""

import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

from util.model import OUTPUT, centers, controls, grid_tests, orbit, sbp, window

HERE = Path(__file__).resolve().parent
CENSUS = HERE.parents[1] / "evidence" / "literal_survival" / "assets"


def enclosure(row, key):
    return tuple(F(x) for x in row[key]["exact"])


def main():
    args = evidence_parser("Exact finite source-discrepancy checks.").parse_args()
    checker = Checker()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    asset = CENSUS / "survivors231.txt"
    lines = asset.read_text().splitlines()
    rows = [tuple(int(x) for x in line.split()[1:]) for line in lines if line.startswith("S ")]
    checker.check(
        "retained census domain, row uniqueness and totals",
        len(rows) == 115
        and len({m for m, _, _ in rows}) == 115
        and all(2**27 < m <= 2**28 and flag in (0, 1) for m, _, flag in rows)
        and lines[-1] == "T 115 57"
        and sum(flag for _, _, flag in rows) == 57,
    )
    if args.quick:
        print("QUICK: completeness of the retained 115 rows is not rerun.")
    else:
        executable = OUTPUT / "census"
        subprocess.run(
            ["cc", "-O3", "-std=c11", str(CENSUS / "census.c"), "-o", str(executable)],
            check=True,
        )
        result = subprocess.run([str(executable)], check=True, capture_output=True)
        checker.check("complete interval census matches every retained row", result.stdout == asset.read_bytes())
    checker.check(
        "Python-integer replay of all retained census states and flags",
        all(
            (lambda data: data[0][231] == height and data[3] > 231 and int(data[3] > 259) == flag)(
                orbit(m, 259)
            )
            for m, height, flag in rows
        ),
    )

    checker.check("integer-grid enclosures contain exact rational recursion", grid_tests() == 1377)
    w22 = window(16, 6, 22)
    checker.check(
        "N=16 H=22 exact mass, defect and zero pair variation",
        (w22["S"], w22["C"], w22["terms"]) == (2, 2, 26)
        and enclosure(w22, "mu") == (F(5199, 8192),) * 2
        and F(w22["mu0"]) == F(5199, 8192)
        and enclosure(w22, "defect") == (F(11185, 8192),) * 2
        and enclosure(w22, "pair_variation") == (F(0), F(0)),
    )
    w55 = window(16, 6, 55)
    terms55 = json.loads((OUTPUT / "window_16_6_55.json").read_text())["terms"]
    checker.check(
        "N=16 H=55 certified reference and strictly negative conductor correction",
        (w55["S"], w55["C"], w55["terms"]) == (2, 2, 91)
        and F(w55["mu0"]) == F(3035157975289, 2**46)
        and enclosure(w55, "mu") == (F(6696702542651, 2**47), F(1677723587855, 2**45))
        and enclosure(w55, "carry") == (-F(320289200421, 2**46), -F(626386592073, 2**47)),
    )
    checker.check(
        "all H=55 immediate partners have the homogeneous sum, distinct from the defect",
        enclosure(w55, "partner_sum") == (F(137702330380039, 2**46),) * 2
        and w55["exact_partner_certificates"] == 89
        and all(tuple(F(x) for x in term["partner_D"]["exact"]) == (F(term["far_D"]),) * 2 for term in terms55)
        and enclosure(w55, "defect")[1] < enclosure(w55, "partner_sum")[0],
    )
    w259 = window(2**27, 231, 259, [m for m, _, _ in rows])
    checker.check(
        "full 115/57 window has exact masses and 2044 zero-variation terms",
        (w259["S"], w259["C"], w259["terms"], w259["exact_partner_certificates"])
        == (57, 57, 2044, 2044)
        and enclosure(w259, "mu") == (F(6906937107, 2**27),) * 2
        and F(w259["mu0"]) == F(6906937107, 2**27)
        and enclosure(w259, "defect") == (F(743473389, 2**27),) * 2
        and enclosure(w259, "pair_variation") == (F(0), F(0)),
    )

    boundaries = sbp()
    checker.check(
        "1272 complete cylinder identities and nonzero arbitrary-cut boundary",
        boundaries["cylinder_identities"] == 1272
        and boundaries["arbitrary_cut_boundary_test"]
        == {"N": 16, "t": 0, "H": 8, "u": 1, "lhs": "-85/128", "variation": "-3/128", "entry": "-41/64"},
    )
    control_rows = controls()
    checker.check(
        "time-entry masses retain both selected starts",
        control_rows[0]["time_entry_masses"] == {"10": "893/2048", "8": "1627/8192"},
    )
    expected = [
        (1, 1, "19/256", "15/128", "237/256", "11/256"),
        (2, 1, "375/256", "329/256", "137/256", "105/128"),
        (2, 1, "2899/2048", "5259/4096", "1197/2048", "3557/4096"),
    ]
    checker.check(
        "both controls retain the exact actual and homogeneous telescopes",
        [tuple(row[key] for key in ("S", "C", "mu", "mu0", "signed", "carry")) for row in control_rows[1:]]
        == expected,
    )
    checker.check(
        "control cycle itineraries and first coefficient dips",
        orbit(5, 6, 3, -1)[0] == [5, 7, 10, 5, 7, 10, 5]
        and orbit(13, 7, 5, 1)[0] == [13, 33, 83, 208, 104, 52, 26, 13]
        and orbit(13, 7, 5, 1)[4] == 7,
    )
    arithmetic = centers()
    checker.check(
        "center payments and signed prefix lattice tests",
        [row["min_center_payment"][0] for row in arithmetic["rational_centers"]] == [1, 1, 11, 1261, 124469]
        and arithmetic["center_payment_increase_at_27"] == [(3, 31, 1, 4), (4, 47, 1, 20)]
        and len(arithmetic["signed_prefix_lattice"]) == 10,
    )
    checker.check(
        "formal expanding aperiodic word fails fixed-source parity",
        arithmetic["aperiodic_formal_control"]["word_length"] == 710
        and arithmetic["aperiodic_formal_control"]["first_parity_violation_from_3"] == (3, "4", 1),
    )
    (OUTPUT / "arithmetic_tests.json").write_text(
        json.dumps({"boundaries": boundaries, "controls": control_rows, "arithmetic": arithmetic}, indent=2) + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
