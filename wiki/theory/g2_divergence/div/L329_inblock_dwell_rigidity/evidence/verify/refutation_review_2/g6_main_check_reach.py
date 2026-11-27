#!/usr/bin/env python3
"""Grade check g6 -- a failing input for each check of the author's evidence/main.py.

Purpose
-------
The report's part (b) says the author's main.py has one check with no
failing input (F2, the same-word pin) and one constant check (F3, "q/(1-q)
< 1 via 8 < 9"), and that every other check fails under a planted
mutation. The reviewer's leg 5 plants nine mutations, which reach only
some of the 22 checks. This leg names, for every check, an edit that makes
the asserted fact false (or the tested bound too tight), and states the
expected outcome in advance; for F2, F3 and the law check it records the
edits that the check cannot detect.

What this checks
----------------
Each mutant is a copy of main.py with one textual edit (anchor text found
exactly once), run in full mode. A FAIL expectation is met when the named
check prints [FAIL]; a PASS expectation when the run exits 0 with ALL
CHECKS PASS. Expected outcomes, stated before the run, are in MUTANTS
below. The reach of the reference-orbit law check is bracketed by a cap
40 times smaller (still passes) and 41 times smaller (fails).

Which input would make it fail
------------------------------
A mutant whose outcome differs from its stated expectation (for example,
a check that still passes when its asserted inequality is made false),
or an anchor not found exactly once in main.py.

Rerun
-----
    python3 g6_main_check_reach.py --main <evidence/main.py> \
        [--pythonpath <dir holding tools/>] --scratch <dir for copies>

Standard library only; deterministic. Exit 0 iff every expectation is met.
Runtime about 3 s.
"""

import argparse
import os
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--main", required=True)
parser.add_argument("--pythonpath", default="")
parser.add_argument("--scratch", required=True)
args = parser.parse_args()

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


# (check number, check-name prefix, edit, old text, new text, expected)
MUTANTS = [
    (1, "letter dichotomy at b_j", "threshold b_j -> b_j + 2",
     "dichotomy_ok &= in_block_1 == (x <= b_j)", "dichotomy_ok &= in_block_1 == (x <= b_j + 2)", "FAIL"),
    (2, "complement:", "ceiling -> floor (odd j)",
     "-(-(2 ** (j + 2) - 1) // 3) == b_of(j) + 1", "((2 ** (j + 2) - 1) // 3) == b_of(j) + 1", "FAIL"),
    (3, "no-11 and no-222", "27x + 37 -> 33x + 37",
     "exclusion_ok &= 27 * x + 37 < 2 ** (j + 6)", "exclusion_ok &= 33 * x + 37 < 2 ** (j + 6)", "FAIL"),
    (4, "W: DP vs brute", "brute forbids 2222 instead of 222",
     '"222" not in "".join(map(str, w))', '"2222" not in "".join(map(str, w))', "FAIL"),
    (5, "W(0..7) =", "table W(7) = 12 -> 13",
     "W[:8] == [1, 2, 3, 4, 5, 7, 9, 12]", "W[:8] == [1, 2, 3, 4, 5, 7, 9, 13]", "FAIL"),
    (6, "W(m) = W(m-2) + W(m-3)", "recurrence scope m >= 4 -> m >= 3",
     "for m in range(4, 25)", "for m in range(3, 25)", "FAIL"),
    (7, "W(m) <= 2 (4/3)^m", "bound 2 (4/3)^m -> (4/3)^m",
     "3**m * W[m] <= 2 * 4**m", "3**m * W[m] <= 4**m", "FAIL"),
    (8, "Lemma T:", "odd branch (3x+1)/2 -> 2x+1 (not injective)",
     "return (3 * x + 1) // 2 if x % 2 else x // 2", "return (4 * x + 2) // 2 if x % 2 else x // 2", "FAIL"),
    (9, "reference orbits: words avoid", "exclusion 222 -> 22 (22 occurs in 82411, 2^20-1)",
     'words_ok &= "11" not in text and "222" not in text',
     'words_ok &= "11" not in text and "22" not in text', "FAIL"),
    (10, "reference orbits: same-word entries", "pin modulus +30 bits on words of length >= 2",
     "modulus = 2 ** e_min(len(word) + 1)",
     "modulus = 2 ** (e_min(len(word) + 1) + 30 * (len(word) >= 2))", "PASS"),
    (11, "reference orbits: R_j(L)", "law cap / 40",
     "law_ok &= r_j_level <= cap", "law_ok &= 40 * r_j_level <= cap", "PASS"),
    (11, "reference orbits: R_j(L)", "law cap / 41",
     "law_ok &= r_j_level <= cap", "law_ok &= 41 * r_j_level <= cap", "FAIL"),
    (12, "q^2 = 2/9 < 1/4", "q^2 = 16/63 (>= 1/4): checks 12 and 13 fail together",
     "q_squared = Fraction(4, 3) ** 2 * Fraction(1, 8)",
     "q_squared = Fraction(4, 3) ** 2 * Fraction(1, 7)", "FAIL"),
    (13, "q/(1-q) < 1 via 8 < 9", "q^2 = 16/81 (< 1/4): check 13 still passes",
     "q_squared = Fraction(4, 3) ** 2 * Fraction(1, 8)",
     "q_squared = Fraction(4, 3) ** 2 * Fraction(1, 9)", "PASS-13"),
    (14, "delta(10)", "bound 8/100 -> 7/100",
     "1408 * 100 < 8 * 3**9", "1408 * 100 < 7 * 3**9", "FAIL"),
    (15, "delta(15)", "bound 1/400 -> 1/413",
     "2048**2 * 32 * 400**2 < 3**28", "2048**2 * 32 * 413**2 < 3**28", "FAIL"),
    (16, "delta(20)", "bound 1/10000 -> 1/13512 (still true)",
     "86016 * 10000 < 3**19", "86016 * 13512 < 3**19", "PASS"),
    (16, "delta(20)", "bound 1/10000 -> 1/13513",
     "86016 * 10000 < 3**19", "86016 * 13513 < 3**19", "FAIL"),
    (17, "2^79 < 3^50", "2^79 -> 2^80",
     "2**79 < 3**50)", "2**80 < 3**50)", "FAIL"),
    (18, "H_j cap", "constant 6 -> 1",
     "< 6**25 * 2 ** (7 * (j + 1))", "< 1**25 * 2 ** (7 * (j + 1))", "FAIL"),
    (19, "L*(j) two-way", "L* loop threshold j + 1 -> j",
     "while e_min(dwell) < j + 1:", "while e_min(dwell) < j:", "FAIL"),
    (20, "L*(12..16)", "expected L*(16) = 13 -> 14",
     "== [10, 11, 11, 12, 13]", "== [10, 11, 11, 12, 14]", "FAIL"),
    (21, "census fence: max dwell < L*(j)", "fence max dwell < L* -> < L* - 2",
     "all(max_dwell[j] < l_star(j) for j in range(2, top_j + 1))",
     "all(max_dwell[j] < l_star(j) - 2 for j in range(2, top_j + 1))", "FAIL"),
    (22, "census fence: max dwell(12..16)", "census 11 -> 12",
     "== [8, 8, 9, 10, 11]", "== [8, 8, 9, 10, 12]", "FAIL"),
]

