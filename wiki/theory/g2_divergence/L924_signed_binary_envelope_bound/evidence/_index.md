---
name: theory/g2_divergence/L924_signed_binary_envelope_bound/evidence
desc: |
  The complete rational depth-one signed-envelope certificate, replayed
  on exact reachable carry graphs with boundary and mutation controls.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L924_signed_binary_envelope_bound/evidence

[[theory/g2_divergence/L924_signed_binary_envelope_bound/_index|..]]

[[theory/g2_divergence/L924_signed_binary_envelope_bound/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It forwards to the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|shared SAT evidence driver]].
The asset has `B=K=1`, `S=d=2`, signed integer costs, every source
policy, every even potential, and every potential on the six-state
odd graph. The checker reconstructs the whole graph with no length
cutoff, checks every initial, edge and accepting-terminal inequality,
and verifies the bit-length baseline. The written proof supplies
the universal positive-language and orbit implications.

Separate finite controls compare exact rank formulas through 4096
and carry outputs below 2048. They expose the failure of either
component used alone. Mutated potentials, a missing reachable state,
an erased baseline and a noncanonical terminal bit are rejected.
The checker uses standard-library rational arithmetic and needs no
solver. No depth-two certificate is included or inferred.
