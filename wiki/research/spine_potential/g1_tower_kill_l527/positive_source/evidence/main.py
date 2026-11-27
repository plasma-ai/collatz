"""Reconstruct the finite positive-source tests and exact interval witnesses.

Run from the repository root with the installed project environment:
    uv run --no-sync python wiki/research/spine_potential/\
g1_tower_kill_l527/positive_source/evidence/main.py

The default reruns all eight deterministic programs, using Python exact
integers/Fraction and python-flint rational matrices and lattice reduction.
Logs and generated data go only to output/ or --outdir. The checked ranges
and limits are on the evidence index. These are finite construction tests,
not proofs of Meyer, asymptotic H1 gain, or infinite integer realizability.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
PROGRAMS = (
    'source_reciprocal', 'source_moments', 'source_moment_crt',
    'source_moment_hensel', 'source_moment_functionals',
    'source_weighted_quadratic', 'source_positive_cone',
    'source_quadratic_image',
)


def main() -> int:
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    out = args.outdir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, SOURCE_POSITIVITY_OUTPUT=str(out))
    checker = Checker(quiet=True)

    def check(label: str, ok: bool) -> None:
        if not checker.check(label, bool(ok)):
            raise RuntimeError(label)

    data = {}
    for name in PROGRAMS:
        result = out / f'{name}.json'
        if result.exists():
            result.unlink()
        with (out / f'{name}.log').open('w') as log:
            proc = subprocess.run(
                [sys.executable, '-O', str(HERE / 'util' / f'{name}.py')],
                env=env, stdout=log, stderr=subprocess.STDOUT, check=False,
            )
        check(f'{name}: fresh optimized execution', proc.returncode == 0)
        check(f'{name}: fresh result produced', result.is_file())
        data[name] = json.loads(result.read_text())
        print(f'{name}: reconstructed finite domain', flush=True)

    check('reciprocal complete declared grid', len(data['source_reciprocal']) == 7 * 33 * 4)
    check('moment complete declared grid', len(data['source_moments']) == 6 * 5 * 2 * 6)
    check('functional complete declared grid', len(data['source_moment_functionals']) == 3 * (2 * (3**2 + 3**3 + 3**4) + 3**6))
    check('interval complete declared grid', len(data['source_positive_cone']) == 6 * 7)
    expected_sources = {'ramp', 'curved', 'seed27', 'seed7', 'minus5', 'quinary7'}
    check('weighted source and control coverage', {
        (r['name'], r['L']) for r in data['source_weighted_quadratic']
    } == {(name, L) for name in expected_sources for L in (3, 5, 7, 10, 14)})

    # Check reported failures in the exact primitive currency, not logarithms.
    for r in data['source_moment_crt']:
        b, a = map(int, r['exact_image'])
        check('paid CRT test has negative gain', 2**r['V'] < abs(a) + abs(b))
    for r in data['source_moment_functionals']:
        b, a = map(int, r['image'])
        check('bounded functional test has negative gain', 2**r['V'] < abs(a) + abs(b))
    for r in data['source_moment_hensel']['certificates']:
        b, a = map(int, r['exact_image'])
        check('paid Hensel reconstruction has negative gain', 2**r['full_precision'] < abs(a) + abs(b))

    fixtures = json.loads((HERE / 'assets' / 'interval_witnesses.json').read_text())
    index = {(r['name'], r['L'], r['H']): r for r in data['source_positive_cone']}
    for fixture in fixtures:
        r = index[(fixture['name'], fixture['L'], fixture['H'])]
        check('retained interval image reconstructed', r['image'] == [fixture['b'], fixture['a']])
        check('retained full-content precision reconstructed', r['V'] == fixture['V'] and r['content'] == fixture['raw_content'])
        if 'z' in fixture:
            candidates = [q for q in data['source_weighted_quadratic']
                          if q['name'] == fixture['name'] and q['L'] == fixture['L']
                          and q['z'] == fixture['z']]
            check('native weighted witness is regenerated', bool(candidates))
            check('native witness gives the exact primitive image', all(q['pair'] == [fixture['b'], fixture['a']] and q['V'] == fixture['V'] for q in candidates))
    print('Finite evidence only; no asymptotic H1 inference or independent tier.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
