"""Reconstruct the finite evidence for L1227--L1232 and their countertests.

From the repository root:
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/reset_configurations/evidence/main.py

Exact coverage: the actual K6 C3 two-bit period, complete K6/K8 delayed-reset
decoration counts for both nine-state lifts, finite monoids and canonical
factors, reset-column absorption probabilities, reduced-kernel identities,
the 111-count Gram matrix, return loops, named failure witnesses and controls.
Arithmetic is integer/rational except for explicitly labeled seeded ancillary
twist diagnostics. Universal mixing and comparison theorems require the proofs.
Dependencies: repository Python environment, NumPy and the retained
joint_configurations/evidence/util tail and group helpers. No network or Lean.
Expected full runtime: about fifteen seconds, under 2 GiB, one thread.
--quick omits the complete K8 sweeps and explicitly reports the reduced scope.
Outputs are disposable; the entry point reconstructs all mathematical objects.
"""

from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import last_bit_checks as last
import reset_checks as reset
from wall_words import wall_constants


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    inputs = json.loads((HERE / 'assets/inputs.json').read_text())
    references = json.loads((HERE / 'assets/reference_counts.json').read_text())
    checker.check(
        'declared walls and complete count domains',
        [w['K'] for w in inputs['walls']] == [6, 8]
        and set(references)
        == {'c3', 'zero_reset_k6', 'zero_reset_k8', 'multi_reset_k6', 'multi_reset_k8'},
    )
    checker.check(
        'declared ancillary and direct-column diagnostic domains',
        inputs['twist_diagnostics'] == dict(seed=123, trials=100, ancillary_dimension=2)
        and inputs['direct_column_checks']
        == dict(samples_per_wall=258, random_samples=256, seed_offset=100),
    )
    print(
        'SCOPE: finite exact objects and named diagnostic samples; no certificate of termination.'
    )

    def run(label, key, function, compare=False):
        try:
            value = function()
            (output / f'{key}.json').write_text(json.dumps(value, indent=2) + '\n')
            if compare:
                expected = references[key]
                observed = {name: value[name] for name in expected}
                checker.check(label, observed == expected)
            else:
                checker.check(label, True)
            return value
        except (
            ArithmeticError,
            OSError,
            ValueError,
            TypeError,
            IndexError,
            KeyError,
        ) as error:
            checker.check(label, False, str(error))
            return None

    run('rank-one base monoid and finite endpoint counts', 'rank_one', last.first_reset)
    run('exact 111-count two-step Gram matrix', 'window_three', last.window3)
    run('failed C3 loop and corrected return word', 'return_loops', last.repaired_loops)
    run(
        'one-letter-reset minimum ideal and every canonical factor',
        'zero_monoid',
        last.nonlocal_c3,
    )
    run(
        '972 exact kernels, rational loss polynomial and 100 floating twist diagnostics',
        'zero_kernels',
        last.nonlocal_identities,
    )
    run(
        'rank-one base six actual K6 transition brackets',
        'rank_one_brackets',
        last.reset_tail,
    )
    run(
        'all 144 actual K6 C3 two-bit counts and named maximizing witness',
        'c3',
        last.c3_bracket,
        compare=True,
    )

    try:
        elems, ix, mul, finite = reset.monoid()
        checker.check(
            'multi-letter monoid, 21-state exact absorption and finite-chain reachability',
            finite['order'] == 90
            and finite['transient_quotient_states'] == 21
            and finite['absorption_probabilities'] == ['2/5', '2/5', '1/5']
            and finite['expected_reset_length'] == '16',
        )
        (output / 'multi_monoid.json').write_text(json.dumps(finite, indent=2) + '\n')
        run(
            '486 exact reduced kernels, return loops and reset-profile overlap',
            'multi_kernels',
            lambda: reset.kernel_checks(elems),
        )
    except (
        ArithmeticError,
        OSError,
        ValueError,
        TypeError,
        IndexError,
        KeyError,
    ) as error:
        checker.check('multi-letter finite structure', False, str(error))
        elems = None

    for wall in inputs['walls']:
        K = wall['K']
        sigma, k, m, b, D = wall_constants(K)
        checker.check(
            f'actual affine wall parameters K={K}',
            (k, m, b, D) == (wall['k'], wall['m'], wall['b'], wall['D'])
            and D > 0
            and '111' not in sigma + sigma,
        )
        if args.quick and K == 8:
            print('QUICK: skipping both complete K8 nine-state decoration sweeps.')
            continue
        run(
            f'one-letter-reset complete period, all counts and bracket witness K={K}',
            f'zero_reset_k{K}',
            lambda: last.nonlocal_tail(K),
            compare=True,
        )
        if elems is not None:
            run(
                f'multi-letter-reset complete period, all counts and bracket witness K={K}',
                f'multi_reset_k{K}',
                lambda: reset.tail(K, elems, ix, mul),
                compare=True,
            )

    for row in inputs['cycles']:
        a, c, values = row['multiplier'], row['offset'], row['values']
        images = [(a * x + c) // 2 if x % 2 else x // 2 for x in values]
        checker.check(
            f'positive cyclic control {a}x{c:+}',
            min(values) > 0 and images == values[1:] + values[:1],
        )
        parities = [x % 2 for x in values]
        checker.check(
            f'control {a}x{c:+} avoids cyclic 111',
            all(sum((parities + parities)[i : i + 3]) < 3 for i in range(len(values))),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
