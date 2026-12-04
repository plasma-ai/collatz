---
name: theory/models_computation/L9599_small_centered_library_terminal
title: "L9599: the short centered library is terminal at unit offset"
desc: "Exact atomic decomposition and fixed-point bounds exclude every nonterminal unit cycle from the full concatenation closure of centered partner blocks of length at most eight."
id: L9599
statement: "Fix m in {1,2,3}. Let P_m consist of all binary pairs (u,v) of equal positive length 1<=L<=8 and equal odd count k satisfying 2^m S(v)=S(u)+(2^m-1)(2^L-3^k). If the cyclic word of a positive native integer 3x+1 cycle is a concatenation of source words from P_m, or a concatenation of target words from P_m, then that cycle is the terminal cycle {1,2}. The concatenation length is unrestricted. This assertion concerns these finite libraries only, not all centered partner blocks."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T16:05:50Z
---

# L9599: the short centered library is terminal at unit offset

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9599_small_centered_library_terminal/_proof|_proof]]: The complete atomic pair lists have contracting slopes; source congruences and the maximum fixed points leave only the unit label one.

***

**Standing.** Author-recorded, with a complete
[finite-library reduction and proof](_proof.md).

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|grammar diagnosis]]
explains why composition of this library cannot supply a new descent
on a possible nonterminal unit source. The expanding atoms of
[[theory/models_computation/L9597_centered_expanding_grammars/_index|L9597]]
fall outside the library's length and fixed-point hypotheses.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py

The evidence exhausts every binary word of lengths 1 through 8,
reconstructs every partner and its atomic decomposition, and checks
the fixed-point and slope bounds. Arbitrary concatenations are handled
by the proof, not by enumerating concatenation lengths.

## Roadmap

- [x] Exhaustive atomic libraries and exact fixed-point bounds.
- [x] Unit-source exclusion for arbitrary concatenation lengths in both directions.
- [x] Expanding-block repair outside these finite libraries, scoped by L9597.
