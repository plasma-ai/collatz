"""Recompute the finite polynomial-clock and reset-control evidence.

Full domain: seven affine content pairs, twelve cylinder/telescope pairs,
four swap cylinders, 225 ternary row bounds, eight base polynomials and
twelve perturbed polynomials, twelve truncated functional identities and
two incorrect-twist controls, and nine full-prefix shifted polynomials.
All inputs are the exact formulas in util/ and finite witness tables in
assets/finite_cases.json. Arithmetic: integers, Fraction, python-flint.
Every primitive coefficient gcd is complete; interpolation is checked at
an unused point. Nonzero modular values certify exact binary valuations;
insufficient precision fails. No finite grid proves an all-order theorem.
Expected runtime: a few minutes. No Lean or held source file is needed.
Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/main.py
"""
import json
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser
from util import checks, functional, windows

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    expected = json.loads((HERE / 'assets/finite_cases.json').read_text())
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for label, run in [('polynomial', checks.run), ('functional', functional.run),
                       ('windows', windows.run)]:
        print('CHECK', label, flush=True)
        try:
            actual = run()
        except Exception as exc:
            checker.check(label, False, str(exc))
            return checker.finish()
        (output / f'{label}.json').write_text(json.dumps(actual, indent=2) + '\n')
        if not checker.check(f'{label}: fresh exact reproduction of finite witnesses',
                             actual == expected[label]):
            return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
