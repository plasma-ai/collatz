---
name: theory/g0_cycles/shifted_gcd/L11930_two_run_full_gcd
title: "L11930: Full gcd bound for two adjacent-swap runs"
desc: "Full gcd bound for two adjacent-swap runs."
tags: []
sources: []
id: "L11930"
statement: "For U=xi01sigma and V=xi10sigma with common actual products p<q, let w=U^ell V^(g-ell), 0<ell<g, and h=gcd(g,ell). With D=q^g-p^g and the full offset-one intercept S of w, gcd(D,S) divides q^h-p^h, retaining every multiplicity. Hence D/gcd(D,S)>=q^(g-h)>C, so D does not divide C*S. This excludes every nontrivial two-run word of this prescribed form at the original actual C; it does not cover arbitrary words or the pure-block case."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11930: Full gcd bound for two adjacent-swap runs

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11930_two_run_full_gcd/_proof|_proof]]: Exact argument and scope controls.

***

For U=xi01sigma and V=xi10sigma with common actual products p<q, let w=U^ell V^(g-ell), 0<ell<g, and h=gcd(g,ell). With D=q^g-p^g and the full offset-one intercept S of w, gcd(D,S) divides q^h-p^h, retaining every multiplicity. Hence D/gcd(D,S)>=q^(g-h)>C, so D does not divide C*S. This excludes every nontrivial two-run word of this prescribed form at the original actual C; it does not cover arbitrary words or the pure-block case.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

The [[theory/g0_cycles/shifted_gcd/L11930_two_run_full_gcd/_proof|complete proof]] is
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
