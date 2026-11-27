---
name: theory/g1_tower/L3161_contiguous_grouping_obstruction
desc: |
  The minimum primitive outside-prime cost over all contiguous
  correction groupings on h=3 exceeds the dyadic clock asymptotically.
tags: []
sources: []
id: L3161
statement: |
  For q>=2, put d_i=i+1, D_i=3 sum_(j=1..i)d_j,
  K_i=3 sum_(j=1..i)(d_j+1), D=D_q, K=K_q,
  h_d=3^d-2^(d+1), and Delta=lcm(h_2,...,h_(q+1)).
  Define integral affine polynomials in Y by
  X_0=Delta*3^D*(Y+9),
  X_i=-Delta*2^(K_i+d_i+1)*3^(D-D_i+d_i)/(h_(d_i)h_(d_i+1))
  for 1<=i<q, and X_q=-Delta*2^K*3^(q+1)/h_(q+1).
  For a partition P of the ordered list X_1,...,X_q into nonempty
  contiguous intervals, keep X_0 as a separate coordinate and replace
  each interval by its sum. Divide all resulting affine polynomials by
  their positive integer coefficient gcd; evaluate at one fixed positive
  integer Y; divide the resulting integer coordinates by their positive
  common gcd. Let W(q,P,Y) be the product of out(z)=|z|/(2^v2(z)3^v3(z))
  over these final coordinates. Then for every fixed positive integer Y,
  lim_(q->infinity) q^(-2) min_P log2 W(q,P,Y)=(3/2)log2(3).
  Hence uniformly over these partitions W(q,P,Y)>2^K for all sufficiently
  large q, where K=3q(q+5)/2. If Y realized all the corresponding h=3
  one-even-gap prefixes, their available dyadic precision is at most K,
  so the outside-product term alone makes the fixed-term S-unit
  inequality noncontradictory on every such partition eventually.
  This says nothing about arbitrary signed coordinate transformations or
  partitions that merge X_0 with following coordinates.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T05:32:07Z
updated: 2026-10-26T05:37:46Z
---

# theory/g1_tower/L3161_contiguous_grouping_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/_proof|_proof]]: Exact boundary-pole cancellation, a uniform primitive-cost lower bound,
and the price and arithmetic limitation of moving the first group.

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/evidence/_index|evidence/]]: Exact boundary-pole cancellation and primitive normalization over
contiguous partitions, with restart and finite-gain controls.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
uses elementary integer arithmetic and an lcm bound for positive-density
sets of boundary denominators. No independent review or formalization is
recorded. The [exact evidence](evidence/_index.md) checks the identities,
primitive normalization, and moving-start controls, not the infinite limit.

**Scope.** The minimum is over every contiguous partition at that q, with
no fixed bound on its number of groups. The integer Y stays fixed as q
grows. The theorem does not assume an infinite integer realizer in order
to define or bound W. Its conditional arithmetic interpretation does not
exclude the h=3 tape: it shows why this family of bounds cannot do so.

The proof also gives the exact boundary denominator after grouping, the
moving-prefix restart identity, and finite-realizer flexibility of an
outside common divisor. A moving first group is outside the theorem,
and needs an estimate on the actual restarted bank across prefixes.

**Relation to the target.** [[theory/g1_tower/L3160_repeated_reset_compression/_index|L3160 supplies the repeated-block bound whose growing-group repair is tested here]].
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression|research sketch retains arbitrary H1 tapes and the one-integer supplier]]
as open. The signed finite-realizer flexibility has the same mathematical
purpose as [[theory/g1_tower/L1463_actual_grouping_gain/_index|L1463's separation of available and actual primitive gain]];
its signed boundary version is derived directly here.

## Roadmap

The stated grouping obstruction is closed at author standing. It does not
block signed transformations, splitting coordinates, or moving-start
arithmetic estimates outside its hypotheses.
