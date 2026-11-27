---
name: kari_kopra_2017_cellular_automata_powers_pq
title: "Kari–Kopra (2017): cellular automata and powers of p/q"
desc: |
  The cellular automaton that multiplies by p/q in base pq; for coprime
  p > q > 1, arbitrarily small finite unions of intervals holding every
  fractional part of ξ(p/q)^n for some ξ > 0, and unions of length near 1
  that hold no such sequence.
tags: []
sources: []
license: reserved
created: 2026-10-30T16:46:30Z
updated: 2026-10-30T16:46:30Z
---

# Kari–Kopra (2017): cellular automata and powers of p/q

[[_index|..]]

***

Jarkko Kari and Johan Kopra, *Cellular Automata and Powers of p/q*. The
edition consulted is
[arXiv:1710.05737v1](https://arxiv.org/abs/1710.05737v1), submitted
16 October 2017, at its
[versioned PDF address](https://arxiv.org/pdf/1710.05737v1).
The arXiv record's comments field, read 2026-10-28, says the paper was
accepted for RAIRO-ITA; that published edition has not been compared.

The arXiv record, read 2026-10-30, states the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
No open redistribution license is recorded. No file of this source is held.

For coprime integers $p>q>1$ and a finite union of intervals
$S\subseteq[0,1)$, the paper writes $Z_{p/q}(S)$ for the set of $\xi>0$
with $\{\xi(p/q)^i\}\in S$ for every $i\in\mathbb N$; Mahler's Z-numbers
are the elements of $Z_{3/2}([0,1/2))$. Its tool is the one-dimensional
cellular automaton $F_{p,q}$ that multiplies by $p/q$ in base $pq$.
Theorem 3.9 (page 9), proved from the automaton's traces, gives for
$p\ge 2q-1$ and $k>0$ a finite union of intervals of total length at most
$(q/p)^k$ with nonempty $Z_{p/q}$; Remark 3.10 (page 10) counts $q^{2k}$
intervals, each of length $(pq)^{-k}$. Its starting point is the
Akiyama–Frougny–Sakarovitch theorem, restated as Theorem 3.7 (page 9).
Corollary 3.11 (page 10) extends the conclusion to every $p>q>1$: for
each $\epsilon>0$ some finite union of total length at most $\epsilon$
has nonempty $Z_{p/q}$. Page 9 credits the case $p>q^2$ to Akiyama's 2008
paper on Mahler's Z-numbers and the 3/2 number system. In the other
direction, Theorem 4.8 proves $F_{p,q}$ strongly mixing for $p>q>1$, and
Theorem 4.9 (page 14) deduces a finite union of intervals of total length
at least $1-\epsilon$ with empty $Z_{p/q}$. That proof is
non-constructive, and Problem 5.1 (page 14) asks for an explicit
construction.

**Read status.** Bibliographic data, the abstract, the introduction and the
statements of Theorems 3.7, 3.9 and 4.9, Remark 3.10, Corollary 3.11 and
Problem 5.1 were read on the page images of pages 1, 9, 10 and 14, and
Theorem 4.8 (page 12) in the text layer. The proofs have not been verified
here. No result is imported by this card.

**Prospective use.** Its Theorem 3.7 is the
[[akiyama_frougny_sakarovitch_2008/_index|Akiyama–Frougny–Sakarovitch]]
theorem, and its introduction cites
[[flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington]]
among the earlier results on the sets $Z_{p/q}(S)$, as background for
[[mahler_1968_powers_three_halves/_index|Mahler's question]]. Its automaton
gives multiplication by $p/q$ as a local rule on base-$pq$ digits. No
Collatz consequence is asserted.
