---
name: theory/g0_cycles/shifted_gcd/L11928_guarded_a_return_lattice
title: "L11928: Guarded A-landing reconstruction"
desc: "Guarded A-landing reconstruction."
tags: []
sources: []
id: "L11928"
statement: "Let a=3^266, b=2^422, E=3a-2b and d be a positive odd offset. At an A landing of the maps z -> az/b+d and z -> 3az/(2b)+d, with exact input valuations 422 and 423, respectively, p=(Ez+2bd)/a satisfies p=3d modulo E and p>3d. A run of k B inputs followed by A is exactly v2(p)=422+423k and p_next=3^(266+267k)p/2^(422+423k)+d. Conversely these return conditions reconstruct a positive ordinary path from an A landing when the stated congruence and inequality are retained. Integer return coordinates alone do not suffice, even for four finite returns at the actual C. Further past conditions and original endpoint bounds remain separate requirements."
status: "proved"
tier: 0
depends_on: ["L11927"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11928: Guarded A-landing reconstruction

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11928_guarded_a_return_lattice/_proof|_proof]]: Exact argument and scope controls.

***

Let a=3^266, b=2^422, E=3a-2b and d be a positive odd offset. At an A landing of the maps z -> az/b+d and z -> 3az/(2b)+d, with exact input valuations 422 and 423, respectively, p=(Ez+2bd)/a satisfies p=3d modulo E and p>3d. A run of k B inputs followed by A is exactly v2(p)=422+423k and p_next=3^(266+267k)p/2^(422+423k)+d. Conversely these return conditions reconstruct a positive ordinary path from an A landing when the stated congruence and inequality are retained. Integer return coordinates alone do not suffice, even for four finite returns at the actual C. Further past conditions and original endpoint bounds remain separate requirements.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_index|L11927 supplies the physical full-debt fixture]]; the return-coordinate calculation is derived below.

The [[theory/g0_cycles/shifted_gcd/L11928_guarded_a_return_lattice/_proof|complete proof]] is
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