with open(args.main) as handle:
    source = handle.read()
scratch = os.path.abspath(args.scratch)
os.makedirs(scratch, exist_ok=True)
env = dict(os.environ)
if args.pythonpath:
    env["PYTHONPATH"] = os.path.abspath(args.pythonpath)
covered = set()
for index, (number, prefix, label, old, new, expected) in enumerate(MUTANTS):
    if source.count(old) != 1:
        check(f"check {number}: anchor for '{label}' found exactly once", False)
        continue
    path = os.path.join(scratch, f"g6_mutant_{index:02d}.py")
    with open(path, "w") as handle:
        handle.write(source.replace(old, new))
    done = subprocess.run([sys.executable, "-s", "-B", path], capture_output=True,
                          text=True, env=env, timeout=600)
    failed = [line.split("] ", 1)[1] for line in done.stdout.splitlines()
              if line.strip().startswith("[FAIL]")]
    target_failed = any(name.startswith(prefix) for name in failed)
    if expected == "FAIL":
        ok = done.returncode == 1 and target_failed
    elif expected == "PASS":
        ok = done.returncode == 0 and "ALL CHECKS PASS" in done.stdout
    else:  # PASS-13: the run fails elsewhere, but check 13 itself passes
        ok = done.returncode == 1 and not target_failed
    if expected == "FAIL" and ok:
        covered.add(number)
    print(f"     check {number:2d} | {label}: exit {done.returncode}, failing checks {len(failed)}"
          f"{' (target among them)' if target_failed else ''}")
    check(f"check {number}: '{label}' -> {expected}", ok)

missing = sorted(set(range(1, 23)) - covered)
print(f"     checks with a demonstrated failing input: {sorted(covered)}")
print(f"     checks without one: {missing}")
check("every check except 10 (F2) and 13 (F3) has a demonstrated failing input",
      missing == [10, 13])

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
