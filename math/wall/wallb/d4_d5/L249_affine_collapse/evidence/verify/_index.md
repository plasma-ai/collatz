---
name: wall/wallb/d4_d5/L249_affine_collapse/evidence/verify
desc: |
  Candidate independent verification code: word-side affine-collapse reproduction
  including negative starts. Deterministic, exact arithmetic, exit 0 = all named
  checks pass. The source report was graded void on a reporting-ceremony omission,
  so this code carries no tier or refutation warrant unless a contract-complete
  pass later adopts it. Distinct wallb_verify2 keeper legs are now adopted below;
  adoption is custody only and asserts neither tier nor refutation.
tags: []
sources: []
created: 2026-07-26T08:17:53Z
updated: 2026-07-26T15:41:46Z
---

# wall/wallb/d4_d5/L249_affine_collapse/evidence/verify

[[wall/wallb/d4_d5/L249_affine_collapse/evidence/_index|..]]

[[wall/wallb/d4_d5/L249_affine_collapse/evidence/verify/l249_affine_leg.py|l249_affine_leg.py]]:
wallb_verify2's backward-solve affine-collapse reproduction.

[[wall/wallb/d4_d5/L249_affine_collapse/evidence/verify/leg_a_wordside.py|leg_a_wordside.py]]:
The Wallb Verify steward's word-side attack, written blind from the
frozen statement and proof at the pin: the depth-5 census is
rebuilt with zero orbit enumeration (valuation words enumerated
combinatorially, residue classes by parity-lifting, cell counts by
exact arithmetic-progression counting over the window) and its
sha256 must equal the committed joint_census.md value for all six
(q, c); the collapse identity is checked via the closed form rather
than the author's recursion, with negative odd seeds exercised
throughout.

***

**Provenance and grade fence.** Written from the frozen statement by the Wallb
Verify steward and copied byte-for-byte into this corpus location by the
commissioning manager, Stress Root. The steward's report was graded **void**
because it omitted the named vehicle/full claim paths and its Independence
section omitted required merge-base/clean-state facts. This executable is useful
computational evidence, but its adoption alone must not assert tier 1, a
refutation, or a completed verification channel. A later contract-complete pass
may cite it only after independently checking provenance and rerunning it.

The companion `leg_b_rerun.sh` is declined: it only archives and reruns the
claim's existing author evidence and adds no maintained independent primitive.


**wallb_verify2 keeper adoption.**  The commissioning manager
`stress.root` copied `l249_affine_leg.py` byte-for-byte from the isolated
`stress.root.wallb_verify2` vehicle (report commit `f7460d0`, frozen
claim pin `c4f63274ec2969223b6bda01b5f6321a74d6e370`) after grading the report.
Each adopted executable was run from this in-tree directory.  This adoption is
a custody/provenance act only: it asserts no tier and no refutation.
Those verdicts live on the claim card and derive from the whole report,
not from possession of code.

The vehicle's author-code rerun products are declined: they only rerun the
claim's existing `evidence/main.py` and add no maintained independent
primitive.
