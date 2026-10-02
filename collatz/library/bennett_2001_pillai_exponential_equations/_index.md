---
name: library/bennett_2001_pillai_exponential_equations
desc: |
  Bennett (2001): Pillai's equation a^x - b^y = c has at most two solutions
  for fixed a, b, c -- the sharpest published constants on the |2^a - 3^b|
  gap.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/bennett_2001_pillai_exponential_equations

[[library/_index|..]]

[[library/bennett_2001_pillai_exponential_equations/bennett_2001_pillai_exponential_equations.pdf|bennett_2001_pillai_exponential_equations.pdf]]: ...

***

## Source

[[library/bennett_2001_pillai_exponential_equations/bennett_2001_pillai_exponential_equations.pdf|bennett_2001_pillai_exponential_equations.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bennett_2001_pillai_exponential_equations.pdf](bennett_2001_pillai_exponential_equations.pdf):
215,727 bytes, SHA-256
`e4f14653bbde660ae524ceec09cd9dfe18928f67ed6e48ccaef223078feefe41`. Page 1
prints "©Canadian Mathematical Society 2001."; no license is stated.

## Digest and reading status

Michael A. Bennett, *On Some Exponential Equations of S. S. Pillai*,
Canad. J. Math. 53 (2001) 897-922 (author copy from Bennett's UBC
page; 26 pp.). Sharp results on Pillai's equation a^x - b^y = c: at
most two solutions in positive integers x, y for fixed a, b >= 2 and
nonzero c, via lower bounds for linear forms in two logarithms
combined with continued-fraction gap arguments — the sharpest
published constants on the |2^a - 3^b| gap. No page consumes Bennett:
the corpus's dagger thresholds 80/662 are self-derived from the
in-tree measures (L376/L328), not from this paper. The honest hooks
are prospective:
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|the
break-ledger door's extreme m = 1 corner IS the Catalan equation,
where the door expects no elementary closure -- exactly this paper's
subject]], and
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's S-unit
conductor ladder D = |2^A - 3^K|, whose rung sizes are the Pillai
gaps this paper bounds]].

Read status: claims checked — the one statement the corpus touches, Theorem 1.1 (with 1.3): a^x - b^y = c has at most two solutions in positive integers for fixed a, b >= 2 and nonzero c, sharp (the known two-solution triples listed), with the explicit-Pillai uniqueness clause c >= b^{2a^2 log a} — transcribed from the author PDF pp. 1-6 by L579's pillai_source_pass lead (a tier-0 report of facts, every transcription sourced). No proof path consumes it: L427's bounded_type_hop_ceiling route cites the at-most-two ceiling only as a consistency check on its in-vivo type census (max two distinct occurrences), L591's import row and L428's route name it as "the sharper Pillai-equation cross-check, not an input to (I.8)", L393's wave_minima_sunit_count lead records that it supplies no theorem for a correlated chain, and the corpus's dagger thresholds are self-derived from L376/L328. Proof not verified.
