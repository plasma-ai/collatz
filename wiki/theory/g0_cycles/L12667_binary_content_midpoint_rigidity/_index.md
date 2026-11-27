---
name: theory/g0_cycles/L12667_binary_content_midpoint_rigidity
desc: "Binary words with the same length and total have no nontrivial affine-content midpoint."
tags: []
sources: []
id: L12667
statement: |
  Let v,w,z be words in {1,2} of the same length n and exponent
  total a. Define rho(v)=sum_i 3^(n-1-i)2^(sum_{h<i}v_h).
  If rho(v)+rho(w)=2 rho(z), then v=w=z.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12667_binary_content_midpoint_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12667_binary_content_midpoint_rigidity/_proof|_proof]]: Binary words with the same length and total have no nontrivial affine-content midpoint. Argument and exact scope.

***

Author-recorded, tier 0. The proof is a backward induction modulo
three. No positivity, ordinary admission or logarithm estimate is used.

The [_proof.md](_proof.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The statement is complete. Four-way averages escape this obstruction;
[[theory/g0_cycles/L12668_equal_cell_content_compression/_index|the block
compression consumer]] requires a separate supplier.
