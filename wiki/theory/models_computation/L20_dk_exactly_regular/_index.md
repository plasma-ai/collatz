---
name: theory/models_computation/L20_dk_exactly_regular
desc: |
  L20 (D_k exactly regular): for every fixed k >= 1 the descent
  set D_k = {n >= 1 : sigma(n) <= k} of the shortcut map T is
  exactly a regular language of LSB-first canonical base-2
  encodings — no finite correction — with an effectively
  constructible complete DFA, exact minimal counts 5, 7, 10, 25,
  38, 75, 118, 352, 645 for even k = 2..18, and every threshold
  M_c in {0, 1}. Pins the cluster's encoding convention. Proved;
  map: shortcut T at (3, +1).
tags: []
sources: []
id: L20
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n, and let sigma(n) be its stopping time, the
  least j >= 1 with T^j(n) < n (sigma(1) is undefined: the orbit of
  1 is 1, 2, 1, ... and never drops below 1, so 1 belongs to no
  D_k). Fix k >= 1 and let D_k = {n >= 1 : sigma(n) <= k}. Encode
  each n >= 1 as its LSB-first canonical base-2 word: the word
  b_0 b_1 ... b_{L-1} over {0, 1} with n = sum_i b_i 2^i and last
  letter b_{L-1} = 1. THEOREM: the set of LSB-first canonical
  encodings of the members of D_k is a regular language, EXACTLY —
  the representation is an equality of sets, with no finite
  exceptional set added or discarded — and a complete DFA for it is
  effectively constructible from k. Moreover, writing each residue
  class c mod 2^k as {n : n = c + m 2^k, m >= 0}, membership
  collapses per class to n in D_k iff n's class has a dip level (a
  level j <= k whose length-j parity prefix p, with a_p ones, has
  d_p = 2^j - 3^{a_p} > 0; _proof.md Step 1) and n >= N_c (the least
  descent threshold N_p over the class's dip levels; Step 3), with
  effective high-part threshold M_c = max(0, ceil((N_c - c)/2^k));
  for every even k <= 18 and every class c with a dip level, M_c is
  0 or 1. For even k = 2..18 the minimal complete-DFA state counts
  (dead state included) are exactly 5, 7, 10, 25, 38, 75, 118, 352,
  645. Scope: the step data (3, +1) only; no assertion for cousin
  step data, and no assertion about minimal sizes at odd k. [map:
  shortcut T]
status: proved
tier: 1
lean: Collatz.L20.claim
depends_on: []
created: 2026-07-23T16:30:00Z
updated: 2026-11-11T18:08:17Z
---

# theory/models_computation/L20_dk_exactly_regular

[[theory/models_computation/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/_proof|_proof]]: Proof of L20 (D_k exactly regular): the prefix affine identity
and Terras bijection, the exact threshold form of one descent
event (d_p never 0; rho_p >= 0 kills the d_p < 0 branch), the
exact finite union over dip prefixes, the per-class collapse to
one threshold N_c, and the trie-plus-shared-comparator complete
DFA with the exact minimal-size table for even k = 2..18.

[[theory/models_computation/L20_dk_exactly_regular/evidence/_index|evidence/]]: Machine evidence for L20: the prefix affine identity and Terras
bijection, the descent threshold identity, DFA-vs-oracle
agreement (exhaustive, a deterministic adversarial per-class
sweep at threshold-straddling members, and every class at deep
high-part members m in {3, 5, 17, 1000} for k = 16 and 18),
exact minimal complete-DFA counts at all nine even k <= 18, the
M_c in {0, 1} census, and two mutation-falsifiability probes.
Exact integer arithmetic; quick ~0.2 s, full ~13 s.

***

**Significance.** The bedrock of the descent-automata layer: the
level-k descent sets are not merely decidable but exactly regular,
with explicit machines and exact state counts. Everything in this
cluster quantifies over languages of base-2 encodings, and this page
is where the encoding convention is pinned once for all of them:
LSB-first, canonical (last letter 1), complete DFAs over {0, 1} with
the dead state counted in minimal sizes. The exact minimal counts
are the state-complexity growth data for the automatic
certificate-family program — minimal sizes grow exponentially but
far below 2^k (about x1.8 per two levels across this range), and
every effective threshold M_c is 0 or 1, so descent thresholds only
bite within one period of the class base, consistent with the
sigma/chi margins of
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]. Regularity
of sets defined by bounded Collatz iteration data is classical
(Shallit-Wilson); the content here is the effective construction
with exact thresholds, machine verification, and exact minimal
sizes.

