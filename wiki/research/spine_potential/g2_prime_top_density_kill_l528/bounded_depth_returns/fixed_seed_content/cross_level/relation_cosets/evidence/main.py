"""Exact finite evidence for L4308--L4312 and relation-coset scope tests.

Run: uv run --no-sync python
wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/main.py

Checks all 90 retained balanced relations, seven complete rank-one optimizations,
twelve globally-pd comb selections, nested-bank and primitive-pullback checks,
the cofactor-95 and residual local-charge counterexamples, eight exact
symbolic index-family inputs, and signed/quinary controls. Uses Python integers,
Fractions and SymPy integer matrices, factorization and modular arithmetic.
Floating logarithms describe results only. All checks remain active under -O.
Expected runtime: under five minutes, one CPU thread and less than 2 GiB.
No finite history is asserted divergent; the cofinal theorem uses its proof.
"""

from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

from util import (
    calibration,
    comb,
    comb_optimum,
    cosets,
    curvature,
    failure_controls,
    front_transport,
    local_limits,
    nested_banks,
    optimization,
    relations,
    residual_charge,
    singleton,
)
from util.checks import checker, require

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def load(name):
    return json.loads((HERE / 'assets' / name).read_text())


def replay_relations():
    rows = load('balanced_relations.json')
    require(len(rows) == 90, 'coverage of all retained relations')
    formal = powers = minimal_signed = 0
    for row in rows:
        z0, ts, c = (row[k] for k in ('z0', 'times', 'coeffs'))
        p = 5 if row['kind'] == '5x+1' else 3
        sigma = -1 if row['kind'] == '3x-1' else 1
        hist = relations.history(z0, p, sigma, max(ts) + 100)
        A, B = cosets.image(hist, ts, c, 0)
        require(A * z0 + B == 0, 'initial balanced polynomial vanishes at its source')
        formal += A == 0
        rec = relations.first_failure(hist, ts, c, z0, p, sigma)
        require(rec is not None, 'retained relation has a nonzero shifted failure')
        powers += rec['primitive_odd'] == 1
        if p == 3 and sigma == 1 and all(abs(ci) == 1 for ci in c):
            require(
                A % 2 == 1, 'latest supported odd coefficient gives genuine relation'
            )
            if len(c) < 12:
                minimal = True
                for mask in range(1, 2 ** len(c) - 1):
                    ids = [i for i in range(len(c)) if mask >> i & 1]
                    if (
                        sum(c[i] for i in ids) == 0
                        and sum(c[i] * hist[0][ts[i]] for i in ids) == 0
                    ):
                        minimal = False
                        break
                if minimal:
                    minimal_signed += 1
                    require(
                        rec['failure'] == rec['kstar'] + 1,
                        'minimal signed first failure',
                    )
    require(
        (formal, powers, minimal_signed) == (66, 4, 12),
        'formal/content/minimal-support census',
    )
    return dict(
        relations=90, formal=formal, pure_powers=powers, minimal_signed=minimal_signed
    )


def explicit_failures():
    z0 = 28
    hist = relations.history(z0)
    fixtures = [
        ((0, 1, 2, 8), (1494, -990, -679, 175), [252951, -42628], 2),
        ((5, 9, 20, 23), (1, -1, -1, 1), [-2313141, -2340916], 2),
        ((37, 43, 46), (-257, 689, -432), [4815249257781, 5910509137460], 1),
    ]
    out = []
    depths = [relations.v2(z) for z in hist[0]]
    require(hist[0][-1] in (2, 3), 'complete convergent history for global pd tests')
    for ts, c, primitive, failure in fixtures:
        rec = relations.first_failure(hist, ts, c, z0)
        require(
            rec['primitive'] == primitive and rec['failure'] == failure,
            'exact first-failure witness',
        )
        if ts[0] != 0:
            require(
                all(
                    all(
                        3 * depths[s] - 2 * (s - t) <= 3 * depths[t]
                        for s in range(t, len(depths))
                    )
                    for t in ts
                ),
                'global pd witness cuts',
            )
            require(rec['primitive_odd'] == 1, 'full odd content leaves a pure power')
        out.append(rec)
    require(
        cosets.image(hist, fixtures[0][0], fixtures[0][1], 0) == [-6075, 170100],
        'genuine mixed-split cancellation',
    )
    out.extend(relations.explicit_content_family())
    return out


def singleton_controls():
    out = []
    for p, sigma, z0 in ((3, -1, 2**30 + 12345), (5, 1, 3 * (2**30 + 7) + 1)):
        hist = relations.history(z0, p, sigma, 100)
        if p == 5:
            require(all(z % 3 == 1 for z in hist[0]), 'quinary shifted integer lattice')
        tested = 0
        for ts in combinations(range(min(18, len(hist[1]) - 5)), 4):
            rec = singleton.probe(z0, list(ts), p, sigma)
            if rec is not None:
                out.append(rec)
                tested += 1
            if tested == 10:
                break
        require(tested == 10, 'ten singleton controls per comparison map')
    cycle = relations.history(4, 3, -1, 4)
    require(cycle[0][:4] == [4, 6, 9, 4], 'signed map positive cycle')
    require(
        [cycle[2][3] - 8, cycle[3][3]] == [1, -4], 'signed vanishing fixed-point form'
    )
    return out


