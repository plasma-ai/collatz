---
name: library/chim_2025_jnt
title: "Chim (2025): lower bounds for linear forms in two p-adic logarithms"
desc: |
  Kwok Chi Chim (2025), J. Number Theory 266: explicit lower bounds for
  linear forms in two p-adic logarithms, read by one open lead as a
  per-prime cap v_p(2^A − 3^K) ≤ C(p) log max(A, K) and named by three
  routes and a lead as the log B sharpening of Bugeaud–Laurent's
  constants. Theorem 2.1 (pages 298–299), behind those readings, is
  claims checked with its setup: the exponents enter through one
  logarithm, matching the lead's shape and not the mixed_exponent
  route's log A log K. Proofs unread.
tags: []
sources: []
license: CC-BY-NC-ND-4.0
created: 2026-09-09T20:24:11Z
updated: 2026-09-22T09:30:58Z
---

# Chim (2025): lower bounds for linear forms in two p-adic logarithms

[[library/_index|..]]

[[library/chim_2025_jnt/chim_2025_jnt.pdf|chim_2025_jnt.pdf]]: ...

***

## Source and access

Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
Journal of Number Theory **266** (2025), 295–349. DOI
[10.1016/j.jnt.2024.07.012](https://doi.org/10.1016/j.jnt.2024.07.012)
(Crossref, which dates the issue January 2025 and records the article
identifier PII S0022314X24001793; the corpus prints the same volume and
pages). The "Chim thesis (TU Graz)" that the
dlog_linear_forms_trichotomy route names as a transcription carrier of
Yu's 2007 theorem (see
[[library/yu_2007_padic_logarithmic_forms_iii/_index|Yu (2007)]]) is a
different document and is not this paper.

The publisher's PDF is held: fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0022314X24001793/pdfft`
(the article's PDF link on ScienceDirect, whose per-request query string
is not recorded). It has 55 PDF pages carrying
the printed pages 295–349, with a text layer; the first page prints the
running head "Journal of Number Theory 266 (2025) 295–349", the author's
affiliation at the Institute of Analysis and Number Theory, Graz
University of Technology, the dates "Received 18 September 2019, Received
in revised form 30 June 2024, Accepted 30 July 2024, Available online 21
August 2024", "Communicated by L. Smajlovic", and "© 2024 The Author.
Published by Elsevier Inc. This is an open access article under the CC
BY-NC-ND license", the printed link
http://creativecommons.org/licenses/by-nc-nd/4.0/ naming the version. Held
as [chim_2025_jnt.pdf](chim_2025_jnt.pdf): 973,560 bytes, SHA-256
`0758cd477b184493b94d33d6b3db2012a4fb4c703957c35187d59377bbe81188`.

## Digest and reading status

The paper bounds from below, with explicit constants, the p-adic
distance |Λ|_p = |α_1^{b_1} − α_2^{b_2}|_p between powers of two
algebraic numbers, the bound stated as an explicit upper bound on
v_p(Λ), for α_1, α_2 algebraic over Q regarded in an algebraic closure
of Q_p and b_1, b_2 positive rational integers (abstract, page 295;
setting, page 297). It is the p-adic counterpart of Gouillon's 2006
complex two-log bounds by interpolation determinants, and its point
against
[[library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
1996]] is the dependence on the exponents: a single logarithm of the
exponent quantity where Bugeaud–Laurent have its square. The
introduction (page 297) calls the main theorem's H the analogue of
the abstract's log B. The main statement is Theorem 2.1
(pages 298–299), derived in Sections 8–9 (pages 333–345) from a Main
Proposition (pages 300–301) whose parameter choices also yield the
variants of Section 10 (pages 345–348). The PDF page is the printed
page less 294.

**Setting (pages 297–298).** p is a prime; v_p is the valuation on an
algebraic closure of Q_p normalized by v_p(p) = 1, and
|x|_p = p^{−v_p(x)}; h is the absolute logarithmic height. K_v =
Q_p(α_1, α_2) has ramification index e and residue degree f over Q_p;
κ ≥ 0 is the integer with p^{κ−1} ≤ 2e/(p − 1) < p^κ (display (2.1));
D = [Q(α_1, α_2) : Q]/f. The standing hypothesis (2.2), assumed for the
rest of the paper, is v_p(α_1) = v_p(α_2) = 0, so both are units of K_v;
g is the least positive integer with α_1^g and α_2^g both principal
units (2.3), and it divides p^f − 1. A_1, A_2 > 1 are real numbers with
log A_i ≥ max{h(α_i), log p / D}, and
b' = b_1/(D log A_2) + b_2/(D log A_1). The normalization v_p(p) = 1,
the unit hypothesis (2.2), the positive b_i, the floor on log A_i, b'
and g are Bugeaud–Laurent's conventions as the sibling card lists
them; e, f, κ with (2.1), and D are read from Chim's page 298.

