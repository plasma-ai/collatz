---
name: theory/g0_cycles/L2992_native_saturation_affine_selector
desc: "Native saturation gives an exact complete decision for a second independent strict affine form in a declared homogeneous image."
tags: []
sources: []
id: L2992
statement: >-
  Let mu be an odd prime and L a rank-two lattice of integer endpoint vectors of declared affine forms integral on C=r+QZ. Let I=[l,H] have rational endpoints l<H, and let F in L be a nonzero form whose supremum of |F| on I is strictly less than the 2,mu part of its complete class gcd. Define Lnat={v in Z^2: 2^a*mu^b*v belongs to L for some a,b>=0}. Its index is [Z^2:L] divided by the 2,mu part of that index. An independent native-strict form G in L exists exactly when Lnat contains an independent vector whose absolute values at both endpoints of I are less than one. Native kernel saturation with tracked rational coefficients constructs integral lifts, and Gauss reduction followed by exact open intervals on at most the second-coordinate lines -1,0,1 decides this condition without a coefficient cutoff. Two such forms exclude any ordinary root in C intersect I. This is a homogeneous image theorem, not a fixed-odd-part coset theorem or a uniform source selector.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T07:23:48Z
---

# theory/g0_cycles/L2992_native_saturation_affine_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2992_native_saturation_affine_selector/_proof|_proof]]: Native saturation gives an exact complete decision for a second independent strict affine form in a declared homogeneous image.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the statement at its explicit scope. The positive unit-cycle target remains open.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/_index|The evidence owner declares the exact inputs, domains, dependencies and limitations]].
All necessary witnesses are retained; cached output is not evidence.

## Roadmap

The stated implication has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/_index|The selection sketch identifies the remaining uniform source supplier]];
finite successful images and conditional class exclusions do not provide it.
