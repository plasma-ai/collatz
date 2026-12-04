"""Check finite-source renewal identities and their exact repair controls.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence/main.py
Full and quick modes coincide; expected under one minute and 1 GiB.
Uses exact integers, Fraction, and the retained L6071 Q(sqrt(2)) helper.
Checks every word through length eight at integer boundaries 0..24,
crossings for sources 1..1024, all-length count-four renewal pieces,
three exact ceiling cutoffs, two-window interval identities, four
two-block realizers, and selected full guarded unequal-head controls.
Floating values are display only. No uniform occupation or integer
GE exclusion is inferred from the finite checks.
"""

import importlib.util
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    spec = importlib.util.spec_from_file_location(
        "renewal_checks", HERE / "util" / "renewal_checks.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.main()
    checker.check(
        "complete word and finite-source boundary domain",
        result["finite_source_word_boundary_checks"] == 12775,
    )
    checker.check("canonical crossing domain", result["crossing_sources"] == 1024)
    checker.check(
        "exact count-four decomposition at both positive increments",
        [(row["P"], row["B"]) for row in result["exact_renewal"]]
        == [(4, 5), (4, 10)],
    )
    checker.check(
        "ceilings retain the stated ultra-count range",
        result["corrected_linear_cutoffs"] == {"4096": 8, "4616": 9, "65536": 11}
        and result["corrected_27_first_ultra_head"] == (12, 9, 137),
    )
    checker.check(
        "all four GE transitions and exact interval overlap",
        [row["two_block_source"] for row in result["GE_bin"]["transitions"]]
        == [4699, 5211, 15015, 15527]
        and result["GE_bin"]["overlap"] == "52/3105",
    )
    checker.check(
        "unequal early head retains the whole conductor",
        result["unequal_early_head"]["incoming_conductor"] == 3**9
        and result["unequal_early_head"]["Theta"] == "81/64",
    )
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "exact_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
