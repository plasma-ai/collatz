---
name: theory/models_computation/L7720_scalar_positive_product_obstruction
title: "Scalar positive-product min-plus costs cannot pay all unit edges"
desc: "A positive product and finite final costs exclude strict scalar word ranks in either radix and direction."
tags: []
sources: []
id: "L7720"
statement: "For b=2 or b=3 and either canonical reading direction, no bounded-below scalar function F(n)=H(n)+beta bitlen(n)+sum_p gamma_(q(n),p)v2(n-p) strictly decreases on every halted unit shortcut edge n>1, where H is a finite natural min-plus word series with an outgoing edge from every state on every digit, an all-finite word product, all final costs finite, and at least one finite initial cost for each allowed first digit. Here beta and gamma are rational, q has finite range, and the rational 2-adic integral centre set is finite and contains no positive integer. An override at one is allowed."
status: "proved"
tier: 0
depends_on: ["L7716"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:54:03Z
---

# Scalar positive-product min-plus costs cannot pay all unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7720_scalar_positive_product_obstruction/_proof|_proof]]: The head estimates and literal two-run families retain nonempty initial paths and exact integer guards.

***

**Statement.** For b=2 or b=3 and either canonical reading direction, no bounded-below scalar function F(n)=H(n)+beta bitlen(n)+sum_p gamma_(q(n),p)v2(n-p) strictly decreases on every halted unit shortcut edge n>1, where H is a finite natural min-plus word series with an outgoing edge from every state on every digit, an all-finite word product, all final costs finite, and at least one finite initial cost for each allowed first digit. Here beta and gamma are rational, q has finite range, and the rational 2-adic integral centre set is finite and contains no positive integer. An override at one is allowed.

**Standing.** Author-recorded, tier 0. The [full proof](_proof.md) retains
its verification record; no independent examination or Lean proof is held.
Initial holes are permitted here because a strict scalar loss is summed
throughout the literal block. This does not provide the bounded-zero
conclusion for finite tuples when boundary paths are absent.

**Dependency roles.**
[[theory/models_computation/L7716_joint_radix_windows/_index|L7716 supplies the progression-window estimate]],
with the min-plus head estimate and periodic remainder counts in its derivation.

The [[research/models_computation/automatic_order_compatibility/joint_word_costs/_index|word-cost construction]]
explains the remaining sparse tuple gap. Its
[[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|finite evidence]]
checks literal families, periodic phase rates and boundary controls; it
is not a computational proof of the asymptotic exclusion.

## Roadmap

The stated scalar exclusion is closed at author standing. Missing-final
paths, failure of the outgoing/positive-product hypotheses, and the
all-input sparse tuple construction remain outside it.
