---
name: theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/grade
title: "Grade: L153 whole-statement fidelity audit (`Collatz.L153.claim`)"
desc: "Grade of the L153 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence and the grader's own mathematical check; grade PASS, tier 2 asserted conditional on the non-author clean gate, naming the three statement sentences outside the named declaration and the filing conditions."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Grade: L153 whole-statement fidelity audit (`Collatz.L153.claim`)

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this
assignment, the law pages, the report, and the frozen subject.

- Report graded:
  `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/report.md`
  (779 lines, verdict **refutation-failed**, findings 1-4).
- Subject: revision `bfff36c3` (`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`),
  read from a read-only checkout at that commit (HEAD
  confirmed by `git rev-parse`, tree clean). Paths:
  `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_index.md`
  (the `statement:` field, lines 15-59, with its in-statement
  conventions);
  `lean/Collatz/G2Divergence/L153_OffsetSumTelescope/{Statement,Proof,Fidelity}.lean`;
  `lean/Collatz/Core.lean`, `lean/Collatz/Core/Maps.lean` (lines 1-90);
  `lean/Manifest.json` (L153 entry); `collatz/standing.md`;
  `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/{_index.md,main.py}`.
  Lean identity confirmed: `lean/` subtree `d700c72a23bd29d940896ca10852f6a16a55ec95`,
  L153 folder tree `84dcfdc265dc228e561494c54324a340e1786958`,
  toolchain `leanprover/lean4:v4.32.0-rc1`.

## Grade: PASS

## Tier asserted: 2, conditional

Under `wiki/anatomy.md` 'Tiers', the kernel proof (`Collatz.L153.claim`,
axioms `propext`, `Classical.choice`, `Quot.sound`, manifest-listed)
plus this passing whole-statement fidelity audit warrant tier 2,
**provided** the clean-checkout Lean gate (`lake build` and
`lake exe audit --check` from a fresh clone at the filing revision) is
run by a non-author at promotion. Neither the reviewer nor this grader
ran that gate; both used the main checkout's compiled oleans read-only.
The remaining conditions are listed at the end.

## 1. Contract check (every required part present)

- **Subject block**: present. Reviewer role and model, assignment scope
  (type of `Collatz.L153.claim` against the card `statement:` field),
  frozen revision (short and full), Lean identity (subtree, folder tree,
  toolchain, manifest declarations, `depends: [L25]`, axioms), the read
  set with per-file depth, an explicit not-read list, independent
  reasoning and code locations, rerun instructions. Every identity fact
  I re-derived (`git rev-parse bfff36c3:lean`, `...:lean/Collatz/G2Divergence/L153_OffsetSumTelescope`,
  `lean/lean-toolchain`, the manifest entry, the cited line numbers
  `Proof.lean` 130, 292, 606-622 and `Fidelity.lean` 186-194,
  `Statement.lean` 51-55) matches.
- **Independence section**: present, with two disclosed overruns
  (ruled on in section 2).
- **(a) Restatement**: present; quantifiers, L >= 1, oddness and
  positivity, m_i >= 1, integrality, both signs, the offset, lattice,
  closed and fertile conventions, all four clauses, the scope sentence
  and the closing sentence are preserved.
- **(b) Checklist verdicts**: item-by-item over all seven canonical
  failure modes, all twelve named patterns, the Collatz-specific 2-adic
  item, and the two neighboring disciplines. No silent item. "Verifier
  quotations are claims" is marked "not checked" with the reason (the
  Standing prose is outside this audit's charge and read set); that is
  an explicit marking, and section 6 below turns the card's verifier
  quotation into a filing condition.
