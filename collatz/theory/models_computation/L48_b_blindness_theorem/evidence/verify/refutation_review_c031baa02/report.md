---
name: theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/report
title: L48 (b-blindness theorem) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L48 at c031baa02 by a
  fresh-context session (Claude Fable 5.1): fourteen attacks on the
  conjugation identity, the negation involution on a grid the author
  evidence does not cover, the m = 3 disjointness, the T_{3,-1} cycle and
  the b = -1 vacuity, with a disjoint word-first reproduction leg and five
  planted controls; six findings, none a counterexample or an unproved
  load-bearing step; verdict refutation-failed under both readings of
  L47's tier.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# L48 (b-blindness theorem) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Role only; no
  person, seat or session identifier.
- **Charge:** refutation-charge whole-claim review of L48 — statement
  field, proof, author evidence.
- **Frozen subject revision:** `c031baa02` (full object
  `c031baa02d081bfea059f8ada763a69f98a3db02`; a read-only worktree of
  that revision was at this commit, `git status --porcelain` empty
  before and after the review).
- **Extraction folder read:** the frozen extraction of L48 at
  `c031baa02`, containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L47_statement.md`,
  `standing_rows.md`.
- **Repository-relative paths the extraction names as its sources
  (all at `c031baa02`):**
  - `collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`
    statement field (status `proved`, tier 0, `depends_on: ['L47']`);
    `statement.md` reports no separate conventions paragraph — the
    statement field carries its conventions.
  - `collatz/theory/models_computation/L48_b_blindness_theorem/_proof.md`
    (`name:` header in the file).
  - `collatz/theory/models_computation/L48_b_blindness_theorem/evidence/_index.md`
    and `.../evidence/main.py`.
  - `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
    statement field (premise, status `proved`, tier 0).
  - `collatz/standing.md` rows for L47 and L48.
- **Claim scope and convention (from the frozen statement):** the
  shortcut-form cousin family `T_{m,b}` on `Z` (`n` odd -> `(mn+b)/2`,
  `n` even -> `n/2`; `m >= 3` odd, `b` odd); the survival condition and
  transfer structure of L47 (`nu_m`, driving word `s`, matrices
  `M_0, M_1`, base vector `g_1`, excess vectors `g_j`, counts `N_m(k)`);
  never-dipped class sets `S_{m,b}(k)` mod `2^k`; the prefix remainder
  recursion `rho_{i+1} = m^{v_i} rho_i + v_i b 2^i`, `rho_0 = 0`, word
  read 0-indexed `v_0 ... v_{k-1}`. The proof of the m = 3 disjointness
  reads the word 1-indexed `v_1 ... v_k` "as in L47".
- **Independent reasoning and code:** the re-derivations are in parts
  (c) and (d) below. Independent code, with its recorded outputs, is in
  `collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/`:
  `repro.py` (204 checks, exit 0, ~1.5 s; output `repro_output.txt`),
  `l47_recursion_crosscheck.py` with helper `repro_lib.py` (126 checks,
  exit 0; output `l47_recursion_crosscheck.out`), and the five planted
  controls (copies of the author harness with their `.out`
  transcripts). Rerun: `python3 repro.py`;
  `python3 l47_recursion_crosscheck.py`; the mutants need the worktree's
  `tools/` on `PYTHONPATH`. Exact integer arithmetic throughout; no
  floats, no randomness.
- **Author evidence rerun (verbatim, `PYTHONPATH` = the worktree root,
  `PYTHONDONTWRITEBYTECODE=1`, interpreter `.venv/bin/python`,
  Python 3.13.12):** `python main.py` -> exit 0, `ALL CHECKS PASS (18
  checks)`, 0.32 s wall; `python main.py --quick` -> exit 0, `ALL CHECKS
  PASS (18 checks)`, 0.10 s wall. Both match `evidence/_index.md`'s
  "exit 0 = green; --quick ~0.1 s, full ~0.4 s" and the docstring's
  parameter table (KSET 16/11, KCYC 999/200, LRHO 14/10).

