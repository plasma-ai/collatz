---
name: sinai_2003_statistical_3x1_problem
title: "Sinai (2003): Statistical (3x+1) problem"
desc: |
  Ya. G. Sinai (2003), Comm. Pure Appl. Math. 56, 1016–1028, read in arXiv
  v2: the Structure Theorem (one arithmetic progression of starts prime to
  6 per valuation word and residue mod 6) and a central limit theorem for
  log T^m x_0 (Theorem 3.1). L135's sinai_structure_source lead wants the
  Structure Theorem for Part B's run-start separation; L192's
  rrw_extremal_shapes lead takes its scale from Theorem 3.1. PDF read;
  claims checked, proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:06Z
updated: 2026-10-19T07:38:05Z
---

# Sinai (2003): Statistical (3x+1) problem

[[_index|..]]

***

## Source and access

Ya. G. Sinai, *Statistical (3x+1) problem*, Communications on Pure and Applied
Mathematics **56** (2003), no. 7, 1016–1028, DOI
[10.1002/cpa.10084](https://doi.org/10.1002/cpa.10084); arXiv:math/0201102. The
first page's arXiv stamp reads `arXiv:math/0201102v2 [math.DS] 13 Jan 2003`, so
the file read is arXiv's PDF of version 2
(`https://arxiv.org/pdf/math/0201102v2`), 15 pages whose printed page numbers
1–15 are the file's pages. Its transcription starts at §1 and leaves out the
first page's title, author line and contents list. The journal print was not
compared: theorem labels and page numbers below are version 2's. Version 2's
acknowledgments say that J. Lagarias "found a serious gap in the previous
version of this paper" (page 3). The arXiv record carries no license field, so
arXiv's assumed license applies (arXiv:math/0201102), every other right
reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed page numbers are file pages. The paper studies the odd-to-odd map
Tx = (3x + 1)/2^k, k the exponent that leaves the quotient odd, on the set Π
(printed as a box symbol) of positive integers prime to 6, with x = 1 its fixed
point (page 1). It writes Π = {1} ∪ Π^{+1} ∪ Π^{−1} with
Π^{±1} = {6p ± 1 : p > 0}, and T^(k) for the branch that divides 3x + 1 by
exactly 2^k (page 2).

**The Structure Theorem (stated page 2, proved pages 3–8).** For a valuation
word (k_1, ..., k_m) with every k_j ≥ 1 and a sign ε_m = ±1, the x ∈ Π^{ε_m}
to which T^(k_1), ..., T^(k_m) can be applied in turn form the arithmetic
progression Σ^{(k_1,...,k_m,ε_m)} = {6(2^{k_1+...+k_m} p + q_m) + ε_m} for
some q_m with 1 ≤ q_m ≤ 2^{k_1+...+k_m}; the m steps map it onto
{6(3^m p + r_m) + δ_m} for some r_m with 1 ≤ r_m ≤ 3^m and δ_m = ±1, all
three depending only on the word and ε_m; and for each p > 0 the point with
parameter p maps to the point with the same parameter p (page 2). The proof is
an induction on m (pages 3–8). It shows that the sign is fixed by the last
exponent, δ_1 ≡ 2^{k_1} (mod 3), display (2.2) (page 4), and in general
2^{k_{m+1}} ≡ δ_{m+1} (mod 3), display (2.9) (page 7). Page 2 credits
A. Kontorovich with a shorter proof (see
[[kontorovich_sinai_2002_structure_theorem_dgh_maps/_index|Kontorovich–Sinai
(2002)]], whose Theorem 1.2 states the same result with ε ∈ {1, 5},
0 ≤ q < 2^{k_1+...+k_m}, 0 ≤ r < 3^m and p ≥ 0).

The printed ranges are boundary conventions that the proof does not keep
uniformly, and its case computations for ε = −1 (pages 4–5) carry slips. They
switch between the coordinates x = 6p − 1 and x = 6p' + 5 (p' = p − 1). The
case k_1 = 1 is computed in the second and labelled q(2, −1) = 1,
r(2, −1) = 3, where the theorem's own form 6(2p + q) − 1 has q = 2 (least
element 11, image 17); the case k_1 = 2, printed q(2, −1) = 3, r(2, −1) = 2,
is in the first (least element 17, image 13). At k_1 = 4 the proof sets aside
x = 5, whose image T(5) = 1 lies outside Π^{±1}, and renormalizes to
q_1(4, −1) = 2^4, r_1(4, −1) = 3 with p ≥ 0 (page 5), so the progression it
proves for that word omits a point of Π^{−1} to which T^(4) applies. The
equation that opens the case k_1 > 1, "9p − 2 = 2^{k_1−1}(6t + δ_1)" (page 5),
matches neither coordinate. None of this touches the single-progression form,
which the Kontorovich–Sinai statement carries without exceptions.

