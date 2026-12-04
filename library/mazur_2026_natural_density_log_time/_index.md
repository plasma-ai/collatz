---
name: mazur_2026_natural_density_log_time
title: "Mazur (2026): natural-density almost-bounded orbits in logarithmic time"
desc: |
  Version 2 claims, for every f tending to infinity, natural density one of
  positive starts with a raw Collatz iterate below f(N) within C_Coll log N
  steps, C_Coll = 1509503/(5000 log 2) < 436, and the odd-relative Syracuse
  analog with C_Syr < 145, through a fixed-target rate with exponent
  d < 5/143 from Rhin's measure. Claims checked, proofs not verified. Descent
  below a growing threshold is not convergence to 1; the companion Lean
  package is published externally and is not audited here.
tags: []
sources: []
license: Apache-2.0
created: 2026-09-09T23:13:06Z
updated: 2026-12-04T04:00:35Z
---

# Mazur (2026): natural-density almost-bounded orbits in logarithmic time

[[_index|..]]

[[mazur_2026_natural_density_log_time/corollary_1_3|corollary_1_3]]: For a natural-density-one set of positive N some m satisfies
log N/(2 log 2) < m <= C_Coll log N <= 436 log N and Col^m(N) < sqrt(N);
for every positive N every m with Col^m(N) < sqrt(N) obeys the lower
inequality, so the log N raw budget is optimal up to a constant. Claims
checked; proof read, not verified; the lower clock holds for the raw map
and the square-root target only.

[[mazur_2026_natural_density_log_time/formalization|formalization]]: The exact formal statements of ndRhinLogTimePaperPackage and
ndRhinRawCollatzSqrtLogTimeBracket, their definitions down to the step
maps, how they line up with Theorems 1.1, 1.2 and Corollary 1.3, the gaps
found (fixed d = 6993/200000, never-hit versus scheduled clause,
existential prefactors, pointwise clause outside the recorded statement),
the two distinct commits, and the publisher's evidence kept apart from any
corpus check. Not an independent fidelity audit.

[[mazur_2026_natural_density_log_time/proofatlas_checked_source.tar.gz|proofatlas_checked_source.tar.gz]]: ...

[[mazur_2026_natural_density_log_time/proposition_3_2|proposition_3_2]]: There is c in (0, 1] with ||q log_2 3||_(R/Z) >= c q^(-133/10) for every
integer q >= 1, i.e. the phase estimate (14) with kappa = 143/10, deduced
from Rhin's 1987 Proposition (exponent 13.3) in the case (0, -p, q); the
Lean development reconstructs a weaker large-height form instead of
assuming it. Claims checked; printed proof read, not verified.

[[mazur_2026_natural_density_log_time/source_provenance.json|source_provenance.json]]: ...

[[mazur_2026_natural_density_log_time/theorem_1_1|theorem_1_1]]: With C_Syr = 501501/(5000 log 2) < 145 and C_Coll = 1509503/(5000 log 2)
< 436: for every f tending to infinity along the odds, odd-relative density
one of odd N have a Syracuse iterate below f(N) within C_Syr log N steps;
for every f tending to infinity, density one of positive N have a raw
Collatz iterate below f(N) within C_Coll log N steps. Claims checked; proof
read, not verified; descent below a growing threshold, not convergence to 1.

[[mazur_2026_natural_density_log_time/theorem_1_2|theorem_1_2]]: For every d with 0 < d < 5/143 there is C_d >= 0 such that for all integers
N_0 >= 2 and real x >= 2, the odd N <= floor(x) with no Syracuse iterate at
most N_0 within C_Syr log N steps number at most C_d (log N_0)^(-d) x; the
paper displays d_0 = 6993/200000. Claims checked; proof not verified; the
prefactor C_d is existential, and the public Lean package fixes d = d_0.

[[mazur_2026_natural_density_log_time/theorem_3_1|theorem_3_1]]: For 0 < d < 5/143 and x >= x_0(d), on both odd source blocks
y in {x^alpha, x^(alpha^2)} with alpha = 1001/1000, the uniform-source
probability of not reaching x by the schedule s(x) is at most
184 x^(-1/32000) and the full l^1 distance between the uniform and
logarithmic first-passage laws is at most 384256 (log x)^(-d). Claims
checked; proof not read; the threshold x_0 is existential.

