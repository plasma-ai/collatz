#!/usr/bin/env python3
"""Runnable check for the walk_survival_reformulation lead: re-derive L564's
census by integer dynamics and test the reformulation of the residual
pointwise gap. The y < 3^tau side
condition of the identity is implemented in the comparison (without it,
tau = 1 shows a spurious MISMATCH: both length-1 words are stems).

L564(1) fixes the walk W(z) = (2^e(z) z - 1)/3, e(z) = 2 if z == 1 (mod 3) and
e(z) = 1 if z == 2 (mod 3), dying on a multiple of 3, and states that the walk
reads the letters of w in REVERSE order.  Define

    S(y) = 0                if y == 0 (mod 3)
    S(y) = 1 + S(W(y))      otherwise

= the number of consecutive non-multiples of 3 the walk from y visits.

CLAIM UNDER TEST (the reformulation):

    min { rep_{3^tau}(gamma_w) : w in {1,2}^tau off-stem }
      =  M(tau) := min { y >= 3 : S(y) >= tau }.

If it holds, the whole census is a statement about ONE deterministic integer
orbit structure, and the two stems are exactly the two integers that reach W's
fixed point.  Verified here against L564's committed table, which was produced
by an unrelated method (word enumeration + gamma).

Pure stdout; writes nothing.
"""
from __future__ import annotations

import pathlib
import re
import sys

CAP = 400          # step cap; anything reaching it is a cycle/divergence candidate
BOUND = 2_000_000  # scan y in [3, BOUND]

ROOT = next(parent for parent in pathlib.Path(__file__).resolve().parents
            if (parent / 'tools' / 'tools').is_dir())
TABLE = ROOT / (
    'collatz/theory/wall/wallk/L564_backward_walk_duality_certificates/'
    'evidence/assets/census_table_full.txt'
)


def step(z: int) -> int:
    """One minimal-exponent backward step; caller checks z % 3 first."""
    return (4 * z - 1) // 3 if z % 3 == 1 else (2 * z - 1) // 3


def survival(y: int) -> int:
    """S(y), capped.  Returns CAP+1 as a divergence/cycle flag."""
    n = 0
    z = y
    while z % 3 != 0:
        n += 1
        if n > CAP:
            return CAP + 1
        z = step(z)
    return n


print('WALK REFORMULATION — L564 census re-derived by integer dynamics')
print()

# --- The fixed point and the two stems, from the walk rule alone. ------------
print('## The walk\'s fixed point and the stems')
print(f'  W(1) = {step(1)}   (1 == 1 mod 3, so e = 2: (4*1-1)/3)')
print(f'  W(2) = {step(2)}   (2 == 2 mod 3, so e = 1: (2*2-1)/3)')
solutions = [y for y in range(1, 10_000) if y % 3 and step(y) == 1]
print(f'  integers y < 10^4 with W(y) = 1: {solutions}')
print('  -> 1 is W\'s only fixed point, and exactly {1, 2} reach it, so exactly two')
print('     integers survive forever.  These are L564(3)\'s two stems, whose')
print('     representatives are 1 and 2 -- the stem exception is not a convention,')
print('     it is the basin of the walk\'s unique fixed point.')
fixed = [y for y in range(1, 200_000) if y % 3 and step(y) == y]
print(f'  fixed points y < 2*10^5: {fixed}   (z(2^e - 3) = 1 has only z = 1, e = 2)')
print()

# --- Scan for the record-setters, which is all M(tau) needs. -----------------
print(f'## Scanning y in [3, {BOUND}] for survival records (CAP = {CAP})')
records: dict[int, int] = {}     # tau -> least y with S(y) >= tau
best = 0
flagged: list[int] = []
for y in range(3, BOUND + 1):
    if y % 3 == 0:
        continue
    s = survival(y)
    if s > CAP:
        flagged.append(y)
        continue
    if s > best:
        for tau in range(best + 1, s + 1):
            records[tau] = y
        best = s
print(f'  deepest survival found: S = {best}')
print(f'  divergence/cycle candidates (S > {CAP}): {flagged if flagged else "NONE"}')
print()

# --- Compare against L564's committed min-off-stem column. ------------------
print('## M(tau) against L564\'s committed "min off-stem" column')
table: dict[int, str] = {}
for line in TABLE.read_text().splitlines():
    m = re.match(r'\s*(\d+)\s+(\d+)\s+(\S+)\s+(>5000000000|\d+)', line)
    if m:
        table[int(m.group(1))] = m.group(4)

agree = disagree = vacuous = 0
print('  tau   M(tau) [integer dynamics]   L564 table   verdict')
for tau in sorted(records):
    if tau not in table:
        continue
    mine, theirs = records[tau], table[tau]
    if mine >= 3 ** tau:
        # the identity carries the side condition y < 3^tau; with no such y
        # the off-stem set below 3^tau is empty and the row is vacuous
        # (tau = 1 is the only case in range: both length-1 words are stems)
        vacuous += 1
        print(f'  {tau:4d}   {mine:>22}   {theirs:>10}   VACUOUS (M >= 3^tau; empty off-stem set)')
        continue
    good = str(mine) == theirs
    agree += good
    disagree += not good
    print(f'  {tau:4d}   {mine:>22}   {theirs:>10}   {"MATCH" if good else "MISMATCH"}')
covered = max(records) if records else 0
print()
print(f'  rows compared: {agree + disagree}   MATCH: {agree}   MISMATCH: {disagree}   VACUOUS: {vacuous}')
print(f'  coverage: tau = 2..{covered} (the scan bound {BOUND} caps this, not the method)')
print()

# --- What the reformulation says about the residual gap. -------------------
print('## Consequence for the residual pointwise gap')
print('  A general pointwise floor on the binary alphabet asserts M(tau) -> infinity.')
print('  M is non-decreasing by construction, and by L564(2) so is the census')
print('  minimum, so the two agree in shape.  M(tau) -> infinity FAILS iff some')
print('  y >= 3 has S(y) = infinity, i.e. iff the minimal-exponent backward walk')
print('  has an orbit besides {1, 2} that never meets a multiple of 3.')
print('  W is DETERMINISTIC: no branching, one orbit per y.  So the residual is a')
print('  statement about a single integer dynamical system, not an aggregate one --')
print('  which is exactly why L545(c)\'s Fourier/moment/completion detours cannot')
print('  reach it.  Drift heuristic, for orientation only (NOT a proof):')
import math
up, down = math.log2(4 / 3), math.log2(2 / 3)
print(f'    e = 2 branch multiplies by ~4/3 (log2 = {up:+.4f}), e = 1 by ~2/3 ({down:+.4f});')
print(f'    equidistribution of z mod 3 gives mean log2-drift {(up + down) / 2:+.4f} < 0,')
print('    so orbits are expected to descend into the small numbers and die.')
print()
print(f'RESULT: {"PASS" if disagree == 0 and not flagged else "FAIL"}'
      f' ({agree} table rows re-derived by an independent method,'
      f' {len(flagged)} divergence candidates)')
sys.exit(0 if disagree == 0 and not flagged else 1)
