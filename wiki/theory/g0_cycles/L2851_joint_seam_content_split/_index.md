---
name: theory/g0_cycles/L2851_joint_seam_content_split
desc: "The gcds of the periodic sum and antiperiodic difference split the forcing between the two conductors, up to explicit height contents."
tags: []
sources: []
id: L2851
statement: |
  Let d be a positive odd integer and let positive odd integers x_i and
  positive exponents e_i, indexed modulo 2t, form a 3x+d cycle of primitive
  odd-map period 2t, with sum e_i=2a and gcd(x_0,d)=1. Put T=2^a, A=3^t,
  D=T-A, M=T+A, h_i=sum_{j=0}^{t-1}e_{i+j}-a, ell_i=max(-h_i,0),
  r_i=max(h_i,0), U_i=2^ell_i x_i-2^r_i x_{i+t}, and
  S_i=2^ell_i x_i+2^r_i x_{i+t}. Define
  g_minus=gcd_i |U_i|, g_plus=gcd_i S_i,
  B_minus=gcd_i |2^ell_i-2^r_i|, B_plus=gcd_i(2^ell_i+2^r_i),
  d_D=gcd(d,D), and d_M=gcd(d,M). Then D>0, all U_i are nonzero,
  B_minus>0, and g_minus,g_plus are positive odd coprime integers.
  Moreover d=d_D*d_M, g_minus=d_D*k_minus and g_plus=d_M*k_plus
  for positive integers k_minus dividing B_minus and k_plus dividing B_plus.
  In particular, B_minus=B_plus=1 implies g_minus=d_D and g_plus=d_M;
  at d=1 these two contents are both one under that height-content condition.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:15:00Z
updated: 2026-10-27T20:20:44Z
---

# theory/g0_cycles/L2851_joint_seam_content_split

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2851_joint_seam_content_split/_proof|_proof]]: Ordinary affine recurrences bound the two contents; coprimality separates the forcing factors between them.

***

The [proof](_proof.md) derives the result from the two normalized ordinary
recurrences and full conductor divisibility. Here gcds include every cyclic
cut, and zero terms in the definition of $B_-$ are permitted. Primitivity
ensures at least one term is nonzero.

The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/seam_characters|seam-character analysis uses this joint content split]]
to retain integer arithmetic lost by telescoping seam ratios. The result is
a necessary source constraint. It neither constructs a legal half word nor
proves the restricted ordinary unit-source supplier. The extra condition
$B_-=B_+=1$ is not asserted for every source in that supplier's class.

**Standing.** Author-recorded proof, tier 0. No independent examination or
cycle-exclusion consequence is claimed.

The finite controls run from the repository root with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence/main.py
```

The [evidence specification](../../../research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/evidence/_index.md)
states the complete tested cells, fixture inputs and limitations. The
universal statement rests on the mathematical proof, not the finite checks.

## Roadmap

The stated content split is complete. Using it in a source-dependent
legal-word construction or count identity remains open in the linked research.
