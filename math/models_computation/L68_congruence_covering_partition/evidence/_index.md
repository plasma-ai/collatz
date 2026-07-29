---
name: models_computation/L68_congruence_covering_partition/evidence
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
updated: 2026-07-28T10:09:56Z
---

# models_computation/L68_congruence_covering_partition/evidence

[[models_computation/L68_congruence_covering_partition/_index|..]]

[[models_computation/L68_congruence_covering_partition/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.1 s --quick, ~0.4 s full):
alive-class enumeration per rig with affine sibling identities asserted
against direct T-orbits, the recorded survivor tables and |ND_k|min
sizes (hash-consing cross-checked by Moore minimization and path
counts), the Beatty staircase and partition arithmetic, the definitional
drift oracle on all residues, an independent lattice DP to k = 40
pinning N3(40), the layer-2 dichotomy (b = +1 coverage and per-first-dip
lo sweeps with T^j-fixed-point attainers; (3,-1) failing on exactly
1,755 pieces), the DC1/DC2 sign comparison (identical numerics,
partitions differing on 2/4/2048 residues), and two mutation probes.

[[models_computation/L68_congruence_covering_partition/evidence/verify/_index|verify/]]:
Second-route check for L68, preserved from the fresh-context adversarial
verification round: three independent routes (tree expansion of alive classes,
definitional first-dip oracle, pure lattice DP), the verifier's own Hopcroft
minimal-DFA sizes, the layer-2 threshold sweep, the sign-comparison legs whose
witnesses the repaired statement pins, and mutation probes. The wrapper re-runs
all four legs and diffs each JSON output against the pinned campaign record
exactly. Exit 0 = green.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/ndk.py` holds the claim-local
machinery (expansion, hash-consed minimality, definitional oracle
and per-residue classifier, lattice DP, the all-class coverage
sweep and the per-first-dip-class lo sweep), `util/dfa.py` the
generic automaton operations used by the cross-checks.