***

## Source and access

Lech Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic
Time*, version 2, July 21, 2026, published by ProofAtlas, 27 pages. The first
page carries the stamp "Version 2, July 21, 2026" and the 2020 MSC classes
11B83 (primary), 11J82, 37P99, 68V20 (secondary). The copy read was
`mazur_2026_natural_density_log_time.pdf`
(253,981 bytes). The copy read has 27 A4 pages numbered 1–27, produced by
xdvipdfmx from the author's TeX, with a text layer reliable for prose but not
for displayed formulas; the statements recorded here were read on the page
images. Its origin is the publisher's formalization page
https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/,
which serves the file at
https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
and prints the citation "Mazur, Lech. Natural-Density Almost-Bounded Collatz
Orbits in Logarithmic Time. version 2. ProofAtlas, 2026-07-21." Page 1 boxes a
generative-AI disclosure (agent harnesses and models are named; the author
"curated and reconciled the outputs, and takes responsibility for the
manuscript") and prints "Frozen formal proof commit:
f386357d453ac4dcf91242b76252d88a5a729906". The companion Lean development is
recorded on the
[[mazur_2026_natural_density_log_time/formalization|formalization page]];
all 605 files of the held checked-source distribution are retained in a
deterministic corpus packaging of the extracted release, not the original
publisher ZIP. Held as
[proofatlas_checked_source.tar.gz](proofatlas_checked_source.tar.gz).
The archive's LICENSE file and the provenance record state
Apache-2.0 for the distribution; the paper itself prints no terms, so its term
is unstated. [source_provenance.json](source_provenance.json) records its
packaging and the static boundary for native adaptation. The formalization page
gives the remaining build and adaptation limits; retaining these bytes does not
constitute kernel replay or proof verification.

Only the checked source bundle, under its open license, is held; the paper's PDF
is not, since no license on record permits its redistribution, and the card
cites the edition it names above.

This is a different paper from the same author's
[[mazur_2026_positive_density_log_time/_index|positive-density convergence paper]]
(13 pages, version 2 of September 5, 2026): that paper counts starts that
reach 1 within (523/50) log n ordinary steps and proves a positive lower
density; this one counts starts that fall below a threshold tending to
infinity within C_Coll log N steps and claims density one. Neither is a
special case of the other, and the two cards are kept apart.

## Digest and reading status

Objects (Section 1, pages 1–3; Section 2, pages 4–5). Col is the raw Collatz
map, Col(n) = n/2 for even n and Col(n) = 3n + 1 for odd n (display (1),
page 1); for odd n, Syr(n) = (3n + 1)/2^{ν_2(3n+1)} (display (2), page 3), so
one Syracuse step is the odd step together with every immediately following
halving; log is natural and log_2 is base two. N = {0, 1, 2, ...}. For
A ⊆ N and X ∈ N_{>0}, D_X(A) = #(A ∩ [0, X))/X and dens(A) = lim D_X(A)
when the limit exists (display (7), page 4), a half-open count; "relative
natural density one among the odds" is encoded as
dens{N ∈ N : N odd and P(N)} = 1/2 (display (8)). In the corpus's vocabulary
the paper's Col is the ordinary map C (the corpus's T is the shortcut map
(3n + 1)/2), and Syr is the odd-to-odd Syracuse map.

