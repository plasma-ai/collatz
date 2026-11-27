---
name: theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction
desc: An actual degree-39 homogeneous kernel misses the odd class; paid degree-four grouped witnesses reach it.
tags: []
sources: []
id: L10569
statement: 'At h=12 and a=3 or 5, the rephased direct-u five-equation coefficient system at degree 39 has 4800 unknowns and 4640 nonzero rows, hence integral kernel rank at least 160. Every integer tuple in that kernel has even outer character from L10567: a retained exact XOR certificate of 119 dyadically normalized rows equals that character. At degree 40 the necessary binary system admits an odd class, which is not an integral-lift assertion. For a=3 the rephased grouped x-model at degree 4 has full integral kernel rank 135 and an explicit odd tuple with coefficient bits 176, original weighted input bits 343, primitive value 2560 and height 2746. A grouped y-model evaluated at 1 has an explicit degree-4 odd tuple with coefficient bits 231, weighted input bits 335, primitive value 2562 and height 2746. These are finite witnesses with margins -186 and -184, not lower bounds or a cofinal supplier.'
status: proved
tier: 0
depends_on:
- L10562
- L10563
- L10567
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T11:25:45Z
---

# theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction/_proof|_proof]]: Exact binary row certificates exclude the odd class in one actual polynomial kernel; retained grouped tuples provide paid finite repairs.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent verification,
strict-keystone ruling, fixed-tape exclusion or whole-pillar conclusion is asserted.

[[theory/g1_tower/L10569_proportional_gap_affine_parity_obstruction/_proof|The proof]] gives the precise construction and limitations.

**Dependency roles.** [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 supplies the grouped source polynomials and their original normalization]]; [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct source deformation and its homogeneous coefficient estimate]]; [[theory/g1_tower/L10567_proportional_gap_odd_value_class/_index|L10567 supplies the exact odd-class value and original-bank consumer]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-descent-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain,
exact arithmetic, retained witnesses and limitations. The uniform arguments
remain author-recorded proofs; finite replay does not promote their standing.

## Roadmap

The stated auxiliary result is complete. The useful cofinal coefficient bound
for the prescribed odd class remains open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/odd_descent|the affine polynomial sketch]].
