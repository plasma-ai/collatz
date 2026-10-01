---
name: theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/report
title: L21 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L21 at c4f6a0b77 by a fresh-context
  session (Claude Fable 5.1): thirteen attacks, four runnable exact-arithmetic
  legs (recounts of N3(k) by independent routes, the dip law with the
  realization witness, the threshold form against iterated orbits, the scope
  and consequence sentences) and ten planted controls; verdict
  refutation-failed, six findings, none a counterexample or an unproved
  load-bearing step; L20 the one consumed premise, tier 1 at c4f6a0b77.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# L21 whole-claim refutation-charge review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1.
- **Independence facts:** fresh context; not the author or a collaborator;
  received no messages during the review; delegated nothing; read only the
  frozen extraction, the shared `tools/` package, and the two law pages named
  below. Details in the Independence section.
- **Frozen subject revision:** `c4f6a0b77`
  (`c4f6a0b771395d71e2b878808c0170387a44842f`; the read-only worktree of that
  revision resolves to this commit with a clean status).
- **Extraction folder:** a frozen extraction folder in scratch, not filed,
  holding `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L20_statement.md` and `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as
  `statement.md` and the files' own front matter name them):
  - `collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md`,
    statement field with its Conventions and Scope paragraphs
    (`statement.md`).
  - `collatz/theory/models_computation/L21_fixed_level_obstruction/_proof.md`
    (`_proof.md`; front matter `name:
    theory/models_computation/L21_fixed_level_obstruction/_proof`).
  - `collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/_index.md`
    and `.../evidence/main.py` (`evidence/`).
  - `collatz/theory/models_computation/L20_dk_exactly_regular/_index.md`,
    statement field (`premises/L20_statement.md`).
  - `collatz/standing.md`, rows L20 and L21 (`standing_rows.md`).
- **Exact claim scope and convention:** the whole statement field of L21
  (clauses (i), (ii), (iii), the Scope sentences inside the field, the map tag
  `[map: shortcut T]`), the Conventions paragraph (shortcut T at step data
  (3, +1); sigma(1) undefined; LSB-first canonical base-2 classes; the Terras
  bijection between classes mod 2^k and length-k parity words; exact integer
  comparisons only; Beatty levels as `bit_length(3^a)`), and the Scope paragraph
  of the card body. The card's own Standing, Status, History and Roadmap text
  and its front-matter tier are outside the subject and were not read.
- **Read set:** the six files of the extraction folder; in the worktree,
  `wiki/verification.md` (whole page), `wiki/anatomy.md` lines 275-325 (the
  `## Tiers` section, located with `grep -n -i tier wiki/anatomy.md`),
  `tools/__init__.py`, `tools/constants.py`, `tools/core/__init__.py`,
  `tools/core/words.py`, `tools/core/orbits.py`, `tools/core/harness.py`,
  `tools/core/maps.py` (the definitions the evidence imports: `Checker`,
  `evidence_parser`, `prefix_affine`, `stopping_time`,
  `coefficient_stopping_time`, and `t_step` which they call), and directory
  listings of `tools/`, `tools/core/`, `tools/cli/`.
- **Not read:** L21's card file (`_index.md`) beyond the extracted statement,
  Conventions and Scope paragraphs; any other card; L20's proof page (cited by
  the proof); L22, L492, L493; any research page; any `evidence/verify/`
  folder; any review or grade; the live ledger `collatz/lemmas.md`; nothing
  else in the tree.
- **Reviewer code and rerun instructions:** in this folder
  (`collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/`):
  `indep_counts.py` (needs numpy; the reviewer's machine had numpy 2.5.1 on
  Python 3.13.12), `dip_law.py`, `threshold.py`, `extra_checks.py`
  (numpy), `planted_control.sh` (copies the frozen `main.py`, taken from git
  at the subject revision, into a temporary folder and mutates it there; the
  extraction is never modified; the ten mutations are filed as unified diffs
  under `mutants/`). Each Python script exits 0 on all-pass. Run each with
  `python3 <script>` from any directory; `planted_control.sh` with `sh` from
  inside a clone.
- **Author evidence rerun (verbatim from the assignment):**
  `cd <extraction>/evidence && PYTHONPATH=<repository root> python3 main.py --quick`
  exits 0 (14 checks, `ALL CHECKS PASS`, 0.137 s wall, 0.06 s user); without
  `--quick` exits 0 (17 checks, 0.131 s wall, 0.07 s user). The evidence page's
  claim "Quick about 0.07 s, full about 0.1 s" matches the user times.

