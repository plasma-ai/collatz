---
name: theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier
title: "Cofinal paid integral ghost selection"
desc: "The open supplier asks for cofinally paid integral polynomial rows with independent evaluations along one fixed infinite binary word."
tags: []
sources: []
id: L9965
statement: |
  For every fixed infinite binary word, are there unbounded orders n and n+1 integral polynomial rows in the kernel T_(i,k)=Y^(binom(i-k,2)+C_(8n+i-k)-C_(8n)), whose values at 8/9 are independent and whose complete direct homogenized prices satisfy V-log2(5 max||r||3^E) tending to positive infinity, where E=68n^2+46n, V=120n^2+75n+7 and r=9^(deg R)R(8/9)? Every order must use the same infinite word and original prefix.
status: open
depends_on: []
created: 2026-10-28T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Cofinal paid integral ghost selection

[[theory/models_computation/burst_compression/_index|..]]

***

[[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|Constant and edge windows]] supply restricted classes. [[theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery/_index|Point recovery]] settles only the degree-preserving algebraic part; [[theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_index|finite saturated-body repairs]] retain the actual height issue.

A sufficient split is a cofinal largest polynomial-kernel degree K<c n^2 with c<(120-68log2(3))/log2(9)=3.855785214..., together with evaluation-independent integral rows whose coordinate coefficient-sum logarithms are o(n^2). Neither split input is proved for all words. The joint price is weaker than this split and may be attacked directly. L9944 gives a conditional function-field product-height mechanism, not the required point-independent individual heights.

The full-span consumer would exclude increasing binary-ramp sources. Arbitrary-no33 coverage, actual-H2 coverage, and same-positive-source nonvanishing for L9949, L9960 and L9961 remain separate. No equivalence to L528 or recognized-open-problem implication of this supplier is known.

## Roadmap

- [ ] Prove existence of cofinally paid integral polynomial rows with independent evaluations along an arbitrary fixed infinite binary word (either directly via the joint price or via the stated degree and coefficient-sum split), or exhibit a counterexample.
- [ ] Separately address arbitrary-no33 coverage, actual-H2 coverage, and same-positive-source nonvanishing for L9949, L9960, and L9961.
