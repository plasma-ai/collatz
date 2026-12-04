---
name: theory/models_computation/L12537_source_affine_fibre_examples
desc: "Three complete sources have exact positive affine fibre excesses, while all native cycle controls have only zero fibres."
tags: []
sources: []
id: L12537
statement: |
  For each of the three complete K=15601,A=24727 source words
  specified in the proof, select the sixteen least-magnitude nonzero
  rotation mismatch charges with stable index tie breaking and use
  M=2 and the full Sigma minimum interval. Count distinct affine
  functions with canonical lifts as in L12535. The exact (C,Z,odd)
  counts are respectively (894145,1,447060),
  (4792127132281026144460502309334885101,1,2396063566140513072230251154667442560),
  and (496018856771745069356844649,1,248009428385872534678422328).
  Every counted odd function has a finite literal even lift with the
  explicit family costs retained in the proof and evidence asset.
  For the four native positive 3x-1/5x+1 cycles and the terminal
  3x+1 cycle, each repeated 1,2,4 times at three stated native moduli,
  all 45 exact odd counts vanish and C=Z; their zero counts total
  28701018388472003. This is a finite computation, not ordinary
  3x+1 forcing or a minimum mass theorem.
status: proved
tier: 0
depends_on: [L12535]
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# theory/models_computation/L12537_source_affine_fibre_examples

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12537_source_affine_fibre_examples/_proof|_proof]]: Three complete sources have exact positive affine fibre excesses, while all native cycle controls have only zero fibres.

***

The [proof](_proof.md) gives the exact statement, derivation and limitations.

**Area frame.** [[theory/models_computation/_index|The computation chapter treats constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence/_index|retained executable evidence]] checks the stated finite
subjects, costs and controls. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/_index|source-affine argument]] keeps universal ordinary-source
forcing explicitly open.

**Dependency roles.** [[theory/models_computation/L12535_affine_fibre_counting/_index|L12535 supplies the interface used in the proof]].

## Roadmap

The stated result has no remaining obligation at author standing.
The nonterminal ordinary-cycle exclusion target remains open.
