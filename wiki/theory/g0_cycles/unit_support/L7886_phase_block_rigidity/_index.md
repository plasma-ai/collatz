---
name: theory/g0_cycles/unit_support/L7886_phase_block_rigidity
desc: |
  Integral concatenations of source-period rotations repeat one phase when the source span is below twice the larger period multiplier.
tags: []
sources: []
id: L7886
statement: |
  Let mn_i+c=2^a_i*n_(i+1) be a positive odd integer cyclic source,
  where m>=3 is odd, c in {-1,1}, k is its length and A=sum a_i.
  Set X=2^A, Y=m^k, and R=max n_i-min n_i. Concatenate any positive
  number of rotations of the full source word and normalize periodically.
  All block-boundary states lie between the original minimum and maximum.
  If all those boundary states are odd integers and R<2*max(X,Y), every
  boundary equals the selected source phase and every selected phase has
  the same state. Thus an ordinary normalized concatenation only repeats
  that source phase; in a least-period source no nonconstant phase list works.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:27Z
---

# theory/g0_cycles/unit_support/L7886_phase_block_rigidity

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7886_phase_block_rigidity/_proof|_proof]]: Exact argument, boundary hypotheses and literal controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
complete at its stated scope and has no independent verification warrant.
It does not prove a positive-cycle exclusion or a source-forced supply of
accepted rows.

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py

The elementary identities and literal witnesses are unconditional. The
executable separately labels its complete support-closure computations as
conditional on L7856 section 3; that premise is not used in this proposition.

## Roadmap

The stated result is complete at author standing. Its application and the
remaining supplier are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|the product and deflation analysis]].
