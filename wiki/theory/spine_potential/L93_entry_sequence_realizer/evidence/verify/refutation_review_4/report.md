---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/report
title: 'L93 Refutation-Charge Review: Entry Sequence Realizer, Stage 1'
desc: |
  Refutation-charge whole-claim review of L93 as of 2026-11-11T00:49:26Z
  by a fresh-context session (Claude Opus 5.5): (V1) by a one-congruence
  closed form against brute force on 48 maps, (V2)-(V4) on random pairs,
  x_W two ways, 736 realizer schedules on 20 maps with five members each,
  the gap-word paragraph, two exact witnesses against the strong reading
  of "linked to divergence", four negative controls and a probe of the
  author's harness; verdict refutation-failed; ten findings, none a
  counterexample and none a load-bearing gap.
tags: []
sources: []
created: 2026-11-11T02:59:51Z
updated: 2026-11-11T02:59:51Z
---

# L93 Refutation-Charge Review: Entry Sequence Realizer, Stage 1

**Verdict: refutation-failed.** The frozen statement survived every attack.
Lemma V and the stage-1 realizer theorem are proved correctly. The reviewer
re-derived both by its own routes and checked them with independent exact
computation. The review records ten findings. None is a counterexample, and
none breaks a load-bearing step. The most important one (Finding F1) is that
the dual-contract phrase "linked to divergence" fails under its natural strong
reading on generalized schedules, with an exact witness. It survives only in the
weaker sense that the infinite-boundary paragraph spells out.

## Subject

- **Reviewer.** The reviewer, a fresh-context session (Claude Opus 5.5), worked
  blind and in isolation under a refutation charge. The reviewer is not the
  claim's author, the preparer or the grader.
