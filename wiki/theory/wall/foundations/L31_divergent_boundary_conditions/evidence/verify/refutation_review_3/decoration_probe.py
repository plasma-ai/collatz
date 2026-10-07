#!/usr/bin/env python3
"""Mutation probe for the floor-chain tightness sub-check of the L31
evidence program (finding F1 of the refutation review report).

Run from the repository root, in the repository environment:

    uv run --no-sync python wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/decoration_probe.py

The evidence program's `check_tightness` claims to check "floor chain
equality at n0 = 2^m (k = m <= 60)", but its expression
`(2**m) * 8**0 == 2**m` hard-codes a(m) = 0 and never runs an orbit.
This probe replaces the program's C map with a mutant that sends 32 to
97 = 3 * 32 + 1 (so for m >= 5 the orbit of 2^m takes an odd step
before time m and the chain n0 8^a(m) >= 2^m is strict at k = m),
while leaving C(1) = 4 and the orbit of 2^30 - 1 over 60 steps
unchanged; every mutant orbit from n0 <= 64 still reaches 1.
Expected outcome: the evidence check still passes (no failing input),
and the review's leg 1 floor-equality set check fails under the same
mutant. Exit 0 iff both expectations hold.
"""

import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mutant(n):
    if n == 32:
        return 97
    return n // 2 if n % 2 == 0 else 3 * n + 1


def main():
    evidence = load('l31_evidence', ROOT / 'main.py')
    legs = load('l31_review_legs',
                pathlib.Path(__file__).resolve().parent / 'review_legs.py')
    from tools import Checker
    # the mutant really breaks floor-chain tightness at (2^m, m)
    n, a = 2 ** 5, 0
    for _ in range(5):
        a += n % 2
        n = mutant(n)
    broken = 2 ** 5 * 8 ** a > 2 ** 5
    evidence.collatz_c = mutant
    checker = Checker(quiet=True)
    evidence.check_tightness(checker)
    evidence_passes = checker.passed
    legs.c_map = mutant
    legs.RESULTS.clear()
    legs.leg1(bound=64, tail=6)
    review_fails = not all(ok for _, ok in legs.RESULTS)
    print(f'mutant breaks tightness at (2^5, 5): {broken}')
    print(f'evidence check_tightness passes under mutant: {evidence_passes}')
    print(f'review leg 1 detects the mutant: {review_fails}')
    return 0 if (broken and evidence_passes and review_fails) else 1


if __name__ == '__main__':
    sys.exit(main())
