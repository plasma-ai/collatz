#!/usr/bin/env python3
"""Planted-control attempts on a COPY of the author's evidence/main.py.
Each mutation is applied alone to a fresh copy under a temporary folder,
run in quick and full mode with the repository's tools/ on PYTHONPATH,
and the exit codes plus failing check names are recorded.  Nothing under
the repository is modified.  Paths resolve from this file's own location
(repository root eight levels up), so the leg runs from an ordinary
clone; at review time SRC and TOOLS named a frozen extraction of the
same program as of 2026-09-18 and a read-only worktree of that revision."""
import os, subprocess, sys, shutil, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 8)))
SRC = os.path.join(ROOT, 'collatz', 'theory', 'wall', 'foundations', 'L289_exact_mahler_data', 'evidence', 'main.py')
TOOLS = ROOT
MUT = tempfile.mkdtemp(prefix='L289_planted_controls_')
orig = open(SRC).read()
MUTATIONS = [
 ('M01 C-step closed form 5k+4 -> 5k+2', '(5 * k + 4) * 2 ** k', '(5 * k + 2) * 2 ** k', 'FAIL'),
 ('M02 cylinder bound tightened by one (k-M+1 -> k-M+2) in the bound check', 'v2(got[k]) < ceil_div(k - M + 1, 2 ** (m - 1))', 'v2(got[k]) < ceil_div(k - M + 2, 2 ** (m - 1))', 'FAIL'),
 ('M03 GF numerator exponent M-r-1 -> M-r', '[comb(M - r - 1, i) for i in range(M - r)]', '[comb(M - r, i) for i in range(M - r + 1)]', 'FAIL'),
 ('M04 band asserted one column wider (m from 3k+1)', 'for m in range(3 * k + 2, 3 * k + 21)', 'for m in range(3 * k + 1, 3 * k + 21)', 'FAIL'),
 ('M05 map odd branch 3n+1 -> 3n-1', 'return 3 * n + 1 if n % 2 else n // 2', 'return 3 * n - 1 if n % 2 else n // 2', 'FAIL'),
 ('M06 transform shift t_j(m-1-j) -> t_j(m-2-j)', 'trinomial(j, m - 1 - j)', 'trinomial(j, m - 2 - j)', 'FAIL'),
 ('M07 attainment count m=2 148 -> 147', 'ATTAINMENT = {1: 199, 2: 148, 3: 145, 4: 140}', 'ATTAINMENT = {1: 199, 2: 147, 3: 145, 4: 140}', 'FAIL'),
 ('M08 window growth (3^n-1)/2 -> (3^n+1)/2', '(3 ** n - 1) // 2', '(3 ** n + 1) // 2', 'FAIL'),
 ('M09 parity closed form 2^(k-1) -> 2^k', 'return 0 if k == 0 else (-1) ** (k - 1) * 2 ** (k - 1)', 'return 0 if k == 0 else (-1) ** (k - 1) * 2 ** k', 'FAIL'),
 ('M10 map value at 0 changed (C(0) -> 7)', 'return 3 * n + 1 if n % 2 else n // 2', 'return 7 if n == 0 else (3 * n + 1 if n % 2 else n // 2)', 'FAIL'),
 ('M11 LOOSENED bound (k-M+1 -> k-M): expected to PASS, documents the one-sided teeth of a lower-bound check', 'v2(got[k]) < ceil_div(k - M + 1, 2 ** (m - 1))', 'v2(got[k]) < ceil_div(k - M, 2 ** (m - 1))', 'PASS'),
]
rows = []
for name, old, new, expect in MUTATIONS:
    assert orig.count(old) == 1, (name, orig.count(old))
    path = os.path.join(MUT, name.split()[0] + '.py')
    open(path, 'w').write(orig.replace(old, new))
    res = {}
    for mode, args in (('quick', ['--quick']), ('full', [])):
        p = subprocess.run([sys.executable, path] + args, cwd=MUT, capture_output=True, text=True,
                           env={**os.environ, 'PYTHONPATH': TOOLS, 'PYTHONDONTWRITEBYTECODE': '1'})
        fails = [l.strip()[7:] for l in p.stdout.splitlines() if l.strip().startswith('[FAIL]')]
        res[mode] = (p.returncode, fails)
    got = 'FAIL' if res['full'][0] != 0 else 'PASS'
    verdict = 'as expected' if got == expect else 'UNEXPECTED'
    rows.append((name, expect, res['quick'][0], res['full'][0], verdict, res['full'][1]))
    print(f"{name}\n   expected {expect}; quick exit {res['quick'][0]}, full exit {res['full'][0]} -> {verdict}")
    for f in res['full'][1]:
        print(f"      full FAIL: {f}")
    if res['quick'][1] != res['full'][1]:
        print(f"      (quick-mode failures: {res['quick'][1]})")
shutil.rmtree(MUT)
print()
print('SUMMARY:', 'all controls behaved as expected' if all(r[4] == 'as expected' for r in rows) else 'SOME CONTROLS UNEXPECTED')
