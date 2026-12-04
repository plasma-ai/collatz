"""Exact author evidence for L9652--L9659 and source transfer.

Checks the complete local counterexample; every odd coefficient case in the
compressed shadow reduction; source closure, original numerators and literal
costs; all 1962 small primitive thin two-block parameters; one-block gaps
through length 4000; calibrations and the four complete native control cycles.
Also checks run identities and all 289 mixed defects on the local word.
Reconstructs the 971-letter crude-supplier counterexample and repeats its
complete compressed bounded-coefficient decision. Checks signed cuts,
winding, zero relations, dual-carry fibres and costs, native controls,
matching windows, backward descent and local realization fixtures.
Uses only integer/rational arithmetic and the standard library plus tools.
The full default run takes about two minutes. It does not prove universal source
selection, validate the external logarithm theorem, or verify L526.
"""

import sys
from pathlib import Path
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checks import CHECKER
from locality import run as locality
from shadow import run as shadow
from families import run as families
from transport import run as transport
from transfer_tests import run as transfer_tests
from signed_cuts import run as signed_cuts
from zero_fibre import run as zero_fibre
from dual_carries import run as dual_carries
from descent_tests import run as descent_tests


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    locality()
    shadow()
    families()
    transport()
    transfer_tests()
    signed_cuts()
    zero_fibre()
    dual_carries()
    descent_tests()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
