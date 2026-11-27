---
name: theory/models_computation/L11187_quadratic_vertical_line
title: "Excluding a nonzero vertical source pair at small height"
desc: "When U vanishes, the real tail and exact local denominator force V to vanish below an explicit full-source height."
tags: []
sources: []
id: L11187
statement: |
  Use the complete quadratic source and Gamma,U,V,W,nu,D3 of L11178.
  Put q=2^10/3^8, z1=(32/27)(2^38/3^27),
  B_m=32*z1^m*q^binom(m,2)/(1-z1*q^m), and m=J+n.
  For every lambda in Gamma with U=0 and V nonzero,
  2^nu <= 3^(D3-7)(d+1)B_m ||W lambda||_infinity.
  Thus strict reversal of this inequality forces V=0.
  If d=cn+O(1), J=beta*n+O(1), c>1 and beta>=0, its threshold
  has logarithm [8log_2(3)(beta+1/2)+5]n^2+O(n+log(n+1)),
  uniformly in the binary tape. No rationality assumption on the
  dyadic source is required.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:16:57Z
---

# Excluding a nonzero vertical source pair at small height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11187_quadratic_vertical_line/_proof|_proof]]: Dyadic valuation removes the remaining binary denominator after ternary clearing; real smallness then forces zero.

***

**Standing.** Author-recorded, tier 0.

**Consequence.** At c=5/3 and beta=12/5, this threshold is strictly
above the first-minimum height in
[[theory/models_computation/L11179_rectangular_weighted_height/_index|L11179]].
Together with
[[theory/models_computation/L11183_common_root_height_contraction/_index|common-root contraction]],
it follows that every weighted shortest nonzero vector has U nonzero
for all sufficiently large n. This does not bound |U| away from zero
relative to the vector norm, or prove a nonzero value at the source.

The complementary
[[theory/models_computation/L11188_positive_source_real_slab/_index|real-slab bound]]
states precisely the further useful-direction requirement.

**How to verify.** Read the proof and run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part real_separation
```

The finite replay includes both joint-zero vectors and a retained
U=0,V nonzero vector, with exact denominator and height checks.

## Roadmap

The vertical line is excluded below the stated threshold. A uniform
useful value or odd-coset height theorem remains open.
