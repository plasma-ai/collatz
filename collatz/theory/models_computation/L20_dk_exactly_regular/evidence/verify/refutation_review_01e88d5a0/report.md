---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/report
title: "L20 (D_k exactly regular): refutation-charge whole-claim review"
desc: |
  Refutation-charge whole-claim review of L20 at 01e88d5a0 by a
  fresh-context session (Claude Fable 5.1): ten attacks, runnable
  exact-arithmetic legs (own thresholds and census, the collapse against
  the orbit oracle, a value-tracking DFA, four minimization routes, a
  product walk proving language equivalence with the author's machine) and
  seven planted controls; verdict refutation-failed, eight findings none a
  counterexample or an unproved load-bearing step, part (e) vacuous.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L20 (D_k exactly regular): refutation-charge whole-claim review

***

Verdict: **refutation-failed**.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1.
- Charge: refutation-charge whole-claim review of the statement field of L20
  and its proof, with the author evidence rerun and independently rebuilt.
- Frozen subject revision: `01e88d5a0` (full object
  `01e88d5a0095d98557da460abc3b43cf79eda510`; the commit resolves in the
  read-only worktree, whose HEAD is that commit with a clean tree).
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `evidence/util/dk_dfa.py`, `standing_rows.md`,
  `PREPARER_NOTE.md`.
- Repository-relative paths the extraction was taken from, as the files name
  them (`_proof.md` and `evidence/_index.md` front matter, `standing_rows.md`
  link):
  - `collatz/theory/models_computation/L20_dk_exactly_regular/_index.md`
    (statement field, Conventions paragraph, Scope paragraph only; the card
    itself was not opened);
  - `collatz/theory/models_computation/L20_dk_exactly_regular/_proof.md`;
  - `collatz/theory/models_computation/L20_dk_exactly_regular/evidence/_index.md`
    (one paragraph linking an `evidence/verify/` folder omitted by the
    preparer);
  - `collatz/theory/models_computation/L20_dk_exactly_regular/evidence/main.py`;
  - `collatz/theory/models_computation/L20_dk_exactly_regular/evidence/util/dk_dfa.py`;
  - required input: `tools/` at `01e88d5a0` (read from the worktree;
    `git diff --quiet 01e88d5a0 HEAD -- tools/` is empty).
- Frozen-subject check: `git show 01e88d5a0:<path> | cmp` finds `_proof.md`,
  `evidence/main.py` and `evidence/util/dk_dfa.py` byte-identical to the
  extraction. `evidence/_index.md` was not diffed (its omitted paragraph is
  excluded material); the preparer's note that every other byte is identical
  is taken as stated. The card `_index.md` exists at the commit and was not
  opened.
- Claim scope and convention: shortcut map T on Z_{>=1}, step data (3, +1)
  only; sigma(n) the least j >= 1 with T^j(n) < n, sigma(1) undefined;
  D_k = {n >= 1 : sigma(n) <= k}; LSB-first canonical base-2 words (last
  letter 1); complete DFA over {0, 1}; minimal state counts count the
  minimal complete DFA including its dead state; non-canonical words are
  rejected by the acceptance condition. Nothing about cousin step data or
  odd k.
- Read set: the extraction folder above; `wiki/verification.md` (whole) and
  `wiki/anatomy.md` section "Tiers" in the read-only worktree of that
  revision; in `tools/`:
  `__init__.py`, `core/maps.py` (`t_step`), `core/orbits.py`
  (`stopping_time`), `core/words.py` (whole), `core/harness.py` (whole), and
  the third-party import lines of `cli/*.py`.
- Not read: the L20 card body, any other claim card, research pages, any
  `evidence/verify/` folder, any review or grade, the ledger, and the omitted
  `_index.md` paragraph. No tree search was performed.
- Independent code and outputs, retained in this folder
  (`collatz/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/`):
  `l20_independent.py` (legs A–E, `independent.log`, exit 0, 30 s),
  `extras.py` (`extras.log`), `author_quick.log`, `author_full.log`,
  `planted/<name>.patch` (the seven planted controls as unified diffs against
  the frozen author harness, each with its `<name>.quick.log`).
- Rerun instructions, from the repository root, with `E` the evidence folder
  `collatz/theory/models_computation/L20_dk_exactly_regular/evidence` and `W`
  this folder. Author evidence, the assignment's line with repository-relative
  paths:
  `cd $E && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py`
  (add `--quick` for the fast pass). Reviewer legs:
  `PYTHONDONTWRITEBYTECODE=1 python3 $W/l20_independent.py $E .`
  (leg E alone imports the author's `util.dk_dfa`, to prove language
  equivalence with the reviewer's machine). Interpreter: system
  `python3` 3.13.12 with `typer` importable; the repository `.venv` was not
  used.

## Independence

- Fresh context: this session was given only the assignment text, the
  extraction, the two law pages and `tools/`. It did not build on, help
  construct, or previously review L20.
- Material read is exactly the read set above. No card standing, status,
  history or roadmap text, no research page, no review, grade or
  `evidence/verify/` content was read. The two `git show` calls fetched only
  the three extraction files already in hand, for byte comparison.
- No messages were received from any agent or person during the review, no
  delegation was used, and no interactive commands were run. Nothing under
  the worktree or the main checkout was created, edited or deleted.
- Frozen subject unchanged: the commit resolves and the paths compared are
  byte-identical (see the subject block).
- Exposure: none beyond the preparer's note, which describes the extraction's
  construction and carries no mathematical content.

## (a) Restatement

Let T(n) = n/2 for even n and (3n + 1)/2 for odd n on the positive integers.
Let sigma(n) be the least j >= 1 with T^j(n) < n; sigma(1) is undefined since
no positive integer is below 1. For a fixed k >= 1, D_k is the set of n >= 1
with sigma(n) <= k. Encode n >= 1 as the binary word b_0 b_1 ... b_{L-1}, low
bit first, with b_{L-1} = 1.

1. For every k >= 1, the set L_k of such encodings of the members of D_k is a
   regular language, and equals it exactly (no finite set added or removed),
   with a complete DFA computable from k.
2. For every k >= 1 and every residue class c mod 2^k (members
   n = c + m 2^k, m >= 0): n in D_k iff the class has a dip level (a
   j <= k with 2^j > 3^{a_j}, a_j the number of odd steps among the first j
   parities shared by the class) and n >= N_c, where N_c is the least
   descending member over the class's dip levels; the least admissible high
   part is M_c = max(0, ceil((N_c - c)/2^k)).
3. For every even k in {2, 4, ..., 18} and every class with a dip level,
   M_c is 0 or 1.
4. For even k = 2, 4, ..., 18 the number of states of the minimal complete
   DFA of L_k over {0, 1}, counting the dead state, is exactly 5, 7, 10, 25,
   38, 75, 118, 352, 645.
5. Scope: step data (3, +1) only; nothing asserted for cousin data or for
   minimal sizes at odd k.

## Attacks run

1. **Re-derivation of every proof step** (Steps 0–3 and the construction),
   done by hand before running any code; see (c). Outcome: every load-bearing
   step holds; two wording slips found (F1, F2), neither load-bearing.
2. **Hand Myhill–Nerode at k = 2.** D_2 = {even n} u {n = 1 mod 4, n >= 5}.
   Residuals of L_2: L_2 itself, B = {u nonempty ending in 1} (after "0"),
   0B (after "1"), A = {empty} u B (after "01"), and the empty residual
   (after "11"). Five, pairwise distinct (witnesses: "1001" in L_2 not in 0B;
   "1" in B not in L_2; the empty word in A only). Outcome: matches 5.
3. **Author evidence rerun verbatim.** `--quick`: 22/22 checks, exit 0,
   0.2 s. Full: 44/44 checks, exit 0, 8.4 s (docstring says ~13 s;
   machine-dependent). No `__pycache__` was written into the extraction.
4. **Independent threshold census (leg A).** Own orbit code, own class words
   (Terras checked directly: representatives c + 2^k and c + 3·2^k share the
   word for every class, every even k <= 18), own affine recursion and
   N_c/M_c. For every class the formula M_c equals the least m >= 0 with
   c + m 2^k >= 1 in D_k by direct orbit scan, and no-dip classes have no
   member with m <= 12. Census: the set of M_c over dip classes is exactly
   {0, 1} at every even k <= 18. Outcome: claim 3 holds. Data: the M_c = 1
   classes are exactly c = 0 (N_0 = 1) and c = 1 (N_1 = 2) at every even k
   (F6).
5. **"EXACTLY" (leg B).** Formula membership versus the direct orbit oracle:
   exhaustive n <= 2^20 for every even k <= 18; every class at high parts
   m in {0, 1, 2, 3, 4, 5, 7, 8, 15, 16, 31, 32, 63, 64, 127, 255, 256, 1000,
   1023, 1024, 4095, 65535, 65536, 65537}; 20000 fixed-seed LCG pseudo-random
   n < 2^64 per k. Affine identity and threshold form re-derived for
   n <= 2^13, j <= 13, including the d < 0 branch never descending. sigma(1)
   undefined to 10^4 steps and 1 in no D_k for k <= 200. Outcome: no
   counterexample; the equivalence is exact at the boundaries n = 0
   (excluded by N_0 = 1) and n = 1 (excluded by N_1 = 2).
6. **Independent DFA (leg C).** A structurally different machine: depth-k
   trie, then a value-tracking tail (saturated high part, saturated
   position, last letter) instead of the author's relation comparator.
   Validated against the oracle on the ranges of attack 5, and shown to
   reject the empty word and every non-canonical word (n <= 2^12 with 1–3
   trailing zeros). Outcome: agrees everywhere.
7. **Exact minimal counts by independent minimization (leg D).** On the
   reviewer's DFA: Hopcroft's algorithm; the reviewer's own Moore refinement;
   Brzozowski's double reversal for k <= 10. Plus a **direct Myhill–Nerode
   residual census that builds no automaton**: each residual is written as a
   subset of Z_{>=0} under u -> val(u), canonicalized as an
   eventually-periodic union of rays with minimal power-of-two period, and
   the distinct residuals are counted (trie words and all tail words by
   parameter). Outcome: all routes give 5, 7, 10, 25, 38, 75, 118, 352, 645.
   Decomposition: distinct trie residuals + 3 tail residuals (accepting
   canonical continuation, non-accepting canonical continuation, dead) minus
   3 overlaps for k >= 4 (minus 1 at k = 2).
8. **Language equivalence with the author's machine (leg E).** Breadth-first
   product walk over reachable state pairs of the reviewer's DFA and the
   author's `build_dfa(k)`: acceptance agrees on every reachable pair, which
   proves the two machines recognize the same language for all words, at
   every even k <= 18. Cross-minimization: author `moore_minimize` on the
   reviewer's DFA and reviewer Hopcroft on the author's DFA both give the
   claimed counts. The proof table's "constructed" column (14, 26, 74, 266,
   1034, 4106, 16394, 65546, 262154) reproduces exactly.
9. **Planted controls on the author harness** (filed as diffs in `planted/`,
   extraction untouched; each run with `--quick`): wrong table entry at
   k = 8 (caught by the count check); floor instead of ceil in M_c (caught
   only by the census check); oracle `<=` instead of `<` (caught by the
   sigma(1) check); N_p off by one (caught only by the census check);
   comparator saturation bit 1 instead of 0 (caught by every DFA-vs-oracle
   leg and the counts); trie acceptance without canonicity and tail
   acceptance without canonicity (each caught only by the count table, at
   k = 4, 6, 8 — at k = 2 both mutations leave the count at 5). All seven
   exit 1. Outcome: every harness leg has an exhibited failing input; two
   coverage notes recorded (F5).
10. **Aside (not claimed, data only):** at odd k = 3..17 the census is also
    {0, 1} and minimal sizes are 5, 10, 15, 25, 38, 118, 237, 352; at k = 1
    the only M_c value is 1 (class 1 is dead), so "exactly two distinct
    values" is a fact of the claimed even range, not universal.

## (b) Checklist verdicts

- "almost all" upgraded to "all": **not present.** Step 1 is an exact
  equivalence; no density or exceptional-set argument occurs; attacks 5, 6,
  8 found no exception.
- induction presupposing termination: **inapplicable.** Nothing assumes
  orbits terminate; sigma may be undefined and D_k is defined by finitely
  many steps.
- probabilistic or averaging heuristics as proofs: **inapplicable.**
- circular use of an equivalent statement: **not present.**
- exceptional sets dropped: **not present.** n = 1 (and the non-member 0 of
  class 0) are excluded by the thresholds, not discarded.
- finite verification cited as more than base-case coverage: **not present.**
  The finite table and census are asserted only for even k <= 18; the
  regularity theorem carries a proof for every k.
- convergence of a relaxed or averaged system: **inapplicable.**
- Model-class transport: **inapplicable.**
- Uniformity over an infinite family from finitely many instances: **not
  present.** Family parameter ranges are explicit and finite where finite.
- Extremal claims in the claim's own units: **checked and passed.** The
  minimal counts were recomputed as Nerode-class counts of the
  canonical-encoding language over {0, 1}, dead state included, by four
  routes (attack 7) and by hand at k = 2.
- Consequence sentences as claim surfaces: **checked.** The "Moreover"
  collapse sentence, the census sentence and the count sentence were each
  attacked separately (attacks 4, 5, 7); all hold.
- Carry hypotheses actually used: **inapplicable** (no inventory or
  boundedness hypothesis).
- A composition inherits its unproved premises: **inapplicable.** No claim is
  consumed as a premise (see (e)).
- Reproducibility notes are claims: **checked and passed.** The rerun line
  ran verbatim: 22/22 and 44/44, exit 0. The proof table's constructed,
  minimal, distinct-M_c and max-M_c columns reproduce. Runtime "~13 s"
  measured 8.4 s here (machine-dependent, not a mismatch of substance).
- Verifier quotations are claims: **outside the reviewer's subject** (card
  standing text excluded); for the grader.
