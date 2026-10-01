---
name: theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/report
title: "L153 whole-statement fidelity audit: `Collatz.L153.claim` against the card statement"
desc: "Whole-statement fidelity audit of `Collatz.L153.claim` against the L153 statement field at revision bfff36c3, by a fresh-context session (Claude Fable 5.1): clause-by-clause mapping both ways, convention and off-by-one attacks, axioms, shared-vocabulary narrowing, two Lean probes and harness mutants; verdict refutation-failed, with three non-conjunct sentences filed as findings."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L153 whole-statement fidelity audit: `Collatz.L153.claim` against the card statement

***

Verdict: **refutation-failed** (the Lean statement renders the whole card
statement faithfully; three minor, non-load-bearing rendering gaps are
filed as findings 1-3).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Role: commissioned
  fresh-context reviewer under the Collatz verification contract, charged
  with refutation. Not the author; no prior contact with this claim.
- Assignment: whole-statement fidelity audit of the Lean declaration
  `Collatz.L153.claim` against the `statement:` field (with its in-statement
  conventions) of
  `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_index.md`.
  The audit object is the type of the declaration (the Lean statement),
  not its proof.
- Frozen subject revision: `bfff36c3` (full
  `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from the read-only
  checkout at that commit (clean tree, HEAD verified by
  `git rev-parse`).
- Lean subject identity at that commit: `lean/` subtree object
  `d700c72a23bd29d940896ca10852f6a16a55ec95`; the L153 module folder
  `lean/Collatz/G2Divergence/L153_OffsetSumTelescope` tree object
  `84dcfdc265dc228e561494c54324a340e1786958`; toolchain file
  `lean/lean-toolchain` = `leanprover/lean4:v4.32.0-rc1`; manifest
  declarations `Collatz.L153.statement` (role statement) and
  `Collatz.L153.claim` (role claim) in `lean/Manifest.json`, claim entry
  `id: L153`, `module: Collatz.G2Divergence.L153_OffsetSumTelescope.Statement`,
  `depends: [L25]`, `axioms: [propext, Classical.choice, Quot.sound]`.
- Repository-relative paths read (all at `bfff36c3`), with depth:
  - `wiki/verification.md` -- whole page.
  - `wiki/anatomy.md` -- the `## Tiers` section only.
  - `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_index.md`
    -- whole file (see Independence: the Standing prose was printed with
    the rest of the page and was read; disclosed below).
  - `lean/Collatz/G2Divergence/L153_OffsetSumTelescope/Statement.lean`
    -- whole file (227 lines).
  - `lean/Collatz/G2Divergence/L153_OffsetSumTelescope/Fidelity.lean`
    -- whole file (343 lines).
  - `lean/Collatz/G2Divergence/L153_OffsetSumTelescope/Proof.lean` --
    header comment (lines 1-23), imports, every declaration signature
    line, and the full types (not proof bodies) of `three_not_dvd_head`,
    `sterile_no_step`, `onLattice_of_three_pow`, `onLattice_iff_three_pow`,
    `tail_exponent_eq_padicValNat`, `onLattice_iff_closed`,
    `onLattice_ne_iff_tail`, `syracuse_succ`, `syracuse_iterate`,
    `closed_nonroot_iff_syracuse_cycle`, and the `theorem claim : statement`
    term (lines 606-622, read to see which named parts it assembles).
  - `lean/Collatz/Core.lean` -- whole file (an import hub of four Core
    submodules).
  - `lean/Collatz/Core/Maps.lean` -- lines 19-60 and 70-80 (the
    `oddPart` and `syracuse` definitions the Statement uses, their
    docstrings, and the two `oddPart` helper theorem statements).
  - `lean/Manifest.json` -- the `claims` entry for L153, the two L153
    entries in `declarations`, the three L153 module names in `modules`,
    and `ppOptions`/`ppWidth`.
  - `collatz/standing.md` -- header rows and the rows for L25, L133,
    L152, L153; a `stale` scan of the whole table (hits: L302, L303 only).
  - `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/_index.md`
    and `evidence/verify/main.py` -- whole files (the retained reviewer
    harness the assignment allows).
  - `lean/lean-toolchain`; existence of `lean/lakefile.toml`,
    `lean/lake-manifest.json`.
  - Outside the allowed set, one name-restricted search and one namespace
    check, both for attack (4) and disclosed here: a `grep` over
    `lean/Collatz` and `lean/Audit` for definitions named `syracuse`,
    `oddPart`, `OnLattice`, `IsBackwardChain`, `chainHeight`,
    `chainOffsetSum`, `chainProd`; and the `namespace`/`import` lines of
    `lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Syracuse/Defs.lean`
    to classify the one competing hit. Nothing else of that file was read.
- Not read: `_proof.md` (the statement names all its conventions
  in-statement, so no convention required it); `evidence/_index.md`,
  `evidence/main.py`; any research page, roadmap, other review, grade, or
  other claim's `evidence/verify/`; the proof bodies in `Proof.lean`; any
  other Lean module beyond those listed; the L25 Statement module (the
  Proof imports it; the audit object, `Statement.lean`, imports only
  `Collatz.Core`).
- Independent reasoning and code: this report, plus two Lean probe files
  the reviewer wrote (`ProbeA.lean`, `ProbeB.lean`; `ProbeB.lean` is
  reproduced in full in Appendix B) and four harness mutants. They live in
  the reviewer's ignored scratch; the report is the durable record.
  Rerun instructions: with the frozen `lean/` built at `bfff36c3`, run
  `lean ProbeA.lean` and `lean ProbeB.lean` with `LEAN_PATH` set to the
  built `.lake/build/lib/lean` directory and each package's
  `.lake/packages/*/.lake/build/lib/lean`; both must exit 0 and `ProbeA`
  must print `'Collatz.L153.claim' depends on axioms: [propext,
  Classical.choice, Quot.sound]`. Run the retained harness with
  `python3 collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/main.py`;
  it must print `ALL LEGS PASS` and exit 0.

## Independence

- Fresh context: this session received only the assignment text and the
  law pages; it had no part in authoring the card, the proof page, the
  evidence, or the Lean modules.
- Allowed material actually read: listed above. Two overruns, disclosed:
  1. Printing the card with `cat` showed the whole page, including the
     body sections (Significance, Conventions, Honesty, How to verify,
     Area frame, Standing, Roadmap). The exclusion covers the Standing
     prose beyond the statement and conventions; it was read before the
     overrun was recognized. What it contains: the card's own summary of
     the earlier adversarial round (the same legs described in the
     allowed `evidence/verify/_index.md`), a description of what the Lean
     packaging covers, and the sentence that no record of a prior
     statement audit is retained. It contains no sibling verdicts, no
     grades, no research narrative, and no mathematics beyond the
     statement. The reviewer did not rely on it; every fidelity judgment
     below is made against the statement field and the Lean text. The
     grader decides whether this exposure matters.
  2. The name-restricted `grep` and the namespace check of the L715
     `Defs.lean` header, described above, done to classify a competing
     `syracuse` declaration surfaced by attack (4).
- No broad tree search was run; every other read was by path.
- Frozen subject unchanged: `bfff36c3` resolves; the paths read are the
  paths listed; the main checkout `collatz/` is at the same commit with a
  clean tree, and `git diff bfff36c3 HEAD -- lean/Collatz/G2Divergence/L153_OffsetSumTelescope lean/Collatz/Core lean/Collatz/Core.lean`
  in it is empty. Its compiled oleans were used read-only for the probes;
  no `lake` command was run and nothing under either checkout was
  created, edited or deleted.
- No messages sent or received; no delegation; no subagents.

## (a) Restatement

Fix eps in {+1, -1}. A backward chain of the 3n + eps system is a finite
sequence u_1, ..., u_{L+1} (L >= 1) of odd positive integers together
with integers m_1, ..., m_L, each >= 1, such that 3 u_{i+1} = 2^{m_i} u_i - eps
exactly (so u_{i+1} = (2^{m_i} u_i - eps)/3 is an integer). The
branch offset of (u, m) is theta_eps(u, m) = log2(1 - eps 2^{-m}/u); the
chain's offset sum is the sum of the L branch offsets; its height is
A = m_1 + ... + m_L; a real number is on the 2-3 lattice when it lies in
Z + Z log2 3; a chain is closed when u_{L+1} = u_1; an endpoint is
fertile when 3 does not divide it and sterile otherwise. Conventions
also assert that m_i is forced (m_i = v2(3 u_{i+1} + eps)), that chains
read backwards are exactly the orbits of f_eps(w) = (3w + eps)/2^{v2(3w+eps)}
on odd numbers, that closed chains are exactly the cycles of f_eps, and
that "fertile" is equivalent to "extendable".

Claim. (a) For every chain, prod_{i=1..L} (1 - eps 2^{-m_i}/u_i)
= 3^L u_{L+1} / (2^A u_1); equivalently the offset sum equals
L log2 3 - A + log2(u_{L+1}/u_1). (b) The offset sum is on the 2-3
lattice iff u_{L+1} = 3^a u_1 for some integer a >= 0 (and then
a = v3(u_{L+1})); if the endpoint is fertile, on-lattice iff closed; the
on-lattice non-closed chains are exactly those with u_{L+1} = 3^a u_1,
a >= 1, whose endpoint is sterile, and a multiple of 3 admits no backward
step (no odd w and k >= 1 with 3w = 2^k v - eps). (c) On the -1 side:
1 -> 1 with m = 1 is a closed chain with offset log2 3 - 1;
5 -> 7 -> 5 with m = (2, 1) is closed with product exactly 9/8 and
offset sum 2 log2 3 - 3; the chain through 17, 91, 61, 41, 55, 37, 25
back to 17 with m = (4, 1, 1, 2, 1, 1, 1) is closed with product exactly
2187/2048 and offset sum 7 log2 3 - 11; on the +1 side 1 -> 1 with
m = 2 is closed with offset log2 3 - 2; and the non-closed -1 chain
1 -> 3 (m = 3) also has product 9/8. (d) There exists a closed +1 chain
(L >= 1) not through 1 (a non-root closed relation, on-lattice by (b))
iff the map f_{+1} has a nontrivial cycle, i.e. an odd x > 1 and p >= 1
with f_{+1}^p(x) = x; the claim is the equivalence only, neither side.
Closing sentence: 3-power tails (u_{L+1} = 3^a u_1, a >= 1) exist on
both signs.

## Attack 1: clause-by-clause mapping, card to Lean and back

Lean vocabulary (`Statement.lean`, plain `namespace Collatz`):

| Card | Lean | Match |
| --- | --- | --- |
| eps in {+1, -1} | `eps : ℤ` free in the definitions; hypothesis `eps = 1 ∨ eps = -1` in `latticeDichotomy`, `sterileEndpoint`; concrete `1`/`-1` in (c), (d), tails; absent in `telescoping` | Faithful; (a) is a documented widening (holds for all eps) |
| u_1..u_{L+1}, odd positive integers | `u : Fin (L + 1) → ℕ`, `∀ i, Odd (u i)`; ℕ-oddness forces `1 ≤ u i` (checked: `IsBackwardChain.pos`) | Faithful; `u 0` is u_1, `u (Fin.last L)` is u_{L+1} |
| m_i >= 1 integers, i = 1..L | `m : Fin L → ℕ`, `∀ i, 1 ≤ m i` | Faithful |
| u_{i+1} = (2^{m_i} u_i - eps)/3, integrality required | `∀ i : Fin L, 3 * (u i.succ : ℤ) = 2 ^ m i * (u i.castSucc : ℤ) - eps` | Faithful; the reviewer's own divisibility-plus-quotient form is proved equivalent in `Reviewer.cardChain_iff` (Appendix B) |
| L >= 1 | not carried in `IsBackwardChain`; carried as `1 ≤ L` in (d)'s left side | (a)/(b) admit L = 0: documented widening, true (empty product = 1 = 3^0 u_1/(2^0 u_1)); tails clause: L >= 1 is derivable (Appendix B, `card_tails`) |
| theta_eps(u, m) = log2(1 - eps 2^{-m}/u) | `Real.logb 2 (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)))` | Same real for u > 0 (`Reviewer.theta_eq`, zpow form); each factor equals 3 u_{i+1}/(2^{m_i} u_i) > 0 on a chain, so `Real.logb` is never evaluated on a junk argument |
| offset sum over i = 1..L of theta(u_i, m_i) | `chainOffsetSum` = `∑ i : Fin L, ...` over parent `u i.castSucc` and `m i` | Faithful |
| height A = sum m_i | `chainHeight m = ∑ i, m i` | Faithful |
| on the 2-3 lattice = in Z + Z log2 3 | `OnLattice x := ∃ s t : ℤ, x = s + t * Real.logb 2 3` | Faithful |
| closed: u_{L+1} = u_1 | `u (Fin.last L) = u 0` | Faithful |
| fertile: 3 does not divide u_{L+1} | `¬ 3 ∣ u (Fin.last L)` | Faithful |
| (a) product identity | `chainProd eps u m = 3 ^ L * u_{L+1} / (2 ^ chainHeight m * u_1)` in ℝ | Faithful (explicit-coercion print checked: `3`, `2` are ℝ literals, `^` is `Monoid.npow` with ℕ exponent, `u` cast by `Nat.cast`) |
| (a) offset-sum form | `chainOffsetSum eps u m = L * logb 2 3 - chainHeight m + logb 2 (u_{L+1} / u_1)` | Faithful |
| (b) on-lattice iff u_{L+1} = 3^a u_1, a >= 0 | `OnLattice (...) ↔ ∃ a : ℕ, u (Fin.last L) = 3 ^ a * u 0` | Faithful |
| (b) "(necessarily a = v3(u_{L+1}))" | not in `statement`; sibling theorem `IsBackwardChain.tail_exponent_eq_padicValNat` under `¬ 3 ∣ u 0`, which `three_not_dvd_head` gives for L >= 1 | Finding 1 |
| (b) fertile: on-lattice iff closed | `¬ 3 ∣ u_{L+1} → (OnLattice ↔ u_{L+1} = u_1)` | Faithful |
| (b) "equivalently the chain is extendable" | only the direction sterile -> not extendable is rendered (`sterileEndpoint`) | Finding 2 |
| (b) non-closed on-lattice chains are exactly 3-power tails, a >= 1 | `(OnLattice ∧ u_{L+1} ≠ u_1) ↔ ∃ a, 1 ≤ a ∧ u_{L+1} = 3 ^ a * u_1` | Faithful |
| (b) sterile endpoint terminates: no backward step leaves a multiple of 3 | `sterileEndpoint`: `3 ∣ v → ¬ ∃ w k, Odd w ∧ 1 ≤ k ∧ 3 w = 2 ^ k v - eps` | Faithful (v unrestricted: harmless widening) |
| (c) -1 root 1 -> 1, m = 1, offset log2 3 - 1 | `negRootRelation` | Faithful; arithmetic rechecked: (2 + 1)/3 = 1 |
| (c) +1 mirror root 1 -> 1, m = 2, offset log2 3 - 2 | `posRootRelation` | Faithful; (4 - 1)/3 = 1 |
| (c) 5 -> 7 -> 5, m = (2, 1), product 9/8, offset 2 log2 3 - 3 | `fiveSevenRelation` (chain `![5,7,5]`, `![2,1]`, closed, `chainProd = 9/8`, offset) | Faithful; (20+1)/3 = 7, (14+1)/3 = 5, (21/20)(15/14) = 9/8 |
| (c) 17-cycle members 17, 91, 61, 41, 55, 37, 25; heights 4,1,1,2,1,1,1; product 2187/2048; offset 7 log2 3 - 11 | `seventeenCycleRelation` (chain `![17,91,61,41,55,37,25,17]`, `![4,1,1,2,1,1,1]`) | Faithful; every step rechecked by hand (273/3, 183/3, 123/3, 165/3, 111/3, 75/3, 51/3); A = 11 checked by `decide` |
| (c) 9/8 is also the product of the non-closed -1 tail 1 -> 3 | `tailProductCollision` (chain `![1,3]`, `![3]`, `u_{L+1} ≠ u_1`, `chainProd = 9/8`) | Faithful; (8+1)/3 = 3 |
| (d) non-root closed +1 relation (on-lattice by (b)) | `∃ L u m, 1 ≤ L ∧ IsBackwardChain 1 u m ∧ u_{L+1} = u_1 ∧ u 0 ≠ 1 ∧ OnLattice (...)` | Faithful; `OnLattice` redundant (removed and re-derived in `Reviewer.card_d`); `u 0 ≠ 1` is exactly "not through 1" (weakest step 1) |
| (d) nontrivial cycle of f_{+1} | `∃ x, Odd x ∧ 1 < x ∧ ∃ p, 1 ≤ p ∧ syracuse^[p] x = x`, `syracuse n = oddPart (3n+1)`, `oddPart n = n / 2 ^ padicValNat 2 n` | Faithful; `Collatz.syracuse` is the card's f_{+1} (`Reviewer.syracuse_is_card_map` by `rfl`); `1 < x` and `x ≠ 1` interchangeable for odd x |
| (d) scope: the equivalence only | `↔`, neither side asserted anywhere in `statement` | Faithful |
| 3-power tails exist on both signs | `threePowerTailsBothSigns` | Faithful ("carry no sign contrast" is commentary, no further content) |
| conventions: m_i is determined; chains = orbits of f_eps; closed chains = cycles of f_eps | not rendered as such; for eps = +1 the chain-to-orbit direction is the helper `syracuse_succ`/`syracuse_iterate`, and (d)'s proof uses both directions; nothing for eps = -1 | Finding 3 |

Back-mapping (Lean to card): every conjunct of `statement` corresponds to a
card sentence; there is no Lean hypothesis absent from the card. The only
Lean-side additions are the redundant `OnLattice` on (d)'s left (the card
itself says closed relations are on-lattice) and the widenings listed
(free eps in (a); L = 0 in (a)/(b); unrestricted v in the sterile clause),
each of which makes the theorem stronger, not weaker.

