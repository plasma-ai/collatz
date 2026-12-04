---
name: theory/g2_divergence/L11337_literal_ray_incidence
title: Exact weighted incidence test for a literal original ray
desc: "Normalized determinant signatures detect every representation of a target ray in a declared positive partial-clearing pair bank."
tags: []
sources: []
id: L11337
statement: |
  Fix one positive integer source n and actual positive partial clearings
  at the same positive conductor q, with endpoints i<j and odd counts s_i<s_j.
  Write F_i=(3^s_i,C_i), F_j=(3^s_j,C_j) and retain the full weights
  W_i=2^(i+k_i)*p_i, W_j=2^(j+k_j)*p_j as in L11328.
  For a primitive target r=(A,B), A>0 and A*n+B nonzero, their literal
  normalized pair equals r if and only if det(F_i,r)/W_i=det(F_j,r)/W_j.
  The common value is nonzero. Hashing these exact signatures together
  with q and retaining the earliest endpoint detects every admissible
  representation in any finite declared endpoint and donor domain.
status: proved
tier: 0
depends_on: [L11328]
created: 2026-10-29T11:58:38Z
updated: 2026-12-04T02:12:50Z
---

# Exact weighted incidence test for a literal original ray

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11337_literal_ray_incidence/_proof|_proof]]: Normalized determinant signatures detect every representation of a target ray in a declared positive partial-clearing pair bank.

***

The exact statement is the proposition in the frontmatter. The
[_proof.md](_proof.md) gives its author argument and limitations.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-pillar result is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/_index|smooth-value and literal-provenance construction]]
explains its use in the still-open paid-schedule supplier and gives the
portable finite replay, including native-five and signed-three controls.

## Roadmap

The stated elementary proposition is closed at author scope. Its use does
not supply a uniform source budget, new independent literal directions,
or a proof of L528. Those obligations remain with the linked construction.