**Conventions.** Base-2 encodings are read LSB-first: the DFA
consumes the low-order bit first, so on a canonical input the newest
letter read is the most significant bit so far. The DFA is complete
(total transition function over {0, 1}; a dead state absorbs
non-members), and minimal state counts count the reachable minimal
complete DFA including its dead state — the convention is pinned by
a hand Myhill-Nerode computation at k = 2 giving exactly 5 residual
classes. Non-canonical words (trailing zeros) are rejected by the
acceptance condition, never by trimming the input. The other three
pages of this cluster
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]],
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]],
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]) read
their class and word data in this same convention.

**Scope.** The statement and proof cover the step data (3, +1) only — the
threshold trichotomy in the proof's Step 1 uses rho_p >= 0, which is specific to
b = +1. The general-(m, b) threshold form (rays for b > 0, finite pieces at
negative denominators for b = -1) is a separate claim,
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129]], held outside
this cluster; extensions of the D_k layer to cousin rigs must lean on that
page's scoping, not on this one (see the
[[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension]]
door). Minimal sizes at odd k are not asserted anywhere on this page. Nothing
here bears on the Collatz conjecture itself: every statement is at fixed finite
level k.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-automata layer this claim grounds: the
regularity-and-definability lane's encoding convention and exact
machines are pinned here]].

