---
name: theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening
desc: |
  The L328 source ledger: the carded primary and its corroborating chain
  for Rhin's 1987 Proposition (Wu 2000 thesis p. 82, Waldschmidt,
  Simons-de Weger, with Wu 2003 / Zudilin 2004 digit-level
  cross-checks), the candidate families examined and excluded with
  exact reasons (two-log Baker genre, measures for ln 3, holonomy
  program), and the sharpening bench: Wu-Wang's 4.1163051 and Wu's
  7.6155 asymptotics have no printed validity threshold -- reopen only
  with a computed q0.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-11-25T13:36:44Z
---

# theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening

[[theory/g1_tower/L328_rhin87_effective_measure/_index|..]]

***

The claim needs one published input: an effective irrationality
measure for L3 = log2(3) of polynomial shape 1/(kappa * q^mu) with
every constant in print. This page records where that input comes
from, what was examined and excluded, and the known asymptotic
sharpenings.

## The provenance chain for Rhin's Proposition

Primary (carded at rhin_1987_pade_effective_measures and read directly): G.
Rhin, "Approximants de Padé et mesures effectives d'irrationalité", Séminaire de
Théorie des Nombres, Paris 1985-86, Progress in Mathematics 71, Birkhäuser,
1987, pp. 155-164, Proposition on p. 160. MR 90k:11089.

Three independent restatements corroborate the statement:

1. **Wu 2000 (doctoral thesis directed by G. Rhin).** Qiang Wu,
   "Mesure d'indépendance linéaire de logarithmes et diamètre
   transfini entier", Université de Metz, 2000, NNT 2000METZ011S,
   p. 82, Proposition III-1.1 -- the complete formal statement:
   "Soient u0, u1, u2 trois entiers tels que
   H = max(|u1|, |u2|) >= 2. Alors la forme
   Lambda = u0 + u1 log 2 + u2 log 3 vérifie |Lambda| >= H^(-13,3).
   De plus, pour H > H0 (H0 effectivement calculable)
   |Lambda| >= H^(-7,616)." The thesis bibliography pins [RH2] to
   pages 155-164 of the primary. The page's proof sketch (integrals of
   H_n(x)/x^(n+1) over [2,3] and [3,4]) itself forces the natural-log
   convention, and the H0 restriction visibly attaches ONLY to the 7.616
   companion. The page image `evidence/assets/wu2000_p82_prop_III_1_1.png` (a committed input under the evidence law) and the full thesis, carded at wu_2000_linear_independence_thesis, are not held, since no license on record permits their redistribution; the thesis is openly hosted by the Université de Lorraine repository
   (docnum.univ-lorraine.fr, record 2000METZ011S via theses.fr).
2. **Waldschmidt** (lecture notes, "Linear independence of logarithms of
   algebraic numbers", The Institute of Mathematical Sciences, Madras,
   IMSc Report 116 (1992), version dated 29 August 2016; carded at waldschmidt_2016_linear_independence_logs),
   ch. 12 p. 12-4: "for rational integers b0, b1, b2 with
   B = max{|b1|, |b2|} >= 2,
   |b0 + b1 log 2 + b2 log 3| >= B^(-13.3)", with 7.616 only "for
   sufficiently large B" (log = ln throughout the notes; the B >= 2
   validity condition explicit).
3. **Simons-de Weger**, "Theoretical and computational bounds for m-cycles of
   the 3n+1 problem", Acta Arith. 117 (2005) 51-70 (carded at simons_de_weger_2010_mcycles_bounds,
   the authors' v1.44 revision of August 31, 2010, whose first-page footnote
   records that version 1.3 is the published text), p. 11, proof of Lemma 12
   (statement p. 10): "We apply the Proposition on p. 160 of [Rh] with u0 = 0,
   H = u1 = K + L, and u2 = -K" -- the page number, the Proposition's
   constant term u0 (set to 0 in this application), and the
   height-over-(u1, u2) convention confirmed in an application in a refereed
   paper, read here in the authors' later revision, which was not compared
   with the published text. (Their Lemma 12 itself is NOT a general EIM -- it
   consumes their cycle-specific Lemma 8; only the underlying Proposition is
   general.)

