---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence
desc: "Exact source reconstruction, mode denominators, affine-root and prefix-tail tests, and unit bracketing with a finite minimum exclusion."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/main.py

The same command with `python -O` retains every mathematical obligation.
The entry point uses the repository Checker and evidence_parser, Python
integers and Fraction, and the eleven source words in `assets/sources.json`.
Both internal modules use explicit failing checks, not removable assertions.
Typical runtime is a few seconds with memory below 1 GiB. No quick subset is
defined. Disposable reconstructed rows go only to ignored `output/results.json`.

## Inputs and coverage

The exact positive exponent words are retained from the source fixtures in
the parent rectification evidence and the branch_rectification evidence.
Forcing83066005 is the factor-19 scaling of the forcing4371895 word.
Each source is reconstructed from d rho(w)/(2^sum(w)-3^len(w)), then every
ordinary edge and closure is checked; no cached cycle or status field is used.
The forcing-7 cycle with word (1,3) is an additional explicit control for
the a<2t qualification; its unit half target is the trivial cycle.

`util/exact_modes.py` checks reduced forcing and both mode denominators at
every phase, the positive and signed affine roots, failure of unchanged
literal half-factorization at every source rotation, and the exact greedy
word decoder. It enumerates the full positive half-word domains only for
the declared forcings59,2741,2617, with native counts0,0,504 and unit
counts0,0,0. Every accepted native target is replayed as an ordinary cycle;
the nearest translated witness also receives normalized bounds, endpoint,
signed charge and upper carry checks. Negative 3x+1 cycles and the named
3x-1/5x+1 controls are reconstructed with their actual signs and periods.

`util/prefix_checks.py` checks every phase and every eligible positive tail
of lengths1..3 on eight retained sources, then lengths4..6 on the two
inhabited counterexample scales. It tests direct D-divisibility independently
of the prefix congruence, reconstructs each accepted target and checks the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs|full list of endpoint obligations]]. Exact domain and
acceptance counts, explicit shifts and charges are pinned in `main.py`.

The unit jump checks reconstruct both the small (3,5) example and the
nontrivial (17,27) family. For the latter they test k=35,39,47 and replay
the ordinary base path. The infinite family follows from the formula in
[[theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing/_refutation|the refutation]],
not from those three samples. The empty-cell proof uses one exact product
inequality and all99 odd candidates3..199, each followed until it descends
below itself. This is the full domain of the stated minimum reduction.

## Warrant and limits

The driver checks author evidence for L7929-L7932 and the associated
mathematical constructions. It is not an independent examination. It proves
neither existence nor nonexistence of a closed ordinary unit source in the
stated source domain, and does not assert a general transfer barrier. Native
successes retain their forcing, and both source modes and full unit D are
never inferred from a one-mode or finite-path test.
