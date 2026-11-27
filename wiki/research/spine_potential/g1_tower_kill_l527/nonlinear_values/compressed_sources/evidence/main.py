"""Exact evidence for local windows and compressed shallow-burst sources.

Run from the repository root with uv run --no-sync python <this path>.
The full check reconstructs 120 local windows, signed integer controls,
six explicit two-phase sources, exact quotients and fixed-prefix transports,
fourteen nonuniform cofactor sources, sixteen coupled linear/quadratic
sources, nine released spaces, six all-circuit spaces, and four weighted
integer reductions. Every source is charged at its literal coefficient norm.
It also checks the signed (3,-2) witness and elementary structural failures.

Inputs are the explicit formulas and fixed parameters in util/. No private
files, network inputs or cached success are consumed. Python integers,
fractions and single-threaded python-flint provide exact arithmetic. Numeric
logs are display summaries only. Runtime is several minutes; products are
written under ignored output/. These finite checks do not prove the infinite
theorems or optimality of any searched source space. Failure guards remain
active with python -O. The owning pages give the separate infinite proofs.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()

    def run(module, function='main', *args):
        target = importlib.import_module('util.' + module)
        with (output / (module + '.txt')).open('a') as log:
            with contextlib.redirect_stdout(log):
                getattr(target, function)(*args)
        print('Checked:', module, args, flush=True)

    for module in (
        'probe',
        'structural',
        'adaptive',
        'signed_glue',
        'glue_witness',
        'determinant',
        'complete_block',
        'compressed_burst',
        'compression_proof_checks',
    ):
        run(module)

    def read(name):
        return json.loads((output / (name + '.json')).read_text())

    def gain(row, cost='U', order='order'):
        g = row['content']
        v = (g & -g).bit_length() - 1
        return Fraction(2 ** (row[order] - v) * g, row[cost])

    def check_floor(label, value, floor):
        checker.check(label, Fraction(2) ** floor <= value < Fraction(2) ** (floor + 1))

    burst = read('compressed_burst')['rows']
    checker.check(
        'six exact degrees and orders',
        [(z['L'], z['T']) for z in burst]
        == [
            (88, 163),
            (280, 500),
            (580, 1021),
            (988, 1726),
            (1504, 2615),
            (2128, 3688),
        ],
    )
    checker.check(
        'six full odd contents',
        [z['content'] for z in burst] == [1, 35, 35, 175, 1225, 1978375],
    )
    for k, (row, floor) in enumerate(zip(burst, (21, 58, 104, 165, 239, 333)), 1):
        check_floor('compressed gain ' + str(k), gain(row), floor)
    glue = read('glue_witness')
    checker.check(
        'signed original-source content', glue[2]['profile']['content'] == 9015
    )
    checker.check(
        'quotient degree and content',
        (glue[3]['quotient']['L'], glue[3]['quotient']['content']) == (112, 3005),
    )
    checker.check(
        'quotient improves signed presentation',
        gain(glue[3]['quotient']) > gain(glue[2]['profile']),
    )

    floors = {
        'TM': [26, 21, -47, -212],
        'sqrt': [31, 32, 51, -165, -411],
        'critical': [31, 53, 12, -131, -404],
    }
    for label, values in floors.items():
        for k, floor in enumerate(values, 1):
            run('heterogeneous_compression', 'attempt', label, 4 * k, k)
            row = read(f'hetero_{label}_{4 * k}_{k}')
            checker.check('nonuniform root guard', row['rootfree'])
            check_floor(f'nonuniform {label} {k}', gain(row['profile']), floor)

    linear_floors = {
        'TM': [-9, -138, -467],
        'sqrt': [-6, -125, -428],
        'critical': [-8, -103, -406],
    }
    quadratic_floors = {'TM': [-63, -304], 'sqrt': [-62, -301], 'critical': [-65, -316]}
    for label in floors:
        for (r, m), floor in zip(((4, 2), (8, 4), (12, 6)), linear_floors[label]):
            run('joint_compression', 'attempt', label, r, m, 1)
            row = read(f'joint_{label}_{r}_{m}_1')
            checker.check('coupled affine root guard', row['rootfree'])
            check_floor('coupled affine gain', gain(row, 'source_cost', 'T'), floor)
        for (r, m), floor in zip(((4, 1), (8, 2)), quadratic_floors[label]):
            run('joint_compression', 'attempt', label, r, m, 2)
            row = read(f'joint_{label}_{r}_{m}_2')
            checker.check('coupled quadratic root guard', row['rootfree'])
            value = gain(row, 'source_cost', 'T')
            checker.check(
                'coupled quadratic per-degree gain',
                Fraction(2) ** (2 * floor) <= value < Fraction(2) ** (2 * floor + 2),
            )
    run('joint_compression', 'attempt', 'linear', 4, 2, 1)

    for label in floors:
        for r, m in ((8, 2), (12, 3), (16, 4)):
            run('released_compression', 'attempt', label, r, m)
            row = read(f'released_{label}_{r}_{m}')
            checker.check('sixteen released candidates', len(row['candidates']) == 16)
        for r, m in ((8, 2), (12, 3)):
            run('circuit_compression', 'attempt', label, r, m)
            row = read(f'circuit_{label}_{r}_{m}')
            checker.check(
                'all-circuit comparison domain',
                len(row['rows']) == (20 if m == 2 else 22),
            )
    for label, bound, covered, floor in (
        ('TM', 1, False, -47),
        ('TM', 1024, False, -56),
        ('sqrt', 1024, True, 43),
        ('critical', 1024, True, 4),
    ):
        run('height_compression', 'attempt', label, 12, 3, bound)
        row = read(f'height_{label}_12_3_{bound}')
        checker.check('finite paid coverage', row['covered'] == covered)
        best = max(gain(z, order='T') for z in row['rows'])
        check_floor('weighted source gain', best, floor)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