## (a) Restatement

Convention: T is the Terras shortcut map on positive integers, T(n) = n/2 for
even n and (3n + 1)/2 for odd n. After j steps, n has prefix data (a_j, rho_j):
a_j odd steps among the first j, rho_j >= 0, and T^j(n) = (3^{a_j} n +
rho_j)/2^j. Residue classes s mod 2^k are identified with length-k parity words
by the Terras bijection, so a_j (j <= k) is a function of the class. A class s
mod 2^k is *never-dipped at level k* when 3^{a_j} > 2^j for every j in the
range (intended: 1 <= j <= k; see Finding 1); equivalently the coefficient
stopping time chi(n) (least j >= 1 with 3^{a_j} < 2^j) exceeds k for every
member n. S_k is the set of never-dipped classes and N3(k) = |S_k|.

(i) For every k >= 1, S_k is nonempty (the all-ones class 2^k - 1 has a_j = j
and 3^j > 2^j), hence no single level k certifies descent for all classes. The
exact counts N3(k) for k <= 40 are computed by dynamic programming; two are
quoted: N3(20) = 27,328 (fraction of 2^20, truncated to 8 digits, exactly
0.02606201) and N3(40) = 6,402,835,000 (truncated 0.00582334).

(ii) If a class survives through level j - 1 and is extended by one parity
bit, a first dip at level j can occur only with bit 0, and only when
2^{j-1} <= 3^a < 2^j for the class's ones-count a (which is the unique a in that
dyadic octave); equality 2^{j-1} = 3^a happens only at (a, j) = (0, 1). Hence
the set of levels at which first dips occur equals the Beatty set
{floor(a log2 3) + 1 : a >= 0} = {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18,
20, 21, 23, 24, 26, 27, 29, ...}.

(iii) For a class first-dipping at level j with data (a_p, rho_p) and
d_p = 2^j - 3^{a_p} > 0, the members n whose descent T^j(n) < n is certified at
level j are exactly those with n >= N_p = floor(rho_p/d_p) + 1. The number 1
realizes the obstruction: its class 1 mod 4 first dips at j = 2 with d = 1,
rho = 1, and n d = rho at n = 1 (so T^2(1) = 1, not < 1).

Scope: step data (3, +1); the survivor DP depends only on the multiplier 3,
not on the additive constant; the counts are asserted as finite counts to
k = 40 only; the classical density statement N3(k)/2^k -> 0 is context, not
asserted. The card-body Scope paragraph adds that (3, +1) and (3, -1) counts
coincide by construction, that multiplier-5 counts appear in the evidence as
contrast data, and that asymptotic cousin claims live on L492/L493.

## Attacks run

1. **Range-boundary attack on the never-dipped definition.** Evaluated the
   inequality at j = 0: 3^{a_0} = 1 > 1 = 2^0 is false, while the dip condition
   3^{a_0} < 2^0 is also false. Compared the two stated forms: computed
   #{n in [2^14, 2^15) : chi(n) > 14} by an own implementation of chi (734) and
   the strict-form count over 1 <= j <= 14 (734); they agree. Under the literal
   reading with j = 0 included the strict form is unsatisfiable (0 classes).
   Outcome: wording ambiguity, no false clause under the statement's own
   equivalent form (Finding 1).
2. **Independent recount of N3(k).** Route A: vectorized orbit enumeration of
   every n in [2^20, 2^21) under the actual map T (numpy int64, max orbit value
   6,973,568,801, overflow-safe), survival read as a_j >= t_j with
   t_j = min{a : 3^a > 2^j} precomputed by exact comparison; N3(k) for all
   k <= 20 read off one pass. Route B: backward memoized recursion g(j, a) with
   the test evaluated as `(3^a).bit_length() > j`, to k = 40. Route C: the
   partition identity 2^k = N3(k) + sum_{j<=k} FD(j) 2^{k-j} for all k <= 40.
   Outcome: N3(20) = 27,328 (A and B), N3(40) = 6,402,835,000 (B), A = B for
   every k <= 20, identity holds to 40, N3(40) ends in exactly three zeros.
   The sequence N3(1..20) = 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367,
   734, 1295, 2114, 4228, 7495, 14990, 27328; the first four were checked by
   hand.
