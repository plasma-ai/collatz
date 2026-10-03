---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/report
title: L111 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L111 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): eleven attacks with runnable
  exact-arithmetic checks (both branches of the floor, the liminf and its
  rational pivot, the profiles, the scope extension, the fence sentence with
  an explicit witness word, the certified form, the floor reproduced through
  the identity n_p = n_0 M_p P_p on every start n_0 <= 3000, five planted
  controls); verdict refutation-failed, six findings, none a disproof.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# L111 whole-claim refutation-charge review

***

Verdict: **refutation-failed** (written in full; the opposite verdict is
refuted-as-stated). One statement-precision defect is filed against the
(iv) fence sentence (Finding 1, medium, not load-bearing, with an
explicit witness word); no load-bearing step of (i)-(iii) or of the
scope extension in (iv) fell.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Charge: refutation of
  the whole claim L111 (statement field, proof, author evidence).
- Frozen subject: the paths named below as of 2026-09-18 (a read-only
  worktree held the repository as it stood on that date with a clean
  status, the subject paths, `tools`, `wiki/verification.md` and
  `wiki/anatomy.md` unchanged against it).
- Extraction folder (read in full): a frozen extraction folder in scratch,
  not filed, containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L63_statement.md`,
  `premises/L29_statement.md`, `standing_rows.md`.
- Repository-relative paths the extraction was taken from, as the files
  name them (wiki root `collatz/`):
  - `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_index.md`,
    `statement:` field and the card body's Conventions paragraph (the card
    has no separate Scope paragraph) -> `statement.md`;
  - `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_proof.md`
    (page name `theory/wall/drift/L111_superlog_crash_exclusion/_proof`)
    -> `_proof.md`;
  - `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/_index.md`
    and `.../evidence/main.py` -> `evidence/`;
  - `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`,
    `statement:` field (path from `standing_rows.md`) ->
    `premises/L63_statement.md`;
  - L29 statement field -> `premises/L29_statement.md` (its card path is
    not named anywhere in the extraction; see Limitations).
- Law pages read in the worktree: `wiki/verification.md` (whole page) and
  `wiki/anatomy.md`, section "Tiers" (lines 270-330 as printed).
- Shared package read in the worktree: `tools/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`),
  `tools/core/maps.py` (lines 1-60, the charter map definition),
  `tools/constants.py` (first 80 lines), and directory listings of
  `tools/core` and `tools/cli`.
- Not read: the L111 card file itself (Standing, Status, History, Roadmap,
  front-matter tier), any other card, any research page, any
  `evidence/verify/` folder, any review or grade, L29's or L63's cards
  beyond the supplied statement fields. No tree search was run.
- Reviewer code and rerun instructions: see "Evidence rerun and
  independent computation" below. Code lives in this record folder
  (`independent_checks.py`, standard library only; `planted/` holds five
  mutated copies of the author harness).

### Exact claim scope and convention

Map C (n/2 on even n, 3n + 1 on odd n; `tools/core/maps.py` `collatz_c`
matches). L63 conventions: prefix of length p, k_p odd steps, e_p even
steps (k_p + e_p = p), alpha = log 2 / log 6, D_p = k_p - alpha p,
M_p = 3^{k_p}/2^{e_p} = 6^{D_p}, P_p = prod over odd steps j < p of
(1 + 1/(3 n_j)), E_p = log P_p. For a golden-mean word w, D_p(w) uses
k_p = number of ones among the first p symbols (so symbol 1 = odd step and
"itinerary" = the orbit's step-parity word). All logs natural: the
additive 1/2 in the display fixes the base (it is E_p <= 1/2 + (1/6) log
k_p from log(1 + x) <= x), and the commentary value 0.093 for 1/(6 log 6)
= 1/(6 x 1.791759...) = 0.09302 confirms it. C-side counts throughout; the
constant 1/(6 log 6) is exact; the machine evidence consumes only
certified rational forms.

Clauses: (i) FLOOR IN p, for every p >= 1 on a divergent positive
C-orbit, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6; (ii) LIMINF
THRESHOLD, liminf D_p/log p >= -1/(6 log 6), and consequently a
golden-mean word with liminf D_p(w)/log p < -1/(6 log 6) is the
itinerary of no divergent positive orbit; (iii) SUPER-LOGARITHMIC
EXCLUSION, every word with D_p(w)/log p -> -inf is the itinerary of no
divergent positive orbit, examples -c p, -p/log p, -p^eps, -(log p)^2;
(iv) SCOPE, (i)-(iii) hold verbatim for any non-eventually-periodic
positive orbit; the fence: a word with liminf exactly -1/(6 log 6) is
NOT excluded (the n_0-dependent constant absorbs any fixed offset), and
no realizability claim above the threshold.

## (a) Restatement

Fix a positive integer n_0 whose C-orbit never becomes periodic
(equivalently, by the elementary integer argument, tends to infinity).
For every cut p >= 1 the prefix discrepancy k_p - (log 2/log 6) p is at
least -(ln n_0 + 1/2 + (1/6) ln p)/ln 6. Dividing by ln p, the ratio
D_p/ln p has liminf at least -1/(6 ln 6) along every such orbit. Hence
any 0/1 word w without "11" whose word-intrinsic ratio D_p(w)/ln p has
liminf strictly below -1/(6 ln 6) is the parity itinerary of no divergent
positive orbit; in particular any word whose D_p(w)/ln p tends to -inf
(examples: D_p asymptotic to -c p with c > 0, -p/ln p, -p^eps, -(ln p)^2)
is excluded. The only use of divergence is that a non-periodic orbit
repeats no value, so its odd-step values are pairwise distinct at every
cut; hence the same three clauses hold for every non-eventually-periodic
positive orbit. The statement then fences itself: the argument does not
reach words whose ratio has liminf exactly -1/(6 ln 6) (because the
bound's constant grows with ln n_0 and can absorb any fixed offset below
the threshold line), and nothing is claimed realizable above the
threshold.

## Attacks run

1. **Re-derivation of (i), both branches.** k_p >= 1: L63(iv) display with
   log k_p <= log p (k_p <= p, log monotone), direction checked: a larger
   subtracted term lowers the bound, so D_p >= larger bound >= displayed
   bound. k_p = 0: L63(i) with empty product gives D_p >= -(log n_0)/log 6
   on every positive orbit (no distinctness needed); this is >= the
   display iff 1/2 + (1/6) log p >= 0, true for all p >= 1 (indeed for
   p > e^{-3}). Concretely at such cuts n_p = n_0/2^p is a positive
   integer, so 2^p | n_0, 2^p <= n_0 and D_p = -alpha p = -p log 2/log 6
   >= -(log n_0)/log 6. Equality is attained at n_0 = 2^t, p = t (checked
   exactly for t = 1..39). Outcome: holds.
2. **Log-base consistency.** The 1/2 is natural-log (L63's chain); the
   ratio -(1/6)(log p)/(log 6) / (log p) = -1/(6 log 6) is homogeneous in
   the base, but its numeric value 0.093 is the natural-log value; (i)'s
   1/2 and (ii)'s constant are derived in the same base. Outcome: no base
   slip.
3. **(ii), liminf and exclusion.** From (i) with p >= 2: D_p/log p >=
   -1/(6 log 6) - (log n_0 + 1/2)/(log 6 log p); the second term -> 0, so
   liminf >= -1/(6 log 6). Exclusion: if an orbit realizes w then D_p =
   D_p(w) for all p (itinerary = parity word, 1 = odd), so liminf
   D_p(w)/log p >= -1/(6 log 6) directly, contradicting L < -1/(6 log 6).
   The proof's rational-pivot version is an unrolling: for L finite or
   -inf a rational c in (L, -1/(6 log 6)) exists; liminf < c gives
   infinitely many p with D_p(w) < c log p; combined with (i) this gives
   (c + 1/(6 log 6)) log p > -(log n_0 + 1/2)/log 6 (strict; the proof
   writes >=, which is weaker and still contradicts), the left side ->
   -inf along those p. Outcome: holds. Note: golden-mean-ness of w is
   never used by the argument (a non-golden-mean word is no C-itinerary
   anyway since 3n + 1 is even), which is why (iii)'s "every word" is
   covered (Finding 4).
4. **(iii) profiles.** (-c p)/log p -> -inf for c > 0; (-p/log p)/log p =
   -p/(log p)^2 -> -inf; (-p^eps)/log p -> -inf for eps > 0;
   (-(log p)^2)/log p = -log p -> -inf. Realizability: golden-mean words
   have 0 <= k_p <= ceil(p/2), so -alpha p <= D_p <= ceil(p/2) - alpha p;
   a profile -c p with c > alpha = 0.3869 is no word's discrepancy, so
   that instance is vacuous. The statement asserts no existence of such
   words ("is the itinerary of no divergent positive orbit"); vacuity is
   not falsity. Outcome: holds.
5. **(iv) verbatim extension.** A repeated value n_i = n_j (i < j) makes
   the orbit periodic from index i (deterministic map), so
   non-eventually-periodic => no repeated value => odd-step values
   pairwise distinct at every p => L63(ii)'s hypothesis and hence
   L63(iv)'s display hold => (i)-(iii) go through unchanged (the
   consequents of (ii)/(iii) transfer because the contradiction only uses
   (i) on the realizing orbit). Fidelity: for positive C-orbits
   non-eventually-periodic and divergent coincide (a bounded integer
   orbit repeats a value; an unbounded one that did not tend to infinity
   would have a bounded subsequence, hence a repeat, hence be bounded),
   so the extension adds no orbits; it is true and records which
   hypothesis the proof consumes. Outcome: holds; L29 not consumed
   (Finding 3).
6. **Fence sentence.** Attacked as a universal statement over words with
   liminf exactly -1/(6 log 6). Outcome: the universal reading is FALSE
   with an explicit witness (Finding 1); the reading "the argument does
   not exclude every such word / cannot be sharpened to equality because
   bounded-offset threshold words satisfy (i) for large n_0" is TRUE
   (contrast check E(e) below). The proof does not treat the real-valued
   profile -(log n_0 + 1/2 + (1/6) log p)/log 6 as a word's discrepancy
   (it only says the floor "permits" it), so that sub-point is clean.
7. **Evidence: certified form derivation.** For k_p >= 1, (i) <=>
   6^{D_p} >= 1/(n_0 e^{1/2} p^{1/6}) <=> (3^{k_p}/2^{e_p}) n_0 e^{1/2}
   p^{1/6} >= 1 <=> (sixth power, all positive) 3^{6 k_p} e^3 p n_0^6 >=
   2^{6 e_p}. Replacing e^3 = 20.0855... by LB = 20 < e^3 gives a
   SUFFICIENT (stronger) certified form. k_p = 0 branch: n_0 >= 2^{e_p}
   is exactly D_p = -alpha p >= -(log n_0)/log 6 (stronger than the
   display). Outcome: forms correct and stronger, not weaker.
8. **Evidence: what it checks and whether it could pass while the claim
   is false.** It checks the display on finite prefixes of five
   non-divergent rides whose odd values are verified distinct (the
   distinctness check runs first in order and is recorded as its own
   check; the display check runs regardless but a distinctness failure
   fails the run), plus k_p <= p, plus the e^3 > 20 certificate, plus two
   teeth probes on manufactured non-orbit tuples (both branches). It
   cannot and does not check (ii)-(iii) (calculus) or anything about
   divergent orbits; it is base-case coverage of a display that L63
   warrants. It would pass unchanged if the log p term were dropped from
   the display (planted control 5), so the data legs do not test the
   specific p-dependence (Finding 5). Outcome: honest as described on
   the evidence page; no overclaim found.
9. **Independent reproduction by a structurally different route.** My
   leg A checks (i) through the exact identity n_p = n_0 M_p P_p: the
   display is equivalent to n_p^6 e^3 p >= P_p^6, certified as
   n_p^6 * 20 * p >= P_p^6 with P_p an exact Fraction, never touching
   k_p, e_p or n_0 in the comparison; run over every start n_0 <= 3000 to
   its arrival at 1 (212070 cuts with k_p >= 1, 2993 with k_p = 0), on
   400-step prefixes of five large starts (63728127, 2^100 + 1,
   3^80 + 2, 10^60 + 7, 2^200), and on the k_p = 0 boundary. The e^3 > 20
   certificate is re-proved from ((1 + 1/1000)^1000)^3 > 20 exactly (the
   sequence increases to e), not from the series. Outcome: all pass; a
   bug in the author's k/e bookkeeping or in the sixth-power algebra
   could not affect both routes the same way.
10. **Planted controls on the author harness** (copies under `planted/`
    in this record folder, run with the same PYTHONPATH): LB = 21 -> certificate
    check fails, exit 1; ride of 27 extended to 115 steps (past 1, odd
    value 1 repeats) -> distinctness check fails, exit 1; n_0^6 factor
    dropped -> display fails on 27 and 703, exit 1; k = 0 branch
    tightened to n_0 >= 2^{e+1} -> fails on 64, exit 1; p factor dropped
    -> ALL 12 CHECKS PASS, exit 0 (Finding 5).
11. **Sanity of the consumed L63(ii) constant** (outside the subject,
    L63 taken at tier 1): C(k)^6 <= 20 k <= e^3 k exactly for k <= 2000,
    i.e. log C(k) <= 1/2 + (1/6) log k on that range. Outcome: consistent.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present; every quantifier is over
  all p >= 1 / all divergent orbits and is proved so.
- induction presupposing termination: inapplicable (no induction).
- probabilistic or averaging heuristics as proofs: absent.
- circular use of a statement equivalent to the claim: absent; the
  argument is a rearrangement of L63(iv), a distinct and weaker-in-form
  statement, and L63's own proof is not in the subject.
- exceptional sets dropped from density arguments: inapplicable.
- finite verification cited as more than base-case coverage: not
  present; the evidence page names the data legs as certified checks of
  the display on finite rides and names (ii)-(iii) as unchecked
  calculus. See Finding 5 for what the data does not discriminate.
- convergence of a relaxed or averaged system standing in for the actual
  objects: absent; D_p is the actual orbit quantity.

Named patterns:

- Model-class transport instead of entailment: inapplicable.
- Uniformity over an infinite family asserted from finitely many
  instances: not present; the constants 1/2 and 1/6 come from L63's
  statement and depend on nothing but n_0 (which is displayed).
- Extremal claims audited in the claim's own units: the fence sentence
  is the only extremal-flavoured sentence (sharpness of the threshold);
  audited in its own coordinates (liminf of D_p/log p) -> Finding 1.
- Consequence sentences are claim surfaces: (ii)'s "consequently", (iii)'s
  "in particular", and (iv)'s "so" attacked separately (attacks 3, 4, 5);
  all hold. The fence's "is NOT excluded" attacked separately -> Finding
  1.
- Carry hypotheses actually used by a quantified argument: the only
  hypothesis used is pairwise-distinct odd values, and (iv) says so.
- A composition inherits its unproved premises: the composition consumes
  L63(i), (ii), (iv) first sentence at tier 1; no clause is owed. L29 is
  cited as terrain and not consumed (Finding 3).
- Reproducibility notes are claims: rerun line executed verbatim: exit 0,
  12 checks quick, 18 full, 0.16 s each; matches `_index.md` and the
  docstring. Undeclared third-party dependency confirmed (Finding 6).
- Verifier quotations are claims: outside the reviewer's subject (card
  standing text not read).
- Verdict words spelled in full: done throughout.
- Certified-bracket functions fail loudly: inapplicable (no brackets or
  iteration caps; exact integer/Fraction comparisons only).
- A harness leg with no failing input is decoration: each leg has a
  failing input, shown by planted controls 1-4 and the two teeth probes;
  the data legs' failing inputs are the mutations in controls 3 and 4.
  The p factor, however, has no failing input in the data legs (control
  5) -> Finding 5 (low).
- A gate that reads caches instead of re-running is defective: not
  present; `main.py` recomputes everything on each run.

Collatz-specific: 2-adic conjugacy misuse — inapplicable (integer orbits
throughout; the parity word is used only as the itinerary of an actual
integer orbit).

Two neighbouring disciplines: no statistical inference is made
(correlated samples inapplicable); coverage matching is reported under
attack 8 and Finding 5.

## (c) Weakest steps re-derived

1. **k_p = 0 branch of (i).** The display at such cuts is not L63(iv)'s
   first sentence but its second, which rests on L63(i) with P_p = 1:
   n_p = n_0/2^{p} >= 1 gives 3^0/2^p >= 1/n_0, i.e. D_p log 6 = -p log 2
   >= -log n_0. The display follows because 1/2 + (1/6) log p >= 0 for
   p >= 1. No distinctness is needed here, so the branch holds on every
   positive orbit. Verified exactly at the equality case n_0 = 2^t.
2. **Passage from (i) to the exclusion in (ii).** The hidden step is
   D_p = D_p(w) under realization, which needs "itinerary" to be the
   parity word with 1 = odd; the statement's convention sentence fixes
   exactly this (k_p = ones among the first p symbols, k_p = odd steps).
   With that, liminf D_p(w)/log p = liminf D_p/log p >= -1/(6 log 6) and
   the contradiction is immediate; the rational pivot is unnecessary but
   correct.
3. **(iv) extension.** Contrapositive of "a repeated value makes the
   orbit eventually periodic", which is the determinism of C; then
   L63(ii)'s parenthetical "as holds at every p when the orbit repeats no
   value" makes L63(iv)'s display available. The extension is vacuous as
   an enlargement of the orbit class (the two classes coincide for
   positive integer orbits) but true.

## (d) Strongest attack

The strongest attack was on the fence sentence, taken at its parallel
universal reading with (ii): "every word with liminf D_p(w)/log p exactly
-1/(6 log 6) is not excluded by this argument". Witness: the golden-mean
word w with k_p = floor(alpha p - T log(p + 10) - sqrt(log(p + 10)) + 2),
T = 1/(6 log 6). Its defining real function m(p) has increments in
(alpha - 0.04, alpha) (the subtracted bracket is positive, decreasing,
and equals 0.0400 at p = 0), so k_0 = 0, increments of k_p are 0 or 1,
and no two consecutive 1s occur (m(p + 2) - m(p) < 2 alpha < 1); w is a
golden-mean word. Its discrepancy satisfies -T log(p + 10) -
sqrt(log(p + 10)) + 1 < D_p(w) <= -T log(p + 10) - sqrt(log(p + 10)) + 2,
so D_p(w)/log p -> -T: the liminf is exactly the threshold. Yet
D_p(w) + T log p <= -sqrt(log(p + 10)) + 2 -> -inf, while (i) requires
D_p + T log p >= -(log n_0 + 1/2)/log 6 for every p on any divergent
orbit with start n_0. So for every n_0 the bound (i) fails at every p
with sqrt(log(p + 10)) > 2 + (log n_0 + 1/2)/log 6, and w is the
itinerary of NO divergent positive orbit — excluded by L111's own (i).
Exact-arithmetic exhibits (necessary form 3^{6k} * 21 * p * n_0^6 <
2^{6e} with e^3 < 21, k_p computed in 60-digit Decimal with the floor
certified): n_0 = 4 fails at p = 1000 (k_p = 385, e_p = 615); n_0 = 20
fails at p = 10^7 (k_p = 3868524, e_p = 6131476). For n_0 = 10^6 the
first failing cuts have log p > 99.8 and for n_0 = 10^100 log p >
17105.7 (analytic; beyond exact exhibit). Contrast: the bounded-offset
threshold word k_p = floor(alpha p - T log(p + 10) + 1) passes (i)'s
certified form with n_0 = 100 at every p <= 20000, so the fixed-offset
claim in the parenthetical is true.

Why this did not refute the claim as a whole: the sentence is a scope
disclaimer ("the threshold itself is out of reach of this argument"),
its parenthetical restricts the reason to fixed offsets, and under the
universal reading it would contradict clause (i) of the same statement,
which forces the coherent reading to be the narrower one: (ii) cannot be
sharpened to liminf = -1/(6 log 6) because some threshold words (those
within a bounded offset of the line) satisfy (i) for a large enough n_0.
Under that reading the sentence is true. The defect is that the sentence
conflates "liminf exactly the threshold" with "bounded offset from the
threshold line"; these differ by the o(log p) unbounded offsets my
witness uses. It does not touch (i)-(iii), and its error runs in the
safe direction (the method excludes more than the fence admits). It is
filed as Finding 1 for repair, and the grader may weigh the reading.

## (e) Dependencies

- **L63** (`theory/wall/drift/L63_quantified_drift_floor/_index.md`):
  standing row as of 2026-09-18 in `standing_rows.md`: area wall, status
  proved, tier 1, no `standing: stale` mark. Consumed: (i) the exact
  identity and floor D_p >= -(log n_0 + E_p)/log 6 (used for the k_p = 0
  branch, empty product); (ii) the packing cap E_p <= 1/2 + (1/6) log k_p
  under pairwise-distinct odd values, together with its parenthetical
  that distinctness holds at every p when the orbit repeats no value, in
  particular when divergent; (iv) first sentence, the display
  rearranged, and the k_p = 0 outright floor. Not consumed: (iii), the
  (100)^inf example (named only), (v). The proof uses nothing beyond
  what L63's statement states; in particular the hypothesis "on such an
  orbit" in L63(iv) is read as pairwise-distinct odd values, exactly as
  L63(ii) defines it. Load-bearing at tier 1: passes (e).
- **L29** (`premises/L29_statement.md`, header: status proved, tier 1;
  no standing row supplied in `standing_rows.md`): cited in the proof's
  (iv) as "the value-repeat dichotomy, L29 terrain, consumed inside
  L63(ii)". No step consumes L29 directly: the direction used
  (non-eventually-periodic => no repeated value) is the contrapositive
  of determinism, and "divergent => distinct values" is carried by
  L63(ii)'s own statement. L29 is terrain, not an (e) citation; its
  absence from `depends_on` is consistent with that. Were it counted, the
  header's tier 1 would still pass (e), subject to the limitation that
  its standing row was not supplied.
- Dependency reading used: the frozen `standing_rows.md` as of
  2026-09-18. I have no live-ledger access under the read set; if L63's
  standing changed after 2026-09-18 the grader must apply the live
  reading.

## Findings

1. **Fence sentence false under its universal reading** — severity
   medium; not load-bearing (consumed by nothing in (i)-(iii) or (iv)'s
   extension); error in the safe direction. Statement (iv): "a word with
   liminf exactly -1/(6 log 6) is NOT excluded (the n_0-dependent
   constant absorbs any fixed offset)". Witness above: a golden-mean word
   with liminf exactly the threshold that (i) excludes for every n_0. The
   proof's (iv) conclusion "no word-intrinsic contradiction arises at
   liminf exactly -1/(6 log 6) from this bound alone" overreaches what
   it shows (fixed offsets only). Repair: restrict the fence to words
   with D_p(w) >= -(1/(6 log 6)) log p - K for a constant K (bounded
   offset), or phrase it existentially ("(ii) cannot be sharpened to
   equality: some words at the threshold satisfy (i) for large n_0").
   Under the coherent narrower reading the sentence is true, which is
   why the verdict is refutation-failed rather than refuted-as-stated.
2. **(iv)'s extension is vacuous as an enlargement** — severity low;
   fidelity observation, not a defect. For positive C-orbits
   non-eventually-periodic and divergent coincide by an elementary
   integer argument, so "(i)-(iii) hold verbatim for any
   non-eventually-periodic positive orbit" adds no orbits; its content is
   the correct remark that only distinctness is consumed.
3. **L29 cited but not consumed; not in depends_on** — severity low;
   not load-bearing. The proof's (iv) names L29 as terrain "consumed
   inside L63(ii)". No step of L111 uses L29's statement; the elementary
   direction is determinism. The proof could state that direction in one
   clause ("a repeated value makes the orbit eventually periodic") rather
   than by pointer. `depends_on: ['L63']` is accurate.
4. **(iii) says "every word" while D_p(w) is defined and (ii) is stated
   for golden-mean words** — severity low; not load-bearing. The gap is
   closed two ways: (ii)'s argument never uses golden-mean-ness, and a
   word containing "11" is the itinerary of no C-orbit at all (3n + 1 is
   even). Also "D_p ~ -c p" needs c > 0 to be an instance of "decays";
   the statement's words "decays" and "linear" carry that. Cosmetic.
5. **Data legs do not exercise the p-dependence of the display** —
   severity low; not a defect of the claim. Planted control 5 (the p
   factor deleted from the certified form, i.e. the stronger display
   D_p >= -(log n_0 + 1/2)/log 6) passes all 12 checks: on real finite
   rides P_p is far below the packing cap, so the log term is never
   needed and the harness cannot tell the claimed display from a stronger
   one. This is inherent in finite-orbit data (the evidence page already
   calls the (ii)-(iii) content unchecked calculus) and the teeth probes
   do flip with p; recorded so nobody reads the green run as testing the
   log p term.
6. **Undeclared third-party dependency of the evidence** — severity low;
   reproducibility note. `main.py` imports only the standard library and
   `tools`, but `tools/__init__.py` re-exports `tools.cli`, which imports
   `typer`; confirmed: with `typer` made unimportable, `import tools`
   raises `ModuleNotFoundError`. Without the PYTHONPATH entry the run
   fails with `No module named 'tools'`. The docstring's "Runtime: ~0.1 s"
   holds (0.16 s wall each mode here).

## Evidence rerun and independent computation

Author evidence, rerun verbatim from the extraction folder (the rerun
lines are written here relative to the repository root, against the
committed `evidence/main.py`, byte-identical to the extraction's copy; the
review ran the extraction's copy with the worktree root on PYTHONPATH):

```
cd <repository root>
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py --quick
  -> exit 0, "ALL CHECKS PASS (12 checks)", 0.16 s
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py
  -> exit 0, "ALL CHECKS PASS (18 checks)", 0.16 s
