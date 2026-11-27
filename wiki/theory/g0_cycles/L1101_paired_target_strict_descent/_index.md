---
name: theory/g0_cycles/L1101_paired_target_strict_descent
title: "Canonical paired targets do not give a nonzero strict descent"
desc: "Primitive positive rational-lattice cycles refute nonvanishing and strict decrease of canonical paired residual quotients."
tags: []
sources: []
id: "L1101"
statement: "For every positive odd theta and primitive integral 3x+theta cycle of cyclic valuation form 3^p 1^q 2^r 1^s, with p,q,r,s>=1 and minimum greater than 3theta, the following holds at every block rotation. Write D=2^A-3^K and R_c^theta(V)=theta*((c-3)*rho_V-Delta_V). At a prefix cut W=PV let t_c be the representative of -2^(-A_P)*3^(K_V)*R_c^theta(P) modulo D, c=4,8. For either representatives in [0,D) or representatives in [-(D-1)/2,(D-1)/2], the pair Q_c=(R_c^theta(V)-t_c)/D is nonzero at every nonempty suffix after whole blocks are removed, and max(|Q_4|,|Q_8|) strictly decreases between successive such cuts."
status: "refuted"
tier: 0
depends_on: ["L1100"]
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Canonical paired targets do not give a nonzero strict descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1101_paired_target_strict_descent/_refutation|_refutation]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1101_paired_target_strict_descent/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

For every positive odd theta and primitive integral 3x+theta cycle of cyclic valuation form 3^p 1^q 2^r 1^s, with p,q,r,s>=1 and minimum greater than 3theta, the following holds at every block rotation. Write D=2^A-3^K and R_c^theta(V)=theta*((c-3)*rho_V-Delta_V). At a prefix cut W=PV let t_c be the representative of -2^(-A_P)*3^(K_V)*R_c^theta(P) modulo D, c=4,8. For either representatives in [0,D) or representatives in [-(D-1)/2,(D-1)/2], the pair Q_c=(R_c^theta(V)-t_c)/D is nonzero at every nonempty suffix after whole blocks are removed, and max(|Q_4|,|Q_8|) strictly decreases between successive such cuts.

## Standing and scope

Author-recorded refutation, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_refutation.md](_refutation.md).

The statement being refuted explicitly allows odd offset theta>1. The witnesses
are primitive rational 3x+1 cycles realized as integral 3x+theta cycles.
They do not refute a theorem with the additional hypothesis of original
positive integer 3x+1 closure. That uniform supplier remains open.

**Dependency roles.** [[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|L1100 supplies the exact target transport]] being normalized.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1101_paired_target_strict_descent/evidence/main.py
```

The entry point re-executes the residuals checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated refutation has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.