**Theorem 2.1 (statement page 298, displays (2.4)–(2.7) page 299).**
Under the setting above, if α_1 and α_2 are multiplicatively
independent, then (2.4)

    v_p(Λ) < C · (p/(p − 1)) · g D^4 / (log p)^3
             · (Z_1 log p / (2D) + 4.85 + log D) · H · log A_1 log A_2,

with the strict inequality of the print, where by (2.5) the pair
(C, Z_1) is (4250, 4) for p = 2; (4650, 3) for p = 3, and for p = 5
with e ≥ 2; (5500 (p − 2)/p, 3/2) for p ≥ 5 with e = 1; and (20650, 1)
for p ≥ 7 with e ≥ 2; and by (2.6)

    H = max{ log b' + log log p, 1000 log p / D,
             180 · (Z_1 log p / (2D) + 4.85 + log D) · log p }.

Display (2.7) lets the four rows of (2.5) be indexed instead by κ ≥ 2;
κ = 1; κ = 0 with e = 1; κ = 0 with e ≥ 2, the print saying the
deduction is the same for each scenario of (2.5) and its counterpart
in (2.7) (Section 8.2, at (8.22), through (2.1)); the two
classifications do not name the same scenarios (p = 5 with e = 10 has
κ = 2 by (2.1), the first row of (2.7) but the second of (2.5)). The
remarks on page 299 add that g ≤ p^f − 1, that the floors 1000 and 180
in H trade against C (with 500 and 90 the four values of C become
4690, 4970, 5650 (p − 2)/p and 21250), and the author's own comparison
with Bugeaud–Laurent's Théorème 3: their constant is much smaller and
their dependence on log p slightly better, the gain here being H in
place of H², which the print calls "the best possible" (page 299). The
exponents b_1, b_2 enter (2.4) only through H, and within H only
through its first term log b' + log log p; the other two terms depend
on p, D and Z_1 alone. The one product of two logarithms in (2.4),
log A_1 log A_2, is in the height parameters of α_1 and α_2, not in the
exponents.

