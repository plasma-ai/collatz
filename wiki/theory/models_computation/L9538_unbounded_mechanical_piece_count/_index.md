---
name: theory/models_computation/L9538_unbounded_mechanical_piece_count
desc: "Literal sub-record Collatz paths can require arbitrarily many mechanical or narrow-height pieces."
tags: []
sources: []
id: L9538
statement: |
  For every N>=1, x0=2^(3N+1)-10 has a literal shortcut 3x+1 path with
  parity (011)^N, length 3N, and endpoint y=2*9^N-10 strictly above all
  earlier values. Any partition into pieces that either parse into critical
  one-odd blocks of lengths 1 or 2, or have pure log-height width less
  than log2(3), uses at least ceil(3N/47) nonempty pieces.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9538_unbounded_mechanical_piece_count

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9538_unbounded_mechanical_piece_count/_proof|_proof]]: Author-recorded proof of L9538, including its hypotheses, exact scope and limitations.

[[theory/models_computation/L9538_unbounded_mechanical_piece_count/evidence/_index|evidence/]]: Literal positive-integer coverage counterexamples, with exact mechanical phase propagation and minimum piece counts for each retained path.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9538_unbounded_mechanical_piece_count/_proof|proof]] gives the
complete argument and its scope. The [local executable evidence](evidence/_index.md) reruns its finite checks. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

Replace a constant-piece cover by an aggregate endpoint budget. Signed excursion costs cannot be replaced by net drift without proving control of cancellations.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
