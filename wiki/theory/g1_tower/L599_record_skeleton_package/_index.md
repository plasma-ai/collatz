---
name: theory/g1_tower/L599_record_skeleton_package
desc: |
  L599 (the record-skeleton package): the exact bookkeeping the
  record-financing currency uses, on one row — mandatory decrement
  rate, financing horizon, clearance caps, carry tax,
  last-argmax-is-pd, tie-safe pd-reset propagation, terminal-reset
  deferral inflation, and the (★) score/bank identity by citation.
  Bookkeeping consolidation; bounds nothing; not a discriminator;
  plus-lane (3x+1) only — the twin carry has the opposite sign (the
  5→7→10→5 fence on the card). Map: T.
tags: []
sources: []
id: L599
statement: |
  THE RECORD-SKELETON PACKAGE — the exact bookkeeping the
  record-financing currency uses; plus-lane only, bounds nothing,
  opens no door. Setting exactly L577's: positive shortcut-T orbit,
  a_k = v2(x_k+1), B_k = 3a_k − 2k, anchors ρ_i with depths d_i,
  exits e_i = ρ_i + d_i, gaps g_i = ρ_{i+1} − e_i ≥ 1, mantissas
  m_i = (x_{ρ_i}+1)/2^{d_i} odd, clearance Q_i = D3(x_{e_i}), pd per
  L527; L3 = log2 3, c = 5 − 3L3 > 0,
  f_i = 1 + (2^{g_i}−1)/(3^{d_i} m_i), ε_i = log2 f_i > 0.
  (a) MANDATORY DECREMENT RATE: B_t ≤ 3·log2(x_0+1) − c·t for every
  t ≥ 0 (exact integer form 2^{a_t + t} ≤ 3^t·(x_0+1)).
  (b) FINANCING HORIZON: for EVERY anchor i (no pd hypothesis, no
  positivity hypothesis), with M = max_{h>i} B_{ρ_h} (attained), the
  first attainer j of M is precisely the first pd anchor after i, and
  Q_i = max(0, 3d_j − 2(ρ_j − e_i)). For consecutive pd anchors the
  witness windows [e_i, ρ_j] are pairwise disjoint (ordered;
  e_j > ρ_j).
  (c) CLEARANCE CAPS: at every pd anchor,
  Q_i ≤ 5d_i ≤ 5·log2(x_{ρ_i}+1); the (E,O)-financing cap,
  divergent-tail even budget, and packing correction are L578(a)–(d),
  CITED VERBATIM, not restated.
  (d) CARRY TAX: per anchor hop, THEOREM U gives
  log2 m_{i+1} = log2 m_i + L3·d_i − d_{i+1} − g_i + ε_i with
  ε_i > 0 exactly (the sign-site is the Mersenne carry
  2^{g_i} − 1 > 0); over H hops on a pairwise-distinct-value segment,
  Σ ε_i < log2(H+1) (L579(vi), cited).
  (e) LAST-ARGMAX-IS-PD: every anchor attaining M = max_{h>i} B_{ρ_h}
  (first, last, or tied) is pd. No uniqueness is claimed.
  (f) PD-RESET PROPAGATION (positive face, tie-safe): if Q_i > 0 then
  the immediate reset term attains — 3d_{i+1} − 2g_i = Q_i — IF AND
  ONLY IF the next anchor ρ_{i+1} is pd; being immediate it is then
  the first pd anchor after i. Carry may tie at the reset boundary
  (seed 27, anchor r = 18): the alternatives are NOT exclusive and
  any case split gives reset tie priority. NO such iff is asserted at
  Q_i = 0, where clipping destroys the argmax information (seed 3,
  anchor 0: next anchor pd, raw margin −3).
  (g) TERMINAL-RESET DEFERRAL INFLATION: for consecutive pd anchors
  i < j with Q_i > 0 and h the anchor immediately preceding j (so
  ρ_j = e_h + g_h): 3d_j − 2g_h = Q_i + 2(e_h − e_i) — the deferral
  of the terminal reset inflates the required spike by exactly two
  units per deferred exit step.
  (h) THE (★) SCORE/BANK IDENTITY rides this package by citation: per
  anchor hop D_i := B_{ρ_i} − B_{ρ_{i+1}} satisfies
  D_i = 5d_i + 2g_i − 3d_{i+1} = 3β_i + c·d_i + 5g_i − 3ε_i
  (β_i = log2(m_{i+1}/m_i)); statement, proof and evidence live on
  theory/g1_tower/L599_record_skeleton_package/flat_face_identity ("The
  identity" section), which this card cites and does not restate.
  FENCES: bookkeeping only — every part is an exact
  identity/inequality in standing currency; nothing here is a
  discriminator, a divergence statement, or door movement.
  PLUS-LANE ONLY — twin symmetry is NOT asserted and is FALSE as a
  sign-blind transport: for the twin map T_−(x) = (3x−1)/2 (x odd),
  x/2 (x even), with twin depth d = v2(x−1), the positive cycle
  5 → 7 → 10 → 5 is one anchor hop with (d, m, g, d', m') =
  (2, 1, 1, 2, 1) and exact hop equation
  m'·2^{d'+g} = 3^d·m − (2^g − 1) = 8, so the twin telescope factor
  is 1 − (2^g − 1)/(3^d m) = 8/9 < 1, not (d)'s
  1 + (2^g − 1)/(3^d m) = 10/9 > 1, and its logarithmic error is
  negative, not positive; a sign-adjusted twin analog may exist but
  is not claimed here. The initial segment fence and quantifier
  discipline of L577 are inherited verbatim. [map: T]
