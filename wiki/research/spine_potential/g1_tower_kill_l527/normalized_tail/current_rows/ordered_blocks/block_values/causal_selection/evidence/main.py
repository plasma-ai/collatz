"""Finite exact checks for causal primitive selection and its precise limits.

Run from the repository root with uv run --no-sync python <this path>.
Full default domain is stated in evidence/_index.md; no reduced mode.
Uses standard-library integers/Fraction and python-flint exact rationals.
Outputs are disposable. Infinite conclusions use the accompanying proofs.
"""
from pathlib import Path
import json
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from common import CHECKER, OUTPUT, check
import balanced_word
import calibration
import contact
import deep_plateau
import pd_closure
import plateau
import primitive
import rank_scope
import saturation
import selector_examples
import unit_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print('Checking signed price, functional equations and saturation', flush=True)
    results = dict(signed=calibration.signed_counterexample(),
                   word_series=calibration.q_equation())
    results['finite_saturation'] = [calibration.triple(2**k-1, cuts)
        for k, cuts in ((24, [0,33,113]), (28, [32,129,139]),
                        (40, [45,138,141]), (64, [148,295,301]))]
    results['primitive_saturation'] = [saturation.replay(k) for k in (6,4102,8198)]
    print('Checking separate contacted family and causal primitive pins', flush=True)
    results['contact'] = [contact.case(a,eta,g) for a,eta in ((3,1),(3,-1),(5,1))
        for g in (2,4,8,16,32,64,128)]
    results['contact_rank_scope'] = rank_scope.run()
    pins = []
    for seed,a,eta in ((27,3,1),(183,3,1),(36633,3,1),(2**64-1,3,1),
                       (17,3,-1),(7,5,1)):
        rows = primitive.run(seed,a,eta)
        check(len(rows)==14, 'fourteen declared causal windows for each bank')
        pins.extend(rows)
    results['primitive_pins'] = pins
    print('Checking completed-witness counterfamilies and symbolic pd closure', flush=True)
    results['ray_calibration'] = [plateau.run(k) for k in (12,4108)]
    results['all_depth'] = [deep_plateau.run(d) for d in (3,4,5,6,10,20,50,100)]
    results['symbolic_closure'] = [pd_closure.run(d) for d in (3,4,5,10,20,100)]
    results['first_witness'] = selector_examples.run()
    print('Checking complete unit-value minima and cumulative transport', flush=True)
    unit_checks.run()
    print('Checking full formal word, real envelope and exact widths', flush=True)
    balanced_word.run()
    (OUTPUT / 'checks.json').write_text(json.dumps(results, indent=2, default=str)+'\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
