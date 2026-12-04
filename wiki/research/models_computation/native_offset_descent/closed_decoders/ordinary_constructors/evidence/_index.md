---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/evidence
title: "Exact ordinary-constructor evidence"
desc: "Re-runnable affine, native, height and resonance certificates for L9703 through L9706 and scoped failed repairs."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:29:40Z
---

# Exact ordinary-constructor evidence

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/evidence/main.py
```

The default and `--quick` have identical coverage. Runtime is under one
minute on the reference environment; the largest direct rational witness
has approximately 2.4 million bits. Dependencies are the Python standard
library and the repository `tools.Checker` and `evidence_parser` modules.
Checks remain active under `python -O`. No cached success or scratch file
is read, and no output files are required.

The modules under `util/` verify:

- `alphabets.py`: every affine row, finite production coefficients, exact
  maximum formulas, the forced K-placement failure, actual source cut lattices,
  and positive native finite
  realizations for A/B and mixed 125/126 runs. These finite integer paths
  are not asserted to close as source cycles.
- `run_splitting.py`: every split for $2\leq h\leq8$, the denominator
  identity, 140 positive rational complete-height comparisons, the h=3
  arithmetic rescue and the specified odd-run sources.
- `renormalized_pairing.py`: three contractor slopes and native cylinders,
  the thresholds, affine and type identities at $\ell=1,2,4$, 108 rational
  complete-height comparisons above the threshold, and both resonance rescues.
- `resonant_residue.py`: the finite ordinary residue failure, modular-square
  evaluations of the closed rational prime-integral witnesses, and independent
  direct exact closure for the same words.
- `mismatch.py`: invariant slope valuations and all 60 common-return
  candidates, each with a leading-coefficient or tie obstruction.
- `recurring_slopes.py`: the 76 and six single-center rows, separated-Q
  identities, and exact closed rational height tie and increase.
- `supported_dual.py`: the bounded 1885 states, 104 exact loops and failed
  leading-height certificates.
- `controls.py`: both rational height directions, signed cycles,
  coefficient-five cycles, terminal repetitions and failure of transfer.

The finite checks calibrate the proofs; the proofs of
[[theory/models_computation/L9703_complete_ab_descent/_index|L9703]],
[[theory/models_computation/L9704_mixed_large_exponent_descent/_index|L9704]],
[[theory/models_computation/L9705_expansion_run_splitting/_index|L9705]] and
[[theory/models_computation/L9706_contracting_block_pairing/_index|L9706]]
supply the unbounded parameters and ordinary implications. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/limits|failed-repair analysis]]
states the scope of every obstruction. These are author checks, not
independent verification or universal ordinary-source coverage.