- Verdict words spelled in full: **complied with**; verdict is
  refutation-failed.
- Certified-bracket functions fail loudly: **noted, not load-bearing (F7).**
  The check `stopping_time(1, max_steps=1000) is None` reads a cap return as
  "undefined"; the fact itself is trivial (no positive integer is below 1)
  and the same leg has a failing input (planted oracle control).
- A harness leg with no failing input is decoration: **checked and passed.**
  Every leg failed on at least one planted or author-supplied mutation
  (attack 9 and the author's two mutation probes).
- A gate that reads caches: **not present.** `main.py` recomputes
  everything on each run and writes no cache.
- 2-adic conjugacy misuse (Collatz-specific): **not present.** All objects
  are integer orbits with exact integer arithmetic; the Terras bijection is
  used only for finite prefixes and was tested directly.

## (c) Weakest steps, re-derived

1. **Terras bijection (Step 0).** Induction on j: the first j parities are a
   function of n mod 2^j, and on a fixed class mod 2^j with prefix p,
   T^j(n) = (3^a n + rho)/2^j moves by 3^a (odd) when n moves by 2^j, so the
   two refinements mod 2^{j+1} have opposite j-th parity. Hence classes mod
   2^{j+1} inject into words of length j + 1, and by counting the map is a
   bijection. The proof's sentence misplaces the splitting parity (it says
   v_0) and calls 3^a 2^j odd; the argument is nevertheless correct as
   re-derived, and attack 4 tested it directly.
