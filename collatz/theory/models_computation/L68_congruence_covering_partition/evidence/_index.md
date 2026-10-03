---
name: theory/models_computation/L68_congruence_covering_partition/evidence
desc: |
  Machine evidence for L68: alive-class enumeration with exact
  orbit data, survivor tables and exact |ND_k|min, staircase and
  partition arithmetic, definitional oracle to k = 10, lattice DP
  to k = 40, layer-2 dichotomy (first-dip lo sweep with its
  attainers, coverage sweep, the 48 (3, -1) piece entries with the
  1,755 / 1,767 comparison counts, member-side sweep to n < 2^16),
  the set-system diff between the b signs (2/4/2048 at k = 2/3/12),
  and mutation probes; quick ~0.1 s, full ~0.6 s.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-03T02:23:58Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence

[[theory/models_computation/L68_congruence_covering_partition/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/main.py|main.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|verify/]]: Verification material for L68: the earlier fresh-context reviewer
harness (a leg without a report, no tier); the graded review of
2026-09-18 that refuted the piece clause as stated (PASS, no tier);
and the fresh blind review of the repaired statement as of 2026-09-19
(refutation-failed; PASS, tier 1 asserted), each with the reviewer's
legs, its probes or controls as diffs and the grader's recount. The
wrapper re-runs the four harness legs against the pinned record
exactly; exit 0 = green.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/ndk.py` holds the claim-local
machinery (expansion, hash-consed minimality, definitional oracle
and per-residue classifier, lattice DP, the all-class coverage
sweep with the (3, -1) piece inventory, the member-side piece sweep
and the per-first-dip-class lo sweep), `util/dfa.py` the generic
automaton operations used by the cross-checks.

`assets/frozen_subject/` retains `main.py`, `util/dfa.py` and `util/ndk.py`
as they stood on 2026-09-18, the subject of `verify/refutation_review/`, at
their repository paths, taken from the history on 2026-10-03 while it held
those bytes; that record's `mut/run_mutations.py` and the `mut/` page's
recipe read the frozen programs from this copy, not from the history.
