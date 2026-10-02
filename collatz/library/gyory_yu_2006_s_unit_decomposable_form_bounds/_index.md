---
name: library/gyory_yu_2006_s_unit_decomposable_form_bounds
title: "Győry–Yu (2006): bounds for the solutions of S-unit equations and decomposable form equations"
desc: |
  Győry–Yu (2006), Acta Arith. 123: completely explicit effective height
  bounds for the solutions of S-unit equations in two unknowns (Theorems
  1–2, Corollaries 1–2, one of abc type) and of decomposable form and Thue
  equations (Theorem 3, Corollaries 3–5), by Baker's method with Matveev's
  and Yu's estimates. Background for L315's conditional_routes_market and
  L526's four_currency_exhaustion leads; no theorem consumed. Publisher
  PDF held; main statements claims checked, proofs unread.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-22T05:58:28Z
updated: 2026-09-22T05:58:46Z
---

# Győry–Yu (2006): bounds for the solutions of S-unit equations and decomposable form equations

[[library/_index|..]]

[[library/gyory_yu_2006_s_unit_decomposable_form_bounds/gyory_yu_2006_s_unit_decomposable_form_bounds.pdf|gyory_yu_2006_s_unit_decomposable_form_bounds.pdf]]: ...

***

## Source and access

Kálmán Győry and Kunrui Yu, *Bounds for the solutions of S-unit equations
and decomposable form equations*, Acta Arithmetica **123** (2006), no. 1,
9–41. DOI [10.4064/aa123-1-2](https://doi.org/10.4064/aa123-1-2). The first
page prints the running head "ACTA ARITHMETICA 123.1 (2006)" and the authors'
affiliations (Debrecen and Hong Kong). The held file is the publisher's PDF,
fetched 2026-09-21 from
`https://www.impan.pl/shop/en/publication/transaction/download/product/83173`,
which the publisher's article page offers as an open-access download under
a CC-BY license, no version named (https://doi.org/10.4064/aa123-1-2, read
2026-10-02): 33 PDF pages carrying the printed pages 9–41, with a text layer.
Held as
[gyory_yu_2006_s_unit_decomposable_form_bounds.pdf](gyory_yu_2006_s_unit_decomposable_form_bounds.pdf):
310,652 bytes, SHA-256
`40ee488ceeffa7df33620238bc162f4dd222acc9f86a34d6ee6f6222b155bdcd`.

## Digest and reading status

The paper proves completely explicit upper bounds for the absolute logarithmic
heights of the solutions of S-unit equations in two unknowns (Section 2:
Theorems 1 and 2 with Corollaries 1 and 2, printed pages 10–14) and, through
them, of decomposable form equations and of Thue equations in S-integers
(Section 3: Theorem 3 with Corollaries 3–5, printed pages 14–18). Its first
page states the aim as sharpening the known effective bounds "in completely
explicit form" (page 9). Section 4 (pages 18–23) collects the inputs and
Section 5 (pages 24–39) holds the proofs. The held PDF carries the printed
pages 9–41 on its 33 pages, so printed page p is PDF page p − 8; the DOI is
publisher metadata and is not printed on the pages.

**Conventions (pages 10, 11, 13 and 18).** K is a number field; d, R, h and r
are its degree, regulator, class number and unit rank. S is a finite set of
places of K containing every infinite place; s = |S| ≥ 2, t counts the finite
places of S, and P is the largest norm among the prime ideals p_1, …, p_t at
those places, with P = 1 when t = 0. O_S and O_S^* are the S-integers and the
S-units (the group has rank s − 1 = r + t), R_S is the S-regulator, equal to R
when t = 0, and 𝒮 = O_K ∩ O_S^*. Heights are absolute logarithmic: h(α) is
(1/d) times the sum over all places v of log max{1, |α|_v}, where an
archimedean |α|_v is |σ(α)| raised to the local degree d_v ∈ {1, 2} and a
finite |α|_v is N(p)^{−ord_p α}, so that h(2) = log 2 whatever the field. log*
a means max{log a, 1}, and log_i is the i-th iterate of log, with log_1 = log
(page 13). The S-norm N_S(α) is the norm of the part of the ideal (α) supported
away from p_1, …, p_t. The coefficient height H must satisfy H ≥ max{1, π/d} in
Theorem 1 and H ≥ 2 in the homogeneous equation.

**Theorem 1 (page 11).** For nonzero α, β ∈ K with max{h(α), h(β)} ≤ H, every
solution x, y ∈ O_S^* of αx + βy = 1 (the paper's (1.a)) has max{h(x), h(y)} <
c_1 P R_S (1 + (log* R_S)/log* P) H, where c_1 = c_1(d, s) = s^{2s+3.5}
2^{7s+27} log(2s) d^{2(s+1)} (log*(2d))^3; when t = 0 the bound may be replaced
by c_2 R (log* R) H with c_2 = c_2(d, r) = (r + 1)^{2r+9} 2^{3.2(r+12)}
log(2r + 2) (d log*(2d))^3. Remark 1 notes that the bracket is at most 2 log*
R_S, and at most 2 when log* R_S ≤ log* P. Remark 3 (page 12) writes out K = Q:
the bound becomes c_1(t) P (log p_1) ⋯ (log p_t) H with c_1(t) = (t +
1)^{2t+6.5} 2^{7t+34} log(2t + 2), where p_1, …, p_t are the rational primes in
S and P the largest of them, and Theorem 2 yields the same shape with c_1(t)
replaced by 2^{10t+23} t^{3.5}/log* P, smaller for every t ≥ 1. The factor
s^{2s} in c_1 comes from the fundamental S-unit estimates of Lemma 2, and its
absence from Theorem 2 is that theorem's purpose (Remark 4).

**Theorem 2 and Corollaries 1–2 (pages 11–14).** The homogeneous form (1.b) is
α_1x_1 + α_2x_2 + α_3x_3 = 0 in x_1, x_2, x_3 ∈ O_S^* for nonzero α_1, α_2, α_3
∈ K with max h(α_k) ≤ H, H ≥ 2; Remark 3 records that (1.a) and (1.b) pass into
each other. For t > 0 the paper sets T = (1 if r = 0, 2^t if r ≥ 1) ·
∏_{i=1}^{t} max{h_i log N(p_i), c_3 d R}, where h_i is the least positive
exponent making p_i^{h_i} principal, c_3 = 0, 1/d or 29 e r! r √(r − 1) log d
according as r = 0, r = 1 or r ≥ 2, and 𝓡 = max{h, c_3 d R}. Theorem 2: for t >
0 every solution of (1.b) can be written x_k = σ ϱ_k with one σ ∈ O_S^* and
ϱ_1, ϱ_2, ϱ_3 ∈ 𝒮 satisfying max h(ϱ_k) < c_4 h R^2 (log* R) 𝓡 (1 + (log*
𝓡)/log* P) (P/log* P) T H, c_4 = (r + 1)^{4r+10} 2^{10(r+t)+63} (r + t +
1)^{3.5} d^{r+t+5} (log*(2d))^6; for r = 0 the bound may be replaced by c_5 h^2
(1 + (log* h)/log* P) (P/log* P) (∏ h_i log N(p_i)) H with c_5 = 2^{10t+21}
t^{3.5} d^{t+2} (log*(2d))^3, and σ can be taken in 𝒮 when all x_k lie in 𝒮.
Corollary 1 (page 13) treats the same equation in nonzero S-integers x_k with
N_S(x_k) ≤ N: some S-unit ε makes max h(εx_k) at most 2.001 c_1 P R_S (1 +
(log* R_S)/log* P) 𝒩, at most the Theorem 2 expression with 𝒩 in place of H
when t > 0, and at most 2.001 c_2 R (log* R) 𝒩 when t = 0, where 𝒩 = c_3 R +
(h/d) log Q + H + (1/d) log N and Q = N(p_1 ⋯ p_t) (Q = 1 if t = 0). Corollary
2 (pages 13–14), for t > 0, recasts Theorem 2 in the discriminant D of K and
the radical Q_0 of Q (Q_0^* = max(Q_0, 16)): max h(ϱ_k) ≤ c_6 |D|^{3/2} (log*
|D|)^{3d−1} (P/log* P) Q_0^{d(c_7 log* |D| + 19.2 log_3 Q_0^*)/log_2 Q_0^*} H,
with c_6 and c_7 given by cases in d and r (c_6 = 2^{22}, c_7 = 12.4 for d = 1)
and smaller powers of |D| and log* |D| when d = 2 and r = 0. The paper reads
Corollary 2 as an explicit result related to abc over number fields and works
out K = Q (page 14): for coprime positive integers with x + y = z, z > 2, P the
largest prime factor of xyz, G the radical of xyz and G^* = max(G, 16), it
yields z < exp(2^{23} (P/log P) G^{653 (log_3 G^*)/log_2 G^*}); the page itself
calls this weaker than Stewart–Yu's Theorem 2, which has the least of the three
greatest prime factors p′ in place of 2^{23} P/log P, and records Chim's thesis
bound z < exp(p′ G^{710 (log_3 G^*)/log_2 G}).

**Theorem 3 and Corollaries 3–5 (pages 14–18).** Equation (10) is F(x) = β for
x ∈ O_S^m and nonzero β ∈ K, where F is a form in m ≥ 2 variables of degree n ≥
3 that factors into linear forms over K (a decomposable form). Page 15 sets the
hypotheses: (i) the linear factors have rank m; (ii) in the graph on a maximal
set of pairwise independent factors that joins two of them whenever a third is
a K-combination of both with nonzero coefficients, either there is one
component (k = 1, the triangularly connected case) or the components are joined
into a connected second graph, two components being adjacent when a nonzero
linear form lies in both their K-spans; for k > 1 one such form l_{i,j} is
fixed per edge, chosen so that, written as a combination of the forms of one
component and as a combination of the forms of the other, it has the least
total number of nonzero terms, and solutions must have l(x) ≠ 0 for each of
them. Theorem 3 (pages 15–16): if h(β) ≤ B and the coefficients of the linear
factors have height at most A (A ≥ 1), every solution satisfies max h(x_i) <
c′_1 P R_S (1 + (log* R_S)/log* P)(c_3 R + (h/d) log Q + mndA + B), for t > 0
also the Theorem 2 expression with c′_4 and this bracket in place of c_4 and H,
and for t = 0 c′_2 R (log* R)(c_3 R + mndA + B); here c′_i = 25 m (n − 1) c_i
(i = 1, 2) and c′_4 = 12.5 m (n − 1) c_4 when k = 1, and c′_i = 50 m (m +
1/2)(n − 1) c_i and c′_4 = 25 m (m + 1/2)(n − 1) c_4 when k > 1. Corollary 3
(page 16) is the Thue equation F(x_1, x_2) = β in S-integers, F a binary form
of degree n whose splitting field is K and which has three or more linear
factors no two of which are proportional; A now bounds the heights of the
coefficients of F itself (A ≥ 1), and the k = 1 constants are multiplied by 5
d^2 n^5. Corollaries 4 and 5 (pages 17–18) turn Theorem 3, for F with
coefficients in O_K, into lower bounds for the greatest prime ideal norm P of a
nonzero value of F at an integral point and for P (log P)^ω, where ω counts the
distinct prime ideal divisors of that value and P = 1 when it is a unit.
Corollary 4 (page 17): for x ∈ O_K^m whose coordinate ideal has norm at most
N_0, with F(x) ≠ 0 (and l(x) ≠ 0 for the forms l_{i,j} when k > 1), P and ω
those of F(x) and N = max |N_{K/Q}(x_i)| ≥ N_1, both (16) P (log P)^ω > c_8
(log N)^{c_9} and (17) P > c_10 (log N)^{c_11} if ω ≤ log P/log_2 P, else P >
c_12 (log_2 N)(log_3 N)/(log_4 N). Corollary 5 (page 18): for a nonzero integer
F_0 of K equal to F(x) at such a point, P and ω those of F_0 and N =
|N_{K/Q}(F_0)| ≥ N_2, only a bound of the shape (17), with c_15, c_16, c_17 in
place of c_10, c_11, c_12. The constants c_8, …, c_12, c_15, c_16, c_17 and the
thresholds N_1, N_2 are stated only as effectively computable from F, K and
N_0. The Conjecture on page 17 asks, under the hypotheses of Corollary 4 and
for N ≥ N_1, for P > c_13 (log N)^{c_14} without the case split, c_13 and c_14
again depending only on F, K and N_0.

**Inputs (pages 19–23).** All but Lemma 3 were read from the text layer only,
to name their sources. Proposition 1 (page 19) is the Loher–Masser lower
bound for the product of the heights of multiplicatively independent numbers,
from Theorem 3 of their paper [22]; Lemma 2 (page 19) gives fundamental and
independent S-unit systems whose height products and maxima are controlled by
R_S; the paper credits (i) and (iii) to Bugeaud–Győry [5], [6] and (i) to
Bugeaud [4], and calls only (ii), the bound on the largest height, an
improvement on those papers, at least in s; Lemma 3 (page 20, read on the page
image) finds, for a nonzero S-integer α and every integer n ≥ 1, an S-unit ε
with h(ε^n α) ≤ (1/d) log N_S(α) + n(c_3 R + (h/d) log Q), c_3 the Section 2
constant. Proposition 4 (page 21) is the archimedean linear-forms bound,
derived from Corollary 2.3 of Matveev's [25], the Izvestiya paper held as
[[library/matveev_2000_linear_forms/_index|Matveev (2000)]];
Propositions 6 and 7 (pages 22–23) are the p-adic bounds, from Theorem 4 and
its Corollary in Yu's [33], the Forum Mathematicum paper (then to appear) held
as
[[library/yu_2007_padic_logarithmic_forms_iii/_index|Yu's part III]].
Parts
[[library/yu_1998_padic_logarithmic_forms_i/_index|I]]
and
[[library/yu_1999_padic_logarithmic_forms_ii/_index|II]]
are not cited;
[[library/yu_1989_linear_forms_padic_logarithms/_index|Yu (1989)]],
entry [32], is cited once, on page 27 in the proof of Theorem 2, for the
elementary bound of a valuation by d/log N(p) times the height. Theorem 1
follows the proof of [5] with these inputs, Theorem 2 combines Lemma 6 of
Győry's [12] with the t = 0 case of Theorem 1 to avoid the factor s^{2s}, and
Theorem 3 refines the reduction of [17] to S-unit equations.

**Hooks.**
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|L315's conditional_routes_market lead]]
lists the DOI among its sources. Its
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|source notes]]
record the bibliographic entry as checked at the publisher's metadata page,
call the paper's explicit height bounds background, and use no theorem of it,
noting that a height theorem in two variables is not transferred to the
market's multi-term equations; its
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|bridge obligations]]
say the same of the height-cutoff bridge for the normalized equations a_1x_1 +
⋯ + a_nx_n = 1 in n = 2W + 1 ≥ 3 unknowns from the group generated by 2 and 3.
The print agrees with that reading: Theorems 1 and 2 and Corollaries 1 and 2
concern αx + βy = 1 and its homogeneous three-term form (1.b), two unknowns up
to the common factor σ, and Theorem 3 admits m ≥ 2 unknowns only for a
decomposable form of degree at least 3 under the rank and connectedness
hypotheses of page 15, not for a linear equation in three or more S-units; the
paper states no bound for such an equation. The bibliographic record in the
source notes matches the print's front matter (authors, title, Acta Arithmetica
123 (2006), pages 9–41).
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/four_currency_exhaustion/_index|L526's four_currency_exhaustion lead]]
names Győry–Yu in its fewness-of-terms row, beside Pillai equations, Baker
two-logarithm bounds and the Evertse–Schlickewei–Schmidt unit-equation theorem,
as technology effective only at three to four terms or at most two unknowns;
for this paper the effective statements are the three-term, two-unknown S-unit
equations and their decomposable-form consequences, so the row's description
fits, and its upper end of four terms is not drawn from this paper. Neither
lead transcribes a statement of the paper, so there is no transcription to
compare and no difference between a consumer and the print was found. On the
shelf,
[[library/de_weger_1987_exponential_diophantine_lattice_reduction/_index|the de Weger (1987) card]]
links this card as a neighbour, and the related held cards are
[[library/evertse_gyory_1988_weighted_unit_equations/_index|Evertse–Győry (1988)]],
[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Evertse–Győry–Stewart–Tijdeman (1988)]]
and
[[library/bajpai_bennett_2024_effective_sunit_equations/_index|Bajpai–Bennett (2024)]];
Bugeaud–Győry (1996), Stewart–Yu (2001) and Loher–Masser (2004) are not held.

**Read status: claims checked** for the notation of Section 2 (page 10),
Theorem 1 with Remarks 1–4 (pages 11–12), the definitions of T, c_3, 𝓡 and 𝒮
and Theorem 2 (pages 11–12), equation (1.c) with 𝒩, Q, Q_0 and Q_0^* and
Corollaries 1 and 2 with the K = Q specialization (pages 13–14), the hypotheses
(i)–(ii) and the forms l_{i,j}, Theorem 3, Corollaries 3–5 and the Conjecture
(pages 14–18), the height and S-norm definitions of Section 4 (page 18), and
Lemma 3 (page 20); each was read clause by clause on the page images of the
held print, with the text layer as a check. No proof grade is claimed: the
other auxiliary results of Section 4 (pages 19–23) were read from the text
layer only, to name their sources; the proofs of Section 5 (pages 24–39) were
not read beyond their opening lines; the reference list (pages 40–41) was read
to resolve the citations named above. No result page is extracted, because no
corpus page consumes a statement of the paper; a page that later takes one of
these theorems inherits this claims-checked standing and discloses it.
