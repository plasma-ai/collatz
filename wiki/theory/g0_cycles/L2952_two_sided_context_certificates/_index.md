---
name: theory/g0_cycles/L2952_two_sided_context_certificates
desc: >-
  Two-sided primitive cofactors certify nonzero selected minors on explicit finite context and height families.
tags: []
sources: []
id: L2952
statement: >-
  Suppose four rows of one odd ordinary orbit 3x+c=2^a x_next have common past length h and weight F, common future length l and weight E, and unit-offset translations B_i,C_i. Let a_i be the alternating cofactors of [1,B,C] divided by their full nonzero gcd g. For L=sum a_i x_i and J=det[1,x_(i-h),x_i,x_(i+l)], one has L=-3^h 2^E J/(c^2 g) when c is nonzero, v_2(L)>=E+1 and v_3(L)>=h, and abs(L)<=Cplus times the span of its support, where Cplus=sum of positive a_i. For the specified finite contexts of the retained 306-exponent word, the equal-weight rows (25,259,265,271) give a=(-57,20,-8,45), certified v_2(L)>=12 and v_3(L)>=17 and exclude positive ordinary realizations with designated value 1<=m<=3000 at phase 252. The specified unequal-weight rows (252,253,255,259) give a=(-483985422,598815343,-109667682,-5162239), certified v_2(L)>=11 and v_3(L)>=9, L=(2129739m-989020149)/256, and exclude ordinary realizations with integer 1<=m<=5000. Each exclusion uses only the finite window specified in the proof; neither asserts uniform context coverage of closed cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2952_two_sided_context_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2952_two_sided_context_certificates/_proof|_proof]]: Exact two-sided cofactors, finite prefix certificates and affine real bounds.

***

**Standing.** Author-recorded, tier 0. The argument has no independent
verification or formalization. It does not prove or refute L526.

The [[theory/g0_cycles/L2952_two_sided_context_certificates/_proof|proof]] states the definitions,
identities, hypotheses and limitations. The
[[research/g0_cycles/cyclic_lag_minors/_index|cyclic-lag-minor argument]]
explains which part of the whole-target sketch this result supplies.

## How to verify

Read the proof and run the shared
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|exact evidence]], which
reconstructs the literal inputs and tests the named controls:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py
```

The finite checks support the explicit witnesses and test the identities.
The stated general conclusions use the written arguments, not an extrapolation
from a finite census.

## Roadmap

A uniform rule selecting a nonzero certificate with a sufficiently small height
on every hypothetical nontrivial ordinary positive closed source remains open.