- **(c) Weakest steps**: three, re-derived (non-root fence, the offset
  argument's positivity, the index shift).
- **(d) Strongest attack**: the reviewer's own Lean transcription of the
  card discharged from `claim` (Appendix B), plus the shadowing hunt.
- **(e) Dependencies**: L25 (tier 2, kernel closure), L133 and L152
  (tier 1, `depends_on`, scoping only), no stale marks, frozen reading
  equal to live reading at filing. Confirmed against `collatz/standing.md`
  at `bfff36c3` (stale rows: L302, L303 only).
- **Numbered findings**: 1-4, each with exact locations.
- **Verdict**: refutation-failed, spelled in full.
- **Limitations**: present (proof bodies not read; clean gate not run;
  `evidence/main.py` and `_proof.md` not read; Standing prose not
  assessed; probes in scratch, reproduced in Appendix B).
- **Independence facts**: present.

No contract part is missing. The report is not void.

## 2. Independence check

- Reviewer identified by role and model only; no person, seat, session
  or harness name appears.
- No delegation, no subagents, no messages sent or received, no writes
  under either checkout: stated in the report and consistent with its
  content.
- Disclosed overrun 1: printing the card showed its body sections
  (Significance, Conventions, Honesty, How to verify, Area frame,
  Standing, Roadmap) beyond the `statement:` field. Ruling: this is the
  committed body of the frozen subject page, not material on the
  contract's exclusion list (private plans, memory, motivating narrative,
  sibling verdicts, unrelated approach information). The Standing prose
  does assert that the Lean "renders the whole statement faithfully",
  which is verification content about the subject; the report shows no
  deference to it: findings 1-3 record exactly the sentences the named
  declaration omits, which the Standing prose denies exist. Nothing in
  the mapping table, ProbeB, or the findings could only have come from
  the body sections (the Honesty section's +1 tail witnesses are not
  used; the report's tail reasoning uses `claim`'s own witnesses).
  Independence stands.
- Disclosed overrun 2: a name-restricted `grep` for the hub declaration
  names and one namespace/import header check of an L715 module, done
  to classify a competing `syracuse` abbrev. Ruling: a targeted
  shadowing check, not a broad search; it exposed declaration names
  and an import line, no verdicts and no L153 content. Acceptable.
- No content in the report requires excluded material: every cited
  line number, definition, standing row and harness figure resolves
  from the allowed set at `bfff36c3`.

## 3. Mathematical check (grader's own)

