---
name: theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character
title: "The first-tail character is an explicit bottom coefficient"
desc: "A three-case bottom coefficient gives a sufficient original-tail certificate, is formally primitive, and has an all-degree integral cofactor lift."
tags: []
sources: []
id: L12728
statement: |
  For n>=2 and every binary word in the literal lower-profile kernel, put J_k=[Y^o_k]R_k, a=epsilon_(7n), b=epsilon_(7n+1), and e_*=Phi(1-n)+a. Define chi(R)=J_(2n) if a=0, chi(R)=-J_(2n-1) if a=b=1, and chi(R)=-J_(2n-2) if (a,b)=(1,0). Every individual summand Y^Phi(n+1-k)R_k has order at least e_*, and Lambda_(n+1)(R)=chi(R)Y^e_* modulo Y^(e_*+1). Thus nonzero chi with v2(chi)<=2 supplies L12727's certificate. The character is primitive on the full formal bottom lattice; a formal section has a unit tail through normalized order a<=1 and jet height at most 3n+1. An exact integral polynomial lower-profile section with chi=+/-1 exists with raw height at most n!, but no uniformly paid upper cutoff is asserted.
status: proved
tier: 0
depends_on: [L12107, L12727]
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:20:31Z
---

# The first-tail character is an explicit bottom coefficient

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character/_proof|_proof]]: A three-case bottom coefficient gives a sufficient original-tail certificate, is formally primitive, and has an all-degree integral cofactor lift.

***

**Statement.** For n>=2 and every binary word in the literal lower-profile kernel, put J_k=[Y^o_k]R_k, a=epsilon_(7n), b=epsilon_(7n+1), and e_*=Phi(1-n)+a. Define chi(R)=J_(2n) if a=0, chi(R)=-J_(2n-1) if a=b=1, and chi(R)=-J_(2n-2) if (a,b)=(1,0). Every individual summand Y^Phi(n+1-k)R_k has order at least e_*, and Lambda_(n+1)(R)=chi(R)Y^e_* modulo Y^(e_*+1). Thus nonzero chi with v2(chi)<=2 supplies L12727's certificate. The character is primitive on the full formal bottom lattice; a formal section has a unit tail through normalized order a<=1 and jet height at most 3n+1. An exact integral polynomial lower-profile section with chi=+/-1 exists with raw height at most n!, but no uniformly paid upper cutoff is asserted.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts/_index|L12107]] supplies the unimodular normalized even-column chart and its oriented-path inverse; [[theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_index|L12727]] turns the polynomial lowest coefficient into a complete original-tail certificate.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
