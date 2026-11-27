#!/usr/bin/env python3
"""Negative controls for independent_check.py: its legs must be able to fail.

What this checks
----------------
Each control loads independent_check.py from this directory, plants one
specific defect in memory, runs the affected leg, and requires that the leg
records a failure or raises. The file on disk is never changed. Controls:

1. Wrong class residue. The closed form returns r + 2^e instead of r, so
   leg A ((V1) by set equality) must fail.
2. Broken connector. Every gap letter is lowered by one, so the stage-1
   connector c = v_1 + 1 becomes c = v_1. Leg D must flag the exits and
   the interior exactness.
3. Corrupted periodic point. Bit 40 of the 2-adic contraction value is
   flipped. Leg C (two-route agreement) must fail, and leg D must stop on
   disagreeing depth routes.
4. Mutated divergence formula. The (V3) check uses e + max(A, B), so leg B
   must fail on random pairs.

Deterministic; standard library only; exit 0 iff every control is caught.

Rerun (from the repository root after filing):
  python3 wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/negative_controls.py
"""

import importlib.util
import io
import os
import sys
from contextlib import redirect_stdout

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))


def fresh():
    """Load a fresh copy of independent_check.py as a module."""
    spec = importlib.util.spec_from_file_location(
        'independent_check', os.path.join(HERE, 'independent_check.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def caught(mod, leg):
    """Run one leg quietly; True if it recorded a failure or raised."""
    try:
        with redirect_stdout(io.StringIO()):
            leg()
    except Exception:
        return True
    return bool(mod.FAILURES)


def control_wrong_residue():
    mod = fresh()
    real = mod.class_closed_form

    def bad(word, a, b):
        r, m = real(word, a, b)
        return (r + (m >> 1)) % m, m
    mod.class_closed_form = bad
    return caught(mod, mod.leg_a_v1)


def control_broken_connector():
    mod = fresh()
    real = mod.build_U

    def bad(V, ms, gaps):
        gaps = [tuple([g[0] - 1] + list(g[1:])) if g[0] > 1 else g
                for g in gaps]
        return real(V, ms, gaps)
    mod.build_U = bad
    if not caught(mod, mod.leg_d_realizer):
        return False
    names = ' '.join(mod.FAILURES)
    return 'EXIT' in names and 'interior' in names


def control_corrupt_point():
    mod = fresh()
    real = mod.periodic_point_mod

    def bad(V, a, b, K):
        return real(V, a, b, K) ^ (1 << 40)
    mod.periodic_point_mod = bad
    ok_c = caught(mod, mod.leg_c_periodic_points)
    mod2 = fresh()
    mod2.periodic_point_mod = bad
    ok_d = caught(mod2, mod2.leg_d_realizer)
    return ok_c and ok_d


def control_max_formula():
    mod = fresh()
    real_min = min

    def leg():
        # rebind min inside the module so the (V3) predicate reads max
        mod.min = max
        try:
            mod.leg_b_v2_v3_v4()
        finally:
            mod.min = real_min
    return caught(mod, leg)


def main():
    controls = [
        ('wrong class residue is caught by leg A', control_wrong_residue),
        ('connector c = v_1 is caught by leg D (EXIT and interior)',
         control_broken_connector),
        ('corrupted periodic point is caught by legs C and D',
         control_corrupt_point),
        ('e + max(A, B) is caught by leg B', control_max_formula),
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
