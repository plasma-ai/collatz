---
name: theory/g2_divergence/L4721_positive_potential_minimum
title: Positive divergent components have attained potential minima
desc: Proper limiting potential gives an attained positive minimum and a ternary run-trimming restriction on its initial prefix.
tags: []
sources: []
id: L4721
statement: >-
  For the shortcut 3x+1 map, put P_t=3^o_t/2^t and
   Lambda(n)=lim_t T^t(n)/P_t on positive divergent integer orbits.
   Every nonempty common-tail component of such sources, and the class
   of all such sources satisfying H2 if nonempty, has an attained
   positive minimum of Lambda. If n minimizes Lambda in its component,
   then P_t(n)>1 and T^t(n)>n for every t>0. Every ancestor word of
   T^t(n), with forward multiplier Q, has Q<=P_t(n). This n is odd,
   is not 2 modulo 3, and its first odd run has length at least two
   and is followed by exactly one even step.
status: proved
tier: 0
depends_on: [L4706]
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T07:18:17Z
---

# Positive divergent components have attained potential minima

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument and exact finite checks,
tier 0. No independent verification or solution of L528 is claimed.

## Proof

[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706]]
supplies finite S_infinity, P_t tending to infinity and
Lambda(n)=n+S_infinity(n)>=n>0. For sources y,z with
T^a(y)=T^b(z), comparison of the common future gives

$$\Lambda(y)P_a(y)=\Lambda(z)P_b(z).$$

Thus all component members have finite potential. Every sublevel set
is finite because its integer members satisfy m<=Lambda(m). Choosing
one member bounds a nonempty finite sublevel set and proves attainment.
The same argument works within the nonempty divergent-H2 class;
finite prefixes preserve divergence and cofinal bounded-depth pd times.

For x_t=T^t(n), transport gives Lambda(x_t)=P_t(n)Lambda(n).
Minimality and positivity imply P_t>=1. Equality is impossible when
t>0 because 3^o_t cannot equal 2^t. Since x_t=P_t(n+S_t) and S_t>=0,
x_t>n. If a positive ancestor y reaches x_t with multiplier Q,
Lambda(y)=Lambda(n)P_t/Q, yielding Q<=P_t. At t=0 the nonempty-word
inequality is strict. An even n violates the first forward inequality;
n=2 modulo 3 has the positive odd predecessor (2n-1)/3 of multiplier
3/2 and violates the ancestor inequality. A first odd run of length
one has prefix price 3/4, also impossible.

Suppose the initial odd run has length d>=2 and at least two following
even steps. Then m=(3n-1)/4 is a positive integer below n, and the actual
words 1^d00 from n and 1^(d-2)01 from m meet. To verify all parities,
write n+1=2^d u with u odd. Then m+1=3*2^(d-2)u. After d-2 odd
steps m reaches 3^(d-1)u-1, an even integer; its half is odd exactly
when 3^d u-1 is divisible by four. The final odd step reaches
(3^d u-1)/4. The shorter path's price divided by the original is 4/3,
contradicting the ancestor inequality. The first zero run therefore
has length exactly one.

## Controls and integrality

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/potential|full construction]] retains the source and explains
why a local trim at a later anchor needs its original ternary guard.
For 3x-1 the same identity uses m=(3n+1)/4, but its positive cycle
5,7,10 has Lambda=0; division by positive Lambda is unavailable.
For multiplier five the two words' price ratio is 4/5, and the simple
source cancellation has an additional term. No quinary exclusion follows.
Attainment uses ordinary positive integers, not a real or 2-adic family.

## Roadmap

The minimum and initial-prefix restrictions are complete. Producing an
improving ancestor at a later actual shallow return remains open.
A minimum over all divergent-H2 sources need not lie in the F language.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/evidence/_index|portable source-phase driver]]
recomputes the declared finite checks and controls. Its owning page gives
the command and exact domains. These checks do not extend the scope of
the proof to an unproved infinite supplier.
