---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify
desc: |
  Second-route check for L68, preserved from the fresh-context
  adversarial verification round: three independent routes (tree
  expansion of alive classes, definitional first-dip oracle, pure
  lattice DP), the verifier's own Hopcroft minimal-DFA sizes, the
  layer-2 threshold sweep, the sign-comparison legs whose witnesses
  the repaired statement pins, and mutation probes. The wrapper
  re-runs all four legs and diffs each JSON output against the
  pinned verification record exactly. Exit 0 = green.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence/verify

[[theory/models_computation/L68_congruence_covering_partition/evidence/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/aut.py|aut.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_l68d.json|expected_l68d.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_layer2.json|expected_layer2.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_main.json|expected_main.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_mutation.json|expected_mutation.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/l68.py|l68.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/l68d.py|l68d.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `l68.py` (three independent routes: alive-class
tree expansion carrying exact (a, rho, T^j(rep)); a definitional
first-dip oracle by direct orbit simulation; a pure
(level, odd-count) lattice DP), `l68d.py` (full-level DP-vs-tree
diff and the k = 16 sign-extension attack), and `aut.py` (the
verifier's exact automata toolkit: Hopcroft, Moore,
canonicalization) were written by the fresh-context verifier of
the spectral band from the L68 statement and _proof.md prose alone —
no author evidence code read before freezing. They are committed
here verbatim: `aut.py`
and `l68d.py`
match the verification's freeze record; `l68.py`
as recorded at harvest handoff. These are the
two legs that produced the refutation witnesses behind this
claim's repair — preserved as permanent machinery, alongside the
author evidence's re-authored versions of the same checks.

**What it re-establishes.** The affine identity on every alive
class (rep <= 2^12); partition P1/P2 by tree-vs-oracle agreement on
all residues (k <= 10, all rigs) with exact P2 arithmetic;
staircase P3 on exact powers; N3(k) to k = 40 and N5 to k = 12 by
the class-free lattice DP; minimal ND_k sizes to k = 22 by the
verifier's own Hopcroft (vs the authors' suffix hash-consing); the
layer-2 all-class threshold sweep (b = +1 rho >= 0, first-dip lo
bound with max exactly 1, the (3,-1) piece inventory to j = 12);
the sign-comparison legs with the pinned witnesses — numeric counts
match while G_partition_map_equal and X_map_equal_k16 are FALSE
exactly as the repaired statement records (the set-system
difference: 1 mod 4, ND_2 {'11'} vs {'10'}, diffs 2/4/2048 at
k = 2/3/12, first-diff table at k = 16); and both mutation probes
(corrupted drift, corrupted rho sign). The pinned records
(`expected_*.json`) are the verifier's own result files; the
wrapper demands exact equality, so every witness value is part of
the gate.

**Running it.** `python3 run.py` (~8 s; exact integer arithmetic in
every verdict; exit 0 = green). The preserved scripts print one JSON
object per leg and carry no exit discipline of their own, so the
wrapper runs each leg in a scratch cwd and fails unless the output
equals the pinned record.
