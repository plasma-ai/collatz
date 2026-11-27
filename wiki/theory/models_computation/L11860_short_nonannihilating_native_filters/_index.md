---
name: theory/models_computation/L11860_short_nonannihilating_native_filters
desc: "Every sufficiently long finite binary word has a short integer filter with controlled height, nonzero native evaluation and a growing paid bound."
tags: []
sources: []
id: L11860
statement: |
  For every integer m>=3 and binary word e_0,...,e_(3m), put
  H=4m+2. There are a nonzero c in Z[x], of degree d<=2m and
  coefficient height at most H, and an integer M>=m with d+M<=3m,
  such that c(9/8)!=0 and sum_j c_j e_(i+j) is constant for 0<=i<=M.
  With U_c as in L11858, its u=0,v=1 paid bound is at least
  [8^m-2(2m+1)H]/[H((9/8)^(2m+1)-1)]-1, which tends to infinity.
  This does not remove the possible zero entrance difference on a native source.
status: proved
tier: 0
depends_on: [L11858]
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11860_short_nonannihilating_native_filters

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11860_short_nonannihilating_native_filters/_proof|_proof]]: Every sufficiently long finite binary word has a short integer filter with controlled height, nonzero native evaluation and a growing paid bound; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

A finite collision argument pays coefficient and evaluation costs.
The exact root branch in L11858 remains and cannot be discarded.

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
