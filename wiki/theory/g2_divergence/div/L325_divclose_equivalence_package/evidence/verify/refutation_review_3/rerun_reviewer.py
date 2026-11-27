#!/usr/bin/env python3
"""Grader rerun of the reviewer's programs, compared with the filed outputs.

Runs, at the caller's nice level:

1. ``independent_check.py`` with the standard-library interpreter given;
2. ``rerun_sealed.py <subject_root> --quick`` and ``rerun_sealed.py
   <subject_root>`` with an interpreter that has the third-party packages
   the frozen ``tools`` package imports (typer, yaml);

and requires each to exit 0 and to print exactly what the reviewer filed
in ``independent_check.output.txt`` and ``author_evidence_rerun.output.txt``.

Usage:
    python3 -I rerun_reviewer.py <review_folder> <subject_root> <plain_python> <tools_python>

Exit 0 iff every run exits 0 and every output matches the filed output.
"""

import os
import subprocess
import sys

review, subject_root, plain_python, tools_python = sys.argv[1:5]
failures = []


def run(argv):
    """Run a program and return (exit status, stdout)."""
    done = subprocess.run(argv, capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


status, output = run([plain_python, '-I', '-B', os.path.join(review, 'independent_check.py')])
filed = open(os.path.join(review, 'independent_check.output.txt'), encoding='utf-8').read()
same = output.rstrip('\n') == filed.rstrip('\n')
print(f'independent_check.py: exit {status}; output identical to filed: {same}')
print('  ' + output.rstrip('\n').splitlines()[-1])
if status != 0 or not same:
    failures.append('independent_check.py')

transcript = []
statuses = []
for mode, flags in (('--quick', ['--quick']), ('full', [])):
    status, output = run([tools_python, '-B', os.path.join(review, 'rerun_sealed.py'),
                          subject_root] + flags)
    statuses.append(status)
    transcript.append(f'== sealed rerun, {mode}\n{output}exit status: {status}\n')
    print(f'rerun_sealed.py {mode}: exit {status}')
    for line in output.splitlines():
        if line.startswith(('ALL CHECKS', 'FAILURES', 'sealed:')):
            print('  ' + line)
filed = open(os.path.join(review, 'author_evidence_rerun.output.txt'), encoding='utf-8').read()
same = '\n'.join(transcript).rstrip('\n') == filed.rstrip('\n')
print(f'sealed reruns: output identical to filed: {same}')
if any(statuses) or not same:
    failures.append('rerun_sealed.py')

if failures:
    print(f'FAIL: {failures}')
    sys.exit(1)
print('PASS: reviewer programs rerun and match the filed outputs')
