---
name: theory/models_computation/L68_congruence_covering_partition/evidence
desc: |
  Machine evidence for L68: alive-class enumeration with exact
  orbit data, recorded survivor tables and exact |ND_k|min,
  staircase and partition arithmetic, definitional oracle to
  k = 10, lattice DP to k = 40, layer-2 dichotomy (per-first-dip
  lo sweep with T^j-fixed-point attainers, coverage sweep, 1,755
  pieces), the set-level partition diff between the b signs
  (2/4/2048 residues at k = 2/3/12), and mutation probes. Exact
  integer arithmetic; quick ~0.1 s, full ~0.4 s.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-09-18T22:31:09Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence

[[theory/models_computation/L68_congruence_covering_partition/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/main.py|main.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|verify/]]: Independent verification material for L68: the earlier fresh-context
reviewer harness, a leg without a report that confers no tier, and
refutation_review_4b32b39b7/, the graded refutation-charge whole-claim
review at subject revision 4b32b39b7 with the reviewer's legs, nine
mutation probes and the grader's recount. The wrapper re-runs the four
harness legs and diffs each JSON output against the pinned record
exactly; exit 0 = green.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/ndk.py` holds the claim-local
machinery (expansion, hash-consed minimality, definitional oracle
and per-residue classifier, lattice DP, the all-class coverage
sweep and the per-first-dip-class lo sweep), `util/dfa.py` the
generic automaton operations used by the cross-checks.
