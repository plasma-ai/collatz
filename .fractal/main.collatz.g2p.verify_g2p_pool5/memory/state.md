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
- Lot 3, lead section (D): the displayed interface is false as written because
  \(L_N\) is constrained only by \(a_N\ge P_N2^{-L_N}\) and is never defined
  to be minimal.  At the live macro prefix
  \((P,Q,C,\bar r,a)=(3,8,1,5,2)\), both \(L=1\) and \(L=4\) are admissible
  but their \(F=H-L\) values differ by three bits.
  Defining \(L_N=L_N^{\min}\), or stating an existential admissible-\(L\)
  theorem, repairs the result; the repaired floor-log and nested-residue
  equivalences survived terminal-first bit lifting.
- Lot 4, lead section (E′): the one-way sufficient parity criterion survives.
  For any positive realizer, even \(b_N\) forces
  \(m_0+S_N\ge2^{H_N}\); bounded \(S_N\) makes infinitely many such indices
  impossible.  Backward endpoint generation checked the exact onset and
  threshold.  The section's words “not necessary” have no supplied infinite
  converse counterexample and should be read as “not claimed necessary.”

## Open docket

- Lot 5, L571 grading record: audit adoption completeness, exact fence,
  preserved harness rerun, grader attribution, and claimed structural
  disjointness; do not re-audit L571 mathematics.
- Lot 6, L302 repointed row: reconstruct M1–M5 from the card alone and test
  whether L571 supplies every use after the repoint.  The live row is proved,
  stale, tier 0.

The inbox and subscription tables are empty.  The current parent-side live
ledger carries L568 proved tier 0, L571 proved tier 1, and L302 proved/stale
tier 0.
