---
name: theory/models_computation/burst_compression/L11448_native_coordinate_index
title: "Coordinate indices and finite lattice flags"
desc: "The gcd ratio of maximal minors gives the exact coordinate index; its real factor gives the quotient length and a bound for lifting rational spans along lattice flags."
tags: []
sources: []
id: L11448
statement: "Let A=[B a] be an integral n by m matrix with m>=n+2, and suppose A and B have row rank n. Write D for the gcd of maximal minors, Lambda=ker(A) intersect Z^m, and L=Lambda intersect {x_m=0}. The image of the last-coordinate map is hZ with h=D(B)/D(A). The quotient length rho=covol(Lambda)/covol(L) equals h*sqrt(1+a^t(BB^t)^(-1)a). If d=m-n and l is the last Euclidean successive minimum of L, then rho<=lambda_d(Lambda)<=max(l,sqrt(rho^2+(d-1)l^2/4)). More generally a primitive coordinate flag ending at rank r with a rational spanning family of lengths at most L0 has a full rational span of lengths at most sqrt(d+1)*max(L0,rho_1,...,rho_(d-r))."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:02:54Z
---

# Coordinate indices and finite lattice flags

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11448_native_coordinate_index/_proof|_proof]]: Exact argument and limits for coordinate indices and finite lattice flags.

***

Let A=[B a] be an integral n by m matrix with m>=n+2, and suppose A and B have row rank n. Write D for the gcd of maximal minors, Lambda=ker(A) intersect Z^m, and L=Lambda intersect {x_m=0}. The image of the last-coordinate map is hZ with h=D(B)/D(A). The quotient length rho=covol(Lambda)/covol(L) equals h*sqrt(1+a^t(BB^t)^(-1)a). If d=m-n and l is the last Euclidean successive minimum of L, then rho<=lambda_d(Lambda)<=max(l,sqrt(rho^2+(d-1)l^2/4)). More generally a primitive coordinate flag ending at rank r with a rational spanning family of lengths at most L0 has a full rational span of lengths at most sqrt(d+1)*max(L0,rho_1,...,rho_(d-r)).

Author-recorded, tier 0. The [proof](_proof.md) gives the exact scope. No independent or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/_index|portable evidence]] checks the retained finite instances and counterexamples. It does not prove a cofinal supplier. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/_index|native lattice route]] explains the mathematical use.

## Roadmap

The stated result is closed at author standing. The cofinal last-minimum estimate and all whole-target acquisition obligations remain open.