3. **Exact truncations in the claim's own units.** 27328/2^20 = 427/16384 =
   0.02606201171875 exactly; floor(27328 * 10^8 / 2^20) = 2606201.
   6402835000/2^40 = 800354375/137438953472; floor(6402835000 * 10^8 / 2^40) =
   582334 (12-digit floor 5823344508). Outcome: both truncations correct.
4. **Terras bijection.** At k = 20 under (3, +1), the 2^20 residues produced
   2^20 distinct length-20 parity words; at k = 16 under (3, -1) likewise
   (2^16). Together with the general argument (T(n + 2^{j+1} m) = T(n) mod 2^j,
   so parity at step j depends only on n mod 2^{j+1}; the map class -> word is
   injective by induction on j). Outcome: the definitional material the proof
   takes from L20 step 0 is confirmed without opening L20.
5. **Dip law, exhaustive over states.** For every j <= 400 and every ones-count
   a whose parent state survives (3^a > 2^{j-1}, or j = 1): 3^{a+1} > 2^j holds
   (append-1 never dips); every append-0 dip has 2^{j-1} <= 3^a < 2^j; at most
   one a per level; the set of dipping levels equals {bit_length(3^a)}; the
   equation 2^{j-1} = 3^a has the single solution (0, 1); 3^a = 2^j has no
   solution for j >= 1. Re-derivation: 3^a > 2^{j-1} strictly gives
   3^{a+1} > 3 * 2^{j-1} > 2^j; 3^a odd and 2^j even for j >= 1 excludes
   equality; consecutive powers of 3 have ratio 3 > 2 so an octave holds at
   most one. Outcome: (ii)'s forward direction holds for all j.
6. **Realization direction of "exactly".** The proof supports "every such
   level is realized" only "in the computed range" (lines 83-85). Supplied the
   general witness: for a >= 0 and j = bit_length(3^a), the word
   1^a 0^{j-1-a} (well formed since j - 1 = floor(a log2 3) >= a) survives every
   level 1..j-1 (prefixes of length i <= a have a_i = i, 3^i > 2^i; prefixes of
   length a < i <= j - 1 have a_i = a and 3^a >= 2^{j-1} >= 2^i with equality
   impossible for i >= 1), and appending 0 dips at j since 3^a < 2^j. Checked
   for all a <= 3000. Also the DP tables: FD(j) > 0 exactly at the Beatty
   levels j <= 40. Outcome: the direction is true; the proof page's argument
   for it is finite (Finding 2).
7. **Beatty list.** `bit_length(3^a)` for a = 0..18 reproduces the listed
   {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29}; the
   float form floor(a log2 3) + 1 agrees with bit_length(3^a) for a <= 2000.
   Outcome: correct.
8. **Threshold trichotomy by residue enumeration.** Every residue r mod 2^14
   walked through the actual map from r + 2^14, recording (a, rho) by the
   recurrence rho -> 3 rho + 2^i, and its first dip; classes deduplicated
   (142 first-dip classes at levels <= 14; the 734 never-dipped residues plus
   sum_j FD(j) 2^{14-j} equal 2^14). For each class: d > 0; on 7 members and
   the straddle pair (N, N - 2^j when members), T^j(n) < n iff n >= N with
   T^j computed by iterating the map, not the affine identity; T^i(n) > n for
   all i < j (no earlier descent); the affine identity holds exactly. The
   only member with T^j(n) = n found is n = 1 in class (j = 2, s = 1). Algebra:
   T^j(n) - n = (rho - d n)/2^j, so T^j(n) < n iff n d > rho iff n > rho/d iff
   n >= floor(rho/d) + 1, valid for integers with d >= 1, rho >= 0 whether or
   not d divides rho. Outcome: (iii) holds; n = 1 data (word (1, 0), a = 1,
   rho = 1, d = 1, N = 2, T^2(1) = 1, orbit 1, 2, 1, 2 so sigma(1) undefined,
   chi(1) = 2) confirmed by hand and by code.
9. **Consequence sentence of (i).** "So no fixed level k certifies descent for
   all classes": for a never-dipped class, every member has
   T^j(n) = (3^{a_j} n + rho_j)/2^j > n for all 1 <= j <= k because
   rho_j >= 0 and 3^{a_j} > 2^j; confirmed on 3 members of each of the 734
   never-dipped classes mod 2^14. Outcome: the consequence is actual
   non-descent of every member through step k, stronger than the sentence
   needs.
