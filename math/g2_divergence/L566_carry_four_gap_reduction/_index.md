---
name: g2_divergence/L566_carry_four_gap_reduction
desc: |
  L566 (conditional CARRY branch template -- refuted as stated by
  the pool2 pooled verification, re-scoped in place): for a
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
updated: 2026-07-28T10:28:17Z
---

# g2_divergence/L566_carry_four_gap_reduction

[[g2_divergence/_index|..]]

[[g2_divergence/L566_carry_four_gap_reduction/doors/_index|doors/]]: The
reduction's four named gaps as doors: the Cesaro-to-positive-density upgrade
(G1), the saturation chain's seam (G2/SEAM), the deep-run spray pricing
(price(DRS)), and the coset-coherence inequality that is the DEEP residual.

[[g2_divergence/L566_carry_four_gap_reduction/evidence/_index|evidence/]]: The
reduction's own arithmetic displays verified exactly: the pin-ceiling crossover
deficit's sign (9 > 8) and its displayed 7-place truncation of log2 3 - 3/2, by
integer power certificates; the quoted registry constants are named hypotheses,
not re-derived. Exit 0 = green (~2 s).

[[g2_divergence/L566_carry_four_gap_reduction/leads/_index|leads/]]:
The claim's lead folder: durable graded observations on the
carry-face reduction -- the undecidability compass pricing where
machine reformulations place the +1; its geometric sibling
fence: no vertex-transitive, purely 2-3-symbolic machine exists
(Eskin-Fisher-Whyte), so every good machine must carry the
archimedean seat; and the amazing-matrix carry null, the
literature null model for the G1 saturation frequency. Tier-0 by
construction; one directory per idea.

[[g2_divergence/L566_carry_four_gap_reduction/routes/_index|routes/]]: The claim's
route folder: researched, actionable approaches to the four-gap reduction's
residuals -- currently the rung quantifier lemma, statement work fixing what
the coset-coherence inequality must actually quantify over. Tier-0 by construction;
one directory per idea.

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

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L566 as the target map of its CARRY program: kill(CARRY) reduced to
exactly four named gaps, every other instrument class fenced or
priced]].

**Standing (refuted as stated; re-scoped in place).** Recorded by its author;
tier 0. The row's original statement was **refuted as stated** by independent
pooled fresh-context verification charged to refute it -- the pool2 steward,
whose report is committed at
`.fractal/main.collatz.g2p.verify_g2p_pool2/REPORT.md` (lot 2), with its
runnable harness beside it at
`.fractal/main.collatz.g2p.verify_g2p_pool2/harness/l566/`. The statement now
carried is the re-scoped warranted clause set: the conditional two-branch
sufficiency template. The original statement is superseded -- retained in git
and quoted whole in the report's lot-2 restatement -- and, per the L416--L419
precedent, a superseded statement stays citable, never relied on. What
survives, warranted: the depth dichotomy (every integer-valued depth sequence
is bounded or unbounded -- classical logic, supplying only the SAT/DEEP case
split, not L396's F1/F2 structure); the scalar displays (for every a >= 2,
3/(5a^3) < 1/(a + 1), the inequality reversing at a = 1; 0 < log2 3 - 3/2
because 3^2 > 2^3; and the exact rational enclosure 1.5849625 <= log2 3 <
1.5849626 reproducing the displayed seven-place truncation 0.0849625...); the
rider obstruction, independently re-derived by pool2 (for k >= 1, 3^{2k} is
never of the form |2^A - 3^K| for nonnegative A, K -- mod 3 kills every case
with K >= 1 or A = 0, and for K = 0 < A the residue 2^A - 1 == 7 mod 8 at
A >= 3 against 3^{2k} == 1 mod 8, with A = 1, 2 giving 1, 3 < 9 -- and <8> has
index 3 in <2> mod 3^{2k}, by the LTE computation ord_{3^m}(2) = 2*3^{m-1});
and the propositional composition itself ("if both branches are impossible,
the face is empty" is the whole warranted composition). The rider obstruction
proves a bridge is NEEDED; it does not supply one. No branch theorem, four-gap
exhaustiveness, "all other methods closed", or necessity/design-law sentence
survives.

**Defect record (pool2, lot 2).** The exact defects of the superseded
statement, each with the audit's finding:

| Defect | Audit finding |
|---|---|
| Carrier F1/F2 | L396 itself says both forced-structure arguments lack a fresh pass and remain owed. |
| SAT imported structure | L540--L542 do not warrant the entropy/pin-ceiling theorem, Cesaro theorem, universal occupancy split, DRS dichotomy, or DFA use consumed by the superseded statement. |
| DEEP imported structure | L402's canonical tail/typing, L544's quantitative objects, and L545's aggregate pricing are expressly source-only or undefined on their cards. |
| Branch exhaustiveness | The logical bounded/unbounded split does not imply that the listed consequences exhaust either branch. |
| Universal design law | Prices/no-gos for named instruments do not entail that EVERY SAT kill must use the toll or EVERY DEEP kill must use one chosen coset datum. |
| DEEP one-object bridge | L567 and L568 fail in the same batch; L548 stops at 3^{2k_1} and <8>, with no S-unit conductor transport or index-3 descent. |
| Four gaps called "exact" | Each of G1, G2/SEAM, price(DRS), and the coset inequality remains open; G2/SEAM has no owner statement. |
| Evidence coverage | The author leg checks only relocation metadata and the scalar deficit. |
| Contract (e) | L396, L402, L540--L545, L567, L568 are all tier 0; the first eight are substantively consumed by the superseded statement. |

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

- [x] Refuted as stated by the pool2 pooled verification (lot 2) and
  re-scoped in place onto the warranted conditional clause set; the defect
  record above carries the exact findings.
- [x] The surviving arithmetic stands with proof on this page (depth
  dichotomy, scalar displays, the rider obstruction with its mod-3/mod-8
  plus LTE derivation); `evidence/main.py` certifies the scalar displays in
  exact integer arithmetic.
- [ ]
  [[g2_divergence/L566_carry_four_gap_reduction/doors/cesaro_positive_density/_index|cesaro_positive_density]]
  (G1),
  [[g2_divergence/L566_carry_four_gap_reduction/doors/seam_gap/_index|seam_gap]]
  (G2/SEAM),
  [[g2_divergence/L566_carry_four_gap_reduction/doors/drs_pricing/_index|drs_pricing]]
  (price(DRS)),
  [[g2_divergence/L566_carry_four_gap_reduction/doors/coset_coherence_inequality/_index|coset_coherence_inequality]]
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
