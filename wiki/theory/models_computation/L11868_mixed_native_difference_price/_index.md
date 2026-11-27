---
name: theory/models_computation/L11868_mixed_native_difference_price
desc: "Nonnegative mixtures of finite-difference orders give an original-source price after a weighted positivity threshold, with every start shift and coefficient charged."
tags: []
sources: []
id: L11868
statement: |
  Put r=9/8 and T_q=(16^q-(-1)^q)/17. Let
  c(x)=sum_(q=0)^Q (x-1)^q p_q(x), with p_q in Z_{>=0}[x]
  not all zero. Define C=c(r), M=sum_q 8^(-q)p_q(1) and
  E=sum_q 8^(-q)T_q p_q(1). Suppose a positive integer native path
  8g_(n+1)=9g_n+e_n, e_n in {0,1}, includes every digit through
  u+m+deg(c) and every state through u+m+deg(c)+1, and
  sum_j c_j e_(u+i+j) is constant for 0<=i<=m. If
  K_u=(g_u+e_u)/8>E/M, then
  g_0>=r^(-u)(8^(m+1)-8E)/C-1. Locally the exact affine state
  Z=Cg_u+B has -8E<=B<=C+8E. Its affine root is at most
  8E/C<=8T_Q, and the unrounded positive-Z source price is at most
  8^(m+1)/C+8T_Q.
status: proved
tier: 0
depends_on: ['L11867']
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:21:53Z
---

# theory/models_computation/L11868_mixed_native_difference_price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11868_mixed_native_difference_price/_proof|_proof]]: Nonnegative mixtures of finite-difference orders give an original-source price after a weighted positivity threshold, with every start shift and coefficient charged; proof.

***

**Standing.** Author-recorded proof, tier 0. No independent review,
native infinite-source exclusion or proof of Collatz boundedness is asserted.

Nonnegative mixtures of finite-difference orders give an original-source price after a weighted positivity threshold, with every start shift and coefficient charged.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|mixed-filter research owner]] explains its role in
the original-source coverage attempt and retains the full boundedness consumer.

## How to verify

Read the exact statement and proof. From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/main.py
```

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/_index|evidence page]] states the exact finite
coverage. The symbolic argument, not the finite replay, supports the
all-parameter conclusions.

## Roadmap

The conditional price is proved at author standing. Its all-integer supplier remains E9-equivalent. The coin-factor hierarchy supplies specific windows, while arithmetic occurrence or complementary coverage is open.
