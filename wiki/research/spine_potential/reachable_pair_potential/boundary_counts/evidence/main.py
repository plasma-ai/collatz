"""Exact finite evidence for the top-window and first-exit counting routes.

Run from the repository root with uv run --no-sync python -O and this path.
The default checks inverse blocks through depth 12, six return/first-exit
scales through 2^22, pair activations through 2^20-1, direct pair sets for
every boundary through 255 on four maps, and sparse families h=1,...,14.
Allow a few minutes and less than 4 GiB. The --quick flag reduces only the
large grids, as the evidence index specifies. All obligations use exact
integers/rationals and explicit checks. No asymptotic or source-theorem
claim is certified by these finite runs. No cached success is an input.
"""
from fractions import Fraction

from tools import Checker, evidence_parser
from util import component_births, first_exit, inverse_blocks, path_controls, renewal
from util.checks import require


def renewal_check(k):
    row = renewal.census(k)
    require(row['cycles'] == [1, 2], 'complete finite return-cycle domain')
    exact = row['exact']
    require(exact['image_max'] == 3**k-1, 'retained high image point')
    if k == 10:
        require(exact['S2late'] == 245013 and exact['Eactive'] == 2015,
                'unit late-energy contraction counterexample')
    if k >= 16:
        require(exact['schur']**25 < (1 << k)**42,
                'finite second-moment incidence first test')
        require(exact['schur3']**25 < (1 << k)**63,
                'finite third-moment incidence first test')
    else:
        require(exact['schur']**25 > (1 << k)**42,
                'small-hub failure of a constant-one all-N bound')
    if k == 22:
        require((exact['Rmax'], exact['G'], exact['schur'], exact['S2late'], exact['fine'])
                == (762, 5520032, 4206264384, 279887744, 741536980),
                'large exact incidence witness')


def first_exit_check(k):
    expected = {
        10: (584, 53320, 226, 719, 27, 51),
        12: (2496, 1092832, 1041, 3077, 27, 76),
        16: (26945, 1110361, 723, 49481, 703, 87),
        18: (106059, 3826037, 1127, 252233, 1819, 80),
        20: (423768, 15289124, 1748, 708587, 4255, 78),
        22: (1698232, 66355404, 3262, 3211973, 13551, 117),
    }
    row = first_exit.census(k, 3, 1)
    names = ('S1', 'S2', 'max_count', 'root', 'min_source', 'max_passage_to_root')
    require(tuple(row[key] for key in names) == expected[k],
            'complete first-exit component witness and original source')


def growing_bank_check(quick):
    k = 12 if quick else 20
    result = component_births.run(k)
    rows = result['rows']
    require(len(rows) == k, 'complete dyadic boundary coverage')
    row = rows[11]
    require((row['charge'], row['unary'], row['binary']) == (857076, 381232, 475844),
            'large early activation block')
    if not quick:
        row = rows[19]
        require((row['charge'], row['unary'], row['binary'], row['active_second'])
                == (17961419, 9295415, 8666004, 15289124),
                'last complete activation block')
        require(Fraction(row['cumulative_exact']) == Fraction(22596944131, 1073741824),
                'exact finite weighted bank')
        require(rows[12]['absorption'] == 1380974,
                'large closed-component absorption retained')


def sparse_family_check():
    selected = {1: 6, 7: 274, 11: 2264, 14: 1641}
    for h in range(1, 15):
        row = component_births.sparse_birth_family(h)
        require(row['unary_pair_charge'] >= 2*h+5, 'unbounded-charge family witness')
        if h in selected:
            require(row['old_component_size'] == selected[h], 'complete sparse component size')


def control_forests(quick):
    for multiplier, sign in ((3, -1), (5, 1)):
        for k in ((12,) if quick else (12, 16, 20)):
            first_exit.census(k, multiplier, sign)
        component_births.run(12 if quick else 16, multiplier, sign)
    ray = component_births.run(12 if quick else 16, ray=True)
    for row in ray['rows']:
        require(row['charge'] == 3*(1 << row['j'])-2,
                'growing ray exact charge block, excluding source zero')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('complete inverse-block certificate and minus/five controls', inverse_blocks.certificate),
        ('full affine, singleton, overlap and common-suffix guards', path_controls.certificate),
        ('every-boundary direct ordered-pair comparison on four maps', component_births.direct_audit),
        ('complete sparse escaping-tree family', sparse_family_check),
        ('growing original-pair activation bank', lambda: growing_bank_check(args.quick)),
        ('control-map first-exit forests and growing ray', lambda: control_forests(args.quick)),
    ]
    for k in ((10, 12) if args.quick else (10, 12, 16, 18, 20, 22)):
        checks.append((f'original-source renewal and incidence at 2^{k}', lambda k=k: renewal_check(k)))
        checks.append((f'finite first-exit forest at 2^{k}', lambda k=k: first_exit_check(k)))
    for label, run in checks:
        try:
            run()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
