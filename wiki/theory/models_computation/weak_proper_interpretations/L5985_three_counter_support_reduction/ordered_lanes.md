---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/ordered_lanes
desc: "Ordered intrinsic lane drifts give rates on a finite chain-phase automaton."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/ordered_lanes

***

Standing: author lemma, not independently examined. It uses the finite-state
fairness lemma in [[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_proof|finite-state fairness lemma]]; only its Collatz consequence uses
L5348. This is a necessary weight filter, not an exclusion of every chain
support pattern.

Suppose the minimum Boolean image of a three-counter system is a chain of
four sets. Write its three singleton levels in increasing order as a phase
q=(i_low,i_mid,i_high). Every subsequent image is again a chain of four sets:
monotonicity preserves the chain, and minimality prevents any collapse.
The phase therefore has at most six states and updates deterministically.
If u realizes the chosen minimum image, applying u to any reachable phase
returns that phase to the chosen one: it maps four ordered sets injectively
into that same four-element chain. Since all phases are reachable from the
chosen one, the phase graph is strongly connected and has a synchronizing
word u.

For a phase transition q --b--> q', output coordinate i_r(q') has its own
rank-r predecessor i_r(q) enabled. A max row may additionally use only ranks
below r, and a min row only ranks above r. Otherwise its zero-weight output
on strictly increasing input levels could not have rank r. Define

    omega_r(q,b)=w_(b,i_r(q'),i_r(q)),
    alpha_r=sum_q pi(q)*(omega_r(q,0)+omega_r(q,1))/2,

where pi is the unique stationary law of the fair-bit phase chain. The
finite-state fairness lemma proves that the three self-lane trajectories
have prefix sums h_r(k)=alpha_r*k+o(N), uniformly k<=N. The phase automaton
is finite and independent of the weights. Its pi and all coefficients in
alpha_r are rational and computable exactly from the support.

**Lemma.** If alpha_low<=alpha_mid<=alpha_high, the unfloored coordinate in
rank r at the final phase has rate alpha_r, and the floored coordinate has
rate max(alpha_r,0), uniformly on uniformly fair families.

For H, choose D_N=o(N), nonnegative, large enough to dominate every negative
cross-lane discrepancy

    h_r(k) - h_s(k-1) - w_(b,i_r(q'),i_s(q))

when s>r is an enabled cross argument of a min row, and the opposite
discrepancy when s<r is an enabled cross argument of a max row. Such a D_N
exists because the alpha's are ordered and all the residual prefix errors
are o(N). Increasing rank offsets r*D_N suppress all wrong cross choices.
With a further C_N=o(N) large enough for the fixed initial state,

    h_r(k)+r*D_N-C_N,
    h_r(k)+r*D_N+C_N

are respectively lower and upper comparison trajectories for H. Lower max
rows and upper min rows already have the correct bound from their self
argument; the other rows use the cross-lane inequalities just imposed.
This proves the H rates without assuming that the actual weighted state
stays in the ordered cone.

For the G upper comparison replace h_r(k) by

    h_r(k)+max(-alpha_r,0)*k.

Its linear rates are still ordered. Repeat the rank-offset construction,
and enlarge C_N by o(N) to make the comparison vector nonnegative at all
prefixes. The added lane slope is nonnegative, so its own argument also
satisfies the supersolution inequality. H and zero bound G below. This
proves the clipped rates and the lemma.

The fixed readout rate depends only on the final phase, so the
closed-endpoint consumer excludes a weak proper value in the ordered-drift
case. The evidence checks the phase graphs, resets, rank support restrictions,
and rational stationary laws of 166 chain profiles not removed by the
autonomous, anchored, or named-cycle arguments. All have one phase.

Ordered intrinsic drifts are a sufficient condition for this lemma, not a
necessary condition for rates to exist. The [fixed-chain proof](fixed_chains.md)
treats inverted drifts in the remaining specified profiles by collapse and
moving-ceiling comparisons. General moving multi-level systems remain outside
that proof.
