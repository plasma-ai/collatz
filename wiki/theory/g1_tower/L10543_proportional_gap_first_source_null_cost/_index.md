---
name: theory/g1_tower/L10543_proportional_gap_first_source_null_cost
desc: "An A-null integral input with nonzero source costs more than the useful scale."
tags: []
sources: []
id: L10543
statement: "For a=3 or5 and the safely scaled macroscopic sources, integral inputs and weights of L3693 and L3695, m=floor(18h/5), D=floor(h/6), if sum y_delta A_delta=0 but sum y_delta(A_delta,B0_delta,B1_delta) is nonzero, then log2 ||Wy||_infinity >= (373/180)log2(a) h^2-O(h+log h), uniformly for h>=12. The proof gives exact dyadic least values and a uniform bound at all twenty ordinary embeddings for both remainders. It needs no power-gcd theorem and does not refute Q55."
status: proved
tier: 0
depends_on:
- L3693
- L3695
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:15:48Z
---

# theory/g1_tower/L10543_proportional_gap_first_source_null_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_proof|_proof]]: Two-adic remainder divisibility and all twenty ordinary embeddings bound an A-null input.

***

**Standing.** Author-recorded proof, tier0. No independent examination,
Lean verification, whole-tape proof or strict keystone ruling is claimed.

The [proof](_proof.md) gives the complete argument and its scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact safe source scales, local values and ordinary heights]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the actual quotient, descent equations and original weighted metric]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the finite domains, exact arithmetic, subdomain selectors and limitations]].
The all-order conclusions follow from the proof, not from finite tables.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform arithmetic gluing estimate and Q55 as open links]].
The same original positive integer must realize every prefix of the fixed
tape before the conditional integer consumer applies. No other X_c word,
K_c or L527 obligation is discharged here.
