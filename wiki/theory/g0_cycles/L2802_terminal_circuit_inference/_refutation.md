---
name: theory/g0_cycles/L2802_terminal_circuit_inference/_refutation
desc: "A complete small-period census makes the forcing-five two-block cycle terminal at every scale and radius."
tags: []
sources: []
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# theory/g0_cycles/L2802_terminal_circuit_inference/_refutation

***

Here "terminal" means no lower-rank positive **nonconstant** target exists
in any admitted image; all fixed points are excluded when comparing changed
forcing. This agrees with rejecting fixed 1 on the ordinary positive map.
With unbounded radius the constructor represents every lower-rank integer
target, so terminality is precisely leastness among nonconstant cycles.

Two exact counterexamples remove the finite-box ambiguity in a bounded search:

* For 3x+17, (1,5) has word (2,5), K=2 and m=2. It is least among
  nonconstant cycles. Every nonconstant cycle has at least two odd states;
  among those with maximum below 5 only {1,3} could qualify, but 1 maps
  to 5. The exact census up to period two also gives just (1,5) and fixed
  17. Thus this is terminal at all scales and radii, and not
  a circuit.
* The stronger ordinary-shaped control is 3x+5 on (23,37,29), word
  (1,2,2), with K=3, A=5<2K, D=5>0, and m=2. Its minimum is greater
  than one and gcd(5,23,37,29)=1. A complete census through period three
  consists of fixed 1, fixed 5, (19,31,49) with word (1,1,3), and
  (23,37,29) with word (1,2,2). Therefore it is the globally least
  nonconstant source in (K,M), and terminal at every scale and radius.

Completeness of the last census does not rely on the old 3000-start search.
For positive k-cycles of 3x+d with minimum n, let a_k be least with
2^a_k>3^k. Then

    2^a_k n^k <= (3n+d)^k.

For d=5 and k=1,2,3 the largest allowed n are 5,5,28. Testing those odd
seeds for at most k steps finds the complete list above. The script
recomputes these bounds and checks every literal return. For d=17 and
k<=2 the corresponding bounds are 17,17.

This defeats the proposed terminal/circuit explanation, including its
repair by D>0, A<2K, primitive forcing content and minimum>1. It does NOT
refute a statement only about ordinary 3x+1 or the assertion that terminal
sources have at most 91 blocks. The latter is neither proved nor refuted
by these controls. A source terminal only in a finite parameter box is not globally terminal.

Post-mortem: terminality measures absence of another cycle in the same
forcing family. The selected controls' least cycles happened to have one
block. Block number is not the missing discriminator. Retire that
inference; retain d=1 and full ordinary nontrivial selection as the gap.


**Dependency and standing.** The completeness of the quotient representation
uses [[theory/g0_cycles/L2799_quotient_window_threshold/_index|L2799's unrestricted-radius representation and exact target bounds]].
The exhibited cycles and census bounds are recomputed by
[[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|the executable evidence]].
This is an author-recorded refutation of the changed-forcing claim, tier 0.
It is not a refutation of L526 or of a unit-only supplier.
