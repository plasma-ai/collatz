---
name: theory/g1_tower/L10749_common_terminal_tail_price
desc: "A common terminal head factors the complete pencil into repeated truncation factors and one affine remainder of fixed binary precision, defeating the fixed-start family."
tags: []
sources: []
id: L10749
statement: |
  Use the source and pencil of L10748, with all J_k equal to J>a+2N-2.
  Put b_k=10binom(k,2)+38k+E_k, Z_J=27X+35+c h_J,
  C=(1/(h_J-h_(a+i+j)))_(i,j<N), and eta=1^T C^(-1)1.
  Then D=det(C) Z_J^(N-1)(Z_J-c eta). If L_J and R_(N,a,J) are
  the positive-leading primitive integer forms of the two affine factors,
  the complete primitive P is L_J^(N-1)R_(N,a,J), both factors have
  positive coefficients, and v2(R_(N,a,J)(xi))=11+b_a.
  With beta_J=8binom(J,2)+22J+E_(J-1), one has L_J=3^beta_J Z_J,
  v2(L_J(xi))=11+b_J and ||L_J||_1=3^beta_J(62+c h_J),
  where 62<62+c h_J<100. Its gain lambda_J=11+b_J-log2||L_J||_1
  tends quadratically to negative infinity, uniformly in binary defects.
  For N>=2 the degree-paid gain of P is at most
  ((N-1)/N)lambda_J+(11+b_a)/N. At fixed a this tends to negative
  infinity as J grows, uniformly over all allowed N>=2. For N=1 the
  source precision is bounded by 11+b_a. This conclusion concerns a
  fixed starting index and common terminal only.
status: proved
tier: 0
depends_on: ["L10748"]
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:28:52Z
---

# theory/g1_tower/L10749_common_terminal_tail_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10749_common_terminal_tail_price/_proof|_proof]]: Complete author argument with exact source, content, parameter and scope conditions.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Dependency roles.** [[theory/g1_tower/L10748_finite_tail_positive_guard/_index|L10748 supplies the full finite-tail construction and positive definiteness used in the common-terminal factorization]].

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|original-source construction sketch]]
uses the result at exactly its stated scope. It does not close the
cofinal source/content/height estimate or the arbitrary-H1 selector.

**Integrality and controls.** The integer-polynomial consumer requires one
fixed positive ordinary source. Finite realizers and 2-adic words do not
supply that hypothesis. These algebraic constructions provide no cofinal
supplier for signed or quinary controls. The source-seven affine zero is
not discarded.

**How to verify.** Read the proof and the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/_index|exact evidence scope and finite certificate reduction]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/main.py
```

The general analytic and algebraic statements rely on the written proof;
the explicitly bounded-order claims use the complete exact certificate
reduction. Exploratory positive lifts are not an all-parameter optimum.

## Roadmap

The stated proposition is closed at author standing. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|cofinal original-height estimate and actual-H1 construction]] remain open.

The positivity premise is [[../library/craven_csordas_1998_strict_total_positivity/theorem_2_2|the published adjacent-entry criterion]], at its retained claims-checked reading scope. Its complete proof is not reconstructed here.
