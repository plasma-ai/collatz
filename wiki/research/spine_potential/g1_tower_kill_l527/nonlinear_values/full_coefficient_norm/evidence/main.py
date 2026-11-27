"""Exact evidence for full coefficient norms and the critical H1 word.

Run from the repository root with uv run --no-sync python <this path>.
Rebuilds all inputs: 465 original-bank comparisons, exhaustive minima through
precision seven, 23 nonlinear kernels with their primitive contents, 17 kernels
with actual numerator costs, 265 literal-lift rechecks, six full polynomial
fiber corrections, 13 aligned squares, and 383 critical-word anchors.
The mathematical proofs establish the infinite claims; these finite tests do
not establish a cofinal H1 supplier. Uses exact integers/rationals and
python-flint with one thread; logarithms are display only. Expected runtime:
a few minutes. Every output is disposable and rebuilt before consumption.
All obligation checks remain active under python -O.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import sys

from util.nonaffine_norms import OUT

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    modules = [
        'realizer_exact',
        'nonaffine_norms',
        'degree_release',
        'summary_checks',
        'critical_word',
        'actual_numerator_norm',
        'actual_square_norm',
        'witness_checks',
    ]
    for name in modules:
        module = importlib.import_module('util.' + name)
        with (OUT / (name + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                module.main()
        print('Reconstructed and checked:', name, flush=True)
    summary = json.loads((OUT / 'witness_checks.json').read_text())
    checker.check(
        'full coefficient lifts and complete block corrections',
        summary['literal_lifts_checked'] == 265
        and summary['survey_kernels'] == 17
        and summary['actual_fiber_corrections'] == 6,
    )
    squares = json.loads((OUT / 'actual_square_norm.json').read_text())
    checker.check('thirteen exact aligned squares', squares['successful_squares'] == 13)
    critical = json.loads((OUT / 'critical_word.json').read_text())
    checker.check('critical word sample domain', critical['anchors_checked'] == 383)
    realizer = json.loads((OUT / 'realizer_exact.json').read_text())
    checker.check(
        'original-bank polynomial/content comparisons',
        realizer['polynomial_content_checks'] == 596,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
