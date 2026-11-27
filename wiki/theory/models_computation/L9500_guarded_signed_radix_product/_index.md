---
name: theory/models_computation/L9500_guarded_signed_radix_product
title: "Guarded signed-radix products for the paired blocks"
desc: "An exact ordinary-integer coordinate, complete binary products and finite exit gates expose the remaining block-payment obligation."
tags: []
sources: []
id: "L9500"
statement: "Let E={nu in the integers: nu>=98 and nu=98 mod115}, D={nu in E: nu=+1 or -1 mod128}, s(nu) the corresponding sign, and G(nu)=(243nu-115s(nu))/128 on D. GE_bin is equivalent to the nonexistence of an infinite G-orbit in D. The specified canonical binary products for D to E and D to D are sound and complete and have respectively 28061 and 28062 reachable states, each with 122 terminals. For every k>=1, if L_k is the legal G-exit depth truncated at k and D_k={L_k=k}, then a nonnegative natural g on D_k strictly paying D_k to D_k makes L_k+1_(D_k)g strictly pay every G-edge."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:09:44Z
---

# Guarded signed-radix products for the paired blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9500_guarded_signed_radix_product/_proof|_proof]]: Source residues, canonical end guards and target carries remain correlated throughout the product.

[[theory/models_computation/L9500_guarded_signed_radix_product/evidence/_index|evidence/]]: Complete carry products, two failed finite readouts and exhaustive original block minima through length twenty.

***

The [proof](_proof.md) gives the exact coordinate change, full finite
transducer products and exit-gate identity. It does not construct a payer or
settle [[theory/models_computation/L9497_binary_block_integer_exclusion/_index|GE_bin's infinite ordinary-input question]].

**Conventions.** Canonical finite binary words are read least significant bit
first. Fixed low prefixes are read at their stated width, including zero
bits. The positive high tail ends with one; the target multiplication carry
is flushed before its terminal value is read. E records integrality of the
original positive integer, not a 2-adic source.

**Standing.** Author-recorded, tier 0. The counts have exact executable
evidence and the semantic arguments are recorded in full. No independent
review or formal verification is claimed.

The [evidence](evidence/_index.md) also retains two failed finite matrix
readouts and original block minima through length twenty. These are finite
controls, not additional convergence conclusions.

## Roadmap

The stated reduction and products are closed at author standing. A universal
readout and terminal cone inequalities remain open in the
[[research/models_computation/base_six_costs/binary_block_interface|block-payment construction]].
