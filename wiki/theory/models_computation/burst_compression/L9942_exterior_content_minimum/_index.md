---
name: theory/models_computation/burst_compression/L9942_exterior_content_minimum
title: "A cofactor-content bound for the last integral minimum"
desc: "A spanning family of integral cofactor columns bounds the product of smaller minima and gives a fully indexed last-minimum estimate."
tags: []
sources: []
id: L9942
statement: |
  Let B be an integral r by N matrix of rank r>=2, whose rows are a basis of the lattice Lambda in Euclidean R^N. For a set I of r-1 columns let c_I in Z^r be its signed cofactor column and g_I the gcd of its entries. Suppose a family of these columns spans Q^r and every member has g_I>=G>0. If lambda_1,...,lambda_r are the Euclidean successive minima, then product_{i<r}lambda_i>=G and lambda_r<=(2^r/vol(Ball_r))*sqrt(det(B B^t))/G<=r^(r/2)*sqrt(det(B B^t))/G. All contents are computed in the complete integral basis; no image index may be omitted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:06:33Z
---

# A cofactor-content bound for the last integral minimum

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9942_exterior_content_minimum/_proof|_proof]]: Cauchy--Binet detects a nonzero coordinate divisible by a large cofactor content, and Minkowski's second theorem bounds the last minimum.

***

**Statement.** The metadata gives the complete lattice proposition. The
[proof](_proof.md) combines integer exterior coordinates with Minkowski's
second theorem; the integer contents are computed in the full lattice.

**Current verification record.** Author-recorded, tier 0. The proof uses the
classical Minkowski second theorem with its displayed normalization. Finite
application checks are not independent verification.

**Application with full price.** For a deep lattice of L9940, the exact
integer comparison

$$r^r\det(BB^t)\,25\,3^{2e_i}<2^{2V}G^2$$

is sufficient to put $r$ independent integral vectors below the unit-source
paid ceiling. A fixed integer source adds its factor $(|w|+1)^2$ to the
left side. Rank-two evaluation then supplies a nonzero source form among
that family. This is a sufficient condition, not a cofinal supplier theorem.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/limits|retained boundary-family failures]]
give its exact scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|shared evidence]]
recomputes the cofactor family, its contents and the integer comparison.

## Roadmap

The conditional lattice theorem is complete at author standing. A uniform
content lower bound that fits the full arithmetic price is not supplied.
