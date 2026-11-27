---
name: theory/g2_divergence/L11814_unit_source_inverse_peak
title: "Unit-source inverse peak barriers"
desc: "Positive integer shadows bound inverse odd counts below a peak cap, excluding every fixed relative-peak closure even for explicit nonempty paid banks before descent."
tags: []
sources: []
id: "L11814"
statement: "For positive shortcut T, put d(x)=v2(x+1) and D(x)=sup_{j>=0}(3d(T^j(x))-2j). Suppose n>1, v>=1 and n=1 mod 3^v. If 0<m<n reaches n along a path of maximum M, let R=(M-1)/(n-1). Then v<=floor(R)-1+floor(log_(4/3)R). If also n=3 mod 16, let x_j=T^j(n), and suppose m<n reaches some x_t with t<4 along a path of maximum at most M, where M>=max_{0<=j<=3}x_j. Put R=(M-1)/(n-1), B=floor(14R/9). Then v<=max(B-2,floor(R)-1+floor(log_(4/3)R)). For the explicit family n_v,m_v of L11812, m_v<n_v already reaches n_v, but for every fixed K>0, all sufficiently large v have no paid join at any t<4 with output peak at most K*n_v. Each n_v has first descent at four. At v=6, B0=243 and a=416 in that family, D(n_v)=6 and D(T(n_v))=3; nevertheless no such pre-descent join has peak at most 3*n_v. No all-v present-domination or convergence assertion is made."
status: "proved"
tier: 0
depends_on: ["L11812"]
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Unit-source inverse peak barriers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11814_unit_source_inverse_peak/_proof|_proof]]: A bounded peak confines the positive integer shadow; transient simplicity and positive cycle growth bound the number of inverse divisions.

[[theory/g2_divergence/L11814_unit_source_inverse_peak/evidence/_index|evidence/]]: Local entry point for the exact retained finite checks and their scope.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
and [[theory/g2_divergence/L11814_unit_source_inverse_peak/evidence/_index|local executable evidence]] state the exact scope.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/g2_divergence/L11812_unit_source_unbounded_excess/_index|L11812 supplies the explicit paid unit-source family]]. The reserve cut used here is re-derived in the proof.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|The whole-source joining sketch]]
uses this result to distinguish a complete search from an unproved supplier
for a permanent divergent H2 minimum. L528 remains open.

## Roadmap

The stated scoped result is proved at author standing. The separate
H2-dependent acquisition obligation remains open in the linked research sketch.