## Attack 2: strengthening, weakening, conventions, off-by-one

- Indices: the step equation puts `u i.succ` (index i+1) on the left and
  `u i.castSucc` (index i), `m i` on the right, for `i : Fin L`; the card's
  u_{i+1} = (2^{m_i} u_i - eps)/3 for i = 1..L. Offsets use the parent
  `u i.castSucc` with `m i`, matching theta_eps(u_i, m_i). Endpoint
  `u (Fin.last L)` = u_{L+1}; start `u 0` = u_1. No off-by-one.
- Bounds: `1 ≤ m i` (card m_i >= 1); `1 ≤ a` in the tail clause (card
  a >= 1); `∃ a : ℕ` in the dichotomy (card a >= 0); `1 ≤ p` in (d) (card
  cycle, so p >= 1); `1 < x` (card nontrivial). All match.
- Map convention: `syracuse` is odd-to-odd (3n+1)/2^{v2(3n+1)} = f_{+1}.
  Not the Terras map `collatzT`, not the charter map `collatzC` (both
  also defined in Core/Maps and not used here). Iteration `syracuse^[p]`
  is `Nat.iterate`. Total function; the `Odd x` guard on the right side
  keeps the orbit inside the odd domain (the closure consumes
  `L25.syracuse_odd` for this).
