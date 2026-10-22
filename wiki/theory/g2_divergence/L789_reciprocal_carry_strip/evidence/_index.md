---
name: theory/g2_divergence/L789_reciprocal_carry_strip/evidence
desc: |
  Exact finite controls of the reciprocal-strip theorem, prescribed signed
  collision, compatible rung anchors and division-free bounded-height wall
  decoder. Universal coverage rests on the accompanying proof.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L789_reciprocal_carry_strip/evidence

[[theory/g2_divergence/L789_reciprocal_carry_strip/_index|..]]

[[theory/g2_divergence/L789_reciprocal_carry_strip/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
Only the standard library and `tools.Checker`/`evidence_parser` are used;
the program writes no files. Both modes run the same full finite scope.

The prescribed target columns 64 and 76, source columns 83 and 95,
are checked first for each sign. Construction uses the exponent pairs
(8,5),(19,12), the signed input +1 or -1, and the source stream. Target
digits and modular inverses occur only in disjoint checks. The six
division-by-three and eight addition transitions are exhausted; the
written proof supplies their unbounded composition.

The general controls cover a=1,...,8, k=0,...,7, eight inputs and every
prefix through 129 bits, including signed integers, zero, a periodic
input and an aperiodic finite control. Seven consecutive nonunit pairs
from the pinned exponent list are checked at both signs through 257
bits. Their source bases are compatible canonical bases. This does not
check a transport from each previous rung's original anchor or window.
The h=-27,0,81 controls test the general integer correction separately.

The wall checks exhaust all 170 binary Toeplitz inputs through row 3,
then check rows 0,...,8 and columns [64,96) at both first-pair signs,
with q=8,16,32. A signed subset recurrence evaluates the determinant
polynomial over a finite ring; Gaussian elimination over the rationals
checks the resulting integer. The larger internal precision recovers
the exact-zero flag by the proved factorial bound. This is not division
by a nonunit, and no field frame recurrence constructs the wall.

Expected runtime is a few seconds. Failure of any stated check returns
nonzero, including under Python optimization. No cached success is read.
No finite scan proves the universal theorem, a fixed-state horizontal
machine, an unbounded-row frame rule or a windowed-minimum bound.
