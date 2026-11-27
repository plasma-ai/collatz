"""Degree-filtered auxiliaries and fully priced original-source evaluations.

Full command: uv run --no-sync python at this path from the repository root.
Checks the existing joint evidence, filtered integer kernels, state pairing,
normal determinants, prime-certified rows, nonlinear specialization and two
retained source-zero quadratics. Python integers, Fraction and python-flint;
deterministic, one CPU, normally a few minutes. No quick subset. Generated
digits beyond a held original prefix are explicitly formal calibration.
No unbounded height estimate, ordinary-source exclusion or H2 cover is checked.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def declared_coverage(results):
    """Check the reported finite domains against freshly generated results."""

    def read(name):
        return json.loads((results / f'{name}.json').read_text())

    filtration = read('filtration')
    prime = read('prime_rows')
    determinants = read('state_determinants')
    nonlinear = read('nonlinear_rows')
    expected = [
        ('Thue_Morse', 50, 29),
        ('lcg_1', 86, 44),
        ('T1_1', 88, 0),
        ('GE_bin_root18', 7, 0),
        ('literal_9_8', 3, 0),
        ('literal_2187_2048', 3, 0),
    ]
    observed = [
        (
            r['name'],
            len(r['rows']),
            sum(v['original_prefix_covered'] for v in r['rows']),
        )
        for r in prime
    ]
    one_tail = [
        (
            r['orders'][0],
            r['d'],
            r['K'],
            r['rank'],
            sum(v['irreducible'] for v in r['rows']),
        )
        for r in nonlinear
        if r['name'] == 'Thue_Morse' and r['cuts'] == [0]
    ]
    return (
        len(filtration['two_cut']) == 310
        and len(filtration['three_cut']) == 2
        and observed == expected
        and len(determinants['actual']) == 12
        and len(determinants['symbolic_originals']) == 6
        and len(read('literal_blocks')) == 2
        and all(len(r['witnesses']) == 256 for r in read('literal_blocks'))
        and one_tail
        == [
            (32, 10, 2, 1, 1),
            (48, 16, 2, 3, 3),
            (64, 21, 2, 2, 2),
            (32, 8, 3, 4, 4),
            (48, 12, 3, 4, 4),
        ]
        and len(read('elimination')['irreducible_zero_curves']) == 2
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--output-dir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    names = (
        'joint_context',
        'filtration',
        'pairing',
        'normal_chain',
        'fixed_bank',
        'residue_repairs',
        'literal_blocks',
        'state_determinants',
        'positive_values',
        'prime_rows',
        'nonlinear_rows',
        'elimination',
        'retained_witnesses',
    )
    # Every dependency is regenerated into an initially empty directory.
    # Cached successful JSON cannot satisfy a later leg.
    with TemporaryDirectory(prefix='replay-', dir=output) as temporary:
        results = Path(temporary)
        for name in names:
            log = output / f'{name}.log'
            with log.open('w') as stream:
                process = subprocess.run(
                    [sys.executable]
                    + (['-' + 'O' * sys.flags.optimize] if sys.flags.optimize else [])
                    + [str(HERE / 'probes' / f'{name}.py'), str(results)],
                    stdout=stream,
                    stderr=subprocess.STDOUT,
                    check=False,
                )
            if not checker.check(
                name, process.returncode == 0, log.read_text()[-4000:]
            ):
                return checker.finish()
        try:
            checker.check('declared finite coverage', declared_coverage(results))
        except (Exception, SystemExit) as error:
            checker.check(
                'declared finite coverage', False, f'{type(error).__name__}: {error}'
            )
        (output / 'coverage.json').write_text(
            json.dumps(
                {'completed_probes': names, 'infinite_height_proved': False}, indent=2
            )
            + '\n'
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
