---
name: theory/models_computation/annular_gluing/L5726_exit_height_descent/_refutation
title: "Ordinary height descent at the first horizon exit \u2014 refutation"
desc: "Refuted even with a failed first rank comparison and no certificate from the closed original prefix: an exact literal exit can be larger than its source."
tags: []
sources: []
created: 2026-10-27T13:01:28Z
updated: 2026-10-27T13:01:28Z
---

# Ordinary height descent at the first horizon exit — refutation

For the exact literal source \(m=51173735510107\), direct integer
valuation stepping and complete-window rank comparisons give
\[
H(m)=728,\quad j_0=459,\quad T=j_1=464,\quad
A_{460}=729,\quad n_{460}=54194779318049>m.
\]
The first strict rank drop is \(t=6\); hence \(R(Sm)\ge R(m)\).
This refutes the stated implication.

The stronger restriction to an uncertified closed original prefix
does not remove the example. The
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721 envelope]]
has no certificate at the last in-horizon prefix \(j_0\), and no
terminal state occurs there. Its monotonicity then excludes all
earlier prefix certificates. Its first certificate occurs at observed
prefix 464, cumulative valuation 738, for candidate time 13.

The source, exit and first new support have rank bit lengths
1897, 595 and 585. The first new support is
\(s=463,\ n_s=45726845049605<m\).
These facts are computed afresh by the retained evidence; the larger
ordinary exit is not a rank obstruction and is not a P16 failure.

For comparison, even without the nonimmediate hypothesis, the deep
sources 3743559068799 and 104899295810901231 have larger exits
5075494268753 and 953027540997950603. Both already drop in rank at
time 1. The nonimmediate witness defeats the conditional height repair.

**Verification.** The evidence enumerates every required actual
valuation and every complete original allowed rank comparison with
integer powers, then checks the absence of the earlier envelope.
The source integer itself is the entire required witness. No
discovery trajectory or approximate logarithm is needed. This is
author-recorded computational evidence, with no independent review.