10. **Scope sentences.** (3, +1) vs (3, -1): never-dipped counts at k = 16
    coincide (2114 = 2114) with bijective words under both maps, while the
    class sets differ (0 residues never-dipped under both). The reason is
    structural: the survival test reads only the ones-count, and the
    class-word map is bijective for any odd additive constant. The density-1
    complement is explicitly not asserted. Outcome: correct.
11. **Evidence program, static reading.** `sys.path.insert(0, <evidence
    dir>)`: the folder holds only `main.py` and `_index.md`, so nothing
    shadows `tools`. Imports: standard library plus `tools`
    (`Checker`, `coefficient_stopping_time`, `evidence_parser`,
    `prefix_affine`, `stopping_time`); no undeclared claim named. Every leg
    recomputes from scratch; no cached output is read. The DP starts at j = 1
    with `tables[0] = {0: 1}` (empty word survives), matching the intended
    1 <= j <= k range. The DFS refines each class by the parity of
    (3^a r + rho)/2^j over r in {residue, residue + 2^j}, which is exactly the
    Terras step. The threshold leg computes T^j via `prefix_affine` on the
    actual orbit. Legs with no failing input: "all-ones witness: 3^j > 2^j"
    and "dipping a unique per level" are arithmetic facts, not tests of the
    computation (Finding 4).
12. **Planted controls on the author harness** (mutated copies, filed as
    unified diffs under `mutants/`, run against the frozen `tools/`): m1
    anchor 27328 -> 27329: caught (2 FAIL). m2 truncation digits 582334 ->
    582335: caught.
    m3 survival `>` -> `>=`: uncaught, and mathematically a no-op for j >= 1
    (no equality 3^a = 2^j). m4 survival at level j + 1: caught (9 FAIL).
    m5 threshold `rho // d + 1` -> `rho // d`: caught by the straddle leg.
    m6 threshold `rho // d + 2`: **uncaught** (exit 0) across all 791 classes
    to j = 16; explanation in Finding 3. m7 DFS rho recurrence 2^j -> 2^{j+1}:
    caught by a crash (divisibility assertion; exit 1, no FAIL line).
    m8 Beatty set shifted in the check: caught. m9 DFS survival at the parent
    level: caught by the census leg. m10 append-1 always survives: uncaught,
    and a no-op since append-1 never dips for multiplier 3 (or 5). Outcome:
    the anchors, dip-law, census and straddle legs fail on genuine
    transcription errors; the two non-trivial uncaught mutations are
    mathematical no-ops or below the straddle leg's resolution.
13. **Dependency reading.** From `standing_rows.md` at c4f6a0b77: L20 proved,
    tier 1, no stale mark; L21 proved, tier 0. Classified each mention (see
    (e)).

## Findings

