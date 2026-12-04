"""Replay full-source algebra repairs and their finite controls.

Run from the repository root with uv run --no-sync python followed by this
file's path. Both default and --quick modes run all six finite probes:
1389 noncoprime words, 7951 norm-test words, seven norm polynomials,
literal cylinder and rounder witnesses, fifteen native/repeated norm
controls, and spectral first tests on both complete large words.
Dependencies: tools, SymPy and gmpy2. Expected runtime: about ten seconds.
Integer and rational arithmetic decides exact checks. The 192-bit MPFR
spectral displays and their consistency checks are exploratory only.
No finite test supplies an ordinary-source strict residual or a target proof.
"""

import json
from pathlib import Path
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'
CHECKER = Checker()


def require(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)


def read(name):
    return json.loads((OUTPUT / f'{name}.json').read_text())


def probe(name):
    start = time.monotonic()
    print(f'START {name}', flush=True)
    flags = ['-O'] if sys.flags.optimize else []
    log_path = OUTPUT / f'{name}.log'
    with log_path.open('w') as log:
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / 'util' / f'{name}.py')],
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    if result.returncode:
        print(log_path.read_text()[-6000:])
    require(
        f'{name}: active checks, {time.monotonic() - start:.1f}s',
        result.returncode == 0,
    )


def main():
    arguments = evidence_parser(__doc__).parse_args()
    if arguments.quick:
        print('The finite quick mode has the same coverage as the default.')
    OUTPUT.mkdir(exist_ok=True)
    for name in (
        'algebra_tests',
        'norm_tests',
        'prime_family_tests',
        'cylinder_tests',
        'compile_tests',
        'spectral_tests',
    ):
        probe(name)

    algebra = read('algebra_tests')
    require(
        'noncoprime census coverage and collapsed-integrality failures',
        algebra['noncoprime_words'] == 1389
        and algebra['false_integrality_count'] == 1167,
    )
    require(
        'primitive eligible Kummer counterexample retained',
        any(
            row['word'] == [1, 1, 1, 1, 1, 5]
            and row['D'] == 295
            and row['all_rotations_above_one']
            and row['beta'] == ['1568', '0', '1216', '0', '992', '0']
            for row in algebra['retained_false_integrality']
        ),
    )
    norms = read('norm_tests')
    require(
        'full-algebra norm census and two-shift witness',
        norms['words'] == 7951
        and norms['norm_spurious'] == 11
        and norms['plus_spurious'] == 1
        and len(norms['two_norm_survivors']) == 1
        and norms['two_norm_survivors'][0]['word'] == [1, 2, 3, 2]
        and norms['two_norm_survivors'][0]['residues']['2'] == 168,
    )
    require(
        'seven complete norm-polynomial fixtures',
        len(read('prime_family_tests')) == 7,
    )
    cylinder = read('cylinder_tests')
    require(
        'exact elevated-cylinder witness and costs',
        cylinder['D'] == 295
        and cylinder['coefficients'] == {'3': 28, '4': -18}
        and cylinder['residual'] == '58/59'
        and (cylinder['mass'], cylinder['height'], cylinder['support'])
        == (46, 28, 2),
    )
    compiled = read('compile_tests')
    require(
        'literal fixtures and fifteen native/repeated controls',
        len(compiled['literal']) == 8
        and len(compiled['native_shifted_norms']) == 15
        and compiled['literal'][-1]['numerator'] == 0,
    )
    spectral = read('spectral_tests')
    require(
        'spectral input coverage, with exploratory numerical scope',
        len(spectral) == 15
        and {(row['K'], row['A']) for row in spectral if row['name'].startswith('complete')}
        == {(15601, 24727), (190537, 301994)},
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
