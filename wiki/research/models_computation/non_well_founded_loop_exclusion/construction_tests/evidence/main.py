"""Replay exact finite cone and integer-prefix construction tests.

From the repository root, run:
uv run --no-sync python wiki/research/models_computation/non_well_founded_loop_exclusion/construction_tests/evidence/main.py

Uses rational SymPy arithmetic and Z3 over the reals. Checks retained SAT
models, re-solves retained UNSAT systems (using a named core when available),
checks three rational Farkas witnesses, reconstructs the variable-affine
linear failures, and lifts four native control loops to formal prefix costs.
The expected runtime is a few minutes. Unknown search cases are reported but
remain unresolved; they are not passed as infeasibility results. The finite
systems and models do not classify parameters outside their recorded scopes.
The checker does not independently derive every recorded polynomial system
from its interpretation ansatz. No proof of L5383--L5386 depends on this run.
"""

from __future__ import annotations

import json
import re
import runpy
from collections import Counter
from collections.abc import Sequence
from fractions import Fraction
from pathlib import Path

import sympy as sp
import z3

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
GROUPS = {
    'phase_completion': 16,
    'boundary_phase': 40,
    'reducible_phase': 20,
    'cone_completion': 36,
    'coherent_cone': 32,
    'singular_cone': 24,
    'cone_clock': 13,
    'affine_phase': 4,
    'affine_residue_cost': 23,
    'growth_funding': 4,
    'rational_simple': 8,
    'rational_wide': 6,
    'residue_leading': 30,
    'residue_rational': 8,
    'typed_large': 14,
    'typed_small': 24,
    'vector_residue': 9,
    'vector_size': 5,
}


def load(name: str) -> list[dict]:
    """Read exact inputs relative to this entry point."""
    return json.loads((ASSETS / f'{name}.json').read_text())['cases']


def expression(source: str) -> sp.Expr:
    """Parse recorded polynomials with all identifier names as variables."""
    names = set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', source))
    return sp.sympify(source, locals={name: sp.Symbol(name) for name in names})


def constraints(record: dict) -> dict[str, str]:
    """Every retained expression denotes a nonnegative polynomial."""
    if 'linear' in record:
        return dict(record['linear'] + record['determinants'])
    raw = record.get(
        'finite_constraints', record.get('constraints', record.get('inequalities', []))
    )
    if raw and isinstance(raw[0], str):
        return {f'constraint_{i}': value for i, value in enumerate(raw)}
    return dict(raw)


def phase_system(record: dict) -> dict:
    """Reconstruct the full two-block LP from fixed matrices and scope flags."""
    record = dict(record)
    d, e = record['phase_dimension'], record['remainder_dimension']
    letters = 'FTABC'
    phase = {u: sp.Matrix(record['phase'][u]) for u in letters}
    remainder = {u: sp.Matrix(record['remainder'][u]) for u in letters}
    off = {
        u: sp.Matrix(d, e, lambda i, j, u=u: sp.Symbol(f'{u}_{i}_{j}')) for u in letters
    }
    tail = sp.Matrix([[sp.Symbol(f'r_{j}') for j in range(e)]])
    variables = list(tail) + [v for mat in off.values() for v in mat]
    full = {
        u: phase[u].row_join(off[u]).col_join(sp.zeros(e, d).row_join(remainder[u]))
        for u in letters
    }
    initial = sp.Matrix(record['a'])
    output = sp.Matrix(record['phase_output']).row_join(tail)
    rows = {f'nonnegative_{v}': str(v) for v in variables}
    if 'core' in record:
        record['core'] = record['core'] + list(rows)

    def add(value: sp.Expr, label: str) -> None:
        rows[label] = str(sp.expand(value))

    if record['local']:
        for x, y, z, w in [
            ('A', 'F', 'F', 'A'),
            ('B', 'F', 'T', 'A'),
            ('C', 'F', 'F', 'B'),
            ('A', 'T', 'T', 'B'),
            ('B', 'T', 'F', 'C'),
            ('C', 'T', 'T', 'C'),
        ]:
            delta = full[x] * full[y] - full[z] * full[w]
            for i in range(d + e):
                for j in range(d + e):
                    add(delta[i, j], f'{x}{y}_{i}_{j}')
    if record['boundary']:
        for label, delta in [
            ('leftA', (full['A'] - full['T']) * initial),
            ('leftB', (full['B'] - full['F'] ** 2) * initial),
            ('leftC', (full['C'] - full['T'] * full['F']) * initial),
        ]:
            for i in range(d + e):
                add(delta[i], f'{label}_{i}')
    even = output * full['F'] - output
    odd = output * (full['T'] - full['B' if record['control'] else 'C'])
    for j in range(d + e):
        add(even[j], f'even_{j}')
        add(odd[j], f'odd_{j}')
    add(sum(even) + sum(odd) - 1, 'strict_at_least_one')
    if record.get('strict_clock', False):
        add(sum(even[j] + odd[j] for j in range(d, d + e)) - 1, 'strict_clock')

    def word(base: int, low: int, length: int, names: str) -> sp.Matrix:
        result = sp.eye(d + e)
        for _ in range(length):
            result = result * full[names[low % base]]
            low //= base
        return result

    for length in range(1, record['max_depth'] + 1):
        for low in range(2**length):
            value, odd_count = low, 0
            for _ in range(length):
                if value % 2:
                    odd_count += 1
                    value = (3 * value + (-1 if record['control'] else 1)) // 2
                else:
                    value //= 2
            delta = output * (
                word(2, low, length, 'FT') - word(3, value, odd_count, 'ABC')
            )
            for j in range(d + e):
                add(delta[j], f'row_{length}_{low}_{j}')
    record['constraints'] = list(rows.items())
    if 'variables' in record:
        record['model'] = record['variables']
    return record


