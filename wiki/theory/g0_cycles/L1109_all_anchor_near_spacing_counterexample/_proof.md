---
name: theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_proof
title: "All-anchor near counterword: exact proof and census"
desc: "The integer-consumer interface, full-conductor rational witness and exhaustive finite minimality certificate."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# All-anchor near counterword: exact proof and census

***

## Why the tests are valid for integers

All L_i and R_i in the stated transform are integer powers of two. Dividing
by their common gcd leaves integral coefficients of gcd one. Consequently
integer original odd states give integer x, and the source recurrence is
exactly 2^c_i*x_(i+1)=3*x_i+b_i. No portion of the conductor is divided
out in this normalization.

Subtracting identical future parity compositions gives 2^r divisibility of
an integer original difference, since its other multiplier is odd. Subtracting
the common backward parity block gives 3^o divisibility. The coprime factors
combine. For transformed differences, subtraction of matching complete affine
compositions gives 2^s divisibility from the future and 3^t divisibility
from the past. The sources must agree, not merely the c exponents. A nonzero
integer multiple of the product has at least that absolute value.

Zero differences are omitted. If a shifted pair has matching labels for a
whole cycle, subtraction of the full recurrence gives
(2^A-3^K)(x_i-x_j)=0, so it is a zero difference. There is no
infinite-context violation to count in that case.

Thus an all-anchor violation supplier would exclude integral original cycles
in its domain. The following word disproves that supplier's quantified
conclusion while satisfying its hypotheses.

## The counterword

Take

```text
111111100110000101100111110
```

The full composition of its source-one shortcut branches has fixed point

    n_0=811793219/5077565,
    Delta=2^27-3^17=5077565,
    min n_i=209396707/5077565.

Every reduced denominator is D=Delta. The retained replay checks every
actual numerator parity, exact closure, positivity, and 27 distinct states,
so this is a primitive actual rational orbit. Its canonical Bezout choice is
h=12,u=19, since 27*12-17*19=1 and 1<=12<17. It is near because
3^12>2^19.

For all 27*26/2=351 original pairs, the smallest exact spacing ratio is

    6381803/5077565 > 1.

It occurs at indices (0,1), with forward length r=6 and backward odd
count o=0. At each of the 17 odd anchors, reconstruct the primitive
transform from that anchor's coefficients and match its complete sources.
All 17*17*16/2=2312 transformed pairs pass. Their smallest ratio is

    6056393/5077565 > 1,

at shortcut anchor 3 and transformed indices (0,4), with empty contexts.
Every transformed value is positive, and all transformed pairs have nonzero
difference. These exact finite comparisons establish the counterexample.

The asset
`wiki/research/g0_cycles/all_anchor_near_spacing/evidence/assets/witnesses.json`
contains the word and stated exact values. The shared replay reconstructs the
orbit by affine composition and the transform from the extended weighted
shift, compares its power-one coefficients with the direct L1090 recipe,
and checks all pairs using exact integers and rational arithmetic. It consumes
neither a search trace nor a cached success report.

## Finite minimality

Rotation permutes original states and the full family of odd-anchor systems.
Thus passing every test is rotation-invariant, and it suffices to examine one
representative of each primitive necklace. Exact comparison of powers lists
all canonical near cells with A<=27 and k=K/gcd(A,K)>=2. The complete
census gives

| Cell | Primitive necklaces | Pass original | Pass every anchor |
| --- | ---: | ---: | ---: |
| (5,3) | 2 | 0 | 0 |
| (8,5) | 7 | 2 | 0 |
| (10,6) | 20 | 0 | 0 |
| (15,9) | 333 | 0 | 0 |
| (16,10) | 497 | 0 | 0 |
| (20,12) | 6288 | 0 | 0 |
| (24,15) | 54477 | 0 | 0 |
| (25,15) | 130750 | 0 | 0 |
| (27,17) | 312455 | 7379 | 1 |

The unique survivor is the displayed word up to rotation. For each cell the
enumerator produces distinct words, each checked to be strictly smaller than
every nontrivial rotation. A set rejects duplicate outputs. Its output count
is compared with

    (1/A) sum_(e|gcd(A,K)) mu(e) binom(A/e,K/e).

Words that are e-fold repeats correspond to length A/e words with K/e
ones; Mobius inversion counts primitive words, each with A distinct
rotations. Thus the count and the explicit canonical/uniqueness checks prove
that the generated representatives exhaust the domain, without relying solely
on the generator's claimed coverage. Every candidate is reconstructed and
tested exactly, with zero differences omitted. The default entry point
recomputes all 504829 necklaces and the near-cell list; expected table data
alone warrants nothing.

## Controls and remaining scope

The signed 3x-1 and negative 3x+1 controls and the 5x+1 controls pass their
integer tests, replacing 3 by 5 where appropriate and retaining the signed
source. Zero transformed differences in the controls are omitted. Spacing
itself is sign-neutral; both the positive conductor and the near orientation
are satisfied by the counterword rather than being assumed from spacing.

For rational states with denominator D the composition argument gives only
membership in (2^s*3^t/D) Z. This actual rational orbit nevertheless
satisfies the stronger real lower bounds. Original integrality, or a new
condition excluding this word, must enter any replacement supplier. No integer
cycle is excluded here, and no infinite conclusion follows from the empty
finite census rows.
