---
name: morse_hedlund_1940_sturmian_trajectories
title: "Morse–Hedlund (1940): Sturmian trajectories"
desc: |
  Morse–Hedlund (1940): the comparison (1-balance) condition on two-symbol
  cell-sequences; frequency and the irrational/skew/periodic trichotomy;
  representation by the mechanical sequences T(c, alpha), T'(c, alpha)
  (Theorem 5.3); n + 1 different n-chains for skew and irrational series,
  and for periodic ones below the period (Theorems 3.5-3.7); for irrational
  alpha the recurrency function R(n, alpha) = D_{nu+1} + D_nu + n - 1 for
  D_nu <= n < D_{nu+1} (Theorem 10.1 with (10.15) and (11.2)). The general
  complexity theorem is cited to the 1938 paper, not printed here.
tags: []
sources: []
license: unstated
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T22:28:32Z
---

# Morse–Hedlund (1940): Sturmian trajectories

[[_index|..]]

[[morse_hedlund_1940_sturmian_trajectories/morse_hedlund_1940_sturmian_trajectories.pdf|morse_hedlund_1940_sturmian_trajectories.pdf]]: ...

[[morse_hedlund_1940_sturmian_trajectories/theorem_10_1|theorem_10_1]]: Theorem 10.1 (page 32) with (10.15) and (11.2) (page 33): for
irrational frequency alpha, with D_nu the convergent denominators of
gamma = alpha/(1 + alpha), the recurrency function is
R(n, alpha) = D_{nu+1} + D_nu + n - 1 for D_nu <= n < D_{nu+1}; it
increases by one except at the denominators, where
R(D_nu, alpha) = D_{nu+1} + 2 D_nu - 1.

[[morse_hedlund_1940_sturmian_trajectories/theorem_3_3|theorem_3_3]]: Theorem 3.3 (page 9): a skew Sturmian series (rational frequency
q/p, not periodic) has cell-period p on the beam following the initial
cell and on the beam preceding the final cell of its critical p-chain;
the printed form of "skew words are ultimately periodic", for two-sided
cell-series.

[[morse_hedlund_1940_sturmian_trajectories/theorem_3_7|theorem_3_7]]: Theorem 3.7 (page 12): two irrational Sturmian trajectories of the
same frequency share, for each positive integer n, one set of
n-chains with exactly n + 1 members; the chain form of "one factor set
per irrational angle" and of complexity n + 1.

[[morse_hedlund_1940_sturmian_trajectories/theorem_5_3|theorem_5_3]]: Theorem 5.3 (page 19) with the mechanical sequences of Section 4
(page 13): T(c, alpha) and T'(c, alpha) are Sturmian series of
frequency alpha for every pole c, and a Sturmian series with
irrational frequency alpha is T(c, alpha) or T'(c, alpha) for at least
one c; the paper's frequency alpha is beta^{-1} = b's per cell, so the
corpus's slope is alpha/(1 + alpha).

[[morse_hedlund_1940_sturmian_trajectories/theorem_7_2|theorem_7_2]]: Theorem 7.2 (page 24): every Sturmian trajectory of irrational
frequency alpha is recurrent, and its recurrency function R(n, alpha)
depends on alpha alone; with Condition S (page 22), Theorem 7.1 and the
definition of R(n) (pages 23-24). The clause that makes the recurrence
window independent of the word.

***

## Source and access

Marston Morse and Gustav A. Hedlund, *Symbolic Dynamics II. Sturmian
Trajectories*, American Journal of Mathematics **62** (1940), no. 1,
1–42. DOI [10.2307/2371431](https://doi.org/10.2307/2371431) (Crossref,
which records the JSTOR issue label "1/4" and the first page 1). The
first page prints the title, "By Marston Morse and Gustav A. Hedlund"
and the footnote "*Received June 19, 1939."; the paper cites the
authors' *Symbolic Dynamics* (1938) as "SD" throughout.

