---
name: theory/g2_divergence/L9399_fixed_payment_phase_replenishment
title: "A fixed phase payment admits exact binary replenishment"
desc: "The single payment m=n-2 has a finite phase entry and an exact guarded seven-clock renewal; one ordinary source replenishes binary reserve after its original bit length."
tags: []
sources: []
id: L9399
statement: |
  Let n>=3, n=3 mod4, pay m=n-2, and set h0=n+5.
  While 8 divides h, the actual state (h-5,h-7), with
  source-minus-output odd count zero, reads 110/101 and returns
  to the same form with h'=9h/8. Write v2(h0)=3a+r,
  0<=r<=2, and h=9^a h0/8^a. The respective terminal words
  for r=0,1,2 are 0/0, 10/11, 111/100, giving
  (x,x-1,k=0,R=0), (x,3x-4,k=-1,R=-1), or
  (9v+8,v,k=2,R=1), where R=3^k(y+1)-x.
  R<=1 throughout this finite entry.
  From the state (h-5,h-7), h=66 mod128 is exactly the guard
  for 1001110/1101100; it returns with h'=(81h+414)/128.
  Preceded by a>=9 phase repetitions, every source prefix of
  this guarded macro is at least its original n.
  For n=2^37-5,m=n-2 it returns at clock43 to
  (357449882107,357449882105), with v2(x+5)=9.
  No infinite recurrence is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:06:10Z
---

# A fixed phase payment admits exact binary replenishment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9399_fixed_payment_phase_replenishment/_proof|_proof]]: Exact phase exits and a guarded bridge replenish binary divisibility on one positive original pair, without an infinite-completion inference.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean warrant.
The [proof](_proof.md) retains one ordinary $m=n-2$ throughout.
It proves an entry and a finite renewal, not a uniform source supplier.

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The carry sketch keeps this complementary phase beside the adjacent-output construction]].
The same finite palette with arbitrary waits does not escape finite-cover
rigidity.

## Roadmap

The finite construction is proved. The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence independently replays its guards, original floor, fresh divisibility and merger control]].
