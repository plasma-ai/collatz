---
name: theory/g2_divergence/b1/L192_bs4_excursion_profile/_proof
title: Proof of L192 (extremal regime-I excursion profile)
desc: |
  Proof of L192 (extremal regime-I excursion profile): a two-line
  extraction from L189's corridor part (2) -- the demand inequality
  is that theorem's conclusion verbatim, and the multiplicative
  cadence is the elementary scaling of the curve p^(5/6).
tags: []
sources: []
created: 2026-07-23T21:41:19Z
updated: 2026-07-23T21:41:19Z
---

# Proof of L192 (extremal regime-I excursion profile)

***

Conventions as in the
[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_index|claim
statement]]: Syracuse blocks, R_j = 3^j/2^{e_j} = 6^{D_j}, prefix
index p.

Let x_0 have a divergent positive Syracuse orbit and fix p >= 1. By
[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189]]
part (2) -- the quantitative corridor, whose proof runs the linear
floor of the one-sided band against the sublinear packing cap --

    max_{j<p} R_j  >  p^{5/6} / ((4947/1000) x_0),

which is the demand inequality verbatim; the display form follows by
taking log_6 (displays only -- the defining comparison is L189(2)'s
integer certificate form). For the cadence: for lambda > 1 the
demand at lambda p is (lambda p)^{5/6}/((4947/1000) x_0) =
lambda^{5/6} times the demand at p, an exact scaling identity of the
curve -- so the demanded running max multiplies by lambda^{5/6}
across any window [p, lambda p], and record excursions recur at
multiplicative cadence forever. QED

Nothing else is claimed: the scope clause (necessary-only,
sign-blind shape) is a property of what the statement does NOT say,
recorded in the claim's standing prose and honesty section.
