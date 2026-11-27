"""Rebuild the complete base-six products and replay every bounded-class dual.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L9490_base_six_cost_census/evidence/main.py

Requires the project tools package, NumPy/SciPy and z3-solver for controls.
Default coverage is all 4032 reachable two-state tables, plus one state,
fixed tables, two-sided word checks and native cycles. --quick keeps all fixed
checks but replays only 256 census tables; it does not establish the census.
Runtime is under a minute. All mathematical comparisons use integers or
Fractions. No solver success cache is accepted and no output is written.
"""

import gzip
import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

from util.checks import run_checks
from util.radix import calibrate, coefficients, problem, product
from util.support import require

ASSETS = Path(__file__).resolve().parent / 'assets'


def dual_holds(rows, rhs, variables, values):
    residual = [Fraction(0)] * variables
    bound = Fraction(0)
    for index, value in values.items():
        i, weight = int(index), Fraction(value)
        require(0 <= i < len(rows) and weight >= 0, 'Invalid dual multiplier')
        bound += weight * rhs[i]
        for j, coefficient in rows[i].items():
            residual[j] += weight * coefficient
    return not any(residual) and bound < 0


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls = run_checks()
    checker.check('both directions of four canonical languages through four digits',
                  [r['pairs'] for r in controls['two_sided_language_checks']]
                  == [1078, 719, 1078, 905])
    checker.check('native cycles cancel every cost but have positive strict margins',
                  [r['strict_edges'] for r in controls['controls']] == [2, 7, 3, 3])
    checker.check('all eight retained odd edges have the actual target',
                  len(controls['path']) == 9 and controls['path'][-1] == 1332145439)
    checker.check('universal weak halving positive controls in both encodings',
                  controls['halving_length_control']['verdict'] == 'SAT_CERTIFIED'
                  and controls['symbolic_halving_length_control'])
    fixed = json.loads((ASSETS / 'fixed_duals.json').read_text())
    checker.check('all seven named native unit structures are retained',
                  sorted(len(row['table']) for row in fixed if row['units'])
                  == [1, 5, 6, 7, 14, 16, 36] and len(fixed) == 10)
    for number, cert in enumerate(fixed):
        dt = cert['table']
        _, edges, terminals, good = product(
            dt, multiplier=cert['multiplier'], offset=cert['offset'], units=cert['units'])
        count = calibrate(dt, 6, cert['multiplier'], cert['offset'], cert['units'], edges, terminals)
        rows, rhs, variables = problem(len(dt), 6, edges, terminals, good)
        checker.check(f'fixed table {number}: exact coefficients on every source below 4096',
                      count == (2729 if cert['units'] else 4094))
        checker.check(f'fixed table {number}: exact Farkas contradiction',
                      len(rows) == cert['inequalities'] and variables == cert['variables']
                      and dual_holds(rows, rhs, variables, cert['farkas']))
    with gzip.open(ASSETS / 'two_state_duals.json.gz', 'rt') as stream:
        census = json.load(stream)
    records = census['records']
    codes = [r['code'] for r in records]
    expected = {code for code in range(4096) if code & 63}
    checker.check('complete distinct census of reachable two-state tables',
                  census['base'] == 6 and census['states'] == 2 and census['units']
                  and len(codes) == len(set(codes)) == 4032 and set(codes) == expected)
    selected = records[:256] if args.quick else records
    for cert in selected:
        code = cert['code']
        dt = [[(code >> (6*q+b)) & 1 for b in range(6)] for q in range(2)]
        _, edges, terminals, good = product(dt, units=True)
        rows, rhs, variables = problem(2, 6, edges, terminals, good)
        require(len(rows) == cert['inequalities'] and variables == cert['variables'],
                f'Census dimensions disagree for table {code}')
        require(dual_holds(rows, rhs, variables, cert['farkas']),
                f'Invalid census dual for table {code}')
    checker.check(f'all {len(selected)} selected full-product contradictions replayed', True)
    candidate = json.loads((ASSETS / 'four_state_candidate.json').read_text())
    dt = candidate['table']
    weights = [Fraction(w) for w in candidate['weights']]
    require(len(dt) == 4 and len(weights) == 28 and all(w >= 0 for w in weights),
            'Invalid four-state candidate')

    def cost(n):
        return sum((weights[j]*v for j, v in coefficients(dt, n, 6).items()), Fraction(0))

    def target(n):
        return (3*n+1)//2 if n & 1 else n//2

    sample = candidate['sample_sources']
    checker.check('four-state candidate pays all sixty literal seed edges',
                  len(sample) == 60 and 110 not in sample
                  and all(n > 1 and n % 3 and cost(n)-cost(target(n)) >= (n & 1)
                          for n in sample))
    checker.check('the same candidate fails the actual even unit edge 110->55',
                  candidate['source'] == 110 and candidate['target'] == target(110) == 55
                  and cost(110)-cost(55) == Fraction(candidate['difference']) == -12861)
    if args.quick:
        print('REDUCED COVERAGE: only 256 of 4032 two-state duals replayed.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
