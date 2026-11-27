---
name: theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails
title: "L12972: Arbitrary finite offset tails after source digits"
desc: "Arbitrary finite offset tails after source digits."
tags: []
sources: []
id: L12972
statement: |
  For each integer h>=1 and each finite list k_1,...,k_b>=5 with b>=1,
  put L=h+7 and q=1+sum_(i=1)^b(k_i+1). There exists an odd integer
  1<=s<2^q such that r=89*2^h*s and m=(32*64^r-211)/179 are positive
  integers, and the shortcut orbit of this same m has parity prefix
  (1^5 0)^r (1^L 0) (1^k_1 0)...(1^k_b 0).
  For lambda_u=3^o_u/2^u, with o_u the number of odd steps before u,
  all coefficients stay at least one. There exists one real Gamma for which
  0<Gamma*lambda_u-x_u-1<3/2 at every time through the terminal endpoint.
  The prescribed tail begins at time6r, whereas bit_length(m)=6r-2.
  The source may depend on the prescribed finite list; no infinite fixed-source
  admission is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:40:00Z
---

# L12972: Arbitrary finite offset tails after source digits

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_proof|_proof]]: Arbitrary finite offset tails after source digits.

***

The [complete author argument](_proof.md) supports the stated tier 0
standing. There is no independent review or formal verification.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact offset-admission evidence]]
reconstructs the finite witnesses and controls. It awards no independent tier.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/paid_excursion/offset_admission/block_payment|block-payment argument]] retains its scope and
[[research/spine_potential/paid_excursion/offset_admission/_index|the whole-target sketch]] identifies the unpaid source bound.
