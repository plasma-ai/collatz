"""Exact certificates for L9703--L9706 and their scoped failed repairs.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick have the same coverage. Expected runtime: under one minute.
Dependencies: Python standard library and the repository tools harness.
Checks stay active under python -O. No output files or cached results are read.
The proofs, not finite samples, supply all unbounded parameters. Positive
rational diagnostics are never assertions of ordinary-source coverage.
"""

from tools import evidence_parser
from util import alphabets, controls, mismatch, recurring_slopes
from util import renormalized_pairing, resonant_residue, run_splitting, supported_dual
from util.checks import CHECK


def main():
    evidence_parser(__doc__).parse_args()
    for module in (
        alphabets,
        run_splitting,
        renormalized_pairing,
        resonant_residue,
        mismatch,
        recurring_slopes,
        supported_dual,
        controls,
    ):
        module.run()
        print(f"{module.__name__}: verified")
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
