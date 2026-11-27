---
name: theory/g0_cycles/L2134_cofactor_size_half_target_supplier
desc: "Ordinary sums, source values above nine and all but one prime of the difference conductor do not supply an integral half target."
tags: []
sources: []
id: L2134
statement: |
  Let w be a primitive positive exponent word of length 2t and total 2a,
  with 3^t<2^a<4^t. Put D=2^a-3^t and M=2^a+3^t. For a word z,
  define rho(z)=sum_(j<len(z))3^(len(z)-1-j)*2^sum_(i<j)z_i.
  Let x_i be the
  positive rational literal 3x+1 cycle specified by w. Put
  h_i=sum_(j<t)w_(i+j)-a, H_i=|h_i|,
  S_i=2^max(-h_i,0)*x_i+2^max(h_i,0)*x_(i+t), cyclically.
  Suppose H is nonconstant, every x_i>9 and every S_i is an
  ordinary integer. Suppose there is a prime p with 1<p<M,
  p dividing M and D*(M/p) dividing rho(w).
  Then some positive exponent word v of length t and total a has
  D dividing rho(v), hence specifies a positive ordinary literal half cycle.
status: refuted
tier: 0
depends_on: [L2100]
created: 2026-10-27T04:08:23Z
updated: 2026-10-27T04:08:23Z
---

# theory/g0_cycles/L2134_cofactor_size_half_target_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2134_cofactor_size_half_target_supplier/_refutation|_refutation]]: A denominator-24917 source has ordinary sum and minimum above nine, while all 5005 half words fail integrality.

***

The [refutation](_refutation.md) gives a primitive twenty-letter
word with minimum 240235/24917>9 and ordinary S. Its difference
conductor is 124585=5*24917, and the cofactor 5 divides its full
source numerator. Every positive ten-letter word of total sixteen
fails the target congruence. Ordinary U is absent from the
hypotheses and fails in this witness.

**Dependency role.**
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]]
supplies the coupled S,U encoding used to state the relaxation.
The refutation recomputes both coordinates from the same rational
word and excludes the entire half cell, not merely strip targets.

**Standing.** Author-recorded computational refutation, tier 0.
Neither this statement nor its counterexample has received an
independent mathematical review. The original selector from one
ordinary unit source remains open.

From the repository root, run the exact checks with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

The [evidence owner](../../../research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/_index.md)
states the finite coverage and dependencies.

## Roadmap

The stated relaxation is refuted. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer|full-conductor analysis]]
retains the stronger open implication using ordinary S and U from
the same unit source, and the precise limits of three repairs.
