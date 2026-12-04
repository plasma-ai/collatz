---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence
desc: "Exact finite tests preserve complete source content, plane transitions, native conductors and the stated controls."
tags: []
sources: []
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:34:38Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence/main.py
```

The default recomputes the complete finite domain documented in `main.py`,
using the shared explicit checker, also under `python -O`. Expected runtime
is below two minutes and memory below 1 GiB. No network or solver is used.
All cutoffs and mechanical words are exact inputs specified in the helper
code; no discovered witness is omitted. The source-pair comparison also
reads the retained `cone_rows.json` and `source31_exchange.json` inputs
under the adjacent `ordered_cones/evidence/assets/`, through paths resolved
relative to the scripts. The generated JSON in `output/` is disposable
diagnostic output, never an input or a cached success warrant.

The checks cover the determinant inequality, full primitive content, the
original-source congruences and within-block departure phases, the fixed
121 transition, the fixed 27/31 segment identities, the formal tail
counterexample, and both map controls. Formal tapes, finite ordinary
realizers and the same ordinary source across horizons are separately
labelled. Floating values and logarithms are summaries; integer and
Fraction comparisons decide the asserted arithmetic obligations.

Universal statements rely on the proofs of
[[theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_index|L10719's determinant consumer]],
[[theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_index|L10720's source cutoff and transition]] and
[[theory/models_computation/pair_trace/L10721_native_prefix_plane_transport/_index|L10721's content and phase transport]].
No finite test proves their hypotheses universally, upgrades their author
standing, or supplies the full fixed-cut current estimate.
