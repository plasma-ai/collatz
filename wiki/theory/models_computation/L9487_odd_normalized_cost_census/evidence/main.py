"""Reproduce the bounded binary-cost exclusions and exact product controls.

Full command, from the repository root:
uv run --no-sync python wiki/theory/models_computation/L9487_odd_normalized_cost_census/evidence/main.py

Checks canonical language equality and all-input closure for the two retained
invariants; their explicit resolved definitions; five fixed-table rational
Farkas certificates; one expanding-only all-input potential; native integer
cycles; and every reachable normalized table through five states (all sources)
and four states (unit sources). Costs and all certificate replays are exact
integers or Fractions. SciPy/NumPy HiGHS, one worker, discovers census duals;
uncertified answers fail the check. No floating result is itself evidence.

Full runtime is about five minutes. --quick covers only one through three
normalized states, leaving the largest exclusions unchecked, but retains all
fixed-table and language checks. No output files or network access are needed.
This proves only the stated bounded construction exclusions, not convergence,
an obstruction to arbitrary costs, or independent review of the reduction.
"""

import json
from fractions import Fraction

from tools import Checker, evidence_parser

from util.automata import (
    ASSETS, canonical_equal, controls, exact_closure, family_language,
    hull_language, oddpart, require, run, union_control,
)
from util.census import census, literal_edges
from util.weighted import calibrate, linear_problem, product, readout, unit_guard


def control_checks(checker):
    u, v, core = controls()
    checker.check('seven-state language is 0*1(01)*(epsilon|1|101|0001)',
                  canonical_equal(u, family_language()))
    checker.check('58-state language is the saturation of its finite odd core',
                  canonical_equal(v, hull_language(core)))
    orbit, n = [], 31
    while n not in orbit and len(orbit) < 1000:
        orbit.append(n)
        if n == 1:
            break
        n = oddpart(3*n+1)
    checker.check('finite odd core is exactly the halted orbit of 31',
                  orbit[-1] == 1 and sorted(orbit) == core and len(core) == 40)
    for name, pair, size in [('seven-state', u, 35), ('58-state', v, 291)]:
        bad, visited = exact_closure(*pair)
        checker.check(f'{name} complete closure product ({size} states)',
                      bad is None and visited == size)
    ud, uf, size = union_control()
    checker.check('union has 68 states and exact 332-state closure product',
                  len(ud) == 68 and size == 332)
    checker.check('union contains 62 and excludes 41, 9, 14, 25, 38, 19',
                  uf[run(ud, 62)] and all(not uf[run(ud, n)]
                                         for n in (41, 9, 14, 25, 38, 19)))
    gd, gf = unit_guard(ud, uf)
    checker.check('unit guard literal calibration through 9999',
                  all(gf[run(gd, n)] == (uf[run(ud, n)] or n % 3 == 0)
                      for n in range(1, 10000)) and len(gd) == 180)
    return ud, uf


def check_dual(rows, rhs, nvars, values):
    residual = [Fraction(0)]*nvars
    rhs_sum = Fraction(0)
    for index, value in values.items():
        i, weight = int(index), Fraction(value)
        require(0 <= i < len(rows) and weight >= 0, 'Invalid Farkas multiplier')
        rhs_sum += weight*rhs[i]
        for j, coefficient in rows[i].items():
            residual[j] += weight*coefficient
    return not any(residual) and rhs_sum < 0


