---
name: theory/models_computation/L11871_coin_native_price_hierarchy
desc: "Explicit no-00 coin-product words have near-maximal native source floors and an order-s certificate that eventually beats every lower-order mixed-filter window price inside the same word."
tags: []
sources: []
id: L11871
statement: |
  Fix s>=1 and t>=max(4,s+2). Set a_0=t^s,
  a_i=t^s+t^(i-1) for 1<=i<=s, A_i=2a_i,
  L=2(t^(s+1)+t), S=sum_i A_i, H=S-s-1 and m=L-S.
  For 0<=n<L let f_n=[z^n]product_i(1-z^(A_i))^(-1)
  and e_n=1-f_n. Then e is a binary no-00 word. Put
  p=product_i(1+x+...+x^(A_i-1)), P=product_i(9^(A_i)-8^(A_i))
  and J=9^(S-1). The order-s filter (x-1)^s p has constant
  output -1 at starts 0,...,m and degree S-1. Its complete native
  cylinder is P(g+1)-J=0 mod8^L, P>J, so every positive original
  source obeys g>=(8^L+J)/P-1. Every mixed filter of maximum order
  s-1 whose complete window is inside e and whose output is constant
  at m'+1 starts has m'<=H. Every unrounded positive-state source
  price from such a filter, pulled back to the beginning of e, is at
  most 8^(H+s)+8T_(s-1), T_q=(16^q-(-1)^q)/17. For fixed s
  the order-s floor eventually exceeds this cap by an arbitrarily large
  factor as t grows. In particular fixed maximum order never guarantees
  a certificate with endpoint a fixed multiple of the constancy length.
  Appending ones gives words h_k at every sufficiently large length k
  with log2(mu(h_k))>=3k-O_s(k^(s/(s+1))), where mu is their
  least positive native source. This is an E9 macro-alphabet assertion,
  not a characteristic mechanical-factor occurrence theorem.
status: proved
tier: 0
depends_on: ['L11867', 'L11868', 'L11869']
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:21:53Z
---

# theory/models_computation/L11871_coin_native_price_hierarchy

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11871_coin_native_price_hierarchy/_proof|_proof]]: Explicit no-00 coin-product words have near-maximal native source floors and an order-s certificate that eventually beats every lower-order mixed-filter window price inside the same word; proof.

***

**Standing.** Author-recorded proof, tier 0. No independent review,
native infinite-source exclusion or proof of Collatz boundedness is asserted.

Explicit no-00 coin-product words have near-maximal native source floors and an order-s certificate that eventually beats every lower-order mixed-filter window price inside the same word.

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

The finite hierarchy and its asymptotic price comparison are proved at author standing. Actual-source recurrence or complementary charging is open. These words are native E9 factors; the mechanical-phase hard-factor and full record-depth/FAST obligations remain separate.