**How to verify.** `python3 evidence/main.py` (full: about 13 s)
or `python3 evidence/main.py --quick` (about 0.2 s). The evidence
re-proves the prefix algebra on random and exhaustive ranges, builds
the DFA for each even k (k <= 8 quick, k <= 18 full), checks it
against the direct orbit oracle exhaustively, on a deterministic
adversarial per-class sweep at threshold-straddling members, and (in
full mode) at the deep high-part members m in {3, 5, 17, 1000} of
every class at k = 16 and 18, Moore-minimizes, compares the exact
counts to the table, and runs mutation-falsifiability probes. Exact
integer arithmetic throughout.

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)); the proof is
self-contained (prefix algebra, threshold form, and exact union re-derived
in-page; the Shallit-Wilson anchor is context, not a dependency). Machine
evidence green in quick and full modes: prefix identity and Terras bijection
legs, the descent threshold identity, DFA-vs-oracle agreement (exhaustive,
adversarial per-class at threshold boundaries, and at deep high-part members
of every class at k = 16, 18 — together closing the large-n comparator regime
where exhaustion alone stops at 2^18), exact minimal counts at all nine even
k, the M_c in {0, 1} census, and mutation probes (a bumped class threshold and
a flipped comparator acceptance are both caught). The whole statement as
frozen on 2026-10-07, after its repair, survived a second
independent fresh-context refutation-charge whole-claim review (reviewer:
fresh-context session, Opus 5.5; verdict **refutation-failed**), graded
**PASS** by a separately spawned fresh-context grader (Opus 5.5), distinct
from author and reviewer; the record is retained under
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the legs with their rerun lines and the filing
facts. The grade's PASS is the tier-1 acceptance: this card cites the grade
(`evidence/verify/refutation_review_2/grade.md`) and the report
(`evidence/verify/refutation_review_2/report.md`) and asserts no tier of its
own. It covers the `statement:` field with its Conventions and Scope
paragraphs, [_proof.md](_proof.md), `evidence/main.py` and
`evidence/util/dk_dfa.py` as they stood on 2026-10-07, with the shared
`tools/` helpers they import as required input, and has no premise condition:
the frozen statement and proof consume no claim (L22 is a data remark and a
convention cross-reference, L129 a scoping pointer, L21 and L69 convention
cross-references), so dependency standing at filing, 2026-10-07, is vacuous
and no premise's later standing can make this acceptance stale. The reviewer
re-derived the threshold form, the per-class collapse with the M_c formula
and the construction, with a hand Myhill-Nerode count of five residuals at
k = 2; reran the author evidence (22 and 44 checks, exit 0); and attacked the
minimal-size table together with the threshold exactness by a different rho
source (read off the orbit), an unshared DFA with the clamped ceil-halving
update minimised by Hopcroft's algorithm, an automaton-free Myhill-Nerode
lower bound at k <= 8, and planted slips showing the checks can fail
(`review_leg.py`, 92 checks). The grader re-derived the Terras step, the
threshold form, the collapse, the construction and the k = 2 machine by
hand, reran the author evidence and the reviewer's leg, and recomputed the
M_c census and the nine counts by a third minimisation primitive, bottom-up
hash-consing of the trie (`grader_check.py`, 40 checks). The reviewer
disclosed one exposure: a directory listing of `evidence/` and
`evidence/verify/` showed file and folder names, including the earlier
`refutation_review` folder, with no contents read; the grade rules it
immaterial by the content test. The report was returned as text and filed
verbatim by the commissioner before the grade, which the grade rules meets
the report contract. Two minor findings, neither touching the statement field
nor a checklist failure, concern wording in [_proof.md](_proof.md), and both
repairs are made exactly as the grade's third filing condition words them:
Step 2's parenthetical, which as reviewed read "(fix the low j bits, accept
any canonical continuation)" and missed a class member whose word is shorter
than j letters (witness: j = 3, p = "010", s_p = 2, member 2 with word
"01"), the conclusion standing, reads "(the canonical words of length >= j
whose first j letters are the low j bits of s_p, together with the word of
s_p when it is shorter than j letters)" (F1); and the Construction's
"because two independent implementations of it agree", which had no support
inside the frozen evidence, is deleted, so the sentence reads "worth
recording:" (F2). These two places and the Verification paragraph named next
are where the current proof text differs from the reviewed text; the two
repairs change the proof's wording only, not the statement, code or inputs,
and leave the acceptance in force. After the freeze, the proof's
Verification paragraph was corrected to stop
listing the M_c in {0, 1} census among facts "recorded as data, not
claims", since the statement asserts it; the wording repair changes no
mathematics and leaves the acceptance in force. The
earlier record,
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
is the refutation-charge review of the statement as of 2026-09-18 (reviewer:
fresh-context session, Claude Fable 5.1; verdict **refutation-failed**),
graded **PASS** by a separately spawned fresh-context grader (Claude Fable
5.1); its filing page names the subject by date and paths, the reviewer and
the grader by role and model, the legs with their rerun lines and the
dependency reading. Its PASS was the tier-1 acceptance of the statement as it
stood on 2026-09-18, and it warrants no tier for the current
statement. That review re-derived every proof step by hand (the Terras
bijection, the threshold form, the exact union and the per-class collapse)
and the k = 2 machine by a hand Myhill-Nerode computation, reran the author
evidence in both modes (22 and 44 checks, exit 0), and rebuilt the claim by
routes sharing no primitive with this page: its own thresholds and M_c
census against a direct orbit scan at every even k <= 18; the collapse
against the orbit oracle exhaustively to n <= 2^20 per k, at fixed high parts
to 65537 and on 20000 pseudo-random n < 2^64 per k; a value-tracking DFA in
place of the relation comparator; the nine minimal counts by Hopcroft's
algorithm, its own Moore refinement, Brzozowski's double reversal (k <= 10)
and an automaton-free Myhill-Nerode residual census; a product walk proving
this page's machine and the reviewer's recognize the same language for all
words; and seven planted controls on the author harness, each caught. The
grader re-derived the threshold form, the collapse and the tail residuals by
hand, recomputed the nine counts by its own machine and partition refinement
with a pairwise distinguishability certificate, and reran the author
evidence, the reviewer's legs and the retained harness. Eight findings, none
a counterexample or an unproved load-bearing step: the proof's Step 0 Terras
sentence says v_0 where v_j is meant and calls 3^a 2^j odd (F1); the Scope
paragraph above placed the threshold trichotomy in "step 2" where it is
Step 1 of the proof (F2); the statement's "every class c, M_c is 0 or 1" is
defined only for classes with a dip level, its forced reading, and "dip
level" and N_c are defined only in the proof (F3); the class description
admits n = 0 for c = 0, which M_0 = 1 excludes (F4); canonicity is checked
by the evidence only through the count table and not at k = 2, and the two
M_c = 1 thresholds only by the census leg (F5); the M_c = 1 classes are
exactly c = 0 and c = 1 at every even k <= 18, data not claimed (F6); the
sigma(1) check reads a step cap as "undefined" for a trivial fact (F7); and
full-mode runtime measured 8.4 s against the docstring's "~13 s" (F8). That
acceptance covered the statement field, the Conventions and Scope
paragraphs, [_proof.md](_proof.md), `evidence/_index.md` less its `verify/`
row, `evidence/main.py` and `evidence/util/dk_dfa.py` as they stood on
2026-09-18. Between that date and the freeze of 2026-10-07 the reviewed text
changed, apart from the leaf-page delimiter carried into `_proof.md`, only by
three of that review's wording repairs: Step 0's Terras
sentence in [_proof.md](_proof.md) reads v_j = T^j(n) mod 2 for
v_0 = n mod 2 and says T^j(n) moves by the odd number 3^a where it called
3^a 2^j odd (F1), the Scope paragraph reads "Step 1" for "step 2" (F2);
and the statement's census clause was corrected from "every
class c, M_c is 0 or 1" to "every class c with a dip level, M_c is 0 or 1",
with dip level and N_c now defined in the statement by pointer to
[_proof.md](_proof.md) Steps 1 and 3 (F3); the second review is of that
repaired text. An earlier fresh-context round left its second-route harness (a
complete-DFA rebuild with a third comparator semantics and its own Moore
minimization, the odd-k minimal table k = 1..17 — whose non-Beatty levels
exactly repeat the k-1 size, corroborating
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s
dip-level law from the automaton side — the exhaustive oracle, the
straddling sweep, the M_c census extended to all k <= 18 including odd, and
the hand k = 2 machine) retained runnable under
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, and closed the one regime thinner than the retired
sampling (deep high-part members at k = 16/18) with the all-classes deep-m
grid that is now a permanent full-mode leg of this page's evidence; no
report or grade of that round is retained, so it warrants nothing by itself.
A refutation program against exactness — independent comparator semantics,
independent minimization with a distinguishability certificate, boundary
sweeps — is recorded walled at the
[[research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity/_index|refute_exact_regularity]]
door. The declaration named in the `lean:` field, `Collatz.L20.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). It renders "effectively
constructible from k" as one function from k to a complete DFA, built in the
proof from computable definitions; the proposition itself does not certify
that effectiveness. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded: tier 1, resting on the refutation-charge review
and the grade PASS filed under
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]].

## Roadmap

- [x] Proved by the self-contained argument on [_proof.md](_proof.md)
  (prefix algebra, exact threshold form, per-class collapse, and the
  trie-plus-shared-comparator DFA with exact minimal counts).
- [x] Tier 1 for the statement as frozen on 2026-10-07: filed at
  `evidence/verify/refutation_review_2/` — the subject by date and paths, the
  fresh-context reviewer's report with its restatement, attacks and verdict
  refutation-failed, the reviewer's leg with its recorded output, the
  grader's check, and the grade PASS by a grader distinct from author and
  reviewer.
- [x] The second review's recommended wording repairs in
  [_proof.md](_proof.md), each made exactly as the grade words it and
  disclosed on the standing line: Step 2's parenthetical describes the
  canonical words of length >= j whose first j letters are the low j bits of
  s_p, together with the word of s_p when it is shorter than j letters (F1,
  made); the Construction's sentence reads "worth recording:" (F2, made).
  Neither affects the verdict or the acceptance.
- [x] Tier 1 for the statement as it stood on 2026-09-18: filed at
  `evidence/verify/refutation_review/` — the subject by date and paths, the
  fresh-context reviewer's report with its restatement, attacks and verdict
  refutation-failed, the reviewer's legs and planted controls with recorded
  outputs, the grader's check, and the grade PASS by a grader distinct from
  author and reviewer. It warrants no tier for the repaired statement.
- [x] The 2026-09-18 review's recommended wording repairs, each an edit to a
  reviewed byte disclosed on the standing line when made: the proof's Step 0
  Terras sentence reads v_j for v_0 and says the quotient T^j(n) moves by the
  odd 3^a (F1, made); the Scope paragraph's "step 2" reads Step 1
  (F2, made); the statement's census sentence should say "every
  class with a dip level" and define dip level and N_c, or point to the proof
  for them (F3, made). None affects the verdict.
- [x] An earlier fresh-context round rebuilt the DFA with a third comparator
  semantics and its own minimization, retained as the reviewer harness under
  `evidence/verify/`, and closed the one thin regime (deep high-part members
  at k = 16, 18), now a permanent full-mode evidence leg — its report and
  grade are not retained.
- [x] Machine evidence green in quick and full modes with mutation probes;
  refutation program walled at
  [[research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity/_index|refute_exact_regularity]].
- [ ] Growth of the minimal state counts uncharacterized (odd-k minimal sizes
  unasserted, nothing beyond k = 18, no structural account of the ~x1.8 rate):
  [[research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth/_index|state_complexity_growth]].
- [ ] Cousin step data (m, b) beyond (3, +1) out of scope; extension tracked at
  [[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension]].
- [x] Lean: `Collatz.L20.claim` states and proves every part except the
  effectiveness of the DFA construction, and passes the axiom audit;
  "effectively constructible from k" is rendered as one function from k
  to a complete DFA, which the proposition cannot certify as computable.
- [ ] Tier 2: an independent whole-statement fidelity audit of
  `Collatz.L20.claim`; no `Fidelity.lean` pins and no such audit are
  retained.

**Next:**
1. File the odd-k minimal-count table as a claim — the verification
   pass already computed k = 1..17 and its non-Beatty levels
   repeat the k-1 size, corroborating L21's dip-level law from the
   automaton side (state_complexity_growth door, extension (i)).
2. Pursue the structural account of the minimal count through L21's
   first-dip census (state_complexity_growth door, extension (iii)).
3. Assemble the cousin-rig D_k page on L129's general-(m, b)
   threshold form, re-arguing the per-class collapse where finite
   pieces enter (cousin_rig_extension door).

## Research

Approaches and exploratory work concerning L20 are collected in
[[research/models_computation/dk_exactly_regular_l20/_index|its research collection]].
