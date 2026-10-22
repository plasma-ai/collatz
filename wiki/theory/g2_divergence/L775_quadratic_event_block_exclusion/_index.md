---
name: theory/g2_divergence/L775_quadratic_event_block_exclusion
title: Quadratic-event exclusion for varying 222/322 blocks
desc: |
  L775: 222/322 depth substitutions with quadratic event positions
  have irrational 2-adic seeds and no integer realizers. Their
  compositions vary, their mean depth is two, and their equal-factor
  collision excess is finite. Finite depth prefixes preserve these
  conclusions. Author tier 0.
tags: []
sources: []
id: L775
statement: |
  Let m>=1 and a,h>=0 be integers. For k>=1 set
  j_k=h+m k(k-1)/2+a(k-1), and for j>=0 set eta_j=1 exactly
  at the positions j_k, with eta_j=0 elsewhere. Substitute
  0 -> (2,2,2) and 1 -> (3,2,2) to obtain the depth word d,
  with one even shortcut step after each depth block. For the
  shortcut map T(y)=(3y+1)/2 on odd integers and y/2 on even
  integers, let nu be the unique 2-adic seed of
  W_d=1^{d_0}0 1^{d_1}0 ... and put z*=nu+1. Then, with
  x=512/729 and T_q(u)=sum_{ell>=0}q^{ell(ell-1)/2}u^ell
  evaluated in Q_2,
  z*=-4+(4/3)x^h T_{x^m}((2/3)x^{m+a}) is irrational.
  Consequently no integer seed, in particular no positive integer,
  realizes W_d. The word d is not eventually periodic, has mean
  depth two and infinitely many threes, and cannot have a tail
  partitioned into nonempty words of uniformly bounded length all
  containing the same number of threes. Put D_t=sum_{i<t}d_i and
  E_t=sum_{i<t}(d_i+1). Its equal-factor collision excess
  sup{E_{t+M}-D_t log_2(3): 0<=s<t, M>=1,
  d[s:s+M]=d[t:t+M]} is finite.
  Prepending any finite word in {2,3} preserves irrationality of
  the seed, absence of integer realizers, aperiodicity, mean depth
  two, the bounded-regrouping obstruction, and finite collision excess.
status: proved
tier: 0
depends_on: [L774]
created: 2026-10-20T19:40:53Z
updated: 2026-10-20T19:40:53Z
---

# Quadratic-event exclusion for varying 222/322 blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L775_quadratic_event_block_exclusion/_proof|_proof]]: Literal shortcut cylinders give the cumulative-weight seed identity.
Summation by parts reduces quadratic event positions to L774;
increasing event gaps give the placement and finite collision excess.

***

**Standing.** An author-recorded proof by Plasma AI, tier 0. The
literal return-map and cylinder argument is in [_proof.md](_proof.md).
Neither the proof nor its finite evidence has independent review.

**Dependency roles.**
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's
integer weighted forms and exact remainder valuation]] prove the
irrationality of the series value, at author tier 0. The seed identity
is derived here from the shortcut map. It does not rely on the
pair-balanced seed identity, the sum-modulus selection theorem, or
any floor assertion. L683 is not an assumption.

**Significance.** The two substituted words have different total
depths, six and seven, and different slopes. The series weights depend
on the cumulative number of choices of `322`. The resulting depth
class lies outside both phases of pair balance and outside every
bounded-length code whose symbols all have a fixed number of threes.
Its finite collision excess also separates it from the equal-factor
collision criterion.

These are a countable explicit class and its finite-prefix extensions.
The argument proves no assertion about every varying-composition source,
the full steady-drift problem P5, or
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's
bounded-depth horn]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/_index|editable
research sketch]] states the contribution interface and the remaining
generalization.

**How to verify.** Read the proof, then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/_index|literal
cylinder and weighted-relation evidence]]. It checks finite prefixes,
the reduction at exact parameters, all denominator factors, and explicit
wrong-relation controls. Infinite exclusion and finite collision excess
follow from the proof, not from extrapolating those tests.

## Roadmap

There is no open mathematical step in the stated class exclusion at
author standing. A weighted construction for arbitrary event schedules
remains open; this result does not supply a universal selection law.
