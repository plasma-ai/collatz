---
name: theory/g2_divergence/L4935_buffered_forward_floor_depth_obstruction
title: "A finite original minimum floor does not bound source landing depth"
desc: "A paid repaired entrance passes an arbitrarily long complete forward J9 floor, yet one fixed-anchor family has unbounded matched source full depth while both complete input depths equal six."
tags: []
sources: []
id: L4935
statement: |
  For the positive ternary shortcut map T, write d(n)=v2(n+1),
  J9(n)=(n+1)^9/2^(8d(n)), D(n)=sup_(h>=0)(3d(T^h n)-2h).
  Put I=110, R_d=1^d0, H_r=I^r 0 I^2 R_3,
  A_r=(51/512)(9/8)^r, and M_r(N)=A_r(N+4)-257/512 in z=x+1.
  The binary guard H_12 11 pays one positive ordinary original m=M_12(n+1)-1
  with J9(m)<2^(-16)J9(n), retaining the G(X)=17X/36-19/9 graph
  at input clock 47 and source clock 4. The old H_4 entrance has a
  strict forward J9 drop at clock 13 and cannot start a global minimum.
  For every integer j>=10 there is a positive native n_j divisible by three,
  with this same fixed source formula m_j, and a declared prefix of length
  h_j tending to infinity, such that J9(T^t n_j)>=J9(n_j) for 0<=t<=h_j.
  At a specified input landing t_j and the source cut s_j with the same
  number of even steps, s_j=t_j-28,
  D(n_j)=D(T^t_j n_j)=6 and D(T^s_j m_j)>=6j+34.
  The comparison anchor is always 1 and its first relative clearing debit
  tends to zero. The originals vary with j; no complete global minimum or
  counterexample to a source-dependent cofinal bound is asserted.
status: proved
tier: 0
depends_on: ["L4925", "L4926", "L4927", "L4933"]
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:09:12Z
---

# A finite original minimum floor does not bound source landing depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4935_buffered_forward_floor_depth_obstruction/_proof|_proof]]: A paid repaired entrance passes an arbitrarily long complete forward J9 floor, yet one fixed-anchor family has unbounded matched source full depth while both complete input depths equal six.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. Its dependency roles are stated in the proof.

**Dependency roles.** [[theory/g2_divergence/L4925_deep_graph_original_budget/_index|L4925]] supplies the literal changed-clock deep tile; [[theory/g2_divergence/L4926_original_price_first_integer_anchor/_index|L4926]] supplies its clearing word and debit; [[theory/g2_divergence/L4927_fixed_anchor_full_depth_obstruction/_index|L4927]] supplies the shadow-and-flip construction and complete future bound; [[theory/g2_divergence/L4933_paired_even_original_envelope/_index|L4933]] turns the matched source-depth lower bound into a future-charge lower bound.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|retained exact evidence]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The finite checks support the written proof and do not supply an ordinary
infinite trajectory or a missing minimum-conditioned estimate.

## Roadmap

The repair removes the old entrance's early minimum violation but still
allows unbounded source depth under every finite floor tested. The next
arithmetic input must use the complete minimum and the same original's
entire weighted deposits and future depth, or supply a cheaper common future.
