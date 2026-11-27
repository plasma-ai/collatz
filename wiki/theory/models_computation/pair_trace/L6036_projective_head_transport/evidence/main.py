"""Check complete projective transport, full guards, and a legal unit escape ray.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick run the same full exact check, normally under one minute
and below 1 GiB. Requires Python and the repository tools package. Reads the
two retained L6035 witnesses by path; no scratch input or cached output.
The universal identities and infinite ray use the written proof. These tests
do not supply a universal incoming gain or prove a Collatz conclusion.
"""

from tools import Checker, evidence_parser
from util.transport import run


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = run()
    checker.check("twelve full-guard complete-head transport cases",
                  len(result["cases"]) == 12)
    row = result["cases"][0]
    checker.check("absolute cap increases while projective costs stay fixed",
                  row["absolute_old_cost"] == "5/3"
                  and row["absolute_new_cost"] == "2")
    ray = result["unit_escape"]
    checker.check("80 legal unit blocks, full word and all intermediate costs",
                  (ray["blocks"], ray["length"], ray["odd_count"],
                   ray["last_source_bits"]) == (80, 506, 80, 383))
    checker.check("minus-map monotonicity sign fails on a literal edge",
                  result["minus_odd_ratios"] == ["1/7", "1/15"])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
