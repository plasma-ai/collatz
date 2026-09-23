---
name: library/vaananen_wallisser_1991_jnt
title: "Väänänen–Wallisser (1991): a p-adic linear independence measure"
desc: |
  Väänänen–Wallisser (1991): a linear independence measure over Q for the
  values f(gamma_1), ..., f(gamma_D) of the p-adic series
  f(z) = sum q^{n(n-1)/2} z^n at rational q with |q|_p < 1, under the
  window 1 + log|q|_p / log H(q) < (2D + 1 - sqrt(1 + 4D^2))/(2D), with
  exponent theta = 1 + (2D - 1 + sqrt(1 + 4D^2))/(2 - gamma(2D + 1 +
  sqrt(1 + 4D^2))); Theorem 1 read clause by clause on page 226 of the
  held publisher's PDF and found to agree with the consumers' records;
  proof unread.
tags: []
sources: []
created: 2026-09-09T18:08:31Z
updated: 2026-09-22T22:05:19Z
---

# Väänänen–Wallisser (1991): a p-adic linear independence measure

[[library/_index|..]]

[[library/vaananen_wallisser_1991_jnt/theorem_1|theorem_1]]: Theorem 1 as the corpus records it (read clause by clause on page 226
of the held print; both records agree; proof unread): for rational q with
|q|_p < 1 and points gamma_1, ..., gamma_D in Q* with no ratio a power
of q, a linear independence measure over Q for f(gamma_1), ...,
f(gamma_D) under 1 + log|q|_p / log H(q) < (2D + 1 - sqrt(1 + 4D^2))/(2D);
at D = 1 the ramp lead transcribes |H_0 + H_1 f(gamma_1)|_p >
C H^{-theta-eps} with theta = 1 + (1 + sqrt 5)/(2 - gamma(3 + sqrt 5)).

[[library/vaananen_wallisser_1991_jnt/vaananen_wallisser_1991_jnt.pdf|vaananen_wallisser_1991_jnt.pdf]]: ...

***

## Source and access

