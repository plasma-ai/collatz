---
name: theory/spine_potential/L8957_late_head_summability
desc: "The complete labelled late-head cost for the fixed-v half-descent construction is finite."
tags: []
sources: []
id: L8957
statement: |
  With b, sigma, h, r and ell as defined in L8953 and L8956, sum_(n>=2:sigma(n)>h(n))r(n)ell(n)<infinity. All terms use the original head threshold n/2 and the same actual positive integer trajectory, including infinite half-descent times and full cycle tails.
status: open
depends_on: [L8953, L8956]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:26:00Z
---

# theory/spine_potential/L8957_late_head_summability

[[theory/spine_potential/_index|..]]

***

This is LATE-HEAD. By the
[[theory/spine_potential/L8956_paid_half_descent_windows/_index|exact paid-window decomposition]],
it is equivalent to the full fixed-v Green norm, and hence to its late
part called L7773 after the
[[research/spine_potential/late_source_green/background|proved large-source tail is removed]].
[[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|Finiteness would imply EXC(36/5) and L529]].
Necessity for L529 has not been proved. No keystone classification is asserted.

## Roadmap

The [[research/spine_potential/late_source_green/half_descent/_index|complete sketch]]
isolates the cost correlated with the outgoing measure. Its mass and
source tail alone do not bound the cost. The linked endpoint arithmetic
must enter a transfer estimate or a telescoping potential; the
[[research/spine_potential/late_source_green/half_descent/failures|exact failure analysis]]
states the scopes that a proposed repair must evade.

## Verification

Open. No proof or refutation of the stated infinite sum is recorded.
The identities and finite controls cited above remain at author standing;
their successful checks do not prove this claim.
