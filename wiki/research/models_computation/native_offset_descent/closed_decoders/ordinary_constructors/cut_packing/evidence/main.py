"""Exact author evidence for cut packing, bounded runs and native transients.

From the repository root: uv run --no-sync python
wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/main.py

Checks the 7350 one-state pairs, the spread-512 finite remainder, the
conditional spread-3 finite CF certificate, twenty-run constants, rational
controls, all displayed transient identities and ten ordinary terminal
fixtures, and the complete declared mixed-exit search. Exact integers and
Fractions; gmpy2 only in the held logarithm helper. Usually five minutes,
below 1 GiB. No cached outputs or private files are read or written.
The infinite reductions and the provisional L2921 assumption are prose
obligations; the program does not verify L2921. No quick mode.
"""

from util import controls, flat_entropy, pq_flat_conditional, press_two_run
from util import press_math, press_debt_exit, substitutions
from util.checks import CHECK
from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for function in (
        substitutions.run,
        flat_entropy.run,
        pq_flat_conditional.run,
        press_two_run.main,
        controls.check,
        press_math.main,
        press_debt_exit.main,
    ):
        function()
        print(function.__module__ + ': verified', flush=True)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
