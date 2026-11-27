---
name: theory/wall/foundations/L31_divergent_boundary_conditions
desc: |
  L31 (divergent boundary conditions): exact orbit algebra
  2^e n_k = 3^a n_0 + rho_k; odd-density trichotomy (universal
  floor 1/3, convergent value exactly 1/3, divergence window
  [log2/log6, 1/2], hypothetical cycles strictly below); growth
  envelope sqrt(3/2) per step; T-side threshold log2/log3;
  empirical-limit measures with mu[1] in [log2/log6, 1/2] and the
  rigidity room > 1/20 over the natural odd frequency 1/3 (exact:
  2^60 > 6^23). All pointwise. Proved; map: C, T-side recoding.
tags: []
sources: []
id: L31
statement: |
  C is the charter map and T the shortcut map (the shared tools
  package fixes the definitions). Fix a positive integer n_0 with
  orbit n_k = C^k(n_0) and parity itinerary s = pi(n_0) (L30);
  write a(k) = #{j < k : s_j = 1} for the odd steps before C-time
  k, e(k) = k - a(k), alpha_k = a(k)/k. "Divergent" means
  n_k -> infinity (equivalently unbounded, L29). All logarithm
  comparisons below are exact inequalities between integer powers,
  except the elementary bounds log(1 + x) <= x (in (ii) and
  (iii)(d)) and log 6 > 1, i.e. 6 > e (in (iii)(d)); nothing is
  asserted through floating point. (i) EXACT ORBIT
  ALGEBRA: for all k, 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, where
  rho_0 = 0, rho_{k+1} = 3 rho_k + 2^{e(k)} at an odd step and
  rho_{k+1} = rho_k at an even step; in closed form rho_k = sum
  over odd steps j < k of 3^{a(k)-a(j)-1} 2^{e(j)}. Hence
  rho_k >= 0, with rho_k > 0 once an odd step has occurred, and
  n_k >= 3^{a(k)} n_0 / 2^{e(k)}. (ii) LOG ACCOUNTING:
  log n_k - log n_0 = a(k) log 3 - e(k) log 2 + E_k with
  E_k = sum over odd steps j < k of log(1 + 1/(3 n_j)); always
  0 <= E_k <= a(k) log(4/3) and E_k <= sum over those j of
  1/(3 n_j); on a divergent orbit E_k = o(k). (iii) ODD-DENSITY
  TRICHOTOMY: (a) golden-mean ceiling: a(k) <= ceil(k/2) for all
  k >= 1, so limsup alpha_k <= 1/2; (b) universal floor: every
  positive orbit has liminf alpha_k >= 1/3; an orbit that reaches
  1 has alpha_k -> 1/3 exactly, and on the trivial cycle (1, 4, 2)
  every inequality in the chain is tight; (c) divergence window:
  a divergent orbit has liminf alpha_k >= log 2 / log 6, so its
  prefix densities are asymptotically confined to
  [log2/log6, 1/2]; graded refinement: a divergent orbit has
  liminf alpha_k >= (log 2 + c)/log 6 where c := liminf
  (log n_k)/k >= 0; growth envelope: every positive orbit has
  n_k <= n_0 2^{(k+3)/2}, and every divergent orbit has
  limsup (log n_k)/k <= (1/2) log(3/2) — no positive orbit
  outruns sqrt(3/2) per step asymptotically;
  (d) hypothetical cycle densities (calibration only; NO cycle
  exclusion is claimed): a periodic positive orbit with period p
  and a odd steps per period has delta = a/p in [1/3, log2/log6)
  strictly below the divergence window, with delta = 1/3 iff the
  cycle is trivial; a nontrivial cycle has the sharper
  unconditional floor delta >= log 2 / log(20/3); conditional on
  the computational floor "every element of a nontrivial cycle
  exceeds 2^71" (an external verification input, used only inside
  this conditional), delta lies within 2^{-72} of log2/log6 from
  below; an eventually periodic orbit has alpha_k -> delta of its
  terminal cycle; (e) T-side recoding: with t = Q(n_0), b(m) the
  count of ones among t_0..t_{m-1}, beta_m = b(m)/m: a divergent
  orbit has liminf beta_m >= log 2 / log 3, and the C- and T-side
  windows correspond exactly under alpha = beta/(1 + beta).
  (iv) EMPIRICAL-MEASURE PACKAGING: for a divergent orbit let
  delta^{(k)} := (1/k) sum_{j<k} (point mass at sigma^j s) and let
  V(s) be the set of weak-* limit points of (delta^{(k)}) in the
  probability measures on Sigma_GM. Then V(s) is nonempty, compact,
  and connected; every mu in V(s) is sigma-invariant and supported
  on X_s := pi(K), the symbolic mirror of L29's working object; and
  every mu in V(s) has mu[1] in [log2/log6, 1/2] ([1] the cylinder
  {s_0 = 1}). For comparison every sigma-invariant probability on
  Sigma_GM has mu[1] <= 1/2, while the natural measure mu_M of L30
  has mu_M[1] = 1/3 < log2/log6 (exact: 6 < 8). RIGIDITY ROOM:
  divergence forces every empirical-limit statistic to overshoot
  the natural odd frequency 1/3 by more than 1/20 on the single
  clopen cylinder [1]: log2/log6 - 1/3 > 23/60 - 1/3 = 1/20, with
  the exact certificate 2^60 = 1152921504606846976 >
  789730223053602816 = 6^23. The derivation is pointwise; no
  measure-theoretic input is used. (v) CAVEATS (load-bearing for
  every consumer): (a) NO PER-WINDOW BOUND: (iii)(c) constrains
  prefix densities only; a divergent orbit may contain 0-runs of
  length up to log_2(current value) — 0-run lengths equal the
  2-adic valuations v_2(n_k) — so low-density windows of any fixed
  length recur freely as far as (iii)(c) knows, and no potential or
  monovariant design may cite it as a per-window floor; (b) V(s)
  NOT X_s: the forced statistics attach to the empirical-limit set
  V(s), not to every invariant measure on the orbit-closure
  subshift X_s, which may a priori contain low-density points
  (0^infinity lies in X_s iff 0 lies in Lambda, by L29's
  criterion); rigidity statements must be phrased against V(s).
  (vi) COUSIN DISPLAYS (discrimination in the known directions):
  for 5n+1 charter-style maps the same accounting gives the
  divergence floor liminf alpha_k >= log 2 / log 10, and
  log2/log10 < 1/3 (exact: 8 < 10), so the forced window CONTAINS
  the heuristically typical statistics — this accounting can never
  obstruct 5n+1 divergence; for 3n-1 the error terms are negative
  and the cycle inequality REVERSES to delta > log2/log6, and the
  two known nontrivial positive 3n-1 cycles comply exactly (period 5
  through 5 with 2 odd values: 6^2 = 36 > 32 = 2^5; period 18 through
  17 with 7 odd values: 6^7 = 279936 > 262144 = 2^18) [map: C;
  shortcut T named in the (iii)(e) recoding]
