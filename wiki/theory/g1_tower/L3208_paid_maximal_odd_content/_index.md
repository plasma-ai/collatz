---
name: theory/g1_tower/L3208_paid_maximal_odd_content
desc: "Two guarded frontier directions attain maximal odd content at an explicit height price, also within each dyadic stratum."
tags: []
sources: []
id: L3208
statement: |
  Use L3207's g,J,k,d_2 and a frontier Q=2^H, H>=1. Let e=3 if both
  slopes of J are divisible by 3, and e=1 otherwise. Among primitive
  odd-slope frontier directions satisfying 3|a and 3 not dividing b,
  the maximum odd part of L(z) is odd(d_2)/e. If omega counts distinct
  primes p>=5 dividing k, two independent directions attaining this
  maximum have h(z)/Q <= (31+48*3^omega)*sigma_2. In the variable dyadic
  case H<r with source and image residues agreeing through H, put K=r-H.
  For each delta=s+j, 0<=j<=K, two such directions attain that delta and
  maximal odd content at cost at most
  [15+24*2^b*(2*3^omega+1)]*sigma_2, where b=K for j=0 and
  b=K-j+1 for j>0. In a fixed stratum the first bound applies.
status: proved
tier: 0
depends_on: [L3206, L3207]
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3208_paid_maximal_odd_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3208_paid_maximal_odd_content/_proof|_proof]]: Author-recorded proof of two guarded frontier directions attain maximal odd content at an explicit height price, also within each dyadic stratum.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

Use L3207's g,J,k,d_2 and a frontier Q=2^H, H>=1. Let e=3 if both
slopes of J are divisible by 3, and e=1 otherwise. Among primitive
odd-slope frontier directions satisfying 3|a and 3 not dividing b,
the maximum odd part of L(z) is odd(d_2)/e. If omega counts distinct
primes p>=5 dividing k, two independent directions attaining this
maximum have h(z)/Q <= (31+48*3^omega)*sigma_2. In the variable dyadic
case H<r with source and image residues agreeing through H, put K=r-H.
For each delta=s+j, 0<=j<=K, two such directions attain that delta and
maximal odd content at cost at most
[15+24*2^b*(2*3^omega+1)]*sigma_2, where b=K for j=0 and
b=K-j+1 for j>0. In a fixed stratum the first bound applies.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The simultaneous selector is closed at author standing. Its prime and dyadic prices must be compared with actual H1 gain before it can close the pillar.