2. **Per-class collapse (Step 3).** For n = c (mod 2^k) every prefix of
   length j <= k is a prefix of c's word, so n in D_k iff n >= N_{p_j} for
   some dip level j iff n >= min_j N_{p_j} = N_c. Then
   n = c + m 2^k >= N_c iff m >= ceil((N_c - c)/2^k), and m >= 0, giving
   M_c. Verified against a direct scan for every class at every even
   k <= 18 (attack 4).
3. **Counts depend on the machine recognizing L_k for all words, not just
   tested ones.** The author's construction is argued in prose and tested on
   finite inputs; the minimal count is then a property of whatever language
   the machine recognizes. I closed this gap two ways: the residual census
   (attack 7) computes the Nerode classes of L_k from the proven collapse
   without any machine, and the product walk (attack 8) proves the author's
   machine recognizes exactly the same language as my machine for all words.

## (d) Strongest attack

The strongest attack aimed at the exact minimal counts, the part of the
statement most exposed to an implementation-shaped convention: rebuild the
language L_k from the statement alone and count its Nerode classes by routes
sharing neither construction nor minimization primitive with the author's.
The value-tracking DFA plus Hopcroft, Brzozowski's double reversal, and the
automaton-free residual census all return 5, 7, 10, 25, 38, 75, 118, 352, 645,
and the product walk proves the author's machine has the same language. A
second line tried to break "EXACTLY" at the two degenerate classes c = 0 and
c = 1, whose m = 0 members (0 and 1) are the only points where a threshold
could add or drop a non-member; the thresholds N_0 = 1 and N_1 = 2 exclude
exactly those, and no class c >= 2 with a dip level has M_c >= 1 at any even
k <= 18 (F6), so no straddling failure exists. Both attacks failed.

