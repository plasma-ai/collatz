---
name: theory/g2_divergence/L4001_distinct_depth_primitive_supply
title: Primitive supply for four distinct linear depths
desc: |
  Arbitrary orderings of four distinct linear depths admit nonzero primitive all-odd supply at their common seed.
tags: []
sources: []
id: L4001
statement: |
  Let D_j=j+8. At each stage arbitrarily permute D_j,D_j+1,D_j+2,D_j+3,
  encode each depth d by 1^d0, append (110)^(D_j+1), then e_j zeros,
  where e_j=floor((6D_j+9)log2(3))-(7D_j+13)-2.
  Every resulting formal tape is DIV* and H2 and has an irrational two-adic
  seed. Its complete-prefix primitive all-odd forms at the stage starts
  are nonzero and have precision minus log2 height tending to infinity,
  with lower bound (log2(3)-26/17)j+8-log2(7)-400/17.
status: proved
tier: 0
lean: Collatz.L4001.claim
depends_on: [L1019]
created: 2026-10-26T07:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Primitive supply for four distinct linear depths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4001_distinct_depth_primitive_supply/_proof|_proof]]: Complete author-recorded proof of L4001, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L4001.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof imports the Lean modules of L1019. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0). L528
remains open.

The order may vary at every stage. These are formal tapes with a common seed per tape; no positive integer realizes them.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019]] supplies exact valuation for the all-odd continuation at the same seed.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
