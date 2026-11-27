#!/usr/bin/env python3
"""Negative controls for math_check.py: each leg must be able to fail.

What this checks
----------------
Each control loads math_check.py from this directory, plants one defect in
memory, runs the affected leg, and requires that the leg records the named
failure. An exception does not count as caught. The file on disk is never
changed. Controls:

1. Wrong class: the inverse-branch residue is shifted by 2^e, so the (V1)
   leg must fail.
2. Wrong divergence formula: the (V3) depth e + min(A, B) becomes
   e + max(A, B), so the (V3) check must fail.
3. Broken connector: the schedule word uses c = v_1, so the realizer leg
   must flag the interior entries and the exits.
4. Shifted periodic point: x_W moves by 2^12, so the realizer leg must fail.
5. Wrong F1 schedule: the gap word V + (v_1 + 1,) replaces the gap that
   reproduces V, so the F1 witness check must fail (1 and 5 leave the
   nested classes).

Deterministic; standard library only; exit 0 iff every control is caught.

Rerun:
  python3 math_check_controls.py
"""

import importlib.util
import io
import os
import sys
from contextlib import redirect_stdout

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))


def fresh():
    spec = importlib.util.spec_from_file_location(
        'math_check', os.path.join(HERE, 'math_check.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def caught(mod, leg, needle=''):
    """Run one leg quietly; True only if it ran to the end and recorded a
    failure whose name contains `needle`."""
    try:
        with redirect_stdout(io.StringIO()):
            leg()
    except Exception:
        return False
    return any(needle in f for f in mod.FAILURES)


def control_wrong_class():
    mod = fresh()
    real = mod.word_class

    def bad(u, a, b):
        r, m = real(u, a, b)
        return (r + (m >> 1)) % m, m
    mod.word_class = bad
    return caught(mod, mod.leg_v1, '(V1)')


def control_max_formula():
    mod = fresh()
    real = mod.claimed_v3

    def bad(e, A, B):
        if A is None or B is None:
            return real(e, A, B)
        return e + max(A, B)
    mod.claimed_v3 = bad
    return caught(mod, mod.leg_v2_v3_v4, '(V3)')


def control_broken_connector():
    mod = fresh()
    real = mod.schedule_word

    def bad(V, ds, gaps=None):
        if gaps is None:
            gaps = [(V[0],)] * (len(ds) - 1)
        return real(V, ds, gaps)
    mod.schedule_word = bad
    if not caught(mod, mod.leg_realizer):
        return False
    names = ' '.join(mod.FAILURES)
    return 'interior' in names and 'exits' in names


def control_shifted_point():
    mod = fresh()
    real = mod.periodic_point

    def bad(V, a, b):
        num, den = real(V, a, b)
        return num + den * 2 ** 12, den
    mod.periodic_point = bad
    return caught(mod, mod.leg_realizer, 'realizer')


def control_wrong_f1_gap():
    mod = fresh()
    real = mod.schedule_word

    def bad(V, ds, gaps=None):
        if gaps is not None and len(V) <= 2 and all(g == V for g in gaps):
            gaps = [tuple(V) + (V[0] + 1,)] * len(gaps)
        return real(V, ds, gaps)
    mod.schedule_word = bad
    return caught(mod, mod.leg_witnesses, 'F1')


def main():
    controls = [
        ('wrong class residue is caught by the (V1) leg', control_wrong_class),
        ('e + max(A, B) is caught by the (V3) check', control_max_formula),
        ('connector c = v_1 is caught (interior and exits)',
         control_broken_connector),
        ('shifted periodic point is caught by the realizer leg',
         control_shifted_point),
        ('a gap word that leaves V is caught by the F1 check',
         control_wrong_f1_gap),
    ]
    fails = 0
    for name, fn in controls:
        ok = fn()
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
        fails += not ok
    if fails:
        print(f'FAILURES ({fails} of {len(controls)} controls not caught)')
        return 1
    print(f'ALL CONTROLS CAUGHT ({len(controls)} controls)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
