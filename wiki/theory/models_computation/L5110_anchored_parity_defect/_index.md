---
name: theory/models_computation/L5110_anchored_parity_defect
title: "L5110: parity defect of the minimal Hankel recurrence"
desc: "Doubling invariance forces a residual of minus two in the recurrence fitted at the first nonzero coefficient."
tags: []
sources: []
id: L5110
statement: "Let b:N_0->{0,1} satisfy b(0)=0 and b(2n)=b(n). Let its first nonzero index m>=3 be odd, and let k be its first subsequent odd nonzero index, with m<k<2m. Define c_0,...,c_m by sum_(j=0)^m c_j b(i+j)=b(i+m+1) for 0<=i<=m; these coefficients exist uniquely and are integers. Then c_1=1, c_j=0 for odd j>=3, and b(m+k)-sum_(j=0)^m c_j b(k-1+j)=-2."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# L5110: parity defect of the minimal Hankel recurrence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5110_anchored_parity_defect/_proof|_proof]]: A formal-series parity identity determines the odd part of the fitted denominator and forces its later defect.

[[theory/models_computation/L5110_anchored_parity_defect/evidence/_index|evidence/]]: Exact finite coefficient identities, fitted residuals, boundary closure and 494 parity-lemma instances.

***

## Statement

Let b:N_0->{0,1} satisfy b(0)=0 and b(2n)=b(n). Suppose its first nonzero
index m>=3 is odd and its next odd nonzero index k satisfies m<k<2m.
Fit the unique integer coefficients c_0,...,c_m by
sum_j c_j b(i+j)=b(i+m+1), for 0<=i<=m. Then c_1=1, all other
odd-indexed c_j vanish, and the recurrence residual at row k-1 is -2.

The statement is proved in the [author-recorded argument](_proof.md).
It concerns the minimal anchored recurrence, not every possible recurrence
or every Hankel method. No independent verification or Lean warrant is claimed.

The coefficients are fitted using rows zero through m. The specified later
row has residual -2 even though the fitting matrix has determinant plus or
minus one. A binary model on indices through 64 also satisfies every retained
Collatz coefficient equality and has this defect; it is not an infinite
Collatz invariant.

## Roadmap

The stated defect is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|whole-target sketch]]
explains why global rank control remains missing after retaining bordered
minors. A different, higher-order recurrence is outside this obstruction.

## Verification

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/L5110_anchored_parity_defect/evidence/main.py

The check reconstructs the finite coefficient model and its fitted recurrence,
then tests the lemma on a precisely stated finite family. The general theorem
rests on the written proof. Arithmetic is exact; expected runtime is a few
seconds or less. The [evidence description](evidence/_index.md) states the scope.
