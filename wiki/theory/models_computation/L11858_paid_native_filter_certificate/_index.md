---
name: theory/models_computation/L11858_paid_native_filter_certificate
desc: "A finite native filtered repetition gives an exact source bound with one explicitly retained affine root exception."
tags: []
sources: []
id: L11858
statement: |
  Let r=9/8 and 8g_(n+1)=9g_n+e_n be a finite positive integer path
  with e_n in {0,1}. Let c in Z[x], of degree d, satisfy c(r)!=0.
  Suppose its filtered digit words of length m>=1 agree at starts u<v,
  and the path retains all states through v+m+d. Define
  b_0=0, b_(n+1)=(9b_n+e_n)/8, L=c(r)(r^v-r^u),
  E=sum_j c_j(b_(v+j)-b_(u+j)), and g_*=-E/L.
  For u_i=(1/9)sum_(j<=min(i,d))c_j(8/9)^(i-j), put
  U_c=sum_(i<d)|u_i|+9|u_d|. Then either g_0=g_* or
  g_0>(8^m-2U_c)/|L|-1. The root alternative is necessary even
  when c(r)>0: g_0=56, c=(x-1)^2, u=0,v=1,m=1 realizes it.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11858_paid_native_filter_certificate

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11858_paid_native_filter_certificate/_proof|_proof]]: A finite native filtered repetition gives an exact source bound with one explicitly retained affine root exception; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

This certificate permits the polynomial to change. Its scale, tail norm,
original endpoint and possible zero entrance difference are all charged.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.
