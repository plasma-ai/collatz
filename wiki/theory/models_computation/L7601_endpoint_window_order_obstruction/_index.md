---
name: theory/models_computation/L7601_endpoint_window_order_obstruction
title: "Endpoint-window comparisons cannot be Collatz descent orders"
desc: |
  A comparison using bounded windows at the first and last differing
  symbols and a finite state of the common prefix cannot be transitive,
  well founded, and contain every nonterminal shortcut Collatz edge.
tags: []
sources: []
id: L7601
statement: |
  Fix c>=0 and a complete deterministic finite automaton D over {0,1}.
  Encode each positive integer canonically least significant digit first,
  ending in 1, and pad the shorter of two words on the right with a fresh
  symbol _. For distinct inputs x,y let i,j be the first and last differing
  symbol positions, including differences between _ and 0. Define their
  data to be the D-state on the common digits at positions strictly below
  i-c (the empty prefix if i-c<=0), and the radius-c windows in each word
  around i and j. A window uses a fixed marker below position zero and _
  beyond that word's end. Suppose the truth of R(x,y) on distinct inputs
  depends only on these data; in particular neither the positions i,j
  nor any additional middle-run state is supplied. Then R cannot be
  simultaneously transitive, well founded in the direction of its edges,
  and inclusive of R(n,T(n)) for every n>1, where T is the shortcut
  3n+1 map. No bound on the number of states of D is imposed.
status: proved
tier: 0
depends_on: [L7600]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:10:52Z
---

# Endpoint-window comparisons cannot be Collatz descent orders

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7601_endpoint_window_order_obstruction/_proof|_proof]]: An expanding orbit pair supplies endpoint data that can be repeated indefinitely; explicit collisions delimit the class.

***

Call the displayed class \(W_c^D\). It is specified by what information
decides a comparison, not by a census of automata up to a state bound.
Well founded means that no sequence \(z_1 R z_2 R\cdots\) exists,
whether or not its terms repeat.

**Dependency roles.**
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600]]
supplies an expanding periodic point with any prescribed finite binary
prefix. The proof then forces one increasing accepted pair and constructs
an infinite chain of positive finite numerals with identical comparison data.

The scope is narrow. In particular the bounded-offset orders \(R_d\),
\(d\ge1\), lie outside every fixed \(W_c^D\), as the explicit
equal-data counterexamples in the [proof](_proof.md) show. A length-parity
key also escapes the class. The
[[research/models_computation/automatic_order_exploration/constructions/_index|construction tests]]
use those examples to distinguish this obstruction from an impossibility
result for all synchronous automatic orders.

**Standing and verification.** Author-recorded proof, tier 0. There is no
independent review or Lean warrant. Verify the window positions and the
finite-state steering in the proof. The linked research evidence checks
explicit chain constructions and the scope counterexamples. It does not
replace the argument for arbitrary \(c,D\).

## Roadmap

The stated class obstruction is closed at author standing. Extending the
allowed data by an arbitrary middle-run automaton is an open problem here;
the proof does not erase arithmetic constraints on that run.
