"""Check complete finite source entries, paid AP preludes and variable blocks.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick run the same full exact check, normally under one minute
and below 1 GiB. Requires Python and the repository tools package only.
Every source in the three justified finite pools is explicitly resolved;
unclosed paths fail. These finite domains do not prove universal first entry.
The general source-mass and variable-block identities use the written proof.
"""

from tools import Checker, evidence_parser
from util.ap_cost import run as ap_cost
from util.first_entry import run as first_entry
from util.variable_blocks import run as variable_blocks


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    rows = first_entry()
    checker.check("complete finite pools retain exact first-entry times",
                  [r["first_gain"] for r in rows] == [59, 56, 7])
    checker.check("all gaining source entries in the specified pools",
                  [[h["source"] for h in r["gaining_first_entries"]] for r in rows]
                  == [[15, 23], [23], [703, 937, 1055, 1249, 1406, 1407]])
    ap = ap_cost()
    checker.check("six full-guard AP preludes and the original-27 tie at 31",
                  len(ap["base_seven"]) == 6
                  and ap["original_27_tie_at_31"]["source"] == 27
                  and ap["original_27_tie_at_31"]["gamma"] == "1")
    variable = variable_blocks()
    checker.check("actual variable-block and fixed-period source guard",
                  variable["variable_witness"]["guard_numerator"] == 48128
                  and len(variable["blocks"]) == 5
                  and len(variable["period_tests"]) == 5)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
