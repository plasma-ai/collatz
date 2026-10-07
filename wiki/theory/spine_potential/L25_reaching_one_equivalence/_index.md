---
name: theory/spine_potential/L25_reaching_one_equivalence
desc: |
  L25 (map bridges): reaching 1 is equivalent across the charter map
  C, the shortcut map T, and the Syracuse odd-to-odd map Syr; hence a
  windowed-descent certificate for T or Syr proves the charter
  conjecture. Proved; map: C/T/Syr.
tags: []
sources: []
id: L25
statement: |
  With C(n) = n/2 for even n and 3n+1 for odd n; T(n) = n/2 for even
  n and (3n+1)/2 for odd n; Syr(n) = (3n+1)/2^{v(n)} for odd n, where
  v(n) = v2(3n+1); and odd(n) = n / 2^{v2(n)}: for every integer
  n >= 1 the following are equivalent: (i) the C-orbit of n contains
  1; (ii) the T-orbit of n contains 1; (iii) the Syr-orbit of odd(n)
  contains 1. Corollary (certificate transfer): if (W, Phi, m)
  satisfies the hypothesis of L24 for (S, F, t) = (Z_{>=1}, T, 1) or
  (odd Z_{>=1}, Syr, 1), then every C-orbit on Z_{>=1} reaches 1.
  [map: C/T/Syr]
status: proved
tier: 1
lean: Collatz.L25.claim
depends_on: [L24]
created: 2026-07-23T11:43:30Z
updated: 2026-10-07T21:45:38Z
---

# theory/spine_potential/L25_reaching_one_equivalence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L25_reaching_one_equivalence/_proof|_proof]]: Proof of L25: step-fusing identities between C, T, Syr, four orbit
implications (two inclusions, two strong inductions on the step
count of the assumed reaching orbit), and the certificate-transfer
corollary via L24.

[[theory/spine_potential/L25_reaching_one_equivalence/evidence/_index|evidence/]]: Machine evidence for L25: step-fusing identities and the induction
micro-claim exhaustively to a bound, and a three-way reach-1
witness (each of C, T, and Syr reaches 1) with honest horizons.

***

**Significance.** The equivalences are elementary and folklore in substance;
they are proved here in full because every bridge is load-bearing: any
certificate this area ever produces will be stated for T or Syr, and this
page is the sanctioned crossing to the charter statement. Step counts, cycle
lengths, and stopping-time constants are NOT comparable across the three
maps -- only the reaching-1 predicate transfers, and exactly that transfer is
what is proved. No novelty is claimed.

**How to verify.** [_proof.md](_proof.md) proves the step-fusing identities
(T = C on evens, T = C.C on odds, Syr = T^{v}, odd(n) = T^{v2(n)}(n)) and the
four orbit implications -- two orbit inclusions, two strong inductions on the
step count of the assumed reaching orbit; the inductions never assume
unproved termination. `evidence/main.py` machine-checks the fusing
identities and the induction micro-claims exhaustively to a bound and runs
a three-way reach-1 witness with honest horizons.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); the certificate-transfer corollary composes with
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]], whose schema it
instantiates at (Z_{>=1}, T, 1) and (odd Z_{>=1}, Syr, 1). Tier 1 on a
graded independent review whose acceptance, written conditional on L24's
tier, is in force from this landing; the card cites the grade and asserts no
tier of its own. The record is retained under
[[theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
as of 2026-09-18 the reviewer (fresh-context session, Claude Fable 5.1;
`report.md`), reading the statement field, [_proof.md](_proof.md),
`evidence/_index.md` and `evidence/main.py` with L24's statement field and
the two standing rows from a frozen extraction, re-derived the step-fusing
identities, both strong inductions and the micro-claim v(n) <= k, attacked
the corollary's two L24 instantiations and its quantifier, searched for a
counterexample to 10^6 by a structurally different route
(`independent_leg.py`: explicit orbit lists, the two inclusions, the index
map and the step-count arithmetic) and planted six controls against the
author evidence (`planted_controls.py`), and returned **refutation-failed**;
the grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) re-derived the two load-bearing steps, reran the evidence and
both legs with a spot-check of its own (`spot_check.py`), graded the report
**PASS** and asserted tier 1 for the whole statement field of L25 as of
2026-09-18, "in force only while L24 stands at tier >= 1 with no stale mark
in the live ledger" (the grade's Condition 1). That condition is met at this
landing: L24 moves to tier 1 on its own graded
refutation-charge review at the same subject revision, filed under its card
at
`wiki/theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review/`,
and the two rows move in the order L24, then L25, recorded here and on the
record. An accepted review is read at its filing, and a grade written
conditional on a premise's tier is governed by its condition: should L24
later read tier 0 or carry a stale mark for any reason, the same condition
takes this acceptance out of force and this card says so; should L24 be
refuted or return to open, this claim also becomes stale under the
standing rules. L24 is load-bearing for the corollary alone -- the three
equivalences cite no claim -- but the statement field is one claim and
takes no partial tier. Apart from the one proof edit disclosed below, the
reviewed text is the current text: the statement field, [_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py`
are unchanged since 2026-09-18 (still so on 2026-10-02);
this filing changed the `tier:` line and the body from **Standing** onward
and added the `evidence/verify/` pages, whose generated link row and
`updated:` stamp are the only later change to `evidence/_index.md`. The
review's findings, none a counterexample or an unproved load-bearing step,
are recorded on the record page and not applied to the reviewed bytes; any
later edit to them is a new revision disclosed here. One such edit is made:
in the proof's (ii) => (iii) step, "for i < v" reads "for 1 <= i < v", the
range the step uses (at i = 0 the value is n, not 3n+1); the argument and its
conclusion are unchanged. The declaration named
in the `lean:` field, `Collatz.L25.claim`, exists in the Lean corpus (the
statement is the conjunction of the named parts `equivalenceCT`,
`equivalenceTSyr`, `transferT`, `transferSyr` in the claim folder's
`Statement.lean`, with the two transfer arms stated through L24's schema
hypothesis at the two named instantiations) and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it is
written to render the whole statement, but no independent whole-statement
fidelity audit of it is retained, so the kernel proof does not raise the
tier beyond 1.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim in the interface stratum: the map bridges fixing
the area's C/T/Syr conventions, and the sanctioned crossing every
certificate takes to the charter statement]].

## Roadmap

Closed on the mathematics -- elementary bridges proved in full, with no
doors; open only on tier 2, which needs a fidelity audit of the kernel
declaration.

- [x] Proved by the self-contained argument in [_proof.md](_proof.md);
  the certificate-transfer corollary composes with
  [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] at its two
  named instantiations; the kernel declaration `Collatz.L25.claim` passes
  the axiom audit.
- [x] Tier 1: the fresh-context refutation-charge review of the whole
  statement as of 2026-09-18 (verdict refutation-failed) and its PASS
  grade asserting tier 1 behind L24 are retained under
  `evidence/verify/refutation_review/` with the reviewer's two
  legs, their logs and the grader's spot-check; the grade's condition is
  met with L24 at tier 1, promoted first.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L25.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. Until then
  the card stands at tier 1 on the review record.
