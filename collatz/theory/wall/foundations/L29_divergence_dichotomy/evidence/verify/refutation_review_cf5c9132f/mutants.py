"""Planted-control attack on a COPY of the L29 evidence.

Each mutant is a single text substitution in a copy of the author's
main.py. A mutant that plants a false mathematical statement must make
the harness exit nonzero; a mutant that merely weakens a check is
expected to pass and is reported as such (it is not a caught mutant).
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[8]
SRC = (ROOT / 'collatz/theory/wall/foundations/L29_divergence_dichotomy/'
       'evidence/main.py').read_text()

MUTANTS = [
    ('M1 bridge target +1/3 instead of -1/3',
     'target = (-pow(3, -1, mod)) % mod', 'target = pow(3, -1, mod) % mod', 'FAIL'),
    ('M2 bookkeeping with 3u-1 predecessor',
     'w = 3 * last_odd + 1', 'w = 3 * last_odd - 1', 'FAIL'),
    ('M3 funnel truncations of +1/3',
     'x = (-pow(3, -1, mod)) % mod', 'x = pow(3, -1, mod) % mod', 'FAIL'),
    ('M4 realizability asserts valuation j+1',
     'v2(3 * u + 1) == j', 'v2(3 * u + 1) == j + 1', 'FAIL'),
    ('M5 dichotomy shadow on the 3n-1 twin map',
     '        n = collatz_c(n)\n        if n < n0:',
     '        n = c_step(n, b=-1)\n        if n < n0:', 'FAIL'),
    ('M6 bookkeeping range loosened to i <= v_2(3u+1) (weakening)',
     'if not (0 <= i < vw and n == w >> i)', 'if not (0 <= i <= vw and n == w >> i)', 'PASS'),
    ('M7 bookkeeping excludes i = 0 (claims v_2(m) < v_2(3u+1) strictly)',
     'if not (0 <= i < vw and n == w >> i)', 'if not (0 < i < vw and n == w >> i)', 'FAIL'),
    ('M8 -1/3 asserted even (funnel parity flipped)',
     'ok = ok and x % 2 == 1 and (3 * x + 1) % mod == 0',
     'ok = ok and x % 2 == 0 and (3 * x + 1) % mod == 0', 'FAIL'),
]

all_ok = True
for name, old, new, expect in MUTANTS:
    assert SRC.count(old) == 1, (name, SRC.count(old))
    text = SRC.replace(old, new)
    if 'c_step' in new:
        text = text.replace('from tools import Checker, collatz_c, evidence_parser, v2',
                            'from tools import Checker, c_step, collatz_c, evidence_parser, v2')
    path = pathlib.Path(f'mutant_{name.split()[0]}.py')
    path.write_text(text)
    run = subprocess.run([sys.executable, str(path), '--quick'], capture_output=True,
                         text=True, env={'PYTHONPATH': str(ROOT), 'PATH': '/usr/bin:/bin'})
    got = 'PASS' if run.returncode == 0 else 'FAIL'
    failed = [l.strip() for l in run.stdout.splitlines() if '[FAIL]' in l]
    verdict = 'as expected' if got == expect else 'UNEXPECTED'
    all_ok = all_ok and got == expect
    print(f'{name}: exit={run.returncode} ({got}, expected {expect}) -- {verdict}')
    for line in failed:
        print(f'      {line[:110]}')
print('ALL MUTANT OUTCOMES AS EXPECTED' if all_ok else 'SOME MUTANT OUTCOME UNEXPECTED')
