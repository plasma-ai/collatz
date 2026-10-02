---
name: library/palojarvi_seppala_2022_padic_linear_form
desc: |
  Palojarvi-Seppala (2022): explicit p-adic Baker-type lower bound for a
  linear form in logarithms -- the tool for 2-adic and 3-adic divisibility
  constraints.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-09-11T09:58:25Z
---

# library/palojarvi_seppala_2022_padic_linear_form

[[library/_index|..]]

[[library/palojarvi_seppala_2022_padic_linear_form/lemmas_4_2_5_1|lemmas_4_2_5_1]]: Lemmas 4.2 and 5.1: Padé coefficients, denominator normalization,
and the printed determinant formula, with unresolved normalization
and boundary conventions kept explicit.

[[library/palojarvi_seppala_2022_padic_linear_form/palojarvi_seppala_2022_padic_linear_form.pdf|palojarvi_seppala_2022_padic_linear_form.pdf]]: ...

***

## Source

[[library/palojarvi_seppala_2022_padic_linear_form/palojarvi_seppala_2022_padic_linear_form.pdf|palojarvi_seppala_2022_padic_linear_form.pdf]] is the canonical source.

The held copy identifies Neea Palojärvi and Louna Seppälä as its authors
and prints **arXiv:2107.00971v2 [math.NT], 18 May 2022** on its first page.
Its public version reference is [arXiv:2107.00971v2](https://arxiv.org/abs/2107.00971v2).
The PDF has 30 file pages; the inspected printed page numbers agree with
the one-based file pages. Held as
[palojarvi_seppala_2022_padic_linear_form.pdf](palojarvi_seppala_2022_padic_linear_form.pdf):
344,457 bytes, SHA-256
`af85e0636d4e569a75808276d9b068c0e252a3d3796203cc68d5309cdd0a50e2`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:2107.00971),
every other right reserved. No other edition or erratum has been inspected.

## Digest and reading status

Neea Palojärvi and Louna Seppälä, *A p-adic lower bound for a linear
form in logarithms*, arXiv:2107.00971v2 (2022; 30 pp.). Explicit p-adic
analog of Baker-type lower bounds (the Yu line of results): bounds the
p-adic valuation of linear forms in logarithms. The modern explicit tool
of the Yu line that
[[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|L75's
bhv-primitive-ladder door names for its smoothness cap -- effective
p-adic linear-forms bounds at the pair (2, 3), where the
p-adic-logarithm bridge condition fails for every p >= 5 and the
power-product form must be consumed directly]]. Prospective: the door
names Yu's bound, not this paper, and nothing consumes it.

Read status: the main p-adic lower bound remains **unread**. The existing
source-use record identifies it as unconsumed: L75's bhv-primitive-ladder door
names Yu's bound, and L591's import row and L219's chim_wild_prime_cap lead
list this paper as background, without substituting its bound for their inputs.
Those other consumer attributions have not been re-examined here.

The Padé machinery has a **claims checked** extraction, limited to Lemmas 4.2
and 5.1, in
[[library/palojarvi_seppala_2022_padic_linear_form/lemmas_4_2_5_1|Lemmas 4.2 and 5.1, including their coefficient and normalization definitions]].
Lemma 4.2 defines the coefficients; Lemma 5.1 displays the determinant.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved-corner route borrows the construction for its recorded negative probe]].
Its normalization paragraph was read, but its evidence and numerical identities
were not checked. The printed formulas were compared clause by clause with
page images; the source-to-consumer normalization correspondence and boundary
conventions remain unresolved. No source proof verification is recorded.

## Located statement packet

The following locations were inspected on page images for the canonical
transcription. Its limitations remain explicit on the result page; the
source-to-consumer correspondence is not established by this reading.

| Material | Printed / file page | Zero-based PDF index |
| --- | --- | --- |
| Logarithm convention and rational parameters, opening of Section 2 | 2 | 1 |
| Standing assumption and denominator parameter, opening paragraph | 3 | 2 |
| Section 4 coefficient definition and start of Lemma 4.2 | 7 | 6 |
| Lemma 4.2 continuation, equations (14)–(17), before its proof | 8 | 7 |
| Normalization definitions (18)–(20), Section 5 introduction, Lemma 5.1 | 9 | 8 |
| Sentence explicitly defining the least-common-multiple factor | 13 | 12 |

Lemma 4.2 defines the rational Padé polynomials denoted by `A`; Lemma 5.1
prints a determinant in the coefficients denoted by `B`. Equations (18)–(19)
are therefore part of the required normalization record, rather than an
interchangeable choice of notation. The main lower bound remains outside this
packet. The consumer's determinant values and negative-probe conclusion have
not been assessed against these source locations.
