#!/usr/bin/env python3
"""Planted-control attack on the author's harness (evidence/main.py).

Each mutant copies main.py into <work folder>/<name>/, applies one exact
string substitution, runs it with the frozen tools package on PYTHONPATH,
and records the exit code and the failing check names. The expectation
column says what a harness with teeth must do.

Filed form: the repository root is found from this file's location, the
frozen main.py is taken from git at the subject revision, and the work
folder is a fresh temporary directory. Run with an interpreter that
imports the repository's tools package (the repository's .venv). The
mutation list and the run-and-report logic are unchanged.
"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
REVISION = '4b32b39b7'
FROZEN = ('collatz/theory/models_computation/L22_sigma_chi_agreement'
          '/evidence/main.py')
TOOLS = str(ROOT)

MUTANTS = [
    ('M1_literal_least_member',
     'least = res2 if res2 > 1 else res2 + (two_j << 1)',
     'least = res2 if res2 >= 1 else res2 + (two_j << 1)',
     'quick', 'FAIL expected: n = 1 class gives margin 0'),
    ('M2_rho_recurrence_off',
     'a2, rho2 = a + 1, 3 * rho + two_j',
     'a2, rho2 = a + 1, 3 * rho + two_j + 2',
     'quick', 'FAIL expected: anchors and tight point move'),
    ('M3_survival_ge',
     'if pow3[a2] > (two_j << 1):',
     'if pow3[a2] >= (two_j << 1):',
     'quick', 'PASS expected: 3^a = 2^j impossible, so no behaviour change'),
    ('M4_total_off_by_one',
     'TOTAL_AT_30 = 1166059',
     'TOTAL_AT_30 = 1166058',
     'full', 'FAIL expected: total check'),
    ('M5_parity_flipped',
     'parity = (value >> j) & 1',
     'parity = 1 - ((value >> j) & 1)',
     'quick', 'FAIL expected: wrong residues; DP identity alone would not catch it'),
    ('M6_scan_includes_1',
     'for n in range(2, nmax + 1):',
     'for n in range(1, nmax + 1):',
     'quick', 'FAIL expected: sigma(1) undefined vs chi(1) = 2'),
    ('M7_audit_only_to_29',
     'check_audit(checker, 18 if quick else 30)',
     'check_audit(checker, 18 if quick else 29)',
     'full', 'informational: 30 is dipless, so coverage is identical'),
    ('M8_drop_level_29_silently',
     'if level == drop_level:',
     'if level == drop_level or level == 29:',
     'full', 'FAIL expected: DP identity and level-29 anchor'),
    ('M9_least_member_plus_one_class',
     'least = res2 if res2 > 1 else res2 + (two_j << 1)',
     'least = (res2 if res2 > 1 else res2 + (two_j << 1)) - (two_j << 1)',
     'quick', 'FAIL expected: auditing one member below n_min'),
]


def main():
    src = subprocess.run(['git', '-C', str(ROOT), 'show', f'{REVISION}:{FROZEN}'],
                         capture_output=True, text=True, check=True).stdout
    mut_root = Path(tempfile.mkdtemp(prefix='L22_mutants_'))
    print(f'work folder: {mut_root}')
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=TOOLS)
    all_expected = True
    for name, old, new, mode, expectation in MUTANTS:
        assert src.count(old) == 1, (name, src.count(old))
        d = mut_root / name
        d.mkdir(exist_ok=True)
        (d / 'main.py').write_text(src.replace(old, new))
        args = [sys.executable, 'main.py'] + (['--quick'] if mode == 'quick' else [])
        p = subprocess.run(args, cwd=d, env=env, capture_output=True, text=True)
        fails = [ln.strip() for ln in p.stdout.splitlines() if '[FAIL]' in ln]
        summary = [ln for ln in p.stdout.splitlines() if ln.startswith(('ALL', 'FAIL', 'NO'))]
        print(f'--- {name} ({mode}) exit={p.returncode}: {expectation}')
        for s in summary:
            print('    ', s)
        for f in fails:
            print('    ', f)
        if p.returncode not in (0, 1):
            print('     stderr:', p.stderr[-500:])
        expect_fail = expectation.startswith('FAIL')
        expect_pass = expectation.startswith('PASS')
        if expect_fail and p.returncode == 0:
            all_expected = False
            print('     !!! mutant survived')
        if expect_pass and p.returncode != 0:
            all_expected = False
            print('     !!! unexpected failure')
    print('MUTATION SUITE', 'AS EXPECTED' if all_expected else 'UNEXPECTED OUTCOME')


if __name__ == '__main__':
    main()
