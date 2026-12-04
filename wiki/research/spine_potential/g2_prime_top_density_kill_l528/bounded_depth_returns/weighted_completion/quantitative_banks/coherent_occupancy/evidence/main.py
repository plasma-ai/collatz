"""Exact evidence for coherent ternary occupancy and its scope limits.

Run: uv run --no-sync python -O <this file> [--outdir PATH].
Default and --quick run the same full suite, normally under three minutes.
Checks include fourth Fourier moments through depth six, all affine AP4
one-digit fibers, all-offset triple cosets, dense actual windows, exact HP
rank, two-sided CRT lifts, and the retained source and transfer controls.
The interval and transfer computations use exact integers and fractions.
The optional spectral outputs are floating diagnostics, never enclosures.
Dependencies are the repository tools and python-flint for existing source
controls. All inputs are literal mathematical fixtures or retained assets;
no private workspace data or cached success is read. Infinite implications
are proved on the owning pages, not inferred from this finite suite.
"""
from __future__ import annotations

import importlib
import json
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True
from util import auxiliary, controls, dense, intervals, local, moments, resonance, spectrum, transfer
from util.checks import CHECK, need

from tools import evidence_parser


def source_controls():
    directory = Path(__file__).resolve().parents[3] / 'evidence/util'
    package = types.ModuleType('coherent_source_controls')
    package.__path__ = [str(directory)]
    sys.modules[package.__name__] = package
    module = importlib.import_module(package.__name__ + '.source_regressions')
    result = module.run()
    need(result['source_filter']['value'] == 52, 'full-digit filter evaluation')
    need(result['source_filter']['primitive'] == [0, 1], 'full-digit complete content')
    need(result['source_filter']['precision'] == 0, 'full-digit primitive precision')
    return result


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    data = {}
    for name, function in [
        ('resonance_models', resonance.run),
        ('auxiliary_source_audits', auxiliary.run),
        ('dense_actual_windows', dense.run),
        ('transfer', transfer.run),
        ('source_scope', controls.run),
        ('six_digit_windows', intervals.run),
        ('three_digit_windows', local.run),
        ('moments', moments.run),
        ('spectral_diagnostics', spectrum.run),
        ('existing_source_controls', source_controls),
    ]:
        data[name] = function()
        print(name + ': complete', flush=True)
    need(
        data['source_scope']['repetition']['source_z']
        == '19932305030914535211302413741624076918186732246173601755682116700',
        'literal positive original witness',
    )
    need(
        data['source_scope']['repetition']['actual_valuation'] == 212,
        'literal witness exact valuation',
    )
    need(
        data['spectral_diagnostics']['exact_period_mean'] == '178655/11337408',
        'six-digit exact period mass',
    )
    need(
        data['spectral_diagnostics']['exact_period_variation'] == 42346,
        'six-digit exact total variation',
    )
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'coherent_occupancy.json').write_text(
            json.dumps(data, indent=2) + '\n'
        )
    return CHECK.finish()


if __name__ == '__main__':
    sys.exit(main())
