---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/verify/report
title: "Verification report: keyhole renderings and coordinate intrinsics"
desc: |
  The renderings steward's report of record, adopted whole: docket
  components D1-D9 over this lead (D1-D6) and
  keyhole_coordinate_intrinsics (D7-D9) at the frozen pin -- D1-D5, D8,
  D9 refutation-failed; D6 and D7 refuted-as-stated (both adjudicated
  and repaired by the owning lane, on the node's record). Component
  verdicts only; no tier assertion.
tags: []
sources: []
created: 2026-07-31T18:05:00Z
updated: 2026-07-31T18:05:00Z
---

# Verification report: keyhole renderings and coordinate intrinsics

## Header block

- **Verify vehicle:** `main.collatz.port.verify_renderings` (single-mission
  blind leaf; no children, merges, subscriptions, or author communication).
- **Verifier branch:** `main.collatz.port.verify_renderings`.
- **Frozen author branch and pin:** `main.collatz.port`, commit
  `fefd0171547395d888c6c7c82e43a5f1462ac5a1`.
- **Claim page D1--D6:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/_index.md`.
- **Code tree D1--D6:**
  under `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/`:
  (`main.py`, `spread_ladders_exist.py`, `renderings_main.py`,
  `renderings_independent.py`, `renderings_mutations.py`, and
  `renderings_independent_mutations.py`).
- **Claim page D7--D9:** the `keyhole_coordinate_intrinsics` card beside
  this lead
  (`math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_coordinate_intrinsics/_index.md`).
- **Code tree D7--D9:**
  under `math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_coordinate_intrinsics/evidence/`:
  (`main.py` and `mutation_audit.py`).
- **Component map:** one-to-one, `Ck` to `Dk` for `k = 1..9` (the
  attack-notes matrix uses `C`, this report `D`).
- **Independent harness:** adopted whole beside this report (`main.py` and
  the four component verifiers; exact rerun and disjointness statement in
  `README.md`); the vehicle's original home and transcripts remain with its
  committed seed tree in branch history.
- **Detailed working:** `attack_notes.md` beside this report contains the
  full cross-claim matrix and derivations.  This report itself files every
  required verdict.

Checklist labels below preserve the charter order.  M1--M8 are: almost-all
upgraded to all; induction presupposing termination; heuristic as proof;
circular Collatz-equivalent use; dropped density exceptions; 2-adic conjugacy
misuse; finite-verification overreach; relaxed/averaged convergence.  P1--P8
are: model-class transport; finite-instance uniformity; consequence sentences;
sequence-inventory bounds; reproducibility notes; full verdict words;
fail-loud certified brackets; non-decorative harness legs.  “Not applicable” is
always an explicit verdict.

## Independence

The following four facts were read from command output in the verify PREPARE
profile and preserved in `memory/isolation.md`:

1. `git status` printed “nothing to commit, working tree clean” before the
   attack; `git rev-parse -q --verify MERGE_HEAD` returned no MERGE_HEAD, and
   `git log --merges main.collatz.port..HEAD` printed no merge commits.
2. `git merge-base HEAD main.collatz.port` printed
   `fefd0171547395d888c6c7c82e43a5f1462ac5a1`, exactly the first-iteration
   merge-base and frozen pin.
3. `git cat-file -e fefd0171547395d888c6c7c82e43a5f1462ac5a1` resolved the
   pinned commit.
4. Both rooted lead directories were read from a fresh
   `git archive fefd0171547395d888c6c7c82e43a5f1462ac5a1 ... | tar -x ...`,
   never from an author working tree.  The archive contained twelve files and
   `diff -qr` printed no difference from the PREPARE extraction.

Subscription check: the first check found two auto-wired parent subscriptions;
both were removed before any feed listing or read, and the recheck printed an
empty table.  No channel was subscribed afterward.  Inbox metadata at PREPARE
and EXECUTE was empty.  **Inbox-arrival UUIDs: none.**  No inbox body, feed,
author plan, author memory, sibling route, or motivating narrative was read.

All eight author commands were rerun from archived bytes.  Each printed
substantive PASS rows and exit code 0; the counts 510 periods, 8190 words, ten
intrinsics rows, twelve rendering mutations, and six intrinsics mutations
match the card.  This agreement is reproducibility evidence, not acceptance of
the mathematical claims.

## C1 (a) restatement

NatKR says that on any spread rung subsequence—Q tends to infinity and the next
Q is below the preceding modulus—a 2-adic seed is a nonnegative integer exactly
when all sufficiently late keyhole residues vanish.  Irrational-rotation
density is claimed to supply such rungs above every bound, permitting one
master ladder containing the finite transport spine, infinitely many tight
rungs, and a spread subsequence with all junction bounds.

## C1 (b) checklist verdicts

- M1 clean: every-tail density gives infinitely many hits; no almost-all step.
- M2 clean: each recursive choice is backed by a hit above any prescribed bound.
- M3 clean: Kronecker and exact inequalities, not an averaging heuristic.
- M4 not applicable: no Collatz-equivalent premise.
- M5 clean: the finitely many D≤1 exceptions are explicitly retained.
- M6 clean: the conclusion is precisely membership in N inside Z2.
- M7 clean: the universal prose proof is separate from finite evidence.
- M8 not applicable: no relaxed orbit convergence.
- P1 not applicable: no model-class classification.
- P2 clean: the interval and Q bound depend explicitly on target n.
- P3 clean: S, LC, interleaving, and master-ladder consequences were attacked.
- P4 clean: the spread subsequence and consecutive-pair inventory are named.
- P5 clean: both author scripts reran with their printed finite scopes.
- P6 clean: this report uses `refutation-failed` in full.
- P7 clean: bounded searches fail explicitly; no cap artifact is returned.
- P8 clean: target n=13 with K=1 and non-natural seed 1/3 are red inputs.

## C1 (c) weakest steps

The converse needs S to turn congruent lift indices into equal integers; the
density window must be converted with the decreasing map x/(x-1); and current
heights must be chosen large enough for both the next target-Q and LC sum.  All
three steps check: the indices lie strictly below 2^A, the window gives
n≤Q≤4n by integer inequalities, and density allows arbitrary height delays.

## C1 (d) strongest attack

A structurally disjoint CF-block construction selected the last exact hit in
twelve fixed blocks of width 665, rather than the author's greedy first hit.
All finite T targets and S junctions held; naturals 0--13 became tail-zero and
five non-natural Z2 rationals never read zero.  The attack failed because the
open irrational-rotation window genuinely recurs above every bound.  See
`harness/logs/independent/spread_natkr.log`.

## C1 (e) dependency check

Classical irrational-rotation density is the only imported theorem.  The NatKR
equivalence is rederived from definitions and does not consume L601's claim
assertion.  No load-bearing live-ledger row is used.

## C2 (a) restatement

For each A≥5, readings at (4,3) and (A,1) partition Z/2^A into singletons and
the sole doubleton {0,1}.  Cofinal high tight heights therefore decode every
2-adic seed, choosing 0 on the universal fibre, and recover its parity word
letterwise elsewhere.

## C2 (b) checklist verdicts

- M1 clean: the closed form covers every A≥5.
- M2 not applicable.
- M3 clean: exact modular inversion proof.
- M4 not applicable.
- M5 not applicable.
- M6 clean: no shift fact is transported to ordinary integers.
- M7 clean: exhaustive moduli corroborate but do not prove uniformity.
- M8 not applicable.
- P1 not applicable.
- P2 clean: candidate count is proved uniformly in A.
- P3 clean: the cofinal-tail decoder consequence follows letterwise.
- P4 clean: cofinal tight heights are the stated inventory.
- P5 clean: author fibre counts at every named height match.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: a constant anchor leaves the rho=1 doubleton and fails.

## C2 (c) weakest steps

At the high rung only rho=0,1,2 have two numerator lifts.  The anchor agrees on
rho=0's seeds 0,1 but gives unequal values (7,2) and (3,9) on the rho=1 and
rho=2 candidate pairs.  Cofinality then supplies every finite decoded prefix.

## C2 (d) strongest attack

The verifier solved fibres through the numerator equation and a modular inverse,
never enumerating seeds.  It predicted 2^A-1 readings and the sole {0,1}
doubleton at A=5,8,12,16,19.  This disjoint attack failed to refute the theorem.
See `harness/logs/independent/algebraic_decoder_intrinsics.log`.

## C2 (e) dependency check

The cited translate criterion was rederived algebraically, and the finite
parity-prefix bijection follows from invertibility of the shortcut branches.
No ungraded external claim remains load-bearing.

## C3 (a) restatement

Phi_H1 applies L601's run-depth, pd, and H1 definitions to the decoded word.
It equals H1 for every word, including the {0,1} fibre, and on eventually
periodic words holds exactly for an eventually all-one tail.  The page discloses
that the implication is vacuous on a pd-free tail and says its classification
witnesses have recurring pd positions.

## C3 (b) checklist verdicts

- M1 clean: universal substitution plus a general EP argument.
- M2 not applicable.
- M3 clean: suffix maxima, not heuristic recurrence.
- M4 not applicable.
- M5 clean: all-one and non-all-one tails are both handled.
- M6 clean: seed coordinates only re-encode the word.
- M7 clean: period enumeration is corroboration, not the proof.
- M8 not applicable.
- P1 not applicable.
- P2 clean: no finite-period bound enters the theorem.
- P3 clean with disclosed qualification: concrete witnesses are non-vacuous.
- P4 clean: all decoded positions are quantified.
- P5 clean: exceptional-fibre and 510-period outputs match.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: flipped-bit and pd-convention controls fail as intended.

## C3 (c) weakest steps

The double fibre must preserve H1; both 0-infinity and (10)-infinity have
recurring pd positions of bounded depth and fail.  On a non-all-one periodic
tail, bounded depths make 3d_k-2k tend to minus infinity, so suffix maxima recur
at bounded depth.  Finally, the universal identity must not be confused with a
non-vacuity assertion.

## C3 (d) strongest attack

The verifier constructed blocks `1^L_m 0` whose future block-start maxima of
3d-2k strictly increase.  This gives a genuinely pd-free infinite word:
disclosed Phi_H1 is true vacuously, whereas a recurring-pd convention is false.
This attack confirms materiality but fails to refute the card because lines
256--264 disclose exactly that behavior and no witness classification uses it.
See `harness/logs/independent/positional_predicates.log`.

## C3 (e) dependency check

**Current reading:** L601 stands at tier 0 with the recorded disclosure-only
fidelity defect.  If C3 is classified as consuming its H1 assertion, (e) fails;
if it quotes only the well-defined definitions and proves the fibre facts, the
definitional-material exception applies and the semantic equivalence passes.

**Post-repair reading:** with the same pd-free convention disclosed on L601,
no dependency defect remains; C3 already discloses it.  The commissioning chain
selects the applicable reading.

## C4 (a) restatement

Phi_DIV computes the exact cylinder scale G from decoded bits, including the
`+q_N 2^N` carry.  It equals DIV* on all words and is false on both members of
the decoder double fibre.  An eventually periodic tail of period p and a ones
satisfies it exactly when 3^a>2^p.

## C4 (b) checklist verdicts

- M1 clean: every word and both multiplier sides are handled.
- M2 not applicable.
- M3 clean: exact affine recurrence.
- M4 not applicable.
- M5 not applicable.
- M6 clean: no Z2-to-integer orbit inference.
- M7 clean: the general recurrence, not 510 periods, proves the claim.
- M8 clean: actual G convergence is used, not average growth.
- P1 not applicable.
- P2 clean: p and a are explicit parameters.
- P3 clean: “re-encoding, not simplification” is accurate.
- P4 clean: all prefix lengths N are quantified.
- P5 clean: author carry, fibre, and EP outputs match.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: suppressing the +1 carry changes G and fails.

## C4 (c) weakest steps

A zero bit maps G to G/2 and a one bit to (3G+1)/2.  A period therefore has
multiplier 3^a/2^p and nonnegative intercept.  Multiplier above one forces every
positive orbit to infinity; below one keeps the period subsequence and phases
bounded; equality is impossible.  The double-fibre scales are 2^-N and the
alternating values 1,2.

## C4 (d) strongest attack

On twelve deterministic 200-bit orbit words, the carry recurrence agreed with
an independently evaluated positional sum after symbolic decoding.  Exact
Fraction maps checked all 2,046 periods through length ten.  No sign, equality,
or phase counterexample occurred.  See
`harness/logs/independent/positional_predicates.log`.

## C4 (e) dependency check

L601 contributes a definition and displayed cylinder identity, both rederived
here.  C4 does not ride on L601's tier-0 equivalence assertion or another live
claim row.

## C5 (a) restatement

Every fixed finite reading family has a maximum height A and hence depends only
on the length-A parity prefix.  Seed 1's word and the word with that prefix
followed by all ones have identical readings, even full numerators, but opposite
H1 and DIV* values.  Both are eventually periodic.

## C5 (b) checklist verdicts

- M1 clean: the argument treats an arbitrary finite family.
- M2 not applicable.
- M3 clean: explicit indistinguishable witnesses.
- M4 not applicable.
- M5 not applicable.
- M6 clean: rational Z2 witnesses are used only for word/readings.
- M7 clean: finite sampled families are not the universal proof.
- M8 not applicable.
- P1 not applicable.
- P2 clean: A depends on the chosen family.
- P3 clean: the unbounded-tail necessity is exactly what the witness proves.
- P4 clean: the finite family is fenced by maximum height A.
- P5 clean: all three author witness heights and predicate splits match.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: adding rung (10,1) above a height-8 bound detects the witness.

## C5 (c) weakest steps

Finiteness supplies the maximum height; the prefix-residue bijection makes every
reading below it equal; and the rational extension reaches state -1 after the
prefix, giving an all-one tail with both predicates, unlike seed 1's period 10.

## C5 (d) strongest attack

Four heterogeneous families combining anchor, tight, and transport rungs were
challenged.  The constructed rational extension matched every `(R,Xhat,r)`
triple and split both predicates.  The attempted deciding-family search failed
for the theorem's structural reason.  See
`harness/logs/independent/finite_reading_impossibility.log`.

## C5 (e) dependency check

The finite prefix/residue bijection and predicate values were reconstructed
directly.  No load-bearing live-ledger assertion is consumed.

## C6 (a) restatement

Conditional on NatKR and the tight decoder/H1/DIV renderings, the card substitutes
them into L684--L689 to obtain G0-KR, DIV-SHELL-KR, G1-KR, G2P-KR, their horn
partition, and two coordinate conjunctions equivalent to CollatzConjectureC.
Valid coordinates are quantified, and seed zero adds only a tautological G0
case.

## C6 (b) checklist verdicts

- M1 clean as a conditional universal substitution.
- M2 not applicable.
- M3 clean locally; the defect is an unverified premise, not a heuristic.
- M4 clean: no factor's truth is assumed; dependency failure is distinct.
- M5 not applicable.
- M6 clean: quantification stays on valid coordinates.
- M7 not applicable: no finite verification claim.
- M8 not applicable.
- P1 clean on entailment syntax: all substitutions match their rows.
- P2 not applicable.
- P3 **finding:** coordinate equivalences consume tier-0 bridge rows.
- P4 clean: the valid master-coordinate inventory is explicit.
- P5 not applicable to code; exact ledger transcript preserved.
- P6 clean: `refuted-as-stated` is spelled in full.
- P7 not applicable.
- P8 clean: changing any antecedent/consequent breaks literal row matching.

## C6 (c) weakest steps

G0's n=0 extension must be tautological; all predicates must be constant on
{0,1}; and the six tape bridges must themselves be established.  The first two
check.  The third does not meet the report contract: each bridge row is tier 0.

## C6 (d) strongest attack

Literal substitution succeeded: G0↔L684, DIV shell↔L685, G2P↔L686,
G1↔L687, partition↔L688, and conjunctions↔L689.  The refutation nevertheless
succeeds because those six equivalences are load-bearing and all print tier 0
in `harness/logs/dependency_rows.log`.  Conditionality on the local renderings
does not conditionalize the bridge rows.

## C6 (e) dependency check

**Current reading:** L601 and L684--L689 stand at tier 0.  L684--L689 are
load-bearing premises, so (e) fails outright.  L601's H1 disclosure defect is
an additional current-standing caveat.

**Post-L601-repair reading:** repairing L601 removes that caveat but leaves
L684--L689 at tier 0.  Part (e), and therefore C6 as filed, still fails.

## C7 (a) restatement

The K=0 algebra maps 0 and 1 together and every other R to 2^A-R, so it would
attain the one-rung optimum under a definition allowing K=0.  The same component
then adopts K≥1 as the ruling of record because K=0 has no 2-versus-3 content.

## C7 (b) checklist verdicts

- M1 **finding:** the universal “(A,0) admissible” assertion is false in the
  ruled class.
- M2 not applicable.
- M3 clean for the raw formula; it does not repair the definition clash.
- M4 not applicable.
- M5 not applicable.
- M6 not applicable.
- M7 clean: finite tests are not used as the proof.
- M8 not applicable.
- P1 **finding:** “admissible rung” changes semantic class after the Proposition.
- P2 clean for the raw identity, but it is outside the ruled class.
- P3 **finding:** frontmatter and non-minimality consequence retain rejected K=0.
- P4 clean: heights are explicit.
- P5 **finding:** author driver prints K=0 admissible despite the ruling.
- P6 clean: `refuted-as-stated` is spelled in full.
- P7 not applicable.
- P8 **finding:** author mutations never test K≥1 against the K=0 assertion;
  verifier input `(5,0)` does and fails.

## C7 (c) weakest steps

The raw negation formula is correct.  But “admissible” under the ruling includes
K≥1, so K=0 is excluded immediately.  Labeling the family a bookkeeping exhibit
does not retract or conditionalize the earlier formal Proposition and
frontmatter consequence.

## C7 (d) strongest attack

For A=2,…,12 the verifier separately checked that the raw formula is true and
official `admissible(A,0)` is false.  The author transcript simultaneously
prints `PASS N1_rung_A0_admissible_by_the_lead_s_own_definition`.  This is a
statement-level contradiction, not a numerical mismatch.  See
`harness/logs/independent/algebraic_decoder_intrinsics.log` and
`harness/logs/author_battery/intrinsics_main.log`.

## C7 (e) dependency check

No outside theorem is needed.  The refutation is internal to the frozen card.

## C8 (a) restatement

For the anchor and any unbounded list of high tight heights, a raw residue
sequence is realized by a 2-adic seed exactly when each two-rung fibre is
nonempty and the next fibre's minimum reduces to a **member**, not necessarily
the minimum, of the preceding fibre.  Every clause uses at most two rungs and a
constant number of big-integer operations.

## C8 (b) checklist verdicts

- M1 clean: any unbounded subset of natural heights is enumerated.
- M2 clean: the inverse-limit argument does not assume terminating induction.
- M3 clean: finite-set compactness is explicit.
- M4 not applicable.
- M5 not applicable.
- M6 clean: the inverse limit constructs a Z2 seed and claims no integrality.
- M7 clean: finite evidence is separate from the infinite proof.
- M8 not applicable.
- P1 not applicable.
- P2 clean: O(1) means big-integer operation count, not constant bit time.
- P3 clean: the consequence removes the reference, not the information.
- P4 clean: the unbounded A_i inventory and consecutive pairs are named.
- P5 clean: ten rows and six mutations match, including unrealized readings.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: minima equality rejects genuine seed 2049.

## C8 (c) weakest steps

Minimum-membership must imply every element maps; it does because each higher
fibre is a singleton or {0,1}.  Stable images of nonempty finite fibres yield a
surjective inverse subsystem and compatible thread.  The O(1) fibre formula has
one candidate plus the single test rho_A<3.

## C8 (d) strongest attack

Using only symbolic numerator lifts, the verifier checked 6,974 same-anchor
transition edges at heights 5,7,9.  Minimum-membership was equivalent to
all-elements-map on every edge.  The false minima-congruence variant fails at
z=2^11+1, while the filed membership rule accepts it.  No gap remains in the
infinite inverse-limit step.  See
`harness/logs/independent/algebraic_decoder_intrinsics.log`.

## C8 (e) dependency check

C8 uses C2's fibre dichotomy.  Verification order is C2 before C8, with no
cycle; this batch-internal dependency passes.  No outside ledger premise is
used.

## C9 (a) restatement

At any admissible rung exactly S=2^A-D adjacent pairs share a residue.  The
local exact decoder regime is tight Q=1: any family containing only Q≥2 rungs
maps seeds 0,1,2 identically, while the tight two-rung construction separates 2
and all non-universal pairs.  The eight named transport rungs have Q values
6,19,73,26,40,87,478,107.

## C9 (b) checklist verdicts

- M1 clean: the collision count is for every admissible rung.
- M2 not applicable.
- M3 clean: exact permutation/count proof.
- M4 not applicable.
- M5 not applicable.
- M6 not applicable.
- M7 clean: the universal boundary proof is not inferred from the Q table.
- M8 not applicable.
- P1 clean: the tight/lossy class is supported by an entailment obstruction.
- P2 clean: only the range 6--478 is fenced to the finite spine.
- P3 clean in the card's rung-local/lossy-only scope; cross-rung chaining is
  explicitly a different route.
- P4 clean: arbitrary rung and named finite spine inventories are separated.
- P5 clean: exact Q list and mutation outputs match.
- P6 clean: full verdict word below.
- P7 not applicable.
- P8 clean: seed 2 is the concrete red input for any lossy-only decoder.

## C9 (c) weakest steps

Adding D preserves the residue until canonical-numerator wraparound; odd D
permutes all numerators, giving exactly S non-wrap starts.  If Q≥2, the nonzero
division remainder makes 2D<2^A, hence 0,1,2 all read zero.  If Q=1, seed 2
leaves zero and C2 supplies tight-side sufficiency.

## C9 (d) strongest attack

The verifier tried to construct an exact Q>1-only decoder.  It failed for a
universal reason stronger than the sampled table: 0,1,2 collide at every such
rung, so no finite or infinite lossy-only family separates seed 2.  The eight
Q values and range 6--478 were independently reproduced.  See
`harness/logs/independent/algebraic_decoder_intrinsics.log`.

## C9 (e) dependency check

The count and obstruction were rederived directly.  Tight-side sufficiency uses
C2, verified earlier in this batch; there is no cycle or outside ledger premise.

## Verdicts

- C1 / D1: **refutation-failed**.
- C2 / D2: **refutation-failed**.
- C3 / D3: **refutation-failed**; the required dual L601 dependency readings
  are filed in C3(e), for commissioning-chain classification.
- C4 / D4: **refutation-failed**.
- C5 / D5: **refutation-failed**.
- C6 / D6: **refuted-as-stated** — load-bearing L684--L689 rows stand at tier 0
  under both current and post-L601-repair readings.
- C7 / D7: **refuted-as-stated** — `(A,0)` is asserted admissible while the same
  component's ruling requires K≥1.
- C8 / D8: **refutation-failed**.
- C9 / D9: **refutation-failed**.

These are component verdicts only.  This vehicle makes no tier assertion and
does not promote its own work.
