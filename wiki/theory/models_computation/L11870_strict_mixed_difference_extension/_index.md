---
name: theory/models_computation/L11870_strict_mixed_difference_extension
desc: "A nine-digit native word admits an order-zero/one mixture at a fixed endpoint while strict separators exclude every individual finite-difference order there."
tags: []
sources: []
id: L11870
statement: |
  For the native word e=101011101, use m=4 and complete length 9.
  There is no nonzero p in Z_{>=0}[x] and integer q>=0 such that
  c=(x-1)^q p has degree at most 4 and constant filtered output at
  starts 0,...,4. However c=x^4+x^2-1
  =1+(x-1)(2+2x+x^2+x^3) has constant output 1 at those same
  starts. The positive native source 83822471 realizes the whole word,
  with endpoint 241954199, positive state Z=156532736 divisible by
  8^5, and the weighted source bound 134185503/7649 from L11868.
status: proved
tier: 0
depends_on: ['L11868']
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:21:53Z
---

# theory/models_computation/L11870_strict_mixed_difference_extension

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11870_strict_mixed_difference_extension/_proof|_proof]]: A nine-digit native word admits an order-zero/one mixture at a fixed endpoint while strict separators exclude every individual finite-difference order there; proof.

***

**Standing.** Author-recorded proof, tier 0. No independent review,
native infinite-source exclusion or proof of Collatz boundedness is asserted.

A nine-digit native word admits an order-zero/one mixture at a fixed endpoint while strict separators exclude every individual finite-difference order there.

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

The finite separation is complete at author standing. Increasing or mixing orders is a tested repair. A fixed maximum order still fails the universal linear-endpoint hope, as the symbolic coin-family hierarchy shows.
