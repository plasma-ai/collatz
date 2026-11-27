---
name: theory/g0_cycles/L11797_finite_boundary_repair_exclusions
desc: "L11797: Two complete matched sources exclude two-transfer repairs, long terminal repairs and alternative denominator-retaining counts."
id: "L11797"
statement: "For the exact padding words coprime_contents_61 and sparse_certificates_179 in arithmetic_closure/matched_paths/evidence/assets/words.json, use the canonical barycentre unit repair w and C_B of L11796. Their counts are respectively(k,e)=(417,661),(1224,1940). No positive exponent word obtained from w by at most two transfers of one exponent unit between arbitrary positions has numerator C_B modulo D. No replacement of the tail after respectively116 or330 unchanged initial exponents, preserving the tail length and exponent sum, has numerator C_B modulo D; this also holds after every later cut. For each source reduced denominator q, the only pairs with1<=r<2k and r<s<2r satisfying q|(2^s-3^r) are respectively(417,661) and(1224,1940). These are finite statements for these two rational sources and these repair classes, not a conditional integer-source obstruction or a uniform chart theorem."
status: "proved"
tier: 0
depends_on: ["L11796"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:33:25Z
---

# theory/g0_cycles/L11797_finite_boundary_repair_exclusions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11797_finite_boundary_repair_exclusions/_proof|_proof]]: Two complete matched sources exclude two-transfer repairs, long terminal repairs and alternative denominator-retaining counts.

***

The [proof](_proof.md) gives the exact construction and its limits.
The [[theory/g0_cycles/_index|cycle chapter]] places this result among
conditional methods for excluding positive integer cycles.
The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/_index|matched-source repair argument]] explains which
supplier remains open and how the finite calibrations constrain this method.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

## How to verify

Read the proof and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence/_index|exact replay]]
for the stated finite applications and controls. The replay does not establish
an infinite supplier or a proof of L526.

## Roadmap

This statement is complete at author standing. A uniform strict certificate
or smaller literal integer component on the remaining actual sources is open.
