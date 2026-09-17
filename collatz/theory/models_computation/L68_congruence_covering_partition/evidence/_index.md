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
updated: 2026-09-17T16:43:23Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence

[[theory/models_computation/L68_congruence_covering_partition/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/main.py|main.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/_index|verify/]]: Second-route check for L68, preserved from the fresh-context
adversarial verification round: three independent routes (tree
expansion of alive classes, definitional first-dip oracle, pure
lattice DP), the verifier's own Hopcroft minimal-DFA sizes, the
layer-2 threshold sweep, the sign-comparison legs whose witnesses
the repaired statement pins, and mutation probes. The wrapper
re-runs all four legs and diffs each JSON output against the
pinned verification record exactly. Exit 0 = green.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/ndk.py` holds the claim-local
machinery (expansion, hash-consed minimality, definitional oracle
and per-residue classifier, lattice DP, the all-class coverage
sweep and the per-first-dip-class lo sweep), `util/dfa.py` the
generic automaton operations used by the cross-checks.
