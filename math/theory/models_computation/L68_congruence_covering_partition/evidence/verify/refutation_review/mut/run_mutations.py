#!/usr/bin/env python3
"""Reviewer mutation probes: copy the evidence, apply one textual
mutation, run full mode with the repository's tools/ on the path, and
record exit code and failing check lines.

Filed form: the repository root is found from this file's own location;
the evidence (main.py, util/dfa.py, util/ndk.py) is copied from the frozen
subject retained under <card>/evidence/assets/frozen_subject/ (the three
files as they stood on 2026-09-18, the review's subject date, at their
repository paths) unless a source folder is given as the first argument;
the mutated copies are written to a fresh temporary folder (named on
stderr) instead of beside this file. The mutation list and the
run-and-report logic are the reviewer's, unchanged."""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 8)))
TOOLS = ROOT
# the retained copy's own layout of 2026-09-12 under assets/, as received
SUBJECT = ('frozen_subject/collatz/theory/models_computation/'
           'L68_congruence_covering_partition/evidence')
FROZEN = os.path.abspath(os.path.join(HERE, *(['..'] * 3), 'assets', SUBJECT))
WORK = tempfile.mkdtemp(prefix='l68_mutations_')
print('work folder:', WORK, file=sys.stderr)
SRC = sys.argv[1] if len(sys.argv) > 1 else FROZEN
MUTS = {
 'M1_rho_sign': ('util/ndk.py', 'rn = m * rc + b * size', 'rn = m * rc - b * size'),
 'M2_dead_sink': ('util/ndk.py', 'sizes.append(total + 1)', 'sizes.append(total)'),
 'M3_step_sign': ('util/ndk.py', 'return (m * val + b) >> 1, 1', 'return (m * val - b) >> 1, 1'),
 'M4_lo_offbyone': ('util/ndk.py', 'nthr = rho // d + 1\n                    lo =', 'nthr = rho // d\n                    lo ='),
 'M5_dp_ge': ('util/ndk.py', 'if (1 << j) > m ** a1:\n                    g[j] += w', 'if (1 << j) >= m ** a1:\n                    g[j] += w'),
 'M6_hashcons_default': ('util/ndk.py', "sig = (ids.get(c, -1), ids.get(c + size, -1))", "sig = (ids.get(c, 0), ids.get(c + size, 0))"),
 'M7_affine_offset': ('util/ndk.py', 'v0 = val + ma if hi else val\n                if hi and', 'v0 = val + 2 * ma if hi else val\n                if hi and'),
 'M8_piece_U': ('util/ndk.py', 'U = -(rn // (-d)) - 1', 'U = -(rn // (-d))'),
 'M9_classify_rep': ('util/ndk.py', 'n = c if c >= 1 else 1 << k\n    a = 0\n    for j in range(1, k + 1):\n        if n & 1:\n            a += 1\n            n = (m * n + b) >> 1\n        else:\n            n >>= 1\n        if (1 << j) > m ** a:\n            return j', 'n = c if c >= 1 else 1 << k\n    a = 0\n    for j in range(1, k + 1):\n        if n & 1:\n            a += 1\n            n = (m * n + b) >> 1\n        else:\n            n >>= 1\n        if (1 << j) > m ** a:\n            return j + 1 if j < k else j'),
}
for name, (rel, old, new) in MUTS.items():
    dst = os.path.join(WORK, name)
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns('__pycache__'))
    path = os.path.join(dst, rel)
    s = open(path).read()
    assert s.count(old) == 1, (name, s.count(old))
    open(path, 'w').write(s.replace(old, new))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=TOOLS)
    r = subprocess.run([sys.executable, 'main.py'], cwd=dst, env=env,
                       capture_output=True, text=True)
    fails = [l for l in r.stdout.splitlines() if '[FAIL]' in l]
    summary = [l for l in r.stdout.splitlines() if l.startswith(('ALL', 'FAIL'))]
    print(f'== {name}: exit {r.returncode}; {summary[-1] if summary else r.stderr[-300:]}')
    for l in fails:
        print('   ', l[:160])
