---
name: theory/g1_tower/L328_rhin87_effective_measure
desc: |
  L328 (the anchored depth law): the named effective irrationality
  measure |log2(3) - p/q| > 1/(360 q^14.3) for all p and q >= 1 --
  EIM(14.3, 360, 1), two-sided, strict, no exceptional q --
  derived from Rhin's 1987 Proposition via a certified window and
  exact 10th-power arithmetic; equivalently the CF-denominator
  control q_(k+1) < 360 * q_k^13.3; under the u=1 depth-reduction
  formula the G1 u=1 / door G2'-Z kill fires at X_f >= 2^295
  (threshold certified in (294.03, 294.05) at N = O = 10^6). Proved;
  provenance grade stated on-page.
tags: []
sources: []
id: L328
statement: |
  The named effective irrationality measure for L3 = log2(3): for ALL
  integers p and ALL integers q >= 1,
  |log2(3) - p/q| > 1 / (360 * q^(143/10)),
  i.e. EIM(mu, kappa, q0) = (14.3, 360, 1) -- TWO-SIDED, STRICT,
  EFFECTIVE (every constant explicit), no exceptional q. Exactness
  convention: 14.3 = 143/10, and x^(14.3) is the positive real t with
  t^10 = x^143, so every verification comparison is a 10th-power
  exact-rational comparison; no floats anywhere in the chain. Derived
  from Rhin's 1987 Proposition (p. 160: for rational integers u0, u1,
  u2 with H = max(|u1|, |u2|) >= 2,
  |u0 + u1 ln 2 + u2 ln 3| >= H^(-13.3)) via the certified window
  79/50 < log2(3) < 8/5 with strict 1/205 floors: Case A (outside the
  window, including all p <= 0 and all q = 1) never uses Rhin and
  closes by 1/205 > 1/(360 q^(14.3)); Case B (inside the window) has
  H = p >= 2 with (u0, u1, u2) = (0, -p, q), and closes via the
  certified kappa bracket (8/5)^133 * ln2_hi^10 < 360^10.
  CF-denominator control form (equivalent consumption interface):
  the continued-fraction denominators of log2(3) satisfy
  q_(k+1) < 360 * q_k^(133/10) for all k >= 0 -- from the measure
  against the Dirichlet bracket |log2(3) - p_k/q_k| < 1/(q_k q_(k+1)).
  Consumption (the G1 u=1 lane / door G2'-Z): under the u=1
  depth-reduction formula, kill at log2 X_f > (133/10) log2 O +
  log2 360 + log2(N + 2) + 53/100; at N = O = 10^6 the right side is
  certified to lie in (294.03, 294.05), so any X_f >= 2^295
  comfortably kills. [map: none consumed -- pure diophantine
  approximation; the consumption line is stated for the G1 u=1 lane,
  whose own provenance rides with the reduction, not with this claim]
status: proved
tier: 1
lean: Collatz.L328.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-11-25T13:36:44Z
---

# theory/g1_tower/L328_rhin87_effective_measure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L328_rhin87_effective_measure/_proof|_proof]]: Proof of L328: Rhin's 1987 Proposition (consumed as published,
provenance chain stated), the exact ln-to-log2 normalization, the
certified window 79/50 < log2(3) < 8/5 with strict 1/205 floors,
the Case A / Case B split with the H = p >= 2 hypothesis check,
the two-sided kappa bracket, strictness and sidedness accounting,
the CF-denominator control form, and the G1 u=1 consumption
threshold certified in (294.03, 294.05).

[[theory/g1_tower/L328_rhin87_effective_measure/evidence/_index|evidence/]]: Machine evidence for L328: window and two-sided kappa
certifications, triple-route L3 certification (series brackets,
integer-monomial Gauss-map CF, shared log2 enclosure), the measure
on all certified convergents/semiconvergents and a dense rational
battery, both planted negative controls, the CF-denominator
control form, and the consumption threshold by two unrelated
routes.

