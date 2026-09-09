---
name: library/eliahou_verger_gaugry_2025_cras/proposition_6
title: "Proposition 6 (arXiv 2.6): the even-proportion reformulation"
desc: |
  Proposition 6 (page 332; arXiv Proposition 2.6): Conjecture 4 (every
  n_0 >= 1 has T^{(k)}(n_0) = 1 for some k >= 1, T the shortcut map) and
  Conjecture 5 (for every n_0 >= 1 the proportion of even numbers among
  the iterates T^{(k)}(n_0) tends to 1/2) are equivalent.
tags: []
sources: []
created: 2026-09-09T18:11:02Z
updated: 2026-09-09T18:16:17Z
---

# Proposition 6 (arXiv 2.6): the even-proportion reformulation

[[library/eliahou_verger_gaugry_2025_cras/_index|Source digest]]

## Statement

Setting: T : N → N is the Collatz function of display (1) (page 330),
T(n) = n/2 if n ≡ 0 mod 2 and T(n) = (3n + 1)/2 if n ≡ 1 mod 2.

Conjecture 4 (page 331; arXiv Conjecture 2.4). Let n_0 ∈ N, n_0 ≥ 1.
Then there exists k ≥ 1 such that T^{(k)}(n_0) = 1.

Conjecture 5 (page 332; arXiv Conjecture 2.5). Let n_0 ∈ N, n_0 ≥ 1.
Then the proportion of even numbers in the sequence of iterates
T^{(k)}(n_0) tends to 1/2 as k tends to infinity.

Proposition 6 (page 332; Proposition 2.6 on arXiv page 4). Conjectures
4 and 5 are equivalent.

## Proof and use

**Read status: claims checked; proof read, not verified.** The three
statements and the proof were read on the page image of printed page
332 of the version of record (SHA-256 `c60e9aac…`) and of arXiv page 4
(SHA-256 `578449b0…`). The proof: Conjecture 4 collapses every orbit
to 1, 2, 1, 2, …; conversely, if Conjecture 4 fails there is m ≥ 10
with min Ω(m) = m, and induction gives T^{(k)}(m) ≤ (3.1)^{k_1} m/2^k
with k_1 the number of odd terms among the first k iterates (display
(2)); since ln 2/ln 3.1 > 0.6, Conjecture 5 forces k_1/k below 0.6 for
large k and hence T^{(k)}(m) < m, contradicting minimality. The version
of record thanks the referee "for insisting to formally state
Proposition 6 and carefully prove it", and the arXiv version keeps that
sentence with the label "Proposition 6" while numbering the statement
2.6.

Use. The route
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]]
files the equivalence ("Collatz ⟺ every Collatz word has even-density
→ 1/2") as whole-conjecture currency, to carry its H2-OVERLAP flag if
ever read as a statement about one of its horns; nothing is derived
from it. Cautions: Conjecture 5 is a statement about every starting
value n_0 ≥ 1, one orbit at a time, not an almost-all or density
statement; "even numbers" are counted among the iterates of the
shortcut map T, so the proportion is the shortcut parity density; and
the label is Proposition 6 in the version of record, 2.6 on arXiv.
