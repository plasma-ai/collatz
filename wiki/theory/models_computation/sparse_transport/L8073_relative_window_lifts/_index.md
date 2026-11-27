---
name: theory/models_computation/sparse_transport/L8073_relative_window_lifts
title: "L8073: Relative window bases give all-target monic certificates"
desc: "Relative window bases give all-target monic certificates."
tags: []
sources: []
id: "L8073"
statement: "Let V be the N by w matrix of binary windows v_m=(epsilon_m,...,epsilon_(m+w-1)), let Gamma be its integer row lattice of rank h>0, let G be an integer row basis of Gamma, and let Rmat be integral with G=Rmat V. Choose h columns J with G_J invertible and put C=G_J^(-1)Rmat and K=max_j max(sum_i max(C_ij,0),-sum_i min(C_ij,0)). Every t in Gamma intersect {0,1}^w has the integer representation r=t_J C, rV=t, ||r||_infinity<=K. In the positive integer recurrence of L8072, if v_D is in Gamma, g=D-N+1>=1, Kq^g<1-q, and at least D+w steps exist, then Z=Y_D-sum_(m<N)r_m Y_m satisfies B^w|Z and 0<Z<2rho^D(Y0+d). Proper-lattice membership is a hypothesis, not a consequence of full rank."
status: "proved"
tier: 0
depends_on: ["L8072"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# L8073: Relative window bases give all-target monic certificates

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8073_relative_window_lifts/_proof|_proof]]: Proof of relative window bases give all-target monic certificates.

***

Let V be the N by w matrix of binary windows v_m=(epsilon_m,...,epsilon_(m+w-1)), let Gamma be its integer row lattice of rank h>0, let G be an integer row basis of Gamma, and let Rmat be integral with G=Rmat V. Choose h columns J with G_J invertible and put C=G_J^(-1)Rmat and K=max_j max(sum_i max(C_ij,0),-sum_i min(C_ij,0)). Every t in Gamma intersect {0,1}^w has the integer representation r=t_J C, rV=t, ||r||_infinity<=K. In the positive integer recurrence of L8072, if v_D is in Gamma, g=D-N+1>=1, Kq^g<1-q, and at least D+w steps exist, then Z=Y_D-sum_(m<N)r_m Y_m satisfies B^w|Z and 0<Z<2rho^D(Y0+d). Proper-lattice membership is a hypothesis, not a consequence of full rank.

**Dependency roles.** L8072 supplies the positive integer coordinates, growth bound and window divisibility. [[theory/models_computation/sparse_transport/L8072_lacunary_window_selector/_index|L8072]]

## Standing and verification

The argument is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The exact window evidence checks the numerical certificates, unchanged originals and controls]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window-selection sketch states the remaining quantitative supplier and full positive exit gap]]. No further obligation remains for this stated lemma.
