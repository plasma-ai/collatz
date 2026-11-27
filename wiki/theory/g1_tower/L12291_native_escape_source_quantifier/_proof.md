---
name: theory/g1_tower/L12291_native_escape_source_quantifier/_proof
title: "A native nonroot cannot be transferred to a different source: proof"
desc: "The actual source C=28 gives a norm-three native image that vanishes at 28 but escapes 2 below the source-28 capture threshold."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# A native nonroot cannot be transferred to a different source: proof

***

This proves [[theory/g1_tower/L12291_native_escape_source_quantifier/_index|L12291]] at author standing.

Put \(\rho=2/3\). The positive orbit of 27 reaches the cycle \(1,2\).
After odd index 42 its literal even-letter coefficients satisfy
\(c_\ell=2c_{\ell-1}\). Thus
\[
G=(1-2z)F\in\mathbb Z[z],\qquad \deg G=42.
\]
The coefficients through index 119 and all five coefficient polynomials
are retained in `evidence/assets/source_quantifier.json` under the
[[theory/g1_tower/L12295_filtered_native_image_witness/evidence/_index|shared evidence owner]].
The checker obtains these coefficients again from the actual positive orbit,
checks the whole contact, and verifies the precise profile minimum 96;
unexamined indices are at least 120 and cannot decrease that minimum.

The polynomial \(P=(1-2z)Y-G\) vanishes identically after substituting
\(Y=F\), has the native caps at \(n=43\), and has coefficient price three.
The two-adic source identity gives \(F(\rho)=-28\). Since
\(1-2\rho=-1/3\), it follows that \(G(\rho)=28/3\), and hence
\[
3^{42}P(\rho,-X)=3^{41}(X-28).
\]
This image is zero at 28 and nonzero at 2. Exact rational arithmetic on
the retained coefficients gives
\[
3\cdot3^{42}\left(28^4+
 \max\{1,\sum_{\ell<43}c_\ell\rho^\ell\}^4\right)<2^{96}.
\]
This is a strict rational inequality, not a rounded logarithmic test.

The valid transfer keeps the pair \((F,C)\) fixed. If an integral
contact has \(J(C)\ne0\) and price at most \(p\), then
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|L12288]] gives
\[
M_C(n)\ge \frac{2^{\mu_n}}{3^{n-1}p}.
\]
Changing \(C\) changes the nonroot assertion. The counterexample leaves
the actual-H1 selected-class problem open; its orbit is a cycle-bound
positive control, not a divergent H1 source.
