---
name: theory/g1_tower/L3292_five_phase_aligned_volume/evidence
desc: |
  Rebuilt content divisors, exact aligned LLL transformations and
  derivative-action denominators preserve the finite slow-ramp tests.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3292_five_phase_aligned_volume/evidence

[[theory/g1_tower/L3292_five_phase_aligned_volume/_index|..]]

[[theory/g1_tower/L3292_five_phase_aligned_volume/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3292_five_phase_aligned_volume/evidence/main.py
```

The default reconstructs the six d=1,eta=1 lattices at
(h,n)=(3,6),(4,8),(5,10),(5,15),(5,20),(6,12). Each primitive
polynomial is constructed by the exact recurrence code in L3291's
evidence, imported by a repository-relative path. Every shift's
coefficient content is checked against the combined formal divisors.
Three further cases vary h,d and sign for this divisibility check.
The elementary rational comparison for delta_5 is exact; finite tests
are not substituted for the asymptotic proof.

Both exact-value and certified-lower alignments are reduced with
python-flint. The driver verifies the full integer transformation and
its determinant, evaluates every returned row at the same compatible
bank, and checks the gcd of the two smallest returned rows. It does
not certify global shortestness or a cofinal gcd condition. For h=5,
the rational derivative-action matrix gives the exact closure exponent
and odd denominator, independently of the reduced basis.

The full run is expected to take minutes; quick mode retains (3,6)
and (5,10), all parameter variations, and the n=10 closure
counterexample. No saved coefficients, success banners or private
inputs are used. All obligations use explicit checks that survive
Python optimization. The owning proof and the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|research argument]]
state the all-order standing and exact limitations separately.