status: proved
tier: 1
depends_on: [L29, L30]
created: 2026-07-23T21:00:00Z
updated: 2026-10-31T20:25:41Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]]: Proof of L31 (divergent boundary conditions): (i) by induction on
the step type, (ii) by telescoping with elementary error bounds,
(iii) by de-logarithmed integer chains from (i)/(ii) plus the
no-11 ceiling, the cycle equation, and the block recoding,
(iv) by weak-* compactness with a vanishing-step connectedness
lemma, (v) by the valuation/0-run identity, (vi) by re-running
the same accounting on the cousin maps.

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/_index|evidence/]]: Machine evidence for L31: the exact orbit algebra, golden-mean
ceiling, de-logarithmed floor chain, and growth envelope at every
C-step before arrival at 1 of exhaustive and large-starter sweeps
with the rho closed form; tightness witnesses; the convergent 1/3
tail; the exact C/T recoding ledger with the interpolation gap;
the 0-run/valuation identity; the cycle facts with the reversed
3n-1 comparisons; and the integer power certificates behind every
constant, including the rigidity room 2^60 > 6^23.

***

**Significance.** The boundary conditions that any divergent positive
orbit must satisfy, extracted with exact constants and packaged in the
form the rigidity program measures against. The engine is elementary —
one exact algebraic identity (i) and its logarithm (ii) — but the
consequences are the family's coordinate system: the odd-density
trichotomy (iii) separates the three dynamical fates by prefix density
(convergent at exactly 1/3, hypothetical cycles strictly inside
[1/3, log2/log6), divergent confined to [log2/log6, 1/2]), and the
empirical-measure packaging (iv) turns the divergent window into a
statement about invariant measures, where it meets
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s natural frequency
1/3 head-on. The **rigidity room** — divergence forces an overshoot of the
natural odd frequency by more than 1/20 on one clopen cylinder,
certified by 2^60 > 6^23 — is the definite quantitative wedge the
divergence-boundary family drives at. The caveats (v) are as
load-bearing as the theorems: they say exactly what the window does
not give, and mark the two illicit strengthenings consumers reach for.

