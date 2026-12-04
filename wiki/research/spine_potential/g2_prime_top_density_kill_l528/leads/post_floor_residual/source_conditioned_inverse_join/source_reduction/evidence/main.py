"""Check conditioned first arrivals and exact real/2-adic/ceiling bridges.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/evidence/main.py
Full and quick modes coincide; expected under one minute and 1 GiB.
Uses exact integers and Fraction, the standard library, tools.Checker
and L6074's optimization-immune local guards. Checks all GE words through
eight blocks for the representation identities, every residue modulo 128,
and the full surplus-seven first-arrival covers of 000 and 100.
The finite inverse search is compared with literal enumeration at small caps.
It also tests all 1024 ten-block GE words at the original odd-count cap.
No finite cover is used to assert a physical-height or infinite escape bound.
"""

import json
import sys
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
sys.path.insert(0, str(ROOT / "wiki/theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence/util"))
sys.path.insert(0, str(HERE / "util"))
import check_bridges
import first_hit
from surplus_cover import gain, prefix_data, BLOCKS
from support import checks


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    bridges = check_bridges.main()
    fixed_count_nodes = 0
    fixed_count_hits = []
    for pattern in product((0, 1), repeat=10):
        word = "".join(BLOCKS[i] for i in pattern)
        j, odd, carry = prefix_data(word)[-1]
        residue = carry * pow(2, -j, 3**odd) % 3**odd
        hit, nodes = gain(residue, odd, j, 0)
        fixed_count_nodes += nodes
        if hit is not None:
            fixed_count_hits.append((pattern, hit))
    arrivals = [first_hit.analyze(p, 7) for p in ("000", "100")]
    checker.check("exact finite representation and ceiling checks",
                  bridges["ceiling_blocks_replayed"] == 3586
                  and bridges["reduced_digit_transitions"] == 392)
    checker.check("complete finite inverse oracle comparison",
                  bridges["small_inverse_oracles_compared"] == 754)
    checker.check("finite original-count screen over all 1024 ten-block words",
                  not fixed_count_hits and fixed_count_nodes == 31149984)
    expected = [[(0, 1013), (1, 15), (4, 49), (8, 1), (11, 1)],
                [(0, 1013), (1, 15), (5, 49)]]
    checker.check("disjoint first arrivals with time zero retained",
                  [[(r["j"], r["new"]) for r in a["rows"] if r["new"]]
                   for a in arrivals] == expected)
    checker.check("exact uncovered classes", [len(a["uncovered"]) for a in arrivals]
                  == [1108, 1110])
    row = arrivals[0]["rows"][11]["heads"][0]
    checker.check("physical CRT witness and its whole incoming conductor",
                  (row["residue"], row["ternary_modulus"],
                   row["least_positive_CRT_source"], row["donor"], row["endpoint"],
                   row["head"])
                  == (1092, 2187, 3441243, 3222527, 11024417,
                      "1111111111010101001100"))
    checker.check("every local guard survives optimization", checks.passed)
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps({
        "bridges": bridges, "first_arrivals": arrivals,
        "ten_block_original_count_nodes": fixed_count_nodes,
    }, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