status: proved
tier: 0
depends_on: [L527, L577, L578, L579, L379]
created: 2026-07-30T05:50:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L599_record_skeleton_package

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L599_record_skeleton_package/_proof|_proof]]: Proofs (a)-(g) of the record-skeleton package: the 3/2-per-step
decrement rate, the first-attainer identity from L577(B)'s closed
form under the clip, the pd clearance cap from L577(E), the carry
tax from THEOREM U with L579(vi)'s telescope, argmax/pd dominance,
the tie-safe positive-face iff, and the deferral substitution; (h)
rides by citation on the flat-face lead.

[[theory/g1_tower/L599_record_skeleton_package/evidence/_index|evidence/]]: Independent exact-integer harness for the record-skeleton package:
parts (a)-(g) checked at every time/anchor/hop of every swept orbit
— every Q_i = 0 anchor included — with the exact-rational carry-tax
telescope and four mutation controls (drop-3^t, first-deep-anchor,
iff-at-Q=0, drop-deferral-term), all required to fire.

[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/_index|flat_face_identity/]]: The flat face is priced: a hop with zero score drop (the maximal
clearance face Q = 5d) pays from the mantissa bank — per hop
(2m)^15 > 2^(d+25g), so no Mersenne-type anchor hops flat; per run
the source bank is exponential in the landing depth. Elementary +
effective (THEOREM U + 3^5 < 2^8 + L579(vi)'s telescope). Surviving
complement named: the drop rail, which the Archimedean clock funds
for free. Bounds nothing about L527.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the
record-financing program whose bookkeeping this row consolidates]].

## Significance

The record-financing currency's bookkeeping, consolidated onto one row:
every exact identity and inequality the currency's displays consume —
the decrement rate, the financing horizon with its first-attainer
witness, the clearance caps, the carry tax with its Mersenne sign-site,
the argmax/pd dictionary, tie-safe reset propagation, and the deferral
inflation law — with the (★) score/bank identity riding by citation.
Bookkeeping consolidation: it bounds nothing, opens no door, and is
never a discriminator — and it is plus-lane only. The fence
witnesses are part of the statement: the seed-27 reset tie (anchor
`r = 18`) and the seed-3 `Q = 0` clip (anchor 0, raw margin −3) pin
exactly where (f)'s iff lives and where it is not asserted, and the
twin cycle `5 → 7 → 10 → 5` (hop factor `8/9 < 1` against (d)'s
`10/9 > 1`) pins why no sign-blind twin transport is claimed.

## How to verify

