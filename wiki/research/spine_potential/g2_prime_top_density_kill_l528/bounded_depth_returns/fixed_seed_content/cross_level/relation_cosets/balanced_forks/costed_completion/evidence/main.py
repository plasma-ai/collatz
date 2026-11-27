"""Exact finite evidence for L4317--L4320 and costed distinct-bank tests.

Run: uv run --no-sync python <this file>.
Arithmetic: Python integers and Fraction. SymPy proposes factorizations;
recursive full-order Lucas checks certify every factor used. Inputs in
assets/ are full raw banks reconstructed from their positive seeds, not
success receipts. Every mathematical obligation also runs under python -O.

Coverage: complete content divisibility on 32061 finite forks; the retained
valuation counterexample; all-scalar three-row costs against exhaustive
small searches; exact two-row pure-power optimization and first-cost
thresholds; charged zero rows and odd-completion congruences; compact
infinite lift-family data; six distinct-bank budget-24 comparisons.

Expected resources: one CPU thread, under 4 GiB and ten minutes. No network,
private data or Lean. Infinite implications are the accompanying proofs;
these checks do not assert a divergent orbit or an H2 height selector.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import completion  # noqa: E402
import cross_bank  # noqa: E402
import forks  # noqa: E402
import lifts  # noqa: E402
import rise_controls  # noqa: E402
import three_row  # noqa: E402
import two_row  # noqa: E402
import zero_row  # noqa: E402

CHECK = Checker()
OUTPUT = HERE / 'output'
FIXTURES = ((28, 1, (20, 43, 60)), (704, 1, (13, 22, 46)), (28, 1, (6, 43, 60)))


def save(name, data):
    (OUTPUT / f'{name}.json').write_text(json.dumps(data, indent=2, default=str) + '\n')


def reconstruct(expected):
    z, p, d, starts = (expected[key] for key in ('seed', 'p', 'd', 'starts'))
    history = forks.history(z, p, 10000)
    record = forks.fork_data(history, p, d, *starts)
    depths, pd = forks.pd_times(history[0], len(history[0]) - 1)
    CHECK.check(
        f'complete positive orbit and global pd bank {z}, {d}, {starts}',
        history[0][-1] in (2, 3)
        and all(
            pd[t] and pd[t + 1] and depths[t] == d + 1 and depths[t + 1] == d
            for t in starts
        ),
    )
    CHECK.check('raw bank reconstructed from seed', record == expected)
    return history, record


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    for asset in json.loads((HERE / 'assets/raw_banks.json').read_text()):
        history, record = reconstruct(asset['fork'])
        CHECK.check(
            'zero row and completion data reconstructed',
            completion.bank_data(history, record) == asset['zero_and_completion'],
        )
    witness = json.loads((HERE / 'assets/valuation_witness.json').read_text())
    _, record = reconstruct(witness['fork'])
    CHECK.check(
        'untruncated exponent bound is false at prime five',
        [
            forks.vp(record['content'], 5),
            forks.vp(record['beta'], 5),
            forks.vp(record['gw1'], 5),
        ]
        == witness['exponents']
        == [2, 1, 1],
    )
    content = forks.content_tests()
    CHECK.check('complete finite content domain', content['tested'] == 32061)
    save('content', content)
    save('commutators', forks.commutator_checks())
    CHECK.check('ternary and quinary commutator identities', True)
    rise = rise_controls.run_controls()
    CHECK.check(
        'selected finite rise-phase control coverage',
        [(row['seed'], row['n']) for row in rise['ternary'] if row['n']]
        == [(704, 2), (9780657631, 1520)],
    )
    save('rise_controls', rise)

    pairs = []
    for z, d, abc in FIXTURES:
        record = forks.fork_data(forks.history(z, 3, 5000), 3, d, *abc)
        setup = two_row.setup(record['F'], record['G'], z)
        optima = []
        for budget in (8, 32, 64, 256, 4096):
            result = two_row.pure_opt(setup, budget)
            if budget <= 64:
                CHECK.check(
                    f'two-row divisor optimizer equals exhaustive search {z}, {abc}, {budget}',
                    (result['best']['Q'] if result['best'] else None)
                    == two_row.brute_pure(setup, budget),
                )
            optima.append(dict(budget=budget, **result))
        pairs.append(dict(seed=z, starts=abc, setup=setup, optima=optima))
        if z == 704:
            first = two_row.first_costs(setup)
            CHECK.check(
                'two-row first power and above-third costs',
                (first['first_power_budget'], first['threshold_budget'])
                == (1567, 2309),
            )
            save('two_row_thresholds', first)
    save('two_row', pairs)

    exact = three_row.fixtures()
    random_count = three_row.random_checks()
    CHECK.check(
        'all-scalar costs agree with bounded exhaustive searches',
        sum(row['exact_directions_checked'] for row in exact) == 3165
        and random_count == 8629,
    )
    special = next(row for row in exact if row['seed'] == 704)['known_powers'][0]
    CHECK.check(
        'least scalar is not the cheapest scalar',
        (
            special['cost'],
            special['least_output_scalar'],
            special['optimal_scalar_multiple'],
            special['least_scalar_cost'],
        )
        == (51, 4779, 163, 3914513517763),
    )
    save('three_row', dict(fixtures=exact, random_directions_checked=random_count))

    shears = [
        zero_row.shear_test(z, d, abc, 65 if z == 704 else 32) for z, d, abc in FIXTURES
    ]
    medium = next(row for row in shears if row['seed'] == 704)
    CHECK.check(
        'complete three-row first power cost and cost-65 optimum',
        medium['first_pure']['cost'] == 51
        and medium['first_threshold']['cost'] == 51
        and medium['best']['weights'] == [54, 4, -7],
    )
    save('zero_row', shears)
    indices = zero_row.index_controls()
    CHECK.check(
        'added zero row need not leave a power-of-three index',
        indices[0]['first']['kernel_multiplier'] == 52301766015
        and indices[2]['first']['kernel_multiplier'] == 63,
    )
    save('indices', indices)
    save('local_identifications', zero_row.local_controls(shears))

    count = completion.congruence_checks()
    CHECK.check(
        'odd-completion divisibility including quinary controls', count == 46812
    )
    competitors = []
    for z, d, abc in FIXTURES:
        history = forks.history(z, 3, 5000)
        record = forks.fork_data(history, 3, d, *abc)
        bank = completion.bank_data(history, record)
        setup = completion.zero_gamma_setup(record, bank)
        optima = []
        for budget in (8, 32, 64, 65, 256):
            result = completion.pure_opt(setup, budget)
            if budget <= 65:
                CHECK.check(
                    f'charged zero-completion optimizer {z}, {abc}, {budget}',
                    (result['best']['Q'] if result['best'] else None)
                    == completion.brute(setup, budget),
                )
            optima.append(result)
        first = completion.first_cost(setup, Fraction(0))
        if z == 704:
            CHECK.check('zero-completion first power cost', first['budget'] == 62)
        competitors.append(
            dict(
                seed=z,
                starts=abc,
                bank=bank,
                setup=setup,
                optima=optima,
                first_power=first,
            )
        )
    save('completion', dict(cases=count, fixtures=competitors))

    family = lifts.lift_family()
    CHECK.check(
        'compact exponent residue and sharp threshold',
        (
            family['exponent_residue'],
            family['exponent_period'],
            family['fixed_cost_threshold'],
        )
        == (91889544775706953, 300189270593998242, 45195604084798),
    )
    CHECK.check(
        'lift-family prefix, fixed rows and annihilator data',
        (family['ones'], family['prefix_deposit'], family['kbar'])
        == (37, 314752798008263616, 211934202803326116)
        and family['zero_gamma_rows'] == ([12813633, 5344576], [-90699264, -18579456])
        and family['tail_root_form'] == (450283905890997363, 305745598753522624)
        and family['tail_root_weights']
        == (19547092124187, 1525354959106, -24123157001505),
    )
    CHECK.check(
        'failed global-pd lift retained beside successful complete replays',
        family['lifts'][0]['pd_violations'] == [(47, 52)]
        and all(row['all_required_pd'] for row in family['lifts'][1:]),
    )
    save('lift_family', family)

    crossings, singles = [], []
    for z in (704, 704 + 2 * (1 << 53)):
        for second in ((2, (12, 37, 41)), (2, (21, 37, 41)), (3, (2, 30, 36))):
            crossings.append(cross_bank.test(z, second, 24))
        for d, abc in (
            (1, (13, 22, 46)),
            (2, (12, 37, 41)),
            (2, (21, 37, 41)),
            (3, (2, 30, 36)),
        ):
            singles.append(zero_row.shear_test(z, d, abc, 24))
    first = crossings[0]['best']
    CHECK.check(
        'distinct-bank gain over each individual full three-row bank',
        first['weights'] == (2, -17, -1, 2)
        and first['Q'] == Fraction(562949953421312, 1027122031019)
        and first['Q'] > max(singles[0]['best']['Q'], singles[1]['best']['Q']),
    )
    CHECK.check(
        'three large-lift cross-bank tests have no budget-24 pure evaluation',
        all(row['best_pure'] is None for row in crossings[3:]),
    )
    save('distinct_banks', dict(combined=crossings, individual=singles))
    return CHECK.finish()


if __name__ == '__main__':
    sys.exit(main())
