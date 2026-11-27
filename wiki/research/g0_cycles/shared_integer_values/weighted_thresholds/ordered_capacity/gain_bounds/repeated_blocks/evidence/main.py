"""Exact evidence for repeated-block charges, run arithmetic and the coupled diagnostic.

From the repository root run uv run --no-sync python -O followed by this
file's repository-relative path. The default full check reads two explicit
word assets, not cached outputs. It checks the compressed 163586628-letter
witness through its finite reduction, all repeated-block costs, all eligible
three-ascent energies and 270 full adjacent first-cost pairs, the smaller diagnostic, eight native controls,
15871 quotient splits, 6589 run-law states and 2595 positive size states.
Arithmetic uses integers, fractions and certified outward intervals. Expect
seconds to tens of seconds; no expanded long word, external data or Lean is
needed. Prose proofs supply the infinite statements and the compression.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import common, energy, first_cost, junctions, quotients, runlaw, small_word, witness


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    result={}
    for label,module in (
        ('complete local first-cost envelope',first_cost),
        ('native repeated-block charges and the original window witness',common),
        ('all 321 expanding repeats of the small diagnostic and 49 failed windows',small_word),
        ('compressed primitive witness, all windows, repeats, steepness and capacity failure',witness),
        ('complete local source and cofactor energies on the compressed witness',energy),
        ('quotient denominator cancellation and complete endpoint congruences',quotients),
        ('common-endpoint identities and the positive two-descent size estimate',junctions),
        ('exact run logarithms, boundary cases and local realization',runlaw),
    ):
        try:
            result[label]=module.check()
            checker.check(label,True)
        except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError) as exc:
            checker.check(label,False,str(exc))
    output=Path(__file__).resolve().parent/'output'
    try:
        output.mkdir(exist_ok=True)
        (output/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    except OSError as exc:
        checker.check('write diagnostic output',False,str(exc))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
