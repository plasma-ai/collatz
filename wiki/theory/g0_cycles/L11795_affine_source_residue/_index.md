---
name: theory/g0_cycles/L11795_affine_source_residue
desc: "L11795: Every solvable affine congruence satisfied by a reduced rational source is its residue class."
id: "L11795"
statement: "Let n,q,A,B,h be integers with q>0, h>0, gcd(n,q)=1 and h dividing A*n+B*q. Put d=gcd(A,h). The integer congruence A*M+B=0 mod h is empty if d does not divide B; otherwise, putting L=h/d, gcd(q,L)=1 and the congruence is equivalent to q*M=n mod L. A finite family satisfying the same source hypothesis is therefore empty or the single source-residue class modulo the least common multiple of its effective moduli. This concerns affine congruences, not inequalities or a uniform supplier of violated constraints."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:33:25Z
---

# theory/g0_cycles/L11795_affine_source_residue

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11795_affine_source_residue/_proof|_proof]]: Every solvable affine congruence satisfied by a reduced rational source is its residue class.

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
