#!/usr/bin/env python3
"""Probe whether the author's evidence program can fail on false claims.

What this checks
----------------
The program takes the author's main.py, the shared harness.py and a work
directory as arguments. It builds the two-line stand-in for the tools
package in the work directory. It then runs the author's main.py:

0. unmodified, in default mode and under python -O: both must exit 0;
1. with the stage-1 connector c = v_1 + 1 replaced by c = v_1 in a copy:
   must exit nonzero (the exit-exactness legs must fire);
2. with the interior-entry formula m sigma + v_1 replaced by
   m sigma + v_1 + 1 in the checker's predicate: must exit nonzero.

Each mutation must match its source text exactly once, or the probe fails.
The source files are never modified; copies go to the work directory.
Deterministic; standard library only; exit 0 iff all expectations hold.

Rerun (from the repository root after filing; any scratch work directory):
  python3 wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/author_mutation_probe.py \
      wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py \
      tools/core/harness.py <work_dir>
"""

import os
import shutil
import subprocess
import sys

MUTATIONS = [
    ('connector c = v_1',
     'c = (V[0] + 1) if connector is None else connector',
     'c = (V[0]) if connector is None else connector'),
    ('interior formula m sigma + v_1 + 1',
     'interior_ok &= ent == m * sigma + v1  # interior exact',
     'interior_ok &= ent == m * sigma + v1 + 1  # interior exact'),
]


def run(main_path, shim, extra=()):
    env = dict(os.environ, PYTHONPATH=shim)
    proc = subprocess.run([sys.executable, *extra, main_path], env=env,
                          capture_output=True, text=True)
    last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ''
    return proc.returncode, last


def main():
    if len(sys.argv) != 4:
        print('usage: author_mutation_probe.py MAIN_PY HARNESS_PY WORK_DIR')
        return 2
    main_py, harness_py, work = map(os.path.abspath, sys.argv[1:])
    shim = os.path.join(work, 'shim')
    os.makedirs(os.path.join(shim, 'tools', 'core'), exist_ok=True)
    shutil.copyfile(harness_py, os.path.join(shim, 'tools', 'core',
                                             'harness.py'))
    open(os.path.join(shim, 'tools', 'core', '__init__.py'), 'w').close()
    with open(os.path.join(shim, 'tools', '__init__.py'), 'w') as f:
        f.write('from .core.harness import Checker, evidence_parser\n')
    ok = True
    for label, extra in (('baseline', ()), ('baseline -O', ('-O',))):
        code, last = run(main_py, shim, extra)
        good = code == 0
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] {label}: exit {code}, {last}")
    src = open(main_py).read()
    for label, old, new in MUTATIONS:
        if src.count(old) != 1:
            print(f'  [FAIL] {label}: mutation site not found exactly once')
            ok = False
            continue
        path = os.path.join(work, 'mutant_main.py')
        with open(path, 'w') as f:
            f.write(src.replace(old, new))
        code, last = run(path, shim)
        good = code != 0
        ok &= good
        print(f"  [{'ok' if good else 'FAIL'}] mutant ({label}) must fail: "
              f"exit {code}, {last}")
    print('ALL PROBES AS EXPECTED' if ok else 'PROBE FAILURES')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
