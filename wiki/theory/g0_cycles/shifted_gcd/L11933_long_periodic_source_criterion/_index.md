---
name: theory/g0_cycles/shifted_gcd/L11933_long_periodic_source_criterion
title: "L11933: Exact long-periodic source criterion"
desc: "Exact long-periodic source criterion."
tags: []
sources: []
id: "L11933"
statement: "At the original actual C, the assertion D(w) does not divide C*S(w) for every nonempty positive-closing A/B word is equivalent to the following restricted source bound: for every such word of length m and every symmetric window of its periodic repetition of radius j>=m-1, log2(M/rho_C)<423(j+1). It suffices to require the bound only when 5rho_C<M. Here rho_C is the least complete-context source and M its original modulus. Under exclusion the bound holds for all these windows. This is an equivalent formulation, not an independently proved supplier or a strictly weaker keystone."
status: "proved"
tier: 0
depends_on: ["L11906"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11933: Exact long-periodic source criterion

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11933_long_periodic_source_criterion/_proof|_proof]]: Exact argument and scope controls.

***

At the original actual C, the assertion D(w) does not divide C*S(w) for every nonempty positive-closing A/B word is equivalent to the following restricted source bound: for every such word of length m and every symmetric window of its periodic repetition of radius j>=m-1, log2(M/rho_C)<423(j+1). It suffices to require the bound only when 5rho_C<M. Here rho_C is the least complete-context source and M its original modulus. Under exclusion the bound holds for all these windows. This is an equivalent formulation, not an independently proved supplier or a strictly weaker keystone.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906 supplies the complete-context CRT and closing-source interpretation]].

The [[theory/g0_cycles/shifted_gcd/L11933_long_periodic_source_criterion/_proof|complete proof]] is
author-recorded, tier 0. No independent review or formal verification is claimed.

## Roadmap

This stated claim is closed at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/_index|source-payment argument]] states its restricted scope
and the remaining ordinary-cycle exclusion gap.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/_index|evidence page]] specifies the exact finite
checks and their limitations. From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/main.py
```
