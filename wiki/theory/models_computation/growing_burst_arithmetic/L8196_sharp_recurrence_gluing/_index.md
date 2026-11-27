---
name: theory/models_computation/growing_burst_arithmetic/L8196_sharp_recurrence_gluing
title: "L8196: Sharp gluing of local recurrences"
desc: "Sharp gluing of local recurrences."
tags: []
sources: []
id: "L8196"
statement: "Let v_j (j>=1) be a sequence over a field. At each scale t let N_t>=1, L_t>=0, 0<=d_t<=L_t, 1<=s_t<=L_t+1-d_t be integers, and let a degree-d_t polynomial with both end coefficients nonzero annihilate v on the interval I_t=[s_t,s_t+N_t+d_t-1], meaning the recurrence holds at each of its N_t starting positions. Suppose N_t tends to infinity and N_t>=L_(t+1), N_(t+1)>=L_t for every consecutive pair. Then v eventually agrees with a single bi-infinite linear recurrence sequence. If v has finite range, its tail is periodic. In particular, the overlap hypotheses hold when N_(t+1)<=(1+delta)N_t, L_t<=theta N_t, and theta(1+delta)<1 for increasing N_t."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# L8196: Sharp gluing of local recurrences

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8196_sharp_recurrence_gluing/_proof|_proof]]: Sharp gluing of local recurrences at its stated scope.

***

Let v_j (j>=1) be a sequence over a field. At each scale t let N_t>=1, L_t>=0, 0<=d_t<=L_t, 1<=s_t<=L_t+1-d_t be integers, and let a degree-d_t polynomial with both end coefficients nonzero annihilate v on the interval I_t=[s_t,s_t+N_t+d_t-1], meaning the recurrence holds at each of its N_t starting positions. Suppose N_t tends to infinity and N_t>=L_(t+1), N_(t+1)>=L_t for every consecutive pair. Then v eventually agrees with a single bi-infinite linear recurrence sequence. If v has finite range, its tail is periodic. In particular, the overlap hypotheses hold when N_(t+1)<=(1+delta)N_t, L_t<=theta N_t, and theta(1+delta)<1 for increasing N_t.

Annihilation on the interval includes all its consecutive entries, not merely its endpoints. No bound on coefficients or alphabet is needed for gluing; finite range is needed only for the last periodicity assertion.

This is author-recorded, tier 0. The complete [argument](_proof.md) is elementary; no independent verification or Lean warrant is asserted.

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The finite claim has no remaining proof obligation at author standing. Its unbounded application retains the gap in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].
