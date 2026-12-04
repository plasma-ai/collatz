---
name: theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift
desc: "Degree-five joint interpolation retains the projected source and has a paid original-metric lift at one order."
tags: []
sources: []
id: L10559
statement: "At a=3,h=6, let M_D be the full integral polynomial module of L10554, let N_AC be the actual safe physical (A,C) source, and let J_AC,D be the evaluation image of M_D followed by (A,B0,B1) -> (A,3^-10 B0+2^-10 A-2^-10 B1). The index [N_AC:N_AC intersect J_AC,D] is 2^75 for D=4 and 1 for D=5. At D=5 the primitive evaluation kernel has rank120 and a reconstructed basis with rounding radius less than 2^97. Every descended original pair v in L of L10557 has an integral degree-five representative f with the same pair and ||f||_coeff<=2^807 ||v||_L+2^97. The estimate consumes the finite full-source real inverse of L10554. No cofinal containment, covering or shape conclusion is made."
status: proved
tier: 0
depends_on:
- L10554
- L10555
- L10557
created: 2026-10-29T01:57:53Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift/_proof|_proof]]: Degree-five joint interpolation retains the projected source and has a paid original-metric lift at one order.

***

**Standing.** Author-recorded proof, tier0. Its stated premises remain explicit. No independent verification or target resolution is claimed.

The precise conventions and argument are in the [supporting argument](_proof.md).

## How to verify

Read the argument and its named premises. Reconstruct the finite checks with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-output-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page specifies exact domains and limitations]]. Finite checks do not prove a cofinal estimate.

## Roadmap

The auxiliary statement is proved at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_output|The scalar-output sketch]] keeps the remaining shape, actual phase and source-lift obligations separate. The fixed tape and L527 remain open.
