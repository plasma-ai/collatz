---
name: library/akiyama_frougny_sakarovitch_2008/corollary_9
title: "Corollary 9: L_{p/q} is not context-free"
desc: |
  If q ≠ 1, the set L_{p/q} of p/q-expansions of the non-negative
  integers is not a context-free language (Israel J. Math. 168 (2008), page
  65); printed as a consequence of Lemma 8 and the classical pumping lemma.
tags: []
sources: []
created: 2026-09-09T20:37:38Z
updated: 2026-09-09T20:37:38Z
---

# Corollary 9: L_{p/q} is not context-free

[[library/akiyama_frougny_sakarovitch_2008/_index|Source digest]]

## Statement

Setting: p > q ≥ 1 coprime and L_{p/q} the set of p/q-expansions of the
nonnegative integers (Section 3.2, page 64), the words produced by the
modified division algorithm of
[[library/akiyama_frougny_sakarovitch_2008/theorem_1|Theorem 1]].

Corollary 9. If q ≠ 1, then L_{p/q} is not a context-free language.
(Page 65.)

The weaker Corollary 7 on the same page: if q ≠ 1 then L_{p/q} is not a
regular language (from Lemma 6, which makes the coarsest right regular
equivalence saturating L_{p/q} the identity).

## Proof and use

**Read status: claims checked; proof not verified.** Read on the page
image of page 65 of the held copy (SHA-256 `be565d94…`). The print gives
no separate proof: the sentence before the corollary says that
[[library/akiyama_frougny_sakarovitch_2008/lemma_8|Lemma 8]], "combined
with the classical 'pumping lemma' (see [12])", implies it; [12] is
Hopcroft–Motwani–Ullman's *Introduction to Automata Theory, Languages,
and Computation* (2000). The introduction (page 55) states the same fact
as "the set L_{p/q} of all p/q-expansions is not a regular language (not
even a context-free one)".

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|L527's
afs_tape_dichotomy route]] lists "the language L_{3/2} is not
context-free" among the three facts of its printed base and relies on it
when it notes that its finite halving machine "does not recognize the
non-context-free canonical language" and that reading parity off the tape
would need an L-membership test; consumed at printed strength.
