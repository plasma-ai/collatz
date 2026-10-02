#!/usr/bin/env python3
"""Planted-control attempts on the author evidence.

Each control copies evidence/main.py, plants one false statement, and
runs the copy in --quick mode under a timeout. A real leg must FAIL
(nonzero exit); a control that still exits 0 marks that leg as
decoration for the planted mutation. A timeout is reported as such.

Filed form: the repository root is derived from this file's own
location; the source copied is the frozen evidence at 4b32b39b7, taken
with `git show`; the mutated copies are written to a temporary
directory unless $W names one; and each copy runs with PYTHONPATH set
to the repository root, so it imports the repository's own tools
package. The controls, their anchors, the timeout and the expectation
lines are unchanged; C5 does not terminate and hits the timeout by
design of the defect it plants.
"""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 7)))
FROZEN = ('4b32b39b7:collatz/theory/spine_potential/'
          'L27_schema_v1_impossibility/evidence/main.py')
WORK = os.environ.get('W') or tempfile.mkdtemp(prefix='l27_controls_')
TOOLS = ROOT
os.makedirs(WORK, exist_ok=True)
SRC = subprocess.run(['git', '-C', ROOT, 'show', FROZEN],
                     capture_output=True, text=True, check=True).stdout

CONTROLS = [
    ('C0 unmodified copy (must pass)', None, None, 0),
    ('C1 (D2) drop planted as m - 2',
     'trailing_ones(successor) != m - 1', 'trailing_ones(successor) != m - 2', 1),
    ('C2 (D3) rho planted as 3^L - 2^L + 1',
     '== (3**length - 2**length, length)', '== (3**length - 2**length + 1, length)', 1),
    ('C3 (i) threshold planted one lower (t = L + max(tau,1) - 1)',
     'for m in (length + max(tau, 1), length + max(tau, 1) + 3):',
     'for m in (length + max(tau, 1) - 1,):', 1),
    ('C4 (ii) K sign flipped in coefficient()',
     'return q * g_start * 2**s - 3**length * g_end, g_start, g_end',
     'return 3**length * g_end - q * g_start * 2**s, g_start, g_end', 1),
    ('C5 determined window off by one (v > d admits an undetermined block)',
     '        if v >= d:\n            return valuations\n',
     '        if v > d:\n            return valuations\n', 1),
    ('C6 (ii) endpoint residue propagation planted wrong (3r - 1 in coefficient())',
     '        end = ((3 * end + 1) >> v) % (2 ** (depth - v))\n        depth -= v\n    g_start',
     '        end = ((3 * end - 1) >> v) % (2 ** (depth - v))\n        depth -= v\n    g_start', 1),
    ('C7 (i) gauge cancellation check removed AND gauge planted unequal (end residue shifted)',
     'g_end = gauge_value(gauge, tau, end)\n                    if g_n != g_end:',
     'g_end = gauge_value(gauge, tau, end + 2)\n                    if g_n != g_end:', 1),
]

summary = []
for name, old, new, want in CONTROLS:
    text = SRC
    if old is not None:
        assert old in text, f'anchor missing for {name}'
        text = text.replace(old, new)
    path = os.path.join(WORK, name.split()[0].lower() + '.py')
    open(path, 'w').write(text)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=TOOLS)
    print(f'--- {name} ---')
    try:
        proc = subprocess.run([sys.executable, path, '--quick'], cwd=WORK, env=env,
                              capture_output=True, text=True, timeout=60)
        lines = [l for l in proc.stdout.splitlines() if 'FAIL' in l or 'ALL CHECKS' in l or 'FAILURES' in l]
        print('\n'.join(lines))
        print(f'exit: {proc.returncode}')
        ok = (proc.returncode == want) if want == 0 else (proc.returncode != 0)
        summary.append((name, 'reacted' if ok else 'DID NOT REACT', proc.returncode))
    except subprocess.TimeoutExpired:
        print('TIMEOUT (60 s): the mutated harness does not terminate')
        summary.append((name, 'timeout (nontermination, counts as a loud failure)', None))

print()
print('SUMMARY')
for name, outcome, code in summary:
    print(f'  {name}: {outcome} (exit {code})')
