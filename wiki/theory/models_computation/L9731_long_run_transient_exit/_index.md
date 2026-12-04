---
name: theory/models_computation/L9731_long_run_transient_exit
title: "L9731: Long-P transient states and their native Q exit"
desc: "An infinite height-decreasing native transient has an explicit Q exit and exact count debt, but finite ordinary fixtures reach the terminal cycle."
tags: []
sources: []
id: "L9731"
statement: "Let P=12122,Q=1212122, z=(13x-319)/93312, and H,G be the L9717 normalized affine states. Assume every normalized source cut mentioned below is a positive integer congruent to10 modulo13 (as holds on a closed ordinary P/Q source). For an ordinary source prefix P^r, r>=8, with a positive odd integral H(z) or G(z), the tails displayed in the proof followed by exponent4 repetitions have type(2r+8,8r-8), all productions below (16x-4)/3, and common positive odd integral endpoint R_r(zprime)=16L*zprime/(13*3^(3r+13))+1/13, where L=16628004660076039 and zprime=P^r(z). If Q follows, its first target exponent is6 for even r and5 for odd r, and the explicit positive state J_r in the proof is reached. The deficits are(3r-8,8) before Q and(3r-2,19-a_r) after it. Same-type P^rQ extension and pure-Q repayment to H/G are impossible in the stated affine-identity classes. Ten ordinary finite-source fixtures nevertheless reach1 below the source height; no recurring target or universal nonterminality is asserted."
status: "proved"
tier: 0
depends_on: ["L9717", "L9718"]
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# L9731: Long-P transient states and their native Q exit

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9731_long_run_transient_exit/_proof|_proof]]: An infinite height-decreasing native transient has an explicit Q exit and exact count debt, but finite ordinary fixtures reach the terminal cycle.

***

Let P=12122,Q=1212122, z=(13x-319)/93312, and H,G be the L9717 normalized affine states. Assume every normalized source cut mentioned below is a positive integer congruent to10 modulo13 (as holds on a closed ordinary P/Q source). For an ordinary source prefix P^r, r>=8, with a positive odd integral H(z) or G(z), the tails displayed in the proof followed by exponent4 repetitions have type(2r+8,8r-8), all productions below (16x-4)/3, and common positive odd integral endpoint R_r(zprime)=16L*zprime/(13*3^(3r+13))+1/13, where L=16628004660076039 and zprime=P^r(z). If Q follows, its first target exponent is6 for even r and5 for odd r, and the explicit positive state J_r in the proof is reached. The deficits are(3r-8,8) before Q and(3r-2,19-a_r) after it. Same-type P^rQ extension and pure-Q repayment to H/G are impossible in the stated affine-identity classes. Ten ordinary finite-source fixtures nevertheless reach1 below the source height; no recurring target or universal nonterminality is asserted.

This is an author-recorded result, tier 0. No independent or formal
verification is asserted. The [_proof.md](_proof.md) gives the argument
and separates its finite certificates from its infinite deductions.

**Dependency roles.** [[theory/models_computation/L9717_isolated_expansion_peak_descent/_index|L9717 supplies the two input states]]; [[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]].

**Evidence.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/_index|The exact executable checks and their domains]]
are rerunnable from an ordinary clone. They do not prove an external
analytic premise or certify universal source coverage.

## Roadmap

Find a source-dependent return from J_r that restores both counts and closes ordinarily below the unchanged global maximum, or prove terminal rejection using the entire closed source. Local reached-state guards alone are false. The displayed finite mixed-return failures do not exclude this next construction.
