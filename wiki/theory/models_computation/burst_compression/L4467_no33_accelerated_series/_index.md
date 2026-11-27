---
name: theory/models_computation/burst_compression/L4467_no33_accelerated_series
title: "An accelerated series for no-33 integer sources"
desc: "Exact successor valuations turn ordinary no-33 P5 separation into a positive-integer exclusion for a two-adic series."
tags: []
sources: []
id: L4467
statement: |
  There exists a positive ordinary integer with an infinite complete P5
  itinerary in depths {2,3} having no consecutive 3 entries if and only if
  there is a sequence m_j>=1 for which the two-adic sum
  S_2(m)=sum_{J>=1} product_{j<J}(2^(3m_j+4)/3^(2m_j+3))
  is a positive ordinary integer. Every such sequence has a unique two-adic
  accelerated source, with exact valuations v2(b_j)=3m_j+4 and
  b_{j+1}=3^(2m_j+3)b_j/2^(3m_j+4)-1.
status: proved
tier: 0
depends_on: [L4462]
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T21:05:44Z
---

# An accelerated series for no-33 integer sources

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_proof|_proof]]: Exact successor valuations turn ordinary no-33 P5 separation into a positive-integer exclusion for a two-adic series.

***

**Statement.** There exists a positive ordinary integer with an infinite complete P5
itinerary in depths {2,3} having no consecutive 3 entries if and only if
there is a sequence m_j>=1 for which the two-adic sum
S_2(m)=sum_{J>=1} product_{j<J}(2^(3m_j+4)/3^(2m_j+3))
is a positive ordinary integer. Every such sequence has a unique two-adic
accelerated source, with exact valuations v2(b_j)=3m_j+4 and
b_{j+1}=3^(2m_j+3)b_j/2^(3m_j+4)-1.

**Current verification record.** Author-recorded, tier 0. The
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_proof|complete argument]] has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence/_index|exact arithmetic checks]] retain
the full denominators, primitive gcds, actual source costs and cycle controls.
They test finite instances and do not verify the infinite proof independently.

## Roadmap

**Dependency roles.** [[theory/models_computation/burst_compression/L4462_signed_p5_group_budget/_index|L4462 supplies the signed P5 coordinate and its complete depth-two and depth-three branches]], which the accelerated construction retains.

The stated result has no unresolved step in the author argument. Its scope
and the open implications toward L4465 and L528 are distinguished in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|whole proof sketch]].
