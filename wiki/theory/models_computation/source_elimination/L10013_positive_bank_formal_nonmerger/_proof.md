---
name: theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger/_proof
desc: "The terminating source 71 has eventual positive carry but no same-clock formal merger with any positive power donor 3^B-1; a terminal invariant makes the exclusion finite."
tags: []
sources: []
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger/_proof

***

## Terminal invariant

For a positive integer n known to terminate, let t(n),o(n) be its first
arrival clock at 1 and the number of preceding odd steps. Put

    q(n)=2o(n)-t(n),
    Q_s=2A+q(3^A-10), Q_B=2B+q(3^B-1).

For two terminating sources, a same-clock formal merger occurs if and
only if Q_s=Q_B. After arrival at 1, every two steps add one odd letter.
At any later clock with value 1 the quantity 2(A+o)-t equals Q_s,
and similarly for the donor. Equality of Q includes equality of the
arrival-clock parities, so both values are 1 at some common late clock.
It then gives equal exponents; the constants are both 2^t minus that
power of 3. Conversely, a formal merger gives actual equality and
persists under the identical native future, hence equal terminal Q.
A merger into a terminating source forces the donor to terminate;
no conjectured termination of an untested donor is used.

## A finite cutoff for every possible donor

For positive n, an odd step multiplies n by at most 2, and an even
step by 1/2. At the donor's arrival at 1 this gives

    1 <= (3^B-1) 2^(2o_B-t_B),
    2^Q_B >= 4^B/(3^B-1).

The last ratio is nondecreasing for B>=1, and strictly increasing for
B>1: comparison of successive terms reduces to 3^B>=3. For 71,
exact native iteration gives t_s=65, o_s=37 and Q_s=17. Now

    4^41 = 4835703278458516698824704
          > 2^17(3^41-1) = 4780588581148529315282944.

Thus every B>=41 is excluded, whether or not its orbit terminates.
Direct native iteration for B=1,...,40 gives, in order,

    Q_B = 1,1,2,2,16,16,6,6,8,8,23,23,23,23,18,18,33,33,25,25,
          45,45,72,72,67,67,57,57,67,67,67,67,79,79,79,79,79,79,79,79.

All forty terminate and none has Q_B=17. The evidence recomputes
these paths and the cutoff; this is an all-clock exclusion, not a
bounded nonmerger scan.

## Positive carry and actual payment

Starting with c_0=-10, update c to 3c+2^t at an odd step and leave it
unchanged at an even step. The first positive carry occurs at t=62,
where the source value is 8, o=37 and c=420491770248316829. Positivity
then persists. Define the canonical rank of n by removing its powers
of 2 to obtain y, then setting rho(n)=(y+1)(2/3)^v3(y+1).
The source has rho(71)=32, and its canonical head 31 reaches it by
31,47,71. At t=52 the value is 92 and rho(92)=16.

There is also a literal same-clock meeting with the B=1 donor at
t=64, at value 2. Their exponents are 41 and 33, and their constants
are 420491770248316829 and 36887929086852547709. Thus literal equality
after substituting a particular integer power is weaker than formal
equality of the two affine expressions.

The invariant uses the particular 3x+1 terminal cycle 1,2 and its odd
frequency 1/2. It is not a generic termination argument for other odd
maps. Every finite path here belongs to its specified positive integer.
