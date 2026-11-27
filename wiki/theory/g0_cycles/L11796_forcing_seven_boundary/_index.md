---
name: theory/g0_cycles/L11796_forcing_seven_boundary
desc: "L11796: The natural shared-value barycentre closes with forcing seven, and its unit repair loses integrality."
id: "L11796"
statement: "For an odd nonempty word of nonnegative paddings a_i, let P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), k=sum(a_i+4), e=sum(a_i+8), D=2^e-3^k>0, and let C be the composite numerator. Lift its fixed point X=C/D by alternating physical blocks 1^a(3,1,2,1) and 1^a(1,2,1,5) over two laps. The actual state B=(4X+1)/3 follows k-1 unit rows and then (3z+7)/16 back to itself, with total exponent e. Replacing this last row by (3z+1)/16 gives a positive unit word w of counts(k,e), numerator C_w=(4C+D)/3-6*2^(e-4). If the source is an ordinary integer cycle, its repaired fixed point has reduced denominator exactly D>1. For any integer 0<=r<k, keep the first r exponents of w and put l=k-r, s=e-S_r, F=C_(w[r:])+6*2^(s-4), L=3^l-2^l and H=3^(l-1)+2^(s-l+1)(3^(l-1)-2^(l-1)). If max(|F-L|,|F-H|)<D, no positive-exponent unit replacement of that tail with the same length and sum has numerator congruent to (4C+D)/3 modulo D."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:33:25Z
---

# theory/g0_cycles/L11796_forcing_seven_boundary

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11796_forcing_seven_boundary/_proof|_proof]]: The natural shared-value barycentre closes with forcing seven, and its unit repair loses integrality.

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
