---
name: theory/models_computation/L11859_positive_native_filter_price
desc: "A constant output of a nonnegative integer filter gives an exception-free bound on its original positive native source."
tags: []
sources: []
id: L11859
statement: |
  Let m>=0, c(x)=sum_(j=0)^d c_j x^j be a nonzero polynomial
  with nonnegative integer coefficients, and r=9/8. Suppose positive
  integers g_0,...,g_(m+d+1) obey 8g_(n+1)=9g_n+e_n,
  e_n in {0,1}, and sum_j c_j e_(i+j) is constant for 0<=i<=m.
  Then g_0>=8^(m+1)/c(r)-1. For a window beginning at u, the
  same original-source bound uses r^u c(r) in its denominator.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11859_positive_native_filter_price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11859_positive_native_filter_price/_proof|_proof]]: A constant output of a nonnegative integer filter gives an exception-free bound on its original positive native source; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

Positivity removes the affine root exception of [[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]].
This proves a certificate price, not a theorem supplying affordable certificates.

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
