---
name: state
desc: Current six-lot verification state, surviving facts, and next adjudications.
tags: []
sources: []
created: 2026-07-30T23:00:03Z
updated: 2026-07-30T23:00:03Z
---

# state

The report of record is `report/report.md`; preserved independent code is under
`harness/`.

## Filed

- Lot 1, lead section (A): the exact digit-extraction result survives.  The
  proof is the odd first normalized tail term plus later terms divisible by
  four.  The evidence tree has one ancillary prose/dead-code defect:
  `review_audit.py` computes an unused float despite the all-exact description.
- Lot 2, lead section (B): the generic text falls at
  \(P=3,C=-2,i=0,\ell=1\).  Its written `s_i<P` strip condition holds, but the
  lifted endpoint \(-1\) is not the least residue \(2\).  Adding \(C>0\), or
  spelling the strip \(0<s_i<P\), repairs this boundary; all intended corner
  identities survived backward-generated checking.

## Open docket

- Lot 3, section (D): adjudicate whether the selected anchored exponent
  \(F_N=H_N-L_N\) is genuinely defined at the claimed strength and whether
  “up to one bit” supports all three convergence equivalences.  Attack
  \(r_N=0\), bounded/nonconvergent \(S_N\), choice of \(L_N\), and the imported
  realization equivalence.
- Lot 4, section (E′): adjudicate the sufficient parity criterion only.
  Re-derive the onset \(b_N=m_N\) and the per-even-index certificate
  \(m_0+S_N\ge2^{H_N}\); do not consume section (E)'s mod-8 branch result.
- Lot 5, L571 grading record: audit adoption completeness, exact fence,
  preserved harness rerun, grader attribution, and claimed structural
  disjointness; do not re-audit L571 mathematics.
- Lot 6, L302 repointed row: reconstruct M1–M5 from the card alone and test
  whether L571 supplies every use after the repoint.  The live row is proved,
  stale, tier 0.

The inbox and subscription tables are empty.  The current parent-side live
ledger carries L568 proved tier 0, L571 proved tier 1, and L302 proved/stale
tier 0.