## (e) Dependencies

- `depends_on` is empty in `statement.md`. From the frozen bytes, no claim is
  consumed as a premise: the proof uses only standard facts (closure of
  regular languages under intersection, finite union and complement;
  2^j != 3^a for j >= 1 by unique factorization; uniqueness of the minimal
  complete DFA).
- **L22**: mentioned once, in the proof's closing paragraph, as a comparison
  ("in line with the margins on L22") inside text labelled "Two observed
  facts recorded as data, not claims", and in the Conventions paragraph as a
  cluster page sharing the encoding convention. Classification: data remark
  and cross-reference; not a premise; not an (e) citation.
- **L129**: mentioned in the Scope paragraph as a separate claim for general
  step data, "held outside this cluster", which extensions must lean on
  instead of this page. Classification: scoping pointer to a separate
  claim; not consumed; not an (e) citation.
- **L21, L69**: Conventions cross-references only; not consumed.
- Dependency standing read (`standing_rows.md` at `01e88d5a0`): the only row
  supplied is L20 itself — `models_computation | proved | 0 |` (no stale
  mark). No premise rows exist to read. The live ledger at verdict filing
  was outside the read set; with no consumed premises, (e) is vacuously
  satisfied under both the frozen and any live reading.

## Findings

1. **F1 — minor, not load-bearing.** `_proof.md` Step 0, Terras bijection:
   "v_0 = n mod 2 splits each class mod 2^j into its two refinements" should
   read v_j (the parity of T^j(n)); and "the numerator 3^a n + rho moves by
   the odd number 3^a 2^j" — 3^a 2^j is even for j >= 1; it is the quotient
   T^j(n) that moves by the odd 3^a. The conclusion is correct.
