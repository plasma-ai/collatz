---
name: theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_proof
desc: |
  Integer-minimum bounds and complete finite orbit checks give the stated global extremal-mean controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_proof

***



## Negative unit-3 minimum

For 3n-1=2^a n_next,

    2^(A/k) = geometric_mean(3-1/n_i) >= 3-1/n_min.

Thus at mean <=beta0<log_2 3, it is the **minimum**, not every state, that
is at most 1/(3-2^beta0). A bound on every state would be false: in the cycle
(5,7), beta0=3/2 gives the bound 3+2 sqrt(2)<7.

The minimum bound still proves attainment of the minimum mean.
It also certifies that 3/2 is the global nontrivial minimum: a cycle at or
below this mean has minimum less than 6 because (17/6)^2>8. The possible
odd minima 1,3,5 have exact forward orbits leading to the fixed point 1 or
the cycle (5,7). Hence the latter is minimal. Every arrangement of t copies
of its word (1,2) and B>=1 fixed seeds of exponent 1 has mean strictly
between 1 and 3/2 and cannot normalize integrally. This is an all-length
mirror failure, independent of a finite permutation test.

## Positive 5x+3 maximum and primitiveness

A cycle of mean at least 5/2 has minimum less than 5, since
(5+3/5)^2<32. The possible odd minima 1 and 3 give the fixed point 1 and
(3,9), word (1,4). Therefore 5/2 is the global nontrivial maximum. Its
higher-mean seeded supplier with exponent-3 seeds is false at every t,B.
Nonprimitiveness of (3,9) does not invalidate this statement about all
ordinary 5x+3 cycles.

It does matter if the proposed transport insists on primitive offset data.
Among the displayed mean-7/3 cycles, the cycles through 39 and 51 have gcd
3 with the offset and are **not primitive**. The cycles through 43, 53 and
61 are primitive:

    (43,109,137), word (1,2,4);
    (53,67,169), word (2,1,4);
    (61,77,97),  word (2,2,3).

All seeded rearrangements with one source copy and B=1..4 were checked:
414, 414 and 52 distinct words respectively, with no integral output. For
B>=t, their seeded mean is at least 5/2; equality can only be the (3,9)
cycle, whose exponent word contains no 3, whereas the seeded multiset does.
Thus B>=t is excluded at all lengths. No assertion that 7/3 is the maximal
primitive mean is made, and no exclusion for all B<t is inferred.

## Primitive offset-5 and offset-13 sources

These controls can be certified globally in the relevant below-two range.
For 3x+q, mean >=r/s implies minimum <N whenever

    (3+q/N)^s < 2^r.

At q=5 choose (r,s,N)=(5,3,29). Every odd start below 29 (14 starts)
reaches one of the fixed cycles of means 3 and 2 or the primitive cycles
(19,31,49) and (23,37,29), both of mean 5/3. Hence the largest cycle mean
strictly below 2 is exactly 5/3.

At q=13 choose (r,s,N)=(8,5,415). The 207 odd starts below 415 all reach
explicit cycles; their means are 4, 2 or 8/5. For example the primitive
cycle (211,323,491,743,1121) has word (1,1,1,1,4). Thus the largest mean
strictly below 2 is exactly 8/5. The evidence recomputes every trajectory;
no height-cutoff success or assumption about arbitrary divergent starts is
used in either certification.

In both worlds, every arrangement of t copies of a maximizing below-two
source and B>=1 exponent-2 seeds has mean strictly between that maximum
and 2. None is integral, for every t and B. These primitive controls are
stronger than the finite permutation checks.

## Exact logical scope

A **complete supplier argument** whose hypotheses and inference transport to
one of these false mirror suppliers is refuted there. An intermediate
identity shared with a mirror is not thereby refuted: additional unit-lattice,
sign or multiplier hypotheses may enter later. In offset worlds, raw integer
states and normalized states n_i/q must not be conflated; raw seed support
and normalized pair support must also be distinguished. L7896's scaled
support counterexample remains necessary.

Likewise a local-zero experiment does not refute every local-prime
method. It refutes uniform zero avoidance at the tested individual primes.
For example word (1,2,2,2,2,1) has C=1805 and D=295: C is zero modulo 5
but not modulo 59. This says nothing by itself about simultaneous vanishing
at every prime power in D. No full-conductor avoidance theorem follows from
frequencies close to 1/p.



## Verification

The shared entry point follows all 14 positive odd starts below 29 at offset 5
and all 207 below 415 at offset 13, retaining exact literal cycles. It checks
the three negative-map minima and two multiplier-five minima, all threshold
inequalities by integer arithmetic, and the three small primitive seeded-word
domains. Failure to resolve a required trajectory raises an error. No empirical
claim about unbounded divergent orbits is used. These author checks are not
independent verification.
