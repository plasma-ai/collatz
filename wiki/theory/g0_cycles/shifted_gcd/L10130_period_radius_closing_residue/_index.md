---
name: theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue
title: "L10130: The period-radius carry is a canonical closing residue"
desc: "At radius m-1 the raw numerator lies below the context modulus, and the full carry is the negative canonical residue modulo the original closing divisor."
tags: []
sources: []
id: "L10130"
statement: "For a positive-closing binary common-coast word of length m, let P=3^(266m+n), Q=2^(422m+n), D=Q-P>0 and Z=KS/D, with K and the raw affine numerator S as defined in the proof. At the cut beginning with bit w_0, the radius-(m-1) context modulus is M=2PQ/3^w_0 and 0<KS/M<2^-189. Its least representative rho and full carry C=(KS-D rho)/M satisfy -D<C<=0 and C=-((-KS M^(-1)) mod D). If g=gcd(D,KS), q=D/g, then C=-gk for 0<=k<q with gcd(k,q)=1. In particular gcd(D,C)=g and C=0 if and only if the complete cycle is ordinary; every phase of such an ordinary cycle has zero carry at radius m-1."
status: "proved"
tier: 0
depends_on: ["L10120", "L10124", "L10125"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10130: The period-radius carry is a canonical closing residue

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue/_proof|_proof]]: At radius m-1 the raw numerator lies below the context modulus, and the full carry is the negative canonical residue modulo the original closing divisor.

[[theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue/evidence/_index|evidence/]]: The checker compares direct CRT contexts with full closing residues at every phase of 23 complete words, 139 phases, and preserves an ordinary changed-offset fixed point. Expected runtime: a few seconds.

***

The [proof](_proof.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|cyclic normal form]] restores ordinary physical cycles; [[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|context congruences]] determine M and rho; [[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/_index|the complete carry equation]] supplies C with its closing row.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete closing problem and remaining repairs]]
retain their unresolved obligations.
