---
name: theory/models_computation/L5208_balanced_integer_seam_graph/_proof
title: "Proof of L5208"
desc: "All balanced lengths and repetitions are decided by a finite integer graph; a positive-winding loop gives literal maximum descent without a rational transfer."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T13:43:36Z
---

# Proof of L5208

***

## The exact move class

Put w(x)=ell*(x mod 2)-kappa. A match M consumes one source and
one output step when their parities agree. At (i,x) it ends at
(i+1,T(x)), with source indices modulo p. Strict order follows from
the same positive affine slope applied to x<n_i. A valid state also
requires T(x)>0; for an actual positive source and negative s this
condition is imposed explicitly.

An insertion I follows L>0 literal output steps of total weight zero,
all labels including the endpoint lying in [1,M-1], and ends at
(i,T^L(x)) only if T^L(x)<n_i. A deletion D consumes L>0 source
steps of total weight zero and ends at (i+L,x) only if x<n_(i+L).
Insertion and deletion lengths are unbounded in the definition.

For the global-height variant retain instead every state 1<=x<M.
Drop the comparisons with the currently held source label, and impose
1<=T(x)<M on a match. Insertions already check every internal height;
deletions leave the output fixed. The enumeration below depends only on
the selected endpoint predicate, and the consumer uses only the global
height, literal integer joins and weight conservation. Thus both proofs
apply to either variant.

## Finite enumeration without a length cutoff

For the periodic source word, write L=qp+r with q>=0 and 0<=r<p.
If h_i(r) is its prefix weight, balance is qE+h_i(r)=0. For E!=0
there is at most one nonnegative integer q for each r. Keep L>0.
For a zero-weight periodic word, the endpoint is attainable exactly
when h_i(r)=0; its shortest positive representative is r, or p if r=0.
For weights +/-1 and E!=0 the representative lengths are below p^2.

For an output start x<M, iterate the actual map while values stay in
[1,M-1]. The path escapes or reaches a repeated value. An escaping
path is finite and can be inspected directly. Otherwise let mu be its
preperiod, l its period, H_t its cumulative weight, and E_c the cycle
weight. A cycle endpoint at time t=mu+r, 0<=r<l, has representatives
t+ql, q>=0, with weight H_t+qE_c. Solve this equation exactly. If
E_c!=0 there is at most one q; if E_c=0 and H_t=0 use the first
positive representative. Inspect the preperiod as well and retain the
shortest positive representative for each endpoint. A discarded longer
representative has the same endpoints, zero weight, and permissible
internal values, so its removal changes no seam reachability.

All endpoints, their witness paths, and the graph are therefore finite
and computable. This includes arbitrary windings and negative, zero or
positive cycle drift. A second cycle or target word is not an input.

## Consumer and SCC criterion

On a closed walk, total source advance is qp for an integer q>=0.
There is positive advance exactly when at least one M or D occurs.
Matched parities give equal source and output weights. All deleted and
inserted paths have weight zero. Hence emitted weight is qE.
If q>0, this is nonzero, so the output cannot be empty. Consecutive
output pieces join at the same integer state label and the final one
returns to the first. All output steps use the literal map and all
labels lie in [1,M-1]. No rational-to-integer implication is needed.

Every edge of a closed walk lies inside an SCC. Conversely an internal
M or D edge can be joined back to its start by a path in that SCC.
This gives the claimed closed walk and positive source winding.

For the unit map use w(n)=2*(n mod 2)-1. Since
T(n)<=2^w(n)*n, with strict inequality on every odd n>1,
a nonterminal positive integer cycle has weight E>0. A cycle containing
1 or 2 is the terminal cycle and has weight zero. Thus the consumer's
nonzero output weight excludes that cycle. Its integer labels have
ordinary finite binary expansions; recomputing the exact carries gives
the same unit injection and an actual zero high boundary.

The construction also works on the native controls. It does not imply
that their least nonterminal sources, or a hypothetical unit source,
have a source-advancing SCC.

## A word-level comparison, with its limitation

For a periodic binary word of positive excess E=2k-p, extend its height
to all integer times by h(t+p)=h(t)+E. Every level a has a last visit
L_a. The next step is up; otherwise the walk, which tends to positive
infinity, would revisit a. It follows that L_(a+E)=L_a+p and the gap
from L_a+1 to L_(a+1) is balanced and never falls below its initial
height. Thus the word consists cyclically of E unmatched ones separated
by balanced gaps.

Given two positive-excess words, repeat them E_t/g and E_s/g times,
where g=gcd(E_s,E_t). Match their unmatched ones, insert the target
gaps and delete the source gaps. This constructs a balanced edit if
seam order is ignored. If an actual target cycle has maximum below
the source minimum, it also satisfies seam order. This assumes the
integer target already exists; it cannot supply that target. With only
a global output cap and no seam order, the word construction merely
encodes every smaller positive-excess integer cycle.
