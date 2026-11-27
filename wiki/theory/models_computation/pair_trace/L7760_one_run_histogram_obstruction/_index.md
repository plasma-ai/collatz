---
name: theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction
desc: "A four-edge segment of source 27 defeats every bounded-below log-height correction depending otherwise only on trailing valuation and the unordered one-run histogram."
tags: []
sources: []
id: L7760
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
  Put x_u=T^u(27), lambda_u=3^o_u/2^u, s_u=log(lambda_u), and
  sigma=min{u>=1:lambda_u<1}, where o_u counts odd inputs before u.
  Let k(y)=v_2(y), and let R(y) be the multiset of the lengths of the
  maximal runs of ones in the binary expansion of y. There do not exist
  a real alpha, a real-valued function Psi of (k,R), and theta<=3/2
  such that F(x)=alpha*log(x+1)+Psi(k(x+1),R(x+1)) is bounded below
  on all positive integers and
  s_(u+1)-s_u+F(x_(u+1))-F(x_u)<=theta*log((u+2)/(u+1))
  for every u>=0 with sigma>u+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction/_proof|_proof]]: Equal run histograms at states 91 and 155 cancel the nonlinear correction, while their coefficient gain exceeds the available logarithmic clock.

***

The coefficients and the nonlinear function may be chosen for source 27
alone. The obstruction does not require coefficients common to all sources.
It uses the unordered run multiset; an ordered digit polynomial is outside
its hypotheses.

The [proof](_proof.md) is an exact same-source cancellation. The
[[research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector|ordered block construction]]
retains the missing positions and has a different lower-bound budget.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
reconstructs the actual orbit segment and its integer comparison. No
independent or kernel verification is asserted.

## Roadmap

The stated class is excluded. Ordered, time-dependent, and aggregate
corrections are not excluded by this claim.
