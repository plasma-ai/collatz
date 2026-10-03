#!/usr/bin/env python3
"""Planted-control attempts on a COPY of the L68 evidence.

Each control copies the frozen evidence folder into plant_<name>/ under a
temporary folder, applies one textual substitution, runs main.py (full mode
unless noted), and records the exit code and the names of the failing
checks. The frozen evidence is never modified.

Paths as filed (mechanical path maintenance, checks unchanged): at review
time SRC named a frozen extraction of the evidence in scratch, WORK the
reviewer's scratch work folder (the copies were written beside this script),
and PYPATH a read-only checkout of the repository as it stood on
2026-09-19 for `tools`. As filed under
<card>/evidence/verify/refutation_review_2/, SRC is the card's
evidence/ folder and PYPATH the repository root, both located from this
file's own place, and the copies go to a temporary folder so a rerun writes
nothing into the tree. The evidence folder's verify/ subfolder (which holds
this record and was not part of the extraction) is left out of each copy.
The same ten controls are filed beside this script under controls/ as
unified diffs against the frozen evidence, one <name>.patch per control.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(os.path.dirname(HERE))
WORK = tempfile.mkdtemp(prefix='l68_planted_controls_')
PYPATH = os.path.abspath(os.path.join(HERE, *(['..'] * 7)))

CONTROLS = [
    # (name, relative file, old, new, quick?)
    ('recorded_N3_19_off_by_one', 'main.py',
     '1295, 2114, 4228, 7495, 14990,', '1295, 2114, 4228, 7495, 14991,', False),
    ('minimal_sizes_drop_dead_sink', 'util/ndk.py',
     'sizes.append(total + 1)', 'sizes.append(total)', True),
    ('piece_U_off_by_one', 'util/ndk.py',
     'U = -(rn // (-d)) - 1', 'U = -(rn // (-d))', False),
    ('drift_ge_instead_of_gt_expand', 'util/ndk.py',
     'if (1 << (j + 1)) > threshold:', 'if (1 << (j + 1)) >= threshold:', False),
    ('firstdip_lo_floor_instead_of_ceil', 'util/ndk.py',
     'lo = max(0, -((cc - nthr) // two_j1))', 'lo = max(0, (nthr - cc) // two_j1)', False),
    ('rho_recurrence_sign_flip', 'util/ndk.py',
     'rn = m * rc + b * size', 'rn = m * rc - b * size', False),
    ('partition_diff_2047', 'main.py',
     'PARTITION_DIFF = {2: 2, 3: 4, 12: 2048}', 'PARTITION_DIFF = {2: 2, 3: 4, 12: 2047}', True),
    ('dp_alive_rule_ge', 'util/ndk.py',
     'if (1 << j) > m ** a1:\n                    g[j] += w', 'if (1 << j) >= m ** a1:\n                    g[j] += w', True),
    ('piece_members_rep_positive_only_least', 'util/ndk.py',
     'least = cc if cc >= 1 else two_j1', 'least = cc', False),
    ('classify_residue_zero_rep_as_zero', 'util/ndk.py',
     'n = c if c >= 1 else 1 << k\n    a = 0\n    for j in range(1, k + 1):\n        if n & 1:\n            a += 1\n            n = (m * n + b) >> 1\n        else:\n            n >>= 1\n        if (1 << j) > m ** a:\n            return j',
     'n = c\n    a = 0\n    for j in range(1, k + 1):\n        if n & 1:\n            a += 1\n            n = (m * n + b) >> 1\n        else:\n            n >>= 1\n        if (1 << j) > m ** a:\n            return j', True),
]


def run_control(name, rel, old, new, quick):
    dst = os.path.join(WORK, f'plant_{name}')
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns('__pycache__', 'verify'))
    path = os.path.join(dst, rel)
    text = open(path).read()
    if text.count(old) != 1:
        return name, 'SUBSTITUTION NOT UNIQUE/FOUND', [], ''
    open(path, 'w').write(text.replace(old, new))
    cmd = [sys.executable, 'main.py'] + (['--quick'] if quick else [])
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=PYPATH)
    proc = subprocess.run(cmd, cwd=dst, env=env, capture_output=True, text=True)
    fails = re.findall(r'^\s*\[FAIL\] (.*?)(?: -- .*)?$', proc.stdout, flags=re.M)
    summary = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr[-300:]
    return name, proc.returncode, fails, summary


def main():
    print(f'(copies written under {WORK})')
    for control in CONTROLS:
        name, code, fails, summary = run_control(*control)
        print(f'--- {name} [{ "quick" if control[4] else "full"}]: exit={code}')
        print(f'    {summary}')
        for f in fails:
            print(f'    FAIL: {f}')


if __name__ == '__main__':
    main()
