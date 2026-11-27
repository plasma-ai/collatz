---
name: research/g0_cycles/nonlinear_supported_generation/row_operations/evidence
desc: "Exact cyclic inputs, accepted operation certificates, complete binary closures and native controls for nonlinear row generation."
tags: []
sources: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# research/g0_cycles/nonlinear_supported_generation/row_operations/evidence

[[research/g0_cycles/nonlinear_supported_generation/row_operations/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/main.py|main.py]]: ...

***

This evidence owns the finite witnesses for L9103–L9106 and the
[[research/g0_cycles/nonlinear_supported_generation/row_operations/_index|row-operation sketch]]. The analytic comparison and
isolation proofs remain prose arguments; finite replay does not establish
a universal positive-cycle supplier.

## Inputs and coverage

`assets/cyclic_sources.json` contains the exact positive native source and
target lists. The entry point checks each row, primitive period and
minimum. The fixed recipes, target words and parity-dual certificate are
explicit mathematical inputs in `util/constructions.py`; their tops,
support, exponents, ratio corrections, occupation and conductors are
recomputed. `util/examples.py` retains the single ordinary paths, the
native M17 slice, the full Laurent certificates and partial-factor donors.
The paths are specified by their starts and first terminal visit, with
no cached orbit file needed.

`util/closure.py` rebuilds the binary quotient closures from scratch;
`finite_closure_checks` tests every final numerator pair and denominator,
so the quoted 237 and 90 row counts are complete fixed points without a
height bound. The other closures have counts 17,7,2,3,3,4 for the native
offset 5, M17, M5, F13, F17 and offset 47 sources. Formal degree-one
membership is checked over Z with exact product certificates, not Q-rank.

The three-over-two inventory runs on native sources T_1 at 1, T_(3,-1) at 5
and 17, T_(5,1) at 13 and 17, T_47 at 65, T_5 at 347, T_137 at 41 and T_313 at 47;
it also runs on the ordinary paths from 2375 and 2639 to their first 5.
Numerator and denominator repetitions are allowed, cancellations removed,
and only genuinely new synchronized inputs are counted. All counts are
zero. This is the stated finite domain, not an all-arity classification.

The product-arrival checks retain the exact source/arrival pairs
(d,start,arrival)=(121,5,203),(181,11,125),(331,13,4043) and verify that
the entire target cycles introduce new support primes. No large offset
census or probabilistic extrapolation is required by these claims.

## Replay and limitations

From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/main.py

Default and `--quick` run the same full finite coverage. Runtime is about
twenty seconds, single-threaded, with exact Python integers and Fractions
and the shared Checker; no external symbolic package is required. Every
failed obligation exits nonzero even under optimization. Disposable
`output/witnesses.json` is regenerated and is not a premise. The accepted
control recipes retain their nonunit offsets. In particular, a successful
run does not certify an ordinary positive cyclic source, unit-integral
normalization of the targets, or independent verification.
