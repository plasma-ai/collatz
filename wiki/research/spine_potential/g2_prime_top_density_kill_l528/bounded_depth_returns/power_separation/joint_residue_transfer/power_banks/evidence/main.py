"""Exact finite checks of original-power banks and their paid matching.

Run from the repository root with uv run --no-sync python followed by this
file's path. Uses integers, rational arithmetic and certified modular
precision; floating logarithms only display fees or supplement exact algebra.
Checks three fixed power sources, seven guarded periodic sources, two retained
ordinary nonpowers and separate signed/quinary controls. Formal run patterns
test matching, not orbit existence. No check proves W6, a uniform exceptional
space bound, the imported Subspace Theorem, or unrestricted H2 coverage.
Expected runtime: a few seconds to a minute, depending on large-integer speed.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    bank_costs,
    checking,
    coverage,
    divided_cuts,
    extra_place,
    matching,
    mixed_forms,
    newton_products,
    reduced_banks,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    for name, module in (
        ('divided_cuts', divided_cuts),
        ('bank_costs', bank_costs),
        ('newton_products', newton_products),
        ('extra_place', extra_place),
        ('coverage', coverage),
        ('reduced_banks', reduced_banks),
        ('mixed_forms', mixed_forms),
        ('matching', matching),
    ):
        try:
            results[name] = module.main()
            checker.check(name, checking.checks.passed)
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return checker.finish()

    m = results['matching']
    checker.check('formal_run_domain', m['matching_test']['patterns'] == 4094)
    checker.check(
        'same_source_words',
        [(r['N'], r['word']) for r in m['powers']]
        == [(122420, '3232'), (5334230, '2232232'), (1215047510, '2223322223222')],
    )
    checker.check(
        'literal_periodic_guard_domain',
        [r['guard']['future_word'] for r in m['periodic']]
        == ['', '', '33', '23', '3', '', ''],
    )
    checker.check(
        'power_endpoint_precisions',
        [(r['cuts'][-1]['T'], r['cuts'][-1]['q']) for r in m['powers']]
        == [(14, 17), (23, 26), (42, 47)],
    )
    stress = results['divided_cuts']['stress_word']
    checker.check(
        'accepted_and_departure_distinguished',
        (stress['T_accepted'], stress['T'], stress['exit_depth']) == (42, 45, 1),
    )
    checker.check(
        'nonpower_domain',
        [r['label'] for r in m['nonpowers']] == ['weak_fake', 'strong_fake'],
    )
    checker.check('all_internal_obligations', checking.checks.passed)
    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2, default=str) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
