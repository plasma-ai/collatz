"""Exact source transfer, tail payment, adaptive blocks and phase products.

Checks 1550 arithmetic-progression lifts and three multiplicity panels,
384 reconstructed tails, prescribed resonant valuations, seven payment
progressions, signed occupation identities at 24 horizons, 18 adaptive-block
sources, the complete three-block counterexample, seven symbolic nested
sources, five expanded models, 8046 form products, every grouping in the
tested dimensions 2,3,5,8, four large unpaid tails and six adjacent D/P pairs.
All decisions use integers and Fraction. The control cycles are retained.

Requires Python and the repository Checker. Full and --quick have the same
domain, normally under five seconds. The exact witness inputs are in assets;
helpers and original-source constructors are in the sibling exits/util.
No private path, cached output or asymptotic numerical inference is used.
The Subspace Theorem and its infinite consequences require the written proofs.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

EVIDENCE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(EVIDENCE_DIR.parent / 'exits'))
from util import bitlength_blocks, phase_budgets, source_transfer
from util.common import bind, require


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    bind(checker)
    witnesses = json.loads((EVIDENCE_DIR / 'assets/counterexamples.json').read_text())
    report = {
        'ap_lifts': source_transfer.ap_checks(),
        'r2_tails': source_transfer.r2_checks(),
        'full_vectors': source_transfer.vector_checks(),
        'payment_cones': source_transfer.payment_checks(),
    }
    require(report['ap_lifts']['literal_checks'] == 1550, 'full AP domain')
    require(
        report['payment_cones']['progressions'] == witnesses['payment_progressions'],
        'retained exact payment seeds and steps',
    )
    require(
        report['payment_cones']['desc_cost_counterexample']
        == witnesses['descent_clock'],
        'retained first-descent witness',
    )
    blocks = bitlength_blocks.run()
    require(len(blocks['r2']) == 18, 'full adaptive-block domain')
    witness = next(row for row in blocks['r2'] if row['J'] == 4096 and row['lift'] == 1)
    require(
        witness == witnesses['three_block'], 'retained full original and block witness'
    )
    require(
        blocks['three_block_counterexample_path'] == witnesses['three_block_path'],
        'retained literal and quotient clocks',
    )
    phases = phase_budgets.run(blocks)
    require(
        [
            {'J': row['J'], 't': row['t']}
            for row in phases['nested']['actual_symbolic_sources']
        ]
        == witnesses['nested_exponents'],
        'retained exact symbolic exponents',
    )
    require(
        phases['actual_block_panels']['exact_form_products'] == 8046,
        'full phase domain',
    )
    report.update(blocks=blocks, phases=phases)
    out = EVIDENCE_DIR / 'output'
    out.mkdir(exist_ok=True)
    (out / 'checks.json').write_text(json.dumps(report, indent=2, default=str) + '\n')
    print('Exact source, valuation, counterexample and form-product checks completed.')
    print('Scope: finite falsification checks; growing-burst occupation remains open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