[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|sources_and_sharpening]]: The L328 source ledger: the carded primary and its corroborating chain
for Rhin's 1987 Proposition (Wu 2000 thesis p. 82, Waldschmidt,
Simons-de Weger, with Wu 2003 / Zudilin 2004 digit-level
cross-checks), the candidate families examined and excluded with
exact reasons (two-log Baker genre, measures for ln 3, holonomy
program), and the sharpening bench: Wu-Wang's 4.1163051 and Wu's
7.6155 asymptotics have no printed validity threshold -- reopen only
with a computed q0.

***

**Significance.** This is the anchored depth law of the G1 tower: the
transcendence input that converts "an orbit returns from a great
2-adic depth" into a contradiction with an explicit, named constant.
Qualitative irrationality of log2(3) forbids exact coincidences
between powers of 2 and 3 but bounds nothing; a named effective
measure EIM(mu, kappa, q0) prices every rational approximation at
every scale. The exponent mu = 14.3 and constant kappa = 360 are the
whole point: the G1 u=1 return channel and the G2'-Z door consume the
measure through a depth-reduction formula whose kill threshold is
polynomial in the measure's constants, and (14.3, 360, 1) lands that
threshold at X_f >= 2^295 (the deep-horn ladder's anchor). Among
every published family examined -- two-log Baker-genre bounds
(Laurent-Mignotte-Nesterenko's exp-quadratic in log B, wrong shape;
Matveev's polynomial, with an exponent far above Rhin's), asymptotic
joint measures for 1, ln 2, ln 3, among them the 2014 measure behind
mu(ln 3) <= 5.1163051 (no printed validity threshold) -- Rhin's 1987
Proposition is the only input with every constant in print; see
[sources_and_sharpening.md](sources_and_sharpening.md) for the full
candidate ledger and the sharpening bench. The wall names this
object too:
[[research/wall/strips/twin_strip_finiteness_l321/doors/pinch_pipeline/_index|the
strip face's walled pinch_pipeline door (on L321) states as its
sole reopening condition exactly this measure, aimed at rigidifying
the width-L3 mechanical/Sturmian stratum]] -- with the scope caveat
that a measure serves the availability arithmetic there (taming
partial quotients), never a recurring CF-growth lower bound; that
correction and the routing of the residue ride on the door and on
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|L441's
availability door]]. Beyond the tower, the
measure is the named missing ingredient of the models_computation
survival line's periodic-vs-aperiodic comparison:
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|L47's
exact_rate door]] and
[[research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|L492's
reopened spectral program]] record it as the effective Diophantine
control on the driving Sturmian slope (the reciprocal of log2 3, an
elementary transfer) -- prospective consumption gated behind those
doors' own riders, not a dependency in either direction.

**Provenance grade (load-bearing, primary-confirmed).** The primary
Rhin 1987 text is carded as [[../library/rhin_1987_pade_effective_measures/proposition|the Rhin card's Proposition page (p. 160; claims checked, proof not verified)]] and read directly: the Proposition (p. 160) states, for integers u0,
u1, u2 with H = max(|u1|, |u2|) >= 2, inequality (7)
|u0 + u1 log 2 + u2 log 3| >= H^(-13.3) with no threshold, the
effectively calculable H0 attaching only to the asymptotic companion
(8) at exponent 7.616 -- exactly the form this claim consumes, on
exactly the seam the fresh-context pass attacked. Three independent
published restatements corroborate -- Wu's 2000 Metz doctoral thesis,
directed by Rhin, p. 82 Proposition III-1.1 (the page image, `evidence/assets/wu2000_p82_prop_III_1_1.png`, was a committed input and is not held, since no license on record permits its redistribution), Waldschmidt's lecture notes (IMSc Report 116, ch. 12),
and Simons-de Weger's Lemma 12 proof as the authors' later revision prints
it -- plus two digit-level cross-checks (Wu 2003, crediting Rhin with the
7.616 measure under the same height convention;
[[../library/zudilin_2004_arxiv_rhin/_index|Zudilin 2004]], printing Rhin's
six polynomial exponents digit for digit as Wu's thesis lists them;
Zudilin's Theorem 3 bounds an irrationality exponent and is not the
effective inequality (7) consumed here). With the primary confirmed by direct
read, the residual transcription risk is closed; every named source
is carded at the shelf. Full chain:
[_proof.md](_proof.md) and
[sources_and_sharpening.md](sources_and_sharpening.md).

**A third consumption interface (prospective).** Beside the two
consumers above, the divergence area's zeta lane publishes a demand
shaped for this claim:
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|L270's
f_bound_deep_regime door]] asks for a convergent-gap bound on the
near-critical cells of log2 3 -- how often and how tightly 3^k can
approach 2^A -- produced in a Diophantine lane and consumed through
L270's citable interface as truncation control for the realization
zeta. This measure is the "how tightly" floor at every cell and the
CF-denominator control the "how often"; the door stands open, no
consumption is recorded, and nothing on this page rides on the
edge.

