---
name: theory/g0_cycles/L1100_fixed_conductor_residual_transport
title: "Prefix residual transport preserves the original divisibility"
desc: "The exact residual concatenation law and invariant denominator obstruction under inhomogeneous target transport."
tags: []
sources: []
id: "L1100"
statement: "For a nonempty positive valuation word W=PV with D=Delta_W>0, an integer c, and an integer theta, put R_c^theta(V)=theta*((c-3)*rho_V-Delta_V) and t_c(P)=-2^(-A_P)*3^(K_V)*R_c^theta(P) modulo D. Then R_c^theta(W)=2^(A_P)*R_c^theta(V)+3^(K_V)*R_c^theta(P), and R_c^theta(V)-t_c(P) is congruent to 2^(-A_P)*(c-3)*theta*rho_W modulo D. In particular its gcd with D is gcd(D,(c-3)*theta*rho_W), independent of the cut P. Here rho and Delta are the usual valuation-word numerator and conductor, zero on the empty word."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Prefix residual transport preserves the original divisibility

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_proof|_proof]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

For a nonempty positive valuation word W=PV with D=Delta_W>0, an integer c, and an integer theta, put R_c^theta(V)=theta*((c-3)*rho_V-Delta_V) and t_c(P)=-2^(-A_P)*3^(K_V)*R_c^theta(P) modulo D. Then R_c^theta(W)=2^(A_P)*R_c^theta(V)+3^(K_V)*R_c^theta(P), and R_c^theta(V)-t_c(P) is congruent to 2^(-A_P)*(c-3)*theta*rho_W modulo D. In particular its gcd with D is gcd(D,(c-3)*theta*rho_W), independent of the cut P. Here rho and Delta are the usual valuation-word numerator and conductor, zero on the empty word.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_proof.md](_proof.md).

The unit pivot c=4 recovers exactly the original denominator test. A second pivot
can constrain real sizes but adds no independent congruence when c=8.
Integer target lifts are representations of the same obstruction, not a new cycle exclusion.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1100_fixed_conductor_residual_transport/evidence/main.py
```

The entry point re-executes the residuals checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated claim has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.
