---
name: theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping
title: "L5198: Primitive short-chain grouping has growing cost"
desc: "Actual unpaid short chains retain an exponentially large primitive grouped coefficient and defeat a fresh endpoint weight envelope."
tags: []
sources: []
id: "L5198"
statement: "For the positive original sources specified in Conventions, every r>=2 admits the complete unpaid word (OOE)^(r-1)OOEE after literal clock 86, with endpoint rank F_r=3*9^r*t-1 and unchanged original rank R. Writing h=r-1 and V=18*8^h*t-1, the exact bounded-gap group has C_h=9^h-8^h and 9^h V+C_h=8^h(2*9^r*t-1). There are compatible choices t=t_r with gcd(9^h V,C_h)=1, log(t_r)=o(r), and log(C_h)/log(R)->log(9)/log(8). Thus the primitive displayed grouping cost cannot be bounded by C_epsilon R^epsilon for 0<epsilon<log(9)/log(8). The original-to-endpoint natural weight ratio exceeds (81/4)(81/64)^r, so pushing these originals to their complete-chain exits admits no uniform domination by the fresh natural source weight."
status: "proved"
tier: 0
depends_on: ["L5190", "L5194"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T13:09:58Z
---

# L5198: Primitive short-chain grouping has growing cost

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_proof|_proof]]: A coupled original family, a whole-class prefix certificate and a primitive grouped-cost lower bound.

***

For the positive original sources specified in Conventions, every r>=2 admits the complete unpaid word (OOE)^(r-1)OOEE after literal clock 86, with endpoint rank F_r=3*9^r*t-1 and unchanged original rank R. Writing h=r-1 and V=18*8^h*t-1, the exact bounded-gap group has C_h=9^h-8^h and 9^h V+C_h=8^h(2*9^r*t-1). There are compatible choices t=t_r with gcd(9^h V,C_h)=1, log(t_r)=o(r), and log(C_h)/log(R)->log(9)/log(8). Thus the primitive displayed grouping cost cannot be bounded by C_epsilon R^epsilon for 0<epsilon<log(9)/log(8). The original-to-endpoint natural weight ratio exceeds (81/4)(81/64)^r, so pushing these originals to their complete-chain exits admits no uniform domination by the fresh natural source weight.

## Conventions and scope

Fix B=11510083621168371418028231, M=3^54, and
v0=42675344813797108805051237. For r>=2 choose positive t with
t=(9v0+1)2^(-(3r+1)) mod3^56 and t=7 mod8. Put
v=(2^(3r+1)t-1)/9, u=(1+4v)/9,
n=(2^78(32u-5)-B)/3^51, R=n+1, m=(3n+11)/4.
T is the shortcut map and Q is the exact burst quotient killed at (1,1).
The original and endpoint both have j=2 and natural weight 4/rank^2.
The group consists of the first r odd endpoints of this short chain.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|L5190 supplies the complete original and companion reconstruction]];
[[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194 supplies the original affine rank and tail normalization]].

This is a counterfamily to the specified grouping and weight suppliers.
It does not refute fixed-r arithmetic budgets or the positive occupation
criterion. Its odd count is asymptotically below log2(R), so a supplier
restricted to odd-excess windows needs a separate test.

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review,
formal verification or whole-conjecture conclusion is asserted. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/_index|exact source and renewal evidence]]
retains the witnesses, prefix certificate and finite replay inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py
```

The asymptotic statements follow from the written proof, not extrapolation
from finite tests.

## Roadmap

The stated result is complete at author standing. Its use and the unproved
positive residual terms are given in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|the renewal occupation construction]].
The full positive-source occupation estimate remains open.