- Domain and range: chain members in ℕ with oddness (so positive);
  offsets and products in ℝ; lattice coefficients in ℤ. Matches.
- Definitions in Core: `oddPart n = n / 2 ^ padicValNat 2 n` and
  `syracuse n = oddPart (3 n + 1)` agree with the card's f_{+1}. Their
  junk values (at 0 and at even n) are never reached by the statement,
  which guards with `Odd x` and chain oddness.
- Scope sentences: the search box is not in the Lean statement; the
  Lean (d) is an iff. Nothing conditional is presented as unconditional.
- Outcome: no strengthening of the card's hypotheses and no weakening of
  its conclusions found. Three omissions of parenthetical or
  convention-level sentences, all of true statements: findings 1-3.

## Attack 3: axioms and exact statement

- Manifest: `axioms: [propext, Classical.choice, Quot.sound]` for claim
  L153; declarations `Collatz.L153.statement`, `Collatz.L153.claim`.
- Independently: `#print axioms Collatz.L153.claim` on the frozen module
  (compiled at `bfff36c3`) printed `[propext, Classical.choice,
  Quot.sound]`; `#check @Collatz.L153.claim` printed
  `Collatz.L153.claim : Collatz.L153.statement`; `#print
  Collatz.L153.statement` printed exactly the six-part conjunction
  `telescoping ∧ latticeDichotomy ∧ sterileEndpoint ∧ explicitRelations ∧
  syracuseEquivalence ∧ threePowerTailsBothSigns`, matching the
  manifest's `statement.pretty`. `grep` over the three L153 modules
  found no `sorry`, `native_decide`, `axiom`, `unsafe`, `implemented_by`
  or `extern`.
