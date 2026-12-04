"""Exact evidence for paid actual-clock carriers and binary repetition.

Run from the repository root with uv run --no-sync python -O <this file>.
Default and --quick run the same full finite suite, normally a few minutes.
Checks: complete six-code correlations on 4374 cells and all extrema;
all sectors of the four-row family; the twelve-row cluster price using
full 3^10590737 and 2^16785921 integers; the high-offset carry witness;
63326 square and 1806 partial repeats; every formal cylinder through
depth 20; literal original-source lifts and retained source controls.
Also checks all affine one-, two- and three-direction digit fibers, the
three-cluster price, seven original twenty-letter lifts and seven forty-letter
extensions with complete squared-argument coefficients, contents and controls.
All theorem inequalities use integers or fractions. Floating values are
diagnostics only. Dependencies: repository tools and python-flint.
Inputs are explicit mathematical fixtures in util/ and the existing
source-regression assets. Optional output is disposable, never a premise.
The general carrier proofs are written arguments, not finite extrapolations.
No all-support estimate or fixed-source exclusion follows from this suite.
"""
from __future__ import annotations

import importlib
import json
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True
from util import (
    binary_scope, cluster, local_carry, pair_beat,
    three_cluster, two_evaluation, vector_beat,
)
from util.checks import CHECK, need

from tools import evidence_parser


def source_controls():
    directory = Path(__file__).resolve().parents[4] / 'evidence/util'
    package = types.ModuleType('paid_carrier_source_controls')
    package.__path__ = [str(directory)]
    sys.modules[package.__name__] = package
    result = importlib.import_module(package.__name__ + '.source_regressions').run()
    need(result['source_filter']['value'] == 52, 'full-digit source-null evaluation')
    need(result['source_filter']['primitive'] == [0, 1], 'full original content')
    need(result['source_filter']['precision'] == 0, 'no false source-null surplus')
    return result


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    data = {}
    for name, function in [
        ('local_carry', local_carry.run),
        ('pair_beat', pair_beat.run),
        ('vector_beat', vector_beat.run),
        ('clusters', cluster.run),
        ('binary_scope', binary_scope.run),
        ('source_controls', source_controls),
        ('three_cluster', three_cluster.run),
        ('two_evaluation', two_evaluation.run),
    ]:
        data[name] = function()
        print(name + ': complete', flush=True)
    need([row['correlation_max'] for row in data['vector_beat']['rows']] ==
         ['2017/39366', '4053295/144551952', '3317/26244', '780365/35901792'],
         'all four stated exact correlation maxima')
    need(data['vector_beat']['uniform_bound'] == '26949679/98415000',
         'stated four-row bound')
    need(data['vector_beat']['strong_bound'] == '90621053/656100000',
         'stated stronger four-row bound')
    need(data['clusters']['U'] == 36710915136 and data['clusters']['h'] == 28,
         'stated twelve-row prices')
    need(data['clusters']['phase_bound'] == '3902376270889/12709329141645',
         'stated twelve-row phase bound')
    need(data['binary_scope']['repetition']['square_cases'] == 63326 and
         data['binary_scope']['repetition']['partial_cases'] == 1806,
         'stated repetition coverage')
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'actual_carriers.json').write_text(json.dumps(data, indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    sys.exit(main())
