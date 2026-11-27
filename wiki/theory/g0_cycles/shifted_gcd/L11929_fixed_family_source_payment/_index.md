---
name: theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment
title: "L11929: Paid rank for a fixed adjacent-swap family"
desc: "Paid rank for a fixed adjacent-swap family."
tags: []
sources: []
id: "L11929"
statement: "Let U=xi01sigma and V=xi10sigma in the actual A/B maps at positive odd offset d, with common products p,q and full intercepts S_U,S_V. Then J=S_U-S_V=ab P_sigma Q_xi. If p<q, a finite ordinary boundary whose past contains sigma from a state z=d modulo a and whose future contains xi followed by an allowed input has y=((q-p)z-d S_V)/J integral. Along actual U/V blocks with both boundary contexts, q y_next=p y+(q-p)d e, e=1 for U and 0 for V. For d<q, max(-y,0,y-d) strictly decreases when positive; once zero, every further valid block of this family has constant y=d e and the same intercept. Thus no ordinary cycle using both block types exists at the actual C or at a primitive d dividing C. In the wider cyclic setting any mixed cycle needs d>=p+q. Constant-block cycles and other block grammars are not excluded."
status: "proved"
tier: 0
depends_on: ["L10103"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11929: Paid rank for a fixed adjacent-swap family

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment/_proof|_proof]]: Exact argument and scope controls.

***

Let U=xi01sigma and V=xi10sigma in the actual A/B maps at positive odd offset d, with common products p,q and full intercepts S_U,S_V. Then J=S_U-S_V=ab P_sigma Q_xi. If p<q, a finite ordinary boundary whose past contains sigma from a state z=d modulo a and whose future contains xi followed by an allowed input has y=((q-p)z-d S_V)/J integral. Along actual U/V blocks with both boundary contexts, q y_next=p y+(q-p)d e, e=1 for U and 0 for V. For d<q, max(-y,0,y-d) strictly decreases when positive; once zero, every further valid block of this family has constant y=d e and the same intercept. Thus no ordinary cycle using both block types exists at the actual C or at a primitive d dividing C. In the wider cyclic setting any mixed cycle needs d>=p+q. Constant-block cycles and other block grammars are not excluded.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|L10103 supplies the sharp cyclic range criterion]]; finite-context integrality and the strict rank are proved here.

The [[theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment/_proof|complete proof]] is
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