**How to verify.** Re-derive the statement against [_proof.md](_proof.md):
the exact normalization identity, the four window power comparisons
with the two 1/205 floor identities, the Case A/Case B split with the
H = p >= 2 hypothesis check (q = 1 is vacuously Case A: no integer
lies in (79/50, 8/5)), the kappa bracket, and the strictness
accounting. Then run `python3 evidence/main.py --quick` (~0.3 s) or
in full mode (no flag, ~2 s; denser battery and large-q spots -- both
modes certify exactly 14 continued-fraction terms). The evidence
merges the strongest checks of the claim's two independent harness
designs: certified series brackets for ln 2 / ln 3 cross-pinned
against a pure integer-monomial Gauss-map continued fraction of
log2(3) (no series) and against the shared `tools` log2 enclosure
(three independent certification routes must agree); the measure
verified by exact 10th-power comparisons on every certified
convergent, semiconvergent, and a dense rational battery; the
two-sided kappa honesty bracket (8/5)^13.3 * ln 2 in (359, 360); two
planted negative controls that isolate both failure paths (a fake
EIM(2, 3) first violated at the convergent 19/12 after passing the
early convergents; a fake EIM(10, 1) violated exactly at q = 1); the
consumption threshold certified by two unrelated routes (a
single-shot integer bit-length pin and a rational bracket).