## Independence

- Fresh context: this session had no part in authoring L48, L47 or any
  page in the cluster, and had built nothing on them before this
  assignment.
- Allowed material, actually read, and nothing else: the six files of
  the extraction folder; `wiki/verification.md` in full;
  `wiki/anatomy.md` section "Tiers" only (I read the page's heading list
  to locate that section and no other section); under `tools/`:
  `tools/__init__.py` (import lines), `tools/core/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`),
  `tools/core/maps.py`, `tools/core/words.py`, and a directory listing of
  `tools/` and `tools/core/`. The evidence imports only `Checker` and
  `evidence_parser` from `tools`; I read `maps.py`/`words.py` to compare
  the corpus's rho recursion convention (`word_affine`) with the
  statement's.
- Not read: L48's card `_index.md` (beyond the extracted statement
  field), any other card, any research page, any `evidence/verify/`
  folder, any review or grade, `collatz/lemmas.md`, the live
  `collatz/standing.md`; no tree search was run. L20's statement was not
  in the extraction and was not looked up.
- No messages received or sent to any other agent or person during the
  review; no delegation; no subagents.
- Frozen subject unchanged: the worktree resolves `c031baa02` and its
  tree was clean before and after; nothing was created, edited or
  deleted under the worktree or under the main checkout. All writes
  went to a scratch folder outside the repository.
- No excluded communication or search exposure occurred.

## (a) Restatement

Fix odd `m >= 3` and odd `b`, and the map `T_{m,b}` on all integers:
`n -> n/2` when `n` is even, `n -> (mn+b)/2` when `n` is odd. L47 defines,
for each `m`: `nu_m(j)` = least `a >= 0` with `m^a > 2^j`;
a length-`k` parity word `v_1 ... v_k` with partial sums `a_j` survives through
level `j` iff `m^{a_i} > 2^i` for all `i <= j`; the excess vectors
`g_j(e) = #{surviving words of length j with a_j = nu_m(j) + e}`;
`g_1 = (1,0,0,...)`, `g_{j+1} = M_0 g_j` or `M_1 g_j` according to
`s_{j+1} = nu_m(j+1) - nu_m(j) in {0,1}`; `N_m(k) = sum_e g_k(e)`; and,
per rig `T_{m,b}`, every residue class mod `2^k` has a well-defined
length-`k` parity word, class -> word is a bijection, and the classes
whose word survives through level `k` ("never-dipped classes",
`S_{m,b}(k)`) number `N_m(k)` for every odd `b`.

- **(i)** Every one of `M_0, M_1, g_1, nu_m, s` is a function of `m`
  alone (the matrices of nothing at all; `m` enters only via the exact
  comparisons `m^a` vs `2^j`). Hence every quantity that is a function
  of these objects — `N_m(k)`, `N_m(k)/2^k`, `g_j(0)`, the sum
  identities, growth-rate or spectral data of the matrix cocycle — takes
  the same value for `T_{m,+1}` and `T_{m,-1}`. Scope: the L47
  construction as written, not every conceivable transfer formulation.
- **(ii)** For every odd `m >= 3`, odd `b`, and `k >= 1`:
  `S_{m,-b}(k) = {(2^k - s) mod 2^k : s in S_{m,b}(k)}`; in particular
  `|S_{m,-b}(k)| = |S_{m,b}(k)|`. The identity is not the identity map:
  for `m = 3` and `k >= 2`, `S_{3,+1}(k)` lies in the class 3 mod 4 and
  `S_{3,-1}(k)` in the class 1 mod 4, so they are disjoint; at `k = 1`
  both equal `{1}`; for `m = 5` the two sets intersect at each level
  checked by machine, `k = 2..13`.
