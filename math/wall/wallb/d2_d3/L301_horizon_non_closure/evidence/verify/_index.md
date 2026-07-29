---
name: wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify
desc: |
  Candidate independent verification code: horizon-family/depth-budget reproduction and statement-wording regression. Deterministic,
  exact arithmetic, exit 0 = all named checks pass. The source report was
  graded void on a reporting-ceremony omission, so this code carries no tier
  or refutation warrant unless a contract-complete pass later adopts it.
  Distinct wallb_verify2 keeper legs are now adopted below;
  adoption is custody only and asserts neither tier nor refutation.
tags: []
sources: []
created: 2026-07-26T08:17:53Z
updated: 2026-07-26T15:41:46Z
---

# wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify

[[wall/wallb/d2_d3/L301_horizon_non_closure/evidence/_index|..]]

[[wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify/exactlog2.py|exactlog2.py]]:
wallb_verify2's directed-rounding exact logarithm primitive.

[[wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify/l301_families_leg.py|l301_families_leg.py]]:
wallb_verify2's family, forcing, and depth-budget attack.

[[wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify/leg_a_families_and_budget.py|leg_a_families_and_budget.py]]:
verifier-authored leg written blind from the frozen statement and proof,
integers only: verifies the depth-budget bijection by an ALGEBRAIC route
(per-word affine endpoint increment with 3^o odd, where the author enumerates
residues into a set and counts), checks the LTE closed forms to j = 2000, the
five families at the horizon on a deep grid past 2^190, the LTE ladders, the
non-constancy exhibit behind the wording finding, and the cone rows, and
reproduces the census histograms at n in {16, 18, 20} by forward simulation
(named honestly as a reproduction, not a disjoint leg). Exit 0 = green.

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
`stress.root` copied `l301_families_leg.py`, `exactlog2.py` byte-for-byte from
the isolated `stress.root.wallb_verify2` vehicle (report commit `f7460d0`, frozen
claim pin `c4f63274ec2969223b6bda01b5f6321a74d6e370`) after grading the report.
Each adopted executable was run from this in-tree directory.  This adoption is a
custody/provenance act only: it asserts no tier and no refutation.  Those verdicts
live on the claim card and derive from the whole report, not from possession of code.

The vehicle's author-code rerun products are declined: they only rerun the
claim's existing `evidence/main.py` and add no maintained independent
primitive.