Digit-level cross-checks: Wu 2003 (Math. Comp. 72, p. 902; carded at
wu_2003_linear_independence_logs) credits Rhin with the 7.616 linear
independence measure for {1, ln 2, ln 3} under the same height convention;
[[../library/zudilin_2004_arxiv_rhin/theorem_3|Zudilin 2004 (arXiv:math/0404523, Theorem 3 "after Rhin")]]
lists Rhin's six polynomial exponents 0.552418, 0.704324,
0.447582, 0.109072, 0.038934, 0.054368 -- digit-for-digit the list printed under
Proposition III-1.1 in Wu's thesis (and Zudilin's rescaled quadratics are the
same polynomials: 17x^2 - 102x + 144 = 9(17z^2 - 34z + 16) under x = 3z). All
five sources trace to one and the same Proposition (the first three restate (7);
Wu 2003 and Zudilin reach it only through the 7.616 companion and the polynomial
data), and the primary text itself is carded on the linear-forms shelf and read
directly: p. 160 confirms inequality (7) at H >= 2 with no threshold, the
effectively calculable H0 attaching only to the asymptotic companion (8). The
transcription question is
closed against the printed original. Cautions recorded on the Zudilin card:
the print's order is 0.704324 on (z - 1), 0.552418 on (z - 2/3), 0.447582 on
(z - 4/3), 0.109072 on (5z - 4), 0.038934 on (17z^2 - 34z + 16) and 0.054368
on (19z^2 - 36z + 16), so the list above has its first two transposed (the
rescaling identity is correct); Theorem 3 bounds an irrationality exponent,
mu(gamma) < 8.616, with finitely many exceptions allowed by definition, and
is not the effective inequality (7) of Rhin's Proposition that L328 consumes
-- the ledger uses only the polynomial data, so nothing changes; and this
page does not say which arXiv version it read, the two agreeing on every
consumed digit (v2 adds "nonzero" and a Section 4).

## Candidate families examined and excluded

- **Two-log bounds of the Baker genre** (Laurent-Mignotte-Nesterenko,
  Matveev): Laurent-Mignotte-Nesterenko's lower bound has shape
  exp(-C (log B)^2) -- exp-quadratic, NOT the polynomial shape
  1/(kappa q^mu) the consumption needs; excluded by shape, not
  constants. Matveev's Corollary 2.3, display (2.6), page 1219 of the
  [[../library/matveev_2000_linear_forms/_index|print]], is first
  power in ln(eB), a polynomial measure whose exponent
  C_1(n) D^2 Omega ln(eD) is far above Rhin's; excluded by constants,
  not shape. Simons-de
  Weger say exactly this: for x log 2 + y log 3, Rhin's result is
  best.
