---
name: theory/models_computation/L7951_wider_strip_entropy
desc: |
  L7951: every strip wider than log2(a) admits exponentially many
  mechanical-walk variants. No uniform linear factor bound extends
  from the narrow strip, even among finite native sub-record words.
tags: []
sources: []
id: L7951
statement: |
  Let a >= 3 be an odd integer, L=log2(a), and delta>0. For a binary
  word w, put H_i=L*sum_{j<i}w_j-i and let p_w(q) count its distinct
  length-q factors. For every d with 0<d<min(delta,1,L-1), the number
  of length-q words with max H_i-min H_i<L+delta is at least
  2^(d*q/L+o(q)) as q tends to infinity. For each such d and every
  sufficiently large q there is a finite word w with that same strip
  bound, H_|w|>max_{i<|w|}H_i, and p_w(q)>=2^(d*q/L+o(q)).
  Each such w is realized by a positive integer native orbit of
  T(x)=x/2 for even x, T(x)=(a*x+c)/2 for odd x, ending strictly
  above all its preceding values, for each c in {-1,1}. Therefore
  no constant C(a,delta) bounds p_w(q) by C(a,delta)*(q+1) for all
  these finite native sub-record words and all q.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7951_wider_strip_entropy

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7951_wider_strip_entropy/_proof|_proof]]: Independent swaps in a rotation word give positive strip entropy;
recurrence embeds the variants into a finite native record word.

***

The [proof](_proof.md) inserts independent adjacent swaps into an irrational
rotation word. It then embeds the resulting factors into one finite word
with a strict final pure-height maximum, and realizes that word natively.

**Standing.** Author-recorded proof. The elementary rotation-frequency and
endpoint-realization arguments are included. No independent review or
formal verification is claimed. The exact finite examples in the linked
research evidence check the construction, not the asymptotic assertion.

**Scope.** This rules out an all-scale linear factor-count supplier beyond
the width in [[theory/models_computation/L7950_subrecord_word_complexity/_index|L7950]].
It does not refute logarithmic depth at a prescribed endpoint. The native
endpoints constructed here may be very large, and the assertion is uniform
over endpoints rather than a choice of words at one fixed endpoint. Both
control maps satisfy the statement.

## Roadmap

The stated obstruction is proved. The unresolved replacement is an arithmetic
bound at the endpoint's binary precision, developed in
[[research/record_depth_duality/_index|the record-depth sketch]].
