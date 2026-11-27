---
name: research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence
desc: "Finite exact replay of incoming fibers, inverse-tail enclosures, power-cone witness paths, lowest-layer congruences, carry restrictions, unequal-time mergers and the cycle and ray controls."
tags: []
sources: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/main.py

The program uses integer and rational arithmetic, the standard library and
`tools.Checker`. It takes a few seconds or less, has no reduced mode,
and raises or exits nonzero on a failed obligation, including under
Python optimization. Every input and witness parameter is embedded in
the code; no solver, network access or cached result is required.

The finite domain comprises the 167 nonroot states with 1<=j<=8,
1<=v<=63 and gcd(v,6)=1. It checks all 20,130 incoming edges through
ell=60, and constructs a rational enclosure including every later
exponent by the analytic tail bound. Direct panel-source edges retain
their actual targets, including the 100 outside the panel. The enclosures
are disposable output under `output/`; they are never read as premises.

Further checks cover 198 valuation-progression cases with odd m<100
coprime to 3 and 1<=r<=6; odd outward exponents through 129 and inward
exponents below 130; the residue-five paths at j=19,147,275,403, also
replayed as literal shortcut bursts; 333 lowest-layer target classes
7<=u<2000 with u=1 modulo 6 and their exponent rule through ell=60;
the exact rational comparisons for the constant 46; and 8,820 panel
incoming edges through ell=30 with overlapping positive ternary
valuations. It retains the unequal-time cross terms from the original
source atoms and all four genuine control cycles, together with the ray.
A small additional support-intersection check is explicitly finite.

The infinite families and exponent contradiction for
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|the finite-cone obstruction]]
are proved in that claim. The full inverse series and uniform constant for
[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|the restricted resolvent]]
are proved separately there. The remaining inverse, carry and collision
calculations are explained on the
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|owning research page]].
Finite replay is an arithmetic check of these arguments, not an
independent verification or a bound on arbitrary occupation horizons.