- **(iii)** Under `T_{3,-1}`, `5 -> 7 -> 10 -> 5` is a positive cycle
  whose parity word survives through every level (never dips). By (i)
  the survival data of `T_{3,-1}` and `T_{3,+1}` coincide; therefore
  (consequence sentence) "no statement derived from the survival
  transfer structure alone can decide convergence for 3n+1". The
  additive term enters instead through `rho_p` (recursion above) and the
  descent thresholds built from it (named as L20's home); for `b = -1`,
  `rho_p <= 0`, so every threshold is vacuous: a first coefficient dip
  (`2^j > m^{a_j}`) forces `T^j(n) < n`.

## Attacks run

1. **Verbatim rerun of `evidence/main.py`** in both modes (above): exit
   0 both; 18 checks; timings match the reproducibility notes.
2. **Conjugation identity** `T_{m,-b}(-n) = -T_{m,b}(n)`: re-derived on
   both branches (part (c)); checked exactly for `m in {3,5,7,9,11}`,
   `b in {1,3,5,7}`, `|n| <= 5000` (repro leg 2). Outcome: holds.
3. **Class-function and bijection property over `Z`** (the fact (ii)
   draws from L47 step 4): re-derived (part (c)); checked that the word
   of `s + 2^k`, of `s - 3·2^k` and of `s` agree, that the `2^k` words
   are distinct, and that my inverse solver recovers `s`, for the grid
   `m in {3,5,7,9,11}`, `b in {±1,±3,±5,±7}`, `k <= 8` (leg 1). Outcome:
   holds.
4. **Structurally disjoint reproduction of the survivor sets.** Author
   route: enumerate classes, positive representative `s + 2^k`, forward
   walk, test `m^{a_j} <= 2^j` for a dip. My route A: enumerate WORDS,
   test survival against a precomputed exact `nu_m` table, map each
   surviving word to its class by solving the inverse bijection
   backwards with `m^{-1} mod 2^k`. My route B: forward walk on NEGATIVE
   representatives `s - 2^k`. Routes A and B agree with each other at
   every `k <= 13` for all four rigs (leg 3); their `m = 3` counts
   `1,1,2,3,4,8,13,19,38,64,128,226,367` agree with the author's
   `|S| = 128` at `k = 11`. A representative-choice bug, a comparison
   direction bug, or a loop-boundary bug in one route cannot appear the
   same way in a route that never chooses a representative and never
   walks the orbit.
5. **Negation set identity** at every `k = 1..13` for the four rigs
   (leg 3), and on the uncovered grid `m in {3,5,7,9,11}`,
   `b in {1,3,5,7}` vs `-b`, `k <= 11`, together with `|S_{m,b}(k)| =
   |S_{m,1}(k)|` (leg 4). Outcome: holds everywhere; no counterexample
   class found.
6. **m = 3 disjointness** re-derived (part (c)) and checked at each
   `k = 2..13` separately (mod-4 membership of every survivor and empty
   intersection), plus `k = 1` both sets `{1}` for `m = 3` and `m = 5`,
   plus the generalization to every odd `b in 1..11` (`3s + b == 2 mod 4`
   pins a single class mod 4) (leg 5). Outcome: holds.
7. **m = 5 intersection at every level `k = 2..13` individually** with a
   witness class per level (leg 6): `|S_{5,+1} ∩ S_{5,-1}|` =
   2,2,4,4,8,12,24,48,88,176,320,640 for `k = 2..13`; at `k = 2` the two
   sets are equal (`{1,3}`), from `k = 3` on they differ but intersect.
   Also the nesting `S(k) mod 2^j ⊂ S(j)` for all `j < k <= 13`, four
   rigs (leg 3), which is what makes the author's single `k = 16` check
   imply intersection at every `k <= 16`. Outcome: the finite claim
   holds; see Finding 2 on the wording.
8. **The cycle and its never-dip word**: `5 -> 7 -> 10 -> 5` computed
   exactly; word `(1,1,0)^∞`, `a_j = j - floor(j/3)` verified for
   `j <= 3000` with `3^{a_j} > 2^j`; the closed-form inequalities
   `9^t > 8^t` (`t >= 1`), `3·9^t > 2·8^t`, `9^{t+1} > 4·8^t` checked
   exactly to `t = 2000`; the class of 5 mod `2^k` lies in `S_{3,-1}(k)`
   and the class of `-5` in `S_{3,+1}(k)` for every `k <= 13` (leg 7).
   Outcome: holds for all `j` (the algebraic argument is a proof; the
   caps are illustration).
9. **Prefix identity and threshold vacuity**: `T^j(n) = (m^{a_j} n +
   rho_j)/2^j` exactly for `|n| <= 300`, `j <= 12`, `m in {3,5,7}`,
   `b in {±1,±3}`; `rho_L <= 0` for `b = -1` on all words of length
   `<= 16` for `m in {3,5,7}`; for `m = 3`, `b = -1`, every `n <= 20000`
   descends below `n` at its first coefficient dip; the `b = +1` control
   realizes a coefficient dip without descent (leg 8). Outcome: holds.
10. **Wrong involutions** (identity map; shift by 2) do not carry
    `S_{3,+1}` to `S_{3,-1}`; for `m = 5` the identity map also fails
    from `k = 3` (leg 9). Outcome: the negation is not replaceable by
    the identity, so leg B of the author's harness is discriminating for
    both `m` at `KSET`.
11. **L47 bridge cross-check** (does L48 use more than L47 states?): the
    b-free `g_1, M_0, M_1` recursion driven by `s` gives `N_m(k)` equal
    to my word-first class counts for `m in {3,5,7}`, `b in {1,-1,3}`,
    `k <= 14` (126 checks). Outcome: the count sentence of L48(i) uses
    exactly L47(iii)'s bridge, nothing beyond it.
12. **Planted controls on the author harness** (copies of the harness,
    run with `--quick`): M1 involution -> identity: leg B
    fails (2 of 18), exit 1. M2 dip test direction flipped: leg C fails
    (2 of 18), exit 1. M3 cycle seed 3 instead of 5: leg D fails (2 of
    18), exit 1. M4 no sign flip of `b` in the conjugation: leg A fails
    (4 of 18), exit 1. M5 sign error in the `b = -1` rho recursion: leg
    E fails (2 of 18), exit 1. Every leg A–E has a failing input; legs
    F1/F2 are the harness's own mutation legs and passed as required.
13. **Statement-surface attack on (iii)'s consequence sentence** as a
    claim in its own right (part (d), Finding 1).
14. **Edge cases and conventions**: `k = 1` for every `m`; `b` with
    `|b| > 1`; negative representatives; the 0-indexed vs 1-indexed word
    conventions (both explicitly declared; the rho recursion matches
    `tools.core.words.word_affine`, which is 0-indexed); the positivity
    hypothesis in "dip forces descent" (Finding 5).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** No density language
  in the statement or proof.
- Induction that presupposes termination: **not present.** The
  inductions (conjugation along the word; `rho <= 0`) run on the step
  index, not on termination.
- Probabilistic or averaging heuristics presented as proofs:
  **not present.**
- Circular use of a statement equivalent to the claim: **pass.** (iii)
  uses (i) forward; (ii) does not use (i) or (iii); nothing equivalent to
  the claim is assumed.
- Exceptional sets dropped from density arguments: **not applicable.**
- Finite verification cited as more than base-case coverage: **pass,
  with Finding 2.** The infinite claims (involution for all `k`, `m`, `b`;
  disjointness for all `k >= 2`; never-dip for all `j`; `rho <= 0` for
  all words) each have a proof; the only finite claim (`m = 5`
  intersection) is stated as finite (`k = 2..13`). The evidence's caps
  (`KSET`, `KCYC`, `LRHO`) are illustration, not the warrant.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **not applicable.**

Named patterns:

- Model-class transport instead of entailment: **not applicable.**
- Uniformity over an infinite family asserted from finitely many
  instances: **pass.** The mod-4 disjointness is proved uniformly in `k`
  (and in fact in every odd `b`); the involution is proved for every
  `(m, b, k)`; no constant is claimed uniform from instances.
- Extremal claims audited in the claim's own units: **not applicable.**
- Consequence sentences are claim surfaces: **checked separately —
  Finding 1** on "therefore no statement derived from the survival
  transfer structure alone can decide convergence for 3n+1". The other
  consequence sentences ("in particular the counts agree"; "so a first
  coefficient dip forces descent") were attacked on their own (attacks
  5 and 9) and hold.
- Carry hypotheses actually used by a quantified argument: **pass with
  Finding 5.** "Dip forces descent" uses `n >= 1`; the proof states it,
  the statement leaves it implicit.
- A composition inherits its unproved premises: **see (e).** L47 is at
  tier 0 at `c031baa02`; L48 consumes L47's definitions, L47(iii)'s
  class-function/bijection fact (re-derived here), and, for the count
  sentence of (i), L47(iii)'s bridge. L48 does not consume more than L47
  states (attack 11).
- Reproducibility notes are claims: **pass with Finding 2.** The
  `evidence/_index.md` and docstring lines rerun as stated. The
  statement's "machine-checked, k = 2..13" describes a per-level check
  the retained evidence does not perform (it checks `k = 16`, which
  implies the levels below by nesting).
- Verifier quotations are claims: **not applicable in the read set**
  (the statement and proof quote no verifier; the card's Standing
  section was excluded).
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **not applicable** (exact
  integers only, no caps returned as results).
- A harness leg with no failing input is decoration: **pass.** Attack
  12 exhibits a failing input for every leg A–E; legs F1/F2 are
  mutation legs by construction. Leg E (`rho <= 0`) is the weakest —
  its mathematical content is a one-line induction — but it does fail
  under a sign error (M5).
- A gate that reads caches instead of re-running is defective:
  **pass.** `main.py` recomputes every object on each run; no file is
  read.

Collatz-specific: 2-adic conjugacy misuse — **pass.** The claim's
objects are residue classes and parity words by definition, and the one
integer statement (the cycle of 5) is an actual integer orbit computed
directly. No "true for the shift, hence true for the integers" step
appears. The two neighboring disciplines (correlated samples; coverage
matching) do not apply: no statistics; coverage is discussed under (b)
above and Finding 2.

## (c) Weakest steps, re-derived

1. **Parity words are class functions mod `2^k` over all of `Z`, and
   class -> word is a bijection** (used by (ii); attributed to L47 step
   4). If `n ≡ n' (mod 2^k)` with `k >= 1` then `n, n'` share parity, and
   `T(n) - T(n') = (n - n')/2` (even branch) or `m(n - n')/2` (odd
   branch), both `≡ 0 (mod 2^{k-1})`; by induction the first `k` parities
   agree. Injectivity: from `v_0` and `T(n) mod 2^{k-1}` one recovers
   `n mod 2^k` (`n = 2T(n)` if even; `n ≡ (2T(n) - b) m^{-1} (mod 2^k)`
   if odd, `m` odd hence invertible); induction gives injectivity of
   class -> word, and `2^k` classes onto at most `2^k` words gives the
   bijection. Nothing in this uses positivity, so it holds on `Z`. Only
   the class-function half is actually needed for (ii)'s set identity;
   the bijection is cited but not used (Finding 4).
2. **The m = 3, k >= 2 disjointness.** `nu_3(1) = 1`, `nu_3(2) = 2`, so a
   surviving word has `v_1 = v_2 = 1`. `v_1 = 1` iff `s` odd; then
   `T(s) = (3s + b)/2` is odd iff `3s + b ≡ 2 (mod 4)`. For `b = +1`:
   `3s ≡ 1`, `s ≡ 3 (mod 4)`; for `b = -1`: `3s ≡ 3`, `s ≡ 1 (mod 4)`.
   Since every element of `S_{3,±1}(k)` for `k >= 2` reduces to a
   level-2 survivor, the sets sit in distinct classes mod 4. (For
   general odd `b`, `3s ≡ 2 - b` vs `3s ≡ 2 + b (mod 4)` differ because
   `2b ≢ 0 (mod 4)`.)
3. **Dip forces descent for `b = -1`.** From `T(n) = (m^{v} n + v b)/2`
   one gets by induction `T^j(n) = (m^{a_j} n + rho_j)/2^j` with
   `rho_{i+1} = m^{v_i} rho_i + v_i b 2^i`, `rho_0 = 0` (checked against
   the corpus's `word_affine`, same convention). For `b = -1` every
   increment `v_i b 2^i <= 0` and every multiplier `m^{v_i} > 0`, so
   `rho_j <= 0`. At a dip level (`d = 2^j - m^{a_j} > 0`),
   `T^j(n) < n ⟺ m^{a_j} n + rho_j < 2^j n ⟺ rho_j < d n`, and for
   `n >= 1`, `d n >= 1 > 0 >= rho_j`. So `T^j(n) < n`. Applied to the
   cycle: its values `{5, 7, 10}` never fall below 5, so no level dips,
   i.e. `3^{a_j} > 2^j` for all `j`. (Independently: `a_j = j -
   floor(j/3)`, and `9^t > 8^t` covers `j = 3t`, with the other two
   residues weaker.)

## (d) Strongest attack

**Against the mathematics.** The claim with the widest quantifier is
(ii): the set identity for every odd `m >= 3`, every odd `b`, every
`k >= 1`, over classes of `Z`. The evidence only exercises `m in {3,5}`,
`b = ±1`, so I searched for a failing `(m, b, k, s)` on
`m in {3,5,7,9,11}`, `b in {1,3,5,7}`, `k <= 11` with two structurally
different constructions of the survivor sets (attacks 4–5), including
negative representatives to stress the `Z` scope. No failure. The
reason the attack cannot succeed is the two-line identity: `-n` is in
class `(2^k - s) mod 2^k` when `n` is in class `s`; the word of `-n`
under `T_{m,-b}` equals the word of `n` under `T_{m,b}` (branch-wise
exact conjugation plus parity preservation); survival is a function of
the word and `m` alone. Every hypothesis is used and none is missing.
The second candidate — a common class for `m = 3` at some `k >= 2` — is
excluded by the mod-4 argument, and a common class for `m = 5` is not
claimed impossible. The attack failed.

**Against the statement surface.** The consequence sentence in (iii)
("therefore no statement derived from the survival transfer structure
alone can decide convergence for 3n+1") cannot be attacked as a
mathematical proposition because its quantifier ranges over an
undefined class ("statement derived from ... alone"), and "decide"
promises more than the argument delivers. What the argument proves: any
property of the L47 survival data holding for `(3,+1)` holds for
`(3,-1)`, whose positive orbit of 5 never reaches 1; hence no inference
of the form "property P of the survival data of `m` ⟹ every positive
orbit of `T_{m,b}` reaches 1", valid for all odd `b`, can exist. That
blocks a survival-only PROOF of convergence to 1. It does not block a
survival-only DISPROOF (the negation "some positive orbit misses 1" is
true for `(3,-1)`, so transfer yields no contradiction), so "decide"
overstates. This is a wording defect on a claim surface, not a disproof
of anything (Finding 1).

## (e) Dependencies

Ledger reading used: `standing_rows.md` of the extraction, i.e.
`collatz/standing.md` at `c031baa02`. I did not read the live ledger
(outside the read set); the grader should apply the reading current at
filing.

| Cited | Where used | Standing read (c031baa02) | Classification |
|---|---|---|---|
| L47 | (i): the objects inspected are L47's definitions; the "counts `N_m(k)`" sentence uses L47(iii)'s bridge (class count = `sum_e g_k(e)`, same for every odd `b`). (ii): "parity words are class functions" and the class -> word bijection, cited as L47 step 4. | `proved`, tier **0**, no stale mark | **Load-bearing** as the assignment classifies it; see the two readings below. |
| L20 | (iii), parenthetical: "the descent thresholds built from it (L20)"; the proof adds "the threshold formulation of this dip test is L20's ... the one-line vacuity argument above is self-contained". Not in `depends_on`. | **not in the extraction's standing rows**; statement not supplied | **Terminology**, not load-bearing: the proof consumes no content of L20; the vacuity argument is given in full and I re-derived it (part (c) item 3, attack 9). |

Does the proof use more than L47 states? No (attack 11): the count
identity used is exactly L47(iii)'s bridge; the class-function fact is
part of L47(iii)'s "residue classes mod 2^k carry well-defined length-k
parity words, class -> word is a bijection", asserted for each rig
`T_{m,b}` with `b` odd and, per L47's statement, on `Z` ("the Z-scope
rests on the proof"). L48(ii) uses less than it cites (Finding 4).

- **Reading 1 — current, L47 at tier 0.** A load-bearing citation of a
  tier-0 row; under the contract's (e) this fails the audit today. Two
  facts for the grader: the fact (ii) draws from L47 is the classical
  Terras class-function property, which I re-derived without L47 (part
  (c) item 1) and checked on a grid; and (i) is a statement ABOUT L47's
  construction, so most of its use of L47 is definitional. If the grader
  admits that under the "definitional material ... confirmed
  well-defined without relying on the tier-0 claim's unproved
  assertions" clause, the only residual load on L47's tier is the count
  sentence of (i), which (ii) proves independently for `b` vs `-b`.
- **Reading 2 — prospective, L47 at tier 1 (grade pending per the
  assignment).** (e) passes: L47 is the only load-bearing premise, L20
  is terminology, and the batch order (L47 before L48) is acyclic.

## Findings

1. **(iii) consequence sentence is an ill-defined claim surface and
   overstates with "decide".** Severity: **medium (wording).**
   Load-bearing: **for the (iii) consequence surface only**; not for
   (i), (ii), the cycle facts, or the threshold-vacuity sentence. Text
   at issue: "therefore no statement derived from the survival transfer
   structure alone can decide convergence for 3n+1 -- such statements
   are structure facts on the coefficient layer." Defects: (a) the
   quantifier domain "statement derived from the survival transfer
   structure alone" is undefined, so the sentence is not refutable or
   provable as stated; (b) "decide" (prove or disprove) is not
   supported — the transfer argument blocks a survival-only proof of
   convergence to 1, not a survival-only disproof (see (d)). At
   `c031baa02` the extracted statement field carries no marker
   presenting this sentence as a reading rather than a claim (the
   assignment mentions such a marking "after the surface pass"; it is
   not in the frozen bytes I read). Repair, not disproof: state the
   exact content — every function of the L47 survival data is
   `b`-independent, and `T_{3,-1}` has a positive never-dipping cycle
   that misses 1, so no property of that data can imply "every positive
   orbit of `T_{3,+1}` reaches 1" by an inference valid for all odd `b`
   — and mark the informal gloss as a reading. Under the L115 Finding 1
   precedent the assignment names, a strict grader may WITHHOLD pending
   this wording repair; the mathematics is unaffected.
2. **"Machine-checked, k = 2..13" is not what the retained evidence
   checks.** Severity: **minor (reproducibility note).** Load-bearing:
   **no.** Leg C of `main.py` tests the `m = 5` intersection at
   `k = KSET` only (16 in full mode, 11 in quick mode), never at each of
   `k = 2..13`. The fact is true (attack 7 verified each level with a
   witness) and the `k = 16` check implies it by nesting (attack 7), but
   the statement describes a per-level machine check that is not in the
   evidence. Repair: say "k = 2..16 (the level-16 check, by nesting of
   survivor sets)" or add the per-level loop. Likewise the mod-4
   membership is checked only at `k = KSET`; the proof covers every
   `k >= 2`, and my leg checked `k = 2..13` individually.
3. **Premise extraction incomplete for L20.** Severity: **minor
   (assignment defect, disclosed).** Load-bearing: **no** (L20 is
   terminology, table in (e)). The assignment says
   `premises/L20_statement.md` and an L20 standing row would be
   supplied; the extraction holds only L47's statement and the L47/L48
   standing rows. I classified L20 without its statement, from the
   proof's own self-contained argument, which I re-derived.
4. **The proof of (ii) cites more than it uses.** Severity: **note.**
   Load-bearing: **no.** The set identity needs only that the
   length-`k` word is a class function mod `2^k` for each rig; the class ->
   word bijection (cited from L47 step 4) is not used. Harmless, but it
   widens the apparent (e) load on L47.
5. **Positivity hypothesis implicit in the descent sentence.**
   Severity: **minor (wording).** Load-bearing: **no.** The statement's
   "for b = -1, rho_p <= 0 makes every threshold vacuous, so a first
   coefficient dip forces descent" holds for `n >= 1` (the proof says
   "for every n >= 1"); for `n <= 0`, `d n <= 0` and the inequality
   `rho_j < d n` need not hold. The family is declared on `Z`, so the
   statement should carry "for positive n".
6. **Two word indexings coexist.** Severity: **note.** Load-bearing:
   **no.** The statement's rho recursion is 0-indexed (`v_0 ...
   v_{k-1}`, matching `tools.core.words.word_affine`); the disjointness
   proof is 1-indexed "as in L47". Both are declared where used and
   `a_j` is the same partial sum under either reading; no error results.

No finding refutes any mathematical sentence of (i)–(iii). No
load-bearing step of the proof is unproved.

## Verdict

**refutation-failed.** Every mathematical sentence of (i), (ii) and
(iii) survived re-derivation and counterexample search, the author
evidence reruns as documented and detects five planted defects, and my
structurally disjoint reproduction agrees at every level tested. Finding
1 is a wording defect on the (iii) consequence surface (an undefined
quantifier and an overstated "decide"); it is a repair, not a disproof,
and the grader should weigh it under the consequence-surface pattern.
Under the dependency rule (e), the verdict warrants tier 1 only under
Reading 2 (L47 at tier 1); under Reading 1 (L47 at tier 0, the frozen
standing) the load-bearing tier-0 citation fails (e) as the contract
reads it, with the mitigating facts recorded there.

## Limitations

- L20's statement and standing row were not in the extraction; my
  classification of L20 as terminology rests on the proof's
  self-contained argument, which I re-derived, not on L20's text.
- I did not read the live `collatz/standing.md` or `collatz/lemmas.md`;
  the dependency reading is the frozen `c031baa02` rows only.
- The assignment's remark that the (iii) consequence sentence is "marked
  as a reading after the surface pass" could not be confirmed: the
  extracted statement field at `c031baa02` carries no such marker; any
  marker outside the statement field (elsewhere on the card) was outside
  my read set.
- The card's Standing section, prose citations of L143 and L571, and any
  prior review of L48 were excluded from the read set and are not
  assessed here.
- Finite checks: survivor sets to `k = 13` (four rigs) and `k = 11`
  (grid), the cycle word to `j = 3000`, `rho <= 0` to word length 16,
  descent sweep to `n = 20000`. Every infinite clause rests on the
  re-derived proofs in (c), not on these ranges.
- `wiki/anatomy.md` was read only at its "Tiers" section, as commissioned;
  the evidence contract section it references was not read.
- My independent code lives in a scratch folder outside the repository,
  not under `evidence/verify/`; filing it durably is the integrator's
  step.