Results. [[mazur_2026_natural_density_log_time/theorem_1_1|Theorem 1.1]]
(page 3): with C_Syr = 501501/(5000 log 2) and C_Coll = 1509503/(5000 log 2),
(i) for every f : N → R tending to +∞ along the odd integers, the odd N with
some m ≤ C_Syr log N and Syr^m(N) < f(N) have relative natural density one
among the odd integers; (ii) for every f : N → R tending to +∞, the positive
N with some m ≤ C_Coll log N and Col^m(N) < f(N) have natural density one;
moreover C_Syr < 145 and C_Coll < 436. One clock serves every f (the paper
writes the order as ∃C ∀f), the density-one set may depend on f, and the hit
is strict. [[mazur_2026_natural_density_log_time/theorem_1_2|Theorem 1.2]]
(page 3) is the quantitative fixed-target estimate behind it: for every d
with 0 < d < 5/143 there is C_d ≥ 0 such that for all integers N_0 ≥ 2 and
real x ≥ 2, the odd N ≤ ⌊x⌋ whose Syracuse orbit never comes down to N_0
within C_Syr log N steps number at most C_d (log N_0)^{-d} x; the paper
displays the specialization d_0 = 6993/200000 = 0.034965, with
5/143 − d_0 = 1/28600000.
[[mazur_2026_natural_density_log_time/corollary_1_3|Corollary 1.3]]
(page 4): a natural-density-one set of positive N has a raw witness m with
log N/(2 log 2) < m ≤ C_Coll log N ≤ 436 log N and Col^m(N) < √N, and for
every positive N every m with Col^m(N) < √N obeys the lower inequality, so
the log N order of the raw budget is optimal up to a constant; the lower
clock is special to the raw map and the square-root target.

Proof architecture (page 4; Sections 3–7). (1) A natural-counting block law is
compared with the logarithmic block law of Tao's first-passage machinery:
[[mazur_2026_natural_density_log_time/theorem_3_1|Theorem 3.1]]
(pages 5–6) bounds the scheduled no-hit probability of the uniform source by
184 x^{-1/32000} and the full ℓ^1 distance of the uniform and logarithmic
first-passage laws by 384256 (log x)^{-d}, for every 0 < d < 5/143 and every
x ≥ x_0(d), where the threshold x_0(d) ≥ 2 is existential, on both source
blocks y ∈ {x^α, x^{α²}} with α = 1001/1000. Its phase-discrepancy input is
[[mazur_2026_natural_density_log_time/proposition_3_2|Proposition 3.2]]
(page 6): ‖q log_2 3‖_{R/Z} ≥ c q^{-133/10} for all integers q ≥ 1 and some
c ∈ (0, 1], deduced from Rhin's 1987 Proposition (exponent 13.3) in the
special case (u_0, u_1, u_2) = (0, −p, q); the cap 5/143 = 1/(2κ) at
κ = 143/10 comes from this exponent (Section 3.6 and Appendix D). (2) A
single top-block splice with a geometric time schedule turns the transport
bound into Theorem 1.2 (Section 4, pages 12–14), where the Syracuse clock
C_Syr = (1001/1000) · 1002/(10 log 2) is extracted. (3) Freezing a large
target gives Theorem 1.1 (i) (Section 5, page 14). (4) The two-adic fibers
N = 2^a M with the exact valuation telescope 2^W Syr^k(M) ≤ 4^k M give
C_Coll = 3 C_Syr + 1/log 2 and Theorem 1.1 (ii) (Section 6, page 15); the
deterministic inequality n ≤ 2^m Col^m(n) gives Corollary 1.3 (Section 7,
page 16). Section 8 (page 16) and Appendices E–F (pages 24–27) describe the
Lean development; Section 9 (page 17) states the limitations.

What the paper does not claim (pages 1–4 and 17). It does not prove the
Collatz conjecture, convergence of every orbit, or arrival at 1: natural
density one permits an exceptional set of density zero, which may be
infinite. The only hypothesis on the threshold f is that it tends to infinity
(along the odds in part (i)); no monotonicity is assumed, and the hit below it
is strict (page 3). Part (i) is an odd-relative statement about Syracuse
steps and part (ii) an ordinary-density statement about raw steps
including halvings; the two clocks count different objects, and the two
conclusions are not one claim about all positive starts. The square-root
lower clock belongs to Corollary 1.3 alone. No optimality is claimed for the
exponent, either upper clock or the transport prefactors; the density
prefactors and the transport threshold x_0 are existential, so the theorem is
not a finite-range estimate. The paper credits the Terras–Everett–Allouche–
Korec line and Inselmann with earlier natural-density descent and Tao with
the first-passage architecture, and says that neither natural density nor a
logarithmic clock alone is new, only their combination with every threshold
and one retained clock. One further item comes from the publisher's
continuation record (its `nonClaims` list, recorded on the
[[mazur_2026_natural_density_log_time/formalization|formalization page]]),
not the paper: the separate Terras power-saving finite-stopping theorem is a
companion comparison, not an input to this proof.

