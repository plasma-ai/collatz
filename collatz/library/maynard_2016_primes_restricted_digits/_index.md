---
name: library/maynard_2016_primes_restricted_digits
desc: |
  Maynard (2016): infinitely many primes omit any fixed decimal digit —
  circle-method counting inside a digit-constrained set of density x^c with
  power savings.
tags: []
sources: []
license: reserved
created: 2026-07-25T02:24:57Z
updated: 2026-09-17T09:26:49Z
---

# library/maynard_2016_primes_restricted_digits

[[library/_index|..]]

[[library/maynard_2016_primes_restricted_digits/evidence/_index|evidence/]]: Retained source-statement examination record for Maynard (2016), Lemma 10.1,
and its exact examined inputs.

[[library/maynard_2016_primes_restricted_digits/lemma_10_1|lemma_10_1]]: Maynard's Lemma 10.1: the decimal normalized Fourier bound, its exact
modulus hypotheses, and the immediate definitions in the held v2.

[[library/maynard_2016_primes_restricted_digits/maynard_2016_primes_restricted_digits.pdf|maynard_2016_primes_restricted_digits.pdf]]: ...

***

## Source

[[library/maynard_2016_primes_restricted_digits/maynard_2016_primes_restricted_digits.pdf|maynard_2016_primes_restricted_digits.pdf]] is the canonical source.

The held PDF identifies James Maynard, *Primes with restricted digits*,
arXiv:1604.01041v2 [math.NT], dated 28 October 2019 in its first-page margin.
The folder's 2016 identifier does not date this held revision. The earlier
holding record reports 70 PDF pages. Held as
[maynard_2016_primes_restricted_digits.pdf](maynard_2016_primes_restricted_digits.pdf):
693,499 bytes, SHA-256
`d77407ee9abed7b735870b67d88cf8be86d677908396b0bc5aacd86fbf7f0d2a`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1604.01041),
every other right reserved. The earlier record also reports preservation of its
original filename and bytes. That history, the total page count, publication and
provenance metadata, and redistribution terms were not verified by the scoped
examination below.

Lemma 10.1 is on printed page 33 (PDF index 32, counting from zero).
Its immediate notation and definition locations are printed pages 1, 5 and 6
(PDF indices 0, 4 and 5), including equation (3.1) on page 6 and its recalled
normalization on page 33. The author's extraction records page-image reading
at these locations and
reports the source proof and cited Lemma 8.2 unread. That is historical author
coverage; the independent reviewer's later context reading is recorded below.

## Digest and reading status

James Maynard, *Primes with restricted digits*, arXiv:1604.01041v2 (held
revision dated 28 October 2019; publication recorded here as Invent. Math.
217 (2019) 127-218; 70 pp.). Proves there are infinitely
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
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|L568's
digit-fiber-count lead, where the periodic core needs an upper bound on a
digit-restricted fiber count]]. The direction splits: the two doors want the
hard lower-bound half (supply -- many digit-constrained survivors, the direction
the full circle method exists for), the lead the easy upper-bound / major-arc
half of the same decomposition. Prospective -- the three pages name the shared
template, and nothing yet consumes an estimate from the paper.

Read status: **claims checked for Lemma 10.1 and its immediate definitions
only** — no estimate consumed. The
[[library/maynard_2016_primes_restricted_digits/lemma_10_1|author-recorded Lemma 10.1 extraction]]
reports statement and definition reading on printed pages 1, 5, 6 and 33
(PDF indices 0, 4, 5 and 32). That earlier record describes author reading,
not independent verification, and reports the proof and cited Lemma 8.2
unread. It reports other results in the prospective overview above unread
at statement level. Those historical activity claims are not independently
certified.

The [[library/maynard_2016_primes_restricted_digits/evidence/verify/lemma_10_1/_index|retained independent review reports a scoped source-statement PASS]]
for literal Lemma 10.1, its necessary explicit definitions and conventions,
supported source locators, and only the selected consumer citation and reading
notice. The reviewer rendered, displayed and read full PDF pages 1, 5, 6 and 33
as context, including the opening proof paragraph and Taylor inequality chain
on page 33. That proof text was not verified, algebraically compared or used
to supply a missing assessed premise. The record keeps implicit-domain
interpretations distinct from explicit source hypotheses. It verifies no source
proof, main prime theorem, other result, consumer application, exclusion,
decimal-to-other-base or fiber transfer, formal domain closure, or tier.

The paper remains a template, with no estimate imported: L568's
digit-fiber-count lead names the Lemma 10.2-10.4
ℓ¹/moment/level-set kit as transferable only at the price of re-proving
two block-matrix spectral bounds ("an obligation, never an assumption")
and records a base-power exclusion using Lemma 10.1's conditions
(`q_1 > 1`, `(q_1, 10) = 1`). Those conditions have been checked against
the printed statement; the exclusion verdict has not been assessed here.
L393's two-band-residual and L565's up-window-tail doors and L568's
fiber-lattice route name the same template shape. Their proposed uses and
the other named results are outside this statement extraction.
