# evidence: full
"""Replay the matched-horizon counterexample and its mixed-fibre repairs.

Full command: uv run --no-sync python <this file>. Default coverage: both
complete channel horizons, exact coefficient witnesses, two-fibre counts,
native controls, finite groups, source cylinders and dilute tests. Expected
runtime: about 80 minutes, one process at a time. Dependencies: tools,
gmpy2 and NumPy from the repository environment. All decisions use integers;
displayed decimal ratios are not predicates. --quick omits the two full
horizon exclusions but retains every other check, taking a few minutes.
This is author evidence for finite instances, not a universal supplier.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'
WORD = HERE / 'assets/complete_word.json'
CHECKER = Checker()


def require(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)


def read(filename):
    return json.loads((OUTPUT / filename).read_text())


def probe(name, *arguments):
    start = time.monotonic()
    print(f'START {name}', flush=True)
    flags = ['-O'] if sys.flags.optimize else []
    with (OUTPUT / f'{name}.log').open('w') as log:
        result = subprocess.run(
            [
                sys.executable,
                *flags,
                str(HERE / 'util' / f'{name}.py'),
                *map(str, arguments),
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    if result.returncode:
        print((OUTPUT / f'{name}.log').read_text()[-6000:])
    require(
        f'{name}: active checks, {time.monotonic() - start:.1f}s',
        result.returncode == 0,
    )


def main():
    arguments = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    print(f'pid {os.getpid()}', flush=True)
    word = json.loads(WORD.read_text())
    require(
        'complete word domain',
        len(word) == 190537
        and sum(word) == 301994
        and all(type(e) is int and e in (1, 2, 3) for e in word),
    )
    if arguments.quick:
        print('REDUCED COVERAGE: both complete horizon exclusions omitted.', flush=True)
    else:
        probe('full_fast', WORD, 'source_190537')
        probe('full_binary')
        for file, depth in (
            ('full_source_190537.json', 190537),
            ('full_binary_source190537.json', 301994),
        ):
            result = read(file)
            require(
                f'{file}: complete strict-band exclusion',
                result['status'] == 'NO_VISIT_ALL_CHANNELS'
                and result['J'] == depth
                and result['tested'] == 399068
                and result['skipped_shared'] == 176154
                and result['coordinates'] == 287611
                and result['zero_channels'] == 0,
            )
    probe('validation')
    probe('mixed_family')
    for name, depth, massbits in (
        ('source15601', 93, 235),
        ('source190537', 181153, 287917),
    ):
        require(
            f'{name}: mixed visit and compiled costs',
            read(f'mixed_{name}.json')['depth'] == depth
            and read(f'compiled_mixed_{name}.json')['mass_bits'] == massbits,
        )
    probe('two_fibre_mixed')
    for name, zero, near, strict, support, massbits in (
        ('source15601', 385, 68594, 68209, 7, 49),
        ('source190537', 411, 437, 26, 6, 511),
    ):
        result = read(f'two_fibre_{name}.json')
        require(
            f'{name}: exact two-fibre counts and literal costs',
            result['exact_zero_pairs'] == zero
            and result['inclusive_near_pairs'] == near
            and result['strict_nonzero_pairs'] == strict
            and result['support'] == support
            and result['mass_bits'] == massbits,
        )
    probe('point_pair_obstruction')
    result = read('unbounded_pair_obstruction.json')
    require(
        'complete one-channel obstruction',
        result['H'] == '4670029'
        and result['group_size'] == 1296
        and result['single_minimum'] == 5
        and result['pair_minimum'] == 10,
    )
    probe('two_shift_minimum')
    require(
        'both-shift native and degenerate coverage',
        read('two_shift_controls.json')
        == {'native_pairs': 741, 'degenerate_coordinates': 156},
    )
    probe('cylinders_and_collisions')
    require(
        'distinct-function native collisions',
        [
            row['distinct_affine_zero_pairs']
            for row in read('control_collision_types.json')
        ]
        == [10400, 27759, 11249, 13058, 4160],
    )
    require(
        'finite small-source domain',
        read('small_source_mixed.json')
        == {'eligible': 295, 'single': 295, 'pair_only': 0, 'failed': 0},
    )
    probe('cylinder_variants')
    result = read('cylinder_variants.json')
    require(
        'eight fixed-window swaps inside their caps',
        len(result) == 8 and all(row['inside_height_interval'] for row in result),
    )
    probe('cylinder_extremes')
    result = read('cylinder_extremes.json')
    require(
        'both fixed-window caps fail on full reordered words',
        len(result) == 4
        and all(
            row['inside_height_interval'] == (row['order'] == 'ascending')
            for row in result
        ),
    )
    probe('mixed_dilute_and_reanchor')
    result = read('mixed_dilute_and_reanchor.json')
    require(
        'dilute and moving-anchor first tests',
        len(result['oneblock']) == 36
        and result['shadow']['raw_mass_bound_bits'] == 6358930
        and [row['label'] for row in result['reanchor']] == ['q9206', 'q97025']
        and all(row['strict_literal_band'] for row in result['reanchor']),
    )
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
