---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/scaling_reduction
title: Non-enumerative bridge price for the 46-dimensional certificate
desc: |
  The scaling reduction: what the current certificate imports (the
  census) and the named lemma that would remove it.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Non-enumerative bridge price for the 46-dimensional certificate

***

Keep only one source-specific unknown:

`M_1 = sum_{i=1}^{46} (N(a_i)+N(-a_i))`,

where `N(r)` is the overlap between the source residues and the target window
translated by `r`.  Use the configuration count `|S| <= 32,444` as a crude
bound for every vector of norm at least two.  With the fully rational Gaussian
majorant `x=1/160000`, exact summation then reduces `Q<1` to

`M_1 <= 159,160`.

Consequently it is enough to prove the much more local statement

`N(+/- a_i) <= 1,730` for each of the 92 signed coordinate shifts.

The executed exemplar has total `M_1=12`, but that value used the enumerated
source set.  The reduction does not.  It prices the next bridge precisely:
derive the coarse bound 1,730 directly from the carry IFS / admissible-triple
recursion.  The trivial bound gives `M_1 <= 2,984,848`, so only a factor
18.754 improvement is required; no control of norm-two phases is needed.
