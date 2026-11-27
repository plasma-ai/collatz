---
name: theory/models_computation/moving_scale_hubs/L5422_unit_entrance_pair_bound
title: "A subcritical count of actual lower-entrance pairs"
desc: "An open power bound for distinct first-dip boundary integers sharing a complete upper exit."
id: "L5422"
statement: "For the actual lower support S_A^- and complete common-exit pair count J(A) of L5416, there exist finite C>0 and A0 such that J(A)<=C A^(81/64) for every dyadic A>=A0."
status: "open"
depends_on: ["L5416"]
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# A subcritical count of actual lower-entrance pairs

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

This claim is **open**. It concerns the full common-exit grouping of
actual distinct boundary integers, with every finite path and cycle resolved.
It is neither an arbitrary-input operator norm nor a finite-horizon count.

**Dependency role.**
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|The cap and direct unit floor]]
define \(J\) and prove that this upper estimate implies boundedness:
\(81/64<41/32\). The cap additionally converts it into a subcritical
bound for the original selected energy.

The
[[theory/models_computation/moving_scale_hubs/L5415_actual_weighted_entrance_tail/_index|actual weighted-tail hypothesis]]
would imply \(J\le U=O(A^{\log_3 4}\log A)\), which implies the
stated bound because \(2^{128}<3^{81}\).
No converse or strict separation is claimed. This criterion in turn implies
the
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|masked distance criterion]]
by the complete-path comparison of L5418.

## Exact gap and first test

The missing bound concerns pairs of distinct actual lower endpoints whose
complete future exits agree. A complete first test with \(C=1\) passes
at \(A=2^6,\ldots,2^{17}\); the stronger all-height, constant-one
guess \(J\le A\) fails at \(A=2048\), where \(J=2220\).
This does not refute an unspecified eventual constant.

Repeating the degree-one cap in the larger strip \([A/8,2A)\) fails
on actual supported endpoints \(41,55\) at \(A=128\): the odd paths
\(41\to31\to47\) and \(55\to83\to125\to47\) both enter
\(47\), and then share upper label \(350\). The wider graph branches.
A repair must count both incoming arms and their common future.

## How to verify

The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite checker]]
recomputes actual support, complete exits and cycles, all pair counts,
and exact power comparisons. These finite checks do not prove this claim.

## Roadmap

The
[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|complete distance identities]]
retain both arms and remove their common suffix, yielding the live
distance-bound alternative. A proof of that alternative need not supply
this stronger particular power estimate.
