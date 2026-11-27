---
name: eliahou_1993_lower_bounds_cycle_lengths
title: "Eliahou (1993): The 3x+1 problem: new lower bounds on nontrivial cycle lengths"
desc: |
  S. Eliahou (1993), Discrete Math. 118, 45–56: the product of (3 + 1/n)
  over a cycle's odd elements is 2 to its length (Lemma 2.2), which with
  the upper convergents of log2 3 (Theorem 3.2, Tables 1–2) shows that a
  nontrivial cycle of the shortcut map with minimum above 2^40 has at
  least 17,087,915 elements (Theorem 1.1). L46's ladder-exact floors at
  2^68 and 2^71 coincide with its Table 2 row (21, 1), and L271's cycle
  pricing restates Lemma 2.2. PDF read; claims checked, proofs not
  verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:06Z
updated: 2026-11-25T05:13:14Z
---

# Eliahou (1993): The 3x+1 problem: new lower bounds on nontrivial cycle lengths

[[_index|..]]

***

## Source and access

Shalom Eliahou, *The 3x+1 problem: new lower bounds on nontrivial cycle
lengths*, Discrete Mathematics **118** (1993), no. 1–3, 45–56 (received 20
August 1991, revised 19 November 1991). DOI
[10.1016/0012-365X(93)90052-U](https://doi.org/10.1016/0012-365X(93)90052-U).
The file read is the publisher's PDF, fetched from the article's page on
ScienceDirect,
`https://www.sciencedirect.com/science/article/pii/0012365X9390052U`. It is a
scan of the print captured in 2001 (the file's metadata names Acrobat Capture):
12 PDF pages carrying printed pages 45–56, with no cover sheet and an OCR text
layer that reads the prose and garbles subscripts, displays and table entries,
so displays and tables were read on the page images. Its pages carry no
download stamp. The foot of printed page 45 prints "0012-365X/93/$06.00 ©
1993—Elsevier Science Publishers B.V. All rights reserved" (page 45). The
Crossref record for the DOI (read 2026-10-18) names, for the version of
record, Elsevier's open-archive user license
(https://www.elsevier.com/open-access/userlicense/1.0/) from 17 July 2013,
and Elsevier's text-and-data-mining license; neither is a Creative Commons
license, and free reading in the open archive is not an open license. The
article's page on ScienceDirect could not be read on 2026-10-18 (it answered
HTTP 403). The printed notice gives the term reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 45–56 are file pages 1–12 (printed page = file page + 44); every
page number below is a printed page. The paper works with the shortcut map
T(n) = n/2 for even n and (3n + 1)/2 for odd n on the positive integers. A set
Ω of positive integers is a cycle of length k = Card Ω when T^(k)(x) = x for
every x in Ω, and the cycle {1, 2} is the trivial one (page 45). The method has
two steps: a product identity pins the ratio of a cycle's length to its number
of odd elements just above log2 3, and the one-sided rational approximation of
log2 3 then gives the least lengths a cycle with a given minimum can have.

**The cycle constraint (pages 46–48).** Lemma 2.2 (page 46): for a cycle Ω
with odd part Ω_1 and k = Card Ω, the product of (3 + n^{-1}) over n in Ω_1 is
2^k; the proof multiplies T(n)/n around the cycle (page 47). A note added in
proof (page 56) records that the identity also appears in B. Thwaites, "My
conjecture", Bull. Inst. Math. Appl. 21, 35–41. Theorem 2.1 (page 46): with
M = max Ω and m = min Ω,
log2(3 + M^{-1}) < Card Ω / Card Ω_1 ≤ log2(3 + m^{-1}), with the sharper
right bound log2(3 + μ), μ the mean of n^{-1} over Ω_1, which the proof draws
from the arithmetic–geometric mean inequality (page 47); a remark credited to
R. Bacher gives μ ≤ (8/9) m^{-1} when m > 1 (pages 47–48). K(m) and L(m) are
the least positive k, and the least positive l, for which
log2 3 < k/l ≤ log2(3 + m^{-1}) has a solution, display (2.1); both are
nondecreasing in m. Corollary 2.3 (page 48): Card Ω ≥ K(min Ω) and
Card Ω_1 ≥ L(min Ω). A remark on the same page carries the second bound to the
odd-to-odd map T'(n) = (3n + 1)/2^{r(n)}, whose orbit of an odd number is the
odd part of its T-orbit.

**Rational approximation (pages 49–52).** For irrational θ > 0 and
θ < θ' < [θ] + 1 the paper asks for the least numerator and the least
denominator of a fraction in (θ, θ'] (page 49). Lemma 3.1 (page 49): a
fraction x/y with y > 0 strictly between the two fractions p/q < p'/q' of a
Farey pair (pq' − p'q = ±1) is (ap + bp')/(aq + bq') for positive integers a
and b. With the principal convergents p_n/q_n of θ, displays (3.2)–(3.5)
(page 51), the upper convergents are
p_{n,i}/q_{n,i} = (p_n + i p_{n+1})/(q_n + i q_{n+1}) for odd n ≥ −1 and
0 ≤ i ≤ a_{n+2} − 1, which decrease to θ, consecutive ones forming Farey pairs
(3.6)–(3.7) (page 51). Theorem 3.2 (page 52): if k/l lies in (θ, θ'] with k or
l minimal, then k/l is the largest upper convergent not exceeding θ', so one
upper convergent p_{n,i}/q_{n,i} realizes both minima.

**The bound (pages 52–56).** Table 1 (page 53) lists a_n, p_n, q_n and
p_n/q_n − θ for θ = log2 3 and n = 0, ..., 35; Table 2 (page 54) lists the
upper convergents from (9, 0) to (29, 0) with δ(n, i) = p_{n,i}/q_{n,i} − θ
and the transition points tr(n, i), computed by the page-55 formula
tr(n, i) = [1/(3(2^{δ(n,i)} − 1))] + 1. As tabulated and used, tr(n, i) is
the least m at which the convergent (n, i) no longer satisfies (2.1), so K(m)
equals p_{n,i} from the preceding transition point up to tr(n, i) − 1: page 55
reads K(2^39) = p_{13,0} = 301994 and K(2^40) = K(2^48) = p_{15,0} = 17087915
from tr(13, 0) ≈ 1.79 × 2^39 and tr(15, 0) ≈ 1.04 × 2^48. The verbal
definition on page 54, "the least integer m such that K(m) equals p_{n,i}"
(page 54), contradicts that use; the formula, the table and the page-55
readings agree with one another. Theorem 1.1 (stated page 46, proved pages
55–56): a nontrivial cycle Ω of T with min Ω > 2^40 has
Card Ω = 301994a + 17087915b + 85137581c for nonnegative integers a, b, c with
b > 0 and ac = 0, so the least admissible lengths are 17,087,915, 17,389,909
and 17,691,903. The coefficients are p_13, p_15 and p_16 of Table 1; the proof
places Card Ω/Card Ω_1 in (θ, log2(3 + 2^{−40})], inside
(p_16/q_16, p_13/q_13), and applies Lemma 3.1 to the Farey pairs
(p_16/q_16, p_15/q_15) and (p_15/q_15, p_13/q_13). The hypothesis
min Ω > 2^40 is N. Yoneda's computer verification to 2^40, which the paper
cites through Lagarias (1985) and does not prove (page 45); the abstract
states the 17,087,915 bound without naming it. Page 55 adds that verification
to 2^49 would raise the bound to 102,225,496 and to 2^52 to 187,363,077, and
page 56 gives K(2^1000) = p_293, about 1.05 × 2^500.

The partial quotients of Table 1, its p_13, p_15 and p_16, every p_{n,i} and
q_{n,i} of Table 2 and the K values read on page 55 were recomputed from the
continued fraction of log2 3 for this reading (no evidence is retained); all
agree, and the printed two-digit mantissas of δ(n, i) and tr(n, i) agree once
read as truncated rather than rounded (tr(21, 1) is 1.8459... × 2^71, printed
1.84 × 2^71).

**How the consumers use it.** No corpus proof consumes a statement of this
paper. [[../wiki/theory/g0_cycles/L46_records_are_rungs/_index|L46's
ladder-exact cycle-length floor]] calls itself the ladder-exact form of the
Eliahou-style bounds, with the comparison consistency-only. The print bears
that out at the numbers: L46's rungs r = q_j + t q_{j+1} (odd j,
0 ≤ t ≤ a_{j+2} − 1) with companion numerators n_min(r) are the upper
convergents (p_{n,i}, q_{n,i}) of page 51, its dead test for an odd-step count
k at a floor V is the failure of (2.1) with l = k at m = V, and by Corollary
2.3 and Table 2 every m with
tr(21, 0) ≤ m < tr(21, 1) (printed 1.46 × 2^67 and 1.84 × 2^71) has
K(m) = p_{21,1} = 114,208,327,604 and L(m) = q_{21,1} = 72,057,431,991, which
are L46's T7 floors n_min(R*) and R* at V = 2^68 and V = 2^71. L46's
minimal killing floor of about 2^71.88 is tr(21, 1), and its 2^75 − 1 floor
raise falls between tr(21, 1) and tr(23, 0) ≈ 1.35 × 2^75, where
L(m) = q_{23,0} = q_23 closes L46's silent block. The cycle-length lower
bound that the
[[../wiki/problems/collatz/no_nontrivial_cycles/_index|no-nontrivial-cycles
problem page]] and the
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|L83
ccchallenge_pipeline lead]] name is Theorem 1.1's. L271's Corollary B
multiplies the step identities of a T_c-cycle into 2^E/3^r = ∏(1 + c/(3x_j));
at c = +1 this is Lemma 2.2 with E = Card Ω, and the floor-to-length pipeline
it calls Eliahou-type is Theorem 2.1 with Corollary 2.3; the depth-indexed
factor bounds and the c = −1 case are the corpus's own.
[[rozier_2017_lower_bound_hypothesis/lemma_2_5|Rozier's Lemma 2.5]]
generalizes Lemma 2.2 to the first j iterates, as its page records. The
remaining citations name a genre:
[[../wiki/theory/g1_tower/L379_break_rewrite_dissolved/_proof|L379's proof]]
lists Eliahou with Steiner and Simons–de Weger under a
"telescope-plus-irrationality-measure" mechanism, but this paper uses no
irrationality measure: its approximation input is the explicit continued
fraction of log2 3 over a finite range.

**Prospective consumers.**
[[../wiki/theory/g0_cycles/L46_records_are_rungs/_index|L46, whose T7
floors coincide with Table 2's row (21, 1)]];
[[../wiki/theory/g2_divergence/div/L271_taut_crash_absorption/_proof|L271's
Corollary B, the cycle-pricing identity at c = ±1]] and
[[../wiki/theory/g2_divergence/div/L271_taut_crash_absorption/row_form|L271's
row form, whose closed stratum reproduces the same pipeline]];
[[../wiki/theory/g1_tower/L379_break_rewrite_dissolved/_proof|L379's scope
section, naming the minimum-element bound as classical]];
[[../wiki/theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619's
open literature check on its budget cut]], which names Eliahou-style deviation
analyses beside the recorded frontier;
[[../wiki/problems/collatz/no_nontrivial_cycles/_index|the
no-nontrivial-cycles problem page]], which cites this card for the bound;
[[rozier_2017_lower_bound_hypothesis/lemma_2_5|Rozier's Lemma 2.5, which
generalizes Lemma 2.2]];
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|L83's
ccchallenge_pipeline lead, which tracks the paper's queued formal audit]],
with its row in [[../wiki/research/leads|the research leads catalog]]; and
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/cycle_lineage_prior_pass/_index|L580's
cycle_lineage_prior_pass lead]], which read the paper through
[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen–Hungerbühler
(1997)]], whose improved criterion gives the 102,225,496 of page 55 at a
smaller verification range. All are prospective or comparative: none puts a
statement of this paper on a proof path.

**Read status: claims checked** — Lemma 2.2, Theorem 2.1 and its sharper
right bound, the definitions of K and L with display (2.1) and Corollary 2.3
(pages 46–48); Lemma 3.1, the upper convergents (3.6)–(3.7) and Theorem 3.2
(pages 49–52); Table 2 and the transition-point formula with the page-55
readings of K (pages 54–55); and Theorem 1.1 with its hypothesis (pages 45–46
and 55–56), all read clause by clause on the page images, with the table
entries recomputed as recorded above. The short proofs of Lemma 2.2, Theorem
2.1, Lemma 3.1, Theorem 3.2 and Theorem 1.1 were read and raise no objection,
but no check of them is filed, so no proof is recorded as verified. Table 1's
remaining rows, Bacher's remark and the value of K(2^1000) were not checked.
This card extracts no result page.

## Outside formalization

The GitHub account tangentproofs, which names no person, publishes
[eliahou-collatz-bounds](https://github.com/tangentproofs/eliahou-collatz-bounds),
an MIT-licensed Lean development of this paper created 2026-04-09; its
README says that it was edited by Aristotle, Harmonic's AI system. It has no
tag or release. Read as text on 2026-11-25 on its default branch, whose
last commit is dated 2026-11-02, `results_eliahou_theorem_1_1` in
`Results.lean` states Theorem 1.1's linear form,
Card Ω = 301994a + 17087915b + 85137581c with a, b, c ≥ 0, b > 0 and
ac = 0, for an injectively indexed cycle of the shortcut map on the positive
integers whose least element exceeds 2^40, and `results_eliahou_bound` the
length bound 17,087,915 for any such cycle; the file also states forms of
Lemma 2.2, Theorem 2.1 and Lemma 3.1 that were not compared with the print.
That is an author reading, not a fidelity audit. Like the paper, the Lean
takes min Ω > 2^40 as a hypothesis and does not formalize the computation
behind it. The README states that no `native_decide` remains but reports
no axioms, and the trust page of the repository's own documentation
(`learn/pages/trust.md`) says that the repository runs no Lean build in
continuous integration and records no `#print axioms` output. The
`lean-toolchain` pins `leanprover/lean4:v4.28.0`, with Mathlib v4.28.0. The
advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states the affected
range as all Lean 4 versions up to and including v4.31.0, with nightlies
through 2026-07-27, and the fix as nightly-2026-07-29; v4.28.0 lies in that
range, so a check on it would not rule the defect out, and no sign of it was
looked for here. The development has not been built, replayed or audited:
these are the publisher's claims, reported and not counted, the read status
above is unchanged, and no corpus page consumes it.
