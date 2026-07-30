---
name: g2_divergence/L585_regular_variation_capacity_package/verification_record
desc: |
  Adopted candidate verification record for the four Theorem R clauses,
  including the N9 evidence defect and its filing-time repair.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-07-29T23:28:42Z
---

# g2_divergence/L585_regular_variation_capacity_package/verification_record

An isolated fresh-context verifier audited the four frozen clauses 2a--2d at
commit `000f274e3b86af8167b2a0700c6a80094d9da96b`.  The claim-level
disposition and the verifier-authored executable leg are adopted locally in
this claim; no external worktree or session artifact is required to interpret
or rerun them.

Candidate verdicts in that report:

| Clause | Verdict |
|---|---|
| 2a, regular-variation floor | refutation-failed |
| 2b, fenced second-order sign | refutation-failed |
| 2c, resolvent corollary | refutation-failed |
| 2d, finite-antichain feasibility | refutation-failed |

The report found one promotion-blocking evidence defect rather than a
statement counterexample: the source lead's N9 norm and pointwise identities
were printed but not asserted, and a false
\(\lambda/(\lambda+1)\) denominator still reached the green sentinel.  The
primary evidence here repairs that defect in
`evidence/util/resolvent_assertion.py`; its exact finite-tail identity and two
planted mutations are aggregated by `evidence/main.py`.

The structurally disjoint verifier checker is preserved unchanged as
`evidence/verify/lot2_independent.py`; `evidence/verify/main.py` is the
mechanically specialized shared harness driver and does not change the frozen
checks.

This record makes no tier move.  The author and commissioning manager lie in
the same chain, so any assertion above tier 0 belongs to the commissioning
parent's countersign.
