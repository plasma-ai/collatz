---
name: theory/g2_divergence/L9347_binary_shadow_span
title: "A lower bound on the span of a switching binary shadow"
desc: "The two switch equations force error span at least 2/(p+q), which is wider than 1/p; this is an obstruction to a proposed critical-width restriction, not an ordinary-source exclusion."
tags: []
sources: []
id: L9347
statement: |
  Let p>q>=2 and let eps_j be a one-sided binary sequence in which
  both symbols occur infinitely often. Define
  phi_j=(1-q/p)*sum_{k>=0} eps_(j+k)*(q/p)^k and
  e_j=(phi_j-eps_j)/q. Then limsup e_j-liminf e_j>=2/(p+q)>1/p.
  The bound is attained by alternating digits as a real binary-shadow
  statement. If p,q are coprime positive integers and positive integers
  y_j obey q*y_(j+1)=p*y_j+(p-q)*eps_j for all j, both symbols must
  occur infinitely often, and the same bound applies to
  e_j=(C/q)*(p/q)^j-(y_j+eps_j)/q, where
  C=lim_j (q/p)^j*y_j. No nonexistence of such integer sequences
  is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:32:44Z
---

# A lower bound on the span of a switching binary shadow

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9347_binary_shadow_span/_proof|_proof]]: Exact error recurrence at arbitrarily late 01 and 10 transitions gives two inequalities whose sum is the claimed lower bound.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The elementary
[proof](_proof.md) uses both directions of digit switching.
It consumes no critical-interval theorem or nonvanishing result.

For $p/q=243/128$, the bound is $2/371>1/243$.
The [shadow tests](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/shadow_limits.md)
separate this real restriction from the unproved ordinary-source
forcing statement.

## Roadmap

The stated bound is complete at author standing. Proving that an
ordinary path must eventually lie in a smaller interval would already
contradict this bound. Such a source-sensitive forcing theorem is
not supplied here; GE exclusion remains open.
