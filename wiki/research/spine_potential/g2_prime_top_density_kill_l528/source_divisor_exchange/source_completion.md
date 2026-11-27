---
name: research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/source_completion
title: "Positive-address selection and exact tails"
desc: "Simultaneous real and two-adic completions, periodic-form divisibility, and the unproved source-sensitive selection needed to close the H2 argument."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Positive-address selection and exact tails

***

For a binary word omega, let s_t count its ones before t and put

    S_R=sum_{odd i} 2^i/3^(s_i+1) in R, when finite,
    S_2=sum_{odd i} 2^i/3^(s_i+1) in Z_2.

The second sum always converges. Its2-adic address is n=-S_2: at every finite
length L, the realized residue is

    r_L=-C_L (3^s_L)^(-1) mod2^L, 0<=r_L<2^L.

The triangular parity recurrence gives a bijection between words of length L
and residues modulo2^L, so the full word determines its2-adic original
injectively. A positive ordinary original is exactly eventual stabilization
r_L=n>0. This information is not erased by writing formulas in omega.

## The exact open selection statement

**SG:** If S_R is finite and the full future run envelope is bounded along
a cofinal subsequence, then S_2 is not a negative ordinary integer.
Here run length at a position is the number of consecutive ones starting
there, and the full envelope is the maximum of three times that run length
minus twice the forward offset. SG is open.

If S_2=-n with n>0, every prefix is the actual prefix of n. There must be
infinitely many odd positions: otherwise S_R and S_2 would be the same
nonnegative rational. Finiteness of S_R makes1/P_i tend to zero at odd
positions. Between two odd positions P decreases until the next odd
position, so P_t tends to infinity at all positions. Therefore

    X_t=P_t(n+c_t)->infinity.

On an actual positive integer orbit, the envelope condition is equivalent
to full H2. Here is the short argument, also recorded in
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's author-recorded envelope criterion]].
Positive-three growth makes every D_t finite and attained, since the term
at offset j is at most3 log2(X_t+1)+j log2(27/32). A maximizing future
position is pd, so pd times are cofinal. The recurrence
D_t=max(3d_t,D_(t+1)-2) gives D_(t+1)=D_t+2 away from pd times. At a pd
time of positive depth d_t, the next depth is d_t-1, so D_(t+1)>=D_t-3.
If every sufficiently late pd depth exceeds(M+3)/3, these observations
give D_t>M eventually. Thus failure of H2 forces D_t to infinity; the
reverse implication follows from D_t=3d_t at shallow pd times.
Conversely,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's
reciprocal bound supplies finite S_R from a divergent positive orbit]], as
derived in the main sketch. Thus SG is equivalent to L528 under that
author-recorded input; it is not a weaker K claim. Choosing the least
counterexample adds X_t>n for every t>0 but has not yielded SG.

The formal word(110)^infinity has real and2-adic sums5, full envelope at most6,
and address-5. It excludes a supplier from formal H2 and expansion alone.
It does not satisfy positivity. The actual finite source in the experiments
has r_L stabilizing at its86-bit original and later descends at149.
For any actual prefix, completing its tail with110 forever gives the
positive rational real sum(C_L+5*2^L)/3^s_L and the corresponding negative
address; this does not change the address of the original complete orbit.

## Repeated-word approximation

Let a word W have length ell, a odd letters and affine constant C, with
3^a>2^ell. If k consecutive copies occur from an actual X_tau, then

    F=(3^a-2^ell)X_tau+C>0, 2^(k ell) divides F.

The repeated affine formula proves the divisibility, since3^a-2^ell is
odd and3^(ka) is invertible modulo2^(k ell). Positivity uses X_tau>0 and
C>=0. Therefore k ell<=log2 F. Pulling this linear form through the entire
actual prefix to n, and dividing its full gcd, is necessary before a height
claim about the original. The evidence checks those complete pullbacks.

What is missing is an H2/positive-address theorem supplying repetitions or
other approximations with useful height excess on the same source. Bounded
odd runs alone do not force periodicity: choose blocks110 and1110 according
to the Thue--Morse word. The zero positions recover the block sequence, so
the resulting word is aperiodic, has run lengths at most3 and full envelope
at most9, and expands by at least9/8 per block. Its real sum is finite.
No positive ordinary address is asserted. This control leaves SG open.

## Exact real-tail identity

When the real sum is finite, define

    R_t=P_t(S_R-c_t)>0, P_t kappa=X_t+R_t, kappa=n+S_R.

The associated fractional-part identity is a restatement of the same orbit
identity, not a new estimate. For finite terminal T the exact quantity is

    R_t^(T)=P_t(c_T-c_t),
    R_t-R_t^(T)=(P_t/P_T)R_T.

The terminal term cannot be dropped. On the experimental source, using T=149
gives R_140^(149)=112/9 and R_148^(149)=0 because the last step is even.
These are finite truncations, not values of an infinite tail for a divergent
source. H2 alone does not bound R_0: the formal word0^L(110)^infinity has
R_0=5*2^L and full envelope at most6, with negative address. A useful
fractional-part or simultaneous-approximation method must first produce a
source-sensitive H2 estimate for the same kappa and the terminal correction.
That input is unknown here.

All these controls preserve the distinctions between an actual positive
integer, a formal2-adic word, and a family of varying positive originals.
[[theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_index|L12990 supplies a separate full positive-H2 convergent family]]
showing that long finite-prefix minimumhood is not global leastness.
