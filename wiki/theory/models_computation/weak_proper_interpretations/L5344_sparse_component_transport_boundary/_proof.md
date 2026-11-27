---
name: theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_proof

***

## Prefix selection counterexample



Use states s,c0,c1. From s, digit 0 enters c0 at cost 1; digit 1 enters
c1 at cost 2. In c0 both loops cost 1; in c1 both loops cost 2. All three
states have terminal cost zero; only s is initially occupied. Then

    W(n)=|b(n)| if b(n) starts 0, and 2|b(n)| if it starts 1; W(1)=0.

Both recurrent components read every word; their fair rates are 1 and 2.
For n_k=2^(k+1)-1, fixed inverse depth t=2, j=9, and k a positive
multiple of 18, the L5334 source is

    x_k=4*(2^9 n_k+1)/9-1.

Its leading binary bits are 11 for all sufficiently large k, so its
value is 2|b(x_k)|, not the globally minimal rate |b(x_k)|. There are
also arbitrarily large such depths: their source mantissa is the
normalization of 3^(-t), and irrationality of log_2 3 supplies infinitely
many in [3/2,2). A normal middle does not change the component selected
by the first bit. The exact test checks finite inverse identities at
t=2,4 and the mantissa inequality up to depth 120.

Changing to depths with a favorable leading mantissa repairs this
particular example. It does not fix terminal support.

### 6.2 Terminal selection counterexample, dimension three

Use states c,q,f, initial weights (0,infinity,0), final weights
(infinity,0,0), and the following finite transitions:

    c --0/1--> c,       c --1/1--> c,
    c --0/1--> q,
    f --0/2--> f,       f --1/2--> f.

All unspecified transitions have weight infinity; q has no outgoing edge.
The notation label/cost is used in this display. Its canonical scalar is

    W(n)=|b(n)| when n is even, and 2|b(n)| when n is odd.

It is finite everywhere and uniformly proper. The globally cheapest
component c is accessible, coaccessible, nonkilling, and has fair rate 1.
Every inverse source at positive depth has the form 2^t z-1 and is odd.
It therefore has rate 2 at every depth, regardless of its leading prefix.
No leading-mantissa repair reaches the cheap rate.

Neither counterexample satisfies canonical weakness. They refute the
**support-only transport inference**, not the existence or exclusion of
weak sparse certificates. If weakness is to rule them out as part of a
transport proof, its precise additional use must appear in that proof.
The two weak inequalities do rule these particular values out directly.

### 6.3 Tested repair and the exact remaining obligation

Condition component eligibility on the actual terminal restriction.
Let C_r consist of components from which some path to a final state has
label ending in 1^r, allowing an arbitrary word before that final run.
These sets are decreasing in r and hence eventually constant. This is
not a claim that the exact Boolean vector T^r beta is eventually constant;
that vector can be periodic. Reachability *before* the final run is part
of C_r's definition.

Choose r beyond stabilization and take a=2^r b with b odd in the actual
odd stretch. Then

    x=2^(K+r)b-1,       y=3^K 2^r b-1,

so x ends in exactly K+r ones and y in exactly r ones. Any long bulk
component of an accepting path for either word belongs to the stabilized
eligible set. For the terminal selector above the cheap component is now
excluded, the common rate is 2, and the comparisons violate weakness
exactly as expected. This first test was run for K=2,4,8,16. It leaves a
credible same-frame repair, rather than the false global-minimum argument.

The eligibility test supplies only a possible exit, not a cheapest path beneath the actual middle and endpoints of a specified integer. A complete replacement using support-marker configurations and actual endpoint matching is proved at author standing in [[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|the sparse min-plus exclusion]].