Hooks. The paper strengthens the conclusion of
[[tao_2019_almost_all_orbits/_index|Tao's almost-bounded-values theorem]]
from logarithmic to natural density and adds a uniform clock. The corpus
consumes Tao's theorem statement-grade on
[[../wiki/theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437, whose step (alpha-3)
needs only the logarithmic-density conclusion and whose convention bridge
already covers the Syracuse form]], and models Tao's mechanism on
[[../wiki/theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]] and
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]]. L437 cites
this paper's stronger conclusion as a comparison, without consuming it.
The nearest open use is
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's density-zero door]],
which cites Theorem 1.1 for natural density zero of the exceptional set of
every moving threshold. The bad set B remains the constant-threshold case
outside its reach.
On the Diophantine side, Proposition 3.2 consumes
[[rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (page 160, display (7))]]
in exactly the special case that
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 turns into the explicit measure 1/(360 q^{14.3}) on the distance from log_2 3 to p/q]];
L328's constant would instantiate the paper's existential c as 1/360, a
comparison the paper does not make. The [[collatz|Collatz guide]]
and [[reading_routes|reading routes]] place this paper alongside
Tao's almost-all theorem, and the [[../wiki/research/frontiers|frontier map]]
distinguishes its growing-threshold conclusion from the sibling paper's
positive-density convergence to 1.

**Read status: claims checked.** Read clause by clause on the page images of
the copy read: the abstract and the frozen-commit box (page 1); the
introduction's statement of Tao's theorem and the quantifier-order remark
(page 2); the map, counting and density conventions with the Syracuse
totalization remark, first passage, α, B_y, U_y, L_y and the ℓ^1 convention
(displays (1)–(2) and (7)–(10), pages 1 and 3–5); Theorem 1.1 with its
remarks and Theorem 1.2 with display (5) and its remarks (page 3); Corollary
1.3 with its remarks, the four-stage outline and the non-claims paragraph
(page 4); s(x), display (11) and Theorem 3.1 with its ND-M2 remark (pages
5–6); Proposition 3.2 with displays (14)–(15) (page 6); the closed forms and
numerical remarks of Section 6 (page 15); Lemma 7.1 and Proposition 7.2
(page 16); Section 8 (page 16); Section 9 (page 17); the certificate
paragraph of Appendix E (page 25); Appendix F with its reproduction sequence,
axiom paragraph and references (pages 25–27). Proof passages read on the page
images but not verified: the printed proof of Proposition 3.2 (page 6), the
proofs of Theorem 1.1 (i) and (ii) (Sections 5–6, pages 14–15) and the
deduction of Corollary 1.3 (page 16). Followed in the text layer only, to
trace the architecture and the Lean declaration names, with no statement
transcribed from them: Sections 3.2–3.6 and 4 (pages 7–14) and Appendices
A–D (pages 17–24). Not read: the proofs of Lemmas 3.3–3.5 and Proposition
3.6 and the appendix ledgers behind them. No proof is verified here, and no
Lean was executed. The Lean package has no card of its own in the library:
the formalization page and the held archive are its record. The archive was
inspected once, as text, and no record of the inspection is filed:
[[mazur_2026_natural_density_log_time/formalization|the formalization page gives what a search of its 599 Lean files found, which is two attribute registrations that do nothing and one `sorry` at the statement of the Collatz conjecture as an open problem, and why nothing was built]].

## Extracted result

- [[mazur_2026_natural_density_log_time/theorem_1_1|Theorem 1.1: natural-density logarithmic-time theorem]].
- [[mazur_2026_natural_density_log_time/theorem_1_2|Theorem 1.2: quantitative fixed-target theorem]].
- [[mazur_2026_natural_density_log_time/corollary_1_3|Corollary 1.3: raw-time order optimality]].
- [[mazur_2026_natural_density_log_time/theorem_3_1|Theorem 3.1: two-block transport and scheduled hitting]].
- [[mazur_2026_natural_density_log_time/proposition_3_2|Proposition 3.2: Rhin phase gap]].
- [[mazur_2026_natural_density_log_time/formalization|Formalization: the ProofAtlas Lean package and how it lines up with the paper]].