- The `theorem claim : statement` term assembles exactly the named parts
  (read at lines 606-622 for its shape, not its correctness).
- Outcome: the axiom set is confirmed and the declaration's type is the
  statement.

## Attack 4: shared bare-namespace vocabulary and silent narrowing

- The hub vocabulary `IsBackwardChain`, `chainHeight`, `chainOffsetSum`,
  `chainProd`, `OnLattice` is defined once, in `Statement.lean`, in plain
  `namespace Collatz`; no other definition of these names exists under
  `lean/Collatz` or `lean/Audit`.
- `syracuse` and `oddPart` are defined once in `Collatz.Core.Maps`. A
  second declaration `abbrev syracuse` exists at
  `Collatz.L715.Tao.syracuse` (namespaced under `Collatz.L715.Tao`); no
  module in the L153 import closure (`Collatz.Core`, its four
  submodules, the L153 modules, the L25 Statement module) imports L715,
  and `#print Collatz.L153.syracuseEquivalence` with `pp.fullNames` shows
  `Collatz.syracuse`. No shadowing.
- `Statement.lean` imports only `Collatz.Core` and three Mathlib modules;
  the L25 Statement module is imported by `Proof.lean` only, so no
  dependency vocabulary enters the statement.
- Auxiliary definitions: `chainOffsetSum`/`chainProd` are total on junk
  inputs by ℝ-division, but every statement part carries the chain
  hypothesis, and on a chain each factor is positive. No narrowing.
- Outcome: no silent narrowing.

## Executable attacks

- ProbeA (Lean, read-only against the frozen oleans): axioms, statement
  print, explicit-coercion prints of `telescoping`, `chainOffsetSum`,
  `syracuseEquivalence`. Exit 0; outputs quoted above.
- ProbeB (Lean, Appendix B): the reviewer's own transcription of the card
  -- a chain predicate written as divisibility plus ℤ-quotient with
  explicit positivity, the offset with a genuine negative zpow, the
  lattice written out, `L ≥ 1` carried, (d) without the on-lattice
  conjunct and with `x ≠ 1` for nontriviality -- discharged from
  `Collatz.L153.claim` with definitional glue only. Also: the (b)
  annotation discharged from the sibling theorem; the missing
  fertile-to-extendable direction proved directly (four residue cases);
  `syracuse` equal to the card's formula by `rfl`; the 17-cycle height
  by `decide`; L >= 1 for the tail witnesses derived from oddness. Exit 0.
- Retained harness `evidence/verify/main.py` (run from the frozen path,
  writes nothing): 10 `[ok]` lines, `ALL LEGS PASS`, exit 0, ~1 s; leg 2
  reports 29,920 chains as the index page says.
- Harness mutants (scratch copies): M1 sign convention `+ eps` in the
  step rule -- exit 1 (leg 1 crashes with a `TypeError` on a `None`
  member; a failure, though not a clean `[FAIL]` line); M2 product
  denominator `u << (m+1)` -- 4 `[FAIL]` lines across legs 1, 2, 4,
  exit 1; M3 lattice test loosened to 2-3-5-smooth -- leg 2 dichotomy
  `[FAIL]` on `(47, 31, 2645, 1763, 1175)`, exit 1; M4 census expectation
  without the 17-cycle -- leg 3 `[FAIL]`, exit 1. Each leg has a named
  failing input.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": inapplicable (no density or measure
  statement in the card or the Lean).
- induction that presupposes termination: inapplicable (finite chains;
  no termination is assumed).
- probabilistic or averaging heuristics as proofs: inapplicable.
- circular use of a statement equivalent to the claim: pass. (d) is an
  equivalence with the cycle conjecture, stated as an iff and used to
  derive neither side.
- exceptional sets dropped from density arguments: inapplicable.
- finite verification cited as more than base-case coverage: pass. The
  search box is excluded from the statement and absent from the Lean;
  the (c) instances are stated as instances.
- convergence of a relaxed or averaged system: inapplicable.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: pass.
  (a), (b) are universally quantified and kernel-proved; (c) and the
  tails clause are existence or instance statements.
- Extremal claims audited in the claim's own units: pass. The value pins
  9/8, 2187/2048, log2 3 - 1, log2 3 - 2, 2 log2 3 - 3, 7 log2 3 - 11 are
  rendered as ℝ equalities of the card's own quantities; the harness
  checks the products as exact fractions.
- Consequence sentences are claim surfaces: pass with findings 1-3. The
  card's "in particular" consequences in (b) (fertile case, tail case,
  sterile termination) are rendered as conjuncts; the parenthetical
  annotations and convention identifications are the three findings.
- Carry hypotheses actually used: pass. The sign hypothesis is carried in
  (b) and the sterile clause; `1 ≤ L` is carried in (d); the chain
  hypothesis is carried in every universally quantified part.
- A composition inherits its unproved premises: pass. The statement
  consumes only Core definitions; the proof closure consumes L25
  (tier 2, see (e)).
- Reproducibility notes are claims: pass. The harness index says ~1 s,
  29,920 chains, exit 0 on survival; rerun matched all three. The card's
  "8,448 chains in full mode" for `evidence/main.py` was not checked
  (outside the read set).
- Verifier quotations are claims: not checked. The card's Standing prose
  characterizes an earlier review; that prose is outside this audit's
  charge and read set (see Independence).
- Verdict words spelled in full: pass. This report writes
  refutation-failed and refuted-as-stated in full.
- Certified-bracket functions fail loudly: inapplicable (exact
  arithmetic only; no brackets or caps in the statement; the harness
  census has a 200-step cap but records a hit only on an exact return,
  never a cap artifact).
- A harness leg with no failing input is decoration: pass. Mutants M1-M4
  above show each leg failing.
- A gate that reads caches: pass. The harness recomputes everything on
  each run; nothing is read from cached output.

Collatz-specific:

- 2-adic conjugacy misuse: inapplicable. The objects are integer chains
  and the integer map `syracuse`; no shift-space or 2-adic model appears.

Neighboring disciplines: correlated samples (approach vetting) does not
arise; coverage matching (evidence contract) is reflected in the
reproducibility item above.

## (c) Weakest steps of the rendering, re-derived

