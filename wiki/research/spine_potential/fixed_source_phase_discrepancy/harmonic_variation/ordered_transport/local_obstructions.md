---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/local_obstructions
desc: "Actual endpoint crossings and one-step cycle poles delimit pointwise forcing bounds without refuting ordered aggregate cancellation."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/local_obstructions

***

The sorted actual children are not order-preserving over the reached
state set. Exact actual witnesses are:

* At depth 4, 2/9<20/81, but their upper children satisfy
  17/27>152/243.
* At depth 5, 1/9<10/81, but their lower children satisfy
  2/27>5/81.

Thus a monotone-coupling proof that deletes every crossing is false.
[[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|The signed carry inequality of L10419]] repairs this step: it pays the crossings by the exact signed
carry shifts rather than declaring them absent.

## The forcing in the marked recurrence

Let sigma_(n,k) be the actual terminal state probability measure with k
uniform marked odd positions, and eta_(n,k)=sigma_(n,k+1)-sigma_(n,k).
At the next step, uniform selection of the marked positions gives

    sigma_(n+1,k)=[(n+1-k)/(n+1)] J sigma_(n,k)
                      +[k/(n+1)] O sigma_(n,k-1),

and, for 0<=k<n,

    eta_(n+1,k)=[(n-k)/(n+1)] J eta_(n,k)
               +[k/(n+1)] O eta_(n,k-1)
               +(O-J)sigma_(n,k)/(n+1).               (5.3)

At k=0 the absent eta_(n,-1) term is zero. The final k=n row is handled
directly as O sigma_(n,n)-sigma_(n+1,n), keeping its boundary.
This recurrence is an identity, not a closed norm inequality.

L10419 controls the fair propagation. The O propagation and the final
branch-imbalance forcing in (5.3) still require an ordered payment before
their positive part. A uniform atomic payment is **false even on the
ordinary positive orbit of 2**. The word (EO)^h E reaches (1,q),
q=3^(h+1). There

    N((O-J)delta_(1,q))
       =[L(2/(3q))-L((q+1)/(2q))]/2
       >=3q/4-3/2 >=q/2       (h>=1).                 (5.4)

The inequalities use 0<=U<=1. This does not refute the aggregated weighted
payment: the single word's raw factor is proportional to
(3/4)^((1+s)h), which decays. The root is a convergent orbit, so a bound
that discards its actual probability or coefficient is plainly too crude.
This rules out a conductor-independent atomic bound, while leaving the actual weighted aggregate open.

[[theory/models_computation/pair_trace/L10421_summable_marked_carry/_index|The complete marked carry estimate]] pays the carry term without paying the biased forcing. [[theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions/_index|The two-step atomic analysis]] bounds the cycle-state atoms and locates the remaining state-7 pole.
