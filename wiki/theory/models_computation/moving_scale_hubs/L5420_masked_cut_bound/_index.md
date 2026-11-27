---
name: theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound
title: "A subcritical masked entrance-distance bound"
desc: "An open upper bound on height-weighted cuts of the actual exiting forest, retaining the complete common upper label."
id: "L5420"
statement: "For the actual selected lower-entrance support and complete upper-exit distance Z(A) of L5418, there exist finite C>0 and A0 such that Z(A)<=C A^(163/128) for every dyadic A>=A0."
status: "open"
depends_on: ["L5418", "L5419"]
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T23:13:37Z
---

# A subcritical masked entrance-distance bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

This claim is **open**. It is a sufficient arithmetic counting criterion
for boundedness, with no claim of strict weakness or a proved converse.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|The complete distance identity]]
defines the count and its exact cut form.
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|The three-branch floor]]
supplies the conditional boundedness implication: \(163/128<41/32\).

Let \(H=2A=2^K\), and define

\[
C_A(r)=2\!\!\sum_{\substack{2^r\le v<2^{r+1}\\
                 v\ {\rm odd,\ upper\!-\!exiting}}}
           h(v)(g(v)-h(v)),\qquad 0\le r<K.
\]

Here \(h(v)\) counts actual unit sources reaching \(v\), and \(g(v)\)
counts all actual unit sources with \(v\)'s eventual upper label. Exactly

\[
Z(A)=\sum_{r=0}^{K-1}2^{-r}C_A(r).
\]

The missing input is a joint upper bound on incoming source mass and the
other sources sharing the same complete future label. An eventual uniform
bound \(C_A(r)\le C A^{81/64}2^r\) would suffice after summing the
\(K\) bands, but that stronger assertion is open too.

## Conditional relationships

The
[[theory/models_computation/moving_scale_hubs/L5422_unit_entrance_pair_bound/_index|unit-pair bound]]
\(J=O(A^{81/64})\) implies this claim via
\(Z\le(\log_2(2A)+1)J/2\), because \(81/64=162/128\).
It is therefore a sufficient consequence of that earlier power criterion.
No converse or strict separation is asserted. The direct three-branch
consumer is stronger than using the spacing bound
\(J\le(25/4)A(1+Z)^{2/3}\) as the only bridge to boundedness.

## Exact first test and failed shortcuts

Complete finite graphs at dyadic \(A=2^6,\ldots,2^{17}\) satisfy this
power estimate with \(C=1\), and also the displayed bandwise estimate
with \(C=1\). The tests compare integer powers, retain every exiting
path, and resolve cycles. No eventual threshold is inferred.

Marginal inverse residues do not supply the joint count: two words share
one root variable, with modulus \(3^{\max(h,l)}\), rather than a
product of independent moduli. Immediate siblings do not give \(g-h\);
the actual \(55\to83\) edge has a positive remote cut term.
Removing the upper-exit mask is refuted by the known basin of \(1\),
as proved in L5419. Long incoming arms and source-ancestry pairs cannot
be dropped from the definition or identity of this statistic. The separate
[[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_index|all-arm branching statistic]]
and [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm fork consumer]]
have their own proved lower bounds. Neither asserts an upper bound for this
original quantity; this claim remains open.

## How to verify

The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
reconstructs both direct pair sums and the two independent exact expansions.
Its finite probes are not a proof of this claim.

## Roadmap

Estimate the displayed sum with the actual future mask retained. One concrete
next attempt is to charge the accumulated incoming lengths at first meeting
using L5418's local formula, with a single surviving root label. The
[[research/models_computation/moving_scale_hubs/pair_repair|repair account]]
states the exact failed alternatives and their first witnesses.
