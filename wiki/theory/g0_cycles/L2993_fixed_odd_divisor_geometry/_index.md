---
name: theory/g0_cycles/L2993_fixed_odd_divisor_geometry
desc: "Finite complete divisor bounds and an uncapped planar feasibility test for a form and its prescribed shift."
tags: []
sources: []
id: L2993
statement: >-
  Let mu be an odd prime, kappa=(mu-1)/2, and let f,o be integer endpoint vectors on consecutive points of an ordinary root class, with o nonzero and fplus=f/2+kappa*o integral. On a paid t interval [tl,th] of positive width epsilon, if f and o are independent and f,fplus have strict endpoint bounds at positive integer divisors a,b, then a<2*kappa*Z and b<kappa*Z where Z=(abs(O(tl))+abs(O(th)))/epsilon; gcd(a,2b) divides 2*kappa*gcd(o). In the parallel branch every nonzero class-integral form has native-normalized height at least E=max(abs(O(tl)),abs(O(th)))/gcd(o). If E<1, O/gcd(o) is a strict integer-valued quotient and excludes a source on which O is nonzero. For rational paid endpoints and any fixed finite divisor pair, affine-lattice feasibility in the two strict endpoint strips is decidable exactly by rational Gauss reduction and finitely many exact line intervals, without a coefficient radius cutoff. No uniform source-selection conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2993_fixed_odd_divisor_geometry

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_proof|_proof]]: Finite complete divisor bounds and an uncapped planar feasibility test for a form and its prescribed shift.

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
