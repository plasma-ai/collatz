"""Check reciprocal conductors, paid return stacks and adaptive transitions.

Five sequential probes and direct replay of mathematical input certificates.
Expected runtime: under a few minutes on one core. Infinite claims require
the owning arguments; finite arithmetic does not supply a divergent source.
"""

import ast
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))

from sympy import Matrix
from formal_stacks import matrix, out, prefixes, valuation
from integer_lattice import kernel, orbit
from occurrence import allowed, exponent, occurrence_certificate

NAMES = ('conductors', 'multiple_returns', 'finite_probes', 'formal_stacks', 'occurrence')


def check_original_row(check, row, index, adaptive=False):
    z = row['y'] if adaptive else row['z']
    T = 0 if adaptive else row['T']
    word = row.get('word', 'EECECECEECEC')
    n = row['delay'] if adaptive else 3
    c = row['c']
    states, P, tape = orbit(z, T + len(word))
    check.check(index + '_word', tape[T:] == word and int(states[T]) == row['y'])
    S = len(word) - n
    check.check(index + '_support', len(c) == S + 1)
    if len(c) != S + 1:
        return
    stack = [tuple(sum(c[j] * P[T + j + i][k] for j in range(S + 1))
                   for k in (0, 1)) for i in range(n + 1)]
    check.check(index + '_genuine_zeros', all(A % 2 and A*z + B == 0
                                            for A, B in stack[:n]))
    F = stack[-1]
    g = gcd(*F)
    value = F[0]*z + F[1]
    check.check(index + '_nonzero', g > 0 and g % 2 == 1 and value != 0)
    if g <= 0 or not value:
        return
    f = tuple(x // g for x in F)
    precision = valuation(value // g)
    quality = Fraction(2**precision, sum(map(abs, f)))
    check.check(index + '_primitive', f == tuple(row['primitive']) and gcd(*f) == 1)
    check.check(index + '_content', g == row['full_content' if adaptive else 'content'])
    check.check(index + '_precision', precision == row['precision'])
    check.check(index + '_quality', quality == Fraction(row['quality'])
                and Fraction(3, 4)*z <= quality <= z)
    check.check(index + '_original_price', sum(map(abs, c)) == row['price'])
    if not adaptive:
        check.check(index + '_raw', F == tuple(row['raw']))


def check_assets(check):
    data = json.loads((HERE / 'assets/certificates.json').read_text())
    templates = data['templates']
    check.check('input_template_count', len(templates) == 20)
    words = set()
    for number, rec in enumerate(templates):
        label = f'template_{number}'
        word, y = rec['word'], rec['y']
        words.add(word)
        check.check(label + '_language', len(word) == 12 and word[0] == 'E'
                    and word in allowed(12) and orbit(y, 12)[2] == word)
        M, H, R = matrix(word), Matrix(rec['H']), Matrix(rec['right_lifts'])
        minor = M[:, rec['pivot_columns']].det()
        check.check(label + '_minor', minor != 0 and minor == rec['minor'])
        check.check(label + '_column_inclusion', all(q.q == 1 for q in H.inv()*M))
        check.check(label + '_basis_lifts', M*R == H)
        e = exponent(H)
        check.check(label + '_annihilator', e == rec['annihilator']
                    and valuation(e) == rec['dyadic_exponent'] <= 12
                    and e // 2**valuation(e) == rec['odd_exponent'])
        P = prefixes(word)
        rows = [[P[j+i][0]*y + P[j+i][1] for j in range(10)] for i in range(3)]
        K = kernel(rows, 10)
        outputs = Matrix([out(P, c, 3) for c in K]).T
        O = Matrix(rec['output_H'])
        check.check(label + '_output_inclusion', all(q.q == 1 for q in O.inv()*outputs))
        for j, c in enumerate(rec['output_lifts']):
            check.check(label + f'_output_lift_{j}',
                        out(P, c, 3) == tuple(O.col(j))
                        and all(out(P, c, i)[0]*y + out(P, c, i)[1] == 0
                                for i in range(3)))
        odd_columns = [j for j in range(2) if O[0, j] % 2]
        check.check(label + '_odd_output', bool(odd_columns))
        if odd_columns:
            j = odd_columns[0]
            r = valuation(int(O.det()))
            phase = int(O[1, j])*pow(int(O[0, j]), -1, 2**r) % 2**r
            check.check(label + '_open_phase', r == rec['r'] and phase == rec['phase']
                        and (phase + y) % 2**r == 0)
    rebuilt_graph = json.loads(json.dumps(occurrence_certificate(words)))
    check.check('input_avoidance_graph', rebuilt_graph == data['occurrence'])
    p = data['prototype']
    M, H, R = matrix(p['word']), Matrix(p['H']), Matrix(p['right_lifts'])
    check.check('input_prototype', M == Matrix(p['M']) and M*R == H
                and all(q.q == 1 for q in H.inv()*M))
    for i, row in enumerate(data['original_source_rows'] + p['original_source_rows']):
        check_original_row(check, row, f'original_input_{i}')
    for i, row in enumerate(data['adaptive_paid_rows']):
        check_original_row(check, row, f'adaptive_input_{i}', adaptive=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for driver in sorted((HERE / 'util').glob('*.py')):
        check.check(driver.stem + '_explicit_guards', not any(
            isinstance(node, ast.Assert) for node in ast.walk(ast.parse(driver.read_text()))))
    check_assets(check)
    reports = {}
    for name in NAMES:
        result = subprocess.run(
            [sys.executable, *(['-O'] if sys.flags.optimize else []),
             str(HERE / 'util' / (name + '.py')), str(output / (name + '.json'))],
            cwd=ROOT, capture_output=True, text=True, check=False)
        (output / (name + '.stdout')).write_text(result.stdout)
        (output / (name + '.stderr')).write_text(result.stderr)
        check.check(name + '_arithmetic', result.returncode == 0, result.stderr[-4000:])
        if result.returncode:
            return check.finish()
        try:
            reports[name] = json.loads((output / (name + '.json')).read_text())
        except (OSError, ValueError) as exc:
            check.check(name + '_report', False, repr(exc))
            return check.finish()
    c, m, f, p, o = (reports[name] for name in NAMES)
    checks = {
        'conductor_coverage': c['counts'] == dict(retained_recurrences=550,
            convolution=1850, phase_prefix=2204, valuation_bounds=2775,
            controls=1092, depth_one_escape=2047, newton_bounds=2815),
        'joint_extensions': m['complete_extensions'] == 248,
        'same_source_content': [r['content'] for r in m['same_direction']] == [87, 2523]
            and all(r['primitive'] == [1, 26] and r['Q'] == '64/27' for r in m['same_direction']),
        'finite_search_scope': [r['genuine_tested'] for r in f['paid_tests']] == [6250, 1550, 250],
        'deduplicated_mantissa_scope': f['residue_mantissa']['deduplicated_states'] == 325,
        'prototype_lift_coverage': p['exact_lift_tests'] == 350,
        'finite_template_coverage': len(o['templates']) == 20 and o['finite_lift_tests'] == 1600,
        'original_rows': len(o['original_source_rows']) == 16
            and len({r['z'] for r in o['original_source_rows']}) == 5,
        'symbolic_boundary_coverage': len(o['single_transition']['symbolic_boundary_identities']) == 8,
        'one_transition_coverage': o['single_transition']['column_identities'] == 355,
        'adaptive_conductor_coverage': len(o['adaptive_conductor_tests']) == 16,
        'adaptive_rank_coverage': [r['length'] for r in o['single_transition']['adaptive_two_transition_tests']]
            == [22, 32, 52, 82, 132],
        'charged_selected_contents': [r['full_content'] for r in o['adaptive_paid_rows']] == [9, 1],
        'charged_price_upper_bounds': [r['price'] for r in o['adaptive_paid_rows']] == [446853, 46790099],
    }
    for name, okay in checks.items():
        check.check(name, okay)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
