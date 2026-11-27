---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence
desc: "Exact integer and rational checks reconstruct all declared literal-cone and spectral tests without discovery software."
tags: []
sources: []
created: 2026-10-28T23:49:45Z
updated: 2026-10-28T23:49:45Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/main.py
```

The full check has no reduced mode. It is single threaded, uses less than
2 GiB and normally finishes within two minutes. The helpers use only the
standard library; the entry point uses the repository Checker. Every
obligation remains active under `-O`. There is no cached-success input.

`assets/literal_cone_inputs.json` contains the thirty primitive native source
words and full forcing/modulus data, their positive pole-five mixtures,
three exact separating functionals with complete finite domains, the repeated
rational-source mask, smoothing inputs and signed/multiplier controls.
`assets/source_module_inputs.json` contains four complete ternary separator
domains and rational functionals, five admitted alphabet-four mixtures,
localized source-rotation coefficients and the two spectral join inputs.
These are mathematical certificates and exact domains, not solver verdicts.

The entry point reconstructs every target row and cofactor, all complete
declared finite families, and both unrestricted joins. The latter process
3,640,210 and 587,860 half-words respectively and cover all positive words
with counts (21,34) and (18,30), without an alphabet or prefix bound.
The polynomial factor and each spectral annihilator are checked exactly;
the outer candidate set suffices for the rational-span separation. No
floating-point matrix rank or primality assumption is required.

The pole-five group has 29,189 active obligations and the source-module
group 6,454. These counts delimit the replay, not its mathematical standing.
The written proofs justify the general conditional consumer and the finite
reductions. No ordinary literal supplier, independent review or solution of
L526 follows from the checks.
