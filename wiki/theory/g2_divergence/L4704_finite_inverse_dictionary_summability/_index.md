---
name: theory/g2_divergence/L4704_finite_inverse_dictionary_summability
title: Summability from a subcritical finite inverse dictionary
desc: A finite dictionary with total inverse odd weight below one gives a sublinear count of distinct positive integer endpoints and summable reciprocal states.
tags: []
sources: []
id: L4704
statement: >-
  Let a be 3 or 5 and let x_0,x_1,... be pairwise distinct positive
  integer states of the shortcut map x/2 on even inputs and (a*x+1)/2
  on odd inputs. Suppose its complete parity tape is a concatenation
  of blocks from a nonempty finite dictionary D of nonempty binary words.
  Write m=|D| and sigma=sum_{w in D} a^(-o(w)), where o(w) counts
  the odd bits, and suppose sigma<1. If N(X) counts the block endpoints
  at most X, then N(X)<=k+X*sigma^k+m^k for every integer k>=1 and
  real X>=1. For m>=2, N(X)=O_D(X^delta+log X), with
  delta=log(m)/log(m/sigma)<1; for m=1, N(X)=O_D(log X).
  Consequently sum_t 1/x_t is finite, and the normalized additive
  forcing S_L=B_L/a^(o_L), defined by
  2^L*x_L=a^(o_L)*x_0+B_L, has a finite real limit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T15:31:26Z
---

# Summability from a subcritical finite inverse dictionary

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_proof|_proof]]: Exact inverse congruences give a sublinear endpoint count; bounded block lengths transfer reciprocal summability to every state.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) counts ordinary integers in inverse residue classes,
pays the finite number of phase errors, and sums dyadic shells.

**Scope.** The distinct-state hypothesis and the finite dictionary are
essential to this argument. There is no reduction of arbitrary bounded-depth
present-dominated returns to such a dictionary. The same conclusion for
the five-map does not exclude its possible divergent orbits. Signed cycles
do not satisfy distinctness.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_words|return-word route uses this result to settle the convergence input on specified grammars]]
and explains why an infinite dictionary needs a new phase estimate.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|shared exact evidence checks the inverse classes for five finite dictionaries]]
through five blocks. These finite tests do not prove the infinite assertion;
the displayed counting argument does.

## Roadmap

The stated conditional theorem is established at author standing.
Extending the endpoint bound to the infinite expanding-return dictionary
requires control of its finite-height residue errors.
