#!/usr/bin/env python3
"""Grader's rerun of the reviewer's programs and of the author's main.py.

What this checks
----------------
1. Each of the reviewer's three programs (independent_check.py,
   negative_controls.py, author_mutation_probe.py) exits 0, and its printed
   output equals the `.out` file beside it, byte for byte.
2. The author's main.py, run through the assignment's two-line stand-in for
   the `tools` package re-export, exits 0 with 19 of 19 checks in both
   `--quick` and default mode, and under `python -O`.

The reviewer's files and the author's files are only read. The stand-in and
the probe's mutant copies go to WORK_DIR. Deterministic; standard library
only; exit 0 iff every check passes.

Rerun:
  python3 rerun_reviewer.py <review dir> <main.py> <harness.py> <work dir>
"""

import os
import shutil
import subprocess
import sys

FAILURES = []


def check(name, ok, detail=''):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}"
          + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILURES.append(name)
    return ok


def run(args, env=None):
    proc = subprocess.run(args, capture_output=True, text=True, env=env)
    return proc.returncode, proc.stdout


def main():
    if len(sys.argv) != 5:
        print('usage: rerun_reviewer.py REVIEW_DIR MAIN_PY HARNESS_PY WORK_DIR')
        return 2
    review, main_py, harness_py, work = map(os.path.abspath, sys.argv[1:])
    os.makedirs(work, exist_ok=True)
    py = [sys.executable, '-I', '-B']
    jobs = [
        ('independent_check.py', []),
        ('negative_controls.py', []),
        ('author_mutation_probe.py',
         [main_py, harness_py, os.path.join(work, 'probe')]),
    ]
    for prog, extra in jobs:
        code, out = run(py + [os.path.join(review, prog)] + extra)
        want = open(os.path.join(review, prog[:-3] + '.out')).read()
        last = out.strip().splitlines()[-1] if out.strip() else ''
        check(f'reviewer {prog}: exit 0 ({last})', code == 0)
        check(f'reviewer {prog}: output equals the filed .out byte for byte',
              out == want)
    # the author's main.py through the assignment's stand-in
    shim = os.path.join(work, 'shim')
    os.makedirs(os.path.join(shim, 'tools', 'core'), exist_ok=True)
    shutil.copyfile(harness_py, os.path.join(shim, 'tools', 'core',
                                             'harness.py'))
    open(os.path.join(shim, 'tools', 'core', '__init__.py'), 'w').close()
    with open(os.path.join(shim, 'tools', '__init__.py'), 'w') as f:
        f.write('from .core.harness import Checker, evidence_parser\n')
    env = dict(os.environ, PYTHONPATH=shim)
    for label, flags, args in (('--quick', [], ['--quick']),
                               ('default', [], []),
                               ('python -O', ['-O'], [])):
        code, out = run([sys.executable, '-B'] + flags + [main_py] + args, env)
        last = out.strip().splitlines()[-1] if out.strip() else ''
        check(f'author main.py {label}: exit 0, {last}',
              code == 0 and last == 'ALL CHECKS PASS (19 checks)')
    if FAILURES:
        print(f'FAILURES ({len(FAILURES)}): ' + '; '.join(FAILURES))
        return 1
    print('ALL RERUNS AS FILED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
