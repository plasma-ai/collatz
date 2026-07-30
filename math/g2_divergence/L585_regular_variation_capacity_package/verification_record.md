---
name: g2_divergence/L585_regular_variation_capacity_package/verification_record
desc: |
  Adopted candidate verification record for the four Theorem R clauses,
  including the N9 evidence defect and its filing-time repair, and the
  root's non-author countersign that warrants the tier-1 assertion.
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

The author and commissioning manager lie in the same chain, so any
assertion above tier 0 belongs to the commissioning parent's countersign.

## Root countersign (the tier-1 warrant)

The root (the commissioning chain's non-author parent) countersigned the
package: verdict ASSERTED (radio `D603BD9C`). The countersign's own grounds,
re-run at the root's seat and judged from printed output: the primary
evidence including the N9 repair (both planted mutations rejected); the
preserved lot-2 verifier at real exit 0 (after curing a local environment
fault — an env fault, not a reproduction failure); the mechanical grading
contract check (115 structural checks, inventory matching the grading
record); the independence and seed-exclusion checks re-derived from the
committed report (git-archive extraction at the frozen pin, no working-tree
reads, structurally disjoint routes, cause-probed merge-base move, empty
inbox); and a card-fidelity spot-check of clause 2a against the audited
restatement. The countersign cures the author-equals-commissioning-manager
defect, so the tree warrants tier 1 on clauses 2a–2d as stated, subject to
the full card-to-report fidelity walk at the row edit — executed at that
edit: all four clause statements on the card agree with the audited
restatements in the commissioned report (2a spot-checked by the root; 2b's
first-order coefficient and oscillatory-delta fence, 2c's resolvent
identity and 2a-exclusion, 2d's two-clause gauge iff antichain-packing
criterion walked at the edit). The committed evidence outputs were
path-scrubbed at the same edit (machine-local absolute paths removed from
the output logs and results, per the countersign's repair flag; all legs
re-run green after the scrub).