1. **Range boundary of the never-dipped definition (severity: minor,
   wording; not load-bearing).** The statement defines never-dipped as
   "3^{a_j} > 2^j for every j <= k", and `_proof.md` line 31 repeats it. Read
   literally with j = 0 included, the test fails for every class (1 > 1 is
   false), S_k is empty, clause (i) is false, and the statement's own gloss
   "(equivalently chi(n) > k for every member n)" is false, since chi is the
   least j >= 1 with 3^{a_j} < 2^j and never inspects j = 0. Under the reading
   1 <= j <= k the two forms are equivalent (for j >= 1, 3^{a_j} >= 2^j iff
   3^{a_j} > 2^j because 3^a = 2^j has no solution), and every clause holds.
   The statement's equivalence gloss, the proof's Step 1 ("3^j > 2^j for all
   j >= 1"), and the evidence's DP (starting at j = 1) all fix the second
   reading, so I classify this as an ambiguity the statement itself resolves,
   not a false statement. Recommended edit: "for every 1 <= j <= k" in the
   statement field and at `_proof.md` line 31. Verified: attack 1.
2. **Realization direction of "exactly" argued only in the computed range
   (severity: minor proof gap; load-bearing for the set equality in (ii),
   closed here).** Statement (ii) says first dips occur "exactly at the Beatty
   levels", a set equality. The proof establishes that every first-dip level
   is a Beatty level for all j, but for the converse (every Beatty level is a
   first-dip level) it says only "the survivor count f_{j-1}(a) at that a is
   positive in the computed range" (lines 83-85). That is finite verification
   standing in for an infinite family. The converse is true with a two-line
   witness: the word 1^a 0^{floor(a log2 3) - a} survives through level
   j - 1 = floor(a log2 3) and dips on appending 0 at j = bit_length(3^a)
   (attack 6, checked for a <= 3000). The statement is not affected; the proof
   page should carry the witness. Recommended edit: replace the parenthesis
   at lines 84-85 with the witness argument.
3. **Straddle leg resolution (severity: informational; not load-bearing).**
   `check_thresholds` verifies that the first class member >= N_p descends and
   the previous member does not. This fixes the threshold only to within the
   class spacing 2^j: mutation m6 (N_p + 1) passes all 791 classes to j = 16
   because N_p is never itself a class member in that range (0 of 791), and
   the minimum gap from N_p to the first member >= N_p is 1, so a +1 shift is
   invisible while a +2 shift would be caught on at least one class. The leg
   does verify the operative content of (iii), which members descend; the
   exact number floor(rho_p/d_p) + 1 rests on the algebra re-derived in attack
   8, which needs no computation. No change required; a sharper leg would
   check n d_p > rho_p against T^j(n) < n at n = N_p - 1 and n = N_p as
   integers, not as class members.
4. **Decorative harness legs (severity: informational; not load-bearing).**
   The legs "all-ones witness: 3^j > 2^j for every j <= kmax" and "the
   dipping ones-count a is unique per level" evaluate arithmetic identities
   that no state of the DP code can falsify; they restate Step 1 and Step 2
   facts rather than test the computation. The nonemptiness leg
   (N3(k) >= 1 from the DP) is the one that would fail on a broken DP. The
   claim is unaffected.
5. **Mention classification (no defect).** L20 (Conventions paragraph; proof
   citations to L20's proof page step 0 and steps 1-2): the class-word
   correspondence is definitional and classical (Terras), re-verified here
   (attack 4); the threshold form n d_p > rho_p is a one-line consequence of
   the affine identity, re-derived (attack 8). Neither use exceeds what is
   elementary, and L20 stands at tier 1 in any case. L492, L493 (Scope
   paragraph): homes of the asymptotic cousin claims and a research door,
   named as context; nothing is consumed. L22 (`_proof.md` line 104): the
   audit that n = 1 is the unique tight point at levels <= 30, named as
   context in a parenthesis; the statement asserts realization at n = 1, not
   uniqueness, so nothing is consumed. My own enumeration to j <= 14 found
   n = 1 as the only tight member among the tested ones, consistent but not
   needed.
6. **Evidence index placeholder (severity: cosmetic; not load-bearing).**
   `evidence/_index.md` line 21 reads "main.py: ..." with no description.

No finding refutes any clause of the statement.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** The density-1 complement
  is explicitly cited as context and not asserted; every quantifier in
  (i)-(iii) is exact.
- Induction presupposing termination: **inapplicable.** No termination
  argument; the only inductions are on word length (finite) and on j.
- Probabilistic or averaging heuristics as proofs: **not present.**
- Circular use of a statement equivalent to the claim: **not present.**
- Exceptional sets dropped from density arguments: **inapplicable.** No
  density argument is made.
- Finite verification cited as more than base-case coverage: **one instance,
  Finding 2** (realization direction of "exactly" argued from the computed
  range only); closed by the general witness. The counts to k = 40 are
  asserted as counts only: pass.
- Convergence of a relaxed or averaged system: **inapplicable.**

Named patterns:

- Model-class transport instead of entailment: **inapplicable.**
- Uniformity over an infinite family from finitely many instances: **Finding
  2** is the only candidate; no constants are claimed uniform in k.
- Extremal claims audited in the claim's own units: **pass.** Truncated
  fractions recomputed as exact integer floors (attack 3); "n d = rho exactly
  at n = 1" checked as the integer equality 1 * 1 = 1 and T^2(1) = 1.
- Consequence sentences are claim surfaces: **pass.** "So no fixed level k
  certifies descent for all classes" audited separately (attack 9); "Hence
  first dips occur exactly at the Beatty levels" audited in both directions
  (attacks 5, 6; Finding 2).
- Carry hypotheses actually used: **pass.** The threshold form uses
  rho_p >= 0 (stated in the proof preamble) and d_p > 0 (derived from the
  dip); both are stated.
- A composition inherits its unproved premises: **pass.** The only cited
  material is definitional or re-derived, and its source L20 is tier 1.
- Reproducibility notes are claims: **pass.** The rerun line executed
  verbatim exits 0 in both modes; check counts 14 and 17; timings consistent
  with the evidence page's figures.
- Verifier quotations are claims: **outside the reviewer's subject** (card
  standing text excluded); nothing in the extraction quotes a verifier.
- Verdict words spelled in full: **pass**; this report writes
  refutation-failed in full.
- Certified-bracket functions fail loudly: **pass with a note.**
  `stopping_time` and `coefficient_stopping_time` return `None` at the cap
  rather than raising; the evidence uses them only for n = 1 with cap 100,
  where chi(1) = 2 is found inside the cap and `sigma(1) is None` is the
  expected "undefined". That leg leans on the cap for "undefined"; the
  mathematical fact is the period-2 orbit 1, 2, 1, 2, which I verified by
  hand, so the cap artifact is not load-bearing.
- A harness leg with no failing input is decoration: **Findings 3 and 4.**
  Two legs are arithmetic identities; the straddle leg has failing inputs
  (m5) but 2^j resolution (m6). The anchor, dip-law, census and mutation legs
  all fail on planted errors.
- A gate that reads caches: **pass.** `main.py` recomputes every quantity;
  no file is read.

Collatz-specific:

- 2-adic conjugacy misuse: **pass.** Every object is an integer residue class
  or an integer orbit; parity words enter only through the finite-prefix
  Terras correspondence, which was verified on the integers (attack 4).

Neighboring disciplines: no statistical inference is made; every computational
check's coverage is stated with its range in this report.

## (c) Weakest steps, re-derived

1. **Dip law, b = 1 case and equality case (Step 2).** Let the class survive
   through j - 1 with a ones. For j >= 2 that means 3^a > 2^{j-1} strictly, so
   3^{a+1} > 3 * 2^{j-1} > 2^j: appending 1 cannot dip. For j = 1, a = 0 and
   3^1 = 3 > 2. Appending 0 dips iff 3^a < 2^j; combined with survival,
   2^{j-1} <= 3^a < 2^j, where the lower bound is strict for j >= 2 and is the
   equality 1 = 1 for (a, j) = (0, 1). No other equality: 3^a is odd, 2^{j-1}
   is even for j >= 2. One a per octave: 3^{a+1}/3^a = 3 > 2.
2. **Threshold form (Step 3).** T^j(n) = (3^{a_p} n + rho_p)/2^j, so
   T^j(n) - n = (rho_p - d_p n)/2^j with d_p = 2^j - 3^{a_p} > 0 at a dip.
   Hence T^j(n) < n iff d_p n > rho_p iff n > rho_p/d_p iff
   n >= floor(rho_p/d_p) + 1 (n integer). For n = 1 in class 1 mod 4:
   a = 1, rho = 1, d = 1, and d n = rho gives T^2(1) = 1. Members of a class
   first-dipping at j have T^i(n) > n for i < j since 3^{a_i} > 2^i and
   rho_i >= 0.
3. **Realization of every Beatty level (Step 2, end).** For a >= 0 put
   j = bit_length(3^a), so 2^{j-1} <= 3^a < 2^j and j - 1 >= a. The word
   1^a 0^{j-1-a} has prefix ones-counts a_i = min(i, a). For i <= a,
   3^i > 2^i. For a < i <= j - 1, 3^a >= 2^{j-1} >= 2^i, strict because
   3^a = 2^i is impossible for i >= 1. Appending 0 at level j gives
   3^a < 2^j, a first dip. So every Beatty level is realized, for all a.

## (d) Strongest attack

The strongest attempt to refute the statement was the independent recount of
the exact anchors by structurally different routes (attack 2): an
orbit-iteration enumeration under the actual map (no parity-word DP at all)
for every k <= 20, a backward memoized recursion using the `bit_length`
primitive for k = 40, and the partition identity to k = 40 that a miscounted
table would break. A wrong DP boundary (level j vs j - 1, strict vs non-strict
at level 0), a wrong power comparison, or an overflow would have produced a
different N3(40) or broken the identity. All routes agree on 27,328 and
6,402,835,000 and on both truncations. The threshold attack (attack 8) tried
to find a class member on the wrong side of N_p with the orbit computed by
iterating the map; none exists among 142 classes times 7 members plus the
straddle pairs, and the algebra shows none can. The range-boundary attack
(attack 1) found the one genuine imprecision in the statement (Finding 1) but
no false clause under the reading the statement's own equivalence gloss
fixes.

## (e) Dependencies

- `depends_on: ['L20']`. Standing row at c4f6a0b77 (`standing_rows.md`):
  `L20 | dk exactly regular | models_computation | proved | 1 |` (tier 1, no
  stale mark). Satisfies (e) as a consumed premise.
- Use versus statement: the proof cites L20's proof page (step 0: parity
  word of a class well defined and the Terras bijection; steps 1-2: the
  threshold form n d_p > rho_p). L20's statement field supplies the LSB-first
  class convention and the per-class collapse "n in D_k iff n's class has a dip
  level and n >= N_c", which is the threshold form in substance. Both cited
  facts are classical and were re-derived and re-verified here (attacks 4
  and 8), so I classify the citation as definitional-plus-elementary rather
  than a consumed result; under either classification (e) is met.
