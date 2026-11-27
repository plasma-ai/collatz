---
name: theory/g2_divergence/L11813_least_ancestor_clean_rises
title: "Unbounded clean rises to full pd endpoints"
desc: "Least ancestors of powers of two give clean rises at every fixed relative height, with full pd depth-zero endpoints and changing convergent originals."
tags: []
sources: []
id: "L11813"
statement: "For the positive shortcut map T, let d(x)=v2(x+1), D(x)=sup_{j>=0}(3d(T^j(x))-2j), and nu(r)=min{m>=1:T^L(m)=r for some L>=0}. For every integer a>=2 put e=3^(a-1), r=2^e and n=nu(r), and let t be the first hitting time of r from n. Then r/n>(3/2)^a, D(r)=d(r)=0, n reaches the (1,2) cycle, and no m<n reaches T^s(n) for any 0<=s<=t at any output clock. The prefix stays at least n. These n tend to infinity with a. Consequently no fixed relative-height threshold, including a full-pd depth-zero endpoint variant, forces a smaller-original join during an otherwise non-descending prefix. This does not exclude a source-dependent bound or acquisition under a permanent divergent-minimum premise."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Unbounded clean rises to full pd endpoints

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11813_least_ancestor_clean_rises/_proof|_proof]]: Least-target minimality, an exact odd-run family, full pd endpoints and the changing-source limit.

[[theory/g2_divergence/L11813_least_ancestor_clean_rises/evidence/_index|evidence/]]: Local entry point for the exact retained finite checks and their scope.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
and [[theory/g2_divergence/L11813_least_ancestor_clean_rises/evidence/_index|local executable evidence]] state the exact scope.
No independent review or formal verification is claimed.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|The whole-source joining sketch]]
uses this result to distinguish a complete search from an unproved supplier
for a permanent divergent H2 minimum. L528 remains open.

## Roadmap

The stated scoped result is proved at author standing. The separate
H2-dependent acquisition obligation remains open in the linked research sketch.
