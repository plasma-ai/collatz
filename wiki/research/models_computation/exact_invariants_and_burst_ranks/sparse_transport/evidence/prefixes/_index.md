---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes
title: "Exact compatible-prefix evidence"
desc: "Recomputed cycle-head guards, all mixed-prime prefix realizations, finite inverse closure and original-source boundary controls."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:37:56Z
---

# Exact compatible-prefix evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/main.py|main.py]]: ...

***

This supports the finite assertions in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|the compatible-prefix construction]]
and L5164--L5166. All standing is author-recorded; no independent
review or convergence proof is claimed. L5167 is an analytic cost
bound and does not rely on a finite moment computation.

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/main.py

The default run takes seconds on a recent workstation; allow a few
minutes on a slower machine. It uses exact Python integers and fractions,
the repository environment and the local `util/` modules. Every input
is stated in those modules. No network, cached verdict, private file or
external data is read. Nothing is written. Failed obligations exit
nonzero, also under `python -O`.

`--quick` omits only the nine longer negative-17 head panels and the
32868-state inverse closure. It is not evidence for that closure clause.
The full run checks:

- A separate direct enumeration of all 171 states of rank at most 512
  against the complete two-head inverse algorithm, on all 70 targets.
- 310 direct negative-17 head examples, the exact coupled residue
  modulo 3^117, the 36-step composed quotient identity and its payment.
- All valuation-permitted negative-17 heads, excursion rungs and fiber
  roots at the nine finite source panels tabulated on the owning page.
- Complete smaller two-head exclusions at the four stated sets of
  pre-descent roots, with every halving tail under the proved bound.
- Every captured-cycle residual pair in the two evolved hard-source
  windows: 1005 and 1380 tests, with 68 and 97 class-merger phases.
  All compatible mixed prefixes are reconstructed without a guessed
  offset or ternary cutoff: 37 and 48 certificates, none with a rank
  below its original record. Both positive and rational shadow words
  are replayed. The result concerns slope-matched class mergers.
- Every odd-depth explicit prefix at the five stated sources; the
  positive (55,1) partners with quotient clocks (7,8) and (7,10),
  and literal lifts of the whole class with correction norm at most15.
- 16752 legal negative-carry transitions, 252 carry-minus-one mismatch
  phases, and 225 complete common-cycle phases with their first exits.
- The height-seven counterexample, the principal quotient-boundary
  merger, the positive witness missed by a capped height-priority
  schedule, and the exact sideways counterexample H=283.
- The full uncapped inverse closure of all 21 principal pre-descent
  roots inside rank 14979412324540: 32868 states and 1487799 incoming
  trials. The queue must empty and no state may have smaller original
  rank. These counts are recomputed, not consumed as a cached verdict.
- Native 3x-1 and 5x+1 burst cycles, their quadratic positive-source
  energies, and the simple ray's linear energy.

`util/incoming.py` contains the complete inverse enumeration and closure.
`util/compressor.py` contains residual-pair evolution and coupled prefix
realization. `util/heads.py` holds the exact family inputs and congruence
recipe. `util/controls.py` checks the finite witnesses and scope boundaries.
The infinite statements use their retained proofs; the finite evidence
does not establish global cycle capture, global selection or residual
occupation decay.
