---
name: theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits
title: "L11925: Exact future lift digits"
desc: "Exact future lift digits."
tags: []
sources: []
id: "L11925"
statement: "For a nonempty allowed future w at positive odd offset d, let beta be its least dyadic representative modulo M=2^(S_tot+1), P=3^R_tot and Y=Phi_w(beta). For appended letter x with s=422+x, the least extended representative is beta+M*e_x, where e_x=(2^(s-1)-(Y/2)P^(-1)) mod 2^s. The digit vanishes exactly when the same beta already has that next allowed input. Coupling a past class alpha modulo 3^R with this future gives rho=beta+2^F*t, t=((alpha-beta)2^(-F) mod 3^R); extension by dyadic exponent E and digit delta is equivalent to t=delta modulo 2^E, and to equality when 2^E>=3^R."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# L11925: Exact future lift digits

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits/_proof|_proof]]: Exact future lift digits.

***

For a nonempty allowed future w at positive odd offset d, let beta be its least dyadic representative modulo M=2^(S_tot+1), P=3^R_tot and Y=Phi_w(beta). For appended letter x with s=422+x, the least extended representative is beta+M*e_x, where e_x=(2^(s-1)-(Y/2)P^(-1)) mod 2^s. The digit vanishes exactly when the same beta already has that next allowed input. Coupling a past class alpha modulo 3^R with this future gives rho=beta+2^F*t, t=((alpha-beta)2^(-F) mod 3^R); extension by dyadic exponent E and digit delta is equivalent to t=delta modulo 2^E, and to equality when 2^E>=3^R.

**Dependency roles.** The calculation is self-contained; the complete-context application is explained in the linked research argument.

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed.

## Roadmap

This stated claim is closed at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|escape-supplier argument]] explains its role
and the remaining arbitrary-switch gap; it does not promote this result to
ordinary-cycle exclusion.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] specifies the finite checks
and their limitations.