[_proof.md](_proof.md) carries proofs (a)–(g) — a few lines each from
L577's closed forms; (h) is consumed by citation: statement, proof and
evidence live in this claim's
[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/_index|flat-face identity package]]
("The identity" section), never restated here. Consumed rows:
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (A), (B), (D),
(E) (the anchor vocabulary, the closed form, THEOREM U's carriage, the
pd criterion),
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](a)–(d) (cited
verbatim, never restated),
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi) (the Σε
bracket, cited), [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
(the `D3`/pd definitions), and
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U
(tier 1, fenced to the hop identity). L29(i) enters (d)'s
divergent-orbit qualification as a bare-id read. `evidence/main.py` is
an independent implementation checking (a)–(g) in exact integers with
four mutation controls, every `Q_i = 0` anchor included — plus-lane
only, so the statement's twin fence is not its ground.
`evidence/verify/` preserves the adversarial pass's structurally
disjoint harness runnable, with the exact bounded rerun command on
its README: every relevant time/anchor compared directly with every
later one (no suffix-array primitive), the standing boundary family
included, the three plus-lane boundary controls, and the exact
twin-cycle certificate behind the statement's fence.

## Current standing

Proved, tier 0 — author-recorded. An independent fresh-context
adversarial pass adjudicated the pre-repair statement
refuted-as-stated on two counts, repaired and disclosed here: (1) the
unqualified "twin-symmetric throughout" clause fell to the exact
twin-cycle counterexample now standing as the statement's PLUS-LANE
ONLY fence; (2) the load-bearing imports — L577(A),(B),(D),(E),
L578(a)–(d), L579(vi) — then stood below independent verification,
so parts (b), (c) and (d) inherited provisional standing (the
propagation rule, disclosed loud; promotion is not this card's to
make); L577 reads tier 0 in the live ledger, the independent grade of its
review being void, so part (b) inherits provisional standing from it; L579
reads tier 1
on the record filed under its
`evidence/verify/refutation_review/`, while L578 reads
tier 0 (author-recorded, for want of a retained record of its own),
so part (c) still inherits provisional standing from it. The plus-lane
package (a)–(h) itself —
the `Q = 0` fence, the seed-27 tie, the all-anchor predecessor
convention, and the exact score/bank algebra included — survived the
pass's attacks at full strength. The repaired statement is
author-recorded — not tier 1; its re-verification is owed. The pass's
structurally disjoint harness is preserved runnable under
`evidence/verify/`. Every proof re-walked whole within the authoring
chain with zero gaps; nothing here promotes.

## Known consumers

- [[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]]
  — the currency's bookkeeping entries read this row's parts.
- [[theory/g1_tower/L593_first_attainer_financing_law/_index|L593]] — its
  statement is (b)'s positive face plus the record ledger; the
  all-anchor clip form lives here.
- [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  — the door's price displays consume (d)'s carry tax.
- The carry-chain bound lead on L527's ladder — it composes (c)'s cap
  with L577(C)'s carry.

## Roadmap

- [x] Statement, proof, and runnable evidence filed.
- [x] Independent fresh-context adversarial pass — pre-repair
  statement adjudicated refuted-as-stated (the twin-symmetry clause;
  the L577/L578/L579 imports then standing below independent
  verification); the twin clause is repaired to the PLUS-LANE ONLY
  fence with the exact `5 → 7 → 10 → 5` counterexample on the card,
  the import standing is disclosed in Current standing, and the
  pass's harness is adopted under `evidence/verify/`. The plus-lane
  package (a)–(h) survived whole.
- [ ] Fresh-context re-verification of the repaired statement.
- [ ] The L577/L578/L579 foundations at independent verification: all
  three went through the batch pass; L577 reads tier 0 in the live
  ledger (the independent grade of its review is void), so part (b)
  inherits provisional standing from it; L579 reads tier 1 on the record
  filed under its `evidence/verify/refutation_review/`, so part (d) does
  not inherit provisional standing from it, while L578 reads tier 0
  (no report or grade of that pass is retained under its
  `evidence/verify/`), so part (c)
  inherits provisional standing from it until its record is retained.

**Next:**

1. Re-verification of the repaired statement.
