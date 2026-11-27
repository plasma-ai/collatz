"""Exact evidence for paid reset atlases and finite retention counterexamples.

Run from the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/reset_retention/evidence/main.py

The default regenerates every finite witness and checks both original guards,
native clocks, original prices, primitive carries, full input depths and the
finite rational inequalities used in the all-length mixed-reset construction.
It also checks the six native signed/quinary cycles and the full-cofactor input
correction bound. Integer/Fraction arithmetic only, no network or scratch input.
The retained original_bank.json in run_clearing supplies the 736-bit input.
One sequential process at a time, under 4 GiB; expected runtime under five minutes.
All failures propagate under Python -O. Infinite statements use the written
proofs; no complete-minimum supplier or independent verification is asserted.
"""
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    base = Path(__file__).resolve().parent
    output = base / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    originals = json.loads((base / 'assets' / 'originals.json').read_text())
    probes = [
        ('atlas', []),
        ('mixed', []),
        ('bank', [output / 'mixed.json']),
        ('retention', [output / 'atlas.json']),
        ('switch_credit', []),
        ('regeneration', []),
    ]
    for name, dependencies in probes:
        target = output / (name + '.json')
        # A failed probe cannot be masked by an earlier successful product.
        target.unlink(missing_ok=True)
        print('Checking', name, flush=True)
        result = subprocess.run(
            [sys.executable, '-O', str(base / 'util' / (name + '.py')),
             str(target), *map(str, dependencies)],
            check=False,
        )
        if not checker.check(name + ' exact obligations', result.returncode == 0):
            return checker.finish()
        if not checker.check(name + ' fresh product', target.is_file()):
            return checker.finish()
        data = json.loads(target.read_text())
        if name == 'atlas':
            checker.check('retained exact schedules',
                          [r['schedule'] for r in data['rows']] == originals['atlas_schedules'])
            checker.check('fifteen states and fourteen fixed original pairs',
                          len(data['atlas_states']) == 15 and len(data['rows']) == 14)
            last = data['rows'][-1]
            checker.check('corrected entire clocks on the buffered witness',
                          last['head_length'] == 4220 and last['forward_floor']
                          and last['complete']['Dn'] == 60
                          and last['complete']['Dm'] == 60
                          and last['original_source_D'] == 63)
        if name == 'mixed':
            fields = ('L', 'buffers', 'entrance_clock', 'exponent', 'original_n')
            checker.check('retained exact symbolic ordinary originals',
                          [{k: r[k] for k in fields} for r in data['rows']]
                          == originals['mixed_originals'])
            checker.check('six prescribed ordinary excursion lengths',
                          [r['L'] for r in data['rows']] == [4, 8, 16, 32, 64, 128])
            checker.check('all stated entire odd-ancestor floors',
                          all(r['first_core_lower_bound_failure'] is None for r in data['rows']))
        if name == 'bank':
            row = next(r for r in data['rows'] if r['L'] == 64)
            checker.check('all thirty-nine originals defeat span at most forty',
                          len(row['tests']) == 39 and min(t['span'] for t in row['tests']) > 40)
        if name == 'retention':
            checker.check('six guarded chart families have pd inverse-floor escapes',
                          len(data['chart_banks']) == 6
                          and all(r['strong_witness'] is not None for r in data['chart_banks']))
            checker.check('retained exact pd escape originals',
                          [{'q': r['q'], 'h': r['strong_witness']['h'],
                            'n': r['strong_witness']['input']} for r in data['chart_banks']]
                          == originals['retention_originals'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
