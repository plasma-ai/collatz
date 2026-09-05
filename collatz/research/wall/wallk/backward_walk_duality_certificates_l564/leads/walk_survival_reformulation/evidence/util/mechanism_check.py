#!/usr/bin/env python3
"""Confirm the MECHANISM behind the reformulation, not just the minima.

L564(1): "the walk reads the letters of w in reverse order".  If that is exact,
then for every w in {1,2}^tau the walk started at y = rep_{3^tau}(gamma_w) takes
minimal exponents e = a_tau, a_{tau-1}, ..., a_1 and survives exactly tau steps
before it may die.  Verified here by full enumeration at every tau <= 12.
"""
from __future__ import annotations
import itertools

def gamma_rep(letters):
    tau = len(letters); c_w = 0; run = 0
    for i, a in enumerate(letters, 1):
        c_w += 3 ** (tau - i) * 2 ** run
        run += a
    mod = 3 ** tau
    return (c_w * pow(pow(2, run, mod), -1, mod)) % mod

def e_of(z): return 2 if z % 3 == 1 else 1
def step(z): return (2 ** e_of(z) * z - 1) // 3

print('MECHANISM CHECK — the walk reads w in reverse, exactly')
bad = 0; total = 0
for tau in range(1, 13):
    for letters in itertools.product((1, 2), repeat=tau):
        total += 1
        y = gamma_rep(list(letters))
        z = y; seq = []
        for _ in range(tau):
            if z % 3 == 0: break
            seq.append(e_of(z)); z = step(z)
        if seq != list(reversed(letters)):
            bad += 1
            if bad <= 5:
                print(f'  MISMATCH tau={tau} w={letters} rep={y} walk_exponents={seq}')
    print(f'  tau={tau:2d}: {2**tau:5d} words checked, cumulative mismatches={bad}')
print()
print(f'words checked: {total};  mismatches: {bad}')
print('  -> every word\'s representative walks its own letters in reverse, so')
print('     "class survives tau steps" IS "the integer walk from its least')
print('     positive representative survives tau steps".  The census minimum at')
print('     depth tau therefore equals min{y : 3 <= y < 3^tau, S(y) >= tau},')
print('     which is the lead\'s M(tau) whenever M(tau) < 3^tau -- every tau >= 2.')
print(f'RESULT: {"PASS" if bad == 0 else "FAIL"}')
