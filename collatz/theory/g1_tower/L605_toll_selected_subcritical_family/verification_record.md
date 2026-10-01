---
name: theory/g1_tower/L605_toll_selected_subcritical_family/verification_record
desc: |
  Adopted verdict of record for the first independent adversarial cycle
  on this card, graded accepted: refuted-as-stated on the evidence
  surface plus the batch citation rule (forced-false subcritical
  decisions accepted, clearance not independently recomputed, a
  decorative selector count gate, and the declared L604 dependency
  failing the batch rule), while the RESTRICTED-family mathematics
  survived the independent attack whole and mint fidelity was exact at
  the restricted scope. No tier move.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-08-04T23:27:19Z
---

# theory/g1_tower/L605_toll_selected_subcritical_family/verification_record

***

An isolated fresh-context reviewer audited this card whole at
commit `aca633b3f2da7d2e677e98f97ccf10bf3372f157`; the verdict was
graded accepted. No tier move: the row entered and left at tier 0.

**Verdict: refuted-as-stated**, on these surfaces:

1. The exact subcritical predicate accepts forced-false decisions at
   ATS0 pair 19 and ATS2 pair 22 (the run still exits 0).
2. The checker assigns `Q_i` from the claimed formula instead of
   recomputing the suffix maximum independently (`Q_10 := 1` stays
   green).
3. The selector count gate is decorative.
4. The declared L604 dependency fails the batch citation rule: L604's
   own row was refuted-as-stated (on evidence) in the same batch, and
   the live ledger records L604 at `proved | 0`. **This leg clears
   when L604's row passes a future cycle** — the condition is recorded
   here with the verdict.

**The RESTRICTED-family mathematics survived the independent attack
whole**: the precision-doubling Hensel inverse, the suffix-max
clearances, the `Fraction` height bounds, and the binary-lift
representative search — `d_0 = 24` first indices 20/23, clearances
84/80 through 87076/87072, 34 schedules `d_0 = 24..40`, and the
saturation family `2^N − 1`, `2^N − 3`, `2^N − 5` at `N = 32, 64, 96`;
red control: ATS0 pair 19 has negative exact margin.

**Mint fidelity exact at the restricted scope**:
`(R, beta) = (4/3, 1/4)`, both offsets, every `d_0 >= 24`, TENDING H1,
DIV*, density one, `R_N -> infinity`, no nonnegative realizer.

The regating repair (exact-vector assertions, independent suffix-max
recomputation, named firing controls) is the OPEN ITEM on the card's
roadmap. The reviewer's instruments are adopted unchanged under
`evidence/verify/` (`check_l605card.py`, the independent exact leg,
green on the live tree; `audit_author_gating.py`, the pinned-defect
reproducer — exits 0 exactly while the ungated defects reproduce).
Rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L605_toll_selected_subcritical_family/evidence/verify/check_l605card.py
! python3 collatz/theory/g1_tower/L605_toll_selected_subcritical_family/evidence/verify/check_l605card.py --negative-control
```
