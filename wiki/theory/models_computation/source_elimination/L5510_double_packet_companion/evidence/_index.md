---
name: theory/models_computation/source_elimination/L5510_double_packet_companion/evidence
desc: "Exact native words, rank inequalities, original labels and complete positive control cycles."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T23:04:53Z
---

# theory/models_computation/source_elimination/L5510_double_packet_companion/evidence

[[theory/models_computation/source_elimination/L5510_double_packet_companion/_index|..]]

[[theory/models_computation/source_elimination/L5510_double_packet_companion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5510_double_packet_companion/evidence/main.py

The entry point uses the shared retained helper `wiki/research/models_computation/recursive_source_guards/evidence/util/coverage.py` and its `assets/coverage_inputs.json` input beside the research evidence driver. It reads no scratch files or cached success. All arithmetic is exact and all failures remain active under optimized Python. The finite checks supplement the owning proof; they do not prove coverage of all original sources or award independent verification.

The double check composes both38-letter words and the20-letter adapter,
recomputes their exact binary guards, and verifies all odd-checkpoint
rank inequalities at ell=10,h=27. The proof extends these inequalities
monotonically in both parameters. The asset's double_packet_witness and
adapter_witness retain ell,h,K,u for two full original-orbit checks.
They were obtained by CRT from the displayed guards; the evidence
checks their equations directly rather than trusting discovery output.

The same entry point checks the qualification. The phase_originals retain
the exact ell,h,K,u of two counterexamples; complete finite orbits verify
their stopping phases, every packet shortening and every eligible
same-core level. A10000-step safety limit causes failure if reached; it
never supplies an absence conclusion. The retained originals finish
within that bound. The bounded inverse panel tests depths<=22 at every
source clock from head entry to the first rank decrease, with no value
pruning. Its negative result is only for that domain. The old-mode adapter
panel has lifts0,1,2,10,13,18,21, exponents-12..12 and clocks<=128;
its exact affine targets are declared in the helper. It has no all-clock
consequence.

The cofactor_original and precision_switch_K inputs reproduce the
cofactor and renewed-precision examples. The reserve_certificates are
accepted positive affine words and original/companion progressions;
coefficients, every native parity, rank eligibility and signed boundaries
are recomputed for their full cylinders. Failed exploratory searches
are not certificate inputs. A separate exact rank calculation pays the
j1 class by forward descent.

Dependencies are Python's standard library and the repository `tools` package.
Arithmetic uses integers and exact rational numbers. Runtime is normally
under a minute, with no Lean or external service. All four complete native
control cycles are checked in every mode.
