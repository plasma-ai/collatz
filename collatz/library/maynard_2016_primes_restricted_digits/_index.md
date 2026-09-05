---
name: library/maynard_2016_primes_restricted_digits
desc: |
  Maynard (2016): infinitely many primes omit any fixed decimal digit —
  circle-method counting inside a digit-constrained set of density x^c with
  power savings.
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-09-05T00:54:50Z
---

# library/maynard_2016_primes_restricted_digits

[[library/_index|..]]

[[library/maynard_2016_primes_restricted_digits/maynard_2016_primes_restricted_digits.pdf|maynard_2016_primes_restricted_digits.pdf]]: ...

***

## Source

[[library/maynard_2016_primes_restricted_digits/maynard_2016_primes_restricted_digits.pdf|maynard_2016_primes_restricted_digits.pdf]] is the canonical source.

## Digest and reading status

James Maynard, *Primes with restricted digits*, arXiv:1604.01041v2 (2016;
published Invent. Math. 217 (2019) 127-218; 70 pp.). Proves there are infinitely
many primes with no digit a0 in their decimal expansion — a prime count with
power savings inside a digit-constrained set of density x^{log 9/log 10} — by
the Hardy-Littlewood circle method driven by the Fourier structure of
digit-restricted sets. The strongest supply-not-packing template for far-band
counting of digit-constrained survivors at density x^c: the theorem shape wanted
by three obligations of the g2 front --
[[research/g2_divergence/exact_factorization_l393/doors/two_band_residual/_index|L393's
two-band-residual door, whose obstruction O1 is a far-band supply theorem at any
exponent c < 1 -- beaten below capacity by supply, not per-block packing]],
[[research/g2_divergence/ks_mass_closing_composite_l565/doors/up_window_tail/_index|L565's
up-window-tail door, which states the two doors want the same theorem]], and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fibre_count_estimate/_index|L568's
digit-fibre-count lead, where the periodic core needs an upper bound on a
digit-restricted fibre count]]. The direction splits: the two doors want the
hard lower-bound half (supply -- many digit-constrained survivors, the direction
the full circle method exists for), the lead the easy upper-bound / major-arc
half of the same decomposition. Prospective -- the three pages name the shared
template, and nothing yet consumes an estimate from the paper.

Read status: unread — no estimate consumed. The paper is a template, not
an input: L568's digit-fibre-count lead names the Lemma 10.2-10.4
ℓ¹/moment/level-set kit as transferable only at the price of re-proving
two block-matrix spectral bounds ("an obligation, never an assumption")
and notes Lemma 10.1's hypothesis (`q_1 > 1`, `(q_1, 10) = 1`) empty at
base-power moduli; L393's two-band-residual and L565's up-window-tail
doors and L568's fibre-lattice route name the same template shape. No
consumed statement has been read clause by clause against the text; the
debt opens with the first estimate actually leaned on.
