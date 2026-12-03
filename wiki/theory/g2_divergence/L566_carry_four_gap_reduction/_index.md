---
name: theory/g2_divergence/L566_carry_four_gap_reduction
desc: |
  L566 (conditional CARRY branch template -- refuted as stated by
  batch fresh-context verification, re-scoped in place): for a
  CARRY-face orbit with carrier depth d_i = v_2(x_i + 1), IF a
  proved SAT package kills every bounded-depth alternative and a
  proved DEEP inventory/weld plus a consumer-strength windowed
  bound kills every unbounded-depth orbit, THEN the face is
  empty. Sufficiency only; no four-gap exhaustiveness, no branch
  theorems, no universal design laws. Map: T.
tags: []
sources: []
id: L566
statement: |
  Setting as in L325: distinct-values positive T-orbits; the CARRY
  face is the never-cofinally-tame branch of the G2' working
  decomposition (value escape riding supercritical carries).
  (CONDITIONAL CARRY BRANCH TEMPLATE): let O be a distinct-values
  positive T-orbit on the CARRY face, and let d_i = v_2(x_i + 1)
  be the carrier depth. If (d_i) is bounded, assume a proved SAT
  package which maps every such orbit into a stated Cesaro
  saturation/occupancy alternative and proves that closure of
  (SAT-G1), (SAT-G2/SEAM), and (SAT-DRS) rules out all
  alternatives. If (d_i) is unbounded, assume a proved inventory
  map from every relevant deep event to an admissible signed,
  anchored <2>-coset window at an S-unit conductor; assume the
  missing L548-to-L568 conductor/subgroup weld; and assume a
  consumer-strength windowed-minimum inequality which, together
  with a separately proved local funnel-consumption implication,
  contradicts that event inventory. Then O cannot exist. This
  states sufficiency only: it deliberately deletes "exactly
  four", every method-exhaustiveness claim, and both universal
  "must consume" design laws.
status: proved
tier: 0
depends_on:
  - L325
created: 2026-07-27T12:52:50Z
updated: 2026-12-02T22:15:14Z
---

# theory/g2_divergence/L566_carry_four_gap_reduction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L566_carry_four_gap_reduction/evidence/_index|evidence/]]: The reduction's own arithmetic displays verified exactly: the
pin-ceiling crossover deficit's sign (9 > 8) and its displayed
7-place truncation of log2 3 - 3/2, by integer power
certificates, plus a metadata check that the cited cards
L540--L545 exist with their ids and map tags; the quoted
registry constants are named hypotheses, not re-derived. Exit 0
= green (~2 s).

***

**Significance.** This is the CARRY face's branch template, carried at its
warranted strength: a conditional two-branch sufficiency statement. The depth
dichotomy on d_i = v_2(x_i + 1) is exhaustive by classical logic -- bounded or
unbounded -- and the template records what killing each branch requires: a
proved SAT package on the bounded branch, and a proved DEEP inventory, the
L548-to-L568 weld, and a consumer-strength windowed-minimum inequality on the
unbounded branch. The unconditional reduction this id once asserted --
kill(CARRY) in EXACTLY four named gaps, every other instrument class fenced or
priced closed, plus two universal design laws -- is refuted as stated; the
defect record below carries the exact witnesses. The four doors remain the
named obligations inside the hypotheses, not an exhaustive residual.

**Dependency roles.**
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325 supplies
the statement's setting of distinct-values positive T-orbits]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L566 as the CARRY face's conditional branch template: IF a proved SAT
package kills every bounded-depth alternative and a proved DEEP
inventory/weld plus a consumer-strength windowed bound kills every
unbounded-depth orbit, THEN the face is empty -- sufficiency only, with no
four-gap exhaustiveness, no closure of other instrument classes, and no
universal design law]].

