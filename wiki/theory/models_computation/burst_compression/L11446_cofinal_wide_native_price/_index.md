---
name: theory/models_computation/burst_compression/L11446_cofinal_wide_native_price
title: Cofinal same-anchor scalar and odd-height bounds
desc: "Cofinal same-anchor scalar and odd-height bounds."
tags: []
sources: []
id: L11446
statement: "For every fixed binary word in the native setting of L11441, there are arbitrarily large n>=24 and a strict cutoff-two anchor M in {18n,18n+1}, a finite complete divided gluing family with odd scalar gcd g<=product_(d=1)^(2n)(9^d-8^d), and r in ker A(8/9) intersect Z^(2n-1) with r_(n+2) odd and height(r)<=9^(4n^2), all for that same matrix. Each gluing chart divides its determinant and every adjugate replacement entry in Z[Y] by a factor nonzero at 8/9; every scalar uses the full maximum quotient degree."
status: open
depends_on: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Cofinal same-anchor scalar and odd-height bounds

[[theory/models_computation/burst_compression/_index|..]]

***

For every fixed binary word in the native setting of L11441, there are arbitrarily large n>=24 and a strict cutoff-two anchor M in {18n,18n+1}, a finite complete divided gluing family with odd scalar gcd g<=product_(d=1)^(2n)(9^d-8^d), and r in ker A(8/9) intersect Z^(2n-1) with r_(n+2) odd and height(r)<=9^(4n^2), all for that same matrix. Each gluing chart divides its determinant and every adjugate replacement entry in Z[Y] by a factor nonzero at 8/9; every scalar uses the full maximum quotient degree.

Neither bound is known cofinally at the same anchor. The complete scalar must be sufficient for an integral polynomial lift; a necessary prime restriction does not suffice. The height belongs to the specified odd class, not an unspecified first minimum. The completed order-32 Thue--Morse example satisfies both bounds, but supplies no unbounded family.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/native_arithmetic|native construction]] gives the exact definitions, first tests and failed repairs. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/remaining_gap|whole implication]] retains every other obligation toward L528. No independent hardness comparison or proof of a strictly weaker keystone is claimed.

## Roadmap

Prove or refute the stated uniform input on one fixed word. Retain full polynomial division and multiplicities, the actual specified odd class, and the same anchor. The finite evidence establishes only its declared finite ranges.