- **Measures for ln 3** (Salikhov 2007, Wu-Wang 2014,
  Bondareva-Luchin-Salikhov 2018): Q. Wu and
  L. Wang, "On the irrationality measure of log 3", J. Number Theory
  142 (2014), 264-273,
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|carded at wu_wang_2014_irrationality_measure_log3]]
  (claims checked on the page images, proof not checked). Its bound
  mu(ln 3) <= 5.1163051 (Corollary 1, p. 266) is read off a joint
  measure, not a single-logarithm one: Theorem 1 (p. 266) gives, for
  every eps > 0, an effectively computable positive integer H_0(eps)
  with |p + q_1 ln 2 + q_2 ln 3| >= H^(-4.1163051-eps) for all
  integers p, q_1, q_2 with H = max(|q_1|, |q_2|) >= H_0(eps), a
  linear independence measure nu in the sense of p. 265, where
  mu(alpha) = nu(1, alpha) + 1. The corpus's own one-line deduction
  from that statement, which no retained review has examined and no
  claim consumes: put p = 0, q_1 = -a, q_2 = b with
  1 < a/b < 2 and b >= H_0(eps) (every other a/b lies more than 0.41
  from log2(3)), so b <= H = a < 2b; then
  b ln 2 |log2(3) - a/b| = |b ln 3 - a ln 2| >= H^(-4.1163051-eps)
  > (2b)^(-4.1163051-eps), and since eps is arbitrary, log2(3) has
  irrationality exponent at most 5.1163051, with a threshold that is
  effectively computable and not printed. A non-source, excluded by
  its threshold, not by shape: H_0(eps) is not printed, so neither a
  q0 nor a kappa valid for every q >= 1 is in print; its exponent
  heads the sharpening bench below. Salikhov's 2007 bound
  mu(ln 3) <= 5.125..., by an analytic method, is known here only as
  later papers report it (Wu and Wang's introduction, p. 265, and the
  introduction of the 2018 paper below, p. 18); his paper was not
  read. I. V. Bondareva, M. Yu. Luchin and V. Kh. Salikhov,
  "Symmetrized polynomials in a problem of estimating of the
  irrationality measure of number ln 3", Chebyshevskii Sbornik 19
  (2018), no. 1, 15-25 (in Russian;
  [[../library/bondareva_luchin_salikhov_2018_symmetrized_polynomials_ln3/_index|carded at bondareva_luchin_salikhov_2018_symmetrized_polynomials_ln3]];
  Theorem 1 and Corollary 1 read on the page image of p. 18, proof not
  checked), state
  a joint measure of the same shape with a slightly smaller exponent:
  |h_1 ln 2 + h_2 ln 3 + h| > H^(-4.116201) for all integers h_1,
  h_2, h with H = max(|h_1|, |h_2|) >= H_0, and
  mu(ln 3) <= 5.116201. The deduction above, applied to that
  statement, would give log2(3) irrationality exponent at most
  5.116201. A non-source for the same reason, and not on the bench
  below: H_0 occurs only as the threshold in the hypotheses of
  Theorem 1 (p. 18), of Lemma 5 (p. 22) and at the end of the proof
  (p. 23), read on the page images; a search of the PDF's text layer
  finds no value for it, and none of the three calls it effectively
  computable. A measure for ln 3 alone,
  such as Salikhov's as reported or either paper's Corollary 1 taken
  by itself, does not bound log2(3); only the joint form does.
  WARNING for consumers: no exponent from these measures, 5.1163051,
  5.116201 or any figure above them, is a usable L3 measure, since
  none comes with a kappa or q0 in print.
- **Holonomy program** (Calegari-Dimitrov-Tang genre, incl.
  arXiv:2408.15403 and arXiv:2510.04156): no named (mu, kappa, q0)
  for the (ln 2, ln 3) plane in the parts read for this claim;
  both installments are held at
  the rational-approximation shelf, whose [[../library/calegari_dimitrov_tang_2024_holonomy_bounds/_index|Calegari-Dimitrov-Tang 2024]] and [[../library/calegari_dimitrov_tang_2025_holonomy_bounds/_index|Calegari-Dimitrov-Tang 2025]] cards carry this page's re-check charge -- the re-check itself
  (reading for a named measure the full effective development, which
  the 2025 survey defers to future work) remains open -- a potential
  future sharpening source.
- **Rhin-Toffin 1986** (J. Number Theory 24, 284-297): superseded for
  this triple (Wu 2003 p. 907 replaces a Rhin-Toffin measure for a
  related pair); the 1987 seminar Proposition is the best-of-family
  for (ln 2, ln 3).
- **Interpolation-determinant exponent for pi** (release manuscript): the
  [[../library/openai_2026_irrationality_exponent_of_pi_is_2/_index|OpenAI release preprint claiming mu(pi) = 2]]
  claims, for every nu > 2, |pi - p/q| >= q^(-nu) for all integers p and
  all q >= Q(nu), by an interpolation determinant on logarithmic curves
  whose centers approximate the periods 2 pi i j of the exponential
  ([[../library/openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1|Theorem 1.1, page 1]];
  unrefereed; claims checked and formally verified by a Lean build). A
  non-source, excluded
  on two independent grounds, neither of them shape: the paper states that
  its threshold Q(nu) is not effective, so it carries no (mu, kappa, q0) of
  the polynomial form 1/(kappa q^mu) this claim consumes; and it concerns
  pi alone, naming no logarithm of a rational and no linear form in log 2
  and log 3. Whether the construction (interpolation centers at
  approximations to the zeros of e^z - 1) yields any exponent for
  log2(3), a question the paper does not ask, is claimed for a two-torus
  version of it with centers (3^j, 2^j, 0):
  [[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Chudnovsky's Theorem 11.1 (arXiv:2610.28079v1, unrefereed; claims checked, proof not checked)]]
  states mu(log a / log b) <= 3 for multiplicatively independent positive
  rationals, hence mu(log2(3)) <= 3 if it holds, with no threshold or
  constant computed.
  That answer does not serve this claim or the leads
  that ride its explicit constants,
  [[research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure/_index|two_log_second_measure, whose j >= 4500 leg needs a constant floor out to a computed q0]]
  and
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/measure_discharges_lc_s/_index|measure_discharges_lc_s, which pays the keyhole's (LC) and (S) holes with EIM(14.3, 360, 1)'s explicit thresholds]];
  it would reach the sharpening bench only if its source called its
  threshold effectively computable, and would serve the claim only with
  a computed threshold, the conditions the bench already sets.
