---
name: theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence
desc: |
  Exact support witnesses, native clock/projection checks, and finite signed-phase construction tests.
tags: []
sources: []
created: 2026-10-29T00:50:00Z
updated: 2026-10-29T00:56:52Z
---

# theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence

[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|..]]

[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/main.py|main.py]]: ...

***

The entry point is [main.py](main.py). From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/main.py
```

The full check takes about 30 seconds and uses the repository Python
package plus the standard library. There is no reduced mode. Obligations
use explicit failures through the shared Checker and remain active under
`python -O`. Outputs are disposable and written only under ignored
`output/`.

## Coverage

The checker replays all eight originals for each retained two-slack
counterexample at heights 40 and 102; all 16384 modulo-256 tail covering
cases; all seven calibration originals, the sixteen-boundary witness and
five native controls; the exact height-75/90 local phase failures and the
height-90 reflected-cell failure; complete full-carry and common-interval
trees through height 8; independent direct original-core checks; the
clock-strip integer constants and rational geometry; reference-volume
crosschecks and high-height enclosures; and exact Fourier convolution
and first-modulus projection tests. Complex DP samples are explicitly
noncertifying diagnostics.

The assets `two_slack_40.json` and `two_slack_102.json` retain complete
prefixes, valuation words and endpoints of the exact occupancy witnesses.
The checker independently regenerates those values from the listed
original residues. All other inputs are explicit in the checker sources.
No input depends on a private path, a search log, or a cached success.

## Limits

The unbounded clock/projection and three-slack statements need their
written mathematical proofs. The finite covering lemma is exhaustive
only over its stated finite quotient. The small core tests prove neither
HIGH nor CORE2 and do not extend their range to h>=71. Reference moments
are not native conditional laws. No D16 or whole-conjecture result is
certified. The evidence and proofs are author-recorded, not independent
verification.