def global_optimizations():
    results = []
    classes = [28, 78, 480, 16, 704, 32, 928]
    for input_row, count in zip(load('rank_one_banks.json'), classes, strict=True):
        row = cosets.probe(input_row['z0'], input_row['times'], input_row['shift'])
        require(
            row['formal_image_rank'] == 1 and row['coset_order'] == 'infinite',
            'genuine rank-one coset',
        )
        result = optimization.optimize(row)
        require(result['odd_content_classes'] == count, 'complete odd-divisor coverage')
        require(
            result['global_optimization'] is not None,
            'finite and infinite optimization both certified',
        )
        results.append(result)
    require(
        results[0]['global_optimization']['ratio'] == [62080, 3031],
        'first exact supremum',
    )
    require(
        results[4]['global_optimization']['ratio'] == [37659567512879104, 5164727647],
        'second exact supremum',
    )
    for i, precision, content in ((1, 309, 5550525), (2, 188655, 774066134025)):
        r = results[i]['global_optimization']
        require(
            (r['kind'], r['raw_precision'], r['odd_content'])
            == ('attained symbolic optimum', precision, content),
            'large-precision attained optimum',
        )
    require(
        [results[i]['best']['precision'] for i in (3, 5, 6)] == [33, 43, 97],
        'bounded-valuation optima',
    )
    return results


def image_rank_tests():
    rows = [
        cosets.probe(r['z0'], r['times'], r['shift']) for r in load('coset_banks.json')
    ]
    rank_two = [r for r in rows if r['formal_image_rank'] == 2]
    require(
        len(rows) == 28 and len(rank_two) == 18, 'complete bank and rank-two counts'
    )
    require(sum(r['formal_image_rank'] == 1 for r in rows) == 10, 'rank-one count')
    require(
        all(r['evaluation_gain'] == 1 for r in rank_two),
        'retained rank-two gain lies in the zero direction',
    )
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    result = {'relations': replay_relations(), 'failures': explicit_failures()}
    print(
        'Balanced relations, formal-zero guard and full-content failures checked.',
        flush=True,
    )
    result['controls'] = singleton_controls()
    result['image_ranks'] = image_rank_tests()
    result['singletons'] = [
        singleton.probe(r['z0'], r['times']) for r in load('singleton_banks.json')
    ]
    require(
        len(result['singletons']) == 7 and all(result['singletons']),
        'seven retained singleton banks',
    )
    result['lines'] = calibration.line_checks()
    require(result['lines']['checked_lines'] == 1740, 'rational-line coverage')
    result['comb_selections'] = [
        comb.verify_bank(r['z0'], r['times']) for r in load('comb_selections.json')
    ]
    require(
        len(result['comb_selections']) == 12,
        'twelve selections, including repeated selected banks',
    )
    result['index_family'] = [
        calibration.index_family(m) for m in (1, 2, 3, 4, 8, 12, 20, 40)
    ]
    print(
        'Singleton algebra, controls, comb precisions and index-family residues checked.',
        flush=True,
    )
    result['optima'] = global_optimizations()
    row = cosets.probe(704, [21, 31, 37, 41], 5)
    finite = optimization.optimize(row)
    result['comb_optimum'] = comb_optimum.certify(row, finite)
    r = result['comb_optimum']
    require(
        r['least_possible_odd_cofactor'] == 95, 'least primitive odd cofactor is 95'
    )
    require(
        r['exact_supremum_ratio'] == [30316429312, 5185522655], 'exact comb supremum'
    )
    require(
        r['minimal_cofactor_progressions']
        == [
            dict(
                odd_content=48789,
                signed_odd=-95,
                raw_precision_offset=4058,
                period=7452,
            )
        ],
        'complete least-cofactor progression',
    )
    print(
        'All content classes and all dyadic tails certified for eight cosets.',
        flush=True,
    )
    result['residue_words'] = failure_controls.residue_recurrence_checks()
    require(result['residue_words'] == 6138, 'complete short-word residue checks')
    result['local_charge'] = failure_controls.globally_pd_local_charge()
    result['backward_controls'] = []
    for p, sigma, ks in (
        (3, 1, (3, 9, 15, 21, 51)),
        (3, -1, (4, 10, 16)),
        (5, 1, (2, 6, 10, 18)),
    ):
        for k in ks:
            rec = failure_controls.backward_history(2**k, p, sigma, 10 * k)
            if p == 5:
                require(rec['source'] % 3 == 1, 'backward quinary source lattice')
            result['backward_controls'].append(rec)
    k = 266
    target = 3 * (8**4 * ((2**k + 5) // 9**4) - 4) // 2
    result['shallow_residue'] = failure_controls.backward_history(target, 3, 1, 2000)
    require(
        relations.history(target, steps=12)[1][:11] == [1, 0] + [1, 1, 0] * 3,
        'small residue at a globally pd growth cut',
    )
    result['tail_limits'] = local_limits.tail_tests()
    result['mixed_splits'] = local_limits.mixed_split_tests()
    result['norm_products'] = local_limits.sadic_tests()
    require(result['norm_products']['one_time'] == 2548, 'one-time norm coverage')
    result['nested_banks'] = [
        nested_banks.run(z) for z in (28, 704, 77672, 837800, 63728128)
    ]
    result['plateau_optimum'] = nested_banks.plateau_optimum()
    result['front_deletions'] = front_transport.deletion_chains()
    result['primitive_pullback'] = front_transport.pullback()
    require(
        result['primitive_pullback']['cases'] == 9024, 'primitive pullback coverage'
    )
    result['ordered_slopes'] = front_transport.slopes()
    result['curvature_witnesses'] = curvature.witnesses()
    result['residual_charge_lifts'] = residual_charge.run()
    print(
        'Nested-bank limits, primitive transport and residual local-charge failure checked.',
        flush=True,
    )
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(
        json.dumps(result, indent=2, default=local_limits.encode) + '\n'
    )
    print(
        'Causal residues and genuine local-charge counterexamples checked.', flush=True
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
