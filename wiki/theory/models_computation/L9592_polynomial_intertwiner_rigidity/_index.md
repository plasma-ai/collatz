---
name: theory/models_computation/L9592_polynomial_intertwiner_rigidity
title: "L9592: global polynomial intertwiner rigidity"
desc: "A nonconstant rational polynomial intertwining the shortcut 3x+1 map with a fixed positive iterate on all positive integers is the identity."
id: L9592
statement: "Let T be the shortcut 3x+1 map on the integers. Suppose H in Q[x] is nonconstant, H(n) is an integer for every positive integer n, and H(T(n))=T^r(H(n)) for every positive integer n, with a fixed integer r>=1. Then H(x)=x and r=1."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:50:53Z
---

# L9592: global polynomial intertwiner rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9592_polynomial_intertwiner_rigidity/_proof|_proof]]: Two infinite parity classes force a monomial and then exclude every degree greater than one.

***

**Standing.** Author-recorded proof. T is defined on negative as well
as nonnegative integers, so the hypothesis does not silently assume
that H has positive values.

The [proof](_proof.md) compares polynomial identities on infinite
even and odd input classes. This closes one global class of maps;
it says nothing about maps selected from an entire hypothetical cycle,
nor about all finite-window parity codes. Those scopes are distinguished
in the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/support_and_limits|selection limits]].

## Roadmap

- [x] All degrees and all fixed positive iterate speeds.
- [ ] No classification of arbitrary parity codes or source-dependent maps.