- L22, L492, L493: mentioned as context only (Finding 5); not (e) citations.
- Live-ledger standing at verdict filing: not readable within the
  commissioned read set (limitation 1). The reading used is the frozen
  standing at c4f6a0b77.

## Verdict

**refutation-failed.** No clause of L21's statement field, Conventions
paragraph or Scope paragraph is false under the reading the statement itself
fixes. The two substantive findings are a wording ambiguity at the level-0
boundary of the never-dipped definition (Finding 1) and a proof-page gap in
which one direction of "exactly" is argued only in the computed range
(Finding 2); the latter is closed here by an explicit witness valid for all
a >= 0. Both call for edits, neither for demotion of the statement.

## Limitations

1. Dependency standing was read from the frozen `standing_rows.md` at
   c4f6a0b77; the live ledger at filing time was not consulted, as the read
   set excludes it.
2. L20's proof page, cited by `_proof.md` for step 0 and steps 1-2, was not
   opened; the cited facts were re-derived and re-verified independently
   instead.
3. L22, L492 and L493 were not opened; their classification as context rests
   on the mention sites in the extraction alone.
4. Computational ranges: orbit enumeration to k = 20 (Route A); backward
   recursion and identity to k = 40; residue-enumeration thresholds to
   j = 14 (142 classes, 7 members each plus straddle pairs); dip-law state
   check to j = 400; realization witness to a = 3000; (3, -1) coincidence at
   k = 16; consequence sentence at k = 14. The general arguments in (c)
   cover all j and a; the finite runs are confirmation, not the proof.