- **Ineffective linear-form measures** (Chudnovsky 2026):
  [[../library/chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1|Theorem 1.1 of arXiv:2611.30820v1]]
  bounds |u0 + u1 ln 2 + u2 ln 3| below by
  C max(1, |u0|, |u1|, |u2|)^(-2-eps) for every eps > 0, the best possible
  exponent, with a constant C that the paper states is not effective;
  [[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary 11.5 of arXiv:2610.28079v1]]
  gives the same exponent for the form with u0 = 0, its constant given no
  value. Both are unrefereed preprints, claims checked. Non-sources,
  excluded by effectivity, not shape: neither source calls its constant
  effectively computable, so neither yields a (mu, kappa, q0) with kappa
  and q0 in print, and neither reaches the sharpening bench.
- **The Lean development of the Riemann hypothesis** (2026;
  [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
  development that proves the Riemann hypothesis and the Riemann
  hypothesis for Dirichlet L-functions]]): a non-source. Its five
  theorems concern the zeros of the Riemann zeta function and of
  Dirichlet L-functions, not linear forms in 1, ln 2 and ln 3. A search
  of its source by the names of the results and of their authors, at
  the cleanup commit its card names, found no lower bound for linear
  forms in logarithms, no effective irrationality measure, no Padé
  construction and no finiteness theorem for S-unit equations; a search
  by name is not a proof of absence. Nothing in this ledger changes.

## The sharpening bench

The bench holds asymptotic exponents whose sources call the validity
threshold H0(eps) effectively computable. Bondareva, Luchin and
Salikhov's 4.116201 of 2018 (the "Measures for ln 3" entry above) is
not admitted, since its source does not call its threshold
effectively computable; it is smaller than Wu and Wang's exponent by
about 0.0001 and would lower the Wu-Wang figure below (2^102.5) by
about 0.002 bits. The smallest on the bench is Wu and Wang's:
Theorem 1 of Wu-Wang 2014 (p. 266) gives exponent 4.1163051 for the
joint form in 1, ln 2, ln 3, which
by the deduction in the "Measures for ln 3" entry above would give
mu_eff(L3) <= 5.1163051 + eps. Wu 2003 (p. 911, improving Rhin's
7.616) gives nu(1, ln 2, ln 3) <= 7.6155, which would give
mu_eff(L3) <= 8.6155 + eps. In both, H0(eps) is effectively computable
and NOT printed anywhere located. Computing H0(eps) from the Rhin/Wu
or Wu-Wang construction is new derivation work, out of scope for a
published-constants claim. If a consumer ever needs the kill threshold
below ~2^295, this is the route. By the claim's consumption line,
(mu - 1) log2 O + log2 kappa + log2(N + 2) + 53/100 at N = O = 10^6,
with log2 kappa left out (it is positive, and by the corpus's own
arithmetic a constant drawn from either joint measure is at least
(log2 3)^nu ln 2, about 2.2 bits for Wu-Wang and 4.5 for Wu, so each
figure is a floor): at mu around 8.62 the u=1 depth-reduction
threshold drops to about 2^172.3, and at mu = 5.1163051 to about
2^102.5; rounded up to whole powers of two, as 294.04 is to 2^295,
roughly 2^173 and 2^103. Both figures also leave out the eps (about
0.2 bits for each 0.01 of eps), and the measure behind each holds
only above its unprinted threshold. Reopen only with a computed q0.