**Conventions.** C and T are the charter and shortcut maps; the shared
`tools` package fixes the definitions (`collatz_c`, `collatz_t`). The
itinerary map pi, the golden-mean subshift Sigma_GM, the T-parity map
Q, and the natural measure mu_M are
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s objects; the working
object K and the omega core Lambda are
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s. Every logarithmic
comparison in the statement reduces to an inequality between integer
powers (log2/log6 >= 23/60 iff 2^60 >= 6^23, and so on), except the
elementary bounds log(1 + x) <= x and log 6 > 1 that the statement's
preamble names; no floating-point claim is made anywhere.

**Scope.** Everything is pointwise over a single orbit (or over all
cycles); no measure-theoretic input enters — (iv) uses empirical
measures rigorously (weak-* compactness on a compact metrizable
space), not as a stochastic model, and mu_M enters only as the
comparison point, never as a source of pointwise conclusions, per
L30's wall discipline. The one conditional clause, (iii)(d)'s 2^{-72}
refinement, names its external computational input explicitly and
claims only the implication. The cousin displays (vi) are the
discipline that keeps the mechanism honest: an accounting that cannot
distinguish 3n+1 from 5n+1 or 3n-1 could not carry rigidity weight;
this one discriminates in the known directions — the 5n+1 floor sits
below that map's typical statistics (so nothing is falsely
obstructed), and the 3n-1 cycle inequality reverses sign with both
known nontrivial positive cycles complying.

**Area frame.** [[theory/wall/_index|The wall chapter carries this claim on
its shift-side face at the instance-supported grade, never
theorem-backed: the trichotomy's cycle window and divergence edge
are sign-sensitive only through the sign of rho — the cousin
displays (vi) are that grade stated honestly, with the 3n-1 cycle
inequality reversing and both known nontrivial positive twin cycles
complying]].

**Standing.** Proved (see
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]]); depends
on [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] (divergence gives
distinct values and n_k -> infinity, used in (ii) and (iii)(c); the
degenerate-point criterion, used in the (v)(b) caveat) and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (no-11 in (iii)(a),
the block recoding in (iii)(e), pi a homeomorphism and mu_M in (iv)).
Machine evidence green in quick and full modes: the exact algebra,
golden-mean ceiling, de-logarithmed floor chain, and growth envelope
at every C-step strictly before arrival at 1 of exhaustive and
large-starter sweeps (the arrival step itself is not checked; Finding 1
below); the rho closed form; the convergent 1/3 tail; the C/T recoding
ledger with the interpolation gap; the 0-run/valuation identity; cycle
facts and the reversed 3n-1 comparisons; and the full battery of integer
power certificates behind every constant, including the rigidity room.

