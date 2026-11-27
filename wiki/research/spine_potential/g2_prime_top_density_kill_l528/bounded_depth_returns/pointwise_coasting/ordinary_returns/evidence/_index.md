---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence
title: "Exact ordinary-pair evidence"
desc: "Replays growing paid GE returns and complete ordinary futures, checks the rational anchor certificate and shadow tests, and preserves native controls, original prices and full depth envelopes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-29T04:22:02Z
---

# Exact ordinary-pair evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index|actual-merger sketch]],
including the finite clauses of
[[theory/g2_divergence/L9342_late_original_merger/_index|L9342's late merger]],
[[theory/g2_divergence/L9343_postbit_defect_growth/_index|L9343's post-bit defect]],
the exact example exponents in
[[theory/g2_divergence/L9344_finite_postbit_ge_words/_index|L9344's finite-word construction]],
the finite certificates of
[[theory/g2_divergence/L9345_growing_paid_ge_return/_index|L9345's growing return]],
the rational finite reduction of
[[theory/g2_divergence/L9346_aligned_constant_block_gap/_index|L9346's all-depth aligned bound]],
and the ordinary examples accompanying
[[theory/g2_divergence/L9348_common_future_minimum_conditions/_index|L9348's necessary minimum conditions]],
[[theory/g2_divergence/L9349_ge_repetition_index_bound/_index|L9349's repetition bound]],
[[theory/g2_divergence/L9350_polynomial_transport_critical_point/_index|L9350's polynomial transport obstruction]]
and
[[theory/g2_divergence/L9351_ge_two_arc_equivalence/_index|L9351's two-arc equivalence]].
It is not an independent review or an infinite ordinary exclusion.

Run the default full check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/main.py
```

It normally takes under 60 seconds and 1 GiB. The dependencies are
Python's standard library and the repository `tools.Checker` and
`evidence_parser`. Arithmetic is integer or `Fraction`, never
floating point for a mathematical decision; reported logarithms are
diagnostics only. The observed full check passes 34 named groups.
Each helper obligation is checked explicitly
and raises on failure, including under `python -O`.

Required inputs are [fixtures.json](assets/fixtures.json), which holds
the exact ordinary integers and the large source's parameters, and
[merger_words.json](assets/merger_words.json), the exact 713/712-letter
words selected from that fixed ordinary pair. The further
[growing_fixtures.json](assets/growing_fixtures.json) holds the two
short-bridge ordinary inputs, their expected clocks, the six finite
lifting examples and the rational output cycle word. These are exact
inputs and mathematical observations to be recomputed, not cached
success output. The checker recomputes
both complete ordinary histories, compares their words with the asset,
and independently computes deposits and residues from the strings.
No discovery log, cached success output or private file is required.
The additional [minimum and polynomial fixtures](assets/minimum_polynomial_fixtures.json)
retain the long ancestor, the 69-block ordinary word and its exact
source exponent, and the fixed 2053/1027-bit pair. These observations
are likewise recomputed from the inputs.

The complete checks include:

- Both literal original-pair carries on positive three, signed three
  and native five; actual point mergers at 9/4 and 270271/8445;
  native-cycle counterexamples to the density-only drift rule.
- All proper positive prefixes of the two ordinary entry fixtures,
  followed to actual repetition. Exhausting a cap is an error. The
  109 and 108 complete banks determine global peaks and first common
  input points, not merely hits inside a chosen horizon.
- Moving odd-count returns, full-future record failure, first-height
  returns and their exact gap recurrence. Literal A and B branches
  include native-five deposits 7 and 9 for A and the signed cycles.
- The unchanged pair $61\,2^{6897}-1$ and its half-prefix: all
  post-bit cuts, price retention, full-$D$ values, first merger and
  complete 1,2 tails. Full-$D$ uses L9336's ternary cutoff; reaching
  1 permits exact early handling of its tail, not truncation.
- The source-coordinate collision forms and whether each vanishes
  at $y_0,\zeta,x_0$, with each word domain checked separately.
- Exact lifting parameters for $M_1M_0^{K-1}$, $2\le K\le8$.
  For large $K$ only modular exponentiation is performed; the large
  ordinary source is specified by formula. The complete orbit is
  asserted only for $K=3$.
- All four local two-block growing returns; the short original bridges;
  complete $5\,2^{3091}-1$ and $2^{28015}-1$ futures and their fixed
  half-prefixes; exact bit boundaries, price losses and mergers.
  The larger complete futures are streamed. Full $D=6$ at each
  merger is computed as $\max_r(3d(T^r(z))-2r)$ through the
  periodic tail; the maximum future valuations 14 and 17 are
  recorded separately.
- The rational anchor's initial 213 phases, output cycle and two
  period multipliers. L9346 proves why this finite certificate
  covers all depths of a constant-$M_1$ episode.
- Two constant-block sources with complete unmatched-clock tests,
  twelve-block tests for eight aligned prefix states, and the
  explicitly capped switched-anchor examples. Only the constant
  block certificate has an all-depth extension.
- Four finite binary shadow words, their exact ordinary sources and
  interval classifications over every real continuation; separate
  modular post-bit realizations of those words. The error-span
  result L9347 and the infinite real-symbolic counterexample have
  prose arguments and do not follow from the finite examples.
- The long cheaper ancestor of a later GE state, including complete
  original histories, local price conditions and the failure of an
  initial output pump on the unchanged 270271/8445 pair.
- A single fixed 69-block ordinary source, checked by modular
  exponentiation, with 62 distinct post-bit length-six factors.
  Its complete future is not claimed. The two arcs and integer
  reconstruction interval are checked by exact rational arithmetic.
- Quadratic and cubic relations on unchanged literal-prefix pairs;
  all eight formal two-input-block/one-output-block transports;
  the complete 2053/1027-bit pair and the actual 270271/8445 cuts;
  discriminants, critical-point valuations and both native controls.
  Every auxiliary-form evaluation declares whether its coordinate
  is the original integer or a current output state.

Native-five scans at cap 2000 are finite control computations; a
missing repeat certifies no complete future. No positive-three
full-depth cutoff is applied to that map. The asymptotic monomial
argument and the universal finite-word construction rely on their
prose proofs, not an extrapolation from checked exponents.

`--outdir PATH` selects disposable JSON output; its default is the
ignored `output/` directory. This output is never evidence by itself.
The inherited complete 270271/8445 lift and palette fixtures remain
with the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|original-source evidence entry point]].
