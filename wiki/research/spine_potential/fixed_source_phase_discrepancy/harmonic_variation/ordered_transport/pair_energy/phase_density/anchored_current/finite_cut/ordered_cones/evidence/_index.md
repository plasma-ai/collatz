---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence
desc: "Exact rational witnesses check full cone rows, source saturation, native graphs, and the stated counterexamples."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence/main.py
```

The same command with `python -O` executes the same checks. Dependencies are
the Python standard library and the repository `tools` checker. Runtime is
normally below one minute; arithmetic is integer and rational throughout.
Every failed obligation exits nonzero.

The entry point reconstructs the 22 exact feasible cone witnesses in
`assets/cone_rows.json`, checking their fixed source, all internal native
guards when applicable, every phase equation, ordered-prefix sign,
original-source pair, complete gcd and terminal evaluation. These witnesses
were discovered by floating linear optimization followed by exact rational
support reconstruction. The retained checker uses no optimizer, and no
failed numerical solve is evidence of infeasibility. The two witnesses and
odd mixture in `assets/source31_exchange.json` certify the full-cone repair
at source 31, $M=8,h=14$ without replaying the search.

Deterministically generated tests cover 51 simple-cycle rows on nine native
graphs, exact single-cycle content, bounded positive mixtures, 12 Bellman
graphs, and the fixed 27/31 saturation cases with $M=1,2,3$ and
$H=22,55,100,200$. Native CRT sources vary between fixtures; each fixture
checks the entire parity word against its one ordinary positive integer.
The fixed 27/31 tests do not change sources. All required inputs are in the
tree or generated from the explicit finite parameters in the code.

Additional tests cover the projective residue counterexample at six scales,
the reduced-center and endpoint products, restricted dyadic-sign overlaps,
the minus cycle, the finite five-map control, and translated all-odd sources.
The 5x+1 fair-reference inequality is proved algebraically in the research
page; no divergent five-map orbit is assumed or tested.

These are author evidence for finite identities and witnesses. The universal
cone and conditional native statements depend on their written proofs. No
infinite native realizer, asymptotic sampling theorem, least possible price,
strict PRICE estimate, independent audit, or verification-tier promotion is
claimed. No cached success output is required input.

`assets/README.md` and `util/README.md` describe the files in those
folders.
