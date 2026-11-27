---
name: theory/models_computation/L13430_orbit_pair_relation_cycles
title: "Synchronous orbit-pair relations have cycles through ternary units"
desc: |
  A synchronous relation containing every halted shortcut orbit pair has
  a cycle through a positive integer not divisible by 3, so no such
  relation is well founded, transitive or not.
tags: []
sources: []
id: L13430
statement: |
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1,
  with 1 halted. Let S on positive integers be recognized by a finite
  synchronous automaton on canonical binary words with numeric alignment,
  using zero padding or a distinct end marker on the shorter track, and
  suppose S contains every nonempty finite halted T-orbit pair. Then S
  has a cycle through a positive integer not divisible by 3. In
  particular S is not well founded, and if S is transitive then S(n,n)
  for some such n.
status: proved
tier: 0
depends_on: [L9483]
created: 2026-10-31T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Synchronous orbit-pair relations have cycles through ternary units

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13430_orbit_pair_relation_cycles/_proof|_proof]]: Pumped odd blocks put each constructed unit above a whole dyadic ray of the previous one, and a repeated automaton state closes the cycle.

***

Numeric alignment puts equally significant binary digits in the same column.
The proof reads least-significant-first, and reversing the entire paired word
covers most-significant-first reading with padding on the left. Top alignment
of unequal-length words, asynchronous relations and general rational relations
are not covered. A nonempty finite halted T-orbit pair is a pair (n,T^m(n))
with m>=1 whose sources n,...,T^(m-1)(n) all exceed 1. A cycle through n is a
sequence n=n_0,...,n_m=n with m>=1 and S(n_(i-1),n_i) for every i. Every
orbit pair the proof uses lies on an orbit that reaches 1, so the conclusion
also holds when only those pairs are required.

**Dependency role.**
[[theory/models_computation/L9483_padding_rank_increments/_index|L9483 supplies the integral odd block and padding pump]].
The sections of its [proof](../L9483_padding_rank_increments/_proof.md)
before the well-founded-rank argument put each constructed ternary unit above
the dyadic multiples of the previous one whose exponents form an unbounded
arithmetic progression. This proof adds a closing pair from a repeated
automaton state. It uses neither transitivity nor irreflexivity, and it does
not assume the ordinal-rank conclusion of L9483 or a solution of the Collatz
conjecture.

The rank increment and omega-squared height bound of L9483 hold only
vacuously, since a relation with a cycle is not well founded and so no
relation meets its hypotheses. A transitive relation containing every
nonterminal shortcut edge contains every halted orbit pair, so the cycle makes
it reflexive. This recovers, on all positive integers, the impossibility in
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|the finite dyadic-ray cut obstruction L9486]];
the unit-domain and complement assertions of L9486 are not covered. For the
[[research/models_computation/automatic_order_exploration/_index|automatic-order construction]],
no synchronous comparison containing all halted orbit pairs is well founded,
whatever ordinal height or number of coordinates it was meant to have. A
comparison that contains every edge but omits some orbit pair, and so is not
transitive, is not excluded here. No conclusion about the Collatz conjecture
follows.

**Standing and verification.** [The argument](_proof.md) is author-recorded,
tier 0. It has no independent review, Lean warrant, or computational or
external mathematical premise.

## Roadmap

The stated cycle obstruction is closed at author-recorded standing.
