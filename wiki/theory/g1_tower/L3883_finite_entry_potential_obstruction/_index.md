---
name: theory/g1_tower/L3883_finite_entry_potential_obstruction
desc: Optimal single-entry and two-entry arithmetic potentials have unbounded Bellman defect at their stated fixed separations.
tags: []
sources: []
id: L3883
statement: |
  Fix epsilon=1/100 and integer h>=1. On positive integers prime to six,
  give every edge 2^K n=3^D m+C, D,K>=h, C positive prime to six,
  weight w=(1-epsilon)K-log2 C-epsilon log2(n/m). Let I_r(n) be the
  supremum of total weight over all legal paths of exactly r edges from
  1 to n. For r=1 at every h>=1, and for r=2 at every h>=3, I_r(n)
  is finite for each n and bounded above uniformly in n, but
  sup_edges [w(m,n)+I_r(m)-I_r(n)]=+infinity.
  Consequently no constant A makes K_r-I_r a Bellman potential, for
  any uniform upper bound K_r for I_r. The proof uses Evertse's published
  fixed-dimensional Corollary 1 for S={2,3}. It makes no assertion about
  entry paths of unbounded length or the uniform cycle-mean conjecture.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:34:48Z
---

# theory/g1_tower/L3883_finite_entry_potential_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3883_finite_entry_potential_obstruction/_proof|_proof]]: Fixed-dimensional arithmetic and exact vanishing-block analysis force unbounded defects for optimal one- and two-entry potentials.

***

**Standing.** Author-recorded, tier 0, on the explicit published
arithmetic premise in the [proof](_proof.md). No independent whole-statement
review, formal verification or strictly weaker keystone standing is asserted.

**Conventions.** The supremum ranges over all exponents, all positive
tolls prime to six, and all intermediate integer banks. It is not a
finite search optimum. Logarithms are base two.

**Consequence.** The result decides two natural repairs of the
[[research/spine_potential/g1_tower_kill_l527/separated_potentials/_index|separated carry potential construction]]. It leaves a
potential depending on unbounded arithmetic history and a direct cycle-mean
bound open. The generalized families are not claimed H1 orbits.

**How to verify.** Read the complete [proof](_proof.md), including its
primitive tuples, all vanishing-block cases and prefix integrality. From
the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/_index|finite checks]] exercise the exact algebra
and degeneracies; the all-exponent claim rests on the written proof.

## Roadmap

The stated obstruction is proved at author standing. A uniform all-history
potential or direct bound on the cycle means remains open in the
[[research/spine_potential/g1_tower_kill_l527/separated_potentials/_index|whole carry construction]].
