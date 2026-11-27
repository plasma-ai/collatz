---
name: theory/g0_cycles/L2941_binary_donor_block_consumer/_proof
desc: "Positive compositions, exact denominator containment and primitive reduction for binary-source block descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2941_binary_donor_block_consumer/_proof

***

Write b(w)=#{i:w_i>1}. The source has K-b ones and b twos, so
A=K+b. Assigning positive target letters on its b two-positions with
sum 2b gives exactly binom(2b-1,b-1) positive compositions. All other
letters remain one, hence target counts stay K,A.

Let ell count the assigned ones on these b positions. Exactly these
positions cease to contribute to b(f), so b(f)=b-ell. If ell=0,
all b assigned letters are at least two and sum to 2b; all equal two.
Conversely the identity has ell=0. Every downward change is 2 to 1,
so total loss is ell. Equal totals force total gain ell. At most ell
gain positions are possible, giving at most 2ell changed positions.

Composition of the literal rows 3x_i+1=2^w_i x_(i+1) gives the positive
rational start rho_w/Delta. Its reduced denominator is
Delta/gcd(Delta,rho_w). Therefore that denominator divides Delta/G
exactly when G divides rho_w. The rotated numerator identity

    2^w_i rho_(i+1)=3rho_i+Delta

propagates divisibility by G at every phase, because G is odd. For an
ordinary source G=Delta, the target quotients are positive odd integers:
Delta and every rotated numerator are odd. Thus each prescribed
valuation is exact. This is where a single ordinary source, rather
than a rational denominator class, supplies ordinary closure.

A nonconstant binary source has A<2K. Consequently an admitted ordinary
target cannot contain one, whose exact accelerated orbit has every
exponent equal to two. If the source is primitive and f is primitive,
the first coordinate A-K is unchanged and b decreases for f different
from e. If f is a p-fold repetition with p>1, its primitive first
coordinate is (A-K)/p<A-K. Either case gives a smaller primitive
lexicographic rank. No claim compares an arbitrary repeated source's
primitive rank directly to its target.

For the donor subfamily put a_i=1 at source-21 positions and zero
elsewhere. On source-two positions set f_i=2+a_i-d_i. The donor
cardinality condition gives sum f=A. A source-21 row stays at least
two; a source-22 row becomes one exactly when selected. If no source-22
row is selected, all sum a donors lie in the sum a source-21 positions,
so d=a. Thus nonidentity and strict block saving agree in this subfamily.

The positive 3x-1 word (1,2) has only its canonical donor; this consumer
does not exclude it. The positive 5x+1 controls are outside the binary
source domain and use a different multiplier. No selection or global
cycle exclusion follows from the counting or denominator calculation.

**Verification record.** Author-recorded complete argument. Executable
evidence checks exact finite source and target words. No independent
whole-statement review or Lean verification is claimed.