**The central limit theorem (pages 2–3, 8–9).** With x_m = T^m x_0 and
z_m = ln(x_m/x_0), page 2 sets ω(m/M) = (z_m + m(2 ln 2 − ln 3))/√M for
1 ≤ m ≤ M and states, as Theorem 3.1, that for M = 2^n → ∞ the joint law of
ω(τ_1), ..., ω(τ_s) at fixed dyadic times, under natural density over x_0,
tends to that of a Wiener process with zero drift and some diffusion constant
σ > 0; the sentence defining the density reads "the density of this set wrt
?? provided that the density exists" (page 2), an unresolved reference. Page 3
says Section 3 proves the case s = 1 and that the "General case can be
obtained in a similar way" (page 3). Theorem 3.1 as proved (page 8): the
relative density in Π of the x_0 with
a ≤ (z_m + m(2 ln 2 − ln 3))/√(σm) ≤ b tends, as m → ∞, to the standard
normal mass of [a, b]. The proof rests on display (3.1) (page 8): each
progression Σ^{(k_1,...,k_m,ε_m)} has relative density 2^{−(k_1+...+k_m+1)},
so under density the k_j are independent with geometric law of parameter 1/2
(page 9). Page 9 writes z_m with its sign reversed (it is
m ln 3 − (k_1 + ... + k_m) ln 2 + o(1)); the limit law is symmetric, so the
conclusion stands. The print does not compute σ.

**The image residues (pages 9–15).** Section 4 (pages 9–11) treats the pairs
(r_j, δ_j), 1 ≤ j ≤ m, as a walk ending at (r_m, δ_m), with the constraints
(4.1), (4.4) and (4.6′)–(4.6″) on the exponents and the backward system (4.7).
Section 5 (pages 11–15) studies the preimage sets Φ_m^{−1}(r_m, δ_m) under
the geometric law: with ρ_m = r_m/3^m and κ_m = q_m 2^{−(k_1+...+k_m)}, display
(5.5) gives ρ_m − κ_m = O(3^{−m}) in probability (page 12), and Theorem 5.1
(page 13) bounds the entropy of the partition by (r_m, δ_m):
H_m ≥ m ln 3 − (2γ_0 + 7) ln m, γ_0 > 0 a constant with
P{|θ_m| > m^{γ_0}} ≤ 1/m (page 13). Page 15 conjectures H_m ≥ m ln 3 − const.

**How the consumers use it.**
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source/_index|L135's
sinai_structure_source lead]] describes the Structure Theorem as the set of x
in Π^ε realizing a valuation word (k_1, ..., k_m) being one progression
{6(2^{k_1+...+k_m} p + q_m) + ε_m} with image {6(3^m p + r_m) + δ_m} at the
same p, on the positive integers prime to 6. That matches page 2 clause by
clause, and the lead's domain and convention cautions match the print: its T
is the accelerated map (the corpus's Syr, not the corpus's T), and its domain
is the positive integers prime to 6. The print states no
specialization to the all-ones word and prints q values only in the m = 1
case computations. For the word (1) the two least elements are 7 (ε = +1,
q_1(1, +1) = 1, page 3) and 11 (ε = −1, after undoing the coordinate shift
above), both 3 mod 4, the class −1 mod 2^2 that the lead's upgrade expects at
k = 2. The all-ones specialization and the Π-domain reconciliation remain the
corpus's own computation from the printed theorem. A direct iteration over
every word of length at most 4 with entries at most 4, run for this reading
and not retained, agrees with the single-progression and image forms and
places the all-ones realizers in the class −1 mod 2^{m+1}; that is a sanity
check, not the derivation from the printed theorem that the lead's upgrade
asks for.
[[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|L192's
rrw_extremal_shapes lead]] cites Theorem 3.1 for the typical fluctuation
scale: after drift removal and normalization by √M, a Wiener limit with some
σ > 0, fixing the scale √p that separates typical profiles from the extremal
strata. The print states that Wiener form on page 2 but proves only the
one-time case, at scale √(σm); the limit is taken in natural density over the
starting point with m fixed first, for the map T itself, the independent
geometric exponents coming from (3.1) rather than from a separate model. The
√p scale the lead uses rests on the proved one-time statement.

**Prospective consumers.**
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source/_index|L135's
sinai_structure_source lead, which needs a printed single-progression
realizer for Part B's run-start separation rider]];
[[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|L192's
rrw_extremal_shapes lead, which calibrates its demand-gate strata by the
Theorem 3.1 scale]]; and the rows that repeat the first lead's summary in
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/_index|L135's
lead folder]],
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/_index|L135's
research collection]] and [[../wiki/research/leads|the research leads
catalog]]. The
[[kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias
(2009)]] restatement cites this paper for the Structure Theorem and its
Theorem 5.6 (the entropy bound, Theorem 5.1 here). All are prospective: both
leads are open, and no claim consumes the paper.

**Read status: claims checked** — the definitions of T, Π, Π^{±1} and T^(k)
(pages 1–2); the Structure Theorem (page 2); Theorem 3.1 in both its stated
form (page 2) and its proved form (page 8), with display (3.1) (page 8); and
the statement of Theorem 5.1 (page 13), all read clause by clause on the page
images. No proof is verified: the induction of Section 2 (pages 3–8) and the
proof of Theorem 3.1 (pages 8–9) were read as exposition, with the slips
recorded above, and Sections 4 and 5, including the proof of Theorem 5.1, were
read for this digest and not checked. This card extracts no result page.