1. The non-root fence. Card: "non-root closed relation"; Lean: `u 0 ≠ 1`
   on a closed chain. If a closed +1 chain has u_j = 1 at any position j,
   then u_{j-1} = f_{+1}(u_j) = f_{+1}(1) = (3+1)/4 = 1, and by descent
   u_1 = 1. So `u 0 ≠ 1` holds iff the chain avoids 1 entirely, which is
   the only sensible reading of "non-root" (it also excludes the root
   traversed twice, 1 -> 1 -> 1, which is not a non-root relation). On
   the right, a nontrivial cycle of f_{+1} is a periodic orbit other than
   {1}; since 1 is a fixed point, that is exactly an odd periodic x with
   x ≠ 1, i.e. x > 1. Both fences match the card.
2. The offset argument. Card: 1 - eps 2^{-m}/u; Lean: 1 - eps/(2^m u).
   Equal for u > 0 (Appendix B, `theta_eq`). On a chain, this equals
   3 u_{i+1}/(2^{m_i} u_i) > 0, so `Real.logb` is applied to a positive
   real and the card's log2 is meant literally. The card's (a) then reads
   sum log2(3 u_{i+1}/(2^{m_i} u_i)) = L log2 3 - A + log2(u_{L+1}/u_1),
   by telescoping the u's.
3. The index shift. 1-indexed u_1..u_{L+1} to `Fin (L+1)`; the step for
   `i : Fin L` relates `u i.castSucc` (u_{i+1} in card numbering) to
   `u i.succ` (u_{i+2}) with `m i` (m_{i+1}); the offset of branch i uses
   the parent and exponent of the same step. Endpoint `Fin.last L`.
   Consistent throughout.

## (d) Strongest attack and why it failed

The strongest attack was ProbeB: writing the card statement in the
reviewer's own Lean words, deliberately different in form from the
author's (divisibility-plus-quotient chain predicate with explicit
positivity; negative zpow in the offset; `L ≥ 1` carried; (d) without the
on-lattice conjunct and with `x ≠ 1`), and then trying to discharge each
part from `Collatz.L153.claim` alone. A mismatch in a hypothesis, a
quantifier, a cast, an index or a map would have blocked the `exact`
steps. Every part closed with definitional glue (`cardChain_iff`,
`theta_eq`, `prod_eq`, `offsetSum_eq`, `lat_iff`, and one use of (b) to
recover the redundant on-lattice conjunct). The two places where `claim`
alone did not suffice are exactly findings 1 and 2, and in both the
missing sentence was proved true (finding 1 from the sibling theorem in
`Proof.lean`; finding 2 by the reviewer directly). The secondary attack,
a hunt for a competing `syracuse` or hub definition, found one namespaced
abbrev outside the import closure and nothing else.

## (e) Dependencies

Standing read from `collatz/standing.md` at `bfff36c3`, which is also the
live ledger at filing (the main checkout is at `bfff36c3`, clean):

| Claim | Standing row | Role here |
| --- | --- | --- |
| L25 | proved, tier 2, `Collatz.L25.claim` | consumed by the kernel closure (`L25.syracuse_odd`, imported by `Proof.lean`); manifest `depends: [L25]`; not consumed by `Statement.lean` |
| L133 | proved, tier 1 | listed in `depends_on`; scopes the reading (the card's Conventions say the dependencies scope the reading, not gaps in the proof); not consumed by the Lean statement or closure |
| L152 | proved, tier 1 | same as L133 |
| L153 | proved, tier 2, `Collatz.L153.claim` | the subject |

No cited claim carries a `stale` mark (the table's only stale rows are
L302 and L303). No tier-0 citation. No pending grade among the
dependencies. The Lean statement itself depends only on Core
definitions, which were read and found to match the card's map.

## Findings

1. Minor; not load-bearing. The card's (b) parenthetical "(necessarily
   a = v3(u_{L+1}))" is not a conjunct of `Collatz.L153.statement`. It is
   delivered by the sibling theorem
   `Collatz.IsBackwardChain.tail_exponent_eq_padicValNat`
   (`Proof.lean` line 292) under `¬ 3 ∣ u 0`, supplied for L >= 1 by
   `three_not_dvd_head` (line 130), and pinned in `Fidelity.lean` lines
   186-194; `Statement.lean` lines 51-55 document the choice to treat it
   as an annotation. The sentence is true (the reviewer discharged it in
   Appendix B, `card_b_annotation`) and kernel-checked in the same
   module, but a reader who counts the parenthetical as part of the
   whole statement will find it outside the named declaration.
2. Minor; not load-bearing. The card's (b) gloss "(3 does not divide
   u_{L+1}, equivalently the chain is extendable)" asserts fertile iff
   extendable. The Lean renders only sterile implies not extendable
   (`sterileEndpoint`); the direction fertile implies extendable is
   rendered nowhere in the L153 folder. It is true: for odd v with
   3 not dividing v, choose k in {1, 2} with 2^k v congruent to eps mod 3
   (four residue cases) and w = (2^k v - eps)/3, which is a positive odd
   integer. Proved by the reviewer in Appendix B (`fertile_extendable`).
3. Minor; not load-bearing. The convention sentences "m_i is determined:
   m_i = v2(3 u_{i+1} + eps)", "chains are exactly the orbits of the
   forward odd map f_eps", and "closed chains are exactly the cycles of
   f_eps" are not rendered as statements. For eps = +1 the chain-to-orbit
   direction exists as helper theorems (`syracuse_succ`,
   `syracuse_iterate`) and both directions are used inside (d)'s proof;
   for eps = -1 there is no core map and the -1 relations are rendered
   as closed-chain facts with their exact values, so "17-cycle" is a
   name, not a rendered cycle statement. All three sentences are
   definitional identifications; the determined-exponent sentence
   follows in one line from the step equation and oddness (2^{m} u_i is
   the exact power of 2 times an odd number).
4. Informational; not a defect. Documented widenings make the Lean
   theorem stronger than the card: (a) holds for every integer eps and
   for L = 0; (b) admits L = 0; the sterile clause admits any natural v;
   (d) carries a redundant on-lattice conjunct; the tails clause does not
   carry L >= 1 but implies it. None weakens the card.

No finding is a mismatch in a hypothesis, quantifier, constant, index,
domain, map or definition. No finding disproves any card sentence.

## Verdict

**refutation-failed.** The Lean declaration `Collatz.L153.claim` has type
`Collatz.L153.statement`, which renders the card's clauses (a), (b)
(dichotomy, fertile case, tail case, sterile termination), (c) (all five
displayed relations with their exact value pins), (d) (the equivalence
only, against the core `syracuse`), and the closing both-signs tails
sentence faithfully, with the conventions matching and no strengthening
of hypotheses or weakening of conclusions. Its axiom set is `propext`,
`Classical.choice`, `Quot.sound`. The three parenthetical or
convention-level sentences the named declaration omits (findings 1-3)
are true, two of them kernel-checked in the same module or by the
reviewer, and none affects the mathematics the clauses assert; whether
their omission from the named declaration meets the tier-2 letter of
"whole statement" is a judgment for the grader, and this report records
the exact gap.