I re-mapped every hypothesis and conclusion of `Collatz.L153.claim`
against the card statement from the printed definitions (my probe, not
the reviewer's), then reran the executable checks.

Hypotheses. `IsBackwardChain eps u m` is `∀ i, Odd (u i)`,
`∀ i, 1 ≤ m i`, `∀ i : Fin L, 3 * u(i.succ) = 2 ^ m i * u(i.castSucc) - eps`
over ℤ with `u : Fin (L+1) → ℕ`. That is the card's chain: L+1 odd
positive members (ℕ-oddness forces `u i ≥ 1`), m_i >= 1, and
u_{i+1} = (2^{m_i} u_i - eps)/3 with integrality (the quotient is `u
i.succ : ℕ`). `u 0` is u_1, `u (Fin.last L)` is u_{L+1}, and the
offset of step i uses the parent `u i.castSucc` with `m i`, so the
index shift is consistent. The sign hypothesis `eps = 1 ∨ eps = -1` is
carried in (b) and the sterile clause; (a) holds for free `eps` and
(a), (b) admit L = 0. I checked the widenings are true: for L = 0 the
empty product is 1 = 3^0 u_1/(2^0 u_1), `OnLattice 0` holds with
s = t = 0, and `∃ a ≥ 1, u_1 = 3^a u_1` is false for odd u_1; for free
eps each factor equals 3 u_{i+1}/(2^{m_i} u_i) > 0 by the step
equation, so the log is never taken of a non-positive real.

Conclusions. (a) `chainProd = 3^L * u_last / (2^A * u_1)` and
`chainOffsetSum = L * logb 2 3 - A + logb 2 (u_last / u_1)` in ℝ, with
`chainProd = ∏ (1 - eps / (2^m_i * u_i))` and `1 - eps 2^{-m}/u =
1 - eps/(2^m u)`: the card's (a), both forms asserted. (b)
`OnLattice ↔ ∃ a : ℕ, u_last = 3^a * u_1`; `¬ 3 ∣ u_last → (OnLattice ↔
u_last = u_1)`; `(OnLattice ∧ u_last ≠ u_1) ↔ ∃ a, 1 ≤ a ∧ u_last =
3^a * u_1`: the dichotomy, fertile case, and tail case with a >= 0 and
a >= 1 exactly as the card. `sterileEndpoint`: `3 ∣ v → ¬∃ w k, Odd w ∧
1 ≤ k ∧ 3 w = 2^k v - eps`: "no backward step leaves a multiple of 3",
with v unrestricted (harmless, since 2^k v ≡ 0 and eps ≢ 0 mod 3). (c)
I recomputed each displayed relation by hand: 3·1 = 2 + 1 and log2(3/2)
= log2 3 - 1; 3·1 = 4 - 1 and log2(3/4) = log2 3 - 2; 3·7 = 20 + 1,
3·5 = 14 + 1, (21/20)(15/14) = 9/8, offset 2 log2 3 - 3; the 17-cycle
steps 273, 183, 123, 165, 111, 75, 51 each divisible by 3 giving 91, 61,
41, 55, 37, 25, 17, heights 4,1,1,2,1,1,1 in the card's order, A = 11,
product 3^7·17/(2^11·17) = 2187/2048, offset 7 log2 3 - 11; 3·3 = 8 + 1
and 1 + 1/8 = 9/8 for the non-closed tail 1 -> 3. All match the Lean
literals. (d) `(∃ L u m, 1 ≤ L ∧ IsBackwardChain 1 u m ∧ u_last = u_1 ∧
u_1 ≠ 1 ∧ OnLattice ...) ↔ ∃ x, Odd x ∧ 1 < x ∧ ∃ p, 1 ≤ p ∧
syracuse^[p] x = x`. `Collatz.syracuse n = oddPart (3n+1)` and
`oddPart n = n / 2^padicValNat 2 n` (Core/Maps.lean), which is the
card's f_{+1}(w) = (3w+1)/2^{v2(3w+1)}; not `collatzT` or `collatzC`.
The non-root fence `u 0 ≠ 1` is right: on a closed +1 chain,
u_{L+1} = u_1 = 1 forces every member to 1 by f_{+1}(1) = 1 read down
the chain, so `u 0 ≠ 1` is exactly "avoids the root". `1 < x` is
`x ≠ 1` for odd x : ℕ, and a periodic odd x > 1 lies on a cycle other
than {1} because 1 is a fixed point. The `OnLattice` conjunct is
redundant by (b), as the card itself says. Closing sentence:
`threePowerTailsBothSigns` gives a +1 and a -1 chain with
u_last = 3^a u_1, a >= 1; L >= 1 is not carried but follows (L = 0
would force 3^a u_1 = u_1 with odd u_1).

Executable checks (grader's, read-only against the main checkout's
oleans at `bfff36c3`, sources identical to the frozen worktree by
`git diff`):

- My own probe (`#print axioms`, `#check`, `#print` of every statement
  part and hub definition): `'Collatz.L153.claim' depends on axioms:
  [propext, Classical.choice, Quot.sound]`; `Collatz.L153.claim :
  Collatz.L153.statement`; the printed definitions are the ones mapped
  above. Exit 0.
- The reviewer's Appendix B (`ProbeB.lean`), extracted verbatim from the
  report (249 lines) and compiled against the frozen build: exit 0. The
  reviewer's strongest attack is real and its record is durable.
- `python3 collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/main.py`
  from the frozen checkout: 10 `[ok]` lines, leg 2 on 29,920 chains,
  `ALL LEGS PASS`, exit 0, 0.7 s, working tree still clean.
- `grep` over the three L153 modules for `sorry`, `native_decide`,
  `axiom`, `unsafe`, `implemented_by`, `extern`: no hits.
- `Proof.lean` line 606 `theorem claim : statement :=` assembles exactly
  the six named parts; `L25.syracuse_odd` is consumed at line 409.

## 4. The three omissions and the "whole statement" reading

The named declaration renders every clause of the statement's "Claim:"
body -- (a), (b) with its dichotomy, fertile case, tail case and sterile
termination, all five displayed relations of (c) with their exact value
pins, (d) as an equivalence against the core map, and the closing
both-signs sentence -- with matching quantifiers, hypotheses, constants,
indices, domains and map, and no hypothesis strengthened or conclusion
weakened. Three sentences of the statement field are not conjuncts of
`Collatz.L153.statement`:

1. The (b) annotation "(necessarily a = v3(u_{L+1}))". Kernel-proved in
   the same module as `Collatz.IsBackwardChain.tail_exponent_eq_padicValNat`
   (`Proof.lean` 292) under `¬ 3 ∣ u 0`, which `three_not_dvd_head`
   (line 130) gives for L >= 1; the combination under `1 ≤ L` is
   kernel-checked as the `Fidelity.lean` pin at lines 186-194. I checked
   the mathematics: v3(3^a u_1) = a + v3(u_1) and 3 ∤ u_1 for any chain
   with a step, since otherwise 3 | eps.
2. The gloss "equivalently the chain is extendable" on "fertile". Only
   extendable => fertile is rendered (`sterileEndpoint`). The converse is
   true by the four residue cases the reviewer proved in Appendix B; I
   rechecked them (eps = 1: k = 2 for v ≡ 1, k = 1 for v ≡ 2; eps = -1:
   k = 1 for v ≡ 1, k = 2 for v ≡ 2; each quotient odd).
3. The convention remarks "m_i is determined", "chains are exactly the
   orbits of f_eps", "closed chains are exactly the cycles of f_eps".
   Definitional identifications in the preamble before "Claim:"; the
   eps = +1 instance is what (d) exercises against `syracuse`.

Grader's reading: sentence 1 identifies the existential witness of a
rendered clause, sentence 2 glosses a defined term, and sentence 3
identifies the defined objects with the dynamics; none is a claim
clause, each is true, and the one with independent mathematical
content (sentence 1) is kernel-checked in the same module folder. I
therefore judge `Collatz.L153.claim` a faithful whole-statement
rendering under the tier law, with the exact scope of the named
declaration to be disclosed on the card (condition 2). The alternative
reading -- that the letter of "whole statement" requires the three
sentences inside the named declaration, making this a partial kernel
warrant that leaves the claim at its evidence-earned tier 1 -- is
recorded here so a maintainer can apply it instead; nothing in the
report or the subject is false under either reading.

## 5. Dependency standing at grading

Live ledger at grading is `bfff36c3` (main checkout at the same commit,
clean). L25: proved, tier 2, `Collatz.L25.claim`, consumed by the kernel
closure only; L133, L152: proved, tier 1, `depends_on` scoping only, not
consumed by the statement or the closure; no `stale` mark on any of
them; no pending grade. (e) is satisfied under the current reading,
which equals the frozen reading.

## 6. Conditions

1. **Clean gate.** A non-author runs `lake build` and
   `lake exe audit --check` from a clean checkout at the filing revision
   before the tier-2 standing is filed, and the record says so. If the
   filing revision is not `bfff36c3`, `git diff bfff36c3 HEAD --
   lean/Collatz/G2Divergence/L153_OffsetSumTelescope lean/Collatz/Core
   lean/Collatz/Core.lean collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_index.md`
   must be empty on the statement field and the Lean subject, or a new
   audit is needed.
2. **Scope disclosure.** The card's Standing prose names the three
   sentences outside the named declaration: sentence 1 delivered by the
   sibling kernel theorem `Collatz.IsBackwardChain.tail_exponent_eq_padicValNat`
   with `three_not_dvd_head`; sentences 2 and 3 not rendered in the Lean
   folder, true by the short arguments in the report. If the author
   instead adds them as conjuncts, that is a new subject: this audit and
   grade do not cover it.
3. **Durable record.** The verification record filed under
   `collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/`
   cites revision `bfff36c3`, the report (committed with Appendix B
   intact so the reviewer's Lean transcription is runnable from the
   repository, plus the ProbeA commands), and this grade; identifies
   reviewer and grader by role and model only; and replaces the card's
   current sentence that no statement-audit record is retained and that
   the tier rests on the card's own assertion. Reconcile the standing
   prose in the same change.
4. **Dependency recheck at filing.** Confirm L25 still reads proved,
   tier 2, no `stale` mark, in the live ledger when the record is filed.
5. **No self-promotion.** The author supplies no tier assertion; this
   grade is the assertion, applied by the integrator.

Grader independence facts: separately spawned fresh-context session,
Claude Fable 5.1; read only the law pages, the report, and the frozen
subject files listed above; no messages sent or received; no
delegation; nothing edited under either checkout; the grader's probe
files live in ignored scratch beside this grade.
