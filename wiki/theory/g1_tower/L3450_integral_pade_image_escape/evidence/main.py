# evidence: full
"""Reconstruct and check nine full integral Pade images and source flows.

Integer/rational FLINT arithmetic. Large polynomial preimages are rebuilt
in ignored output/. --quick omits degree 320 and degree 160 burst cases
and the long source-bit flows; it does not certify the full table.
"""

import json
from tools import Checker, evidence_parser


def show(name, row):
    print(json.dumps({'test': name, 'result': row}, sort_keys=True), flush=True)


from util import image, replay, obstruction, flow, series


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for module in (image, replay, obstruction, flow, series):
        module.CHECKER = checker
    image.OUTPUT.mkdir(parents=True, exist_ok=True)
    cases = [
        ('binary', 80, 157, 0),
        ('binary', 160, 317, 0),
        ('binary', 160, 289, 16),
        ('binary', 320, 577, 32),
        ('sparse_ctl', 80, 145, 8),
        ('burst', 80, 153, 0),
        ('burst', 160, 309, 0),
        ('burst_irreg', 80, 153, 0),
        ('burst_irreg', 160, 309, 0),
    ]
    if args.quick:
        cases = [
            z
            for z in cases
            if z[1] < 320 and not (z[0].startswith('burst') and z[1] == 160)
        ]
    expected = {
        ('binary', 80, 157, 0): (164, 1, 0, 70),
        ('binary', 160, 317, 0): (328, 1, 0, 149),
        ('binary', 160, 289, 16): (299, 1, 0, 135),
        ('binary', 320, 577, 32): (591, 1, 1, 276),
        ('sparse_ctl', 80, 145, 8): (152, 15, 1, -10),
        ('burst', 80, 153, 0): (177, 1, 0, 62),
        ('burst', 160, 309, 0): (369, 1, 0, 123),
        ('burst_irreg', 80, 153, 0): (179, 1, 1, 60),
        ('burst_irreg', 160, 309, 0): (369, 1, 0, 122),
    }
    for kind, D, L, J in cases:
        row = image.run(kind, D, L, J)
        show('constructed_image', row)
        path = image.OUTPUT / f'projected_{kind}_{D}_{L}_{J}.json'
        show('complete_image_replay', replay.replay(path))
        witness = json.loads(path.read_text())
        precision, odd, branch, lower = expected[kind, D, L, J]
        image.check(
            row['image_precision'] == precision
            and int(row['determinant_oddpart']) == odd,
            'declared finite image index and precision',
        )
        image.check(row['escape_index'] == branch, 'declared Gauss escape branch')
        A, B = map(int, witness['escape_witness']['escape_value'])
        norm = abs(A) + row['bank_multiplier'] * abs(B)
        image.check(
            2 ** (L - lower - 1) < norm < 2 ** (L - lower),
            'exact integer enclosure of the displayed escape margin',
        )
        bits = {
            ('binary', 160, 317, 0): 1579,
            ('binary', 320, 577, 32): 5778,
            ('burst', 160, 309, 0): 140462,
        }
        if (kind, D, L, J) in bits:
            image.check(
                max(abs(a).bit_length() for a in witness['P'] + witness['Q'])
                == bits[kind, D, L, J],
                'declared size of actual positive polynomial lift',
            )
        if (kind, D, L, J) == ('binary', 160, 317, 0):
            A, B = map(int, witness['positive_evaluation'])
            norm = A + 243 * B
            image.check(
                row['exact_e'] == 330
                and 2 ** (L - 149) < norm < 2 ** (L - 148)
                and 2 ** (330 - 162) < norm < 2 ** (330 - 161),
                'positive pair precision and margin intervals',
            )
    show('burst_words', replay.burst_checks())
    show('odd_index_controls', replay.index_obstructions())
    show('cyclic_controls', replay.cyclic_controls())
    if not args.quick:
        for case in (
            (
                'binary',
                243,
                591,
                {
                    164: 'projected_binary_80_157_0.json',
                    299: 'projected_binary_160_289_16.json',
                    328: 'projected_binary_160_317_0.json',
                    591: 'projected_binary_320_577_32.json',
                },
            ),
            (
                'burst_irreg',
                27,
                369,
                {
                    179: 'projected_burst_irreg_80_153_0.json',
                    369: 'projected_burst_irreg_160_309_0.json',
                },
            ),
            ('sparse_ctl', 243, 591, {}),
        ):
            row = flow.run(*case)
            image.check(
                row['changes']
                == {'binary': 186, 'burst_irreg': 105, 'sparse_ctl': 2}[case[0]],
                'finite source-flow direction count',
            )
            show('source_bit_flow', row)
    else:
        print('QUICK: omitted the declared large windows and source-bit flows.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