## Limitations

- This audit checks the statement's fidelity, not the proof's
  correctness; proof bodies were not read. The kernel's acceptance is
  taken from the compiled oleans and the manifest.
- The clean-checkout Lean gate (`lake build`, `lake exe audit --check`)
  was not run by the reviewer; the probes used the main checkout's
  previously compiled oleans at the same commit with sources verified
  identical by `git diff`. The reviewer cannot independently confirm from
  those oleans alone that they were compiled from these bytes; the
  promotion's non-author clean gate covers that.
- `evidence/main.py` and `_proof.md` were not read or run; the card's
  "8,448 chains" line is unchecked here.
- The Standing prose and the earlier review it describes were not
  assessed; verifier quotations on the card are outside this report.
- The reviewer's probe files live in ignored scratch; Appendix B
  reproduces ProbeB in full so the reasoning is durable, but it is not
  committed under `evidence/verify/`.

## Independence facts

- Fresh context; role and model only: fresh-context session, Claude
  Fable 5.1.
- Read only the allowed set plus the two disclosed overruns (the card's
  body sections printed with the statement; one name-restricted grep and
  one namespace-line check to classify a competing `syracuse` abbrev).
- No messages sent or received during the review; no delegation; no
  subagents; no writes under either checkout.
- Frozen subject unchanged at filing: `bfff36c3` resolves; live and
  frozen standing coincide.

## Appendix A: ProbeA key output (frozen module, `pp.fullNames`)

```
'Collatz.L153.claim' depends on axioms: [propext, Classical.choice, Quot.sound]
Collatz.L153.claim : Collatz.L153.statement
def Collatz.L153.statement : Prop :=
Collatz.L153.telescoping ∧ Collatz.L153.latticeDichotomy ∧ Collatz.L153.sterileEndpoint ∧
  Collatz.L153.explicitRelations ∧ Collatz.L153.syracuseEquivalence ∧ Collatz.L153.threePowerTailsBothSigns
def Collatz.L153.syracuseEquivalence : Prop :=
(∃ L u m, 1 ≤ L ∧ Collatz.IsBackwardChain 1 u m ∧ u (Fin.last L) = u 0 ∧ u 0 ≠ 1 ∧
    Collatz.OnLattice (Collatz.chainOffsetSum 1 u m)) ↔
  ∃ x, Odd x ∧ 1 < x ∧ ∃ p, 1 ≤ p ∧ Collatz.syracuse^[p] x = x
def Collatz.syracuse : ℕ → ℕ := fun n => Collatz.oddPart (3 * n + 1)
def Collatz.oddPart : ℕ → ℕ := fun n => n / 2 ^ padicValNat 2 n
```

## Appendix B: ProbeB.lean (reviewer's transcription, exit 0 against the frozen build)

