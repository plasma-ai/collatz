---
name: theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment/_refutation
desc: |
  Exact author argument with its native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment/_refutation

***

Use precisely the original-source definitions on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]],
with ell=4,m=8 and D_h=(6/5)W_0 rho^(2h). The census enumerates all
2^27 odd originals of height 28. The four native core guards admit
10281171: 3353206 with k=t and 6927965 with k=t-1. Their actual
first words occupy 3828442 cells, 1137854 with positive payoff.

A cellwise constant majorant must be at least its actual maximum.
Thus C_max=sum N_s max_s F is its least possible initial source cost.
Integer comparisons select each cell maximum; no sampled multiplicity
or independent continuation law is used.

Square roots have outward rational bounds on the 2^-64 mesh. The sum
of the cell maxima with their exact source multiplicities has lower bound

    C_max>=559627344037229456645463627/18446744073709551616.

The conditional reference is recomputed from the native first-word
histogram (t,A,H), using its complete binomial and terminal-valuation
sum. Subtracting its rational upper bound gives the exact strict test

    C_max-Lhat>1.0106230731107887 D_28>(101/100)D_28.

In contrast, the actual native radical sum satisfies
Qhat-Lhat<0.000134 D_28. The failed quantity is the maximum majorant,
not the native sum. Both first-word families and the original source
are retained throughout.

The shared entry point compiles and runs the bounded integer census
from scratch, then performs these rational comparisons. A separate
Python implementation at height 22 checks the native population,
partition count, radical sum, reference and maximum cost against the
same census algorithm. Compiler overflow and scope guards are explicit;
the epsilon power-threshold simplification is separately checked for
every exponent used. This is finite author evidence, not independent
verification or an asymptotic computation.

Since 28<71, this counterexample does not refute HIGH or the same
majorant restricted to high heights. The
[[research/moving_height_block_potential/source_carry_phase/carry_moments|moment repair]]
changes the initial cost but still needs native signed transport.

**Verification record.** Complete finite author refutation, with the
mathematical reduction and fresh replay preserved; no independent tier.
