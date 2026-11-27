---
name: theory/g1_tower/coherent_carry/L12610_h1_depth_average
desc: H1 forces the average accumulated binary depth to diverge along the ends of complete pd odd runs.
tags: []
sources: []
id: L12610
statement: |
  Let x_n be a positive integer shortcut-3x+1 orbit, d_n=v_2(x_n+1),
  E_n=max_{t>=0}(3d_{n+t}-2t), and D(N)=sum_{n<N}d_n.
  A time is pd when E_n=3d_n, with ties included. If E_n tends to
  infinity, then the positive-depth pd run heads t_j form an infinite
  sequence, and D(t_j+d_{t_j})/(t_j+d_{t_j}) tends to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12610_h1_depth_average

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_proof|_proof]]: Complete pd runs supply quadratic depth reward while their entire intervening gaps have linear total length.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
charges the entire gap between consecutive pd run heads, including
every shallow word. No independent review is recorded.

This supplies the lower estimate consumed by the
[[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|complete-word depth-payment sketch]].
A fixed linear upper bound for $D(N)$ on these prefixes would contradict
H1. No all-prefix lower bound during an unfinished long gap is claimed.

## How to verify

Read the proof. Its infinite conclusion is analytic, not inferred from
finite orbit samples. The linked research owner's evidence checks the
pd gap geometry on named integer orbits.

## Roadmap

The stated lower estimate is complete. A source-paid upper estimate
remains open in
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613]].
