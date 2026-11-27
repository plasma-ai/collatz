---
name: theory/g2_divergence/L4691_carry_valuation_saturation
title: Carry valuation saturation and a paid Mersenne counterfamily
desc: Shallow input forces the scaled carry valuation independently of output depth; fixed positive originals witness arbitrarily large output depth with full input depth six.
tags: []
sources: []
id: L4691
statement: |
  For an actual positive shortcut pair y_t+1=a_t(x_t+1)+b_t with rational a_0>0, a_t=a_0 3^(O_y(t)-O_x(t)) and v2(a_0)=-k<0, d(x_t)<k implies v2(2^k b_t)=d(x_t). Moreover, for every S>=2 there are fixed positive originals n,m with 3 dividing n, d(n)=2, D(n)=6, J9(m)<J9(n), m=2^(3S-2)-1, and a_0=129/256, such that b_t<0 and v2(256 b_t)<=2 at every 0<=t<=3S-2, but D(m)>=9S-6. Thus these finite negative-carry and valuation hypotheses give no uniform output-D bound. Cofinal negative carry and complete minimum hypotheses are not asserted for this family.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Carry valuation saturation and a paid Mersenne counterfamily

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4691_carry_valuation_saturation/_proof|_proof]]: Mandatory denominator cancellation and a positive three-divisible counterfamily with a full future cutoff.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent review or Lean verification is asserted. The whole L528
original-source supplier remains open.

**Conventions.** T(z)=(3z+1)/2 for odd z and z/2 for even z,
d(z)=v2(z+1), J9(z)=(z+1)^9/2^(8d(z)), and
D(z)=sup_(s>=0)(3d(T^s z)-2s). Odd counts refer to literal shortcut
steps. Divergence means T^t(z) tends to infinity; H2 here means
liminf_t D(T^t z)<infinity.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes actual positive orbits from prescribed parity words]].

## How to verify

Read the proof, including its complete original guards and scope.
[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/_index|Shared exact evidence checks the fixed originals, word identities, full-depth certificates and native controls]].

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/paid_excursion_filters|Original-price acquisition and arbitrary-H2 continuation remain separate open links]].
