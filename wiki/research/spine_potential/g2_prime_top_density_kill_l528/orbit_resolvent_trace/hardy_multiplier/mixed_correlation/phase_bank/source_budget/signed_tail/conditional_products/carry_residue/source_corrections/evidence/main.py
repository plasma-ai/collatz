# ruff: noqa: E402
"""Evidence for finite-source corrections and coherent lift correlations.

From the repository root run:
uv run --no-sync python -O <this file's repository-relative path>

Checks fixed completed sources, the source27 joining, seven complete-source
all-scale windows, exact joint moments, coherent relation/control counts,
and the source9 useful-scale sign. Arithmetic is integer/Fraction except
the latter's binary64 grid, enclosed by rational root, strip and rounding
bounds proved on L4847. Dependencies: Python, NumPy, and repository tools.
Expected runtime: a few seconds to a minute. --quick retains full coverage.
No cached output, search log, private path or external input is read.
Author finite evidence only; the permanent signed supplier remains open.
"""

from pathlib import Path
from fractions import Fraction as Q
import json
import sys
from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import coherent
import finite
import joint
import lift_sign


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    spec = json.loads(
        (Path(__file__).resolve().parent / 'assets/witnesses.json').read_text()
    )
    try:
        expected_windows = {
            ('sigma', 27, 5, 48),
            ('sigma', 703, 12, 61),
            ('sigma', 63728127, 33, 97),
            ('geometric', 27, 36, 56),
            ('geometric', 703, 45, 80),
            ('geometric', 63728127, 125, 376),
            ('geometric', 2081751768559, 172, 644),
        }
        actual_windows = {(r['kind'], r['n'], r['A'], r['B']) for r in spec['windows']}
        if actual_windows != expected_windows or len(spec['windows']) != 7:
            raise ValueError(
                'The seven stated source windows must all be present once.'
            )
        records['completions'] = finite.completed_sources(spec['completions'])
        checker.check(
            'exact completions and full-pd tails',
            [r['seed_bits'] for r in records['completions']] == [989, 14111],
        )
        records['joining'] = finite.joining(spec['joining'])
        checker.check(
            'original-source positive joining', Q(records['joining']['lower']) > 0
        )
        records['windows'] = []
        for row in spec['windows']:
            result = finite.window(row)
            records['windows'].append(result)
            checker.check(
                f'complete {row["kind"]} window {row["n"]}:{row["A"]}-{row["B"]}',
                Q(result['successor_lower']) > Q(result['charge_upper']),
            )
        records['joint'] = [
            joint.joint_moment_test(n, N) for n, N in spec['joint_moments']
        ]
        checker.check(
            'joint fourth-order endpoint values',
            [r['joint'][-1]['endpoint'] for r in records['joint']] == [0, 544, -1544],
        )
        case = spec['odd_first']
        xs, slopes = coherent.data(case['n'], case['N'])
        A2, B2, _ = coherent.relation_moments(xs, slopes, 2)
        A3, B3, relation = coherent.relation_moments(xs, slopes, 3, True)
        lam = Q(1, 4 ** case['r'])
        lower = lam**3 * (A3 - B3) - lam**4 * case['N'] ** 2 * A3
        records['odd_first'] = dict(
            A2=A2, B2=B2, A3=A3, B3=B3, relation=relation, lower=str(lower)
        )
        checker.check(
            'original source9 weak-scale wrong sign',
            (A2, B2, A3, B3) == (66, 66, 1014, 996) and lower > 0,
        )
        records['controls'] = coherent.exact_controls()
        checker.check(
            'ternary, quinary, signed-cycle and forcing controls',
            [(r['rho2'], r['rho3']) for r in records['controls']]
            == [
                (0, 5742),
                (1560, 370728),
                (0, 144),
                (0, 0),
                (0, 0),
                (8, 144),
                (8, 2736),
            ],
        )
        records['useful_scale'] = lift_sign.run_certificate()
        checker.check(
            'source9 useful-scale sign with all numerical errors enclosed',
            Q(records['useful_scale']['source_minus_lift_lower']) > Q(1, 600),
        )
    except Exception as exc:
        checker.check(
            'all required mathematical obligations completed', False, str(exc)
        )
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