```

Interpreter: python3 3.13.12 (pyenv shim), typer 0.27.0 present. Checks,
in order: certificate 20 < e^3 (cube of the exact series partial sum to
12!); per ride (27/111, 703/170, 64/6; full adds 871/178,
63728127/300): distinct odd values on the sampled prefix, certified
display at every cut p >= 1 (k_p = 0 branch as n_0 >= 2^{e_p}, exercised
by 64's six pure-halving cuts with equality at p = 6), k_p <= p at every
cut; two teeth probes on manufactured tuples, one per branch.

Reviewer's code (standard library only):

```
cd <repository root>
python3 -u collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/independent_checks.py
  -> exit 0, "ALL CHECKS PASS", ~55 s wall
```

Legs: C (e^3 > 20 via ((1 + 1/1000)^1000)^3, and e^3 < 21 via a series
tail bound), A/B (identity and floor via the identity route on all
n_0 <= 3000 and five large starts, plus the k_p = 0 boundary), D (L63(ii)
constant sanity, k <= 2000), E (fence witness: golden-mean check to
p = 200000 and the all-p increment argument, ratio and offset printout at
p = 10^2..10^7, exact failing cuts for n_0 = 4 and 20, analytic failing
range for n_0 = 10^6 and 10^100, bounded-offset contrast), F (word
realizability bounds, printed). Planted controls: `planted/c1_lb21.py`
(exit 1), `c2_repeat.py` (exit 1), `c3_no_n0.py` (exit 1),
`c4_k0_branch.py` (exit 1), `c5_no_p.py` (exit 0; Finding 5), each run
from the repository root as `PYTHONPATH=. python3 <file> --quick`.

## Verdict

**refutation-failed.** Clauses (i), (ii), (iii) and the extension in (iv)
are proved by the supplied argument from L63's statement at tier 1; the
evidence is honest about its coverage and reruns green. The fence
sentence in (iv) is imprecise: read as a universal over words with
liminf exactly -1/(6 log 6) it is false (Finding 1, witness above); read
as the disclaimer its parenthetical and the rest of the statement force,
it is true. No load-bearing defect survives. Not refuted-as-stated.

## Limitations

- "Divergent", "itinerary", "realizes" and "golden-mean word" are not
  formally defined inside the extraction; I used the conventional
  meanings fixed by the statement's convention sentence (1 = odd step,
  k_p = ones) and L29's definition of divergent (unbounded, equivalently
  n_k -> inf). A different reading of "itinerary" would change attack 3.
- L29's card path and standing row are not in the extraction; its tier 1
  is taken from the premise file's header. Not load-bearing (Finding 3).
- L63's proof and evidence were not in the subject; L63 is taken at its
  recorded tier 1. My leg D is a sanity check of its constant, not a
  verification of L63.
- The fence witness's exclusion for n_0 >= 10^6 is analytic; exact
  exhibits were feasible only for n_0 = 4 and 20 (the failing cuts grow
  like exp(((log n_0 + 1/2)/log 6 + 2)^2)).
- The golden-mean check of the witness to p = 200000 uses floating-point
  floors; the all-p property rests on the increment argument (bracket
  0.0400 < alpha), which is exact reasoning about a monotone real
  function, not on the float scan.
- No live-ledger check was possible under the read set; dependency
  standing is read from the frozen `standing_rows.md`.
- Reviewer reading depth: every file of the extraction in full;
  `wiki/verification.md` in full; `wiki/anatomy.md` Tiers section only;
  `tools/core/harness.py` in full; `tools/core/maps.py` lines 1-60;
  `tools/__init__.py`; `tools/constants.py` lines 1-80.

## Independence

- Reviewer: fresh-context session, Claude Fable 5.1; not the author, not
  a collaborator on L111 or L63, no prior context on either.
- Allowed material: the extraction folder, `tools/` and the two law pages
  in the read-only worktree of the repository as it stood on 2026-09-18.
  Actually read: as listed under Subject and Limitations, nothing else.
  No claim card, research page, `evidence/verify/` folder, review or
  grade was opened; no tree search was run (one `git diff --stat` against
  the frozen tree of 2026-09-18 restricted to the subject paths, `tools/`
  and the two law pages confirmed the worktree matches the frozen tree;
  it printed nothing).
- The frozen subject stayed unchanged: the worktree held the repository
  as it stood on 2026-09-18 with a clean status, and the extraction
  files are the ones read and rerun.
- No messages were received or sent to any other agent or session; no
  delegation; no excluded communication or search exposure occurred. The
  only inputs were the commissioning assignment text and the files above.
- All writes were confined to the review's scratch folder; nothing under
  the worktree or the main checkout was created, edited or deleted.
- Date of review: 2026-09-18 (UTC).