**Standing.** Proved, in the precise sense the page states: the
derivation from Rhin's Proposition to EIM(14.3, 360, 1) is exact and
machine-certified end to end, and the source theorem itself is
consumed as published under the load-bearing, primary-confirmed
provenance grade above -- trusted as published on a single
Pade-approximant chain, one method, one primary, one derivation (the
single-source rider the two_log_second_measure lead prices). The
declaration named in the `lean:` field, `Collatz.L328.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); it proves the measure without
consuming Rhin's Proposition, by a Pade construction on Rhin's
integrals over [2, 3] and [3, 4], Chebyshev's bound on lcm(1, ..., n)
and an exact sweep of the convergents of log2(3) below 10^43. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded
(tier 1). The
claim consumes no Collatz mathematics and no other claim in this
corpus; the consumption line's depth-reduction formula (including its
53/100 constant) is consumed as conditional arithmetic whose
provenance rides with the G1 u=1 reduction, not with this measure --
what is certified here is the arithmetic OF the consumption: the
threshold value, its interval, and the safe rounding direction
53/100 > log2(1/ln 2). Tier 1, citing the grade of the independent
refutation-charge whole-claim review retained under
[[theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
as of 2026-09-18 the reviewer (fresh-context session,
Claude Fable 5.1; `report.md`) attacked the transcription of Rhin's
(7) against the primary's p. 160 and the pinned Wu page, the
H = p >= 2 hypothesis seam, the kappa bracket two-sidedly with its
own bracket of ln 2, the window floors as exact integer comparisons,
the CF control, the consumption arithmetic by a third route and the
evidence program with six planted controls, and returned
**refutation-failed** with seven low or informational findings, none
load-bearing; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) re-derived every load-bearing step
itself, ruled the reviewer's disclosed over-read of this card's body
non-voiding, graded the report **PASS** and asserted tier 1 for the
derivation from Rhin's published Proposition (7) to
EIM(14.3, 360, 1), the CF-control form and the consumption arithmetic
under its stated hypothesis. The tier does not certify Rhin's proof
(library read status "claims checked; proof not verified") or the
u=1 depth-reduction formula; both disclosures stand above. Per the
record's Finding 1, the statement's "equivalent consumption
interface" is read as the forward implication (measure to CF
control, proved); the reverse holds with the same exponent but not
provably the constant 360, as `_proof.md` section 5 concedes. The
record's legs are its own (`indep_check.py`, `grader_check.py`);
`evidence/main.py` merges the author's harness with legs from an
earlier fresh-context harness design, a provenance fact that carries
no standing. This card is filed first in the pair L328 then L376:
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] consumes this
measure in its clause (b), and its own graded acceptance (under
`L376_no_u1_return_pw/evidence/verify/refutation_review/`)
takes effect once this claim stands at tier 1, with no new review of
L376. The reviewed text is the current mathematical text: the
statement field and the checks of `evidence/main.py` are unchanged
since the review's subject revision of 2026-09-17; that program
differs from it in one docstring sentence, which states the harness
provenance only and points at the retained record, as the grade's
second condition specifies (Finding 5), and in the wording of its
consistency leg, whose docstring and label call 8.6155 Wu's
asymptotic exponent rather than the record (the comparison is
unchanged); `_proof.md` differs from it
by a separator line added below its heading (no words changed), by the
source glosses and by the wording recorded below, and the filing of
2026-09-18 changed this card's body, `evidence/_index.md` and the
`evidence/verify/` pages only. Two companion pages the review read
changed afterwards, outside the statement, the proof and
`evidence/main.py`: the Rhin proposition page's asymptotic companion
(8) was corrected to the print's `H >= H_0` (the bound (7) this claim
imports is unchanged, and the record's attack A1 says the proof never
uses (8)), and the excluded-families entry of
`sources_and_sharpening.md` was corrected to read Matveev's
Corollary 2.3 (display (2.6), p. 1219) as a polynomial measure
excluded by constants, not shape; and the same page's "Candidate
families examined and excluded" list gained non-source entries for the
release manuscript on the irrationality exponent of pi, for
Chudnovsky's two 2026 preprints on logarithms of rationals, one of which
the release entry cites for its log2(3) question, and for the Lean
development of the Riemann hypothesis; the same page's entry on
Bryansk-school single-log measures was corrected and renamed
"Measures for ln 3": it reads Wu and Wang's Theorem 1 (p. 266) as a
joint measure for 1, ln 2 and ln 3 with an unprinted threshold, and
adds the corpus's own one-line deduction from it, which the retained
review did not examine and no claim consumes, that log2(3) has irrationality
exponent at most 5.1163051, and it records the joint measure of
Bondareva, Luchin and Salikhov (2018), exponent 4.116201, as a further
non-source that the bench does not admit, since its source does not
call its threshold effectively computable; the page's sharpening bench
now states its
admission rule, names Wu and Wang's exponent 4.1163051 beside Wu's
7.6155 and prices both at N = O = 10^6 with the constant and the eps
left out; the page's `desc` and opening paragraph name the measures
for ln 3 and both asymptotic exponents, and its two passages on
Chudnovsky's preprints, one in the release-manuscript entry and one in
the entry on ineffective linear-form measures, state the bench's
admission rule in the same terms; and that
examined text changed in three more places: the Rhin proposition
page's read status records that the chapter prints no proof of (7),
only the computation it rests on (the best simultaneous approximations
of ln 2 and ln 3 for q <= 7.32 * 10^12, p. 160) -- the Proposition's
statement and this claim's derivation are unchanged, and the tier
never certified Rhin's proof; the Simons-de Weger corroboration in
`sources_and_sharpening.md` cites p. 11 (the proof of Lemma 12) and
the authors' later revision, which was not compared with the published
text; and its Waldschmidt citation names IMSc Report 116. The `desc`
also regained the "under the u=1 depth-reduction formula" qualifier
(the grade's Finding 2). Section 2 of `_proof.md` was corrected to the
print's `H >= H_0` for companion (8), to place the integrals over
[2, 3] and [3, 4] in Rhin's Appendix (p. 162) as the route to (8), not
(7), and to drop a sentence saying the evidence run checks a hash of
the Wu page image, which it does not; section 4.2 now says
Simons-de Weger's u0 = 0 application is read in the authors' 2010
revision. The citation glosses of `sources_and_sharpening.md` were
reworded (a source's status and version, its holding wording, and the
holonomy row's description), and `_proof.md` and the Rhin proposition
page were reworded where they called the papers held. None of these
changes touches the statement, a step of the derivation or a check of
`evidence/main.py`; the docstring sentence is a correction outside the
statement field made exactly as the grade specifies, so the record
stays in force. The Rhin 1987 PDF
whose printed pages 159-161 the record examined is no longer held in
the repository, so the page images it cites are no longer reproducible
from the tree; the record stands as examined. Promotion to tier 2
would run only through the kernel.
The known sharpenings (asymptotic exponents with no printed validity
threshold: Wu-Wang's 4.1163051 of 2014, which would lower the kill
threshold to no less than roughly 2^103, and Wu's 7.6155 of 2003, to
no less than roughly 2^173, both figures before the constant and the
eps, if a threshold were ever computed) are bench notes, not defects:
[sources_and_sharpening.md](sources_and_sharpening.md).

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the area's quantitative backbone: the anchored depth law
whose named constants set the u = 1 kill threshold and the fence
stack every return-side kill is priced against]].

## Roadmap

- [x] Proved: the derivation from Rhin's Proposition to
  EIM(14.3, 360, 1) is exact and machine-certified end to end --
  triple-route L3 certification, both planted negative controls, and
  the consumption threshold (294.03, 294.05) by two unrelated routes.
- [x] Tier 1: the record under
  `evidence/verify/refutation_review/` -- the subject as of
  2026-09-18 and paths, the fresh-context reviewer's report
  (verdict refutation-failed) with its runnable check, and the
  separate grader's grade (PASS, tier 1 asserted for the derivation
  from Rhin's (7), the CF-control form and the consumption
  arithmetic under its stated hypothesis) with its spot-check;
  filed before L376, whose acceptance rides on this standing.
- [ ] The grade's recommended, non-blocking wording repairs:
  "equivalent consumption interface" to "equivalent up to the
  constant" or "consequence form" (Finding 1) and `L3` as notation
  avoided in the statement field (Finding 6), both statement
  revisions; the "under the u=1 depth-reduction formula" qualifier
  is restored in the `desc` (Finding 2). Any such edit moves the text off
  the reviewed subject, and the Standing must then say so.
- [x] The grade's second condition: the `evidence/main.py` docstring,
  `evidence/_index.md` and this card's Standing state the harness
  provenance only and point at the retained record.
- [x] Provenance grade stated and load-bearing: the Proposition is
  consumed as published under the primary-plus-corroboration chain
  with two digit-level cross-checks; residual transcription risk
  closed by the direct primary read.
- [x] The primary Rhin 1987 text is carded on the linear-forms shelf
  and read directly: Proposition p. 160 confirms (7) at H >= 2 with
  no threshold, H0 attaching only to companion (8) -- the provenance
  chain rests on the primary beside both cross-checks.
- [ ] The sharpening bench: Wu-Wang's 4.1163051 and Wu's 7.6155
  asymptotics have no printed validity threshold -- reopen only with a
  computed q0 (a kill threshold no lower than roughly 2^103 and 2^173,
  before the constant and the eps); see
  [sources_and_sharpening.md](sources_and_sharpening.md).

**Next:**

1. Reopen the exponent only if a validity threshold for Wu-Wang's
   4.1163051 or Wu's 7.6155 asymptotic is ever computed (a kill
   threshold no lower than roughly 2^103 or 2^173, before the constant
   and the eps); nothing else on the bench beats (14.3, 360, 1).

## Research

Approaches and exploratory work concerning L328 are collected in
[[research/g1_tower/rhin87_effective_measure_l328/_index|its research collection]].
