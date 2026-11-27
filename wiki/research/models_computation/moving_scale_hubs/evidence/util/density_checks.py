"""Checks for complete density comparisons and finite signed cancellation."""

from __future__ import annotations

from fractions import Fraction

from . import density_construction as construction


def check(checker, quick=False):
    """These modest, fixed domains are unchanged by --quick."""
    census = construction.census()
    checker.check(
        'two complete forests through 262144 ordinary starts',
        [r['unresolved'] for r in census] == [0, 0]
        and [r['nodes'] for r in census] == [416544, 416670],
    )
    for row in census:
        checker.check(
            f'exact flux, root and parity corrections for sign {row["c"]}',
            row['flux']['checked_levels'] > 4000,
        )
        checker.check(
            f'finite density and diagonal counts cross both ways for sign {row["c"]}',
            {v['relation'] for v in row['crossing_examples']} == {'above', 'below'},
        )
    root = next(v for v in census[0]['flux']['examples'] if v['a'] == 3)
    checker.check(
        'odd-root boundary counterexample at a=X=3',
        root['G'] == root['boundary'] == '-1/6'
        and root['proposed_one_over_a_lhs'] == '1/6'
        and root['exact_root_correction'] == '0',
    )
    checker.check(
        'quadratic-ceiling tests are explained by finite positive-source maxima',
        all(not r['prefix_square_failures'] for r in census),
    )
    panel = next(v for v in census[0]['panels'] if v['N'] == 262144 and v['X'] == 4096)
    checker.check(
        'same-forest density versus E window comparison',
        panel['argD'] == 4616
        and Fraction(panel['max_aD']) == Fraction(29622603, 16384)
        and panel['max_E'] == 1830,
    )
    witnesses = [r['spatial_witnesses'] for r in census]
    checker.check(
        'local doubling exponent does not determine a predecessor residue fraction',
        witnesses[0]['tree']
        == dict(root=703, x=16384, F=100, Fa=45, Fb=151, F2=200, Fr=54),
    )
    checker.check(
        'complete escape masks refute universal one-thirty-second relative bias',
        [(r['x'], r['F'], r['Delta'], r['low']) for r in witnesses[0]['bias']]
        == [(1161, 14, 1, 0), (1263, 19, 2, 0)]
        and [(r['x'], r['F'], r['Delta'], r['low']) for r in witnesses[1]['bias']]
        == [(321, 2, 1, 0)],
    )

    ordering = construction.ordering()
    plus = next(v for v in ordering[0]['first_entry'] if v['R'] == 1024)
    minus = next(v for v in ordering[1]['first_entry'] if v['R'] == 1024)
    checker.check(
        'first entries retain the overlap lost by summing predecessor marginals',
        (plus['Nescape'], plus['marginal_sum'], plus['marginal_max']) == (410, 532, 378)
        and (minus['Nescape'], minus['marginal_sum'], minus['marginal_max'])
        == (97, 285, 32),
    )
    depth = construction.depth_sums()
    checker.check(
        'fixed-depth inverse lists and local reciprocal identities on three maps',
        len(depth) == 12 and all(r['panel'][-1]['k'] == 32 for r in depth),
    )
    checker.check(
        'cyclic depth layers repeat starts whereas noncyclic layers do not',
        depth[0]['panel'][-1]['repeated_at_earlier_depth'] > 0
        and depth[2]['panel'][-1]['repeated_at_earlier_depth'] == 0,
    )
    mass = construction.summable_mass()
    checker.check(
        'summable predecessor recurrence and uniform exact omitted tail',
        all(r['panels'][-1]['uniform_tail_bound'] == '1/262145' for r in mass[:2]),
    )
    checker.check(
        'quinary unresolved source weight is retained',
        len(mass[-1]['unresolved_starts']) == 184
        and Fraction(mass[-1]['unresolved_mass']) > 0,
    )

    merger = construction.mergers()
    checker.check(
        '18 signed regroupings preserve original coefficients and eventually certify zero',
        len(merger) == 18 and all(r['panels'][-1]['positive'] == '0' for r in merger),
    )
    survivors = construction.cancellation_with_survivors()
    witness = next(r for r in survivors if (r['c'], r['K'], r['m']) == (1, 256, 1))
    checker.check(
        'cancellation can certify zero while positive source paths remain above the cutoff',
        witness['examples'][0]
        == {
            'x': 27,
            'raw_positive': '2/3',
            'grouped': [(350, 0)],
            'surviving_labels': 1,
        },
    )
    ceiling = construction.cancellation_ceiling()
    witness = next(r for r in ceiling if (r['c'], r['x'], r['m']) == (1, 8191, 1))
    checker.check(
        'literal linear-ceiling 256x cancellation failure',
        next(v for v in witness['panels'] if v['K'] == 256 * 8191)['positive'] == '1',
    )
    checker.check(
        '78 quadratic-ceiling samples, with no asymptotic inference',
        len(ceiling) == 78
        and all(
            next(v for v in r['panels'] if v['K'] == r['x'] ** 2)['positive'] == '0'
            for r in ceiling
        ),
    )
    affine = construction.affine_cancellation()
    witness = next(r for r in affine if (r['c'], r['x']) == (1, 288))
    checker.check(
        '14 exact disjoint affine cancellation cases and nonclosed residual',
        len(affine) == 14
        and witness['triangles'] == 16
        and witness['remaining_positive_count'] == 128
        and 146 in witness['remaining_even'],
    )
    horizon = construction.horizon_obstruction()
    checker.check(
        '12 exact unpaired fixed-horizon witnesses',
        len(horizon) == 12 and all(r['coefficient'] == '2/3' for r in horizon),
    )