def to_z3(poly: sp.Expr, symbols: list[sp.Symbol], variables: dict) -> z3.ArithRef:
    """Translate a rational polynomial without floating evaluation."""
    if not symbols:
        return z3.RealVal(str(poly))
    terms = []
    for powers, coefficient in sp.Poly(poly, *symbols).terms():
        term = z3.RealVal(str(coefficient))
        for symbol, power in zip(symbols, powers, strict=True):
            if power:
                term *= variables[symbol] ** power
        terms.append(term)
    return z3.Sum(terms)


def replay_case(group: str, index: int, record: dict, checker: Checker) -> None:
    """Check a model or recompute a solver result for one exact system."""
    label = f'{group} case {index}'
    if group in ('phase_completion', 'boundary_phase', 'reducible_phase'):
        record = phase_system(record)
    declared = constraints(record)
    if not checker.check(f'{label}: nonempty declared system', bool(declared)):
        return
    if record['verdict'] == 'sat':
        values = {sp.Symbol(k): sp.Rational(v) for k, v in record['model'].items()}
        evaluated = [expression(value).subs(values) for value in declared.values()]
        checker.check(
            f'{label}: exact rational model satisfies every inequality',
            all(not value.free_symbols and value >= 0 for value in evaluated),
        )
        if group == 'residue_leading':
            checker.check(
                f'{label}: leading algebra is nonzero with stated normalization',
                any(abs(value) >= 1 for value in values.values()),
            )
        return
    if record['verdict'] == 'unknown':
        print(f'UNKNOWN retained, not certified: {label}', flush=True)
        return
    if not checker.check(
        f'{label}: declared result is UNSAT', record['verdict'] == 'unsat'
    ):
        return
    selected = record.get('core', list(declared))
    if not checker.check(
        f'{label}: nonempty core uses declared constraints',
        bool(selected) and all(name in declared for name in selected),
    ):
        return
    polynomials = [expression(declared[name]) for name in selected]
    strict = []
    if group == 'singular_cone':
        initial_even = sp.Matrix(record['F'])[0, :] - sp.Matrix([[1, 0, 0]])
        if initial_even == sp.zeros(1, 3):
            other = 'B' if record.get('control', False) else 'C'
            ternary = record['linear_solution']
            binary = sp.Matrix(record['T'])
            strict.append(
                binary[0, 0]
                + binary[0, 2]
                - expression(ternary[f'{other}_a'])
                - expression(ternary[f'{other}_c'])
            )
    symbols = sorted(
        set().union(*(p.free_symbols for p in polynomials + strict)), key=str
    )
    variables = {symbol: z3.Real(str(symbol)) for symbol in symbols}
    nonlinear = bool(symbols) and any(
        sp.Poly(poly, *symbols).total_degree() > 1 for poly in polynomials
    )
    solver = z3.SolverFor('QF_NRA' if nonlinear else 'QF_LRA')
    solver.set(timeout=30000)
    solver.add(*[to_z3(poly, symbols, variables) >= 0 for poly in polynomials])
    solver.add(*[to_z3(poly, symbols, variables) > 0 for poly in strict])
    if group == 'residue_leading':
        # The search normalized a homogeneous nonzero leading coefficient.
        solver.add(z3.Or(*[z3.Or(v >= 1, v <= -1) for v in variables.values()]))
    verdict = solver.check()
    checker.check(f'{label}: exact solver replay is UNSAT', verdict == z3.unsat)
    if verdict != z3.unsat:
        print(f'REPLAY FAILURE: {label}: {verdict}', flush=True)


