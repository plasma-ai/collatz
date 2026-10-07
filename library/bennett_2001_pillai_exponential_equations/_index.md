---
name: bennett_2001_pillai_exponential_equations
title: "Bennett (2001): On Some Exponential Equations of S. S. Pillai"
desc: |
  Bennett (2001): Pillai's equation a^x - b^y = c has at most two solutions
  in positive integers x, y for fixed a, b >= 2 and nonzero c, with explicit
  one-solution ranges for large c, small c and prime a.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-10-07T22:28:38Z
---

# Bennett (2001): On Some Exponential Equations of S. S. Pillai

[[_index|..]]

[[bennett_2001_pillai_exponential_equations/bennett_2001_pillai_exponential_equations.pdf|bennett_2001_pillai_exponential_equations.pdf]]: ...

***

## Source

[[bennett_2001_pillai_exponential_equations/bennett_2001_pillai_exponential_equations.pdf|bennett_2001_pillai_exponential_equations.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bennett_2001_pillai_exponential_equations.pdf](bennett_2001_pillai_exponential_equations.pdf):
215,727 bytes. Page 1 prints "©Canadian Mathematical Society 2001."; no license
is stated.

## Digest and reading status

Michael A. Bennett, *On Some Exponential Equations of S. S. Pillai*,
Canad. J. Math. 53 (2001) 897-922 (the journal typesetting, 26 pp.;
printed pages 897-922 are file pages 1-26). Results on Pillai's
equation a^x - b^y = c for fixed a, b >= 2: at most two solutions in
positive integers x, y for nonzero c (Theorem 1.1, page 898), at most
one when c >= b^{2a^2 log a}, or c >= b^a for a prime (Theorem 1.3,
page 899), at most one for 1 <= c <= 100 outside ten listed triples
(Theorem 1.5, page 899), and at most one for positive c, a prime and
b == +-1 (mod a) outside three triples (Theorem 1.6, page 900), via
lower bounds for linear forms in two logarithms, an elementary gap
principle between consecutive solutions and continued-fraction
computations. The paper states no bound on the size of |2^a - 3^b|. No
page consumes Bennett: the corpus's dagger thresholds 80/662 are
self-derived from the in-tree measures (L376/L328), not from this
paper. The honest hooks are prospective:
[[../wiki/research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|the
break-ledger door's extreme m = 1 corner IS the Catalan equation,
where the door expects no elementary closure; this paper cites Catalan
(c = 1 in four unknowns) as essentially solved by Tijdeman and treats
only fixed a, b, c, with c = 1 inside Theorem 1.5]], and
[[../wiki/theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's S-unit
conductor ladder D = |2^A - 3^K|, whose rungs are values of the Pillai
expression at (a, b) = (2, 3); this paper counts the solutions of
2^x - 3^y = c for fixed c and bounds no gap]].

Read status: claims checked — the statement the corpus's hooks rest on, Theorem 1.1 (with 1.3): a^x - b^y = c has at most two solutions in positive integers for fixed a, b >= 2 and nonzero c, essentially sharp in the print's words (the eleven known two-solution equations listed as (1.2), page 898), with the explicit-Pillai uniqueness clause of Theorem 1.3 (page 899): for positive a, b, c with a, b >= 2, at most one solution when c >= b^{2a^2 log a}, or when a is prime and c >= b^a — read on the page images of the held print, printed pages 898-899 (file pages 2-3); L579's pillai_source_pass lead transcribed the same two theorems from an author PDF, its pages 1-6 (a tier-0 report of facts, every transcription sourced). No proof path consumes it: L427's bounded_type_hop_ceiling route cites the at-most-two ceiling only as a consistency check on its in-vivo type census (max two distinct occurrences), L591's import row and L428's route name it as "the sharper Pillai-equation cross-check, not an input to (I.8)", L393's wave_minima_sunit_count lead records that it supplies no theorem for a correlated chain, and the corpus's dagger thresholds are self-derived from L376/L328. L527's pair_rigidity_saturation route also names two proof-internal displays as one printed form of its two-instance modulus-forcing engine, and consumes neither as an input: display (3.5) (page 904: for consecutive solutions (x_i, y_i), (x_{i+1}, y_{i+1}) of (1.1), a^{x_{i+1} - x_i} == 1 (mod b^{y_i}) and b^{y_{i+1} - y_i} == 1 (mod a^{x_i})) and Lemma 4.1 (page 906, cited by the print to Ribenboim: for relatively prime a, b >= 2 and positive integers N, M >= 2 with M >= m(a, b) and b^N == 1 (mod a^M), N is divisible by n(a, b)a^{M - m(a, b)}, where b^{n(a, b)} = 1 + l a^{m(a, b)} with gcd(l, a) = 1, m(a, b) >= 2 and n(a, b) minimal), both read on the page images, file pages 8 and 10. Proof not verified.

Disclosure: on 2026-10-07 the desc, digest and hooks were corrected; they formerly credited this paper with the sharpest constants on the |2^a - 3^b| gap, which it does not state, and the uniqueness clause now carries Theorem 1.3's positivity hypothesis and prime-base alternative; the at-most-two ceiling is unchanged.