Tier 1 on the record of standing, filed 2026-10-07: the `statement:` field
with its Conventions and Scope paragraphs as it stood from
2026-10-07T21:37:01Z (clauses (i) through (vi), with the (iii)(c) and preamble
corrections named below),
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]] as
it stood from 2026-10-07T21:09:31Z and `evidence/main.py` as it stood from
2026-10-07T21:03:09Z, with the L29 and L30 statement fields and standing rows
(this card's other paragraphs, its tier, the evidence index and the earlier
records were not in that subject), survived a third independent
refutation-charge whole-claim review, a fresh blind cycle read from a frozen
extraction (reviewer: fresh-context reviewer, Claude Opus 5.5; verdict
**refutation-failed**), graded **PASS** with tier 1 asserted for the statement
as frozen on 2026-10-07 by a separately spawned fresh-context grader (Claude
Opus 5.5), distinct from author and reviewer; the record (report, grade, the
reviewer's legs and mutation probe and the grader's cross-check, each with its
captured output) is retained under
[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]],
and this card records the tier citing that grade (`grade.md`) and the report
(`report.md`) and asserts none of its own. The reviewer saw two things outside
its subject: a file-name listing of this claim folder, and fragments of the
unrelated L302, L303 and L585 ledger rows from a search for stale marks; the
grade rules both exposures immaterial by the content test. The (iii)(d)
2^{-72} clause is accepted as an implication from the assumed 2^71 cycle
floor, which this record does not certify. L29 and L30 read proved, tier 1,
with no stale mark at grading on 2026-10-07, and read the same in
`wiki/standing.md` at this filing. The record's one finding, F1, is confirmed
and not load-bearing: the first expression of `check_tightness` in `evidence/main.py`
evaluates `(2**m) * 8**0 == 2**m` without running an orbit, so it has no
failing input (witness: the record's `decoration_probe.py` and its output);
the statement claims tightness only on the trivial cycle, and the proof proves
the equality set by argument. Its repair is optional and an open Roadmap item;
if made, it is disclosed here as a change to reviewed evidence bytes outside
the `statement:` field, and it leaves this acceptance in force.

The second record, of 2026-10-07, warranted tier 1 for the statement as it
stood on 2026-10-07 before the (iii)(c) and preamble corrections named in this
paragraph, not for the current statement: the `statement:` field as first
corrected (clauses (i) through (vi)),
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]] and
`evidence/main.py` as of 2026-10-07, with the L29 and L30 statements and ledger
rows (the evidence index and this card's other paragraphs were not in that
subject), survived a second independent refutation-charge whole-claim review,
blind to this card and to the earlier record and read from a frozen extraction
(reviewer: fresh-context reviewer, Claude Opus 5.5; verdict
**refutation-failed**), graded **PASS** with tier 1 asserted for the statement
as frozen on 2026-10-07 by a separately spawned fresh-context grader (Claude
Opus 5.5), distinct from author and reviewer; the record (report, grade, and the
reviewer's independent leg with its captured output) is retained under
[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]].
The reviewer saw the file names, not the contents, of the earlier
record folder `evidence/verify/refutation_review/`; the grade rules that
exposure immaterial by the content test. The record's four findings, none a
counterexample or a defect in a load-bearing step: F1, the floor-chain tightness
line of `evidence/main.py` checks an identity that holds for every map rather
than an orbit; F2, the equality set of the floor chain in the proof's (iii)(b)
is {(2^m, m + 3j) : m, j >= 0}, not only n_0 = 2^m at k = m; F3, statement
(vi)'s "can never obstruct 5n+1 divergence" is forcing wording for the proved
comparison log 2/log 10 < 1/3; F4, the statement preamble's "exact inequalities
between integer powers" is broader than the 2^{-72} clause's use of log 6 > 1.
After that grade, F2 was corrected in
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]] as
the grade allows (the equality set of the (iii)(b) chain is stated as
{(2^m, m + 3j) : m, j >= 0}), and the proof's (vi) was brought to the
corrected statement ("the two known nontrivial positive 3n-1 cycles", with
the negative-integer cycle through -1 named as the trivial 3n-1 cycle);
neither edit touches the `statement:` field. Also after that grade, the
statement's (iii)(c) graded refinement was corrected from
"liminf alpha_k >= (log 2 + c)/log 6" to "a divergent orbit has liminf
alpha_k >= (log 2 + c)/log 6" (Finding 3 of
`evidence/verify/refutation_review/report.md`: unrestricted, it fails on the
trivial cycle, and `_proof.md` (iii)(c) proves it through E_k = o(k) only),
and its preamble from "All logarithm comparisons below are exact
inequalities between integer powers" to the same with the exceptions
log(1 + x) <= x and log 6 > 1 named (F4 of
`evidence/verify/refutation_review_2/report.md`; `_proof.md` (ii) and
(iii)(d)). The (iii)(d) 2^{-72} clause is
accepted as an implication from the assumed 2^71 cycle floor, which this
record does not certify. The corrected statement takes its tier from the
third record above, not from this one. The record described next is the
acceptance of the statement as it stood before the corrections.

