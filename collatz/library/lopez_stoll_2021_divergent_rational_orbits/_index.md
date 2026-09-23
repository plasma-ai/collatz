---
name: library/lopez_stoll_2021_divergent_rational_orbits
title: "López–Stoll (2021): the 3x+1 periodicity conjecture in R (unrefereed)"
desc: |
  López–Stoll (arXiv:2101.12747v1, 2021, unrefereed): Theorem 1 asserts
  that a divergent Q_odd trajectory has liminf h/ℓ = ln 2/ln 3 (a lower
  limit as printed), via the real-evaluated conjugacy series Φ_R over
  Sturmian words; Result 4 and Lemmas 23–26 carry the proof and displays
  (15)–(16) bridge Φ_R to the 2-adic Φ. The corpus audits the proof and
  consumes nothing; distinct from the authors' 2009 and 2012 papers.
tags: []
sources: []
created: 2026-09-09T18:01:13Z
updated: 2026-09-09T19:05:06Z
---

# López–Stoll (2021): the 3x+1 periodicity conjecture in R (unrefereed)

[[library/_index|..]]

[[library/lopez_stoll_2021_divergent_rational_orbits/lopez_stoll_2021_divergent_rational_orbits.pdf|lopez_stoll_2021_divergent_rational_orbits.pdf]]: ...

[[library/lopez_stoll_2021_divergent_rational_orbits/result_4|result_4]]: For an aperiodic word v with liminf h/ℓ > ln 2/ln 3, the real limit
Φ_R(v) < −1 exists and Φ_R(v) ∉ Q_odd; page 15, proved by Lemmas 23 and
26 (pages 27–29). The displayed statement the corpus refutes under the
label "Result 1".

[[library/lopez_stoll_2021_divergent_rational_orbits/theorem_1|theorem_1]]: If the T-trajectory of some ζ ∈ Q_odd is divergent (its orbit is an
infinite set), then liminf h/ℓ = ln 2/ln 3, h the number of 1's among
the first ℓ letters of the parity vector of ζ; display (14) prints an
underlined lim, a lower limit. Unrefereed; the proof is audited and
disputed in the corpus.

***

## Source and access

