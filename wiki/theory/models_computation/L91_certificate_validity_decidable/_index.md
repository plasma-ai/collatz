---
name: theory/models_computation/L91_certificate_validity_decidable
desc: |
  L91 (certificate validity decidable): for every odd m >= 3,
  validity of an NFA-presented certificate family is decidable in
  polynomial time by exact integer arithmetic, with a verified
  violating witness on failure — even though the valid-word
  language and its complement are both non-regular, so no closure
  one-liner exists. Validity is b-blind (m-only); annotation
  components and certificate semantics are out of scope. Proved;
  map: certificate words over cousin rigs T_{m, b}.
tags: []
sources: []
id: L91
statement: |
  Fix an odd m >= 3 (certificate words are parity words of the
  cousin rigs T_{m, b}, LSB-first, 1 = odd step; the additive
  constant b plays no role at this layer). A certificate word is a
  nonempty word p in {0, 1}^+ with a_p ones and length |p|; p is
  VALID iff m^{a_p} < 2^{|p|} (the empty word is excluded from all
  validity quantifiers). A regular family is an NFA L over {0, 1},
  trimmed to q reachable-and-co-reachable states; L is VALID iff
  every nonempty word it accepts is valid. THEOREM: (i) the set of
  valid words is not regular, and neither is its complement
  V_m = {p : m^{a_p} >= 2^{|p|}} — so no automaton-closure
  one-liner decides family validity; (ii) family validity IS
  decidable: L accepts a violating word iff some accepting path of
  length 1 <= n < q violates (m^a >= 2^n) or some cycle c of the
  trimmed NFA satisfies m^{a_c} > 2^{n_c}; both conditions are
  decidable in time polynomial in q by exact integer arithmetic,
  and on INVALID an explicit violating word is extractable and
  re-verified (a short path, or entry + pumped cycle + exit).
  Scope: VALIDITY only — the annotation components of an automatic
  family (class and threshold relations) and the certificate
  semantics are outside this claim; validity depends on m alone
  (b-blind). [map: certificate words over cousin rigs T_{m, b};
  validity layer m-only]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/models_computation/L91_certificate_validity_decidable

[[theory/models_computation/_index|..]]

[[theory/models_computation/L91_certificate_validity_decidable/_proof|_proof]]: Proof of L91 (certificate validity decidable): tie impossibility
by parity, part (i)'s Nerode argument (the zero-run threshold
t(a) is unbounded by exact Bernoulli, and distinct t values give
separating suffixes), the cycle-reduction theorem by minimality
(violation iff a short accepting path violates or a trimmed
cycle expands), and the exact polynomial procedure: short-path
DP, layered Bellman-Ford with cross-multiplied bigint
comparisons, and fail-closed pumped-witness extraction.

[[theory/models_computation/L91_certificate_validity_decidable/evidence/_index|evidence/]]: Machine evidence for L91: part (i)'s exact inputs (ties, the
t(a) inequalities, exact Bernoulli, Nerode witness pairs), the
decision procedure against the fixed battery (the m = 3 vs m = 5
verdict flip, valid-word tries, near-critical convergent cycles,
the q - 1 boundary, the 95-length pump), dual-decider seeded
fuzz with witness re-verification and exact-length sweeps, and
mutation-falsifiability legs. Exact integer arithmetic; quick
~0.1 s, full ~0.2 s.

***

**Significance.** The "family validity" half of the automatic
certificate-family program: for a family of descent certificates
presented as an NFA, "every certificate in the family is valid" is a
decidable property, with an explicit, independently re-verifiable
counterexample word whenever it fails. The claim pairs a negative
structural fact with a positive algorithmic one: the valid-word
language is genuinely non-regular (part (i)), so the obvious closure
route is impossible, yet validity of every REGULAR family is
decided exactly (part (ii)) — the non-regularity of the ambient
language costs nothing once the family itself is regular, because
violation reduces to short accepting paths and expanding cycles.
The witness extraction matters as much as the verdict: an INVALID
family ships with a violating word that any independent checker can
confirm against the dip inequality alone. The pump battery case
(shortest violation at length exactly 95, invisible to bounded
search) is the standing demonstration that the theorem, not
exhaustion, carries the decision.

**Conventions.** Certificate words are parity words read LSB-first
(1 = odd step) over the cousin rigs T_{m, b} (n even -> n / 2;
n odd -> (m n + b) / 2), but the validity layer is deliberately
b-BLIND: b appears in no definition and no argument — validity is a
function of the word and m alone. Consequence: validity checks can
never falsify a family against a b = -1 rig; all falsification power
at that boundary lives in coverage and thresholds, outside this
claim. Families are NFAs over {0, 1}; q always counts states after
trimming to reachable-and-co-reachable states. Acceptance of the
empty word is reported as metadata, never as a violation.

