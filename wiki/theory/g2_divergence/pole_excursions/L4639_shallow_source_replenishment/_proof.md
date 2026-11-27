---
name: theory/g2_divergence/pole_excursions/L4639_shallow_source_replenishment/_proof
title: "Bounded full input depth permits unbounded original common-word growth: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Bounded full input depth permits unbounded original common-word growth: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/notation|the original acquisition, exact words and all-parameter completion proof]].

For every r>=1 consider original input word

    B U^r 11111,

with the same original guard and formula m=A(T^36(n)). The original exponent construction specializes to terminal representative
341, with no general terminal-bank premise needed: 341 goes to 512 and
then to one, and D(341)=3.

Explicitly, for length L, weight O and carry C of the whole word, choose
arbitrarily large M with

    341*2^(L+M)=C mod3^O,       M=0 mod51.

The construction works because the required terminal residues are always
341 modulo103 and modulo9; the first exponent is 0 modulo6, compatible
with the order 51 modulo103. Then

    n=(341*2^(L+M)-C)/3^O

is a positive ordinary source with n=6 mod103 and the literal word.
For M>=14 its terminal full envelope is zero. Exact backwards finite-word
envelopes consequently give

    D_n(36)=12,       D_n(36+11r)=15.

The terminal five input ones agree with the pole -17 for four bits and
disagree on the fifth. Hence the input value at time36 has
v2(x+17)=11r+4. Its companion satisfies
m+17=(9/206)(x+17), so v2(m+17)=11r+3. Both have the first11r literal
bits of the -17 cycle. The paired word U^r/U^r is therefore literal.
The identity T_U(x)+17=mu*(x+17) also shows that A commutes with this
whole word. The corresponding affine state is
J=2, c=3143/9 throughout its phase boundaries. Every displayed original
input multiplier is at least one, and

    log2 P_n(36+11r)-log2 P_n(36)=r*log2(mu),

which is unbounded. The J penalty cancels. The owned evidence verifies full
original exponent congruences and complete finite-word envelopes for
r=1,2,4,8,16,32,64. The universal argument is the displayed construction.

The original price can be kept under the same strict 1/10 cap. At a common
U phase, K_m<gamma*K_n. Through a displayed paid word of length L,
K_n<=n+1+L. The exponent is chosen larger than 3L+30, giving n>2^L,
so gamma*(n+1+L)<(n+1)/10 for these L>=36. This also proves 0<m<n.

This refutes a uniform upper charge for all replenishing intervals based
only on bounded full input depth, bounded J, and original payment. It does
not itself refute a theorem specifically about complete returns between
J<=0 boundaries: these intervals have J=2. Nor does it furnish infinitely
many replenishments on one fixed original. A common U^r segment consumes
11r binary digits of x+17; the output requires v2(x+17)>=11r+1. That
valuation is finite at each fixed positive ordinary entry. A boundary
argument could still exploit a theorem limiting how that precision is
replenished at successive actual entries. No such theorem is established.

The unchanged U identity has nonzero signed and quinary residuals; a cousin has its own shadows, so this is a counterexample to the specified charge inference rather than a general cousin exclusion.