2. **F2 — minor, not load-bearing.** The Scope paragraph locates the
   threshold trichotomy in "the proof's step 2"; it is Step 1 of `_proof.md`
   (Step 2 is the union).
3. **F3 — minor, not load-bearing.** The statement says "for every even
   k <= 18 and every class c, M_c is 0 or 1", but M_c (via N_c) is defined
   only for classes with a dip level; dead classes such as c = 2^k - 1 have
   no M_c. The forced reading is "every class with a dip level". The terms
   "dip level" and N_c are used in the statement field but defined only in
   the proof.
4. **F4 — minor, not load-bearing.** The class description
   {n : n = c + m 2^k, m >= 0} includes n = 0 for c = 0, outside the stated
   domain Z_{>=1}; the formula (M_0 = 1) excludes it correctly.
5. **F5 — informational (harness coverage), not load-bearing.** (i) The
   DFA-vs-oracle legs feed only canonical words, so the "non-canonical words
   rejected" convention is checked only indirectly through the count table;
   planted canonicity mutations were caught by the table at k = 4, 6, 8 but
   not at k = 2. (ii) The only M_c = 1 classes are c = 0 and c = 1, whose
   m = 0 members never reach the comparator on canonical input, so an error
   in those two thresholds is caught only by the census check, not by the
   threshold-straddling sweep. For the frozen bytes both properties hold
   (attacks 6, 8).
6. **F6 — informational (data, not claimed).** At every even k <= 18 the
   M_c = 1 classes are exactly c = 0 (N_0 = 1) and c = 1 (N_1 = 2); every
   class c >= 2 with a dip level has c itself in D_k. This is sharper than
   "M_c in {0, 1}" and would be a new claim if asserted.
7. **F7 — informational, not load-bearing.** The check
   `stopping_time(1, max_steps=1000) is None` treats a cap return as
   "undefined"; the fact is trivial (T maps positive integers to positive
   integers), so nothing rests on the cap.
8. **F8 — informational.** Full-mode runtime measured 8.4 s against the
   docstring's "~13 s"; quick 0.2 s as stated. Check counts 22 and 44 as
   the transcript prints them.

No finding is load-bearing. No counterexample, unproved load-bearing step,
or checklist failure was found.

## Verdict

**refutation-failed.** The frozen statement of L20 at `01e88d5a0` survived
the commissioned attacks under the full contract: the exact regularity
theorem and per-class collapse re-derive cleanly and match direct orbit
computation everywhere tested; the M_c in {0, 1} census and the nine exact
minimal complete-DFA counts were rebuilt by structurally independent routes
and agree; the author machine is proved language-equivalent to the
reviewer's; the harness has a failing input for every leg.

## Limitations

- The live claim ledger and `collatz/standing.md` at verdict filing were
  outside the read set; dependency standing is read from
  `standing_rows.md` at `01e88d5a0`. Since no premise is consumed, this does
  not affect (e).
- `evidence/_index.md` in the extraction omits one paragraph (a link to
  `evidence/verify/`); I did not diff it against the commit to avoid reading
  excluded material and rely on the preparer's byte-identity statement for
  the rest of that file.
- The card's Standing, Status, History, Roadmap and front-matter tier, the
  research pages, and any prior review or grade were not read, by
  assignment; verifier-quotation checks are left to the grader.
- Exhaustive agreement checks are finite (n <= 2^20 per k, plus structured
  and pseudo-random large n); exactness for all n rests on the re-derived
  proof, and the counts rest on the residual census built from that proof
  and on the automaton routes, which agree.
- Odd-k and cousin-data facts computed here are recorded as asides only and
  are not part of the subject.

## Independence facts

Fresh context; the reviewer read only the extraction folder, `tools/` in the
read-only worktree, and the law pages `wiki/verification.md` and
`wiki/anatomy.md` "Tiers"; no messages were received; no delegation; no
interactive commands; nothing under the worktree or the main checkout was
modified; the frozen commit resolves and the compared paths are byte-identical
to what was read.
