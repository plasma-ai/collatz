---
name: theory/g0_cycles/shifted_gcd/L11931_source_normalization_obstructions
title: "L11931: Actual-source limits of the block rank"
desc: "Actual-source limits of the block rank."
tags: []
sources: []
id: "L11931"
statement: "At the original actual C, the fixed-family rank of L11929 can increase on a valid finite ordinary future outside its prescribed family, and can also increase when switching between two separately valid adjacent-swap normalizations at the same unchanged source. Both counterexamples retain the physical congruence, exact original input guards, complete asymmetric contexts and 5z<M at the stated endpoints. They are not cycles or fixed-radius zero-source walks. For two normalizations (D,J,S_V) and (Dprime,Jprime,S_Vprime), their exact coordinate change is J Jprime(yprime-y)=(Dprime J-D Jprime)z-C(S_Vprime J-S_V Jprime). Consequently a free change of normalization is not justified by the finite-path rank."
status: "proved"
tier: 0
depends_on: ["L11925", "L11927", "L11929"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# L11931: Actual-source limits of the block rank

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11931_source_normalization_obstructions/_proof|_proof]]: Exact argument and scope controls.

***

At the original actual C, the fixed-family rank of L11929 can increase on a valid finite ordinary future outside its prescribed family, and can also increase when switching between two separately valid adjacent-swap normalizations at the same unchanged source. Both counterexamples retain the physical congruence, exact original input guards, complete asymmetric contexts and 5z<M at the stated endpoints. They are not cycles or fixed-radius zero-source walks. For two normalizations (D,J,S_V) and (Dprime,Jprime,S_Vprime), their exact coordinate change is J Jprime(yprime-y)=(Dprime J-D Jprime)z-C(S_Vprime J-S_V Jprime). Consequently a free change of normalization is not justified by the finite-path rank.

**Conventions.** A=0 and B=1 use a=3^266,b=2^422 and the maps
z -> 3^(266+x)z/2^(422+x)+d, with exact input valuations 422+x.
The actual offset is
C=310369601280422700989674066019429196920747677297323405336958853511641,
K=5C, and original phases are Z=5z. A word acts as (Pz+dS)/Q;
D=Q-P is its closing denominator. Positive closing means D>0.
A complete source context includes both the prescribed past and future;
its original-K endpoint qualification at the actual offset is 5z<M.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits/_index|L11925 constructs the complete finite context residues]]; [[theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_index|L11927 supplies the first physical witness]]; [[theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment/_index|L11929 defines the rank and its valid domain]].

The [[theory/g0_cycles/shifted_gcd/L11931_source_normalization_obstructions/_proof|complete proof]] is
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
