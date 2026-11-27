#!/usr/bin/env python3
"""Audit of the author's L1 evidence program: mutation kills and sweep budget.

Subject: wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py as frozen
on 2026-11-11 (the file as it stood at 2026-11-11T00:19:14Z), with its
required inputs tools/core/harness.py, tools/core/maps.py, tools/core/dyadic.py.

What this checks (exit 0 iff every expectation below is met)
-------------------------------------------------------------
1. Baseline: the unmodified program exits 0 under --quick.
2. Mutation kills: each of seven wrong versions of the program's bridge,
   maps or trivial-correspondence check is applied as an exact one-site text
   substitution, and the mutated program must not go green under --quick: it
   exits nonzero, or it fails to finish within 30 s (reported as a timeout;
   the program's cycle tracer has no step cap, so a wrong shortcut step makes
   it loop instead of failing). This names, for each evidence leg, an input
   on which it fails, so the legs are not decoration.
3. Documented survivor: cutting the sweep iteration budget from 1000 to 20
   steps must leave the program green (exit 0), and at that budget some
   starts in [-2000, 2000] must reach no repeated value. So the sweep census
   cannot tell a complete sweep from one that silently skipped starts; its
   completeness rests on budget headroom that the program does not report.
4. Headroom, computed here independently of the program: under the shortcut
   map and the charter map on [-20000, 20000] \\ {0}, the largest number of
   steps any start needs before its orbit repeats a value is below the
   program's budget of 1000, so the program's full run skipped no start.

Exact integer arithmetic only. Deterministic.

Rerun. The author's program imports ``Checker``, ``evidence_parser``,
``collatz_c`` and ``collatz_t`` from the repository's ``tools`` package, so
run this leg in an environment where ``import tools`` provides them (the
mutated copies are started with the same interpreter and environment), and
pass the path of the program:

    python3 author_harness_audit.py <claim folder>/evidence/main.py

Runtime: about 35 s on a current laptop (one mutant runs to the timeout).
"""

import os
import subprocess
import sys
import tempfile

# (name, exact text in main.py, replacement); each must occur exactly once
KILLING_MUTANTS = [
    ('Psi inserts 3u + 3',
     'insert=lambda u: 3 * u + 1',
     'insert=lambda u: 3 * u + 3'),
    ('Psi inserts before the odd element',
     '        c_cycle.append(x)\n'
     '        if x % 2 != 0:\n'
     '            c_cycle.append(insert(x))\n',
     '        if x % 2 != 0:\n'
     '            c_cycle.append(insert(x))\n'
     '        c_cycle.append(x)\n'),
    ('bridge Phi deletes (3u + 1)/2',
     'dropped = {3 * x + 1 for x in t_cycle if x % 2 != 0}',
     'dropped = {(3 * x + 1) // 2 for x in t_cycle if x % 2 != 0}'),
    ('C-sweep Phi deletes nothing',
     'dropped = {3 * u + 1 for u in c_cycle if u % 2 != 0}',
     'dropped = set()'),
    ('charter step uses 3x - 1',
     'return x // 2 if x % 2 == 0 else 3 * x + 1',
     'return x // 2 if x % 2 == 0 else 3 * x - 1'),
    ('shortcut step uses (3x - 1)/2',
     'return x // 2 if x % 2 == 0 else (3 * x + 1) // 2',
     'return x // 2 if x % 2 == 0 else (3 * x - 1) // 2'),
    ('trivial Phi check deletes 2',
     'dropped = {3 * 1 + 1}',
     'dropped = {2}'),
]

# seconds before a mutated program counts as not terminating
TIMEOUT = 30

SURVIVOR_BUDGET = 20
SURVIVOR = [
    ('T-sweep budget 20',
     'def find_cycles_in_range(radius, max_steps=1000):',
     f'def find_cycles_in_range(radius, max_steps={SURVIVOR_BUDGET}):'),
    ('C-sweep budget 20',
     'def find_c_cycles_in_range(radius, max_steps=1000):',
     f'def find_c_cycles_in_range(radius, max_steps={SURVIVOR_BUDGET}):'),
]


def run_program(source):
    """Run a version of main.py under --quick; return its exit code.

    Returns the string 'timeout' if the program does not finish within
    TIMEOUT seconds (the unmodified program needs well under 1 s).
    """
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, 'main.py')
        with open(path, 'w') as handle:
            handle.write(source)
        try:
            result = subprocess.run([sys.executable, path, '--quick'],
                                    env=environment, capture_output=True,
                                    text=True, check=False, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            return 'timeout'
    return result.returncode


def substitute(source, substitutions):
    """Apply exact one-site substitutions; raise if a site is not unique."""
    for name, old, new in substitutions:
        sites = source.count(old)
        if sites != 1:
            raise ValueError(f'mutant {name!r}: {sites} sites, expected 1')
        source = source.replace(old, new)
    return source


def steps_to_repeat(step, start):
    """Number of steps until the orbit of start first repeats a value."""
    seen = set()
    x = start
    while x not in seen:
        seen.add(x)
        x = step(x)
    return len(seen)


def t_step(x):
    """Shortcut map on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def c_step(x):
    """Charter map on the integers."""
    return x // 2 if x % 2 == 0 else 3 * x + 1


def main():
    if len(sys.argv) != 2:
        print('usage: author_harness_audit.py <path to evidence/main.py>')
        return 2
    with open(sys.argv[1]) as handle:
        source = handle.read()
    failures = []
    count = 0

    def check(name, ok, detail=''):
        nonlocal count
        count += 1
        print(f'  [{"ok" if ok else "FAIL"}] {name}'
              + (f' -- {detail}' if detail else ''), flush=True)
        if not ok:
            failures.append(name)

    # 1. baseline
    code = run_program(source)
    check('baseline program is green under --quick', code == 0,
          f'exit {code}')

    # 2. killing mutants
    for mutant in KILLING_MUTANTS:
        code = run_program(substitute(source, [mutant]))
        check(f'mutant killed: {mutant[0]}', code != 0,
              'no termination within 30 s' if code == 'timeout'
              else f'exit {code}')

    # 3. documented survivor: a tiny budget stays green
    code = run_program(substitute(source, SURVIVOR))
    skipped = sum(1 for start in range(-2000, 2001)
                  if start != 0
                  and steps_to_repeat(t_step, start) > SURVIVOR_BUDGET)
    check(f'sweep budget {SURVIVOR_BUDGET} stays green although starts '
          f'are skipped', code == 0 and skipped > 0,
          f'exit {code}, {skipped} of 4000 T-sweep starts exceed the budget')

    # 4. headroom of the real budget on the full window
    worst = {}
    for label, step in (('shortcut', t_step), ('charter', c_step)):
        worst[label] = max(steps_to_repeat(step, start)
                           for start in range(-20000, 20001) if start != 0)
    check('full-window starts all repeat within the budget of 1000',
          max(worst.values()) < 1000,
          f'largest steps to repeat: shortcut {worst["shortcut"]}, '
          f'charter {worst["charter"]}')

    if failures:
        print(f'FAILURES ({len(failures)} of {count} checks): '
              + ', '.join(failures))
        return 1
    print(f'ALL CHECKS PASS ({count} checks)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
