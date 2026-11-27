"""Regenerate and replay complete-source determinant and rank-reduction prices.

The full finite domain is in assets/finite_cases.json. All determinant
coefficients and signed witnesses are freshly regenerated before their
literal-word, primitive-content and root checks. General statements use the
written proofs; finite success does not establish cofinal gain or an integer
realization of the infinite word. --quick retains the complete finite domain.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import time

from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)

HERE = Path(__file__).resolve().parent
NAMES = [
    'paired_forcing', 'guarded_pair_lattice', 'forcing_face_check',
    'replay_attack', 'integer_control', 'head_deflation', 'rank_moments',
    'shift_controls', 'bounds', 'replay_press',
]


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains every stated finite input.')
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    checker = Checker()
    flags = ['-O'] if sys.flags.optimize else []
    print('evidence process pid', os.getpid(), flush=True)
    begun = time.monotonic()
    receipts = []
    for name in NAMES:
        start = time.monotonic()
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
            capture_output=True, text=True, check=False,
        )
        (out / (name + '.txt')).write_text(result.stdout + result.stderr)
        if not checker.check(
            name + ' exact construction and replay', result.returncode == 0,
            result.stdout[-1200:] + result.stderr[-2400:],
        ):
            return checker.finish()
        seconds = time.monotonic() - start
        receipts.append(dict(name=name, seconds=seconds))
        print(name, 'passed in', round(seconds, 2), 'seconds', flush=True)

    expected = json.loads((HERE / 'assets' / 'finite_cases.json').read_text())
    paired = json.loads((out / 'paired_forcing.json').read_text())['pencils']
    signed = json.loads((out / 'guarded_pair_lattice.json').read_text())['rows']
    signed.append(json.loads((out / 'guarded_pair_extension.json').read_text()))
    actual = {'paired': paired, 'signed': [dict(N=r['N'], contact=r['contact'],
                                               **r['best']) for r in signed]}
    for stem in ('head_deflation', 'rank_moments', 'shift_controls'):
        actual[stem] = json.loads((out / (stem + '.json')).read_text())['rows']
    for key, want in expected.items():
        got = actual[key]
        checker.check(key + ' complete input count', len(got) == len(want))
        for i, (w, g) in enumerate(zip(want, got)):
            checker.check(key + ' exact finite row ' + str(i),
                          all(g.get(k) == v for k, v in w.items()))
    finite_rows = paired + [r['best'] for r in signed]
    for stem in ('head_deflation', 'rank_moments', 'shift_controls'):
        finite_rows.extend(actual[stem])
    checker.check('all retained rows have a strict positive coefficient guard',
                  all(all(int(c) > 0 for c in r['polynomial'])
                      for r in finite_rows))
    # For these intervals degree*endpoint is integral, so integer powers
    # certify both endpoints without evaluating a real logarithm.
    for n, contact, lower_paid, upper_paid in (
        (2, 2577, 1063, 1064), (4, 5080, 964, 965),
        (6, 10840, 431, 432), (8, 27278, 2188, 2189),
    ):
        row = next(r['best'] for r in signed
                   if r['N'] == n and r['contact'] == contact)
        norm = sum(abs(int(c)) for c in row['polynomial'])
        checker.check('exact signed gain interval at degree ' + str(n),
                      (1 << (row['V']-upper_paid)) < norm
                      <= (1 << (row['V']-lower_paid)))
    attack = json.loads((out / 'replay_attack.json').read_text())
    press = json.loads((out / 'replay_press.json').read_text())
    checker.check('complete paired and signed replay domain',
                  attack['pencils'] == 16 and attack['signed'] == 13)
    checker.check('complete rank-reduction replay domain', press['rows'] == 29)
    summary = dict(seconds=time.monotonic()-begun, legs=receipts,
                   constructions=16+13+29)
    (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print('58 construction rows replayed; repeated outputs are not counted as distinct polynomials.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
