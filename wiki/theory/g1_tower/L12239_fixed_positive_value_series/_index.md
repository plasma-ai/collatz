---
name: theory/g1_tower/L12239_fixed_positive_value_series
desc: "A bounded nonliteral integral source has one fixed positive integer 2-adic value and a bounded real prefix, so those properties alone do not enforce the literal source rule."
id: L12239
statement: |
  Let u0=1, c_n=u_(n-1) modulo 2 in {0,1}, u_n=(3u_(n-1)+c_n)/2, and F(z)=sum_(n>=1)c_n z^n. Then u_n is a positive integer, 2+sum_(i=1)^n c_i(2/3)^i=2u_n(2/3)^n lies in [2,4], and F(2/3)=-2 in Q_2. This series is not an even-letter source: c1=c3=1 but a later nonzero even-letter coefficient after c1=1 must be at least two. With p=3, C=2, degree four and caps floor(2N/5), the retained finite tests at N=12,24,40 give respectively 12,25,44 independent coefficient contacts below 2^N, all with nonzero original image and zero actual value. No H1 realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12239_fixed_positive_value_series

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12239_fixed_positive_value_series/_proof|_proof]]: Complete author proof and exact scope of L12239.

***

The [proof](_proof.md) gives the author argument and its exact scope.
No independent or formal verification tier is claimed.

## Roadmap

This is a by-product of the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/_index|complete-block original-source sketch]].
It supports exact membership or pricing, while the H1-conditioned
nonroot price remains open. It does not establish a weaker keystone.

## How to verify

Read the proof, including its control restrictions, and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|portable exact evidence]].
The evidence checks the declared finite inputs and witnesses; general
statements use the proof rather than numerical extrapolation.
