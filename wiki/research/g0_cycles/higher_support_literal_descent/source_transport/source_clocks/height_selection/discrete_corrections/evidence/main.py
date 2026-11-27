"""Regenerate discrete source-clock constructions and replay literal returns.

Run from the repository root with uv run --no-sync python -O and this path.
All source words and finite scopes are in util/. Integer and rational
arithmetic checks remain active under optimization. Each run uses a fresh
temporary output directory; cached JSON is never accepted as evidence.
The complete window and source-only searches can take several minutes.
This checks the stated finite examples, not ordinary-unit nonemptiness.
"""

from contextlib import redirect_stdout
from importlib import import_module
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))


def retained_checks(checker, output):
    def read(name):
        return json.loads((output / (name + '.json')).read_text())

    checker.check('repetition divisor cases', len(read('repetition_audit')) == 22)
    fold = read('fold_counterexample')
    checker.check(
        'shorter ordinary return with one full-length class',
        fold['primitive_full_length_classes'] == 1
        and fold['all_admitted_words'] == 50
        and fold['target_classes_by_primitive_period'] == {'15': 1, '5': 7}
        and fold['source_rank'] == [15, '1853']
        and fold['target_rank'] == [5, '557'],
    )
    basis = read('affine_basis')
    checker.check(
        'exact native affine obstruction',
        basis['determinant'] == '2147495787' and basis['denominators'] == [79536881],
    )
    windows = {row['name']: row for row in read('window_repair')}
    checker.check(
        'complete native window scopes',
        [
            (r['positive_words'], r['admitted'], len(r['hits']))
            for r in windows['native347']['tests']
        ]
        == [(947852, 17, 0), (3277651, 34, 1)],
    )
    checker.check(
        'retained conductor distinction',
        all(r['admitted'] == 0 for r in windows['retainedQ1']['tests'])
        and all(
            r['admitted'] == 50 and len(r['hits']) == 8
            for r in windows['retainedQ13']['tests']
        ),
    )
    checker.check(
        'separate window replay',
        read('replay_repairs')['literal_target_records_replayed'] == 19
        and len(read('replay_repairs')['unique_lower_native_words']) == 1,
    )
    checker.check(
        'separate binary replay', read('replay_binary')['replayed_literal_returns'] == 4
    )
    binary = {r['name']: r for r in read('binary_constructor')}
    checker.check(
        'source-only binary supports',
        binary['native347']['support'] == [0, 7, 11, 12, 13]
        and binary['retainedQ13']['support'] == [0, 4, 7],
    )
    levels = {r['name']: r for r in read('coupled_levels')}
    checker.check(
        'coupled source-only native and retained returns',
        levels['native347']['support'] == [0, 5]
        and levels['native347']['rank'] == [17, '2773']
        and levels['retainedQ13']['support'] == [0, 4]
        and levels['retainedQ13']['rank'] == [15, '1853/13']
        and levels['retainedQ1']['counts']['modulus_joins'] == 0,
    )
    replay = read('replay_coupled')
    checker.check(
        'separate coupled replay and four-phase root',
        len(replay['accepted']) == 4
        and replay['four_original_phase_root']['root'] == '131/13'
        and len(replay['negative_controls']) == 3,
    )
    cores = read('rank_core')['complete_small_audits']
    checker.check(
        'greatest-cap completeness on all small caps',
        [(r['all_caps_checked'], r['feasible_drops']) for r in cores]
        == [(27, 7), (27, 20), (9, 0), (64, 8)],
    )
    joined = {r['name']: r for r in read('core_join')}
    checker.check(
        'original constant clock depth repair',
        'rank' not in joined['native347_width1']
        and 'rank' not in joined['native347_width2']
        and joined['native347_width3']['rank'] == [17, '2773']
        and joined['retainedQ13']['rank'] == [15, '1853/13']
        and 'rank' not in joined['retainedQ1'],
    )
    ranks = read('rank_comparison')
    checker.check(
        'distinct rank conclusions',
        ranks['source_period_maximum_rank'] == [3, '37']
        and all(r['period_maximum_rank'] == [3, '49'] for r in ranks['mixture'])
        and len(ranks['complete_same_count_slice']) == 6,
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    modules = (
        'check_arithmetic',
        'repetition_audit',
        'lattice_envelope',
        'fold_counterexample',
        'signed_height',
        'window_repair',
        'binary_repair_probe',
        'order_binary_probe',
        'binary_constructor',
        'replay_repairs',
        'replay_binary',
        'integral_relaxation',
        'coupled_levels',
        'replay_coupled',
        'rank_core',
        'core_join',
        'rank_comparison',
    )
    with TemporaryDirectory(prefix='replay-', dir=args.outdir) as directory:
        output = Path(directory)
        import output_paths

        output_paths.OUTPUT_DIR = output
        for name in modules:
            capture = StringIO()
            try:
                with redirect_stdout(capture):
                    import_module(name).main()
                checker.check(name + ' exact replay', True)
            except Exception as exc:
                checker.check(name + ' exact replay', False, str(exc))
                print(capture.getvalue())
                return checker.finish()
        try:
            retained_checks(checker, output)
        except Exception as exc:
            checker.check('retained clauses', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
