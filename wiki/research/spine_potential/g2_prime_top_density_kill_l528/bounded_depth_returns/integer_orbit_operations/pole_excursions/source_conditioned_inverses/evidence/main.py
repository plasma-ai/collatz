# evidence: full
"""Replay source-conditioned inverse arithmetic with exact integers/Fractions.

Run: uv run --no-sync python
wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/
integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/main.py
(Join the three path lines.) Default checks every declared case; no quick mode.
Inputs: owned assets/contacts.json and refill_words.json; sibling
ancestor_bridges/evidence/assets/{fixtures,shadow,cycles}.json and
witness_charges/evidence/util/arithmetic.py, including its words.json dependency.
Scope: L8395-L8399, the 175 selected contacts, 2048-center finite test,
acyclic threshold, actual-source detour and inverse optimum through 64 odds,
30 periodic formal shadows, 12 departures, and 16 ordinary quota fixtures.
Universal theorems use the written reductions; this is author evidence only.
Expected runtime: 2-4 minutes, below 4 GiB. Products go only to ignored output/.
"""

import json
import runpy
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def main():
    from checks import CHECKER, need

    evidence_parser(__doc__, quick=False).parse_args()
    (HERE / "output").mkdir(exist_ok=True)
    for module in (
        "check_bridge",
        "contact_gain",
        "automatic_recharge",
        "acyclic_bound",
        "noncycle_endpoint",
        "press_inverse",
        "press_optimize",
        "press_shadow",
        "press_quota",
    ):
        print(f"Checking {module}", flush=True)
        runpy.run_path(str(HERE / "util" / (module + ".py")), run_name="__main__")
    contacts = json.loads((HERE / "output/contact_gain.json").read_text())
    need(len(contacts["rows"]) == 175, "all selected contact inputs replayed")
    need(contacts["summary"]["contracting"] == 57, "57 strict contact ratios")
    need(
        contacts["summary"]["recharged_contracting"] == 58, "58 strict refilled ratios"
    )
    need(
        all(
            row["original_continuation"]["end"] == "divisible_by_3"
            for row in contacts["rows"]
        ),
        "all tested greedy paths stop at a multiple of three",
    )
    walk = json.loads((HERE / "output/press_inverse.json").read_text())
    need(
        (walk["odds"], walk["evens"], walk["final_bits"]) == (4096, 5496, 16108),
        "complete fixed-original detour dimensions",
    )
    need(walk["best"]["gain"] == "59049/16384", "exact detour maximum")
    shadow = json.loads((HERE / "output/press_shadow.json").read_text())
    need(shadow["native_basin_checks"] == 1247, "native basin test coverage")
    departure = shadow["single_even_departures"][9]
    need(
        departure["integer_states"] == 14566 and departure["minimum_integer"] >= 0,
        "complete r=10 nonnegative integer layer",
    )
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
