---
name: theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening
desc: |
  The L328 source ledger: the held primary and its corroborating chain for
  Rhin's 1987 Proposition (Wu 2000 thesis p. 82, Waldschmidt,
  Simons-de Weger, with Wu 2003 / Zudilin 2004 digit-level
  cross-checks), the candidate families examined and excluded with
  exact reasons (two-log Baker genre, Bryansk single-log school,
  holonomy program), and the sharpening bench: Wu's 7.6155 asymptotic
  has no printed validity threshold -- reopen only with a computed q0.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T22:39:30Z
---

# theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening

[[theory/g1_tower/L328_rhin87_effective_measure/_index|..]]

***

The claim needs one published input: an effective irrationality
measure for L3 = log2(3) of polynomial shape 1/(kappa * q^mu) with
every constant in print. This page records where that input comes
from, what was examined and excluded, and the one known sharpening.

## The provenance chain for Rhin's Proposition

Primary (held in-tree at
[[../library/rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf|rhin_1987_pade_effective_measures.pdf]]
and read directly): G. Rhin, "Approximants de Padé et
mesures effectives d'irrationalité", Séminaire de Théorie des
Nombres, Paris 1985-86, Progress in Mathematics 71, Birkhäuser, 1987,
pp. 155-164, Proposition on p. 160. MR 90k:11089.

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
   companion. The page image is held at
   `evidence/assets/wu2000_p82_prop_III_1_1.png` (a committed input under the
   evidence law); the full thesis is held in-tree at
   [[../library/wu_2000_linear_independence_thesis/wu_2000_linear_independence_thesis.pdf|wu_2000_linear_independence_thesis.pdf]]
   and is openly hosted by the Université de Lorraine repository
   (docnum.univ-lorraine.fr, record 2000METZ011S via theses.fr).
2. **Waldschmidt** (lecture notes, "Linear independence of logarithms of
   algebraic numbers", The Institute of Mathematical Sciences, Madras,
   IMSc Report 116 (1992), version dated 29 August 2016; held in-tree at
   [[../library/waldschmidt_2016_linear_independence_logs/waldschmidt_2016_linear_independence_logs.pdf|waldschmidt_2016_linear_independence_logs.pdf]]),
   ch. 12 p. 12-4: "for rational integers b0, b1, b2 with
   B = max{|b1|, |b2|} >= 2,
   |b0 + b1 log 2 + b2 log 3| >= B^(-13.3)", with 7.616 only "for
   sufficiently large B" (log = ln throughout the notes; the B >= 2
   validity condition explicit).
3. **Simons-de Weger**, "Theoretical and computational bounds for m-cycles of
   the 3n+1 problem", Acta Arith. 117 (2005) 51-70 (held in-tree at
   [[../library/simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]],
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

Digit-level cross-checks: Wu 2003 (Math. Comp. 72, p. 902; held in-tree at
[[../library/wu_2003_linear_independence_logs/wu_2003_linear_independence_logs.pdf|wu_2003_linear_independence_logs.pdf]])
credits Rhin with the 7.616 linear independence measure for {1, ln 2, ln 3}
under the same height convention;
[[../library/zudilin_2004_arxiv_rhin/theorem_3|Zudilin 2004 (arXiv:math/0404523, Theorem 3 "after Rhin")]]
lists Rhin's six polynomial exponents 0.552418, 0.704324,
0.447582, 0.109072, 0.038934, 0.054368 -- digit-for-digit the list printed under
Proposition III-1.1 in Wu's thesis (and Zudilin's rescaled quadratics are the
same polynomials: 17x^2 - 102x + 144 = 9(17z^2 - 34z + 16) under x = 3z). All
five sources trace to one and the same Proposition (the first three restate (7);
Wu 2003 and Zudilin reach it only through the 7.616 companion and the polynomial
data), and the primary text itself is held on the linear-forms shelf and read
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
  [[../library/matveev_2000_linear_forms/_index|held print]], is first
  power in ln(eB), a polynomial measure whose exponent
  C_1(n) D^2 Omega ln(eD) is far above Rhin's; excluded by constants,
  not shape. Simons-de
  Weger say exactly this: for x log 2 + y log 3, Rhin's result is
  best.