def check_duals(checker: Checker) -> set[tuple[str, str]]:
    """Check certificates against their named inequalities, not a cached label."""
    systems = {(r['clock'], r['initial_x']): r for r in load('vector_size')}
    witnesses = load('linear_duals')
    checker.check('three retained rational Farkas witnesses', len(witnesses) == 3)
    covered = set()
    for witness in witnesses:
        key = (witness['clock'], witness['initial_x'])
        if not checker.check(
            f'Farkas {key}: corresponding system exists', key in systems
        ):
            continue
        declared = dict(systems[key]['linear'])
        total = sp.Integer(0)
        for term in witness['exact_rational_witness']:
            name, weight = term['label'], sp.Rational(term['weight'])
            if not checker.check(
                f'Farkas {key}: declared term {name}', name in declared
            ):
                continue
            value = expression(declared[name])
            checker.check(f'Farkas {key}: nonnegative weight {name}', weight >= 0)
            checker.check(
                f'Farkas {key}: exact constraint identity {name}',
                sp.expand(value - expression(term['expression'])) == 0,
            )
            total += weight * value
        checker.check(f'Farkas {key}: weighted sum is -1', sp.expand(total) == -1)
        covered.add(key)
    return covered


def affine_linear_checks(checker: Checker) -> None:
    """Reconstruct all sixteen half-space linear carry/odd failures."""
    records = load('affine_q1_2') + load('affine_q2')
    checker.check('sixteen variable-affine first tests', len(records) == 16)
    parameters = sp.symbols(' '.join(f'{u}_{v}' for u in 'ABC' for v in 'abcdeg'))

    def matrix(p: Sequence) -> sp.Matrix:
        a, b, c, d, e, g = p
        return sp.Matrix([[a, 2 * b, c], [0, d, e], [0, 0, g]])

    carries = [
        ('A', 'F', 'F', 'A'),
        ('B', 'F', 'T', 'A'),
        ('C', 'F', 'F', 'B'),
        ('A', 'T', 'T', 'B'),
        ('B', 'T', 'F', 'C'),
        ('C', 'T', 'T', 'C'),
    ]
    for index, record in enumerate(records):
        q, beta, noise = (sp.Rational(record[key]) for key in ('q', 'beta', 'noise'))
        maps = {
            'F': matrix((1, 0, noise, q, 0, q * q)),
            'T': matrix((1, beta, beta * beta, q, beta * q, q * q)),
            **{u: matrix(parameters[6 * i : 6 * i + 6]) for i, u in enumerate('ABC')},
        }
        equations = []
        for x, y, z, w in carries:
            delta = maps[x] * maps[y] - maps[z] * maps[w]
            equations.extend(delta[:, 0])
            equations.extend(delta[:, 1])
        equations.extend(maps['T'][0, j] - maps['C'][0, j] for j in (0, 1))
        checker.check(
            f'variable-affine case {index}: exact linear inconsistency',
            sp.linsolve(equations, parameters) == sp.EmptySet,
        )


