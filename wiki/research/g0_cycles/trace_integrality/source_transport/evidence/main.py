"""Full exact evidence for shared-window limits and signed sparse transport.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py

Default: complete declared finite domains and all retained witnesses, using
Python integers/fractions and tools.Checker. Expected runtime below five
minutes, memory below four GiB. Written proofs, not these censuses, carry
the universal claims. This is author evidence, not independent review.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    averages,
    block_family,
    blocks,
    cyclotomic,
    dyadic,
    families,
    near,
    products,
    quotients,
    rank_samples,
    residual,
    traces,
    twisted,
)
from util.common import CHECKER, controls, need

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    expected = json.loads((HERE / 'assets/finite_counts.json').read_text())
    controls()
    # Every producer executes unconditionally before its output is consumed.
    # No previous output or success banner supplies any obligation.
    modules = (
        blocks,
        block_family,
        residual,
        dyadic,
        quotients,
        traces,
        cyclotomic,
        rank_samples,
        twisted,
        families,
        averages,
        near,
        products,
    )
    for module in modules:
        name = module.__name__.rsplit('.', 1)[-1]
        module.main()
        data = json.loads((out / (name + '.json')).read_text())
        if name in expected:
            if name == 'residual':
                need(
                    {k: data[k] for k in expected[name]} == expected[name],
                    'fixed-residual exact bounds and finite domains',
                )
            elif name == 'block_family':
                need(
                    data == expected[name],
                    'complete retained unbounded-family instances',
                )
            else:
                need(data['stats'] == expected[name], name + ' complete finite counts')
        print('Completed', name, flush=True)
    family = json.loads((out / 'families.json').read_text())
    average = json.loads((out / 'averages.json').read_text())
    double = json.loads((out / 'products.json').read_text())
    old = {
        tuple(r['e'])
        for r in family['rows'] + average['rows']
        if r['unit'] and r['lower']
    }
    new = {tuple(r['e']) for r in double['rows'] if r['unit'] and r['lower']}
    need(new <= old, 'two signed factors add no sources to the tested union')
    previous_pairs = {
        (tuple(r['e']), tuple(r['v']))
        for r in family['rows'] + average['rows']
        if r['unit'] and r['lower']
    }
    double_pairs = {
        (tuple(r['e']), tuple(r['v']))
        for r in double['rows']
        if r['unit'] and r['lower']
    }
    need(
        len(double_pairs - previous_pairs) == 21,
        'twenty-one additional exact source-target pairs',
    )
    source = (1, 2, 1, 2, 1, 2, 1, 5)
    target = (1, 4, 1, 3, 1, 1, 1, 3)
    witnesses = [
        r for r in family['rows'] if tuple(r['e']) == source and tuple(r['v']) == target
    ]
    need(
        any(
            r['b'] == 26207
            and r['full_D_unit']
            and r['integral']
            and r['source_max'] == '122731'
            and r['target_max'] == '124291'
            and r['amplitudes'] == ['4/7', '0', '-4/7', '0', '4/7', '0', '3/7', '0']
            for r in witnesses
        ),
        'explicit integral counterexample to unconditional signed decrease',
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
