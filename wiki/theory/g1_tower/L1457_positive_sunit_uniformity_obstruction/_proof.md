---
name: theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_proof
desc: |
  Proof of L1457: Positive {2,3}-integer sums with o(N) terms can total 2^N. Thus a general
  linear term-count error in the fixed-term inequality is impossible.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:10:00Z
---

# theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_proof

***

Call 2^a 3^b with nonnegative integers a,b a {2,3}-integer. The fractional
parts of b log2 3 are dense modulo 1 because log2 3 is irrational. One
elementary justification is the pigeonhole argument for irrational rotations:
among arbitrarily many multiples two fractional parts approach each other,
giving an arbitrarily small nonzero rotation; its successive multiples form
an arbitrarily fine mesh on the circle. Positive multiples have the same
closure, since the identity is approached by positive multiples. A finite
initial set of multiples consequently has circular gaps as small as desired.
Irrationality follows from unique factorization: 3^b=2^a has no solution
with b positive.

Fix delta in (0,1). Choose a finite set of exponents b whose fractional
parts have circular gaps at most -log2(1-delta). For every sufficiently
large real x, choose b so that the fractional part of log2 x-b log2 3
lies in [0,-log2(1-delta)]. With a=floor(log2 x-b log2 3), the finite
choice of b and sufficiently large x ensure a>=0. Then

```
(1-delta)x <= 2^a 3^b <= x.                          (1)
```

At each greedy step above this fixed threshold, the remainder is therefore
at most delta times the old remainder. Below the threshold only a bounded
number of further terms is needed, since 1 is available. The number of
terms representing an integer x is at most

```
log(x)/log(1/delta)+O_delta(1).
```

Divide by log x, take the limit superior as x tends to infinity, and then
let delta tend to zero. The ratio tends to zero. In particular the number
k_N of greedy summands for 2^N-1 is o(N).

Add the term 1. All coordinates are positive, so every nonempty subsum is
nonzero. Each has outside-{2,3} factor 1, at least one is odd, their sum
has valuation N, and their maximum is at most 2^N. Substituting in the
proposed inequality forces c(k_N,epsilon)>=(1-epsilon)N. Since k_N=o(N),
no uniform linear bound in k is possible for any fixed epsilon in (0,1).

## Actual-chain scope

The reset chain has additional identities. For a stretch with length G_l,
o_l odd letters, and endpoint depths d_l,d_(l+1),

```
K_l-D_l=d_(l+1)-d_l+z_l,  z_l=G_l-o_l>=1.
```

Its toll A_l is determined by that same word. On the g=1 face these read
D_l=d_l, K_l=d_(l+1)+1, A_l=1, hence D_(l+1)=K_l-1. The constructed
smooth sums need not have distinct increasing 2-valuations of their carry
coordinates, descending 3-exponents, or this shared clock. The finite
examples indeed have repeated valuations. They refute general positive
S-unit uniformity, not the extra actual-orbit assertion.

There is a separate small obstruction to restricting all ladder relations
to coefficients in {0,1,-1}: the actual two-reset row of the 1-cycle is
(9,3,4), whose sum is 16 and whose first coordinate is three times its
second. It has no nonzero relation with all coefficients in {0,1,-1}.
This is not a classification of the exceptional subspaces in a theorem.
An asymptotic classification after finite exceptions would need another
argument. Repeating the 1-cycle k times also gives K=2k, all tolls 1 and
both endpoint banks 1; the actual-chain budget needs at least
2(1-epsilon)k error. This is compatible with linear growth, while excluding
an error independent of k.

The proof is a statement about positive sums. It makes no infinite-orbit
assertion for 3x+1, 3x-1 or 5x+1. Those maps' cyclic controls remain
compatible with the scope just described.