Inspected copy: the 42 article pages (printed pages 1–42) of the
Internet Archive's microfilm digitization of the whole volume, item
[sim_american-journal-of-mathematics_1940_62](https://archive.org/details/sim_american-journal-of-mathematics_1940_62)
("American Journal of Mathematics 1940: Vol 62", Johns Hopkins
University Press; the article is PDF pages 3–44 of the 923-page volume
file). Those page objects were copied unchanged into a separate file of 42
pages. Held as
[morse_hedlund_1940_sturmian_trajectories.pdf](morse_hedlund_1940_sturmian_trajectories.pdf):
6,751,445 bytes. The volume file it was cut from is not held:
`sim_american-journal-of-mathematics_1940_62.pdf`, 147,303,911 bytes. The scan
carries an OCR text layer that garbles formulas and Greek letters; the
statements below were read on the page images except where the digest
records a text-layer reading. The pages read carry no printed usage notice.
The Crossref record carries no license field, and the publisher's
page could not be read on 2026-10-02 (DOI 10.2307/2371431); the term is
unstated.

Distinct from the companion paper
[[morse_hedlund_1938_symbolic_dynamics/_index|Morse–Hedlund (1938), Symbolic Dynamics]],
which this paper cites as SD and which prints the general complexity
theorem, and from the textbook carrier
[[lothaire_2002_algebraic_combinatorics_words/_index|Lothaire (2002), chapter 2]].

## Digest and reading status

Part I (§§ 2–6) classifies and represents Sturmian cell-sequences;
Part II (§§ 7–11) computes their recurrency function; § 12 (pages
40–42) connects them to the zeros of solutions of y″ + φ(x)y = 0.

**Setting (§ 2, page 3).** Sequences of two symbols a and b of the forms
(2.1) ⋯aB_{−1}aB_0aB_1a⋯ (a *cell-series*, two-sided), (2.2)′
aB_r aB_{r+1}a⋯ and (2.2)″ ⋯aB_{r−1}aB_r a (*cell-beams*, one-sided),
and (2.3) aB_r a⋯aB_s a, r ≤ s (a *chain*, finite), where B_n is a
finite, possibly empty, block of b's, the *cell* of index n; a chain
with n cells is an *n-chain*, and the number of b's in a chain is its
*b-length*. Condition C, the *comparison condition*: the b-lengths of
any two n-chains of X with the same n differ by at most one.
Cell-sequences satisfying it are called *Sturmian*. So "Sturmian" in
this paper means balanced (the corpus's 1-balanced) and includes the
periodic and skew cases below; the corpus's "Sturmian" is this paper's
irrational type. Theorem 2.1 (page 3): the b-lengths b_m, b_n of
arbitrary m- and n-chains of a Sturmian chain satisfy
n(b_m + 1) > m(b_n − 1) (2.4). Theorem 2.2 (page 4): for a Sturmian
beam or series, b_n/n tends to a finite limit α, the *frequency*;
β = 1/α is the *rotation number* (β = ∞ when α = 0). Theorem 2.3 (page
5) characterizes Sturmian cell-sequences by two one-sided-strict
inequalities (2.11)′, (2.11)″ on b_n in terms of a constant α ≥ 0 (read
on the text layer only, not transcribed).

**Classification (§ 3, pages 6–12).** A series or beam has *cell-period*
p if B_{i+p} = B_i (3.4). Theorem 3.1 (page 7): a periodic Sturmian
series or beam with rational frequency α = q/p, (q, p) = 1, has the
minimum cell-period p, and its b-lengths satisfy nα − 1 < b_n < nα + 1
(3.5), assuming each integral value in that range. Series with
irrational frequency are termed
*irrational* (page 8); Theorem 3.2 (page 8): their b-lengths satisfy
nα − 1 < b_n < nα + 1 (3.6), assuming each integral value in that
range. Series with rational frequency that are not periodic are termed
*skew* (page 8); in a skew series with frequency q/p exactly one
p-chain, the *critical chain*, has b-length different from q (page 9).
[[morse_hedlund_1940_sturmian_trajectories/theorem_3_3|Theorem 3.3]]
(page 9): the beam after the initial cell of the critical chain and the
beam before its final cell have cell-period p. Lemma 3.3 (page 11): for
a fixed constant α ≥ 0, the Sturmian chains satisfying (2.11)′
{respectively (2.11)″} include at most n + 1 different n-chains.
Theorem 3.5 (page 11): a periodic Sturmian series
or beam with frequency q/p, (q, p) = 1, contains n + 1 different
n-chains if 0 < n < p and p different n-chains if n ≥ p; two periodic
Sturmian series with the same frequency are similar (index shifts of
one another). Theorem 3.6 (page 12): a skew Sturmian series contains
n + 1 different n-chains for every positive integer n; two skew series
with the same frequency and critical chains of the same b-length are
similar; Corollary: a skew Sturmian series is symmetric.
[[morse_hedlund_1940_sturmian_trajectories/theorem_3_7|Theorem 3.7]]
(page 12): two irrational Sturmian trajectories of the same frequency
share, for each positive integer n, one set of n-chains with exactly
n + 1 members.
The proof of Theorem 3.5 takes the lower bound "at least n + 1
different n-chains" for n below the minimum cell-period from SD § 7
("the arguments given in SD concern blocks, but similar arguments apply
to chains", page 11), and the proofs of Theorems 3.6 and 3.7 (page 12)
use the same bound for non-periodic series without a further citation:
the general complexity theorem is invoked here, not printed.

**Mechanical sequences (§ 4, pages 13–17).** For α > 0 and real c, the
point set (4.0) ⋯, c − 2β, c − β, c, c + β, c + 2β, ⋯ (β = 1/α) has the
*pole* c; T(c, α) {T′(c, α)} is the cell-series whose i-th cell B_i
contains as many b's as there are points (4.0) in the interval
i ≤ x < i + 1 {i < x ≤ i + 1}. The b-length of an n-chain of T(c, α) or
T′(c, α) is s_n or s_n + 1, where n = s_nβ + r_n with 0 ≤ r_n < β (4.1);
hence T(c, α) and T′(c, α) are Sturmian series, with frequency α, for
every pole c (page 13). Theorem 4.1 (page 14): for irrational α,
T(c, α) and T(a, α) are identical if and only if c ≡ a mod β. The
rational case (pages 14–17, with Theorems 4.2–4.8 on pages 15–16, text
layer) introduces the skew mechanical series S(m, α) and S′(m, α).
Representation (§ 5,
pages 17–19): Theorem 5.1, a periodic Sturmian series with frequency α
is T(c, α) for a suitable c; Theorem 5.2, a skew one is S(n, α) or
S′(n, α) for a suitable integer n; Lemma 5.1 (page 18), an m-chain
whose n-chains satisfy nα − 1 < b_n < nα + 1 (5.1) for some α ≥ 0 has a
copy in T(c, α) for each value of c;
[[morse_hedlund_1940_sturmian_trajectories/theorem_5_3|Theorem 5.3]]
(page 19), a Sturmian series of irrational frequency α coincides with
T(c, α) or T′(c, α) for some real c. Continuations
(§ 6, pages 19–21): Theorem 6.1, each Sturmian chain admits aleph
continuations; Theorem 6.2, each Sturmian beam with irrational
frequency admits at least one and at most two Sturmian continuations,
identical with T(m, α) and T′(m, α) for a suitable integer m when there
are two; Theorem 6.3, a non-periodic Sturmian beam with rational
frequency admits a unique Sturmian continuation (skew, by its proof);
Theorem 6.4, a periodic Sturmian beam with rational frequency
q/p > 0 admits three dissimilar continuations, one periodic and two
skew with critical chains of different type (two when α = 0). Every
Sturmian series has a frequency, at least one pole and a type-index ±1
and "admits a mechanical continuation uniquely determined by these
numerical characteristics" (page 21).

**Trajectories and recurrence (§ 7, pages 21–24).** An I-trajectory is a
two-sided indexed sequence ⋯c_{−2}c_{−1}c_0c_1c_2⋯ of the symbols a, b
(7.1); a *trajectory* is a class of similar (shifted) I-trajectories.
Condition S (page 22): the a-lengths (b-lengths) of two m-blocks with
the same m differ by at most one; a trajectory whose blocks satisfy it
is a *Sturmian trajectory*. Theorem 7.1 (page 22): the trajectories
defined by Sturmian series satisfy Condition S and include all such
trajectories except the b-trajectories ⋯bbbbb⋯ (7.2) and ⋯bbabb⋯
(7.3). A trajectory Ω is *recurrent* if for every positive integer n
there is an integer m such that each m-block of Ω contains a copy of
every n-block of Ω; the least such m is the n-th *recurrency index*
R(n), and R(n) the *recurrency function* (pages 23–24, "cf. SD, p.
827"). A skew Sturmian trajectory is not recurrent (page 24).
[[morse_hedlund_1940_sturmian_trajectories/theorem_7_2|Theorem 7.2]]
(page 24): every Sturmian trajectory of irrational frequency α is
recurrent, and its recurrency function R(n, α) depends on α alone.

**The recurrency function (§§ 8–11, pages 24–40).** By (8.6) (page 26,
restated on page 28), R(n, α) is the chain recurrency function ρ(n, γ)
of a Sturmian trajectory with frequency γ = α(1 + α)^{−1}, the
trajectory whose derived trajectory (§ 8) has frequency α; Theorem 9.1
(page 27) gives
ρ(n, α) = E[l(n + 1, α), α] + n − 1 (9.1) through the ergodic function
E and the shortest-interval length l of the rotation by β on the
β-circle; Lemmas 10.0–10.3 (pages 29–32) evaluate these through the
convergents of the continued fraction.
[[morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Theorem 10.1]]
(page 32), under § 10's standing hypothesis that α is irrational (page
29): with C_ν/D_ν the convergents of γ = α(1 + α)^{−1}, R(n, α)
increases by unity from n − 1 to n except when n is a denominator D_ν,
where R(D_ν, α) = D_{ν+1} + 2D_ν − 1 (10.13); the proof's display
(10.15) reads R(n, α) = D_ν + D_{ν−1} + n − 1 for D_{ν−1} ≤ n < D_ν,
restated as (11.2) R(n, α) = D_{ν+1} + D_ν + n − 1 (D_ν ≤ n < D_{ν+1})
with 1 = D_0 ≤ D_1 < D_2 < ⋯ (11.1) on page 33. Theorem 10.2 (page 32,
proof on page 33): for irrational α, R(n, α) and R(n, 1/α) are identical,
and equal recurrency functions force α′ = α or α′ = α^{−1}. § 11 derives
(11.3) 2 + D_ν/(D_{ν+1} − 1) ≤ R(n, α)/n ≤ 2 + (D_{ν+1} − 1)/D_ν, the
sharpness of the constant 2 in lim inf R(n)/n ≥ 2 and the bound
R(n, α) < ((5 + √5)/2) n for the proper α (both summarized on page 2) and
the almost-all growth criterion of Theorem 11.5 (page 38; for φ
positive, non-decreasing on x ≥ 0 and unbounded, the lim sup of
R(n, α)/(n φ(log n)) is finite or infinite for almost all α according
as Σ 1/φ(n) converges or diverges, summarized on page 2) with its
Corollary 11.1 (page 39; the lim sup of R(n, α)/(n log n) is infinite
for almost all α) and Corollary 11.2 (page 40; for a > 1 the lim sup of
R(n, α)/(n (log n)^a) is zero for almost all α), and the rational-case
Theorem 11.6 (page 40), stated without proof; of § 11 only (11.1)–(11.3),
these four statements and the introduction's summary were read.

**Notation bookkeeping for the corpus.** The paper's frequency
α = lim b_n/n counts b's per cell, so α ranges over [0, ∞) and
β = 1/α; the density of the symbol b in the trajectory is
γ = α/(1 + α), which is the slope of the corpus's and Lothaire's
mechanical words (b ↦ 1, a ↦ 0), and the D_ν of Theorem 10.1 are the
convergent denominators of that slope. In the slope notation the
theorem reads: every factor of length n with q_m ≤ n < q_{m+1} occurs in
every window of length n + q_{m+1} + q_m − 1, the form the corpus cites.
R(n) is defined on two-sided trajectories (page 23); the corpus's
one-sided mechanical words are rays of the trajectories T(c, α), so the
same window bound covers their factors, a step the corpus takes without
comment. The bound (11.3) makes R(n, α)/n bounded exactly when the
partial quotients of γ are bounded; the paper does not assert linear
recurrence for every irrational α.

**Hooks.** Theory:
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
imports "Sturmian = 1-balanced aperiodic = mechanical with irrational
alpha (Morse-Hedlund)" (Theorems 5.3 and 7.1 with § 4, in the slope
normalization) and, as its classical occurrence input, the recurrence
window n + q_{m+1} + q_m − 1 for every word of the same angle (Theorem
10.1 through (11.2), with Theorem 7.2 for the independence of the word);
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof|L346's proof]]
cites the classification (a balanced word is ultimately periodic or
Sturmian; skew words are ultimately periodic) to "Morse–Hedlund /
Coven–Hedlund", with Lothaire's Theorem 2.1.5 as the textbook form —
here the trichotomy of § 3 with Theorems 3.1–3.3 and, for one-sided words,
Theorems 6.2–6.4, "skew" being this paper's own term (page 8);
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] flags the
same import as a literature import.
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_proof|its proof]] import
"a lower mechanical word of irrational slope is Sturmian — aperiodic
and 1-balanced — at every intercept (Morse-Hedlund / Lothaire)": § 4's
statement that T(c, α) is Sturmian for every pole c, with aperiodicity
of the irrational type from § 3 (a periodic series has rational
frequency); Lothaire's Lemma 2.1.14 is the textbook form.
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
and
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]
absorb their intercept quantifier through the same window, written
n + h_{m+1} + h_m − 1 "(Morse-Hedlund recurrence function)"; L583's
verification report and the original report preserved under
[[../wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's verification home]]
(`assets/original_report.md`) name "the complete classical
Morse–Hedlund recurrence theorem" as the alternative reading of that
step. Research:
[[../wiki/research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement]]
lists "Morse–Hedlund recurrence" among its spacing instruments by name
only. The research pages that credit Morse–Hedlund with p(n) ≥ n + 1
for aperiodic words consume the 1938 paper's Theorem 7.4, carded at
[[morse_hedlund_1938_symbolic_dynamics/_index|the SD card]];
this paper only invokes that theorem (pages 11–12). The recurrence
formula is also stated, as a known result of Morse and Hedlund with a
proof from the three distance and three gap theorems, as Theorem 11 of
the held survey
[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé (1998)]]
(author-copy pages 17–18: φ(n) = n − 1 + q_k + q_{k−1} for
q_{k−1} ≤ n < q_k).

**Read status: claims checked.** The definitions of § 2 and Theorem 2.1
(page 3), Theorem 2.2 (page 4), the definitions of irrational and skew
series with Theorem 3.2 (page 8), the critical chain and Theorem 3.3
(page 9), Lemma 3.3 and Theorem 3.5 with its citation of SD § 7 (page
11), Theorems 3.6 and 3.7 (page 12), the mechanical sequences of § 4
with (4.0)–(4.1) (page 13), Theorem 5.3 (page 19), Theorems 6.1–6.4
(pages 20–21), Condition S, Theorem 7.1, the recurrency function and
Theorem 7.2 (pages 22–24), Theorem 10.1 with (10.13)–(10.16) (page 32)
and (11.1)–(11.3) (page 33) were read clause by clause on the page
images, as were pages 1–2. Theorem 2.3, Lemma 3.1, Theorems 3.1 and
3.4, the rational-case theorems of § 4, Lemma 5.1, Theorems 5.1–5.2,
§§ 8–9 and Lemmas 10.0–10.3 with Theorem 10.2 were read on the OCR
text layer only; Theorem 11.5, Corollaries 11.1–11.2 and Theorem 11.6
(pages 38–40) were read on the page images for their labels and
statements only; §§ 11–12 beyond these were not read. No proof is
verified.

Disclosure: on 2026-10-07 two card-side readings were corrected, the
digest's account of (8.6), which now makes the trajectory of frequency
γ = α(1 + α)^{−1} the one whose derived trajectory has frequency α, and
the Theorem 5.3 page's correspondence, which now pairs the upper
mechanical word with T(c, α) and the lower with T′(c, α); a consumer's
reading of either can be revisited.

## Extracted results

- [[morse_hedlund_1940_sturmian_trajectories/theorem_3_3|Theorem 3.3: the structure of a skew Sturmian series]].
- [[morse_hedlund_1940_sturmian_trajectories/theorem_3_7|Theorem 3.7: one set of n + 1 n-chains per irrational frequency]].
- [[morse_hedlund_1940_sturmian_trajectories/theorem_5_3|Theorem 5.3: irrational Sturmian series are mechanical sequences]].
- [[morse_hedlund_1940_sturmian_trajectories/theorem_7_2|Theorem 7.2: irrational Sturmian trajectories are recurrent]].
- [[morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Theorem 10.1: the recurrency function R(n, α)]].
