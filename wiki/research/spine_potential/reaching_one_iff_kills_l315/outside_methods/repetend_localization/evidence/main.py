"""Recompute the exact repetend dictionary and the finite localization test.

Full scope: 1,000,001 nonnegative base-3 seeds, 100,000 negative base-3
seeds, 100,001 nonnegative base-5 seeds, all words of length at most ten,
old-layer maxima through six levels, and 40,000 retained excursions with
199 permutations per null. Expect under two minutes on a recent laptop.
Dependencies: repository Python environment, NumPy, C++17 compiler supporting
unsigned __int128 (Clang or GCC). Arithmetic checks use exact integers and
rationals; Fourier and information estimates are floating-point diagnostics.
Run from the repository root with uv run --no-sync python <this path>.
--quick reduces seed calibration and excursions, not the word enumeration;
it does not certify the full localization verdict. No infinite-tail claim
is computationally certified. Outputs are disposable and never inputs.
"""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser


HERE = Path(__file__).resolve().parent


def records(path: Path) -> list[dict[str, int]]:
    with path.open() as stream:
        return [
            {key: int(value) for key, value in row.items()}
            for row in csv.DictReader(stream, delimiter='\t')
        ]


def main() -> int:
    parser = evidence_parser(__doc__ or '')
    parser.add_argument('--output-dir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    check = Checker()
    parameters = json.loads((HERE / 'assets/parameters.json').read_text())
    compiler = shutil.which('c++')
    if not check.check('C++ compiler available', compiler is not None):
        return check.finish()
    env = os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')

    def run(name: str, argv: list[str], json_name: str | None = None) -> dict:
        result = subprocess.run(argv, text=True, capture_output=True, env=env, check=False)
        if not check.check(name, result.returncode == 0, result.stderr + result.stdout):
            raise RuntimeError(name)
        if json_name is not None:
            parsed = json.loads(result.stdout)
            (out / json_name).write_text(json.dumps(parsed, indent=2) + '\n')
            return parsed
        return {}

    try:
        binary = out / 'sample'
        run('compile exact sampler', [str(compiler), '-O3', '-std=c++17',
                                     str(HERE / 'util/sample.cpp'), '-o', str(binary)])
        limits = ['1000', '1000', '1000'] if args.quick else [
            str(parameters[key]) for key in ('calibration_positive_max',
                                            'calibration_negative_max',
                                            'calibration_five_max')]
        calibration = run('full-range modular-halving calibration',
                          [str(binary), 'calibrate', *limits], 'calibration.json')
        check.check('negative pre-horizon anti-fixed strengthening is false',
                    calibration['pre_horizon_negative_fixed'] > 0)
        helper = [sys.executable, str(HERE / 'util/localize.py')]
        literal = run('literal residues, full-word dictionary, sign and Fourier controls',
                      [*helper, 'calibrate'], 'literal_calibration.json')
        check.check('all finite words through length ten in both bases',
                    literal['prefix_words'] == 4094)
        run('exact phase maximization', [*helper, 'ceilings', str(out / 'ceilings.json')])
        check.check('retained maximizing phases and exact densities',
                    json.loads((out / 'ceilings.json').read_text()) ==
                    json.loads((HERE / 'assets/old_layer_maxima.json').read_text()))
        quota = 50 if args.quick else parameters['quota_per_class_cell']
        prefix = out / 'selected'
        run('deterministic excursion selection',
            [str(binary), str(quota), str(parameters['maximum_candidates_per_cell_map']), str(prefix)])
        actual = records(out / 'selected.tsv')
        check.check('four classes and four cells at the required quota',
                    len(actual) == 16 * quota and all(
                        sum((r['class'], r['band'], r['cap']) == (c, b, t) for r in actual) == quota
                        for c in range(4) for b in (40, 56) for t in (75, 100)))
        if not args.quick:
            expected = [r for path in sorted((HERE / 'assets').glob('seeds_*.tsv'))
                        for r in records(path)]
            key = lambda r: (r['class'], r['band'], r['cap'], r['counter'])
            check.check('all 40000 retained literal seeds and endpoints reproduced',
                        sorted(actual, key=key) == sorted(expected, key=key))
            check.check('screening, censoring and merger counts reproduced',
                        records(out / 'selected_counts.tsv') == records(HERE / 'assets/selection_counts.tsv'))
        run('exact independent feature reconstruction and disjoint observed traces',
            [*helper, 'features', str(out / 'selected.tsv'), str(out / 'features.npz'),
             '--literal', '800' if args.quick else '16'])
        run('row and conditioned whole-excursion permutation nulls',
            [*helper, 'analyze', str(out / 'features.npz'), str(out / 'statistics.json'),
             '--permutations', str(parameters['permutations'])])
        stats = json.loads((out / 'statistics.json').read_text())
        if not args.quick:
            climb = stats['classes']['0']
            check.check('positive climb pooled low layers and joint information lie in both nulls',
                        all(climb[mode]['q025'][j] <= climb['observed'][j] <= climb[mode]['q975'][j]
                            for mode in ('row_null', 'block_null') for j in range(8)))
            check.check('positive climb pooled carry and low-plus-carry information lie in both nulls',
                        all(climb[mode]['q025'][j] <= climb['observed'][j] <= climb[mode]['q975'][j]
                            for mode in ('row_null', 'block_null') for j in (8, 9)))
            check.check('all positive climb blocks movable under the conditioned null',
                        climb['movable_row_fraction'] == 1.0)
            check.check('control classes also have no pooled low-layer or carry signal',
                        all(c[mode]['q025'][j] <= c['observed'][j] <= c[mode]['q975'][j]
                            for key, c in stats['classes'].items() if key != '0'
                            for mode in ('row_null', 'block_null') for j in range(10)))
        else:
            print('Reduced sample only: full localization verdict not checked.')
    except (RuntimeError, ValueError, KeyError, OSError) as error:
        check.check('complete replay', False, str(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