def fixed_checks(checker, ud, uf):
    data = json.loads((ASSETS / 'fixed_certificates.json').read_text())
    for cert in data['exclusions']:
        gd, gf = unit_guard(ud, uf) if cert['units'] else (ud, uf)
        if cert['table'] == 'initial_run':
            dt = [[1, 0], [1, 1]]
        elif cert['table'] == 'invariant':
            dt = ud
        else:
            k = 1 << cert['depth']
            dt = [[((q << 1) | b) & (k-1) for b in (0, 1)] for q in range(k)]
        require(len(dt) == cert['readout_states'], 'Fixed-table state count')
        states, edges, endings, good, _ = product(dt, gd, gf)
        calibrated = calibrate(dt, gd, gf, edges, endings)
        rows, rhs, variables = linear_problem(len(dt), edges, endings, good)
        name = f"{cert['table']} k={len(dt)}, units={cert['units']}"
        checker.check(name + ' exact coefficient calibration',
                      calibrated == (2624 if cert['units'] else 3934))
        checker.check(name + ' regenerated matrix dimensions',
                      len(rows) == cert['inequalities'] and variables == cert['variables'])
        checker.check(name + ' exact Farkas contradiction',
                      check_dual(rows, rhs, variables, cert['farkas']))

    cert = data['expanding_control']
    dt = cert['transitions']
    weights = [Fraction(w) for w in cert['weights']]
    potentials = {int(q): Fraction(p) for q, p in cert['potentials'].items()}
    _, edges, endings, good, _ = product(dt, ud, uf, expanding_only=True)
    require(set(potentials) == good, 'Expanding-control potential coverage')
    delta = lambda terms: sum((weights[i]*c for i, c in terms), Fraction(0))
    checker.check('expanding-only control has nonnegative costs and exact initial value',
                  all(w >= 0 for w in weights) and potentials[0] == weights[1])
    checker.check('expanding-only control pays every productive transition',
                  all(potentials[j] <= potentials[i] + delta(terms)
                      for i, j, terms, _ in edges))
    checker.check('expanding-only control pays every canonical terminal edge',
                  all(potentials[i] + delta(terms) >= strict
                      for i, terms, strict in endings))
    checker.check('expanding-only coefficient calibration',
                  calibrate(dt, ud, uf, edges, endings, expanding_only=True) == 2023)
    tau = lambda n: ((n+1) & -(n+1)).bit_length()-1
    checker.check('expanding control is the initial-one-run cost on tested odd words',
                  all(readout(dt, weights, n) == tau(n) for n in range(1, 8192, 2)))
    checker.check('two correlated reset failures',
                  oddpart(3*9+1) == 7 and tau(9) < tau(7)
                  and oddpart(3*25+1) == 19 and tau(25) < tau(19))
    path, n = [], 51978239
    for _ in range(9):
        path.append(n)
        n = (3*n+1)//2
    checker.check('retained eight-odd-edge unit path stays outside the union',
                  all(n % 2 == 1 and n % 3 != 0 and not uf[run(ud, n)] for n in path)
                  and [tau(n) for n in path] == list(range(13, 4, -1)))


def native_checks(checker):
    cycles = [(3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
              (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])]
    for a, b, cycle in cycles:
        pairs = list(zip(cycle, cycle[1:] + cycle[:1]))
        checker.check(f'native {a}n{b:+} odd cycle through {cycle[0]}',
                      all(oddpart(a*n+b) == m and n > 1 for n, m in pairs)
                      and any(m > n for n, m in pairs))
    checker.check('3n-1 cycles remain in units; 5n+1 unit flag is not invariant',
                  all(n % 3 for _, _, cycle in cycles[:2] for n in cycle)
                  and 13 % 3 != 0 and ((5*13+1)//2) % 3 == 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    ud, uf = control_checks(checker)
    fixed_checks(checker, ud, uf)
    native_checks(checker)
    for units, maximum in [(False, 3 if args.quick else 5),
                           (True, 3 if args.quick else 4)]:
        words = literal_edges(ud, uf, units)
        checker.check(f'literal source count, units={units}',
                      len(words) == (129 if units else 195))
        for k in range(1, maximum+1):
            count, direct, dual = census(k, words)
            checker.check(f'all {count} reachable k={k} tables excluded, units={units}',
                          direct+dual == count)
            print(f'    one-edge contradictions={direct}, exact LP duals={dual}', flush=True)
    if args.quick:
        print('REDUCED COVERAGE: only k<=3; full k<=5 and unit k<=4 not replayed.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