**Standing (refuted as stated; re-scoped in place).** Recorded by its author;
tier 0. The row's original statement was **refuted as stated** by independent
batch fresh-context verification charged to refute it, whose report of
record is committed at this claim's
`evidence/verify/report.md`, with its
runnable harness beside it at
`evidence/verify/harness/`. The statement now
carried is the re-scoped warranted clause set: the conditional two-branch
sufficiency template. The original statement is superseded -- retained in git
and quoted whole in the report's restatement -- and, per the L416--L419
precedent, a superseded statement stays citable, never relied on. What
survives, warranted: the depth dichotomy (every integer-valued depth sequence
is bounded or unbounded -- classical logic, supplying only the SAT/DEEP case
split, not L396's F1/F2 structure); the scalar displays (for every a >= 2,
3/(5a^3) < 1/(a + 1), the inequality reversing at a = 1; 0 < log2 3 - 3/2
because 3^2 > 2^3; and the exact rational enclosure 1.5849625 <= log2 3 <
1.5849626 reproducing the displayed seven-place truncation 0.0849625...); the
rider obstruction, re-derived by the independent audit (for k >= 1, 3^{2k} is
never of the form |2^A - 3^K| for nonnegative A, K -- mod 3 kills every case
with K >= 1, A = K = 0 gives 0, and for K = 0 < A the residue
2^A - 1 == 7 mod 8 at A >= 3 against 3^{2k} == 1 mod 8, with A = 1, 2 giving
1, 3 < 9 -- and <8> has index 3 in <2> mod 3^{2k}, by the LTE computation
ord_{3^m}(2) = 2*3^{m-1});
and the propositional composition itself ("if both branches are impossible,
the face is empty" is the whole warranted composition). The rider obstruction
proves a bridge is NEEDED; it does not supply one. No branch theorem, four-gap
exhaustiveness, "all other methods closed", or necessity/design-law sentence
survives. A card that report read for this subject, L325, changed after it:
the Significance and 'Scope and later progress' paragraphs of its
card body were rewritten to record that L683 supplies the reciprocal-sum floor
and that L325(e) composes with it to exclude the tame face; L325's statement,
proof, evidence and tier were unchanged by that rewrite, and that report read
the earlier text. L325's statement field has since been repaired, clause (e) now
fixing its base time s_0, so that report read an earlier statement.

**Defect record (from the batch verification report).** The exact defects of
the superseded
statement, each with the audit's finding:

| Defect | Audit finding |
|---|---|
| Carrier F1/F2 | L396 itself says both forced-structure arguments lack a fresh pass and remain owed. |
| SAT imported structure | L540--L542 do not warrant the entropy/pin-ceiling theorem, Cesaro theorem, universal occupancy split, DRS dichotomy, or DFA use consumed by the superseded statement. |
| DEEP imported structure | L402's typing, L544's quantitative objects, and L545's aggregate pricing are expressly source-only or undefined on their cards. The audit found the same of L402's canonical tail; that tail is proved on L402's card (its clause (ii)), which does not supply the typing that the superseded statement consumed. |
| Branch exhaustiveness | The logical bounded/unbounded split does not imply that the listed consequences exhaust either branch. |
| Universal design law | Prices/no-gos for named instruments do not entail that EVERY SAT kill must use the toll or EVERY DEEP kill must use one chosen coset datum. |
| DEEP one-object bridge | L567 and L568 fail in the same batch; L548 stops at 3^{2k_1} and <8>, with no S-unit conductor transport or index-3 descent. |
| Four gaps called "exact" | Each of G1, G2/SEAM, price(DRS), and the coset inequality remains open; G2/SEAM has no owner statement. |
| Evidence coverage | The author leg checks only relocation metadata and the scalar deficit. |
| Contract (e) | L396, L402, L541--L544, L567 and L568 are tier 0, and L540 and L545 are open; L396, L402 and L540--L545 are substantively consumed by the superseded statement. |

**What this claim does NOT assert.** No branch is killed and no branch is
claimed killable by exactly these hypotheses: the template states sufficiency
only. No claim that the four doors exhaust the obligations of either branch,
no method-exhaustiveness claim, no design law. Nothing here touches kill(DIV)
or the G2' sufficiency rider (G2' <=> kill(DIV) AND kill(CARRY) remains
working advice, not a theorem). The source rows L396, L402, L540--L545, L548,
L567, L568 are cited above as bare ids in the defect record and hypothesis
naming only -- read context, not consumption; none of their results is relied
on by the re-scoped statement.

## Roadmap

- [x] Refuted as stated by batch fresh-context verification and
  re-scoped in place onto the warranted conditional clause set; the defect
  record above carries the exact findings.
- [x] The surviving arithmetic stands with proof on this page (depth
  dichotomy, scalar displays, the rider obstruction with its mod-3/mod-8
  plus LTE derivation); `evidence/main.py` certifies the log2 3 - 3/2 sign
  and its seven-place truncation in exact integer arithmetic, and the
  3/(5a^3) display rests on 5a^3 >= 20a > 3a + 3 at a >= 2, as the report
  derives it.
- [ ]
  [[research/g2_divergence/carry_four_gap_reduction_l566/doors/cesaro_positive_density/_index|cesaro_positive_density]]
  (G1),
  [[research/g2_divergence/carry_four_gap_reduction_l566/doors/seam_gap/_index|seam_gap]]
  (G2/SEAM),
  [[research/g2_divergence/carry_four_gap_reduction_l566/doors/drs_pricing/_index|drs_pricing]]
  (price(DRS)),
  [[research/g2_divergence/carry_four_gap_reduction_l566/doors/coset_coherence_inequality/_index|coset_coherence_inequality]]
  (the DEEP windowed-minimum obligation) -- the named obligations inside the
  template's hypotheses; closing all of them instantiates the SAT hypothesis
  and part of the DEEP hypothesis, but exhausts neither branch by any theorem
  on this page.

**Next:**

1. coset_coherence_inequality -- the board's center gate; work
   belongs on L568's door, and one increment there advances the
   DEEP hypothesis here and the funnel programs (L567).
2. The L548-to-L568 weld -- a conductor-transport claim from 3^{2k_1}
   or an index-3 descent from <8> to <2>, landed as its own claim;
   the rider obstruction on this page proves the bridge is needed.
3. drs_pricing -- a named obligation of the SAT hypothesis.
4. cesaro_positive_density (G1) and seam_gap (G2/SEAM) -- the
   remaining SAT obligations; the seam still needs an owner
   statement, having had none even in the source registry.

## Research

Approaches and exploratory work concerning L566 are collected in
[[research/g2_divergence/carry_four_gap_reduction_l566/_index|its research collection]].
