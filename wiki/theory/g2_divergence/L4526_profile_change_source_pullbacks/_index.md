---
name: theory/g2_divergence/L4526_profile_change_source_pullbacks
title: "Original-source descent at a change from depth two to depth three"
desc: "Nine finite return profiles admit integral source pullbacks with no ternary guard; the last five require the weighted order."
tags: []
sources: []
id: L4526
statement: |
  Let T be the positive shortcut Collatz map, d(n)=v2(n+1),
  J(n)=2^d(n)((n+1)/2^d(n))^9, and
  B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x). If 1<=k<=9 and
  the positive integer n has literal parity prefix
  111110 (110)^k 1110 110 11, then
  m=17*3^(2k-1)*(27n+59)/2^(8+3k)-2 is a positive
  integer, d(m)=6, T^3(m)=B(T^(6+3k)(n)) with literal
  word 111, and J(m)<J(n). If 5<=k<=9, also m>n.
  No ternary congruence is imposed. If the input tail from
  T^(6+3k)(n) has an entire unit-gap return sequence of
  depths in {2,3}, then m is divergent H2. Thus a minimum-J
  divergent H2 input cannot satisfy these joint hypotheses.
status: proved
tier: 0
depends_on: [L4500, L4523]
created: 2026-10-27T09:25:00Z
updated: 2026-12-09T08:08:24Z
---

# Original-source descent at a change from depth two to depth three

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_proof|_proof]]: Three inverse odd steps are integral at the changed phase and pay the original weighted source through nine depth-two returns.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is uniform on each stated binary cylinder. The
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/_index|shared evidence]]
replays actual positive integer witnesses and the exact height bound.

**Dependency roles.**
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies the literal divergent bounded-depth B future under the entire D23 hypothesis]].
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523 supplies the proper source height and the conditional minimum contradicted by this operation]].
The finite source formula requires only the displayed parity prefix.

Changing the local return profile makes this construction possible
outside the all-depth-two obstruction in
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525]].
It does not supply an arbitrary-H2 profile or pay an arbitrarily long
wait for the change. The same formula already fails to descend at
$k=10$, as the proof and evidence show.

## How to verify

Read the proof and run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/main.py
~~~

The infinite future condition is a separate premise; none of the
finite witnesses is asserted to be divergent.

## Roadmap

The stated integral source pullbacks for nine finite return profiles are closed at author standing (tier 0; no independent review or Lean formalization). Covering arbitrary H2 profiles and paying arbitrarily long waits for profile changes remain open.
