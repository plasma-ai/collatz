"""Regenerate native contacts, literal graded images and exact price controls.

Every construction is regenerated before its replay. The ten literal graded
domains and expected full indices are in assets/finite_cases.json; native
domains are the formulaic grids in the helpers. All arithmetic obligations
use exact integers or rationals; displayed gains alone use logarithms.
--quick keeps the full domain. Finite checks do not prove cofinal price.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
LEGS = [
    ('native_contact', []), ('nonlinear_contact', []),
    ('reduced_nonlinear', []), ('graded_contact', []),
    ('endpoint_elimination', []), ('identity_and_replay', []),
    ('e4_source_control', []), ('graded_e4', []),
    ('graded_e4', ['nonunit']), ('replay_and_price', []),
    ('inverse_basis', []), ('specialization_control', []),
]


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains every stated finite input.')
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    flags = ['-O'] if sys.flags.optimize else []
    print('evidence process pid', os.getpid(), flush=True)
    begun = time.monotonic()
    timings = []
    for name, argv in LEGS:
        started = time.monotonic()
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / 'util' / (name + '.py')), *argv],
            capture_output=True, text=True, check=False,
        )
        label = '_'.join([name, *argv])
        (output / (label + '.txt')).write_text(result.stdout + result.stderr)
        if not checker.check(label, result.returncode == 0,
                             result.stdout[-800:] + result.stderr[-2400:]):
            return checker.finish()
        elapsed = time.monotonic() - started
        timings.append(dict(leg=label, seconds=elapsed))
        print(label, 'passed in', round(elapsed, 2), 'seconds', flush=True)

    expected = json.loads((HERE / 'assets/finite_cases.json').read_text())
    rows = []
    for name in ('graded_e4', 'graded_e4_nonunit'):
        rows.extend(json.loads((output / (name + '.json')).read_text())['rows'])
    checker.check('all ten literal graded inputs', len(rows) == 10)
    for want in expected['graded_table']:
        matches = [r for r in rows if all(r[k] == want[k] for k in ('label', 'n', 'cap'))]
        if not checker.check('unique literal graded input', len(matches) == 1):
            continue
        got = matches[0]
        for key, value in want.items():
            if value is not None:
                actual = int(got[key]) if key.endswith('index') else got[key]
                checker.check(f'{want["label"]} n{want["n"]} L{want["cap"]} {key}', actual == value)
        checker.check('no common polynomial root in displayed family',
                      len(got['image_common_factor']) == 1)
        best = got['best_guarded']
        checker.check('guarded strictly positive exact finite gain',
                      best is not None and (1 << best['V']) > int(best['norm']))
    witnesses = [
        ('unit', 12, 2, [2315, 1931], 31, 4246),
        ('unit', 24, 4, [475785865285, 496564554384, 83123218251], 68, 1055473637920),
        ('three', 12, 4, [18893, 1163], 39, 20056),
        ('half', 12, 4, [343, 147, 21, 1], 27, 512),
    ]
    for label, n, cap, polynomial, valuation, norm in witnesses:
        row = next(r for r in rows if (r['label'], r['n'], r['cap']) == (label, n, cap))
        found = [c for c in row['candidates'] if list(map(int, c['coefficients'])) == polynomial]
        checker.check('complete named primitive witness',
                      bool(found) and all(c['V'] == valuation and int(c['norm']) == norm for c in found))
    replay = json.loads((output / 'identity_and_replay.json').read_text())
    checker.check('complete native identity and independent replay domains',
                  replay['identity_cases'] == 20 and replay['distinct_replayed_polynomials'] == 129)
    sharp = json.loads((output / 'replay_and_price.json').read_text())
    checker.check('complete literal primitive replay domain',
                  sharp['distinct_primitive_polynomials'] == 711)
    checker.check('seven distinct-state positive integer controls',
                  len(sharp['sharp_price']['cases']) == 7)
    (output / 'summary.json').write_text(json.dumps(
        dict(seconds=time.monotonic() - begun, legs=timings), indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
