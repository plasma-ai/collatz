"""Exact author evidence for the restricted two-prime incidence argument.

The full run takes about a minute and uses integer and rational arithmetic.
It replays finite certificates; the asymptotic arguments are in the proofs.
"""

from pathlib import Path
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tools import Checker, evidence_parser
import counting
import finite_replay
import fourier
import partition
import ranks


def consumers():
    data = ranks.retained_checks()
    growth = ranks.consumer_checks()
    if [len(row['points']) for row in data['windows']] != [2, 12]:
        raise ValueError('retained joint windows differ')
    if data['swap_points_checked'] != 16:
        raise ValueError('sharp-family coverage differs')
    if growth['branch_growth_checks'] != 770 or growth['finite_consumer_checks'] != 9:
        raise ValueError('finite consumer coverage differs')
    return 'literal windows, sixteen sharp-family points, and finite branch-sensitive consumers'


def digits():
    data = ranks.rotation_means()
    if len(data['rotations']) != 6:
        raise ValueError('missing rational-center rotation')
    e9 = data['block_means'][8]['details']
    if (e9[2]['minimum_total_count'], e9[3]['minimum_total_count']) != (1302, 15):
        raise ValueError('width-nine block minima differ')
    return 'six complete rational periods, exact block minima, and positive finite shadows'


def charges():
    data = ranks.replay_certificates()
    if [row['paths'] for row in data] != [15, 27, 7, 18]:
        raise ValueError('Farkas support coverage differs')
    return 'four exact positive rational certificates against the specified charge cones'


def sparse():
    data = partition.main()
    if (data['prefixes'], data['partitions_checked']) != (59, 930):
        raise ValueError('positive-partition coverage differs')
    return 'both sparse identities and all 930 positive partitions of 59 literal prefixes'


def counts():
    # Discovery and replay use different source-class constructions.
    for n in range(2, 17):
        counting.exact_strata(n)
    panels = counting.critical_windows(14) + counting.critical_windows(18)
    saved = json.loads((Path(__file__).parent / 'assets' / 'strata_windows.json').read_text())
    if json.loads(json.dumps(panels)) != saved['critical_windows']:
        raise ValueError('full critical-window or translated-maximizer data differ')
    if json.loads(json.dumps(counting.retained())) != saved['retained']:
        raise ValueError('retained joint word data differ')
    if counting.sharp_swap() != saved['sharp_swap']:
        raise ValueError('sharp adjacent-swap data differ')
    result = finite_replay.main(partition.main())
    expected = (12, [2, 12], 16, 16, 4, 51, 15)
    observed = tuple(result[key] for key in (
        'critical_window_replays', 'retained_joint_counts', 'sharp_swap_points',
        'Fourier_pair_sum_certificates', 'moment_toy_replays',
        'finite_consumer_checks', 'with_positive_logarithmic_boost',
    ))
    if observed != expected:
        raise ValueError('independent finite-replay coverage differs')
    return 'exact strata, all swap cubes through eight slots, and separate progression replay'


def frequencies():
    result = fourier.main()
    for key in ('early_family', 'after_elementary_peeling'):
        if len(result[key]) != 8:
            raise ValueError('Fourier certificate coverage differs')
        for row in result[key]:
            if not row['disjoint_pair_sum_intervals'] or row['actual_unshifted_count']:
                raise ValueError('Fourier certificate fails its pair-spacing or empty-window test')
    return 'sixteen exact pair-sum spacing certificates and the eight all-depth induction bases'


LEGS = {
    'consumers': consumers,
    'digits': digits,
    'charges': charges,
    'sparse': sparse,
    'counts': counts,
    'fourier': frequencies,
}


def main(selected=None):
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', choices=tuple(LEGS), help='run one explicitly selected evidence leg')
    args = parser.parse_args()
    names = selected or ((args.only,) if args.only else tuple(LEGS))
    checker = Checker()
    for name in names:
        try:
            detail = LEGS[name]()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(detail, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
