---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/report
title: L22 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L22 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): eight attacks, three runnable
  exact-integer legs (a class audit over parity words with every class
  confirmed on its integer orbit, an own-code sigma/chi scan to 2^24, the
  class-to-integer transfer on every n <= 2^22) and nine planted controls;
  verdict refutation-failed, four findings, none a counterexample or an
  unproved load-bearing step; L20 and L21 the premises, tier 1 on 2026-09-18.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L22 refutation-charge whole-claim review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Charge: refutation of
  L22 (sigma/chi agreement through level 30) under the Collatz corpus
  verification contract (`wiki/verification.md`, tier law in
  `wiki/anatomy.md` 'Tiers').
- Frozen subject: the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date).
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L20_statement.md`,
  `premises/L21_statement.md`, `standing_rows.md`.
- Repository-relative paths the extraction names (front matter and
  statement header):
  `collatz/theory/models_computation/L22_sigma_chi_agreement/_proof.md`,
  `collatz/theory/models_computation/L22_sigma_chi_agreement/evidence/_index.md`,
  `collatz/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py`;
  `statement.md` is the card's `statement:` field with its Conventions and
  Scope paragraphs appended (card file not opened); premise statement fields
  of L20 (`.../L20_dk_exactly_regular/_index.md`) and L21
  (`.../L21_fixed_level_obstruction/_index.md`), tiers as recorded;
  `standing_rows.md` = the two premise rows of `collatz/standing.md` as of
  2026-09-18.
- Frozen-bytes check: `_proof.md`, `evidence/_index.md` and
  `evidence/main.py` as they stood on 2026-09-18 are byte-identical to
  the extraction copies. `tools/` in the worktree is the text of that
  date, and `git status` is clean there.
- Read set outside the extraction: `wiki/verification.md` (whole),
  `wiki/anatomy.md` section 'Tiers', and the shared package files the
  evidence imports transitively: `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`),
  `tools/core/orbits.py` (`stopping_time`, `coefficient_stopping_time`),
  `tools/core/maps.py` (`t_step`).
- Not read: the L22 card file, the L20 and L21 card files and proof pages
  (the L22 proof cites "L20's proof page, steps 0-2" -- not in the
  extraction), any research page, any `evidence/verify/` folder, any review
  or grade, the live ledger. No tree search was performed; the only `git`
  reads were `cat-file -e`/`show` of the three L22 paths listed above and
  the diff of `tools/`.
- Reviewer code and rerun instructions: all in this folder
  (`collatz/theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/`):
  `indep_audit.py [JMAX]` (independent class audit, `python3 indep_audit.py 30`,
  ~10 s, exit 0), `indep_scan.py [NMAX]` (own-code sigma/chi scan,
  `python3 indep_scan.py 16777216`, ~6 s, exit 0), `step4_completeness.py
  [NMAX]` (integers-to-classes check, ~5 s, exit 0), `mutations.py`
  (planted controls on a copy of the author harness; in its filed form it
  takes the frozen `main.py` from git at the subject revision, mutates it in
  a temporary folder and puts the repository root on `PYTHONPATH`, so it
  runs with an interpreter that imports the repository's `tools`; the nine
  mutations are also filed as unified diffs under `mutants/`), and
  `audit30.log` (output of the level-30 audit). None of the reviewer's
  mathematical legs imports the shared `tools` package; `mutations.py` runs
  the author's harness copies against it.

## (a) Restatement

Let T act on positive integers by T(n) = n/2 for even n and (3n + 1)/2 for
odd n. For j >= 0 let a_j(n) be the number of odd terms among n, T(n), ...,
T^{j-1}(n). sigma(n) is the least j >= 1 with T^j(n) < n, undefined when no
such j exists (so sigma(1) is undefined). chi(n) is the least j >= 1 with
3^{a_j(n)} < 2^j (chi(1) = 2). THEOREM: for every integer n >= 2 with
chi(n) <= 30, sigma(n) exists and sigma(n) = chi(n). The statement further
asserts, as facts: (i) the residue classes (r mod 2^j) whose parity word
first dips at a level j <= 30 number exactly 1,166,059 and lie over exactly
the 19 levels 1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26,
27, 29; (ii) each such class satisfies n d > rho at its least member
exceeding 1 (n = 5 for the class 1 mod 4, the least member otherwise), where
d = 2^j - 3^a > 0 and (a, rho) are the class's prefix data; monotonicity in n
then gives it for every member > 1; (iii) n = 1 is the unique point where a
class's literal least member has n d = rho; (iv) the bound 30 is a hard
boundary; the unbounded statement (the coefficient stopping time conjecture)
is open, would imply no nontrivial positive cycles, and would not imply
convergence. Conventions: step data (3, +1); shortcut map; sigma(1)
undefined; chi(1) = 2.

## Attacks run

1. **Step 1 (sigma >= chi) re-derived.** For 1 <= i < chi(n), minimality
   gives 3^{a_i} >= 2^i; 3^{a_i} is odd and 2^i (i >= 1) is even, so the
   inequality is strict. The affine identity T^i(n) = (3^{a_i} n +
   rho_i)/2^i with rho_i >= 0 (rho_0 = 0; an even step keeps (a, rho); an
   odd step sends (a, rho) to (a + 1, 3 rho + 2^i), so rho_i >= 0 by
   induction) gives T^i(n) >= 3^{a_i} n / 2^i > n. Outcome: sound.
   Computational corroboration: my enumeration flags any 3^a = 2^{j}
   coincidence (`equality-3a-2j`) and any odd-extension dip; none occurred
   to level 30. Mutant M3 (author's survival test `>` changed to `>=`)
   passes unchanged, as the parity argument predicts.
2. **Steps 2 and 4 re-derived.** For n' = n + m 2^j, induction on i <= j
   gives T^i(n') = T^i(n) + 3^{a_i} m 2^{j-i}, the added term being even for
   i < j, so the length-j parity word and (a_j, rho_j) are constant on
   residue classes mod 2^j (only this direction is needed for the
   theorem). At a first dip, T^j(n) < n iff 3^a n + rho < 2^j n iff
   n d > rho with d = 2^j - 3^a > 0; the left side is strictly increasing
   in n. Members > 1 of class r mod 2^j are >= n_min := r if r > 1, else
   r + 2^j (r = 1 only occurs at level 2; r = 0 only at level 1, with
   n_min = 2). Every n >= 2 with chi(n) = j <= 30 lies in the class
   (j, n mod 2^j), which first dips at j; the enumeration lists every such
   class because it lifts every surviving residue mod 2^i to both residues
   mod 2^{i+1} and records a class exactly when the lift first dips; the
   level is forced to equal chi(n), so the class is unique. Outcome: sound.
   Integer-side check (`step4_completeness.py`, 2 <= n <= 2^22): every n
   with chi(n) <= 30 landed in an enumerated class at level chi(n), none
   fell below its class's n_min, and all 55,800 classes with n_min <= 2^22
   were realized by the scan.
3. **Independent audit, structurally distinct route** (`indep_audit.py 30`,
   exit 0, 9.3 s). Enumeration over parity words (not residues); residue of a
   word built by suffix recursion through the inverse map with the modular
   inverse of 3 mod 2^k (not forward parity splitting); rho by its closed
   form sum_{w_i = 1} 2^i 3^{#ones after i} (not the recurrence); and every
   one of the 1,166,059 classes confirmed by direct orbit iteration at n_min
   (realized parity word equals the enumerated word, T^i(n_min) > n_min for
   1 <= i < j, T^j(n_min) < n_min, and T^j(n_min) = (3^a n_min + rho)/2^j
   exactly), plus 5,900 further members n_min + m 2^j (m in {1, 2, 3,
   10^6 + 7, 2^40 + 1}) checked the same way. Results: total 1,166,059;
   realized levels exactly the 19 listed Beatty levels; 30 is not a Beatty
   level and 31 is; per-level counts equal my word DP f_{j-1}(a_j) at every
   level; zero violations; per-level minima 2, 4, 16, 32, 256, 256, 83,968,
   438,272, 303,104, 1,638,400, 2,228,224, 43,253,760, 122,683,392,
   77,594,624, 2,298,478,592, 654,311,424, 23,756,537,856, 939,524,096,
   24,159,191,040 at levels 1, 2, 4, ..., 29 (anchors 2, 4, 43,253,760,
   24,159,191,040 match the statement/proof); the literal least member fails
   the strict inequality exactly once, at (level 2, residue 1, n = 1,
   d = 1, rho = 1). At JMAX = 18 the same code gives 1,752 classes and
   level-18 minimum 43,253,760, matching the harness's quick mode.
4. **Author evidence rerun** (verbatim rerun line; `PYTHONPATH` = the
   worktree of the repository as it stood on 2026-09-18). Quick: exit 0,
   `ALL CHECKS PASS (10 checks)`, 0.16 s real (audit to 18, scan to 2^14).
   Full: exit 0, `ALL CHECKS PASS (12 checks)`, 5.49 s real (audit to 30,
   total 1,166,059, scan to 2^20). Matches the proof page's "quick about 0.1
   s, full about 6 s" and the assignment's "10 checks". The docstring's
   "13.9-million-node enumeration" equals the survivor count at depths 0..29
   (13,937,332 by the DP), i.e. the nodes the DFS expands.
5. **Own-code sigma/chi scan** (`indep_scan.py`, no shared imports): for
   2 <= n <= 2^24 (16,777,216), zero n with chi(n) <= 30 and sigma(n) !=
   chi(n); sigma(1) undefined and chi(1) = 2 confirmed; no step-cap hits
   (cap 5000); maximum chi in range 287 (n = 13,421,671); maximum chi below
   2^20 is 183. Informational, outside the claim: the 199,643 scanned n
   with chi(n) > 30 also had sigma = chi. My (sigma, chi) agrees with the
   shared `stopping_time`/`coefficient_stopping_time` on 2..4999 and 20,000
   random n < 2^40 (0 mismatches), and reproduces the hand values
   sigma(3) = chi(3) = 4, sigma(7) = 7, sigma(27) = 59.
6. **Parenthetical about the full conjecture pressed.** "Would imply no
   nontrivial positive cycles": take a cycle of T on positive integers not
   containing 1, with minimum m >= 2 and period L; it contains an odd step
   (otherwise T^L(m) = m/2^L != m), so rho_L > 0 and m(2^L - 3^{A}) = rho_L
   forces 2^L > 3^A, whence chi(m) <= L is finite while sigma(m) is
   undefined (the orbit never drops below m). Under the card's own
   convention -- the same one that excludes n = 1 because sigma(1) is
   undefined while chi(1) = 2 -- that is a failure of sigma = chi, so the
   conjecture excludes such cycles. Outcome: correct. "Would not imply
   convergence": a divergent orbit with every element having finite
   sigma = chi is consistent with the conjecture, so the conjecture does not
   by itself rule out divergence; but "would not imply" stated flatly is a
   non-implication that no one can prove without a divergent-orbit model
   (see Finding 3). Outcome: half correct as written, half imprecise;
   neither half is a theorem clause.
7. **Planted controls on the author harness** (`mutations.py`, nine
   mutants of a copy of `main.py`): M1 audit at the literal least member --
   FAIL as required (margin check and level-2 anchor); M2 rho recurrence
   off by 2 -- FAIL (margins, anchors, tight point); M3 `>` to `>=` -- PASS as
   predicted (no behaviour change); M4 total constant 1,166,058 (full) --
   FAIL (total check only); M5 parity bit flipped -- FAIL via the anchors and
   tight point while the DP-count identity still passes (so the anchors,
   not the count identity, carry the teeth against wrong residues); M6 scan
   from n = 1 -- FAIL (sigma(1) undefined); M7 audit to 29 instead of 30
   (full) -- PASS, informational: 30 is dipless so coverage is identical, and
   the total-at-30 check is skipped for jmax < 30; M8 level 29 silently
   dropped (full) -- FAIL (DP identity, level set, total, level-29 anchor);
   M9 audit one full period below n_min -- FAIL. Every mutant that should
   fail failed; each harness leg has a named failing input.
8. **Edge cases and conventions.** chi(1) = 2, sigma(1) undefined
   (confirmed by my code and by the shared functions); class 0 mod 2 at
   level 1 has n_min = 2 = literal least member, margin 2; class 1 mod 4 at
   level 2 has n_min = 5, margin 4, literal least member margin 0; no n has
   chi(n) = 30 (30 is not a Beatty level), so "chi <= 30" and "chi <= 29"
   have the same extension; n = 2^k has chi = sigma = 1.

## Findings

1. **Severity: minor. Load-bearing: no.** The proof cites "L20's proof
   page, steps 0-2" for the affine identity with rho >= 0 and for the
   descent inequality, and "the Terras bijection" for Step 4. The frozen
   premise statement fields carry the affine identity only as a definition
   of prefix data (L21) and the descent threshold N_p = floor(rho_p/d_p) + 1
   (L21 (iii)); neither states rho >= 0 nor a words-to-classes bijection,
   and L20's statement field states neither. The proof therefore leans on a
   proof page outside its premises' statement fields. The facts are
   elementary and are re-derived above (Attacks 1-2); the theorem needs
   only that parity words are constant on residue classes, and the
   surjectivity direction (used for the DP cross-check) is exhibited
   constructively by my inverse-map residue construction verified by direct
   orbit on all 1,166,059 classes. Recommend citing L21's statement (prefix
   data and (iii)) and proving rho >= 0 in one line on the L22 proof page.
2. **Severity: minor. Load-bearing: no.** `check_scan` in `evidence/main.py`
   treats a double cap exhaustion as agreement: both shared functions return
   `None` at `max_steps=1000`, and `None != None` is false, so such an n
   would silently pass. No n in the scanned range comes near the cap
   (maximum chi below 2^20 is 183, below 2^24 is 287), so the leg's
   reported coverage is real; but the leg does not fail loudly on cap
   exhaustion (checklist: certified-bracket functions fail loudly). A
   `chi is not None and chi == sigma` test would close it. The theorem does
   not rest on this leg.
3. **Severity: note. Load-bearing: no.** The statement's parenthetical says
   the full conjecture "would not imply convergence". As a flat
   non-implication this is not provable (if the target conjecture is true,
   every statement materially implies it); the defensible wording is "is
   not known to imply convergence" or "does not by itself exclude divergent
   orbits". The companion clause "would imply no nontrivial positive
   cycles" is correct under the card's convention (Attack 6). The
   parenthetical describes the open conjecture, not the theorem, and the
   Scope paragraph already says "nothing here bears on convergence".
4. **Severity: note. Load-bearing: no.** The proof's "the minimum margin
   per level runs 2 at j = 1, 4 at j = 2, up to 24,159,191,040 at j = 29" is
   true as an endpoint statement (level 29 has the largest per-level
   minimum), but the minima are not monotone in j (level 13: 303,104 <
   level 12: 438,272; 21 < 20; 24 < 23; 27 < 26), so "runs ... up to" should
   not be read as monotone growth.

No finding is a defect in the frozen statement or a gap in its proof.

## (b) Checklist verdicts

- "almost all" upgraded to "all": absent -- the per-class certificate covers
  every member of every class, and the quantifier is exactly {n >= 2 :
  chi(n) <= 30}. Pass.
- Induction presupposing termination: none used. Not applicable.
- Probabilistic or averaging heuristics as proof: none. Not applicable.
- Circular use of an equivalent statement: none; the DP cross-check is
  independent of the audit. Pass.
- Exceptional sets dropped from density arguments: no density argument;
  the one exceptional point n = 1 is excluded explicitly and shown unique.
  Pass.
- Finite verification cited as more than base-case coverage: the finite
  audit is a complete certificate for the infinite set by monotonicity; the
  statement disclaims everything beyond level 30. Pass.
- Relaxed or averaged system standing in for the objects: none. Not
  applicable.
- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: the
  per-class bound is proved uniform by monotonicity, not sampled. Pass.
- Extremal claims audited in the claim's own units: the tight point and
  per-level minima are integer margins n d - rho; recomputed in exactly
  those units by a different route. Pass.
- Consequence sentences are claim surfaces: the parenthetical about the
  full conjecture was attacked separately (Attack 6, Finding 3). Pass with
  a wording note.
- Carry hypotheses actually used: d > 0 at a dip and rho >= 0 are both
  established; no hidden hypothesis. Pass.
- A composition inherits its unproved premises: the premises are used only
  for elementary facts that are re-derived here (Finding 1). Pass.
- Reproducibility notes are claims: rerun line reproduced verbatim (quick
  10 checks / 0.16 s; full 12 checks / 5.49 s); the "13.9-million-node"
  figure matches the expanded-node count. Pass.
- Verifier quotations are claims: outside the reviewer's subject. Not
  applicable.
- Verdict words spelled in full: refutation-failed / refuted-as-stated,
  written in full throughout. Pass.
- Certified-bracket functions fail loudly: the scan leg does not (Finding
  2); no effect in range. Minor.
- A harness leg with no failing input is decoration: every leg has a named
  failing input, exhibited by the mutants. Pass.
- A gate that reads caches: none; `main.py` recomputes everything on each
  run. Pass.
- 2-adic conjugacy misuse (Collatz-specific): the argument runs on integer
  orbits and residue classes of integers; the only 2-adic content is that
  the length-j parity word depends on n mod 2^j, applied directly to
  integers. Pass.

## (c) Weakest steps re-derived

1. **rho_j >= 0 and the affine identity.** rho_0 = 0. If T^j(n) =
   (3^a n + rho)/2^j is even, T^{j+1}(n) = (3^a n + rho)/2^{j+1}. If odd,
   T^{j+1}(n) = (3(3^a n + rho)/2^j + 1)/2 = (3^{a+1} n + 3 rho +
   2^j)/2^{j+1}. Both updates keep rho a nonnegative integer.
2. **Strictness in Step 1.** 3^{a_i} = 2^i is impossible for i >= 1 (odd
   versus even). Hence before the first dip 3^{a_i} > 2^i and T^i(n) >=
   3^{a_i} n / 2^i > n; no descent precedes chi(n).
3. **Class-to-integer transfer.** The parity word of length j is constant on
   residue classes mod 2^j (T^i(n + m 2^j) = T^i(n) + 3^{a_i} m 2^{j-i}, even
   increment for i < j). With d = 2^j - 3^a > 0, n d > rho is monotone in
   n, and every member > 1 of class r mod 2^j is >= n_min. Every n >= 2 with
   chi(n) = j is in the first-dip class (j, n mod 2^j), which the
   enumeration lists; the level and residue are forced, so the class is
   unique.

## (d) Strongest attack

The strongest attack was to bypass the author's class machinery entirely
and test the theorem on the integer orbits themselves at every audited
point: I enumerated the first-dip words by a different primitive
(word DFS), reconstructed each class's residue by the inverse-map suffix
recursion with 3^{-1} mod 2^k, computed rho by its closed form, and then,
for all 1,166,059 classes, iterated T directly on n_min and demanded the
realized parity word, the strict ascents before level j, the strict descent
at level j, and the exact affine identity. Any error in the author's
residue assignment, rho recurrence, threshold choice, or level bookkeeping
would have produced an orbit mismatch or a count/level mismatch against the
word DP. None did: the counts, the 19 levels, the 1,166,059 total, all
per-level minima, and the unique tight point were reproduced exactly, and
5,900 additional members (including m = 2^40 + 1) descended as the
monotonicity argument predicts. I also confirmed on integers to 2^22 that
every n with chi(n) <= 30 lands in an enumerated class and never below its
n_min. The attack failed because the proof's transfer step is an exact
integer inequality that is monotone in n, and the audit at n_min is
complete and correct.

## (e) Dependencies

Read from `standing_rows.md` as of 2026-09-18:

- L20 (dk exactly regular): status proved, tier 1, no stale mark.
  Consumed only for elementary facts (affine identity, rho >= 0, descent
  inequality) via a proof-page citation; the regular-language theorem and
  DFA sizes are not used.
- L21 (fixed level obstruction): status proved, tier 1, no stale mark.
  Consumed for (ii) first dips exactly at Beatty levels (re-verified here:
  a dip needs appended parity 0 and 2^{j-1} < 3^a < 2^j, equality only at
  (a, j) = (0, 1)) and (iii) the n = 1 datum (re-verified).

Both load-bearing citations stand at tier 1 in the frozen rows. Neither
premise's statement asserts rho >= 0 or the words-to-classes bijection
(Finding 1); the proof uses nothing else beyond the statements except those
elementary facts. I could not read the live ledger at filing (outside the
read set); the grader should confirm neither row has changed or gone stale.
No undeclared ledger row is consumed by the frozen statement or proof.

## Verdict

**refutation-failed.** The frozen statement of L22 as of 2026-09-18
survives: every load-bearing step re-derives, an independent structurally
distinct audit reproduces every asserted number (1,166,059 classes over
the 19 listed levels, all margins positive, the per-level minima, n = 1
as the unique tight point), the author evidence reruns clean in both
modes, an own-code scan to 2^24 finds no counterexample, and the planted
controls show the harness has teeth. The four findings are wording and
harness hygiene, none load-bearing.

## Limitations

- L20's proof page (cited by the L22 proof for steps 0-2 and the Terras
  bijection) is outside the extraction; I re-derived the cited facts
  instead of checking the citation's fidelity.
- The card's "cluster convention pinned on L20" for class and word data was
  not available; I used the conventions as the statement and L21 state
  them (residue r mod 2^j; parity word LSB-first, bit i = parity of
  T^i(n)).
- `statement.md` is a synthesized extraction of the card's statement field
  and two body paragraphs; I did not open the card to confirm the cut.
- Dependency standing is the frozen reading as of 2026-09-18; the live
  ledger was not read.
- The whole-number scans (author's to 2^20, mine to 2^24) are corroboration
  only; the theorem's coverage of the infinite set rests on the class
  audit and the monotonicity argument, which is where the review's weight
  lies.

## Independence

- Fresh context: this session had no part in authoring L20, L21 or L22 and
  built on none of them before this assignment.
- Material read: only the extraction folder listed above, the law pages
  `wiki/verification.md` and `wiki/anatomy.md` 'Tiers', and the shared
  package files named in the read set, all in the read-only worktree of
  the repository as it stood on 2026-09-18. No card file, research
  page, `evidence/verify/` folder, review or grade was opened; no tree
  search was run.
- Frozen subject unchanged: the worktree held the repository as it stood on
  2026-09-18; the extraction's proof and evidence files are byte-identical
  to the committed files of that date; the worktree's `tools/` is the text
  of that date.
- No messages were received from or sent to any other agent or person
  during the review; no delegation; no excluded communication or search
  exposure occurred.
- Nothing under the worktree or the main checkout was created, edited or
  deleted; all reviewer output is filed in this folder.