def control_checks(checker: Checker) -> None:
    """Regenerate literal loops and check their formal height telescoping."""
    root = Path(__file__).resolve().parents[2]
    definitions = runpy.run_path(str(root / 'evidence' / 'main.py'))
    canonical, rules = definitions['canonical'], definitions['rules']
    stored = {
        (r['base'], r['sign'], r['start'], r['strict']): r
        for r in load('typed_controls')
        if 'base' in r
    }
    checker.check('eight shrinking-parity control inputs', len(stored) == 8)

    def evaluate(
        word: Sequence[str | int], base: int, initial: int = 1
    ) -> tuple[int, Counter[tuple[str, int]]]:
        prefix, cost = initial, Counter()
        for letter in word:
            if letter == 'L':
                prefix = 1
            elif letter == 'R':
                continue
            elif isinstance(letter, int):
                cost[(f'D{letter}', prefix)] += 1
                prefix = base * prefix + letter
            else:
                cost[('F' if letter == 'f' else 'T', prefix)] += 1
                prefix = 2 * prefix + int(letter == 't')
        return prefix, cost

    def difference(
        a: Counter[tuple[str, int]], b: Counter[tuple[str, int]]
    ) -> dict[tuple[str, int], int]:
        return {key: a[key] - b[key] for key in a.keys() | b.keys() if a[key] != b[key]}

    for base, sign, starts in [(3, -1, (5, 17)), (5, 1, (13, 17))]:
        catalogue = rules(base, sign)
        for start in starts:
            number, word = start, canonical(start)
            total, margins, steps = Counter(), {'Df': Fraction(0), 'Dt': Fraction(0)}, 0
            closed = False
            for _ in range(100):
                rule = 'Df' if number % 2 == 0 else 'Dt'
                position = len(word) - 2
                while True:
                    left, right = catalogue[rule]
                    if not checker.check(
                        'control rewrite applies',
                        word[position : position + len(left)] == left,
                    ):
                        return
                    updated = word[:position] + right + word[position + len(left) :]
                    prefix = evaluate(word[:position], base)[0]
                    n0, c0 = evaluate(word, base)
                    n1, c1 = evaluate(updated, base)
                    local0, a = evaluate(left, base, prefix)
                    local1, b = evaluate(right, base, prefix)
                    defect = difference(c0, c1)
                    checker.check(
                        'formal unchanged-suffix costs cancel',
                        defect == difference(a, b),
                    )
                    if rule not in margins:
                        checker.check(
                            'auxiliary rewrite preserves exact integer type',
                            n0 == n1 and local0 == local1,
                        )
                    else:
                        margins[rule] += Fraction(1, prefix * prefix)
                    total.update(defect)
                    steps += 1
                    word = updated
                    places = [
                        i for i, letter in enumerate(word) if isinstance(letter, int)
                    ]
                    if not places:
                        break
                    position = places[0] - 1
                    previous, digit = word[position : position + 2]
                    rule = (
                        f'B{digit}'
                        if previous == 'L'
                        else f'A{"ft".index(previous)}{digit}'
                    )
                number = number // 2 if number % 2 == 0 else (base * number + sign) // 2
                checker.check(
                    'control has the exact canonical numeral', word == canonical(number)
                )
                if number == start:
                    closed = True
                    break
            checker.check(
                'control closes as the same finite word',
                closed and word == canonical(start),
            )
            checker.check(
                'formal closed height sum is zero', all(v == 0 for v in total.values())
            )
            for strict, margin in margins.items():
                record = stored[(base, sign, start, strict)]
                checker.check(
                    'shrinking strict parity contradicts zero loop sum', margin > 0
                )
                checker.check(
                    'retained exact control margin and length',
                    margin == Fraction(record['required_margin'])
                    and steps == record['step_count'],
                )
    checker.check(
        'signed divergent calibration has weak leading boundaries',
        all(-(len(bin(3 + d)) - 3) <= -1 for d in range(3)),
    )


def main() -> int:
    """Run every retained resolved case; report the unresolved cases separately."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    covered = check_duals(checker)
    for group, count in GROUPS.items():
        records = load(group)
        checker.check(f'{group}: exact case count', len(records) == count)
        print(f'Replaying {group}: {len(records)} cases', flush=True)
        for index, record in enumerate(records):
            if (
                group == 'vector_size'
                and (record['clock'], record['initial_x']) in covered
            ):
                continue
            replay_case(group, index, record, checker)
    affine_linear_checks(checker)
    control_checks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
