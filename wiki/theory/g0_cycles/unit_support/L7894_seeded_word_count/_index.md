---
name: theory/g0_cycles/unit_support/L7894_seeded_word_count
desc: |
  In every feasible nontrivial seeded parameter range, the number of positive exponent words is smaller than the conductor.
tags: []
sources: []
id: L7894
statement: |
  For integers L>=2 and E>=L satisfying 3*2^E>4*3^L and
  17^L*2^E<=52^L, one has binom(E-1,L-1)<2^E-3^L.
  These inequalities are necessary for a nontrivial integral unit-3 word
  obtained by taking one positive periodic source and at least one fixed
  row, in any exponent order. Thus even all positive exponent words at
  that length and sum number fewer than the conductor. This is not an
  S-unit counting bound and does not exclude a structured zero numerator
  residue.
status: proved
tier: 0
depends_on: [L7892]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7894_seeded_word_count

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7894_seeded_word_count/_proof|_proof]]: In every feasible nontrivial seeded parameter range, the number of positive exponent words is smaller than the conductor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7892_fixed_seed_padding/_index|L7892 supplies the elementary convergence-through-15 check used in the application]].

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
