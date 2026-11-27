"""Exact source-preserving short chains and renewal occupation.

Checks the eleven short-chain parameters 2,3,4,8,16,32,64,128,512,1024,4096;
the full 86-letter affine prefix certificate; primitive grouped products;
the specified 4186-bit conditional window; five two-chain renewals; the
partial inverse on reserves 2..15 and units below 4000 and all images below
250000; six long words with three source lifts and their parent words;
eight unpaid guard complements; exact lifted-mass bounds; four native
control cycles; and a complementary five-letter return with its exact inverse
on reserves 2..15, units below 4000, and images below 250000, together with
one full original return of reserves 32,33. Sources and certificates are in assets. Decisions use exact
integers and Fraction; printed floating ratios are diagnostics, not evidence
for asymptotic conclusions. Both full and --quick run this same domain.

Dependencies: repository Checker and sibling exits/util source constructors.
Expected runtime: under ten seconds. The infinite claims require the written
proofs. All inputs are retained at repository-relative paths.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.path.insert(0, str(HERE.parent / 'exits'))
from util.common import bind, require
from util import source_transfer as a
import short_chains
import renewal_forest
import complement_return


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    bind(checker)
    inputs = json.loads((HERE / 'assets/original_sources.json').read_text())['r2']
    require({(row['J'], row['lift']) for row in inputs}
            == {(j, k) for j in (64, 128) for k in (0, 1, 7)} | {(4096, 1)},
            'exact retained original-source domain')
    pars = a.r2_parameters(1, 1, 4)
    for row in inputs:
        w, J = int(row['w']), row['J']
        v, rem = divmod(2 ** (J + 1) * w - 1, 81)
        require(rem == 0, 'integral retained valuation source')
        n, *_ = a.r2_rebuild(1, 1, 4, v, pars)
        require(n == int(row['source']), 'retained source independently reconstructed')
    held = json.loads((HERE / 'assets/witnesses.json').read_text())
    short = short_chains.run()
    forest = renewal_forest.run()
    complement = complement_return.run()
    require(short['prefix_profile'] == held['prefix_certificate'], 'whole prefix certificate')
    require(short['conditional_group_test'] == held['conditional_group_window'],
            'exact conditional grouped-product window')
    actual = [{k: row[k] for k in
               ('reserves', 'source_lift', 'source', 'R', 'companion', 'source_step', 'least_R')}
              for row in forest['words']]
    require(actual == held['renewal_sources'], 'all retained original renewal sources')
    require(complement['original'] == held['complementary_original'],
            'retained complementary return original')
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'checks.json').write_text(json.dumps(
        {'short_chains': short, 'forest': forest, 'complement': complement}, indent=2) + '\n')
    print('Scope: exact finite source and valuation checks; least-source occupation remains open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
