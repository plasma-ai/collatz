---
name: theory/g2_divergence/L4692_relative_carry_growth_consumer
title: A full-depth consumer for unbounded negative carry
desc: A sub-three-halves relative growth bound on selected negative carries and a complete gap envelope transfer bounded-depth returns.
tags: []
sources: []
id: L4692
statement: |
  Let x_t,y_t be fixed positive shortcut orbits, a_t=a_0 3^(O_y(t)-O_x(t)) with a_0>0, and b_t=y_t+1-a_t(x_t+1). Let t_i be a strictly increasing infinite sequence with u_i=-b_{t_i}>0. Suppose K>=1 and 1<=R<3/2 satisfy u_j<=K R^(t_j-t_i)u_i for all i<j. Choose an integer h>=1 with (3/(2R))^h>K. Put ell_j=t_{j+1}-t_j and E_i=sup_{j>=i}(8ell_j-2(t_j-t_i)). Then D(y_{t_i})<=15h/4+27E_i/32 whenever E_i is finite. If x diverges and liminf_i E_i is finite, then y diverges and has liminf_t D(y_t)<infinity. This is a conditional consumer; input H2 alone is not asserted to supply its hypotheses.
status: proved
tier: 0
depends_on: [L4670]
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# A full-depth consumer for unbounded negative carry

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4692_relative_carry_growth_consumer/_proof|_proof]]: A complete gap-envelope argument bounding every future odd run without a bounded carry magnitude.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent review or Lean verification is asserted. The whole L528
original-source supplier remains open.

**Conventions.** T(z)=(3z+1)/2 for odd z and z/2 for even z,
d(z)=v2(z+1), J9(z)=(z+1)^9/2^(8d(z)), and
D(z)=sup_(s>=0)(3d(T^s z)-2s). Odd counts refer to literal shortcut
steps. Divergence means T^t(z) tends to infinity; H2 here means
liminf_t D(T^t z)<infinity.

**Dependency role.** [[theory/g2_divergence/L4670_negative_carry_renewal/_index|L4670 supplies divergence from cofinal negative carry for the same originals]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes actual positive orbits from prescribed parity words]].

## How to verify

Read the proof, including its complete original guards and scope.
[[theory/g2_divergence/L4688_paid_depth_two_filter/evidence/_index|Shared exact evidence checks the fixed originals, word identities, full-depth certificates and native controls]].

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/paid_excursion_filters|Original-price acquisition and arbitrary-H2 continuation remain separate open links]].