**Scope.** VALIDITY only. The annotation components of an automatic
certificate family — the class relation and the threshold relation
being synchronized-regular — are definitional requirements checked
per construction, not part of this claim. The certificate SEMANTIC
(a valid word certifies a descent event on its residue class above
its threshold) lives in
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] and is
context only: nothing in the proof depends on orbit semantics, and
the objects here are abstract words, NFA states, and integer
inequalities. The coverage question (whether a family reaches every
class) is a separate, harder problem with its own structural wall,
outside this page.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate interface this claim keeps decidable:
the validity half of the area's automatic-certificate program]].

**How to verify.** `python3 evidence/main.py` (full: about 0.2 s) or
`python3 evidence/main.py --quick` (about 0.1 s). The evidence
re-proves part (i)'s exact inputs (tie impossibility, the t(a)
inequalities, the exact Bernoulli form, the Nerode witness pairs),
runs the decision procedure against a fixed battery including the
m = 3 vs m = 5 verdict flip on one automaton, valid-by-construction
tries (6423 words at length <= 12), the near-critical cycles
(12, 19) at the log2(3) convergent 19/12 and (19, 30), the case-(a)
length boundary, and the
0^5 (110)* pump whose shortest violation has length exactly 95;
fuzzes the procedure against an independent simple-cycle decider on
seeded random NFAs with witness re-verification and exact-length
language sweeps (to length 14 quick, 20 full) behind every VALID
verdict; and runs mutation legs
(corrupted witnesses rejected, a depth-capped search caught). Exact
integer arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is self-contained —
part (i) is a Nerode argument whose growth input is Bernoulli in exact rational
form, part (ii) is the cycle-reduction theorem, a complete case analysis on a
minimal violating word with no analytic input. Machine evidence green in quick
and full modes. Author-recorded at tier 0. An independent fresh-context
verification pass is described here as having re-derived the characterization
theorem before reading the proof —
including the load-bearing tie-impossibility (odd m makes m^a = 2^n impossible,
so violations are strict and the cycle-removal induction cannot bottom out at
the empty word) and the q = 1 corner where the cycle clause alone decides —
built a third-family decider (short-path DP with parent pointers, simple-cycle
DFS, pumped-witness construction) cross-checked against brute-force
accepted-word enumeration on 600 random NFAs at m in {3, 5, 7} with zero
disagreements and every witness re-verified, machine-certified at least 61
Nerode classes for language and complement via explicit distinguishing suffixes,
exercised the structured boundary cases, caught both planted mutations, and
confirmed depends_on [] against the proof text; no report, grade or
verification record of that pass is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record is
filed under `evidence/verify/`. The refutation program against
the procedure — dual independent deciders, witness re-verification, bounded
exact-length language sweeps behind VALID verdicts, adversarial families at every edge the
case analysis turns on — is recorded walled at the
[[research/models_computation/certificate_validity_decidable_l91/doors/refute_validity_decision/_index|refute_validity_decision]]
door; the impossible closure shortcut and the superseded Parikh/semilinear route
are recorded at the
[[research/models_computation/certificate_validity_decidable_l91/doors/closure_one_liner/_index|closure_one_liner]]
and
[[research/models_computation/certificate_validity_decidable_l91/doors/parikh_semilinear/_index|parikh_semilinear]]
doors. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved: part (i) non-regularity of the valid words and of their
  complement, part (ii) polynomial-time decision with a re-verified
  violating witness on failure; validity b-blind by construction.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes left none.
- [x] The closure shortcut is impossible by part (i) —
  [[research/models_computation/certificate_validity_decidable_l91/doors/closure_one_liner/_index|closure_one_liner]]
  (walled by theorem); the refutation program against the procedure is walled —
  [[research/models_computation/certificate_validity_decidable_l91/doors/refute_validity_decision/_index|refute_validity_decision]];
  the Parikh/semilinear route is strictly dominated —
  [[research/models_computation/certificate_validity_decidable_l91/doors/parikh_semilinear/_index|parikh_semilinear]]
  (dormant).

Closed on the mathematics — the walls are theorems and the one dormant
route is superseded by the claim's own proof; open only on standing, where
no verification record is filed.

## Research

Approaches and exploratory work concerning L91 are collected in
[[research/models_computation/certificate_validity_decidable_l91/_index|its research collection]].
