---
name: theory/g0_cycles/L7918_one_factor_source_controls/_proof
desc: "Complete half-numerator matching and rotation reduction prove the declared finite table."
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# theory/g0_cycles/L7918_one_factor_source_controls/_proof

***

## Exhaustive construction

Each positive k-word of total s is uniquely encoded by its k-1 strictly
increasing cut positions in 1,...,s-1. Let u,v be t-words of totals a_1,a_2.
Concatenation has

    rho(uv)=3^t rho(u)+2^a_1 rho(v).

Every full word occurs uniquely with a_1 in t,...,2a-t and a_2=2a-a_1.
For each such split and K=D or M, group all v by 2^a_1*rho(v) modulo K;
match u against -3^t*rho(u). No start-value cutoff or random sample is
used. Recompute each matched full numerator and check its divisibility.
Test DM directly. A unit word would occur in both matched enumerations,
so the observed zero intersection is a complete finite exclusion.

Reject every word invariant under a proper divisor rotation. Compute
h_i=sum_(j<t)w_(i+j)-a at all 2t cuts and retain only words whose |h_i|
is nonconstant. Use the least lexicographic rotation as the unique key.
Independently enumerate every t-word of total a and test D|rho(v).

| t,a | D | M | D-full necklaces | M-full necklaces | half unit words | full unit words |
|---|---|---|---|---|---|---|
| 3,5 | 5 | 59 | 5 | 0 | 0 | 0 |
| 5,8 | 13 | 499 | 41 | 0 | 0 | 0 |
| 5,9 | 269 | 755 | 7 | 2 | 0 | 0 |
| 7,12 | 1909 | 6283 | 50 | 8 | 0 | 0 |
| 7,13 | 6005 | 10379 | 55 | 22 | 0 | 0 |
| 9,15 | 13085 | 52451 | 217 | 46 | 0 | 0 |
| 9,16 | 45853 | 85219 | 274 | 122 | 0 | 0 |
| 9,17 | 111389 | 150755 | 519 | 290 | 0 | 0 |

The [[theory/g0_cycles/L7918_one_factor_source_controls/evidence/_index|checker]] regenerates these counts, tests them
with guards active under optimization, and checks every matched numerator.
Its summary is not a retained list of all words; testing a further predicate
on all 1658 necklaces requires regenerating those words.

## Meaning of the controls

Since gcd(D,M)=1, a D-full word is ordinary at the least positive odd
forcing d=M/gcd(rho(w),M), which is coprime to D. An M-full word is
ordinary at d=D/gcd(rho(w),D), coprime to M. These are actual positive
integer cycles with their stated forcing, not ordinary unit cycles.
Thus either separate conductor premise admits targetless controls.

A proposed set of sufficient hypotheses must exclude every control it
admits. An intermediate lemma or a narrower subclass argument need not
fail on all controls: additional proved hypotheses may exclude them.
No conclusion about all t,a, or about joint unit-source rectification,
follows from this finite table.
