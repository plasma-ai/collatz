"""Replay closed-cofactor scopes and the complete preserved-row construction.

Run with uv run --no-sync python and this path from the repository root.
Default and --quick run the same six finite domains, normally within one
minute and four GiB. Dependencies are Python and the repository's SymPy.
Integers, Fraction, exact resultants and rational enclosures decide all checks.
The universal lattice theorem is proved in prose; finite nearest-plane choices
are neither an optimality proof nor a uniform source-conditioned supplier.
All guards remain active under Python -O. Generated products are disposable.
"""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'


def read(name):
    return json.loads((OUTPUT / (name + '.json')).read_text())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    for name in ('first_tests', 'phase_repair', 'local_ideal_repair', 'anchored_repair',
                 'component_checks', 'component_forcing'):
        started = time.monotonic()
        command = [sys.executable, *(['-O'] if sys.flags.optimize else []),
                   str(HERE / 'util' / (name + '.py'))]
        log = OUTPUT / (name + '.txt')
        with log.open('w') as stream:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT,
                                    check=False)
        checker.check(name, result.returncode == 0, f'{time.monotonic()-started:.1f}s')
        if result.returncode:
            print(log.read_text()[-6000:])
            return checker.finish()

    first = read('first_tests')
    witness = first['norm_only']
    checker.check('coprime point versus norm witness',
                  witness['word'] == [1,1,1,1,2,2,1,4]
                  and (witness['K'], witness['A'], witness['D']) == (8,13,1631)
                  and witness['norm'] % witness['D'] == 0
                  and witness['S'] % 233 == 97)
    scope = first['scope']
    checker.check('formal algebra and selected-minor scope controls',
                  scope['even_mu_labels'] == ['1','3/2']
                  and Fraction(scope['minor']) == Fraction(-3,4)
                  and Fraction(scope['full']) == Fraction(9,80)
                  and scope['primitive_zero_norm_labels'] == ['19/25','41/25','37/25','17/25'])
    checker.check('scalar source and native-control domain', len(first['shifted']) == 14)

    phase = read('phase_repair')
    checker.check('declared phase policies fail without creating valid cycles',
                  len(phase) == 12 and sum(len(c['shifts']) for c in phase) == 48
                  and all(not r['strict'] and not r['preserves_unit_forcing']
                          for c in phase for r in c['shifts']))
    local = read('local_ideal_repair')
    checker.check('complete local lattice with the two finite height policies',
                  len(local) == 12 and sum(len(c['records']) for c in local) == 24
                  and all(not r['paid_height_strict'] for c in local for r in c['records']))

    anchored = read('anchored_repair')
    checker.check('preserved-row finite domain',
                  len(anchored) == 12 and sum(len(c['records']) for c in anchored) == 22)
    checker.check('ordinary native controls keep their norm floor',
                  all(Fraction(r['native']) >= 1 for c in anchored if c['ordinary']
                      for r in c['records']))
    checker.check('literal degree-K clearings keep their norm floor',
                  all(Fraction(r['cleared_native']) >= 1 for c in anchored for r in c['records']))

    # This retained input is an exact polynomial certificate, not cached success.
    frozen = json.loads((HERE / 'assets' / 'anchored_certificate.json').read_text())
    case = next(c for c in anchored if c['word'] == frozen['word']
                and c['mu'] == frozen['mu'] and c['c'] == frozen['c'])
    row = next(r for r in case['records'] if r['P_ascending'] == frozen['P_ascending'])
    keys = ('P_ascending','coefficient_l1','norm','native',
            'height_ratio_squared_upper','clearing_q','cleared_native')
    checker.check('exact retained polynomial and paid height replay',
                  all(row[k] == frozen[k] for k in keys)
                  and case['anchor'] == frozen['anchor'] == 0
                  and case['two_ceiling'] == frozen['two_ceiling'] == row['actual_e'] == 55
                  and row['paid_height_strict']
                  and Fraction(row['norm']) == Fraction(121*2**55,1319)
                  and Fraction(row['height_ratio_squared_upper']) < Fraction(673,1000)
                  and int(row['cleared_native']) == 121*1319**5)
    stress = next(c for c in anchored if c['name'] == 'coprime norm-only')
    checker.check('two stress-word choices do not exhaust or solve the class',
                  [Fraction(r['native']) for r in stress['records']]
                  == [Fraction(39737,233), Fraction(2209,233)]
                  and all(not r['paid_height_strict'] for r in stress['records']))
    component = read('component_checks')
    checker.check('general denominator inputs and retained certificate domain',
                  len(component['denominator']) == 16
                  and all(r['cases'] == 3 for r in component['denominator'])
                  and len(component['twists']) == 12)
    lost = component['lost_row']
    checker.check('complete row failure and actual phase repair',
                  lost['row_native_minimum'] == '71/23'
                  and lost['relaxed_native'] == '1/23'
                  and lost['relaxed_forcing'] == -1
                  and lost['rotation_native'] == '7/23'
                  and lost['rotation_cleared_native'] == 161)
    floor = next(r for r in component['twists']
                 if r['P_ascending'] == [18944,4864,2112,528,184,60,18,6])
    checker.check('degree-eight exact denominator floor',
                  floor['native'] == '1/233' and floor['cost'] == 26716
                  and Fraction(floor['norm']) == Fraction(2**91*3**4,233))
    forcing = read('component_forcing')
    checker.check('complete Gaussian class and paid height',
                  forcing['indices'] == [512,1024] and forcing['ceiling'] == 11
                  and forcing['unit_minimum'] == '1/25'
                  and forcing['cleared_minimum'] == '25'
                  and forcing['unit_paid_height'] == '2048/25'
                  and forcing['paid_divisor'] == 2048)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