K. Väänänen and R. Wallisser, *A linear independence measure for certain
p-adic numbers*, Journal of Number Theory **39** (1991), no. 2, 225–236,
DOI
[10.1016/0022-314X(91)90045-D](https://doi.org/10.1016/0022-314X(91)90045-D)
(Crossref: issue dated October 1991). Zbl 0747.11030, reviewed by
Patrice Philippon; MSC 11J72, 11J61, 11J91, 41A21 (zbMATH record).
Distinct from the 1989 Manuscripta paper carded at
[[library/vaananen_wallisser_1989_tschakaloff_independence/_index|vaananen_wallisser_1989_tschakaloff_independence]];
the two share the threshold family Γ(D, 0) and are never merged.

The publisher's PDF is held: fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0022314X9190045D/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 12 PDF pages
carrying the printed pages 225–236, a 2003 Acrobat Capture scan with an
OCR text layer that garbles the diacritics and the displays, so statements
must be read on the page images; the first page prints the running head
"JOURNAL OF NUMBER THEORY 39, 225-236 (1991)", the authors' affiliations
at the University of Oulu and the Albert-Ludwigs-Universität Freiburg,
"Communicated by W. Schmidt", "Received May 2, 1989; revised March 5,
1990", the dedication to the memory of Theodor Schneider, the footnote
naming the first author's Alexander von Humboldt fellowship, and
"Copyright © 1991 by Academic Press, Inc. All rights of reproduction in
any form reserved.", with no license notice. The publisher's metadata
lists the article in Elsevier's open archive, and Crossref records an
Elsevier open-access user-license URL for the version of record; both are
metadata, not a verified license. Held as
[vaananen_wallisser_1991_jnt.pdf](vaananen_wallisser_1991_jnt.pdf):
451,212 bytes, SHA-256
`9593c15f359627f2f30c96153e8f0a90ae3e57da5472c7388d264bcf0fa4342c`. The
ramp lead records having read a twelve-page copy it calls
Internet-Archive-preserved; whether that copy is this file was not
checked (the lead records no hash).

## Digest and reading status

The twelve PDF pages carry the printed pages 225–236 in order, so a
printed page N is PDF page N − 224; the page numbers below are the
printed ones, read on the page images (the OCR layer is unreliable).

**What the paper proves, and where.** The subject is the p-adic
function f(z) = Σ_{n≥0} q^{binom(n, 2)} z^n, display (1) on page 225
(the abstract writes the exponent as n(n − 1)/2), for a rational q with
0 < |q|_p < 1. The paper proves a linear independence measure for its
values at finitely many rational points (Theorem 1, page 226), deduces
the same measure for the series Σ_{n≥0} p^{an² + bn + c} z^n
(Corollary, page 227), and, for the case the print motivates — s with
several prime factors, (2) possibly failing at each of them — proves
under 1 − (log |s|)/(log max{|s|, r}) < Γ only that one integer relation
cannot hold at every prime factor of s at once (Theorem 2, page 227, the
print's "s-global" statement). The introduction (pages 225–226)
places the result as a p-adic analogue of Bundschuh–Shiokawa's measure
and of results of Stihl, after Tschakaloff, Skolem, Içen and Bézivin,
and says that it seems the Skolem-method refinement of the authors'
1989 paper (reference [11]) cannot handle the case q = p. Sections 3–5
(pages 227–233) build the tools: Padé approximation polynomials of the
second kind for f(γ_1 z), …, f(γ_D z), taken from Satz 4 of Stihl's
Math. Ann. 268 (1984) paper (reference [8]) with the choice P(x) = x,
Q(x) ≡ 1 (Lemma 1, pages 227–228); a common denominator Ω_{l,λ} for the
values of these polynomials at z = 1, with a size bound (Lemma 2, page
229, whose proof cites Hilfssatz 4 of [8] for the integrality of
r^{v(l−v)} times a q-binomial coefficient); a determinant that is a
nonzero monomial (Lemma 3, page 231); and a p-adic bound on the
remainders when p divides s (Lemma 4, page 232). Section 6 (pages
233–235) proves Theorem 1 and its Corollary, Section 7 (pages 235–236)
proves Theorem 2, and the reference list is on page 236.

**Conventions (page 226).** |·| is the archimedean absolute value; for a
prime p, |·|_p is the p-adic absolute value on Q_p normalized by
|p|_p = p^{−1}. Throughout, q = s/r ∈ Q with (s, r) = 1, r > 0 and
|s| > 1, and p is a prime factor of s, so that |q|_p < 1 and the series
(1) converges for every z ∈ Q_p. Under these conventions |q|_p = |s|_p
and the usual height of q is max{|s|, r}, so the zbMATH review's window
1 + (log |q|_p)/(log H(q)) < Γ, recorded on the Theorem 1 page, is the
print's condition (2) below.

**Theorem 1 (page 226).** Let γ_1, …, γ_D be non-zero rational numbers
no two of which have a ratio γ_i/γ_j (i ≠ j) equal to an integer power
q^n, n ∈ Z, and suppose the window

    (2)  γ = 1 + (log |s|_p)/(log max{|s|, r}) < Γ = Γ(D)
            = (2D + 1 − (1 + 4D²)^{1/2})/(2D).

Then to every ε > 0 belongs a positive constant
C = C(q, p, D, γ_1, …, γ_D, ε) with the property that every tuple of
rational integers H_0, H_1, …, H_D, not all zero, satisfies

    |H_0 + Σ_{j=1}^D H_j f(γ_j)|_p > C H^{−θ−ε},
    H = max{|H_0|, |H_1|, …, |H_D|},
    θ = θ(γ, D) = 1 + (2D − 1 + (1 + 4D²)^{1/2})
                      / (2 − γ(2D + 1 + (1 + 4D²)^{1/2})).

At D = 1 this reads Γ(1) = (3 − √5)/2 and
θ(γ, 1) = 1 + (1 + √5)/(2 − γ(3 + √5)), and at D = 2,
Γ(2) = (5 − √17)/4.
The statement asserts the existence of C and carries no effectivity
qualifier. Section 4 (opening on page 228) calls the proof's auxiliary
constants c_1, c_2, … "effectively computable positive constants
independent of l and λ" in the sentence at the top of page 229, and
Lemma 2 there writes the denominator Ω_{l,λ} as a power of s times
(b_1 ⋯ b_D)^{(D+1)l+λ−1}, b_i the denominator of γ_i in lowest terms;
whether C itself is effective, and how it depends on the γ_i, is a
proof question this card does not settle. The exponent is, for every
D, exactly 1 + θ(D, 0, γ) in the notation of the 1989
[[library/vaananen_wallisser_1989_tschakaloff_independence/satz|SATZ]]
(its l = D, σ = 0 case, claims checked on that card), whose finite-place
measure is H^{−δ(p)−θ−ε} with δ(p) = 1: the two prints state the same
total exponent at a prime p in the derivative-free case, and the window
(2) is that paper's Γ(D, 0). The proof of Theorem 1 ends (page 235) by
identifying θ − 1 with (1 − Γ)/(Γ − γ); that display is located, not
checked.

**Corollary and Theorem 2 (page 227), read as framing.** For q = p^m
with m ∈ N the window value γ is 0, so (2) holds, and the Corollary
states the measure for g(z) = Σ_{n≥0} p^{an² + bn + c} z^n with
a, b, c ∈ Z, a > 0, at non-zero rational points no ratio of which is a
power p^{2an}: a constant C_1 depending on p, D, γ_1, …, γ_D, a, b, c and
ε, and the exponent θ(D) = (2D + 1 + (1 + 4D²)^{1/2})/2, which is
θ(0, D) (the print carries a stray "=" before θ in this display); page
235 deduces it by writing g as a power of p times f evaluated at a
p-power multiple of z, with q = p^{2a}. When s has several prime
factors, (2) can fail for each of them — the print names D = 1, q = 60 —
and Theorem 2 says that under 1 − (log |s|)/(log max{|s|, r}) < Γ, with
the γ_j as in Theorem 1, a fixed relation H_0 + Σ_j H_j f_p(γ_j) = 0
with integer coefficients not all zero cannot hold in Q_p for every
prime p dividing s at once, f_p(γ_j) the value of f in Q_p. Neither
result is consumed by the corpus.

**The consumers' records against the print.** The ramp lead's D = 1
transcription, kept on
[[library/vaananen_wallisser_1991_jnt/theorem_1|the Theorem 1 page]],
agrees with the print clause by clause: the hypotheses q = s/r,
(s, r) = 1, r > 0, |s| > 1, p | s; the series; the window with Γ(1); the
exponent θ; and the conclusion for every non-zero integer pair. At D = 1
the ratio condition is empty, so any γ_1 ∈ Q^× is admitted, as the
transcription says; its constant C(q, p, γ_1, ε) is the print's C with
D = 1 fixed; the H it leaves undefined is the print's max{|H_0|, |H_1|};
the print gives ε before C and the transcription carries the
ε-dependence inside C, so the quantifiers agree. The zbMATH review's
general-D statement, as the Theorem 1 page records it, agrees with the
print's hypotheses and window under the conventions above; the review
states no exponent, and the print does. The ramp lead's further remarks
are of two kinds. Those checked here: the constant is per γ_j (the
print's C depends on γ_1, …, γ_D); the print cites Stihl's Hilfssatz 4
(page 229, for the integrality of r^{v(l−v)} times a q-binomial) as well
as his Satz 4 (page 227, for the Padé polynomials); the denominator
factor 3^{d_0((D+1)l+λ−1)} the lead names is the (b_1)^{(D+1)l+λ−1}
factor of the print's Ω_{l,λ} (page 229) when γ_1 has denominator
3^{d_0}; and Γ(2) = (5 − √17)/4 is the print's Γ(D) at D = 2. Those not
checked here, being proof-level: that the proof is effective and that
the γ_1-dependence of the constant enters polynomially. The lead records
having primary-read a twelve-page copy; the held file has twelve PDF
pages, and whether it is that copy was not checked.

The corpus consumes the theorem on research pages only, at the ramp
lead's standing, never as a claim input.
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
names the paper as the companion contact of its 1989 import and, in its
measure-strength companion section, transcribes Theorem 1 at D = 1 and
instantiates it at (s, r, p) = (2, 3, 2): γ = 1 − log 2/log 3, certified
below Γ(1) by 3^89 < 2^144 and 199² < 5·89², θ ≈ 48.93, a quantitative
second print for its single-value exclusion; the window and the exponent
are the print's formulas at these values, and the certificates and the
decimal are the lead's arithmetic, not redone here. Its
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|literature audit]]
records that the paper was located through
[[library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen's 2009 survey]]
and was, when that audit was written, not fetched.
[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
names it as the D-point p-adic measure under Γ(D, 0) via Stihl's Padé
approximants and poses its surcharge question — whether the finite-place
exponent carries the 1989 SATZ's δ(p) = 1 — with the paper treated as
walled; the print states the exponent as 1 + θ(D, 0, γ) (above), and the
route's own reading was not redone against it. Its 1 + θ, with
μ = 1 + θ + ε ≈ 49 at the constant-gap family, is the print's θ(γ, 1) at
γ = 1 − log 2/log 3.
[[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|qdifference_window_correction]]
and
[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|qdiff_tschakaloff_transposition]]
cite the same θ ≈ 48.93 instance as a published p-adic golden-window
print on the theta ladder at (3, 2);
[[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]]
lists the D-point statement in its three-print wall;
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
records it as prior art for its THEOREM QP and instantiates Theorem 1 at
D = 1 at q = 128/243, p = 2, whose hypotheses (s, r) = 1, r > 0, |s| > 1,
2 | s are the print's and whose window γ = 1 − 7/(5 log₂ 3) is the
print's (2) at these values, certified by 3^4 < 2^9 and 101² > 5·45²
(its arithmetic); the linear independence of 1 and f(γ_1) over Q it
draws is the immediate consequence of a positive lower bound for every
non-zero integer pair, not a separately printed statement; and
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady_drift_lift_forcing]]
repeats the prior-art placement. The theorem numbering and printed pages
the consumers cite are the print's. The consumer sentences carry this
reading.

**Read status: claims checked.** Theorem 1 was read clause by clause on
the page image of page 226 (PDF page 2), with the conventions on |·|,
|·|_p, q = s/r and p | s that precede it on the same page and display
(1) on page 225, each clause compared with the ramp lead's D = 1
transcription and the zbMATH review's statement on
[[library/vaananen_wallisser_1991_jnt/theorem_1|the Theorem 1 page]];
the Corollary and Theorem 2 were read clause by clause on page 227 as
framing, and no page consumes them; the title page, the abstract and
the reference list (page 236) were read to identify the file and its
references [8] and [11]. Lemma 2's statement and the effectivity
sentence on page 229 were read to locate what the ramp lead's remarks
refer to, with no consumer transcription to compare against, and are
not claims-checked. Lemmas 1, 3 and 4 and every proof (pages 227–236)
were passed over for section headings, result labels and the one
display named above, and are unread; no proof of a consumed statement is
verified here, and the effectivity of the constant C is unchecked.

## Extracted result

- [[library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1: the D-point p-adic measure, as the records carry it]].
