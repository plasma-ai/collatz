"""Exact evidence for uniform paid sections and complete evaluated images.

Checks symbolic and finite parameter identities, retained integer polynomial
sections on whole cylinders, original-source rows, and scoped formal controls.
Run this file from the repository environment; runtime is a few seconds.
No finite test proves arbitrary-H2 occurrence or a same-source height rate.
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
from selection_probes import prefixes, pairs, form, val2


def polynomial_obligations(rec):
    """Expand every coefficient; no source sampling or search is used."""
    r = rec['r']
    word = 'EC'*r + 'EEC'*2
    P = prefixes(word)
    N = len(word)
    p = 4**r
    expected = ([9*p, 0], [9*(-pow(9, -1, p) % p), 2])
    positions = [0, 1, 2, 3] + list(range(2*r-2, 2*r+3))
    y0 = -P[-1][1]*pow(P[-1][0], -1, 2**N) % 2**N
    coeff = rec['row_polynomials']
    shape = (rec['positions'] == positions and rec['y0'] == y0
             and rec['modulus'] == 2**N and rec['target'] in expected
             and len(coeff) == 3
             and all(len(row) == 9 and all(type(c) is int for c in row)
                     for row in coeff))
    if not shape:
        return [False]
    obligations = [True]
    for i in range(4):
        for degree in range(4):
            value = 0
            for j, position in enumerate(positions):
                a, b = P[position+i]
                if degree < 3:
                    value += coeff[degree][j]*(a*y0+b)
                if degree >= 1:
                    value += coeff[degree-1][j]*a*2**N
            obligations.append(value == 0)
    for k in (0, 1):
        for degree in range(3):
            value = sum(coeff[degree][j]*P[position+4][k]
                        for j, position in enumerate(positions))
            obligations.append(value == (rec['target'][k] if degree == 0 else 0))
    return obligations


def check_assets(check):
    data = json.loads((HERE / 'assets/quadratic_sections.json').read_text())
    rows = data['sections']
    expected = {(r, tuple(target)) for r in range(3, 11)
                for target in ([9*4**r, 0],
                               [9*(-pow(9, -1, 4**r) % 4**r), 2])}
    observed = {(rec['r'], tuple(rec['target'])) for rec in rows}
    check.check('polynomial_input_coverage', len(rows) == 16 and observed == expected)
    for i, rec in enumerate(rows):
        check.check(f'whole_cylinder_polynomial_{i}', all(polynomial_obligations(rec)))
    changed = json.loads(json.dumps(rows[0]))
    changed['row_polynomials'][0][0] += 1
    check.check('polynomial_negative_control', not all(polynomial_obligations(changed)))
    cal = json.loads((HERE / 'assets/calibration.json').read_text())
    check.check('arc_word_domain', set(cal['arc_word']) == {'E', 'C'}
                and cal['arc_word'].count('C') == 400
                and 'CC' not in cal['arc_word'] and 'EEE' not in cal['arc_word'])
    inputs = [(rec, rec['z'], rec['T'], 1) for rec in cal['first_lifts']]
    inputs += [(rec, 28, 0, 1) for rec in cal['extensions']]
    inputs += [(rec, rec['z'], rec['T'], 4) for rec in cal['selected_original_rows']]
    check.check('original_input_coverage',
                [len(cal[key]) for key in ('first_lifts', 'extensions', 'selected_original_rows')]
                == [4, 5, 7] and len(inputs) == 16)
    for i, (rec, z, T, delay) in enumerate(inputs):
        c = rec['c']
        P = pairs(z, T + len(c) - 1 + delay)[T:]
        Fs = [form(c, P, k) for k in range(delay+1)]
        A, B = Fs[-1]
        g = gcd(A, B)
        value = A*z+B
        check.check(f'input_{i}_zeros',
                    Fs[0][0] % 2 == 1 and all(a*z+b == 0 for a,b in Fs[:-1]))
        check.check(f'input_{i}_raw', list(Fs[-1]) == rec['raw'])
        check.check(f'input_{i}_content', g == rec.get('content', rec.get('scalar'))
                    and g > 0 and g % 2 == 1 and value != 0)
        check.check(f'input_{i}_price', sum(map(abs, c)) == rec['price'])
        if g > 0 and value:
            primitive = [A//g, B//g]
            target = rec.get('primitive', rec.get('target'))
            if target is not None:
                check.check(f'input_{i}_primitive', primitive == target)
            precision = val2(value//g)
            if 'v' in rec or 'precision' in rec:
                check.check(f'input_{i}_precision',
                            precision == rec.get('precision', rec.get('v')))
            if 'Q' in rec:
                check.check(f'input_{i}_quality',
                            Fraction(2**precision, sum(map(abs, primitive))) == Fraction(rec['Q']))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for path in (HERE / 'util').glob('*.py'):
        check.check(path.stem + '_explicit_guards',
                    not any(isinstance(node, ast.Assert)
                            for node in ast.walk(ast.parse(path.read_text()))))
    check_assets(check)
    reports = {}
    for name in ('selection_probes', 'uniform_sections'):
        result = subprocess.run(
            [sys.executable, *(['-O'] if sys.flags.optimize else []),
             str(HERE / 'util' / (name + '.py')), str(output / (name + '.json'))],
            cwd=ROOT, capture_output=True, text=True, check=False)
        (output / (name + '.stdout')).write_text(result.stdout)
        (output / (name + '.stderr')).write_text(result.stderr)
        check.check(name + '_exact_checks', result.returncode == 0, result.stderr[-4000:])
        if result.returncode:
            return check.finish()
        reports[name] = json.loads((output / (name + '.json')).read_text())
    selected, uniform = reports['selection_probes'], reports['uniform_sections']
    check.check('complete_finite_image_coverage', len(selected['adaptive']) == 513)
    check.check('local_block_control_coverage', selected['block_seed_bounds_checked'] == 160)
    check.check('all_direction_growing_coverage', uniform['growing']['cases'] == 1768)
    check.check('full_original_direction_coverage', len(uniform['original']) == 9)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