Tier 1 for the statement as it stood before the corrections, on a filed
record: the whole statement (clauses (i) through (vi) with the Conventions
and Scope paragraphs),
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]],
`evidence/_index.md` and `evidence/main.py` as of 2026-09-18T14:25:53Z
survived an independent fresh-context refutation-charge review (reviewer:
fresh-context session, Claude Fable 5.1; verdict **refutation-failed**),
graded **PASS** with tier 1 asserted by a separately spawned fresh-context
grader (Claude Fable 5.1), distinct from author and reviewer; the record —
report, grade, the reviewer's standard-library leg and eleven mutants of
the author evidence, with the outputs captured at filing — is retained
under
[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, the dependency rows read, and the
reviewer's one read-set exposure (twenty one-line fragments of
`docs/anatomy.md` outside its Tiers section, printed by a grep) with the
grader's ruling that it is immaterial by the content test; this card
records the tier citing that grade (`grade.md`) and the report
(`report.md`) and asserts none of its own. The review re-derived by hand
the ceiling from the absence of 11, the floor with the exact constant
collapse 3 · 2 · (4/3) = 8 and the substitution direction, the graded
refinement of (iii)(c) along a subsequence where (log n_k)/k converges,
the cycle clauses with the 20/3 collapse, the equality analysis and the
2^{-72} chain, the recoding with the exact interpolation gap
(K - a(K))/(K(K + 1)), the weak-* compactness, support, upper edge
mu[1] <= 1/2 and vanishing-step connectedness of (iv), the 0-run/valuation
identity and each link of the (v)(b) chain, and the cousin displays; ran
a standard-library leg in exact arithmetic (ten checks: the algebra with
rho from the closed form at every step on every n_0 < 2^12 for 60 steps
without stopping at 1 and on 40 seeded 64-bit starters for 300 steps, the
floor chain at and three laps past arrival at 1 for every n_0 < 3000 with
the sharp constant 8, the enumeration of every positive 3n-1 cycle with
minimum element at most 2 x 10^5, the recoding by the substitution
0 -> 0, 1 -> 10 on 609 starters, the 0-run identity, the certificates by
the route 2^37 > 3^23, the ceiling witness 2^30 - 1 and the convergent
tail); reran the author evidence in both modes (exit 0, 7 checks) and
planted eleven mutants on it, eight caught and three surviving, two of
them the witness of Finding 1 and the third consistent with the sharp gap
bound; and planted two map defects on scratch copies of the shared
package, one caught and one hanging the tail leg. The grader re-derived
the floor and window from the log accounting, the empirical-measure
packaging and the remaining clauses, reran the author evidence and the
leg, and reproduced Findings 1 and 2 by its own instrumentation, sweep and
enumeration (the 8-chain holds for every n_0 <= 5000 including arrival
and six steps beyond; the 7-chain fails for 79 of them, first at
n_0 = 1, k = 3). Five findings, none a counterexample or a defect in a
load-bearing step, recorded on the record page and as a Roadmap item
here, none applied. Finding 1 (medium; evidence contract): `sweep_orbit`
in `evidence/main.py` breaks on arrival at 1 before evaluating that
step's checks, so the floor chain n_0 8^{a(k)} >= 2^k is never checked
where it is tight, the constant 8 can be replaced by 7 or by 6 with all 7
checks passing in quick and full mode, and the separate floor-chain
tightness leg reads no orbit; the "at every C-step" of `evidence/_index.md`
holds for the steps strictly before arrival, and this paragraph says so
above; the mathematics is unaffected, the reviewer's leg and the grader's
sweep verifying the chain at and past arrival with the sharp constant.
Finding 2 (low; wording): the descriptor "the two known positive 3n-1
cycles" in statement (vi), in the matching sentence of
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]],
in the docstring of `evidence/main.py` and in `evidence/_index.md`, and
the Scope paragraph's "both known positive cycles", miscount: three
positive 3n-1 cycles are known (through 1, 5 and 17; the enumeration
below 2 x 10^5 finds exactly these), the omitted trivial cycle (1, 2)
also complies (p = 2, a = 1, 3 > 2, 6 > 4, delta = 1/2 > log2/log6), and
the two named cycles satisfy the stated inequalities; the grader ruled
this a descriptor error, not a false clause, and per its third condition
the frozen text is left as it stands and the miscount is disclosed here,
so the reviewed text was the current text until the statement and Scope
corrections named below, which apply the repair ("the two known
nontrivial positive 3n-1 cycles", or all three named). Finding 3 (low): the graded refinement in
(iii)(c) does not restate "for a divergent orbit", without which it is
false on the trivial cycle (c = 0, alpha_k -> 1/3 < log2/log6); the clause
context and the proof (through E_k = o(k)) carry the restriction.
Finding 4 (low): the Conventions paragraph's "every logarithmic
comparison ... reduces to an inequality between integer powers ... the
proofs carry these exact forms inline" is overbroad: the 2^{-72} clause
uses ln 6 > 1 (e < 6), and the "sharper" comparison log2/log(20/3) > 1/3
has its integer form 24 > 20 in the evidence, not in the proof text.
Finding 5 (low): `check_convergent_tail` iterates `while n != 1` with no
step cap, so under a planted charter-map defect the program prints FAIL
lines and hangs without an exit code. Dependency reading:
`depends_on: [L29, L30]`; the proof consumes L29(i) in (ii), (iii)(c) and
the setting, L29(ii) and (iii) as definitions, L29(iv) as the last link
of (v)(b), L30(iii) in (iii)(a), (iii)(e) and (iv), and L30(v) for
mu_M[1] = 1/3, and nothing else; L29 read proved, tier 1, no stale mark,
and L30 proved, tier 1, no stale mark, in the frozen rows as of
2026-09-18T14:25:53Z, in the live ledger as of 2026-09-18T19:46:23Z (the
grade's reading), as of 2026-09-18T20:53:20Z and in the ledger regenerated
at this landing — the reading the grade's first condition requires. Neither
premise consumes a claim, so there is no cycle; each was accepted before
this claim on its own filed record (L29 on the review of
2026-09-18T02:57:59Z, L30 on the review of 2026-09-18T12:20:51Z), and the
order is L29, L30, then L31. A grade written conditional on a premise's tier
is governed by its condition (`docs/verification.md`): the condition is read
at this filing and is met, so the acceptance is in force from this landing;
should [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] or
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] later
fall to tier 0 for want of a retained record rather than by refutation,
this acceptance stays in force and this card discloses the premise's live
standing; should either be refuted or return to open, this claim becomes
stale under the standing rules, and this card says so. The acceptance
covers the statement field with its Conventions and Scope paragraphs,
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]],
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z, which are the current text except for the
corrections named here: since that date this folder has changed only in
this card's `tier:` line, `updated:` stamp and body from Standing onward;
the Conventions paragraph, whose "the proofs carry these exact forms
inline" is dropped and which names the exceptions log(1 + x) <= x and
log 6 > 1 that the statement's preamble names (Finding 4, made with the
preamble correction named above); `evidence/_index.md`, in its `updated:`
stamp and `verify/` row, in its description (and the card's generated row
that repeats it), whose "at every C-step" is qualified to the steps before
arrival at 1 (Finding 1), and in its body, where the same qualifier is
added and the cycle descriptor reads "the two known nontrivial positive
3n-1 cycles (through 5 and 17)" (Finding 2), edits to the evidence
description that touch no examined statement, proof, code or input; the
added `evidence/verify/` records; and the Area frame's "both known
positive twin cycles", corrected to "both known nontrivial positive twin
cycles" (Finding 2's count). The statement's (vi) was
corrected from "the two known positive 3n-1 cycles" to "the two known
nontrivial positive 3n-1 cycles", and the Scope paragraph's "both known
positive cycles" to "both known nontrivial positive cycles" (Finding 2:
three positive 3n-1 cycles are known, through 1, 5 and 17, `report.md`);
the statement's (iii)(c) refinement and preamble, and the proof's (vi)
descriptor and (iii)(b) equality set, were corrected as named above; any
edit to the statement field is a new subject needing its
own review, and the repairs the review recommends are open Roadmap items,
each an edit to a reviewed byte disclosed here when made. Tier 2 is not in
question: no Lean declaration is involved.

