---
name: theory/g2_divergence/L13012_least_source_component_constraints/_proof
title: "Proof of L13012"
desc: "Author-recorded proof of L13012, with finite coverage and remaining implications explicit."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L13012

***

Forward-orbit meeting is an equivalence relation. Transitivity follows by
advancing the middle orbit to the larger of its two meeting times. Every
undirected edge lies in it, so every weak-component member shares a forward
tail. Divergence transfers across a finite prefix. H2 transfers too: at a
common state, depth and pd-ness use the same whole future, and cofinality
survives an index shift. Hence every component member of a Hyp source is Hyp.
Leastness gives component minimality.

The orbit of1 is periodic, so n>1. An even n has smaller next value n/2.
For n=1 mod4 the second value is(3n+1)/4<n. If n=2 mod3, the positive odd
integer(2n-1)/3<n is a predecessor. These give the stated congruences.

For a word w, the integral backward expression determines the word's unique
class modulo2^j, since3^u is odd. Equivalently, induction on the first parity
bit in3^u m+c_w=2^j X_t verifies every branch. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) A positive integral expression
therefore realizes w and is a component member, so cannot be below n.

## Exact bounded controls

The checker reconstructs each actual orbit to1 and computes the exact future
depth envelope backward from D3(1)=3 and the1,2 tail. It obtains the stated
first-descent times, terminal times and D3=9. The convergent tail has infinitely
many depth1 pd times, proving full H2 without assuming it.

Inverse moves from z are2z and, when z=2 mod3,(2z-1)/3. Every sequence of
e more inverse moves is at least

    (2/3)^e(z+1)-1.

The smaller formal inverse is increasing and iteration gives this bound,
even when that formal path is not legal. Thus2^e(z+1)>=3^e(n+1) safely
prunes a depth-e search for a source below n. The program exhausts all
remaining inverse branches through depth60 at each cut before descent.
It finds none. Its implementation is also compared with equal-depth forward
enumeration on812 endpoint cases for odd n=3..201 and depth12. Longer forward
matches are not counted as passing a shorter-depth comparison.

The bound does not give an upper limit on the first legal inverse length.
For example, at n=8,y=10 there is none below n at depth3 although
10/8<(3/2)^3; one occurs at depth6:

    7 -> 11 -> 17 -> 26 -> 13 -> 20 -> 10.

Neither a bounded absence nor component minimality restricts every possible
other-component comparison. Global leastness also constrains smaller Hyp
candidates in other components. These controls prove no unrestricted earlier
exit and are not divergent-source counterexamples.
