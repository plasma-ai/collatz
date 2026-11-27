---
name: theory/g0_cycles/L2450_poq_window_literal_descent
desc: "A common affine map gives strict ordinary exit descent when every isolated-one block occurs in a disjoint P O Q window."
tags: []
sources: []
id: L2450
statement: |
  Put O=(1), P=(1,2), Q=(1,2,2). Suppose one primitive positive
  ordinary odd Collatz cycle turn is a cyclic word in O,P,Q,
  contains a Q, and every O is immediately preceded by P and
  followed by Q in that cyclic coding. It has a positive ordinary
  nontrivial target cycle with the same presented length K and
  exponent sum A and exactly #Q fewer presented exits, where an
  exit is an exponent greater than one. The target's primitive
  root therefore has strictly fewer exits than the source. The
  complete substitution is P -> (1,2), Q -> (3,1,1), and
  P O Q -> (1,1,1,2,3,1), with the common map
  H(x)=(37x+65)/24 at every substitution boundary.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:16:34Z
---

# theory/g0_cycles/L2450_poq_window_literal_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2450_poq_window_literal_descent/_proof|_proof]]: Three exact rows, disjoint cyclic parsing, conductor transfer and strict primitive exit descent.

[[theory/g0_cycles/L2450_poq_window_literal_descent/evidence/_index|evidence/]]: Exact row identities, finite cyclic parsing, ordinary inserted vertices and the four signed or multiplier-five controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
the three affine identities, a disjoint partition of the entire cyclic
source, full-conductor integrality and the primitive exit comparison.
The [evidence](evidence/_index.md) checks the identities and actual
ordinary windows; its finite parsing check is supplementary to the
unbounded partition proof.

This construction excludes the stated class from a least-exit
countercycle. It does not exclude a source merely because a smaller
target exists outside this class. It supplies a restricted operation for
the [[research/g0_cycles/integral_return_folding/_index|whole-source
descent sketch]], not complete coverage or a proof of L526.

## Roadmap

The stated substitution and descent have no remaining mathematical
obligation at author standing. Mixed O-entry species and the Q O P Q
branch remain outside this dictionary.