```lean
/- Reviewer's independent transcription of the L153 card statement,
discharged from the frozen `Collatz.L153.claim`.  Any type mismatch
between the card (as the reviewer reads it) and the Lean statement
would surface here as an elaboration error. -/
import Collatz.G2Divergence.L153_OffsetSumTelescope.Proof

open Collatz

namespace Reviewer

/-- Card conventions, transcribed by the reviewer: odd POSITIVE
integers, m_i ≥ 1, `u_{i+1} = (2^{m_i} u_i − eps)/3` with integrality
stated as an explicit divisibility plus an ℤ-quotient equation. -/
def CardChain (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) : Prop :=
  (∀ i, Odd (u i) ∧ 0 < u i) ∧ (∀ i, 1 ≤ m i) ∧
    ∀ i : Fin L,
      (3 : ℤ) ∣ ((2 : ℤ) ^ m i * (u i.castSucc : ℤ) - eps) ∧
      (u i.succ : ℤ) = ((2 : ℤ) ^ m i * (u i.castSucc : ℤ) - eps) / 3

theorem cardChain_iff (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) :
    CardChain eps L u m ↔ IsBackwardChain eps u m := by
  unfold CardChain IsBackwardChain
  constructor
  · rintro ⟨h1, h2, h3⟩
    refine ⟨fun i => (h1 i).1, h2, fun i => ?_⟩
    obtain ⟨⟨w, hw⟩, hq⟩ := h3 i
    rw [hq, hw, Int.mul_ediv_cancel_left w (by norm_num)]
  · rintro ⟨h1, h2, h3⟩
    refine ⟨fun i => ⟨h1 i, ?_⟩, h2, fun i => ?_⟩
    · rcases h1 i with ⟨k, hk⟩; omega
    · have h := h3 i
      refine ⟨⟨(u i.succ : ℤ), h.symm⟩, ?_⟩
      rw [← h, Int.mul_ediv_cancel_left _ (by norm_num)]

/-- Card offset `theta_eps(u, m) = log2(1 − eps 2^(−m)/u)`, with the
negative power written as a genuine zpow. -/
noncomputable def theta (eps : ℤ) (uu mm : ℕ) : ℝ :=
  Real.logb 2 (1 - (eps : ℝ) * (2 : ℝ) ^ (-(mm : ℤ)) / (uu : ℝ))

theorem theta_eq (eps : ℤ) (uu mm : ℕ) (hu : 0 < uu) :
    theta eps uu mm = Real.logb 2 (1 - (eps : ℝ) / (2 ^ mm * (uu : ℝ))) := by
  unfold theta
  have huR : (uu : ℝ) ≠ 0 := by positivity
  have h2 : ((2 : ℝ) ^ mm) ≠ 0 := by positivity
  rw [zpow_neg, zpow_natCast]
  congr 1
  field_simp

/-- Card lattice: `Z + Z log2 3`. -/
def Lat (x : ℝ) : Prop := ∃ s t : ℤ, x = (s : ℝ) + (t : ℝ) * Real.logb 2 3

theorem lat_iff (x : ℝ) : Lat x ↔ OnLattice x := Iff.rfl

theorem offsetSum_eq (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ)
    (hc : CardChain eps L u m) :
    (∑ i : Fin L, theta eps (u i.castSucc) (m i)) = chainOffsetSum eps u m := by
  unfold chainOffsetSum
  refine Finset.sum_congr rfl fun i _ => theta_eq _ _ _ (hc.1 _).2

theorem prod_eq (eps : ℤ) (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ)
    (hc : CardChain eps L u m) :
    (∏ i : Fin L, (1 - (eps : ℝ) * (2 : ℝ) ^ (-(m i : ℤ)) / (u i.castSucc : ℝ)))
      = chainProd eps u m := by
  unfold chainProd
  refine Finset.prod_congr rfl fun i _ => ?_
  have huR : ((u i.castSucc : ℕ) : ℝ) ≠ 0 := by have := (hc.1 i.castSucc).2; positivity
  have h2 : ((2 : ℝ) ^ (m i)) ≠ 0 := by positivity
  rw [zpow_neg, zpow_natCast]
  field_simp

/-! ### (a) as the reviewer reads the card: L ≥ 1, product AND offset form -/
theorem card_a (eps : ℤ) (L : ℕ) (_hL : 1 ≤ L) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ)
    (hc : CardChain eps L u m) :
    (∏ i : Fin L, (1 - (eps : ℝ) * (2 : ℝ) ^ (-(m i : ℤ)) / (u i.castSucc : ℝ)))
        = (3 : ℝ) ^ L * (u (Fin.last L) : ℝ) / ((2 : ℝ) ^ (∑ i, m i) * (u 0 : ℝ)) ∧
    (∑ i : Fin L, theta eps (u i.castSucc) (m i))
        = (L : ℝ) * Real.logb 2 3 - ((∑ i, m i : ℕ) : ℝ)
            + Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ)) := by
  have h := Collatz.L153.claim.1 eps L u m ((cardChain_iff _ _ _ _).mp hc)
  rw [prod_eq _ _ _ _ hc, offsetSum_eq _ _ _ _ hc]
  exact h

/-! ### (b) as the reviewer reads the card -/
theorem card_b (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (_hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) (hc : CardChain eps L u m) :
    (Lat (∑ i : Fin L, theta eps (u i.castSucc) (m i)) ↔
        ∃ a : ℕ, u (Fin.last L) = 3 ^ a * u 0) ∧
    (¬ 3 ∣ u (Fin.last L) →
        (Lat (∑ i : Fin L, theta eps (u i.castSucc) (m i)) ↔ u (Fin.last L) = u 0)) ∧
    ((Lat (∑ i : Fin L, theta eps (u i.castSucc) (m i)) ∧ u (Fin.last L) ≠ u 0) ↔
        ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0) := by
  have h := Collatz.L153.claim.2.1 eps L u m heps ((cardChain_iff _ _ _ _).mp hc)
  rw [offsetSum_eq _ _ _ _ hc]
  exact h

/-- Card's parenthetical "(necessarily a = v3(u_{L+1}))": NOT a
conjunct of `claim`; discharged from the sibling theorem in
Proof.lean, which needs `3 ∤ u_1`, itself needing `L ≥ 1`. -/
theorem card_b_annotation (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) (hc : CardChain eps L u m)
    (a : ℕ) (ha : u (Fin.last L) = 3 ^ a * u 0) :
    a = padicValNat 3 (u (Fin.last L)) := by
  have hc' := (cardChain_iff _ _ _ _).mp hc
  exact hc'.tail_exponent_eq_padicValNat (hc'.three_not_dvd_head heps (by omega)) ha

/-- Sterile endpoint, card wording: no backward step leaves a multiple of 3. -/
theorem card_sterile (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (v : ℕ) (h3 : 3 ∣ v) :
    ¬ ∃ (w k : ℕ), Odd w ∧ 1 ≤ k ∧ 3 * (w : ℤ) = 2 ^ k * (v : ℤ) - eps :=
  Collatz.L153.claim.2.2.1 eps heps v h3

/-- Card's "(equivalently the chain is extendable)": the direction
fertile → extendable is NOT rendered by `claim`; the reviewer proves
it here directly to establish that the omission is of a true sentence. -/
theorem fertile_extendable (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (v : ℕ)
    (hv : Odd v) (h3 : ¬ 3 ∣ v) :
    ∃ (w k : ℕ), Odd w ∧ 1 ≤ k ∧ 3 * (w : ℤ) = 2 ^ k * (v : ℤ) - eps := by
  have hv' := Nat.odd_iff.mp hv
  have hmod : v % 3 = 1 ∨ v % 3 = 2 := by omega
  rcases heps with rfl | rfl <;> rcases hmod with h | h
  · -- eps = 1, v ≡ 1: k = 2, 3w = 4v − 1
    refine ⟨(4 * v - 1) / 3, 2, ?_, by norm_num, ?_⟩
    · rw [Nat.odd_iff]; omega
    · have : (3 : ℤ) * (((4 * v - 1) / 3 : ℕ) : ℤ) = 4 * (v : ℤ) - 1 := by
        have hpos : 1 ≤ 4 * v := by omega
        have hcast : (((4 * v - 1) / 3 : ℕ) : ℤ) = ((4 * v - 1 : ℕ) : ℤ) / 3 := by
          push_cast; rfl
        rw [hcast, Nat.cast_sub hpos]; push_cast; omega
      simpa using this
  · -- eps = 1, v ≡ 2: k = 1, 3w = 2v − 1
    refine ⟨(2 * v - 1) / 3, 1, ?_, le_rfl, ?_⟩
    · rw [Nat.odd_iff]; omega
    · have hpos : 1 ≤ 2 * v := by omega
      have hcast : (((2 * v - 1) / 3 : ℕ) : ℤ) = ((2 * v - 1 : ℕ) : ℤ) / 3 := by
        push_cast; rfl
      rw [hcast, Nat.cast_sub hpos]; push_cast; omega
  · -- eps = −1, v ≡ 1: k = 1, 3w = 2v + 1
    refine ⟨(2 * v + 1) / 3, 1, ?_, le_rfl, ?_⟩
    · rw [Nat.odd_iff]; omega
    · push_cast; omega
  · -- eps = −1, v ≡ 2: k = 2, 3w = 4v + 1
    refine ⟨(4 * v + 1) / 3, 2, ?_, by norm_num, ?_⟩
    · rw [Nat.odd_iff]; omega
    · push_cast; omega

/-! ### (c) the explicit relations, in the reviewer's chain predicate -/
theorem card_c_fiveSeven :
    CardChain (-1) 2 ![5, 7, 5] ![2, 1] ∧
      (![5, 7, 5] : Fin 3 → ℕ) (Fin.last 2) = (![5, 7, 5] : Fin 3 → ℕ) 0 ∧
      (∏ i : Fin 2, (1 - ((-1 : ℤ) : ℝ) * (2 : ℝ) ^ (-((![2, 1] : Fin 2 → ℕ) i : ℤ))
          / ((![5, 7, 5] : Fin 3 → ℕ) i.castSucc : ℝ))) = 9 / 8 ∧
      (∑ i : Fin 2, theta (-1) ((![5, 7, 5] : Fin 3 → ℕ) i.castSucc) ((![2, 1] : Fin 2 → ℕ) i))
          = 2 * Real.logb 2 3 - 3 := by
  obtain ⟨h1, h2, h3, h4⟩ := Collatz.L153.claim.2.2.2.1.2.2.1
  have hc : CardChain (-1) 2 ![5, 7, 5] ![2, 1] := (cardChain_iff _ _ _ _).mpr h1
  refine ⟨hc, h2, ?_, ?_⟩
  · rw [prod_eq _ _ _ _ hc]; exact h3
  · rw [offsetSum_eq _ _ _ _ hc]; exact h4

theorem card_c_seventeen :
    CardChain (-1) 7 ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] ∧
      (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) (Fin.last 7) =
        (![17, 91, 61, 41, 55, 37, 25, 17] : Fin 8 → ℕ) 0 ∧
      chainProd (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1] = 2187 / 2048 ∧
      chainOffsetSum (-1) ![17, 91, 61, 41, 55, 37, 25, 17] ![4, 1, 1, 2, 1, 1, 1]
        = 7 * Real.logb 2 3 - 11 := by
  obtain ⟨h1, h2, h3, h4⟩ := Collatz.L153.claim.2.2.2.1.2.2.2.1
  exact ⟨(cardChain_iff _ _ _ _).mpr h1, h2, h3, h4⟩

/-- Reviewer recomputation of the 17-cycle heights and the height A = 11. -/
example : (∑ i : Fin 7, (![4, 1, 1, 2, 1, 1, 1] : Fin 7 → ℕ) i) = 11 := by decide

theorem card_c_roots :
    (CardChain (-1) 1 ![1, 1] ![1] ∧ chainOffsetSum (-1) ![1, 1] ![1] = Real.logb 2 3 - 1) ∧
    (CardChain 1 1 ![1, 1] ![2] ∧ chainOffsetSum 1 ![1, 1] ![2] = Real.logb 2 3 - 2) := by
  obtain ⟨hn1, -, hn3⟩ := Collatz.L153.claim.2.2.2.1.1
  obtain ⟨hp1, -, hp3⟩ := Collatz.L153.claim.2.2.2.1.2.1
  exact ⟨⟨(cardChain_iff _ _ _ _).mpr hn1, hn3⟩, ⟨(cardChain_iff _ _ _ _).mpr hp1, hp3⟩⟩

theorem card_c_collision :
    CardChain (-1) 1 ![1, 3] ![3] ∧ (![1, 3] : Fin 2 → ℕ) (Fin.last 1) ≠ (![1, 3] : Fin 2 → ℕ) 0 ∧
      chainProd (-1) ![1, 3] ![3] = chainProd (-1) ![5, 7, 5] ![2, 1] := by
  obtain ⟨h1, h2, h3⟩ := Collatz.L153.claim.2.2.2.1.2.2.2.2
  obtain ⟨-, -, h3', -⟩ := Collatz.L153.claim.2.2.2.1.2.2.1
  exact ⟨(cardChain_iff _ _ _ _).mpr h1, h2, by rw [h3, h3']⟩

/-! ### (d) as the reviewer reads the card: closed non-root +1 relation
(no on-lattice conjunct: closed chains are on-lattice by (b)) iff a
nontrivial syracuse cycle (odd x ≠ 1). -/
theorem card_d :
    (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
        1 ≤ L ∧ CardChain 1 L u m ∧ u (Fin.last L) = u 0 ∧ u 0 ≠ 1) ↔
      ∃ x : ℕ, Odd x ∧ x ≠ 1 ∧ ∃ p : ℕ, 1 ≤ p ∧ Collatz.syracuse^[p] x = x := by
  have h := Collatz.L153.claim.2.2.2.2.1
  constructor
  · rintro ⟨L, u, m, hL, hc, hcl, hr⟩
    have hc' := (cardChain_iff _ _ _ _).mp hc
    have hlat : OnLattice (chainOffsetSum 1 u m) :=
      (Collatz.L153.claim.2.1 1 L u m (Or.inl rfl) hc').1.mpr ⟨0, by simpa using hcl⟩
    obtain ⟨x, hx, hx1, p, hp, hpx⟩ := h.mp ⟨L, u, m, hL, hc', hcl, hr, hlat⟩
    exact ⟨x, hx, by omega, p, hp, hpx⟩
  · rintro ⟨x, hx, hx1, p, hp, hpx⟩
    have hx1' : 1 < x := by rcases hx with ⟨k, hk⟩; omega
    obtain ⟨L, u, m, hL, hc', hcl, hr, -⟩ := h.mpr ⟨x, hx, hx1', p, hp, hpx⟩
    exact ⟨L, u, m, hL, (cardChain_iff _ _ _ _).mpr hc', hcl, hr⟩

/-- The core map is the card's `f_{+1}(w) = (3w+1)/2^{v2(3w+1)}`. -/
theorem syracuse_is_card_map (n : ℕ) :
    Collatz.syracuse n = (3 * n + 1) / 2 ^ padicValNat 2 (3 * n + 1) := rfl

/-- The trivial cycle really is {1}: 1 is a fixed point. -/
example : Collatz.syracuse 1 = 1 := by
  have h := Collatz.L153.posRoot_isChain.syracuse_succ 0
  exact h

/-- Closing sentence: 3-power tails on both signs. -/
theorem card_tails :
    (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ), 1 ≤ L ∧
        CardChain 1 L u m ∧ ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0) ∧
    (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ), 1 ≤ L ∧
        CardChain (-1) L u m ∧ ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0) := by
  obtain ⟨⟨L1, u1, m1, hc1, ha1⟩, ⟨L2, u2, m2, hc2, ha2⟩⟩ := Collatz.L153.claim.2.2.2.2.2
  refine ⟨⟨L1, u1, m1, ?_, (cardChain_iff _ _ _ _).mpr hc1, ha1⟩,
          ⟨L2, u2, m2, ?_, (cardChain_iff _ _ _ _).mpr hc2, ha2⟩⟩
  · -- L1 ≥ 1 is not carried by `claim`; derive: an L = 0 chain has u_last = u_0,
    -- so 3^a * u0 = u0 with a ≥ 1 forces u0 = 0, contradicting oddness.
    rcases Nat.eq_zero_or_pos L1 with h0 | hpos
    · exfalso; subst h0
      obtain ⟨a, ha, he⟩ := ha1
      have hodd := hc1.1 0
      rw [show (Fin.last 0 : Fin 1) = 0 from rfl] at he
      have h3 : 3 ≤ 3 ^ a := by
        calc 3 = 3 ^ 1 := by norm_num
          _ ≤ 3 ^ a := Nat.pow_le_pow_right (by norm_num) ha
      rcases hodd with ⟨k, hk⟩
      nlinarith
    · exact hpos
  · rcases Nat.eq_zero_or_pos L2 with h0 | hpos
    · exfalso; subst h0
      obtain ⟨a, ha, he⟩ := ha2
      have hodd := hc2.1 0
      rw [show (Fin.last 0 : Fin 1) = 0 from rfl] at he
      have h3 : 3 ≤ 3 ^ a := by
        calc 3 = 3 ^ 1 := by norm_num
          _ ≤ 3 ^ a := Nat.pow_le_pow_right (by norm_num) ha
      rcases hodd with ⟨k, hk⟩
      nlinarith
    · exact hpos

end Reviewer
```
