---
name: theory/g0_cycles/L2434_exact_defect_peak_packing
desc: "Distinct odd descent endpoints give a height estimate in terms of the exact multiplicative defect, the peak ratio and the number of descents."
tags: []
sources: []
id: L2434
statement: |
  Let a primitive positive ordinary odd Collatz cycle have K odd
  steps, exponent sum A and n descent states x_i=1 modulo four.
  Set v_i=3(x_i+1)/2, V=max v_i, R=V/min v_i,
  p=log_2(3), and d=1-3^K/2^A. Then 0<d<1 and
  V<2(p/2)^p R^p n d^(-p), with 2(p/2)^p<173/125.
  No bound on the exponents, coprimality condition or upper bound
  on the defect is required.
status: proved
tier: 0
depends_on: [L2917, L2915]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:41:50Z
---

# theory/g0_cycles/L2434_exact_defect_peak_packing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2434_exact_defect_peak_packing/_proof|_proof]]: An exact-defect product inequality and packing of distinct odd multiples prove the peak-height estimate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
distinct positive odd integer endpoints. It does not infer integer
packing from rational closed words. The ratio R remains in the bound.

**Dependency roles.**
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|L2917 supplies
the complete physical descent representation]], with every intervening
exponent retained.
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915
supplies the common-height W guards used only in the stated corollary]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py`.
The shared exact replay checks the constants, block identities and
integer endpoint packing; it does not prove an unbounded-cycle exclusion.

## Roadmap

The stated inequality is proved. An ordinary-source restriction on R,
or a consumer that avoids R, remains necessary in the
[[research/g0_cycles/integer_return_cells/_index|complete return-cell argument]].