- **Bryansk-school single-log measures** (Salikhov school; e.g.
  mu(ln 3) <= 5.1163051, Wu-Wang 2014): measures for a SINGLE
  logarithm of a rational do not transfer to the ratio
  ln 3 / ln 2 -- the ratio needs the joint linear form in 1, ln 2,
  ln 3. No direct published mu(log2 3) below 8.616 + 1 was found in
  this school. WARNING for consumers: an illustrative mu = 5.2 in a
  reduction table resembles the mu(ln 3) record; it is NOT a usable
  L3 measure.
- **Holonomy program** (Calegari-Dimitrov-Tang genre, incl.
  arXiv:2408.15403 and arXiv:2510.04156): no named (mu, kappa, q0)
  for the (ln 2, ln 3) plane as of the sweep behind this claim;
  both installments are held at
  the rational-approximation shelf, whose [[../library/calegari_dimitrov_tang_2024_holonomy_bounds/_index|Calegari-Dimitrov-Tang 2024]] and [[../library/calegari_dimitrov_tang_2025_holonomy_bounds/_index|Calegari-Dimitrov-Tang 2025]] cards carry this page's re-check charge -- the re-check itself
  (reading the full development for a named measure) remains open --
  a potential future sharpening source.
- **Rhin-Toffin 1986** (J. Number Theory 24, 284-297): superseded for
  this triple (Wu 2003 p. 907 replaces a Rhin-Toffin measure for a
  related pair); the 1987 seminar Proposition is the best-of-family
  for (ln 2, ln 3).
- **Interpolation-determinant exponent for pi** (release manuscript, read
  2026-10-06): the
  [[../library/openai_2026_irrationality_exponent_of_pi_is_2/_index|OpenAI release preprint claiming mu(pi) = 2]]
  claims, for every nu > 2, |pi - p/q| >= q^(-nu) for all integers p and
  all q >= Q(nu), by an interpolation determinant on logarithmic curves
  whose centres approximate the periods 2 pi i j of the exponential
  ([[../library/openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1|Theorem 1.1, page 1]];
  unrefereed; claims checked, proof not verified). A non-source, excluded
  on two independent grounds, neither of them shape: the paper states that
  its threshold Q(nu) is not effective, so it carries no (mu, kappa, q0) of
  the polynomial form 1/(kappa q^mu) this claim consumes; and it concerns
  pi alone, naming no logarithm of a rational and no linear form in log 2
  and log 3. Open question, filed and not pursued: whether the construction
  (interpolation centres at approximations to the zeros of e^z - 1) yields
  any exponent for log2(3), even an ineffective one -- the paper does not
  ask it. A positive answer would still not serve this claim or the leads
  that ride its explicit constants,
  [[research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure/_index|two_log_second_measure, whose j >= 4500 leg needs a constant floor out to a computed q0]]
  and
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/measure_discharges_lc_s/_index|measure_discharges_lc_s, which pays the keyhole's (LC) and (S) holes with EIM(14.3, 360, 1)'s explicit thresholds]];
  it would reach the sharpening bench only with a computed threshold, the
  same condition the bench already sets.

## The sharpening bench

The asymptotic record is nu(1, ln 2, ln 3) <= 7.6155 (Wu 2003,
p. 911, improving Rhin's 7.616), which would give
mu_eff(L3) <= 8.6155 + eps -- but the validity threshold H0(eps) is
effectively computable and NOT printed anywhere located. Computing
H0(eps) from the Rhin/Wu construction is new derivation work, out of
scope for a published-constants claim. If a consumer ever needs the
kill threshold below ~2^295, this is the route: at mu around 8.62 the
u=1 depth-reduction threshold drops to roughly 2^173. Reopen only
with a computed q0.
