---
name: theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries
title: "L10125: Full closing gcds in two-sided carry coordinates"
desc: "Sliding context carries preserve the complete closing gcd; ordinary edge and closed minimum controls refute local descent and sign substitutes."
tags: []
sources: []
id: "L10125"
statement: "Set K=1551848006402113504948370330097145984603738386486617026684794267558205, a=3^266, b=2^422, alpha=a/b and beta=3a/(2b). Consider positive cyclic itineraries of A(Z)=alpha*Z+K and B(Z)=beta*Z+K. Let a complete positive-closing word have multiplier P0/Q0 and intercept K*S/Q0, D=Q0-P0>0. For fixed radius j let rho_i,M_i be the context representatives and moduli of L10124. The carries h_i=(Z_i-rho_i)/M_i obey 2^(s_(i+j+1))*h_(i+1)=3^(r_(i-j))*h_i+c_i with integral c_i. Their complete intercept C_j=(K*S-D*rho_0)/M_0 is integral and gcd(D,C_j)=gcd(D,K*S), including all prime-power multiplicities. If nested radii satisfy M_(j+1)=L_j M_j and rho_(j+1)=rho_j+M_j t_j, then L_j C_(j+1)=C_j-D*t_j. Positive ordinary carry edges can increase or decrease. Explicit complete primitive positive rational two-run cycles cut at their minima give opposite C_j signs for each j=0,1,2,3, and one control passes from positive C_3 to negative C_4 without zero. These identities do not exclude an ordinary cycle containing zero carry."
status: "proved"
tier: 0
depends_on: ["L10124"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10125: Full closing gcds in two-sided carry coordinates

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/_proof|_proof]]: The sliding-window coordinate preserves all closing prime powers; explicit ordinary edges and closed minimum controls locate false descent repairs.

[[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/evidence/_index|evidence/]]: Complete cyclic carries at four radii and compressed rational controls with opposite minimum signs and a cross-depth jump.

***

The [proof](_proof.md) gives the argument with its exact domain.
The [executable evidence](evidence/_index.md) checks the stated finite
obligations and retains every compressed input it needs.

**Dependency roles.** Only the unconditional [[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|context-residue construction]] is consumed. No logarithm lower bound or qualified period conclusion is used. The two explicit sign controls are unconditionally nonordinary by their least representatives.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. The finite checks do not substitute
for the written universal deductions.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete ordinary closing problem]]
remains open outside the stated conclusions; this result does not settle
the shifted-gcd bound.