- **Frozen subject.** Repository-relative paths, frozen 2026-11-11T00:49:26Z
  (UTC), read as the preparer's extraction:
  - `wiki/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
    (excerpt: `id`, the whole `statement:` field, and the paragraphs
    **Conventions.**, **The infinite boundary, stated exactly.** and **Scope
    honesty (what stage 1 does not claim).**)
  - `wiki/theory/spine_potential/L93_entry_sequence_realizer/_proof.md` (whole)
  - `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/_index.md`
    (excerpt ending at "exit 0 = green.")
  - `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py`
    (whole)
  - `tools/core/harness.py` (whole)
  - `wiki/theory/spine_potential/L26_schema_v1_reduction/_index.md`,
    `wiki/theory/spine_potential/L37_vt_transition_structure/_index.md`,
    `wiki/theory/spine_potential/L62_t_gauge_capstone/_index.md` (`id` and
    `statement:` only)
  - `wiki/standing.md` (table header and the rows of L26, L37, L62)
- **Claim scope.** The whole L93 claim: Lemma V (V1)-(V4); the stage-1
  realizer with every side clause; the dual-contract sentence; the "Stage 2
  (mixed words) open" tag; the three travelling paragraphs; the proof; and the
  evidence program with its stated coverage.
- **Convention.** Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, with a and b odd,
  tagged `[map: Syr]`. The statement field does not define v(n). The reviewer
  reads it as v(n) = v2(an + b), as the proof uses it (Finding F6).
- **Independent reasoning.** Sections (c) and (d), and the attack log below.
- **Code.** Three programs sit in this folder. When filed, the folder becomes
  `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/`.
  Each program uses only the standard library and exact integer or Fraction
  arithmetic. Each is deterministic and exits nonzero on failure.
  - `independent_check.py`: 34 checks in legs A-I. Its docstring states what
    each leg checks.
  - `negative_controls.py`: plants four defects in memory. Each must make the
    matching leg of `independent_check.py` fail.
  - `author_mutation_probe.py`: reruns the author's `main.py` plain and under
    `python -O`, then on two copies with claim-level mutations, and requires
    exit 0, exit 0, nonzero, nonzero.
- **Rerun lines.** Run these from the repository root after filing. `<V>`
  stands for
  `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4`.
  - `python3 <V>/independent_check.py`
  - `python3 <V>/negative_controls.py`
  - `python3 <V>/author_mutation_probe.py wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py tools/core/harness.py <scratch_dir>`
- **How they were run against the extraction.** The first two ran in this
  folder with `nice -n 10 python3 -I`. The probe ran the same way, with
  arguments pointing to the extraction's `main.py` and `harness.py` and a
  scratch work directory. All three exited 0. The `.out` files beside the
  programs hold their printed output. They carry no evidentiary weight.

## Independence

- **Separation from authorship.** The reviewer did not write, edit or discuss
  any part of L93, its proof or its evidence. The claim reached the reviewer
  only through `assignment.md` and the frozen extraction.
- **Material allowed and actually read.** The reviewer read `assignment.md` and
  every file under `subject/`: the nine files listed above plus
  `subject/MANIFEST.tsv`. It also read its own `review/` and `review_scratch/`.
- **Repository access.** The reviewer ran only the two commands in assignment
  section 6, at verdict filing: a fetch, then a read of `wiki/standing.md` on
  the default branch filtered to the rows of L26, L37 and L62. It listed,
  searched and showed nothing else.
- **Not read.** The `prep/` folder, any review, report or grade, the card's
  standing, status, history or roadmap text, `evidence/verify/`,
  `evidence/assets/`, research pages and the web.
- **Frozen subject unchanged.** No file under `subject/` was edited. The
  author's `main.py` ran in place. Mutations were applied only to copies in
  scratch. The rerun used the two-line stand-in for the package's re-export
  that assignment section 3 specifies.
- **Exposure.** No excluded material reached the reviewer. Its standing context
  held two other items. One was the organization's general agent instructions
  (coding and workflow conventions, with no content about L93 or Collatz
  mathematics). The other was the workflow's task message (role, read rules,
  output paths, no mathematical content). There was no exchange with the
  author, other reviewers, graders or other sessions.

## (a) Restatement

Fix odd integers a and b. For an odd integer or odd 2-adic integer n, let
v(n) = v2(an + b) and Syr(n) = (an + b)/2^{v(n)}. Write x_0 = n and
x_{k+1} = Syr(x_k). For a finite word u = (u_1, ..., u_L) of positive integers,
let e(u) = u_1 + ... + u_L. The point n *realizes u exactly* when
v(x_k) = u_{k+1} for k = 0, ..., L - 1.

**Lemma V.** For every odd pair (a, b):

- **(V1)** For every finite word u, the odd integers that realize u exactly are
  exactly the odd integers in one residue class mod 2^{e(u)+1}. That class is
  nonempty, so every finite valuation word occurs.
- **(V2)** Suppose odd 2-adic integers y and x realize the same exact word over j
  blocks, with total valuation e. Then
  Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e.
- **(V3)** Suppose y and x share the exact word for j blocks (e evens) and then
  have valuations A != B at block j+1. Then v2(y - x) = e + min(A, B).
- **(V4)** Let e be the total valuation of x's first j blocks. If
  v2(y - x) >= e + 1, then y's first j valuations equal x's.

**Realizer, stage 1, fixed word.** Take any periodic word W whose labels are
V = (v_1, ..., v_P), with sigma = v_1 + ... + v_P, and suppose W is expanding
(a^P > 2^sigma). Its 2-adic periodic point is x_W = rho/(2^sigma - a^P), an
odd 2-adic unit; when a > 0 it is negative exactly when b > 0, and nothing
depends on the sign. Take any integers 0 <= d_1 < ... < d_N. Put
m_i = ceil(d_i/sigma), c = v_1 + 1 and U = V^{m_1} c V^{m_2} c ... c V^{m_N}.
Then:

- The exact-U set is one nonempty class mod 2^{e(U)+1}.
- Every positive odd n_0 in that class satisfies the following, with
  p_i = (m_1 + ... + m_{i-1}) P + (i - 1) and q_i = p_i + m_i P:
  - v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i for every i;
  - v2(x_{p_i} - x_W) = m_i sigma + v_1 exactly when i < N;
  - v2(x_{q_i} - x_W) = v_1 exactly when i < N, and these exits lie below
    every d_i when d_1 > v_1.
- The class, n_0, the block indexes and the certified depth values are explicit
  integers computed exactly.
- The last entry depth is finite unless x_{p_N} = x_W. In that case the orbit
  sits on the periodic point and follows V forever.
- If a > 0 and a + b > 0, every orbit value of n_0 is a positive integer.

**Dual contract.**

- (i) No finite fixed-word schedule is symbolically obstructed. The statement
  adds that any sound obstruction must read value growth, cross-word handoff or
  the infinite horizon.
- (ii) Let the gap words between V-runs be any finite words, and let d_i tend
  to infinity. Then the nested classes meet in one 2-adic integer n_infty.
  n_infty is not claimed to be an integer. Integrality is linked to divergence
  in one direction only. As the infinite-boundary paragraph states it exactly,
  a positive integer in the intersection has an orbit that enters the
  x_W-shadow at depths above every d_i ("unbounded re-entry depth"). Conversely,
  such an integer lies in the classes read off its own itinerary. Nothing is
  claimed when no such integer exists.
- Stage 2 (mixed words) is declared open.

**Travelling paragraphs.** The Conventions paragraph adds the facts about x_W:
the unit property, the sign rule with its two numeric examples, and that its
word is V repeated. It also defines the sign-blind depth
v2(n den - num), and gives the context sentence "for |a| >= 3 expanding words
exist inside every residue class (L62; not load-bearing)". The infinite-boundary
paragraph covers gap words, exactness when the gap's first letter exceeds v_1,
its numeric example, the nested limit, the converse and the one-directional
divergence statement. The Scope paragraph adds the disclaimers: no value-growth
coupling, nothing about orbits outside the construction, no (v, t)
admissibility needed (L37 cited as context), map-generic, and reachability
rather than decrease.

## (b) Checklist verdicts

Canonical failure modes:

| Failure mode | Verdict |
| --- | --- |
| "almost all" quietly upgraded to "all" | **Pass.** No density statement. The single "generically is not" (non-integrality of n_infty) is a parenthetical. The paragraph explicitly does not upgrade it to every schedule. It is true in the countability sense (Section (c), step 3). |
| Induction that presupposes termination | **Pass.** The inductions run on word length L in (V1) and on block count j in (V4). Both are finite and well founded. |
| Probabilistic or averaging heuristics as proofs | **Not applicable.** None used. |
| Circular use of a statement equivalent to the claim | **Pass.** No consumed premise. The affine window form is derived inline. L26, L37 and L62 are not consumed (part (e)). |
| Exceptional sets dropped from density arguments | **Not applicable.** No density argument. The related exceptional cases are carried: the landing case x_{p_N} = x_W is stated. The undefined point n = -b/a (Finding F6) affects no stated clause. |
| Finite verification cited as more than base-case coverage | **Pass.** The evidence is illustrative. Generality over all odd (a, b), all words and all schedules rests on the proof, which is complete. The docstring calls two cousin maps "map-genericity", but the card does not rest map-genericity on them. |
| Convergence of a relaxed or averaged system standing in for the actual objects | **Pass.** The 2-adic limit n_infty is never presented as an integer orbit. Integer claims are made only for integer members of explicit classes. |

Named patterns:

| Pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable.** No axiom-system or certificate-class extension. |
| Uniformity over an infinite family from finitely many instances | **Pass.** Every quantity (m_i, c, moduli, depths) is explicit in W and d_i. The uniformity rests on the proof, not on instances. |
| Extremal claims audited in the claim's own units | **Pass.** The exactness claims were checked in their own coordinates, as v2 of exact differences: (V3) "= e + min(A, B)", interior entries "= m_i sigma + v_1", and exits "= v_1". The (V1) modulus was checked by set equality at exactly 2^{e+1}. The bound m_N sigma + 1 at the last entry is not claimed sharp, and none is asserted. |
| Consequence sentences are claim surfaces | **Findings, none refuting.** F1: "linked to divergence" fails under the strong reading on generalized schedules (witness), and holds for stage-1 connectors. F2: "exits between entries" and the proof's "p_i < q_i" break at d_1 = 0. F3: the obstruction list and "Stage 2 open" are not mathematical propositions. F5: the gap paragraph does not cover a first letter below v_1. Every other consequence sentence was attacked separately and holds. |
| Carry hypotheses actually used | **Pass.** a > 0, a + b > 0 is carried for positivity, and the landing exception is carried. The expanding hypothesis is carried but unused by the theorem's proof; only the sign remark uses it. Carrying an unused hypothesis is harmless. |
| A composition inherits its unproved premises | **Pass.** No component clause is owed. The proof derives the affine form itself for general odd (a, b). The L26 citation is attribution only, as the Remark says. |
| Reproducibility notes are claims | **Partial findings (F8).** The rerun line `uv run --no-sync python ...` could not be run verbatim outside the repository. The specified stand-in route gave exit 0 with 19 of 19 checks in both modes. The runtime claim ("under a second") and the `python -O` claim hold. The docstring's rationale for mutation (b) is false. The `--quick` reduction of the main word battery is not documented. The Scope sentence "the evidence tables report exact values" names tables that the frozen `main.py` does not print. |
| Verifier quotations are claims | **Not assessed by the reviewer, by design.** The reviewer's subject excludes the card's standing text. The extraction holds no verifier quotation. The grader or integrator makes this check. |
| Verdict words spelled in full | **Complied.** The verdict is written as refutation-failed throughout. |
| Certified-bracket functions fail loudly | **Not applicable to the author's code**, which has no caps or enclosures; its `v2(0)` raises. The reviewer's mod-2^K depth routine raises `CapReached` at the cap. A two-route agreement guards it. |
| A harness leg with no failing input is decoration | **Minor finding (F9).** Mutation (a) cannot fail independently of the (V3) check, because min(A, B) != max(A, B) whenever A != B. Two parts of `run_ok` are true by construction: n_0 membership, and positivity on (3, 1). The other legs do have failing inputs: the probe shows c = v_1 fails 5 checks and a +1 interior formula fails 1 check. |
| A gate that reads caches instead of re-running is defective | **Pass.** `main.py` recomputes everything and reads no files. |
| 2-adic conjugacy misuse (Collatz-specific) | **Pass.** Every integer conclusion is drawn for integer members of an explicit class mod 2^{e(U)+1}. 2-adic objects (x_W, n_infty) serve only as reference points or are explicitly not claimed integral. The one place the boundary is touched, the divergence sentence, is correct only in its stated-exactly form (F1). |

**Neighboring disciplines.**

- *Evidence contract.* `main.py` is deterministic, states its checks, documents
  its runtime and exits nonzero on failure (the probe confirms this). Several
  clauses have no computational coverage: maps with a < 0, (V4), d_1 = 0, the
  gap-word paragraph including its numeric example, the Conventions examples
  and the sign rule. Those clauses rest on the proof alone. The proof suffices,
  and the reviewer's legs C-E now cover them.
- *Correlated samples.* Not applicable: no statistical inference is drawn. The
  reviewer's case counts are coverage counts, not samples.

## (c) Weakest steps, re-derived

**Step 1: carrying (V1) from integers to the 2-adic point x_W.** (V1) is stated
for odd integers. ENTRY applies its uniqueness to x_W, a 2-adic point, and the
proof's preface asserts the extension "verbatim". The reviewer re-derived (V1)
by a route that covers Z_2 directly.

- *One-congruence form.* Put rho_0 = 0, rho_k = a rho_{k-1} + b 2^{e_{k-1}}
  and e_k = u_1 + ... + u_k. An odd 2-adic n realizes u exactly if and only if
  a^L n + rho_L = 2^{e} (mod 2^{e+1}), where e = e(u).
- *Only if.* On the exact class, Syr^L(n) = (a^L n + rho_L)/2^e is odd.
- *If, by induction on L.* Reduce mod 2^{e'+1} with e' = e - u_L. Since
  u_L >= 1, this gives a(a^{L-1} n + rho_{L-1}) = -b 2^{e'} = 2^{e'}
  (mod 2^{e'+1}), so a^{L-1} n + rho_{L-1} = 2^{e'} (mod 2^{e'+1}). By
  induction, n realizes the first L - 1 letters. Dividing by 2^{e'} leaves
  a n_{L-1} + b = 2^{u_L} (mod 2^{u_L+1}), that is, v(n_{L-1}) = u_L.
- *Conclusion.* Since a^L is odd, the congruence has exactly one solution mod
  2^{e+1}. That solution is odd, because rho_L is odd for L >= 1. Integers in
  the class exist, so the class is nonempty.
- *Check.* Leg A computes the residue r = a^{-L}(2^e - rho_L) mod 2^{e+1}. On
  2432 (map, word) cases it requires set equality with a brute-force scan of
  [-2^{e+3}, 2^{e+3}), negatives included. The maps are the 48 with
  a in {+-1, +-3, +-5, +-7} and b in {+-1, +-3, +-5}; four of them are also
  tested at 6 <= e <= 8. Negative control 1 shows the leg fails on a wrong
  residue.
- *ENTRY without (V1).* (V2) alone also gives ENTRY. x_{p_i} and x_W share the
  exact word V^{m_i}, and Syr^{m_i P}(x_W) = x_W. So
  x_{q_i} - x_W = a^{m_i P}(x_{p_i} - x_W)/2^{m_i sigma}, which gives
  **v2(x_{p_i} - x_W) = m_i sigma + v2(x_{q_i} - x_W) >= m_i sigma + 1**,
  because both x_{q_i} and x_W are odd.

The step holds.

**Step 2: exact interior entries, exact exits, and the d_1 = 0 edge.**

- *One-block lemma.* If odd s and t have v(s) = A != B = v(t), then
  v2(s - t) = v2((as + b) - (at + b)) = min(A, B). This holds even when
  at + b = 0, with B = infinity.
- *Exits.* At q_i (i < N) the orbit's next letter is c = v_1 + 1, while x_W's
  is v_1. So v2(x_{q_i} - x_W) = v_1.
- *Interior entries.* The identity in step 1 then gives exactly
  m_i sigma + v_1.
- *Last entry.* v2(x_{p_N} - x_W) = m_N sigma + v2(x_{q_N} - x_W). This equals
  m_N sigma + min(next, v_1) when the next letter differs from v_1. It is
  infinite iff x_{q_N} = x_W iff x_{p_N} = x_W, because the affine relation is
  injective. In that case the orbit follows V forever, since x_W does.
- *Positivity.* For odd n >= 1 and a > 0, an + b >= a + b > 0.
- *The d_1 = 0 edge.* Here m_1 = 0, so p_1 = q_1 = 0. The proof's sentence
  "Ordering: p_i < q_i < p_{i+1}" is false at i = 1. The depth claims still
  hold: entry 1 = exit 1 = v_1, which is >= 1 > d_1 = 0. Witness
  (independent_check leg D): Syr_{3,1}, V = (1, 2), d = (0, 5),
  U = (2, 1, 2, 1, 2), class 505 mod 512, p = (0, 1), q_1 = 0, entries
  (1, 7), exit (1). No step uses the strict inequality (Finding F2).
- *Check.* Leg D covers 736 schedules on 20 maps (a in {-5, -3, 3, 5, 7}) and
  expanding words with P <= 3. The schedules include d_1 = 0, sigma-divisible
  depths, repeated m_i and N = 1. Each schedule is tested on 5 class members,
  one of them negative. Depths come from two routes: the exact rational, and
  x_W mod 2^K from a contraction through the inverse branches, which never
  forms rho. All clauses hold.

The step holds.

**Step 3: the infinite-boundary and dual-contract sentences.** These are not
proved in `_proof.md`. The card paragraph gives one-line reasons. The reviewer
supplies the arguments.

- *Nesting and a unique limit.* U_N is a prefix of U_{N+1}, so the exact
  classes nest. e(U_N) tends to infinity because m_i does, and Z_2 is complete.
  So the intersection is exactly one point n_infty.
- *Gap words.* For any gap words, the identity of step 1 needs only that
  x_{q_i} and x_W are odd. So the entry bound >= m_i sigma + 1 > d_i holds for
  every gap word. The exactness clauses hold when the gap's first letter g
  exceeds v_1 (one-block lemma: min(g, v_1) = v_1). They fail when g = v_1.
  The paragraph's example checks out: on Syr_{3,1} with V = (1, 2), m = (2, 3)
  and gap (1, 1), the entry is 8 and the exit 2 for three class members
  (leg E). When g < v_1 the entry is m_i sigma + g and the exit is g. The
  paragraph does not state this case (Finding F5).
- *Existence side.* A positive integer in the intersection lies in every
  truncation class. By the realizer applied to each truncation, it enters at
  depth > d_i for every i, so its re-entry depth is unbounded. This is true.
- *Converse.* Suppose an integer's orbit has v2(x_{p_i} - x_W) > d_i with
  d_i tending to infinity. By (V4), x_{p_i} follows V^{floor(d_i/sigma)}.
  Choose a subsequence of entries whose forced runs do not overlap and whose run
  lengths increase. The letters between runs are the gap words. The integer
  then lies in the classes of that read-off generalized schedule, with depths
  sigma floor(d_i/sigma). This is true in the "read off its own itinerary"
  sense the text uses. The subsequence and rounding are left implicit.
- *"Generically is not" an integer.* Distinct infinite words have distinct
  2-adic realizers. The stage-1 schedule word parses uniquely because c != v_1.
  So schedule word to n_infty is injective. All but countably many of the
  uncountably many schedules therefore give non-integers. True in that sense.
- *Divergence.* See (d) and Finding F1.

## (d) Strongest attack

**Attack.** Refute the dual-contract clause "infinite generalized schedules pin
unique 2-adic limits whose INTEGRALITY question is one-directionally linked to
divergence (existence side only)". Read naturally, it says that an integral
limit gives a divergent orbit.

**Witness against that reading.**

- Take Syr_{3,-1} with V = (1). It is expanding, since 3 > 2, and
  x_W = -1/(2 - 3) = 1.
- Take the generalized schedule d_i = i with every gap word equal to (1). The
  infinite-boundary paragraph allows "ANY finite valuation gap word" and
  explicitly discusses gaps whose first letter equals v_1.
- Every truncation word U_N is a string of 1s. The integer 1 realizes it,
  because 3 * 1 - 1 = 2. So 1 lies in every nested class. The moduli tend to
  infinity (2^495 at N = 30), so n_infty = 1.
- n_infty is a positive integer whose orbit is the fixed point 1. It is bounded,
  not divergent.
- A second witness: the same map with V = (1, 2) and gap word V gives
  n_infty = x_W = 5, on the cycle 5 -> 7 -> 5.
- Leg F checks both witnesses exactly.

**Why this does not refute the frozen statement.** The paragraph headed "The
infinite boundary, stated exactly" fixes what the clause claims: "About
divergence only ONE direction is claimed: such an integer, if one exists, is an
orbit with unbounded re-entry depth at x_W." The witnesses satisfy that exact
claim. Their entry depth is +infinity at every p_i. In the statement's own
vocabulary, entries whose exits are not below threshold are still called
re-entries, just not genuine ones. The frozen text never asserts |x_k| -> infinity.
The attack therefore defeats only the stronger reading. It shows that the word
"divergence" in the statement field overstates the exactly-stated content.

**What does hold (the reviewer's proposition).** Suppose an integer n lies in
the intersection for a generalized schedule, and its orbit never meets x_W.
Then |x_k| -> infinity.

- Suppose not. Then some value repeats, so the orbit is eventually periodic. It
  then takes finitely many values, each with a finite depth v2(x - x_W). So the
  entry depths, which are >= m_i sigma + 1 and tend to infinity, would be
  bounded. This is a contradiction.
- With stage-1 connectors the orbit can never meet x_W. If x_k = x_W, the word
  from k would be V^infinity. Then the letter at a later q_i would equal the
  letter one period earlier, which is v_1, but it is c = v_1 + 1.
- So for stage-1 schedules, an integral n_infty does give a divergent orbit.
  For a > 0 and a + b > 0 it gives x_k -> +infinity.
- The strong reading fails only when the schedule word is eventually V^infinity.
  That needs gap words that reproduce V and an integral x_W.

**Other serious attacks.** All failed; details are in the attack log below.

- (V1) across 48 maps, including a = +-1 and negative integers.
- (V2), (V3) and (V4) on 5760 random pairs, with a sharpness control for (V4).
- The periodic-point facts on every word with P <= 4 and letters <= 4 over 36
  maps.
- The realizer's edge cases.
- The integer versus 2-adic boundary.

## (e) Dependencies

**No ledger row is consumed as a premise.** The reviewer checked each cited
row against the actual proof.

- **L26.** Attribution only. The affine window form
  n_k = (a^k n + rho_k)/2^{e_k} is derived inline in the (V1) step for general
  odd (a, b). The reviewer re-derived it. L26's statement field states no
  affine form, as the Remark says. Nothing rests on L26.
- **L37.** Context and comparison only, in the Scope paragraph and the Remark.
  No step uses L37. The Scope sentence "valuations alone are free" follows from
  (V1) itself.
- **L62.** Cited only in the Conventions context sentence, "for |a| >= 3
  expanding words exist inside every residue class". No step of the proof or
  the theorem uses it, because the theorem quantifies over a given expanding W.
  The reviewer proved that sentence independently for odd classes mod 2^k
  (Finding F4). So it does not rest on L62 even as context.

**Assignment list.** No consumed row is missing from the list in assignment
section 2. The words "germ -5", "germ -17" and "germ -1" name periodic points,
not ledger rows.

**Standing readings, recorded for completeness.** The rows are not
load-bearing.

| Row | Frozen reading (`wiki/standing.md` at the pinned revision) | Live reading (the default branch, 2026-11-11T01:25:58Z UTC) |
| --- | --- | --- |
| L26 | proved, tier 1, no stale mark | proved, tier 1, no stale mark |
| L37 | proved, tier 0, no stale mark | proved, tier 0, no stale mark |
| L62 | proved, tier 0, no stale mark | proved, tier 0, no stale mark |

The two readings agree, and no grade is pending. Because no premise is
load-bearing, the tier-0 standing of L37 and L62 does not fail the audit.

## Attack log and findings

All ten findings are non-refuting. The suggested repairs are for the
integrator. The reviewer made no change to the subject.

- **F1 (consequence sentence; the most important).** "INTEGRALITY question is
  one-directionally linked to divergence" fails under the strong reading on
  generalized schedules. The witnesses are in (d). The stated-exactly content
  ("unbounded re-entry depth") holds. Suggested repair: say "linked to
  unbounded re-entry depth at x_W". Optionally add that this gives
  |x_k| -> infinity whenever the orbit never meets x_W, which is automatic for
  stage-1 connectors.
- **F2 (proof sentence; edge case).** At d_1 = 0, m_1 = 0 and p_1 = q_1 = 0.
  The proof's "p_i < q_i" is false at i = 1. The statement's "exits ... between
  entries" holds only weakly (p_1 <= q_1 < p_2). No depth value is affected.
  The witness is in (c), step 2. Suggested repair: require d_1 >= 1, or write
  p_i <= q_i.
- **F3 (non-mathematical claim surfaces).** "A sound obstruction must read value
  growth, cross-word handoff, or the infinite horizon" defines no notion of
  obstruction, so it cannot be proved or refuted. The reviewer reads it as
  commentary.
  - At the finite symbolic level, cross-word handoff is not an obstruction
    either. By (V1), a finite mixed-word schedule is realized exactly like the
    fixed-word case. Leg G runs one on Syr_{3,1} through the shadows of -5,
    -17, -1 and -5: one nonempty class, and every member enters each shadow at
    depth >= m_i sigma_i + 1.
  - So "Stage 2 (mixed words) open" must mean something the frozen subject does
    not define (the door page is not supplied). The tag claims nothing, so this
    is not a refutation. It does deserve a precise statement.
- **F4 (Conventions side clause and its attribution).** L62's statement field
  says nothing about general |a| >= 3; it speaks of an in-class expanding word
  (Lemma A) for its own map. The reviewer proved the side clause directly for
  every odd class r mod 2^k, for |a| >= 3:
  - Take an odd representative y of the class whose orbit never hits -b/a.
  - Let u be a prefix of its word with e(u) >= k - 1.
  - Append letters 1 until a^P > 2^sigma (with P even when a < 0). This works
    because |a| > 2.
  - Then x_W realizes u, so x_W = y (mod 2^k).
  - Leg H checks 3048 (map, class) cases.

  Read literally, "every residue class" also takes in even classes, where it is
  false because x_W is odd. It also takes in classes of non-2-power moduli,
  where the subject leaves it undefined. Suggested repair: "every odd residue
  class mod 2^k". The clause is declared not load-bearing, and it is not.

- **F5 (gap paragraph incomplete, not wrong).** The paragraph says exactness
  holds when the gap's first letter g exceeds v_1 and fails when g = v_1. It is
  silent when g < v_1. Then the entry is m_i sigma + g and the exit is g (leg
  E, 97 cases), so exactness fails there too. Suggested repair: "iff g > v_1".
- **F6 (convention gap).** The statement field never defines v(n). Syr_{a,b} is
  also undefined at n = -b/a whenever a divides b, because an + b = 0 there.
  Realized orbits can reach that point just after U.
  - Example: Syr_{3,-9} with V = (1), so x_W = 9, and d = (1). Then U = (1)
    and the class is 1 mod 4. n_0 = 5 gives 3 * 5 - 9 = 6, so x_1 = 3. Then
    3 * 3 - 9 = 0. Every clause about blocks within U holds: the entry depth is
    v2(5 - 9) = 2 >= 2 > 1.
  - Leg D finds 17 such orbits on maps with a | b. None has a > 0, a + b > 0
    and n_0 > 0, so the positivity clause is unaffected.
  - Suggested repair: define v(n) = v2(an + b) in the statement, and note that
    the orbit stops at -b/a.
- **F7 (scope sentence not checkable in the frozen evidence).** "The evidence
  tables report exact values as data" refers to tables that the frozen
  `main.py` does not print; it prints only check lines. If such tables exist,
  they lie outside the frozen subject.
- **F8 (evidence description).**
  - The docstring says mutation (b) uses c = v_1, "which never breaks the
    match, so no genuine exit occurs". That is false for the demo word
    V = (1, 2). The match breaks one block later, and the exit depth is 2. That
    is below d_1 = 10, so it is a genuine exit in the card's sense; only its
    exactness (= v_1) is lost (leg I). The check itself passes for the right
    reason.
  - `--quick` cuts the (3, 1) word battery from 43 words to 16. The docstring
    mentions only the cousin reduction.
  - The rerun line runs as described through the stand-in: 19 of 19 checks
    pass in both modes, and also under `python -O`.
- **F9 (decorative legs).**
  - Mutation (a) can fail only if the (V3) check also fails.
  - Inside `run_ok`, the n_0 membership flag is true by construction.
  - Positivity on (3, 1) cannot fail.

  The legs that carry the realizer can fail. The probe's c = v_1 mutant fails
  5 checks, and its interior +1 mutant fails 1.

- **F10 (observation).** The expanding hypothesis is never used by the
  theorem's proof. The theorem holds for every periodic word; only the sign
  remark needs a^P > 2^sigma. Keeping the hypothesis is harmless.

**Attacks that found nothing.**

- **(V1).** Leg A: 2432 cases on 48 maps, including a = +-1, negative b and
  negative integers. Set equality at modulus 2^{e+1}.
- **(V2) and (V3).** Leg B: 5760 random pairs on 48 maps. (V2) at every shared
  length, (V3) at the first difference.
- **(V4) and its sharpness.** 2880 cases. Moving y by 2^e times an odd number
  always breaks the j-block word, so e + 1 cannot be lowered.
- **Periodic points.** Leg C. The closed form and the rho-free contraction
  agree mod 2^96 on every word with P <= 4 and letters <= 4 over 36 maps. x_W
  is a unit, and its exact rational orbit has word V repeated. The identity
  a x_W + b = b 2^{v_1} u/(2^sigma - a^P) holds with u odd. The sign rule holds
  on 2418 expanding cases with a > 0. Both Conventions examples are exact
  (Syr_{3,-1} with V = (1) gives +1; Syr_{-3,1} with V = (1, 2) gives +1). Both
  signs occur for a < 0 with b > 0.
- **The shadow form of (V4).** Holds.
- **Realizer clauses on all edge cases.** Leg D: entry bound, interior and
  exit exactness, last-entry exactness, index and size formulas, and
  positivity.
- **The negative controls and the author probe** show that every leg used
  above can fail.

## Verdict

**refutation-failed**

The frozen L93 statement survived the commissioned attacks under the full
contract. Lemma V (V1)-(V4) and the stage-1 realizer theorem are proved
correctly for all odd (a, b), every expanding periodic word and every finite
schedule. The infinite-boundary content holds in its stated-exactly form. No
ledger row is load-bearing. Findings F1-F10 are wording, edge-case and evidence
repairs. None is a counterexample to the frozen statement, and none is an
unproved load-bearing step.
