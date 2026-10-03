---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/report
title: Refutation-charge whole-claim review of L325
desc: |
  Refutation-charge whole-claim review of L325 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): every load-bearing step
  re-derived by hand, the mod-3 lemma swept by an independent route, the
  constants 3 and 18/5 tested in the claim's own units with exact
  enclosures, the window ledger checked on every pair of five
  T-trajectories, eight planted controls; verdict refutation-failed, six
  findings, one a minor strict-inequality overstatement, none load-bearing.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Refutation-charge whole-claim review of L325

***

Verdict: **refutation-failed** (written in full; the claim survived the
commissioned attacks; one minor non-load-bearing statement-surface finding is
filed below).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Role: independent
  reviewer under the refutation charge. Not the author, not a collaborator on
  the subject, no prior context on L325.
- Frozen subject: the paths named below as of 2026-09-18, read in a
  read-only worktree of the repository as it stood on that date, with a
  clean tree.
- Extraction folder read (the only claim material opened): the frozen
  extraction of L325 as of 2026-09-18, a scratch folder not filed (the
  subject is the text of the paths below as it stood on that date),
  containing `PREPARER_NOTE.md`, `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `standing_rows.md`. There is no
  `premises/` folder: the proof consumes no premise (see Dependencies).
- Repository-relative paths the extraction was taken from, as the files
  name them (folder `theory/g2_divergence/div/L325_divclose_equivalence_package/`
  under `collatz/`):
  - `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
    (statement field, Conventions paragraph and Scope paragraph only, as
    copied into `statement.md`; the card itself was not opened);
  - `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`;
  - `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/_index.md`
    (minus the `evidence/verify/` link paragraph, per the preparer note);
  - `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py`;
  - `collatz/standing.md` row for L325 (in `standing_rows.md`);
  - required input `tools/` as of 2026-09-18 (read: `tools/__init__.py`,
    `tools/core/maps.py`, `tools/core/harness.py`, `tools/core/dyadic.py`,
    the head of `tools/core/exactlog.py`, and the import lines of the
    package's modules).
- Frozen-bytes check: `diff` of the frozen `_proof.md` and
  `evidence/main.py` as they stood on 2026-09-18 against the extraction's
  copies shows no difference; the card and evidence-index paths were
  confirmed to exist at that state (neither was opened; the evidence index
  was not diffed because the frozen file carries an `evidence/verify/`
  paragraph outside my subject).
- Law pages read: `wiki/verification.md` (whole page) and `wiki/anatomy.md`
  section "Tiers" (lines 280-322) in the worktree.
- Exact claim scope and convention: the whole statement field of L325 --
  map T (x -> (3x+1)/2 odd, x/2 even) on positive integers; odd points in
  Syracuse form x_{j+1} = (3x_j+1)/2^{v_j}; e_p, R_p, P_p, y_p, V_j as
  defined in the statement; blocks B_j = [2^j, 2^{j+1}); identities (I1)
  2^{e_p} x_p = 3^p x_0 P_p and (I2) y_p = x_0 + (1/3) sum_{j<p} 1/R_j
  re-derived in `_proof.md`; clause labels (a), (b), (c), (e), with (d)
  skipped by the stated convention. Clauses reviewed: (a) divergence
  dichotomy and distinct values; (b) mod-3 lemma with "necessarily the
  first"; (c) five-way equivalence with constants 3 ln P_p <= sum_{j<p} 1/x_j
  <= (18/5) ln P_p, y_p = x_0 P_p, sum_{j<p} 1/R_j = 3(y_p - x_0), and the
  dyadic occupancy bracket; (e) DIV-CLOSE one-way implication and its
  contrapositive. The Conventions and Scope paragraphs travel as conventions.
- What I did not read: the card `_index.md` (Standing, Status, History,
  Roadmap, front-matter tier), any other claim card (L92, L326, L683, L63),
  any research page, any `evidence/verify/` folder, any review or grade, the
  ledger `collatz/lemmas.md`, and any other corpus file. I ran no search over
  the tree. Three tier remarks redacted as `[...]` in `statement.md` were not
  seen.
- Independent code and rerun instructions (exact arithmetic; retained in
  this folder): `independent_checks.py`
  (`python3 independent_checks.py`; 12 checks, ~3 s, exit 0; standard library
  only, no `tools` import) and
  `planted_control.py` (`python3 planted_control.py`; writes eight
  planted variants of the frozen `main.py` to a work folder and runs each
  with the repository root on `PYTHONPATH`; exit 0
  means every plant was caught; the eight variants as run are filed under
  `planted/`). Author evidence rerun line, as commissioned:
  `cd <evidence folder> && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py` (and `--quick`).

## Independence

- Fresh context: this session began with the assignment text only. No
  author narrative, motivation, sibling verdict, prior review or grade
  reached it. No messages were received from any agent during the review;
  no work was delegated.
- Allowed material actually read: the extraction folder listed above,
  `tools/` as of 2026-09-18 in the read-only worktree,
  `wiki/verification.md` and `wiki/anatomy.md` "Tiers". Nothing else in the
  repository was opened; no tree search was run (the only `grep` calls were
  over `tools/` for the three imported names and third-party imports, and
  over `wiki/anatomy.md` for section headings).
- Frozen subject unchanged: the worktree held the repository as it stood on
  2026-09-18; the extraction's `_proof.md` and `evidence/main.py` are
  byte-identical to the committed files of that date; `tools/` was read from
  that worktree (clean).
- No excluded communication or search exposure occurred.
- Interpreter: system `python3` 3.13.12 (pyenv shim) with `typer` 0.27.0
  and the `wiki` package importable; `tools` resolved to
  `tools/__init__.py` in the review worktree of the repository as it
  stood on 2026-09-18 (checked before the run). The repository `.venv`
  was not used.

## (a) Restatement

Work with T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
integers. For any positive T-orbit, list its odd values in order,
x_0, x_1, x_2, ...; then x_{j+1} = (3x_j+1)/2^{v_j} with v_j = v_2(3x_j+1)
>= 1. Put e_p = v_0 + ... + v_{p-1}, R_p = 3^p/2^{e_p},
P_p = prod_{j<p}(1 + 1/(3x_j)), y_p = x_p/R_p, and V_j = the number of
indices p with 2^j <= x_p < 2^{j+1}.

(a) For every positive T-orbit: the orbit is unbounded if and only if x_k
tends to infinity. Every positive orbit that is not eventually periodic has
pairwise distinct values (no value occurs twice).

(b) For every j >= 1, x_j is congruent to (-1)^{v_{j-1}} modulo 3. Hence in
any positive orbit at most one odd point is a multiple of 3, and if one is,
it is x_0; any forward window of odd points that excludes x_0 contains no
multiple of 3.

(c) For every positive orbit whose odd points are pairwise distinct (which
includes every divergent orbit), the five conditions (1) sum_j 1/x_j finite,
(2) P_inf = lim P_p finite, (3) y_inf = lim y_p finite, (4) sum_j 1/R_j
finite, (5) sum_j V_j/2^j finite, are all equivalent. Quantitatively, for
every p: 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p, where the 18/5 comes
from t - t^2/2 >= (5/6) t on 0 <= t <= 1/3; y_p = x_0 P_p;
sum_{j<p} 1/R_j = 3(y_p - x_0); and the reciprocal sum is bracketed by the
occupancy sums, sum_j V_j 2^{-(j+1)} < sum_j 1/x_j <= sum_j V_j 2^{-j}.

(e) On the T-clock (the orbit indexed by T-steps, values written x_t), fix
s_0 and for k > s_0 put N = k - s_0 and O_k = the number of odd values at
times in [s_0, k). Call k W-tame when 3^{O_k} <= 2^{N+W}. Hypothesis
(assumed, not asserted): sum_j 1/x_j is finite on every divergent positive
T-orbit. Conclusion: every divergent orbit has, for each fixed W, only
finitely many W-tame times; the values at tame times are distinct positive
integers below x_{s_0} 2^W P_inf. Contrapositive form: a divergent orbit
with infinitely many W-tame times has sum_j 1/x_j = infinity and
sum_j V_j/2^j = infinity.

Convention: label (d) is skipped; (I1), (I2) and B_j as above; the Scope
paragraph states that (e) is one-way, that its converse is unproved, and that
the floor hypothesis is supplied elsewhere (L683) in a later composition,
not here.

## Attacks run and outcomes

1. **Re-derivation of every load-bearing step** (all clauses; hand
   derivations recorded in (c) Weakest steps and below). Outcome: every step
   re-derives; one non-load-bearing overstatement found (Finding 1).
2. **(a) pigeonhole and determinism, both readings of x_k.** With x_k the
   odd points or the T-values: liminf finite gives infinitely many terms in a
   finite set, a repeat, eventual periodicity (a repeat at times m < n gives
   x_{m+i} = x_{n+i} for all i by determinism), hence boundedness,
   contradicting unboundedness. For the odd-point reading, a repeated odd
   point repeats the T-orbit from its T-time, so the T-orbit is eventually
   periodic. Distinct values: the contrapositive of "repeat implies
   eventually periodic" needs no boundedness hypothesis, so bounded
   non-eventually-periodic orbits (an empty class by pigeonhole) are covered
   vacuously and by the same argument. Outcome: holds.
3. **(b) counterexample search by an independent route.** Verified
   2^{v} x_j = 3 x_{j-1} + 1 as an integer identity and the residue of x_j
   for every odd seed <= 3*10^5 over 60 odd points, plus full orbits of every
   seed 3 mod 6 below 10^5 checking that only index 0 is a multiple of 3.
   Outcome: no counterexample; the two-line congruence proof is correct
   (2 == -1, so 2^{-1} == -1 mod 3).
4. **(c) constants in the claim's own units.** Exact rational enclosures of
   ln(1+t) by four- and three-term alternating partial sums (a different
   bound from the proof's two-term one), summed over ten orbits at every
   prefix, testing the stronger 3*hi(ln P_p) <= S_p <= (18/5)*lo(ln P_p).
   Observed S_p/ln P_p in [3.0000, 3.0709]. Analytically the pointwise
   sup of 3t/ln(1+t) on (0, 1/3] is 1/ln(4/3) = 3.4761 < 18/5, so 18/5 is
   valid with margin; it is not sharp and the statement does not say sharp.
   Outcome: constants hold; "exact" must be read as "explicit", not "sharp"
   (Finding 4, informational).
5. **(c) where distinctness is needed.** (I1)/(I2) telescope using only
   positivity of the x_j; (1)<=>(2)<=>(3)<=>(4) need no distinctness;
   distinctness enters only in (5) (V_j finite: at most 2^{j-1} odd integers
   in B_j) and in the strictness of the bracket's left side. The stated
   hypothesis is therefore stronger than needed for four of the five
   conditions, which is harmless. Note that "pairwise distinct odd points"
   forces infinitely many distinct values, hence unboundedness, hence
   divergence: the hypothesis class of (c) is exactly the divergent orbits,
   so every sentence in (c) is conditional on their existence. Outcome:
   consistent with the statement's "(in particular any divergent orbit)".
6. **(c)(5) strict inequality at +infinity.** For a divergent orbit with
   sum_j 1/x_j = infinity, both sides of "sum_j V_j 2^{-(j+1)} < sum_j 1/x_j"
   are +infinity and the strict inequality fails; the proof's strictness
   argument ("1/x_p > 2^{-(j+1)} strictly") proves strictness only for finite
   prefixes and for convergent series. Outcome: Finding 1 (minor). No witness
   can be exhibited (it would be a divergent orbit), so not a disproof.
7. **(e) quantifier order and hypothesis status.** The hypothesis is an
   explicit "If ... on every divergent positive T-orbit"; the conclusion is
   "every divergent orbit has, for every fixed W, only finitely many W-tame
   times". The proof uses the floor only on the orbit at hand, so it proves
   the per-orbit implication, of which the stated global form is a
   weakening; the "Contrapositive" sentence is the contrapositive of the
   per-orbit form (same orbit), which is what is proved. The antecedent is
   assumed, not asserted; depends_on is empty; nothing conditional is
   presented as unconditional. Outcome: holds (Finding 2, informational,
   on the label "Contrapositive").
8. **(e) window ledger, exhaustive.** x_k 2^N = x_{s_0} 3^{O_k} P_win checked
   on every pair s_0 < k of five T-trajectories (50,002 pairs), with
   P_win <= P_(whole orbit) on every window and x_k <= x_{s_0} 2^W P_win at
   193,463 tame instances for W in {-3, -1, 0, 1, 5}. Hand check: from 3,
   T(3) = 5, N = 1, O = 1, P_win = 10/9, 3*3*(10/9) = 10 = 5*2. Outcome:
   holds. On a divergent orbit P_win < P_inf strictly (infinitely many
   omitted factors > 1), so "below" holds even in the strict sense.
9. **(e) the s_0 reading.** If s_0 were allowed to vary with k ("k is tame
   for some s_0 < k"), every k preceded by an even step would be tame for
   W >= 0 and the conclusion would fail. The statement's "for s_0 < k, N =
   k - s_0 ..." and its bound "x_{s_0} 2^W P_inf" fix s_0 as a parameter,
   and the proof says "Fix T-clock times s_0 < k". Outcome: the fixed-s_0
   reading is the only one consistent with the text (Finding 3,
   informational).
10. **Author evidence rerun, as commissioned.** Quick: exit 0, 8/8 checks,
    0.22 s. Full: exit 0, 8/8 checks, 0.96 s (docstring says ~0.3 s / ~1 s).
    `tools` resolved to the worktree. What it checks: (b) exhaustively for
    odd seeds <= 2*10^5 over 40 odd points and on four full orbits; (I1),
    (I2) exactly on those orbits; the polynomial identity and nonnegativity
    of t(1-3t) on a 1001-point grid of [0, 1/3]; the prefix dyadic bracket on
    the four orbits; the window ledger and tame bound on sampled windows
    (W = 0, 1, 5). It does not and cannot check (a), the five equivalences
    as statements about infinite orbits, or the finiteness conclusion of
    (e); its docstring says so for (a). Could it pass while the claim is
    false? Yes for those analytic parts (they are not machine-checkable), so
    the verdict rests on the re-derivations above, not on exit 0. Outcome:
    reproducibility notes hold; coverage matches the stated scope.
11. **Planted controls on the author harness.** Eight variants (swapped
    mod-3 parity; 3^{p+1} in (I1); /2 in (I2); constant 6/7 in the pointwise
    inequality; un-halved bracket lower bound; 2^{N+1} in the ledger; halved
    tame bound; loosened tame definition by 2^3). Every variant exited 1 with
    the expected leg failing. Outcome: no decorative leg; every leg has a
    failing input.
12. **Mention classification** (see Dependencies). Outcome: no load-bearing
    mention; the consumed-row list derived from the frozen statement and
    proof is empty, matching `depends_on: []`.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": not present; every quantifier is
  explicit ("every positive T-orbit", "every divergent orbit", "for every
  fixed W"). Pass.
- Induction that presupposes termination: no induction; the telescoping
  products are finite prefixes. Not applicable.
- Probabilistic or averaging heuristics presented as proofs: none. Not
  applicable.
- Circular use of a statement equivalent to the claim: the proof is
  self-contained; (e) uses (a) and (c), proved above it. Pass.
- Exceptional sets dropped from density arguments: no density argument.
  Not applicable.
- Finite verification cited as more than base-case coverage: the evidence is
  presented as identity and congruence sanity on finite data; the proof does
  not cite it. Pass.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: none; every object is an integer orbit or an exact product/sum
  over it. Not applicable.

Named patterns:

- Model-class transport instead of entailment: not applicable (no axiom
  systems or certificate classes).
- Uniformity over an infinite family asserted from finitely many instances:
  the constants 3 and 18/5 are proved pointwise for every factor, hence
  uniform over all orbits and all p, independent of any family parameter;
  the bound in (e) depends on the orbit, s_0 and W and is stated so. Pass.
- Extremal claims audited in the claim's own units: no sharpness or
  attained/not-attained sentence is made. The constants were nevertheless
  tested as exact-rational ratios S_p/ln P_p (enclosed): observed within
  [3.0000, 3.0709], pointwise sup 1/ln(4/3) = 3.4761 < 3.6. Pass; see
  Finding 4 on the word "exact".
- Consequence sentences are claim surfaces: each was attacked separately --
  "hence at most one odd point ... necessarily the first ... any forward
  window ... has none" (holds: index j >= 1 is never 0 mod 3); "(in
  particular any divergent orbit)" (holds by (a)); "(tame values are
  distinct positive integers below x_{s_0} 2^W P_inf)" (holds, strictly);
  "Contrapositive: ... sum_j 1/x_j = infinity and ... sum_j V_j/2^j =
  infinity" (holds via the non-strict upper bracket). The Scope paragraph's
  "L683 supplies its floor hypothesis, so the forward composition gives the
  tame-face exclusion" is a consequence sentence about a composition with a
  claim outside my read set; it is not part of the statement field and not
  load-bearing for any clause of L325 (Finding 5). Pass for the statement
  field.
- Carry hypotheses actually used by a quantified argument: (c) states
  pairwise distinctness; (e) states the floor as an explicit "If"; the proof
  of (e) invokes (a) for distinctness and (c) for P_inf < infinity, both
  available under its hypotheses. Pass.
- A composition inherits its unproved premises: (e) is a conditional and
  presents itself as one; the Scope paragraph says the converse is unproved
  and the floor is supplied by a separate theorem. No conditional conclusion
  is presented as unconditional. Pass.
- Reproducibility notes are claims: the rerun line was run in both modes
  (exit 0, 8/8, timings consistent with the docstring); "both modes cover
  every check" holds (only the sweep bound differs). The evidence index's
  bare `python3 main.py --quick` presupposes an interpreter where `tools` is
  importable (the repository interpreter); with a bare interpreter it needs
  the repository root on `PYTHONPATH` (Finding 6, informational). Pass.
- Verifier quotations are claims: outside my subject (the card's standing
  text was excluded); nothing in the extraction quotes a verifier. Not
  applicable to the reviewer.
- Verdict words spelled in full: this report writes refutation-failed in
  full. Pass.
- Certified-bracket functions fail loudly: the evidence uses exact integer
  and Fraction arithmetic with no iteration caps in verdict paths (the
  odd-point cap of 10^6 is checked by `points[-1] != 1`). Not applicable
  beyond that; pass.
- A harness leg with no failing input is decoration: each of the six legs
  was given a failing input by the planted controls; all eight plants were
  caught. Pass.
- A gate that reads caches instead of re-running is defective: `main.py`
  recomputes everything at each run; no cached summaries are read. Pass.
- Collatz-specific: 2-adic conjugacy misuse -- not applicable; every object
  is an integer orbit; no shift-space statement is transported.

The two neighboring disciplines: no statistical inference is made
(correlated samples not applicable); the evidence's coverage matches its
stated scope under the evidence contract (identities and congruences on
finite data; analytic clauses not machine-checked and said so for (a)).

## (c) Weakest steps re-derived

1. **(c)(1)<=>(2), the constant 18/5.** With t = 1/(3x) in (0, 1/3]:
   ln(1+t) <= t (tangent line of a concave function at 0). For the lower
   bound, f(t) = ln(1+t) - t + t^2/2 has f(0) = 0 and f'(t) = 1/(1+t) - 1 + t
   = t^2/(1+t) >= 0, so ln(1+t) >= t - t^2/2 (this is the alternating-series
   remainder bound the proof cites; the derivative proof needs no series).
   Then t - t^2/2 - (5/6)t = t/6 - t^2/2 = t(1-3t)/6 >= 0 exactly when
   0 <= t <= 1/3. Hence (5/6) t <= ln(1+t) <= t; summing over j < p and
   multiplying by 3: 3 ln P_p <= S_p <= (18/5) ln P_p. Both sides increase
   in p, so the limits are finite together. Sound.
2. **(I1)/(I2) without distinctness.** 2^{v_j} x_{j+1} = 3x_j + 1 =
   3x_j(1 + 1/(3x_j)); multiplying over j < p and cancelling the positive
   x_1, ..., x_{p-1} gives 2^{e_p} x_p = 3^p x_0 P_p, so y_p = x_p 2^{e_p}/3^p
   = x_0 P_p. Then y_{p+1} - y_p = x_0 P_p/(3x_p) = y_p/(3x_p) =
   (x_p/R_p)/(3x_p) = 1/(3R_p) > 0, and summing from y_0 = x_0/R_0 = x_0
   gives (I2). Checked exactly on ten orbits at every prefix (my code) and
   on four (author code). Sound; needs only x_j > 0.
3. **(e) finiteness of tame times.** Composing N T-steps from s_0: even
   steps contribute a factor 1/2; an odd step at value x contributes
   3(1 + 1/(3x))/2. So x_k = x_{s_0} 3^{O_k} P_win 2^{-N}. If 3^{O_k} <=
   2^{N+W} then x_k <= x_{s_0} 2^W P_win <= x_{s_0} 2^W P_inf, finite under
   the floor by (c)(1)<=>(2) on this orbit (a divergent orbit has distinct
   odd points by (a), so (c) applies). Distinct T-values at distinct tame
   times (by (a)) are distinct positive integers below one fixed bound, so
   there are finitely many. Sound; the only subtlety is that x_{s_0}, x_k
   here are T-clock values, an overload the statement announces with "on the
   T-clock write".

## (d) Strongest attack

The strongest attack aimed at the dyadic bracket of (c)(5), the one display
whose strictness is asserted for full infinite sums: on a divergent orbit
with sum_j 1/x_j = infinity, the left member sum_j V_j 2^{-(j+1)} is also
+infinity (the bracket forces it), so the displayed strict "<" reads
"+infinity < +infinity", which is false, and the proof's strictness argument
covers only finite prefixes and convergent series. The attack fails to
refute the statement for two reasons: (i) it exhibits no witness -- a witness
would be a divergent orbit with infinite reciprocal sum, whose existence is
open, and the corpus law marks a statement refuted only on a counterexample
or disproof; (ii) the strictness carries no weight -- the five-way equivalence
and the contrapositive of (e) use only the two-sided non-strict bracket
(sum_j 1/x_j <= sum_j V_j 2^{-j} for "non-summable dyadic occupancy"). It
survives as Finding 1, a minor statement-surface overstatement with an
obvious repair.

The second-strongest attack, on the quantifier structure of (e) (whether
"Contrapositive" is the contrapositive of the stated global-hypothesis
sentence), failed because the proof uses the floor only on the orbit at
hand, so the per-orbit implication is what is actually proved, and the
stated contrapositive is exactly its contrapositive; the global form in the
statement is a harmless weakening of the per-orbit form.

## (e) Dependencies and mention classification

Consumed-row list derived from the frozen statement field, its Conventions
and Scope paragraphs, and `_proof.md`: **empty.** `depends_on: []` agrees.
Every step of the proof is derived in place from the definition of T. The
extraction accordingly has no `premises/` folder, and `standing_rows.md`
carries only the subject's own row.

Mentions and their classification:

- **L92** (Conventions paragraph and the proof's sentence after (I1)/(I2)):
  "frame agreement, not a dependency"; the proof re-derives (I1)/(I2) and I
  re-derived them independently (Weakest step 2). Classification:
  terminology/frame reference, not load-bearing, not a consumed row.
- **L326** (proof Remarks only): cited for the polynomial size of tame
  values inside a remark that labels the converse of (e) UNPROVED and "not
  claimed anywhere in this family". Classification: context in a remark on
  a non-claim; not load-bearing; not a consumed row.
- **L683** (Scope paragraph): "supplies its floor hypothesis" in a later
  composition. L325(e) assumes the floor as an explicit hypothesis and
  asserts only the implication; the proof never uses L683. Classification:
  pointer to a downstream composition; not load-bearing for any clause; not
  a consumed row. The Scope paragraph's sentence that the composition
  "gives the tame-face exclusion" depends on L683's statement and standing,
  which are outside my read set (Finding 5).
- **L63** (Conventions paragraph): the omitted growth-cap context (the
  skipped label (d)). Classification: omitted context, not load-bearing, not
  a consumed row.

No mention was found load-bearing, so there is no assignment defect to
disclose on this head.

Dependency standing read from `standing_rows.md` as of 2026-09-18: the only
row is the subject's own, L325 -- status `proved`, tier 0, Lean name
`Collatz.L325.claim` listed (I did not read the Lean tree; the tier-0 row
means no whole-statement kernel warrant is asserted for it). No cited
premise exists, so no premise tier is at issue and part (e) of the contract
is satisfied vacuously; there is no pending dependency reading to hold the
verdict on. The explicit hypothesis of (e) is assumed, not certified, and
the statement exposes this ("If ... then ...", "Contrapositive", and the
Scope paragraph's "one-way reduction").

## Findings

1. **Strict "<" in the dyadic bracket is unsupported for divergent series.**
   Severity: minor. Load-bearing: no. Statement text: "sum_j V_j 2^{-(j+1)}
   < sum_j 1/x_j <= sum_j V_j 2^{-j}" over full sums; when sum_j 1/x_j =
   infinity (allowed under (c)'s hypothesis; this is case "not (1)" of the
   equivalence) both members are +infinity and "<" fails; the proof's
   strictness argument covers finite prefixes and convergent series only.
   The equivalence (1)<=>(5) and the contrapositive of (e) use only the
   non-strict two-sided bracket, and the three other constants in the same
   list are written for prefix sums, where strictness holds. Not a disproof
   (no witness exists short of a divergent orbit). Suggested repair: write
   the bracket for prefix sums `sum_{p<P}` like its neighbours, or weaken to
   "<=".
2. **The word "Contrapositive" names the contrapositive of the per-orbit
   implication.** Severity: informational. Load-bearing: no. The stated
   forward sentence has a global hypothesis ("on every divergent positive
   T-orbit"); its literal contrapositive would conclude only that some
   divergent orbit has infinite reciprocal sum. The sentence actually written
   (the same orbit has infinite sum and occupancy) is the contrapositive of
   the per-orbit implication, which is what the proof proves. The sentence is
   true and proved; only the label is loose.
3. **s_0 is a fixed parameter of "W-tame".** Severity: informational.
   Load-bearing: no. The statement defines N and O_k relative to s_0 and
   bounds tame values by x_{s_0} 2^W P_inf, which fixes s_0; the proof says
   "Fix". A reader letting s_0 vary with k would get a false sentence, so a
   "fix s_0" in the statement would remove the only alternative reading.
4. **"exact two-sided constants" means explicit, not sharp.** Severity:
   informational. Load-bearing: no. The constant 18/5 is proved; it is not
   sharp (the pointwise sup of 3t/ln(1+t) on (0, 1/3] is 1/ln(4/3) =
   3.4761, and the observed ratios on ten orbits lie in [3.0000, 3.0709]).
   No sharpness sentence appears in the statement, so nothing is refuted.
5. **The Scope paragraph carries a consequence sentence about a composition
   with L683.** Severity: informational for L325's clauses. Load-bearing:
   no. "L683 supplies its floor hypothesis, so the forward composition gives
   the tame-face exclusion" is true only if L683's statement is the floor of
   (e)'s antecedent; that statement and its standing are outside this
   review's read set. It is not part of the statement field and does not
   affect the verdict on L325.
6. **Evidence rerun line presupposes the repository interpreter.** Severity:
   informational. Load-bearing: no. `evidence/_index.md` says "Run `python3
   main.py --quick` (or full) from this folder"; `main.py` imports `tools`,
   so a bare interpreter needs the repository root on `PYTHONPATH` (as the
   commissioned rerun line supplies). In the repository's own interpreter the
   line runs as written. Both modes exit 0 with 8/8 checks; timings match the
   docstring.

No finding is load-bearing; no finding is a disproof of the frozen
statement; no unproved load-bearing step was found.

## Verdict

**refutation-failed.** The claimed proof of L325 -- (a), (b), (c) with its
constants, and (e) with its contrapositive -- survives the commissioned
attacks under the full contract. The one real defect found (Finding 1) is a
strict inequality asserted for full series in a case where both sides are
+infinity; it is not load-bearing, has no exhibitable witness, and has a
one-word repair.

## Limitations

- The analytic content of (a), the five equivalences as statements about
  infinite orbits, and the finiteness conclusion of (e) are not
  machine-checkable; they were verified by re-derivation, not computation.
  The computations (author's and mine) certify identities, congruences and
  the pointwise inequality on finite data only.
- I could not and did not check L683's statement or standing; the Scope
  paragraph's composition sentence (Finding 5) is therefore unassessed. It
  is outside the statement field.
- I did not open the card `_index.md`, so I cannot confirm that the
  Conventions and Scope paragraphs in `statement.md` are complete copies
  beyond the preparer's note (the preparer cut the Scope paragraph at its
  first blank line and redacted three tier remarks as `[...]`).
- I did not diff the extraction's `evidence/_index.md` against the frozen
  file because the frozen file carries an `evidence/verify/` paragraph that
  is outside my subject; I rely on the preparer's note for that file.
- The Lean name in the standing row (`Collatz.L325.claim`) was not examined;
  the review does not speak to any kernel coverage.
- The hypothesis class of (c) and the conclusion of (e) concern divergent
  orbits, none of which is known to exist; every sentence in (c) and (e) is
  vacuously true if there are none, and no computation can probe them
  directly.
- The interpreter used was the system `python3` 3.13.12 with `typer` and the
  `wiki` package importable; I did not run the evidence under the
  repository `.venv` (excluded by the assignment because its editable install
  resolves `tools` to the main checkout).

## Independence facts

Fresh context; role: independent reviewer, model Claude Fable 5.1. Read only
the extraction folder, `tools/` as of 2026-09-18 in the read-only worktree,
and the law pages `wiki/verification.md` and `wiki/anatomy.md` "Tiers". No
messages received; no delegation; no tree search; no card, research page,
`evidence/verify/` folder, review or grade opened. The frozen commit
resolves and the proof and program bytes read are those at the commit.
Written only under the review's own scratch folder; nothing under the
worktree or the main checkout was created, edited or deleted.
