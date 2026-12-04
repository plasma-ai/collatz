---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/arithmetic_limits
title: "Full-divisor arithmetic and exact limits of its obstructions"
desc: "Legal word collisions, structurally paid factors, composite-modulus failures and all-r controls separate genuine exclusions from unsupported transmission claims."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Full-divisor arithmetic and exact limits of its obstructions

***

## Fixed signatures and legal collisions

For a source word PR, if P and U have the same length and odd count,
then J=d(S_P-S_U) and Delta=D_w. At unit offset the whole arithmetic
condition is S_P=S_U modulo D_w. Exchanging one adjacent 10 and 01
changes S by a unit +/-3^j 2^t modulo D_w. It cannot preserve integrality
when D_w>1. This excludes a single exchange, not an arbitrary long edit.

Two separated exchanges need a relation between powers of two and three
and positions with the required odd ranks in one legal word. These are
distinct constraints. For the native 3x-1 cycle through 17,
(p,k,D)=(11,7,-139). In the box |x|<11, |y|<7, the only nonzero signed
relations 2^x=sign*3^y modulo 139 are (-2,5,-1) and (2,-5,-1).
Their opposite time/count increments do not locate two ordered swaps.
The complete 330-word signature check has just one integral necklace,
00011110111, with minimum 17 and maximum 136.

The 5x+1 signature (p,k,D)=(7,3,3) has integral necklaces with
(minimum,maximum)=(13,208) and (17,108). Smaller minimum need not mean
smaller complete maximum. These controls refute a sign-insensitive modular
collision supplier. They do not refute an unknown positive unit supplier
using the entire source and all phase caps.

The unrestricted window bound binomial(L,k)<=2^(0.951L) is false:
binomial(100,50)>2^96. A density condition on a complete source cannot be
silently imposed on every replacement window.

## New target factors are not automatically forbidden

For j>=1, word repetition gives

    D_(V^j)=D_V H_j, S_(V^j)=S_V H_j,
    H_j=sum_(i=0)^(j-1) Q_V^i A_V^(j-1-i).

The factor H_j may contain primes absent from D_V. It is paid structurally,
but preserves the fixed point and maximum. More generally an exact identity
S_W/D_W=S_V/D_V gives the same rational fixed point, with odd denominator
and a unique native 2-adic parity itinerary. Both words repeat that same
primitive itinerary; no height descent results. This does not classify
factor identities with a changed fixed point.

A strict native descent can introduce a genuinely new target cofactor.
At d=25 take

    source 95,155,245,380,190, word 11100, D_source=5;
    target 17,38,19,41,74,37,68,34, word 10110100,
    D_target=175, S_target=119.

The target factor 7 is coprime to dD_source=125 and divides S_target.
Retain R=0 from m=190 to n=95 and set U=1011010. Then
Delta=175, J=13650, h=78, Z=17, interval=(-95,95), and 74<380.
The source and target conductors are 5 and 25. This is not a unit transfer
or proof that the source forces this target. It refutes only an absolute
prime-support exclusion. Actual payment of every target factor is required.

Mixing complete source rotations also cannot lower the maximum, by
[[theory/models_computation/L9608_rotation_block_height/_index|L9608]].
The exact first test has ten equal-height and 140 increased-height words
among all pairs and triples of rotations of 11100 at d=5. Proper arcs
escape that obstruction's hypotheses.

## Composite order is not cyclotomic vanishing

Set D=1805=2^11-3^5 and gamma=452. Exact modular arithmetic gives

    gamma^5=2, gamma^11=3 modulo D,
    ord_D(gamma)=684, Phi_684(gamma)=1521 modulo D.

Thus exact multiplicative order over a composite modulus does not imply
vanishing of the corresponding cyclotomic polynomial. A source-height
congruence, even when correct, cannot supply that extra premise. No general
S-unit or transcendence exclusion is used here without a retained derivation.

## Controls with their infinite range

For a terminal word H fixing 1, insertion integrality requires
D_r|D(X-1), where D_r=q_H^r Q-a_H^r A. The exact first absolute
divisor/numerator comparisons are

| Source | Terminal word H | First absolute divisor | Absolute numerator |
|---|---|---:|---:|
| rational unit 19/5 | 10 | 47 | 14 |
| rational unit 5/7 | 10 | 37 | 2 |
| native 3x-1 through 5 | 1 | 11 | 4 |
| native 3x-1 through 17 | 1 | 2465 | 2224 |
| native 5x+1 through 13 | 11000 | 971 | 36 |
| native 5x+1 through 17 | 11000 | 971 | 48 |

For contracting rows Q>A and q_H>a_H,
D_(r+1)=q_H D_r+(q_H-a_H)a_H^r A>D_r. For the expanding negative-offset
rows A>Q and a_H>q_H,
|D_(r+1)|=a_H|D_r|+(a_H-q_H)q_H^r Q>|D_r|. The multiplier is coprime
to every divisor. These prove exclusion for all r>=1. Terminal unit
insertion produces only terminal words.

At offset 235 the source 893,1457,2303,3572,1786 has
D(X-235)=3290. Its first four divisors are 47,269,1319,6005, with
remainders 0,62,652,3290. Strict growth makes r=1,2,3 the complete range
and r=1 its only success. The target is
445,785,1295,2060,1030,515,890, of maximum 2060<3572.

All calculations are reconstructed by the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/_index|retained evidence]].
Neither offset division nor a proper conductor replaces literal unit
D_w|S_w. The full-divisor joint selection implication remains unknown.