5. The claim card's front-matter tier, Standing, Status, History and Roadmap
   text were not read (outside the subject); this report says nothing about
   them.
6. Timing figures were measured on one machine (Python 3.13.12, macOS) and
   are reported for the reproducibility check only.
7. The reviewer's Route A and the (3, -1) check use numpy; a reader without
   numpy can still run `dip_law.py` and `threshold.py`, and Route B in
   `indep_counts.py` is pure Python if the numpy import and Route A are
   removed.

## Independence

- Fresh-context session, Claude Fable 5.1; not the author of L21 or L20 and
  not a collaborator on either; no prior context built on L21.
- Material allowed and actually read: the six files of the extraction
  folder; `wiki/verification.md` in full; `wiki/anatomy.md` `## Tiers`
  section (lines 275-325); `tools/__init__.py`, `tools/constants.py`,
  `tools/core/__init__.py`, `tools/core/words.py`, `tools/core/orbits.py`,
  `tools/core/harness.py`, `tools/core/maps.py`; directory listings of
  `tools/`, `tools/core/`, `tools/cli/`. The only searches run were
  `grep -n -i tier wiki/anatomy.md` (to locate the Tiers heading) and a
  `grep -rn "def ..."` over `tools/` (to locate the imported definitions),
  both confined to the permitted law page and package. No card, research
  page, `evidence/verify/` folder, review, grade, or ledger was opened, and
  no tree-wide search was made.
- Frozen subject unchanged: the worktree resolves `HEAD` to
  `c4f6a0b771395d71e2b878808c0170387a44842f` with a clean `git status`; the
  extraction folder was read only and never written; the author's `main.py`
  was mutated only in the reviewer's scratch copies, filed as unified diffs
  under `mutants/`.
- No messages were received during the review; nothing was delegated; no
  excluded communication or search exposure occurred.
- Reviewer code retained in this folder,
  `collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/`.
