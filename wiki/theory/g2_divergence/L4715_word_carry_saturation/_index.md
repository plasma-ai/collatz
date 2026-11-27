---
name: theory/g2_divergence/L4715_word_carry_saturation
title: Word-dependent inverse carry banks have finite saturation certificates
desc: A finite relative-carry closure certifies saturation over every future block suffix, while a persistent state disproves a source-independent horizon at cap seven.
tags: []
sources: []
id: L4715
statement: >-
  Let F have blocks 2=110 and 3=1110 for the shortcut 3x+1 map.
  Compare alternate and original inverse paths of the same odd count by
  z=2^s y+K, restricting every intermediate excess to 0<=s<=S.
  The set U_S reachable from (0,0) by complete reverse F blocks is finite.
  For a forward block word w let T_w apply its reverse blocks and put
  B_w=T_w({(0,0)}). Then B_w is contained in B_wv, which is contained in
  T_w(U_S), for every suffix v. Thus B_w=T_w(U_S) certifies saturation
  over every future suffix. There is no word-length horizon depending
  only on S=7 that guarantees this equality: for every k>=5, B_(3^k)
  omits (7,219), while B_(3^k2322) contains it.
status: proved
tier: 0
depends_on: [L4714]
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:50:44Z
---

# Word-dependent inverse carry banks have finite saturation certificates

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument with finite exhaustive
certificates, tier 0. No independent examination is claimed.

## Finite closure and saturation

An original inverse exponent a and alternate exponent e update the pair by

$$s'=s+e-a,\qquad K'=(2^eK+2^{s'}-1)/3.$$

An allowed transition requires integral K' and the stated intermediate
cap. The [[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|nonnegative-excess theorem]]
supplies s>=0 for every actual alternate path, nonnegative K, and the
whole-block cost-tie conclusion s=0 implies K=0. For positive s at a
whole-block start, parity makes K positive odd.

At whole blocks the bound K<5*2^s holds. For depth d in {2,3}, put
C_d=3^d-2^d and let E be the alternate exponent total and D its
positive inverse offset. The complete-block update is

$$K'=(2^E K+2^{s'}C_d-D)/3^d,\qquad s'=s+E-d-1.$$

If K<5*2^s, then

$$K'<2^{s'}\frac{5\,2^{d+1}+C_d}{3^d}\le 5\,2^{s'}.$$

This proves finiteness of the endpoint states at fixed S. Every state
has finitely many next transitions, since e<=S-s+a. Closing the initial
state under the two block transitions therefore computes all of U_S.

The original reverse path leaves (0,0) fixed, so every B_v contains
that state. Also B_v is contained in U_S. Set images preserve inclusion,
and T_wv=T_w composed with T_v. Consequently
B_w is contained in B_wv=T_w(B_v), which is contained in T_w(U_S).
Equality of the two bounds proves the saturation assertion.

## No universal horizon at cap seven

The complete finite check gives B_(33333) of size 25, invariant under
one further reverse block 3, and missing (7,219). This state is fixed
under reverse block 3 by alternate exponents (1,2,1); its intermediate
states are (6,167) and (7,265), within cap 7. It is reachable in B_2322
by exponents (6,2,4,1,2,1,1,2,1). Thus every B_(3^k), k>=5, misses
the state, whereas every B_(3^k2322) contains it. This proves the
claimed failure for arbitrarily long words, not merely through a
finite search cutoff.

One fixed positive source cannot realize arbitrarily many initial
blocks 3. Iterating (27x+19)/16 gives

$$11x_k+19=27^k(11n+19)/16^k,$$

so 16^k divides the positive integer 11n+19. The formal-word
obstruction therefore does not refute a source-dependent horizon.

## Evidence and controls

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact evidence entry point]]
recomputes the entire closure and finite set equalities, not just their
counts. It also verifies saturation at cap 8 after seven blocks for
sources 16324603,1644539,188629308582567, with respectively 61,61,52
states, and the fully priced descent witnesses on the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance|construction page]].

For multiplier a and offset b the recurrence becomes
K'=(2^eK+b(2^s'-1))/a. The evidence replays actual histories for
(a,b)=(3,1),(3,-1),(5,1). The positive K estimate above is asserted
only for 3x+1. The signed cycle 5,7,10 survives. Finite saturation
asserts neither positive integer realization nor divergence exclusion.

## Roadmap

The stated finite construction and counterexample are complete at author
standing. A useful bank must also accept a ternary-valid extra tail
giving a predecessor below the original source. The
[[theory/g2_divergence/L4716_source_height_acceptance/_index|finite source-height acceptance test]]
handles bounded nonunit tail count; its infinite supplier remains open.
