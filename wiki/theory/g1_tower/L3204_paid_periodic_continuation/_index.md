---
name: theory/g1_tower/L3204_paid_periodic_continuation
desc: "A literal periodic continuation yields a positive primitive form after the complete prefix, with an explicit gain bound."
tags: []
sources: []
id: L3204
statement: |
  Let a binary shortcut parity word start with a prefix of length T containing
  O odd letters, followed by L>=1 repetitions of a word V with p>=1 odd and e
  even letters. Assume lambda=3^p/2^(p+e)>1. Put n=O+p and H=T+L(p+e).
  There is an integral coefficient polynomial P of degree at most n whose
  original-coordinate image (a,b), divided by its full gcd g, is primitive
  with a/g odd and a/g,b/g positive. It satisfies (aM+b)/g=0 modulo 2^H
  for every integer M realizing the prefix, and its full coefficient cost
  D_n(P)/g is less than 2*3^(O+p). Thus its guaranteed precision-to-cost
  gain exceeds 2^(T+L(p+e))/(2*3^(O+p)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3204_paid_periodic_continuation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3204_paid_periodic_continuation/_proof|_proof]]: Author-recorded proof of a literal periodic continuation yields a positive primitive form after the complete prefix, with an explicit gain bound.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

Let a binary shortcut parity word start with a prefix of length T containing
O odd letters, followed by L>=1 repetitions of a word V with p>=1 odd and e
even letters. Assume lambda=3^p/2^(p+e)>1. Put n=O+p and H=T+L(p+e).
There is an integral coefficient polynomial P of degree at most n whose
original-coordinate image (a,b), divided by its full gcd g, is primitive
with a/g odd and a/g,b/g positive. It satisfies (aM+b)/g=0 modulo 2^H
for every integer M realizing the prefix, and its full coefficient cost
D_n(P)/g is less than 2*3^(O+p). Thus its guaranteed precision-to-cost
gain exceeds 2^(T+L(p+e))/(2*3^(O+p)).

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The stated finite construction is closed at author standing. Its repetition hypothesis is not known on arbitrary H1 words.
