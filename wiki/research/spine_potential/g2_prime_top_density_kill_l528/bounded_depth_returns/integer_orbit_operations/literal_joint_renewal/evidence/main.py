"""Exact literal paid-renewal witnesses and complete declared finite bank tests.

Full mode rebuilds five banks and the fixed-conductor exclusion. Quick mode
replays all direct witnesses and elementary tests, but omits bank minima and
finite-language source discovery. No cached search result is read.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from support import lit, output_path
import handoff_replay
import native_language
import native_lemmas
import native_replay
import reserve_bank
import reserve_replay
import signed_quality_interface
import terminal_ratio_renewal


def save(name, result):
    output_path(name + '.json').write_text(
        json.dumps(result, default=str, indent=2) + '\n'
    )


def fixtures(module, name):
    save(name, [module.run(spec) for spec in module.CASES])


def elementary():
    save(
        'native_lemmas',
        dict(
            costs=native_lemmas.costs(),
            languages=native_lemmas.languages(),
            normalizer=native_lemmas.source_normalizer(),
        ),
    )
    save(
        'signed_quality',
        dict(
            transfer=signed_quality_interface.transfer(),
            squares=signed_quality_interface.allrow_tests(),
        ),
    )


def new_direction():
    n = native_replay.N
    hs = lit.history(n, 85)
    descriptors = [native_replay.FRESH, native_replay.OLD, native_replay.REPLACEMENT]
    rows = [reserve_replay.canonical(n, 3, desc, hs[60]) for desc in descriptors]
    lit.need(
        len({row['ray'] for row in rows}) == 3,
        'replacement changes the primitive original',
    )
    deadlines = [row['nu'] - lit.order(row['ray'][0], 2) for row in rows]
    lit.need(deadlines == [72, 71, 85], 'both carried deadlines and the new deadline')
    z = handoff_replay.run(native_replay.CASES[-1])
    lit.need(
        F(7332, 1000000) < z['potential_half_squared'] < F(7333, 1000000),
        'new direction repays the actual previous pair',
    )
    lit.need(
        F(84887, 1000) < z['acquisition_factor'] < F(84888, 1000)
        and z['peak_factor'] == z['acquisition_factor'],
        'entire acquisition and intermediate charge',
    )


def conductor():
    z = terminal_ratio_renewal.run()
    lit.need(
        (z['q6_raw'], z['q6_distinct'], z['deadline']) == (286479, 11439, 72),
        'complete conductor-six domain and original deadline',
    )
    lit.need(
        z['levels'][0]['same_endpoint_factor']
        == F(246779740302258622616479675, 191053420347532956499),
        'complete adjacent-level price and quality loss',
    )
    lit.need(
        z['winner']['ray']
        == reserve_replay.canonical(
            z['n'], 3, (70, 55, 74, 61, 7), lit.history(z['n'], 60)[60]
        )['ray'],
        'best level-six row is an alias',
    )
    lit.need(
        z['new_winner']['u'] == 69
        and F(6585, 1000) < z['new_winner']['J'] < F(6586, 1000),
        'all genuinely new conductor-six replacements fail repayment',
    )
    lit.need(
        z['after_deadline']['u'] == 73
        and F(25309, 100) < z['after_deadline']['J'] < F(25310, 100),
        'complete after-deadline exclusion with the older row fixed',
    )
    save('terminal_ratio', z)


def sources():
    for depth, restricted, n, entry, end, floor in [
        (18, False, 1783422971, 31, 54, 62),
        (24, True, 109777992601182043, 57, 70, 92),
    ]:
        z = native_language.construct(depth, restricted)
        lit.need(
            (z['n'], z['entry'], z['language_end'], z['floor_exit'])
            == (n, entry, end, floor),
            'one constructed integer and its exact original floor',
        )
        if restricted:
            lit.need(
                all(
                    not z['blocks'][i] == z['blocks'][i + 1] == z['blocks'][i + 2]
                    for i in range(len(z['blocks']) - 2)
                ),
                'no three equal native blocks',
            )
        save('language_' + str(n), z)


def squared(w):
    return (w['final_R'] / w['baseline_R']) ** 2 * F(w['X'], w['Y'])


def whole_banks():
    domains = [
        (
            4194303,
            [22, 40, 45],
            None,
            3652188,
            206099,
            [
                (22, 25, F(7999, 1000), F(8001, 1000)),
                (40, 45, F(6553, 10000), F(6554, 10000)),
                (45, 46, F(3952, 1000), F(3953, 1000)),
            ],
        ),
        (
            129999294555010143092735,
            [77, 83],
            None,
            2627649,
            227631,
            [
                (77, 96, F(1704, 10000000), F(1705, 10000000)),
                (83, 96, F(3240, 100000000), F(3241, 100000000)),
            ],
        ),
        (
            1783422971,
            [31, 43, 49],
            None,
            4116902,
            495579,
            [
                (31, 51, F(1176, 10000), F(1177, 10000)),
                (43, 51, F(916, 10000), F(917, 10000)),
                (49, 51, F(3529, 10000), F(3530, 10000)),
            ],
        ),
        (
            109777992601182043,
            [58],
            None,
            11980555,
            912094,
            [(58, 70, F(1881, 1000000), F(1882, 1000000))],
        ),
        (
            109777992601182043,
            [58],
            70,
            290119,
            50882,
            [(58, 69, F(8358, 10000), F(8359, 10000))],
        ),
    ]
    for n, starts, ceiling, raw, distinct, minima in domains:
        print(f'Rebuilding source {n}, endpoint ceiling {ceiling}', flush=True)
        z = reserve_bank.run(
            n,
            starts,
            all_endpoints=True,
            continue_after_ternary=True,
            deadline_handoff=True,
            opposite_roles=True,
            endpoint_ceiling=ceiling,
        )
        lit.need(
            (z['rows'], z['distinct']) == (raw, distinct),
            'complete declared bank domain',
        )
        summary = []
        for t, u, lo, hi in minima:
            w = min((w for w in z['windows'] if w['t'] == t), key=squared)
            lit.need(
                w['u'] == u and lo < squared(w) < hi,
                'minimum paid telescoping potential',
            )
            summary.append(
                dict(
                    t=t,
                    u=u,
                    J=squared(w),
                    peak=w['peak_R'] / w['baseline_R'],
                    rows=[w['fresh']['final_local'], w['spent']['final_local']],
                )
            )
        if n == 1783422971:
            ws = [w for w in z['windows'] if w['t'] == 31 and w['cycle_one_pair']]
            best = min(
                (w['cycle_one_pair']['product'] / w['baseline_R']) ** 2
                * F(w['X'], w['Y'])
                for w in ws
            )
            lit.need(
                F(5785, 100) < best < F(5786, 100),
                'positive-cycle-only fresh role fails',
            )
        if n == 109777992601182043 and ceiling is None:
            for end, expected, lower, upper in [
                (61, 60, F(2566, 10000), F(2567, 10000)),
                (64, 63, F(1654, 10000), F(1655, 10000)),
            ]:
                w = min((w for w in z['windows'] if w['u'] <= end), key=squared)
                lit.need(
                    w['u'] == expected and lower < squared(w) < upper,
                    'bounded ending-window minimum',
                )
        save(f'bank_{n}_{ceiling}', dict(bank=z, summary=summary))
        print(
            json.dumps(dict(n=n, ceiling=ceiling, summary=summary), default=str),
            flush=True,
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('elementary native identities and signed-quality countertest', elementary),
        (
            'six complete reserve witnesses and controls',
            lambda: fixtures(reserve_replay, 'reserve'),
        ),
        (
            'eleven paid handoff witnesses and controls',
            lambda: fixtures(handoff_replay, 'handoff'),
        ),
        (
            'five expanding-language and new-direction witnesses',
            lambda: fixtures(native_replay, 'native'),
        ),
        ('genuinely new original with both carried deadlines paid', new_direction),
    ]
    if args.quick:
        print(
            'QUICK: complete banks, conductor-six exclusion and finite-language discovery omitted.'
        )
    else:
        checks += [
            ('complete conductor-six exclusion and alias', conductor),
            ('two exact finite native-language source constructions', sources),
            ('five complete opposite-role banks with paid minima', whole_banks),
        ]
    for label, check in checks:
        try:
            check()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
