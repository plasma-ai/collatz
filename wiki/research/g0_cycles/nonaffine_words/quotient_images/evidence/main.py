"""Author evidence for L2798-L2802 and the stated scope counterexamples.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/quotient_images/evidence/main.py

Exact integers and fractions only. Both modes check all 31 retained literal
certificates, the declared residue boxes, the complete forcing-295 all-scale
census, the exact-denominator-14303 minimum, and the content repair. Expected
runtime is under two minutes in the author check. The extension checks the
terminal and anchoring controls, the context graphs and 138 guarded four-state
samples. No finite test proves ordinary coverage.
"""

from __future__ import annotations

import contextlib
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util import (
    block_anchors,
    changed,
    content,
    context_states,
    contracting_states,
    long_run_component,
    quotient,
    scale_scan,
    scope,
    seven_fold,
    windows,
)

from tools import Checker, evidence_parser

ROOT = Path(__file__).parent


def verify(row):
    need = changed.need
    w, f = tuple(row['source']), tuple(row['target'])
    m, d, p, q, radius = (row[k] for k in ('m', 'd', 'p', 'q', 'radius'))
    need(p > 0 and p % 2 == 1 and q >= 2 and radius >= 0, 'parameter domain')
    xs, ys = changed.cycle(w, m, d), changed.cycle(f, m, d)
    pp, qq = changed.gauge(w, xs)
    need(xs == tuple(map(F, row.get('source_values', xs))), 'source fixed values')
    need(ys == tuple(map(F, row['target_values'])), 'target literal fixed values')
    need(all(e >= 1 for e in w + f), 'positive literal exponents')
    need(
        all(
            quotient.oddstep(xs[i], m, d) == (xs[(i + 1) % len(xs)], w[i])
            for i in range(len(xs))
        ),
        'exact source valuations',
    )
    need(
        tuple(row['source_p']) == pp and tuple(map(F, row['source_q'])) == qq,
        'canonical source coordinates',
    )
    need(len(set(xs)) == len(w) and len(set(ys)) == len(f), 'primitive periods')
    need(all(x * xs[0] > 0 for x in xs + ys), 'whole sign condition')
    need((len(ys), max(map(abs, ys))) < (len(xs), max(map(abs, xs))), 'original rank')
    need(
        (row['original_rank'][0], F(row['original_rank'][1]))
        == (len(xs), max(map(abs, xs))),
        'saved original rank',
    )
    need(
        (row['target_rank'][0], F(row['target_rank'][1]))
        == (len(ys), max(map(abs, ys))),
        'saved target rank',
    )
    if m == 3 and abs(d) == 1:
        need(not (len(ys) == 1 and abs(ys[0]) == 1), 'nontrivial unit target')
    indices = row['source_indices']
    need(len(indices) == len(ys) and len(set(indices)) == len(ys), 'embedding size')
    need(len(row['selected_residues']) == len(ys), 'every target residue retained')
    need(all(0 <= i < len(xs) for i in indices), 'embedding domain')
    if len(ys) > 1:
        need(
            sum(
                (indices[(j + 1) % len(ys)] - indices[j]) % len(xs)
                for j in range(len(ys))
            )
            == len(xs),
            'one cyclic source subsequence',
        )
    b0 = xs[0].denominator // gcd(xs[0].denominator, p)
    need(gcd(q, b0) == 1, 'residue domain after full cancellation')
    for i, residue, y in zip(indices, row['selected_residues'], ys):
        residue = F(residue)
        z = p * qq[i]
        r0 = z.numerator * pow(z.denominator, -1, q) % q
        if 2 * r0 >= q:
            r0 -= q
        lift = (residue - r0) / q
        need(lift.denominator == 1 and abs(lift) <= radius, 'admitted integer lift')
        v = (z - residue) / q
        power = quotient.lowbit_fraction(v)
        need(power is not None and v / power == y, 'oddpart target row')
        need((q * power * y + residue) / (p * pp[i]) == xs[i], 'decorated inverse')
        need(y.denominator == b0, 'entire reduced target denominator')
    need(tuple(row['conductors']) == (xs[0].denominator, b0), 'conductor witness')


def certificates(check):
    rows = json.loads((ROOT / 'assets' / 'controls.json').read_text())
    check.check('31 retained exact certificates', len(rows) == 31)
    for row in rows:
        verify(row)
        bad = dict(row, selected_residues=list(row['selected_residues']))
        bad['selected_residues'][0] = str(F(bad['selected_residues'][0]) + 1)
        rejected = False
        try:
            verify(bad)
        except AssertionError:
            rejected = True
        check.check(row['label'] + ': wrong residue rejected', rejected)

    anchors = json.loads((ROOT / 'assets' / 'anchor_rows.json').read_text())
    check.check('two retained adaptive anchor certificates', len(anchors) == 2)
    for row in anchors:
        verify(row)
        bad = dict(row, selected_residues=list(row['selected_residues']))
        bad['selected_residues'][0] = str(F(bad['selected_residues'][0]) + 1)
        rejected = False
        try:
            verify(bad)
        except AssertionError:
            rejected = True
        check.check(f'anchor p={row["p"]}: wrong residue rejected', rejected)


def main():
    evidence_parser(
        'Check literal quotient images and exact coverage controls.'
    ).parse_args()
    check = Checker()
    certificates(check)
    output = ROOT / 'output'
    output.mkdir(exist_ok=True)
    legs = [
        ('two-phase fixed-point constraints', changed.first_test),
        ('splice and presented/primitive distinction', scope.splice_and_period),
        ('all exponent totals for denominator 14303', scope.orphan),
        ('complete bounded scale cells and local continuation failure', scale_scan.run),
        ('complete all-scale forcing census and sharp errors', windows.run),
        ('source-only adaptive search and content normalization', content.run),
        (
            'terminal census, exact block windows and adaptive anchors',
            block_anchors.main,
        ),
        ('seven-normalizer identities and full-conductor obstruction', seven_fold.main),
        ('pointwise contraction graph and retained failures', contracting_states.main),
        (
            'context-state components and complete declared rejections',
            context_states.main,
        ),
        (
            'four-state identities, mixed-block samples and exact rows',
            long_run_component.main,
        ),
    ]
    legs += [
        (f'centered-residue box R={r}', lambda r=r: quotient.run(r)) for r in (0, 1, 3)
    ]
    with (output / 'checks.txt').open('w') as stream:
        for label, run in legs:
            with contextlib.redirect_stdout(stream):
                run()
            check.check(label, True)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