**Main Proposition and variants.** The Main Proposition (page 301,
with its parameters and conditions (2.9)–(2.15) on pages 300–301)
gives |Λ|_p > p^{−(V + u)} under a parameter inequality (2.16); it was
read as framing only, is consumed by no page, and is not restated
here. Section 10 (pages 345–348) states a template of Theorem 2.1 in
which (x_1, x_2, x_3) replace (1000, 180, 4.85) in H, x_3 replaces
4.85 in the bound's bracket as well, and a constant C_2 replaces C in
the bound (pages 347–348), and Table 1 (pages 346–347)
lists (x_1, x_2, x_3, C_0, C_1, C_2) rows in the same four case blocks
(with C_2 = ((p − 2)/p) C'_2 in the p ≥ 5, e = 1 block). The template
was read on the page image; the table's entries were not checked and
no page consumes them.

**Consumers and the print.** No consumer consumes a numbered statement;
each reads the paper for its exponent dependence or its constants, and
Theorem 2.1 is the statement behind every such reading, which four of
the five consumers now name by number and page as the statement this
card checked (f1_endclass_two_log_floor names none). The card records
each reading against the print.

[[research/wall/adelic/halo_law_l219/leads/chim_wild_prime_cap/_index|L219's
chim_wild_prime_cap lead]] (open, tier-0 lead material) reads the
paper at the pair (2, 3), from the abstract, as an effective per-prime
cap v_p(2^A − 3^K) ≤ C(p) log max(A, K) for every wild prime p ≥ 5,
and sets as its upgrade the extraction of the (2, 3)-specialized
constants and their test against the corpus's witnesses before any
door consumes it. Against the print: with α_1 = 2 and α_2 = 3 the
standing hypothesis (2.2) is exactly p ∉ {2, 3}, the lead's "wild
prime p ≥ 5"; 2 and 3 are multiplicatively independent; K_v = Q_p, so
e = f = 1 and D = 1, and (2.1) gives κ = 0, placing the pair in the row
C = 5500 (p − 2)/p, Z_1 = 3/2 (the row (2.7) labels κ = 0, e = 1). The
exponents enter only through the single logarithm log b' in H, so the
print's dependence on the exponents has the lead's single-logarithm
shape once log b' + log log p is the largest term of H; below that
threshold H is one of two terms depending on p alone, a floor the
lead's shape does not show. The numerical C(p) and the witness test
are the lead's owed upgrade and are not carried out here.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/_index|mixed_exponent_prime_frontier]]
names "the Chim 2025 refinement line" beside Bugeaud–Laurent among
two-variable p-adic caps of the shape C(p) · log A · log K and poses a
constants audit. Against the print: Theorem 2.1 has no product of two
logarithms of the exponents; its only such product, log A_1 log A_2,
is in the heights of α_1 and α_2, and the exponents enter through the
single logarithm in H. The route's product shape is not the shape of
Theorem 2.1. The route now records the difference itself: neither its
product nor the lead's single logarithm was taken from the print, and
Theorem 2.1's exponents enter only through log b' inside H; what the
route attributes jointly to Bugeaud–Laurent is a matter for that card.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/center_gate_descent_transfer/_index|center_gate_descent_transfer]]
states Bugeaud–Laurent's Corollary 1 at (p; α_1, α_2) = (3; 2, m) as a
bound on ν_3(m · 2^s ∓ 1) with a factor B², without defining B, "with
the sharpening of Chim", which it now describes as H where
Bugeaud–Laurent have H², "so with this display's B the gain is from B²
to B, not to log B", the sharpening "stated flatly here";
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|prime_power_conductor_frontier]]
displays the same bound with B = max{log(s/h′(m)) + 0.5, 10.99}.
Against the print: p = 3 is within Theorem 2.1 (the row C = 4650,
Z_1 = 3; κ = 1 by (2.1) at e = 1), under (2.2), which requires 3 ∤ m,
and under multiplicative independence of 2 and m, which excludes m a
power of 2 (a line
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|prime_power_conductor_frontier]]
handles separately by lifting the exponent). The print's sharpening is
H in place of H²: a single logarithm of the exponent quantity in place
of its square. A notation caution about two records: the abstract's B
is "a quantity depending on b_1 and b_2" (page 295), of the exponents'
size, and the sharpening is (log B)² to log B in that B; the B
that prime_power_conductor_frontier defines for the display the two
records share is already a logarithm of the exponent, so in that
notation the print's improvement reads B² to a quantity of the size
of B, not to log B. Both records now carry the caution:
prime_power_conductor_frontier says the paper "sharpens B² toward B",
Theorem 2.1 (page 299) stating H where Bugeaud–Laurent have H², so
that with the display's B the gain is to the size of B, not to log B.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/f1_endclass_two_log_floor/_index|f1_endclass_two_log_floor]]
composes the same corollary "with Chim 2025's explicit constants
claimed as the modern form", records that the sharpening was not
walked and stays owed, and displays a floor whose exponent carries the
squared logarithm (log 3K)². Against the print: the constants are
explicit, (2.4)–(2.6) with the Table 1 variants; "modern form" is
right about the exponent dependence and is not a claim the print makes
about the size of its constant, which the print's own comparison
(page 299) calls much larger than Bugeaud–Laurent's; the route's
squared-logarithm display is the older shape, consistent with its
statement that the sharpening is owed.

The directory pages of L219's adelic wall, of the L526 and L528 route
indexes and of the L568 leads, and the research leads index, repeat
these summaries. On the shelves,
[[library/korobov_1972_sbornik/_index|Korobov (1972)]] names this
paper as the sharpening of Bugeaud–Laurent, consistent with the
H-for-H² claim; the linear-forms shelf row carries the card's read
status.
The "Chim thesis (TU Graz)" named by the dlog_linear_forms_trichotomy
route and by the Yu (2007) and Pink–Ziegler cards is a different
document, not held, and none of those pages consumes this paper.

**Read status: claims checked** for Theorem 2.1 (statement page 298,
displays (2.4)–(2.7) and the remarks of page 299) together with the
Section 2 setting it depends on (pages 297–298: Λ, h, e, f, κ and
(2.1), D, (2.2), g and (2.3), A_1, A_2 and b'), read clause by clause
on the page images of printed pages 298–299 (PDF pages 4–5) and the
text layer of pages 295 and 297 (PDF pages 1 and 3), with the abstract
and the introduction's closing paragraph read on the text layer. The
Main Proposition (pages 300–301) and Section 10's template and Table 1
block headings (pages 345–348) were read on the page images of 301,
347 and 348 and the text layer of 300, 345 and 346 as framing; no page
consumes them and they take no grade. **Unread:** the proofs
(Sections 3–9, pages 302–345), the Main Proposition's proof, and the
entries of Table 1. No proof grade is claimed; the (2, 3) constants
and the consumers' specializations are not checked here.

## Extracted result

None as a result page: Theorem 2.1 (pages 298–299) is restated in the
digest above at claims-checked standing, the consumers name it only as
the statement this card checked and consume no numbered statement, and
no page consumes the theorem at a strength that needs a canonical
result page.
