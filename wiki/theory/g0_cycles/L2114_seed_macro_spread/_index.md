---
name: theory/g0_cycles/L2114_seed_macro_spread
desc: "L2114: sparse past contexts force relative spread greater than 1+N^9 in every primitive ordinary two-return cycle, conditional on the qualified logarithm estimate."
tags: []
sources: []
id: L2114
statement: |
  Put K=111031013 and define A_W(W)=(3^12 W+K)/2^17 and
  B_W(W)=3^10 W/2^16. Suppose a primitive mixed cyclic word of N
  letters A_W,B_W closes on positive ordinary integers at every boundary.
  Then max(W_i)/min(W_i)>1+N^9, conditional on the published-source-
  qualified effective logarithm estimate of L328. The same conclusion
  holds for a positive ordinary integer fixed point of a primitive mixed
  word in A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536, with Y in place of W.
  The W conclusion applies to every positive ordinary cyclic solution of
  2^(17+16 l_i) V_(i+1)=3^(12+10 l_(i-1)) V_i+K,
  with nonnegative integer l_i, after expanding its A_W B_W^(l_i) blocks
  and reducing the macro word to its primitive period N. No upper bound
  on the number of A occurrences or on the B-run lengths is assumed.
status: proved
tier: 0
depends_on: [L328, L2112]
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2114_seed_macro_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2114_seed_macro_spread/_proof|_proof]]: Sparse block counting, ordinary context divisibility, and a polynomial minimum bound force large relative spread.

[[theory/g0_cycles/L2114_seed_macro_spread/evidence/_index|evidence/]]: Exact spread constants, ordinary context divisibility, and a compressed balanced rational control for L2114.

***

The [proof](_proof.md) combines ordinary spacing for equal past blocks
with the sparsity of A letters. It excludes every primitive ordinary
closure whose relative spread is at most 1+N^9, at any period. It does
not exclude the larger-spread remainder or construct a literal half target.

**Dependency roles.**
[[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|L2112 supplies the exact Farey certificate for the minimum-induced count bound]];
the proof verifies that its argument also applies to the ordinary W system.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective logarithm estimate used to bound the minimum from above]].
Its underlying Rhin proposition is consumed as published, at claims-checked,
proof-unverified source standing. The conclusion is conditional on that input.

The [context and reduction analysis](../../../research/g0_cycles/coupled_height_excursions/context_spacing.md)
locates this consumer inside the unbounded-count problem and supplies a
balanced rational control with a large minimum and small relative spread.
The generic two-sided spacing arguments and their rational counterexamples
in L1109-L1110 are comparisons: the present argument additionally uses
the two specified macro maps and their low A frequency.

**Standing.** Author-recorded proof, tier 0, with the stated external
premise. No independent review or Lean verification is asserted.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2114_seed_macro_spread/evidence/main.py
```

The exact checks cover the constants, ordinary versus rational context
spacing, and the compressed balanced control. They do not enumerate
hypothetical integer cycles or verify Rhin's theorem.

## Roadmap

The stated spread bound is proved conditionally. Large-spread ordinary
closures and coverage of arbitrary source seed intervals remain open.
