---
name: theory/g1_tower/L10750_positive_parameter_coefficient_ideal
desc: "The full positive two-geometric pencil has a projective resultant content bound; four exact Thue-Morse orders admit complete content and source-root classifications."
tags: []
sources: []
id: L10750
statement: |
  Use L10746, w_k=q^(-binom(k,2))r^(-E_k), b=32/27 and a>=1.
  Let G_N(X;S,T) be the positive primitive integer polynomial in all
  three variables obtained from det(w_k B_k(X)(S+T b^k))_(k=a+i+j).
  For nonnegative S,T with S+T>0 it has degree N in X and only
  negative real X-roots; all its bivariate parameter/X coefficients
  are positive. Write G_N=sum_j X^j q_j(S,T). For any nonzero
  homogeneous resultant R_jk of q_j,q_k, the full specialization
  content g_N(S,T) divides |R_jk| at every coprime integer pair S,T.
  For a=1, epsilon_k=popcount(k) mod2, and only N=2,4,6,8,
  every prime factor of g_N is 2,3 or 5, and its maximal2-,3-,5-adic
  valuations are respectively5N^2+10N+39,3N^2+26,N.
  More exactly, v5(g_N)=N when 5 divides S+T and is zero otherwise.
  The complete projective content-cell certificates cover all rational
  parameter directions. The endpoint identities are
  G_N(X;1,0)=3^(3N^2)P_native(X) and
  G_N(X;0,1)=2^(5N^2)P_native(X).
  For the full source xi, G_N(xi;S,T) has respectively2,4,6,6 simple
  projective Q_2 roots, with exact valuation on each complementary
  cell. The certified root balls and complementary cells cover both
  projective charts. No rationality assertion about these roots,
  all-order content formula, or cofinal positive-height estimate follows.
status: proved
tier: 0
depends_on: ["L10746"]
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:28:52Z
---

# theory/g1_tower/L10750_positive_parameter_coefficient_ideal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10750_positive_parameter_coefficient_ideal/_proof|_proof]]: Complete author argument with exact source, content, parameter and scope conditions.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Dependency roles.** [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|L10746 supplies the complete source and native positive definite pencil, on its stated published positivity premise]].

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
