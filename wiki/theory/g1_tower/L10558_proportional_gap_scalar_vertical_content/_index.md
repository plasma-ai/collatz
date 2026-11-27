---
name: theory/g1_tower/L10558_proportional_gap_scalar_vertical_content
desc: "Paid cyclic jets and scalar determinant content bound the full vertical ideal at every prime."
tags: []
sources: []
id: L10558
statement: "For the actual safe scalar image H_h of L10557 write its HNF as Z(g_h,b_h)+Z(0,s_h), with positive g_h,s_h. Put alpha=log2(a), nu=111761/9000 and a in {3,5}. Under the fixed-base power-gcd theorem with its stated Subspace-Theorem premise, including the additional fixed pair (a^10,2), (nu+5 alpha/144)h^2-o(h^2)<=log2(s_h)<=(nu+5 alpha/36)h^2+o(h^2). Also v_a(s_h)=0. In the original quotient metric, -(2947/720)alpha h^2-o(h^2)<=log2 covol(H_h)<=-(359/90)alpha h^2+o(h^2). The proof supplies paid cyclic-jet congruences for every actual source and an all-prime upper bound on its scalar vertical ideal. No cofinal shape estimate is asserted."
status: proved
tier: 0
depends_on:
- L10557
- L3699
- L10546
- L10542
- L3680
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T01:57:53Z
---

# theory/g1_tower/L10558_proportional_gap_scalar_vertical_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_proof|_proof]]: Paid cyclic jets and scalar determinant content bound the full vertical ideal at every prime.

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
