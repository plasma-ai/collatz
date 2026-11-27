"""Exact evidence for three-ascent residue energy, finite slices and controls.

All declared finite domains run by default. No output or prior result is read.
The infinite statements have prose proofs; the two remaining uniform source
inequalities are open. Execute from the repository root with python -O.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import branches, cone, core, energy_controls, initial, bit_family, records


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    for label, module in (
        ('complete counterexample cone for first run at most 32', cone),
        ('3686400 initial energy states and 2592 binary extensions', initial),
        ('991232 base residues, exact tail valuations and literal paths', core),
        ('203840 first-run transitions and 320000 actual small sources', branches),
        ('13 lifted members of the infinite one-bit counterexample family', bit_family),
        ('exact growing-energy witnesses and native offset-five control', energy_controls),
        ('record-count criterion and eight native control cycles', records),
    ):
        try:
            results[label] = module.check()
            checker.check(label, True)
        except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
            checker.check(label, False, str(exc))
    output = Path(__file__).resolve().parent / 'output'
    try:
        output.mkdir(exist_ok=True)
        (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    except OSError as exc:
        checker.check('write diagnostic output', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
