---
name: research/g0_cycles/nonaffine_words/quotient_images/evidence
desc: "Exact literal certificates, all-scale threshold, complete denominator minimum and tested content normalization."
tags: []
sources: []
created: 2026-10-27T18:23:55Z
updated: 2026-10-27T19:33:11Z
---

# research/g0_cycles/nonaffine_words/quotient_images/evidence

[[research/g0_cycles/nonaffine_words/quotient_images/_index|..]]

[[research/g0_cycles/nonaffine_words/quotient_images/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g0_cycles/L2798_changed_count_quotient_images/_index|L2798's literal transport]],
[[theory/g0_cycles/L2799_quotient_window_threshold/_index|L2799's sharp window threshold]],
and [[theory/g0_cycles/L2800_denominator_14303_minimum/_index|L2800's complete denominator class]].
It also checks the explicit scope counterexamples in the owning research.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/quotient_images/evidence/main.py
```

The default and `--quick` both retain the full check. Runtime is normally
under two minutes in the author check. Only exact standard-library integers/fractions and
the repository's `Checker`/`evidence_parser` are used. A failed obligation
exits nonzero even with Python optimization enabled. No Lean or external
service is required. Disposable products are written only to ignored
`output/`.

The 31 records in `assets/controls.json` are accepted literal certificates
from the declared source-only residue boxes. They retain source and target
words, map parameters, selected residues and indices, full denominators and
original ranks. The checker reconstructs their fixed points and rejects a
one-unit residue mutation. It then replays all three search radii and the
complete finite analyses, rather than trusting saved success output.

The local modules have mathematical roles: `changed.py` solves literal
words and the prescribed two-phase constraints; `quotient.py` builds the
source-only candidate graphs; `scope.py` checks splices and enumerates the
complete denominator class; `scale_scan.py` checks every scale cell in the
stated bounded intervals; `windows.py` reduces and checks all positive
scales and all eligible forcing-295 targets; and `content.py` tests the
adaptive window schedule and common-content repair.

The residue boxes are odd p<=31, q=2^s with 1<=s<=24, R in {0,1,3},
with p=186793 additionally on its named source. Odd-modulus tests use
q=|2^A-m^K|^h for 1<=h<=4 where the residue domain is defined. Negative
results in these boxes are finite observations only. The universal claims
use the explicit mathematical reductions on the claim cards. No check
establishes ordinary uniform coverage or independent verification.


The same entry point checks
[[theory/g0_cycles/L2801_four_state_closure_component/_index|the conditional four-state component]]
and [[theory/g0_cycles/L2802_terminal_circuit_inference/_index|the terminal/circuit refutation]].
`assets/four_state_rows.json` retains the U_12 unit-rational row and its
scaled integer forcing-2428309 row, including every value, lift and residue.
`assets/anchor_rows.json` retains the two forcing-295 radius128 outputs.
These are exact inputs from the stated source constructions; the checker
reconstructs every row and rejects a one-unit anchor-residue mutation.

`long_run_component.py` checks five affine coefficient identities and the
complete declared sample domain: one to three blocks with 3<=r<=16,
positive determinant, source minimum at least three and primitive source
presentation. Exactly 138 samples meet these guards. It checks literal
target valuations, whole denominators, original ranks, mixed-block seams,
the two saved rows, the native multiplier/forcing defects and the negative
U_13 control. The infinite conditional theorem uses the displayed proof,
not extrapolation from these samples.

`block_anchors.py` reconstructs both complete terminal censuses, the exact
boundary-only minimax errors, the 119 source-ratio scales at the declared
radii and the exact shrinking-tail bound. `seven_fold.py` retains the
seven-normalizer control and its failed full congruences.
`contracting_states.py` retains the finite contraction graph;
`context_states.py` constructs the accepted components and replays all
four rejected words at both graph sizes and both lookahead bounds. The
pure product obstruction to pointwise contraction is proved in the research
text and needs no finite-search inference. All helpers are under `util/`.

All 49 driver obligations pass with Python optimization enabled. This is
author evidence only. No finite test supplies ordinary source coverage.
