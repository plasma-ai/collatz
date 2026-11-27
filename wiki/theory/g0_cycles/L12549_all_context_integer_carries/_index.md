---
name: theory/g0_cycles/L12549_all_context_integer_carries
desc: "All context counts can be paid simultaneously before a nonzero integer carry is selected."
tags: []
sources: []
id: L12549
statement: |
  Assume the published Rhin bound |u0+u1 log(2)+u2 log(3)| >= H^(-13.3)
  for integer coefficients with H=max(|u1|,|u2|)>=2. Every primitive
  nontrivial positive ordinary odd cycle of length K admits a nonzero
  vector epsilon in {-1,0,1}^K with sum epsilon_i*x_i=0, zero signed
  counts in every first-exponent class, and signed count of absolute
  value less than 2*3^t in every cyclic length-t exponent context for
  2<=t<=K. Refining this relation by its actual contexts gives a first
  zero parent at depth at most K-1 with a nonzero child-value vector W,
  zero signed count, sum_a 2^a W_a=0, and a nonzero integer binary carry.
  More generally the same conclusion holds for every primitive positive
  integer 3x+c cycle, gcd(c,6)=1, satisfying
  (sum_i x_i+1)*product_a(n_a+1)*2^(K/12)<2^K.
  No size, literal return, basin membership or useful cycle descent of
  the nonzero carry is asserted.
status: proved
tier: 0
depends_on: [L12550]
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12549_all_context_integer_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12549_all_context_integer_carries/_proof|_proof]]: Complete author argument and qualifications for L12549.

***

**Standing.** Author-recorded, tier 0. The retained argument and exact computations have not received independent review.

The [_proof.md](_proof.md) gives the complete argument at the stated scope.

**Dependency roles.** [[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550 excludes the finite period range below 8192]]. The [[../library/rhin_1987_pade_effective_measures/proposition|published Rhin Proposition, display (7), p.160]] supplies the large-period height bound. Its source record is claims checked, proof not verified; the published input is explicitly assumed here, not reconstructed or promoted.

The [[research/g0_cycles/source_context_carries/_index|context-carry sketch]] explains the use of this auxiliary result and the remaining ordinary selection gap.

**How to verify.** Read the proof and run the full exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/evidence/main.py
```

## Roadmap

This result supplies its stated auxiliary conclusion. Useful ordinary carry selection and L526 remain open.
