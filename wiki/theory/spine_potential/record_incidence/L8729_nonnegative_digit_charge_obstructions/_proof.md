---
name: theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions/_proof
title: "Proof of the four digit-charge obstructions"
desc: "Positive rational certificates separate four nonnegative charge cones from strict descent."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of the four digit-charge obstructions

***

For each of the four feature lists in the statement, write f(k) for its
integer feature vector. The retained certificate supplies positive rational
weights a_i and literal paths k_i -> F^h(k_i), with h as in the statement,
such that

$$\sum_i a_i\bigl(f(k_i)-f(F^h(k_i))\bigr)\leq 0$$

componentwise. For any nonnegative coefficient vector w, its scalar product
with this vector is nonpositive. If w dot f strictly decreased on every
legal h-step path, each summand in the scalar product would be positive.
The positive combination would then be positive, a contradiction.

The four certificates have respectively 15, 27, 7 and 18 paths. Their exact
sources, endpoints and rational weights are the four `digit_charge*.json`
inputs (including the file prefixed `coupled_`) in the
[[research/spine_potential/record_incidence/evidence/_index|shared evidence
owner]]. The checker computes ordinary base-two and base-three numerals
from scratch, with no leading zeros. It enumerates all indicated blocks or
ordered subsequences, and in the fourth case every product of a binary and
a ternary feature. There are 324 features in that last case. It recomputes
each literal path and each weighted coordinate inequality using integers and
fractions; no optimizer or cached success is required.

These are four specific finite cones of nonnegative weights. The statement
does not exclude signed charges, every cross-prime function, or positive-path
termination. Allowing four-step amortization and nonadjacent pairs does not
rescue these specified cones.

## Verification record

Author-recorded finite certificate proof. The original search selected the
supports; exact rational certificate replay supplies their warrant. The
replay and the mathematical separation argument are not an independent
examination. Negative-map fixed points and the different five-map branches
remain controls rather than objects excluded by this result.
