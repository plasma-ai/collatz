"""Exact evidence for native boundary occupation and its restricted repairs.

From repository root:
  uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py

Default: full anchor reduction through 2**60015, run constants and basin through
304641, all six fixed-jump divisor lists, the complete finite ends of both
single-letter obstructions, and the stated offset/sign/multiplier controls.
Uses Python integers and Fraction, and the repository Checker; about 2 minutes
on a modern workstation, one process at a time. No source PDFs or network.
--quick omits the all-scale anchor enumeration and the two largest jumps and
therefore does not certify those claims. Published bounds and analytic
reductions are premises to read in the proof pages, not certified by this code.
"""

from pathlib import Path
import json
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    base = Path(__file__).resolve().parent
    jobs = [
        ('exact_anchor_cap', []),
        ('anchors', ['100' if args.quick else '60015']),
        ('t1_constants', []),
        ('mixed_71_certificate', []),
        ('repair_graph', []),
        ('denominator_supplier', []),
        ('mean_attachment', []),
        ('unrestricted_attachment', []),
        ('supply_probes', []),
        (
            'jump_guards',
            ['8,5', '19,12', '65,41', '84,53']
            + ([] if args.quick else ['485,306', '1054,665']),
        ),
        ('jump_guard_crosscheck', []),
        ('block_slide_gap', []),
        ('dual_slide_probe', []),
        ('word_trades', []),
        ('block_slides', []),
        ('homogeneous_trades', []),
    ]
    if args.quick:
        print(
            'REDUCED COVERAGE: all-scale anchor and largest jump certificates omitted'
        )
    for name, argv in jobs:
        completed = subprocess.run(
            [sys.executable, str(base / 'util' / (name + '.py')), *argv],
            capture_output=True,
            text=True,
            check=False,
            timeout=600,
        )
        if not checker.check(
            name, completed.returncode == 0, completed.stdout + completed.stderr
        ):
            return checker.finish()

    def output(name):
        return json.loads((base / 'output' / (name + '.json')).read_text())

    guards = output('jump_guards')
    expected = {
        (8, 5): (248167, 4904),
        (19, 12): (949, 10799),
        (65, 41): (0, 0),
        (84, 53): (0, 0),
        (485, 306): (0, 0),
        (1054, 665): (0, 0),
    }
    checker.check(
        'complete fixed-jump counts',
        all(
            (v['guards'], v['max_min']) == expected[v['h'], v['k']]
            and v['above_floor'] == 0
            for v in guards
        )
        and len(guards) == (4 if args.quick else 6),
    )
    graphs = output('repair_graph')
    expect_graph = {
        (3, 71, 3985): (False, False, False),
        (3, 1753, 6431): (False, False, False),
        (3, 5, 19): (True, True, True),
        (3, -1, 17): (False, False, False),
        (3, -1, 5): (True, True, True),
        (5, 1, 13): (False, True, True),
        (5, 1, 17): (False, False, False),
    }
    modes = ['numerator', 'bidivisor', 'denominator']
    checker.check(
        'complete clock graph controls',
        len(graphs) == 21
        and all(
            v['walk']
            == expect_graph[v['a'], v['q'], v['start']][modes.index(v['mode'])]
            for v in graphs
        ),
    )
    supply = output('denominator_supplier')
    checker.check(
        'all cycles below offset source caps',
        [(r['q'], r['cycles'], len(r['successes'])) for r in supply]
        == [(71, 3, 1), (1753, 1, 0)],
    )
    trades = output('word_trades')
    special = next(r for r in trades if (r['a'], r['q'], r['x0']) == (3, 1753, 6431))
    checker.check(
        'smaller entrance fails whole-height descent',
        special['maximum'] == 25868
        and sorted((r['seed'], r['maximum']) for r in special['integral'])
        == [(6323, 26210), (6559, 26354), (6575, 26354), (20534, 26210)]
        and not special['descents'],
    )
    blocks = output('homogeneous_trades')
    expected_blocks = [
        (48, 0),
        (34, 0),
        (12, 12),
        (66, 0),
        (4, 4),
        (28, 0),
        (24, 16),
        (12, 6),
    ]
    checker.check(
        'coupled block payment controls',
        [(r['block_pairs'], r['integral']) for r in blocks] == expected_blocks,
    )
    slides = output('block_slides')
    checker.check(
        'positive control descents',
        any(r['descents'] for r in trades if r['q'] == 5)
        and any(v['strict'] for r in slides if r['a'] == 5 for v in r['cycles']),
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
