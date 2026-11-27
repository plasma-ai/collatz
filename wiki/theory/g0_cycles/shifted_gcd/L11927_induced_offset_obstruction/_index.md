---
name: theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction
title: "L11927: Induced offsets need the full source"
desc: "Induced offsets need the full source."
tags: []
sources: []
id: "L11927"
statement: "At the actual K there is a positive ordinary physical source u=2 modulo 243 with 5 dividing u, past A and full future B^4 A B^2 A B^5 A^2 A, whose first three returns to A landings in Z-K<=(3/2)(Z0-K) are B^4 A, B^2 A, B^5 A^2. No translation Z to Z+cK gives these three return maps a common additive constant. Replacing the third induced additive term by the common term of the first two changes a valid next input of valuation 422 to a noninteger rational of valuation -422. The witness is a finite physical path, not a cycle or a fixed-radius zero-source counterexample."
status: "proved"
tier: 0
depends_on: ["L11925"]
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# L11927: Induced offsets need the full source

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_proof|_proof]]: Induced offsets need the full source.

***

At the actual K there is a positive ordinary physical source u=2 modulo 243 with 5 dividing u, past A and full future B^4 A B^2 A B^5 A^2 A, whose first three returns to A landings in Z-K<=(3/2)(Z0-K) are B^4 A, B^2 A, B^5 A^2. No translation Z to Z+cK gives these three return maps a common additive constant. Replacing the third induced additive term by the common term of the first two changes a valid next input of valuation 422 to a noninteger rational of valuation -422. The witness is a finite physical path, not a cycle or a fixed-radius zero-source counterexample.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits/_index|L11925 constructs the simultaneous ordinary future source]].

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