An earlier fresh-context refutation review left no retained report, grade
or leg and conferred no tier; the record above is the one that does. The
reviewer of that record did not read this card; the grader's content test
against this card's earlier description of that review found the report's
overlapping content (the three positive 3n-1 cycles; the 8-to-7 constant
mutation) derived in the reviewer's own retained code, with a more
specific result on the mutation (the author harness does not catch it;
the reviewer's leg does).

## Roadmap

- [x] Proved: the exact orbit algebra, log accounting, odd-density
  trichotomy, empirical-measure packaging with the rigidity room
  2^60 > 6^23, the load-bearing caveats, and the discriminating
  cousin displays, every constant behind an exact integer
  certificate.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` —
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, eleven attacks and verdict refutation-failed, the
  reviewer's leg and eleven mutants of the author evidence with the
  outputs captured at filing, and the grade PASS with tier 1 asserted by a
  grader distinct from author and reviewer, conditional on L29 and L30
  standing at tier at least 1 with no stale mark at filing (met).
- [x] Tier 1 on the statement as first corrected, before the (iii)(c) and
  preamble corrections: filed at
  `evidence/verify/refutation_review_2/` with the report, the grade PASS with
  tier 1 asserted for the statement frozen on 2026-10-07, and the reviewer's
  leg; its findings F1 to F4 are named in Standing.
- [x] Tier 1 on the statement as corrected: filed at
  `evidence/verify/refutation_review_3/` with the report (refutation-failed),
  the reviewer's legs and mutation probe, and the grade PASS with tier 1
  asserted for the statement frozen on 2026-10-07, with the grader's
  cross-check; its finding F1 is named in Standing.
- [x] Machine evidence green in quick and full modes; the orbit sweep
  checks every C-step strictly before arrival at 1 (Finding 1).
- [ ] Items arising from the review's findings; an edit to a reviewed byte
  is disclosed on the standing line when made. Recommended by the grade
  and not conditions of the tier: the repair of `evidence/main.py`
  (Finding 1: check the floor chain at and past arrival at 1, run the
  orbit of 2^m in the tightness leg, which is also F1 of the third record:
  its grade permits, without requiring, replacing the tautological line by
  the orbit of 2^m for m <= 60 checked at k = m + 3j for a few j;
  Finding 5: cap `check_convergent_tail` so a planted defect fails instead
  of hanging), after which `evidence/_index.md` drops its qualifier "before
  arrival at 1 (the arrival step itself is not checked)" and its
  description drops "before arrival at 1"; the descriptor repair of
  Finding 2 ("the two known nontrivial positive 3n-1 cycles", or all three
  cycles named) in the docstring of `evidence/main.py`, the one place that
  still carries the uncorrected descriptor, since statement (vi), the Scope
  paragraph, the proof's matching sentence and `evidence/_index.md` carry
  the corrected one; the
  restatement "for a divergent orbit" in the graded refinement of (iii)(c)
  (Finding 3), made in the statement; and Finding 4 (ln 6 > 1
  named as a comparison that is not between integer powers, and 24 > 20
  written into the proof), the statement preamble having named the
  exceptions and the Conventions paragraph now naming them,
  so that 24 > 20 in the proof remains. None affects the verdict.

Nothing mathematical is open; the boundary-condition package is
complete, and the caveats (v) are fences on consumers, not gaps here.