Josefina López and Peter Stoll, *The 3x+1 Periodicity Conjecture in R*,
[arXiv:2101.12747](https://arxiv.org/abs/2101.12747) [math.NT], v1, 29 January
2021, 51 pages and 18 figures. The arXiv listing shows a single version, no
journal reference and no DOI, and its metadata title misspells "Conjeture"; the
manuscript is unrefereed. The authors write from Camataquí, Bolivia, with no
institution; a footnote records that Peter Stoll (1942–2019) died before the
posting. The inspected copy is the arXiv file
(`https://arxiv.org/pdf/2101.12747`); its retrieval date is not recorded,
and it has been held since 2026-09-09. Held as
[lopez_stoll_2021_divergent_rational_orbits.pdf](lopez_stoll_2021_divergent_rational_orbits.pdf):
3,711,557 bytes, SHA-256
`e4c5bccec262d8fdb001d7970dee56c347c03d789796c165e79a18dc2d584b9a`. It has
51 pages, stamp "arXiv:2101.12747v1 [math.NT] 29 Jan 2021", and is the copy
the criticality-import route below read. It prints no usage notice; the
arXiv record for v1, read 2026-09-22, states a
[CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). Page
numbers below are the PDF's own.

This is a different source from the same authors' refereed paper
[[library/lopez_stoll_2009_sturmian_conjugacy/_index|Integers 9 (2009) #A13]],
whose Theorem 1 and Corollary 2 it cites as its Sturmian machinery
(reference [9]), and from their Integers 12 (2012) #A28, which is not
held.

## Digest and reading status

The setting is the ring Z_2 of 2-adic integers with T(x) = x/2 for even
x and (3x + 1)/2 for odd x, the shortcut map of this corpus (abstract,
page 1); Q_odd is the set of rationals with odd denominator, the rational
2-adic integers, whose expansions are exactly the eventually periodic
words. Φ is the 3x+1 conjugacy of
[[library/bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias]],
written as the series Φ(v) = −Σ_i 2^{d_i}/3^{i+1} over the positions d_i
of the 1's of the parity word v (series (1)); the paper evaluates the
same series in R, writing Φ_R(v) for the real limit when it exists (the
partial sums Φ_R(u) over prefixes u are negative and decreasing, so the
series converges or diverges to −∞; page 8), and follows the
pseudo-trajectory obtained by applying the letter maps (3x + 1)/2 and
x/2 along v to a real x regardless of parity. Part I (pages 1–6) recalls
Lagarias's relation (2.31) for divergent integer trajectories, display
(12): liminf h/ℓ ≥ ln 2/ln 3 with h the number of 1's among the first ℓ
parity letters, and Monks–Yazinski's Theorem 2.7 b extending it to
Q_odd, and states
[[library/lopez_stoll_2021_divergent_rational_orbits/theorem_1|Theorem 1]]
(page 6): if the trajectory of some ζ ∈ Q_odd is divergent, then the
lower limit of h/ℓ equals ln 2/ln 3 (display (14), whose limit symbol is
underlined, as in (12), (13) and the abstract). Part II (pages 7–11)
writes the inverse limit lim← Φ_R(v) = (Φ_R(u^{(ℓ)}) mod 2^ℓ)_ℓ and
asserts lim← Φ_R(v) = Φ(v) (display (15)) and
Φ(v) = (Φ_R(u^{(ℓ)}) mod 2^ℓ)_ℓ (display (16)), with the sentence "If
Φ_R(v) is an irrational number, then the inverse limit lim← Φ_R(v) is a
2-adic integer which is aperiodic, because the irrational Φ_R(v) does
not admit an eventually periodic 2-adic expansion" (page 7) and the
conclusion that an existing Φ_R(v) lies outside Q ∖ Q_odd (page 8);
Example 1 (page 5) computes Φ_R(100101) = −65/27 and Example 2 (pages
7–8) prints the partial sums and residues 1, 3, 7, 7, 7, 39, 39, 167, …
for α = ln 2. Section 3 (pages 12–20) lists Results 1–11 with pointers to
their lemmas: Result 1 (page 12) concerns Φ_R(1c_α) for Sturmian words of
irrational slope α > ln 2/ln 3, and
[[library/lopez_stoll_2021_divergent_rational_orbits/result_4|Result 4]]
(page 15) states, for an aperiodic word v with liminf h/ℓ > ln 2/ln 3,
that the limit Φ_R(v) < −1 exists and Φ_R(v) ∉ Q_odd [Lemmas 23, 26].
Sections 4–14 (pages 20–50; the References follow on pages 50–51) hold
the chain of Lemmas 1–58; Section 6 (pages 26–30) proves Theorem 1 with
Lemma 19 (an existing Φ_R(v) forces 2^ℓ/3^h → 0 and liminf h/ℓ ≥
ln 2/ln 3), Lemma 22 (a Sturmian word lifts onto a word above it by
01 → 10 replacements), Lemma 23 (liminf > ln 2/ln 3 gives an existing
Φ_R(v) < −1), Lemma 24 (the trajectory of ζ = Φ_R(v) has pairwise
distinct elements), Lemma 25 (the orbit of Φ_R(1c_α) is bounded between
Φ_R(0c_α) = 3Φ_R(1c_α) + 1 and Φ_R(1c_α)), Lemma 26 (liminf > ln 2/ln 3
gives accumulation points) and the proof on pages 29–30: in the case
liminf > ln 2/ln 3 the accumulation points give Φ_R(v) ∉ Q_odd and "From
(15) and (16) it follows that the 2-adic Φ(v) is aperiodic"; in the case
liminf < ln 2/ln 3, Monks–Yazinski's theorem gives Φ(v) ∉ Q_odd.
Sections 4–5 ("Basic facts in a new form", Lemmas 1–12, pages 20–23;
"Auxiliary results", Lemmas 13–18, pages 23–26) were not read except for
Lemma 18, and Section 7 ("The word 1c_v associated to v", Lemmas 27–31,
pages 30–33) and Sections 8–14 (Lemmas 32–58, pages 33–50: "Infinite
cycles", "Upper and lower limits of Sturmian trajectories", "Terms of
−Φ_R(1c_α)", "Pseudo Trajectories over 1c_α", "A sufficient condition
for the existence of Φ_R(1c_v)", "Proof of Result 6", "Lemmas concerning
Example 6") were not read.

The corpus carries the manuscript at manuscript standing and imports
nothing from it.
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|L528's lopez_stoll_criticality_import route]]
(dead) posed an audit-then-import of Theorem 1, corrected its own
quotation from a limit to the printed lower limit, read this file, and
recorded the proof's break at the passage from Φ_R(v) ∉ Q_odd to the
aperiodicity of Φ(v) through (15) and (16), quoting page 29 and the page-7
sentence above; both quotations match the print.
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|L528's gap_b_parity_bit_event route]],
section (T15), refutes with witnesses of its own the displayed auxiliary
statement it calls "Result 1"; the statement it quotes is the print's
Result 4 (page 15), the print's Result 1 being the Sturmian-word
statement on page 12, and the "auxiliary lemma that supplies
distinctness of the pseudo-orbit terms" is Lemma 24. Its evidence script
replays Example 1's value −65/27 and Example 2's residues as convention
fixtures, which agree with pages 5 and 7–8.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|L528's published_frontier_baseline lead]]
lists Theorem 1 as the unpublished, unaudited row above the published
lim inf bound, paraphrasing it as "lim h/ℓ exists and = log₃2"; the print
asserts a lower limit, not the existence of a limit, as the
criticality-import route already records. The published half of the
chain is Monks–Yazinski's Theorem 2.7 b, from the paper carded at
[[library/monks_yazinski_2004_autoconjugacy/_index|Monks–Yazinski (2004)]],
and Lagarias's relation (2.31) is in the survey carded at
[[library/lagarias_1985_generalizations/_index|Lagarias (1985)]], which
records it at claims-checked grade (printed page 16, introduced on page
15 by "it can be proved that", no proof printed); whether the
Monks–Yazinski card extracts Theorem 2.7 b is not asserted here.

**Read status: claims checked.** Theorem 1 with displays (12)–(14)
(page 6), displays (15)–(16) with their surrounding text (pages 7–8),
Result 4 (page 15), and Lemmas 23, 24 and 26 with the proof of Theorem 1
(pages 27–29) were read clause by clause on the page images; Examples
1–2 (pages 5, 7–8) and Lemmas 18–22 and 25 in the text layer. No proof
is verified here; this card does not adjudicate the corpus's refutation
of the proof, and Sections 4–5 (except Lemma 18) and 7–14 were not
read.

## Extracted results

- [[library/lopez_stoll_2021_divergent_rational_orbits/theorem_1|Theorem 1: the lower limit of h/ℓ on a divergent Q_odd trajectory]].
- [[library/lopez_stoll_2021_divergent_rational_orbits/result_4|Result 4: existence and irrationality of Φ_R(v) above criticality]].
