---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence
title: Evidence for source-clock selection
desc: |
  Portable exact replay of source pullbacks, full clock palettes, synchronized sections and run-junction controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Evidence for source-clock selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence/main.py|main.py]]: ...

***

Run the complete checker with the repository environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence/main.py
```

The default checks use only Python integers and exact fractions. They run in
seconds on a typical workstation and use less than 1 GiB for the depth20
binary enumeration. There is no reduced default and no external dependency
beyond the repository environment. The explicit integer fixtures and finite
ranges are retained in `util/`; required inputs do not come from generated
output. Reports are recreated in ignored `output/`. A failed obligation gives
a nonzero exit, including under `python -O`; all conditions use explicit
checks. The shared `Checker` reports each required leg.

The implementations in `util/levels.py` replay the literal original and
partial-clearing recurrences and compare direct raw content against its
factored formula. Actual paid-row evaluation uses the existing portable
first-return helpers under
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/util/`.
Their statements and limits are those of
[[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|L4915's paid original first-return image]].

The checks cover:

- complete paid four-zero rows at originals61356 and69026, with full gcd,
  both primitive coefficients, exact nonzero evaluation and coefficient price;
- the source1026 least-residue counterexample, attained ceiling at2, exit6
  plateau, source38 circuit, all8190 binary words through length12, and two
 400-cut formal controls;
- every binary cylinder through20 macros, independently reproduced through12,
  and each least source's literal prefix,1277 terminal-phase comparisons and
 1268 eligible paid lifts;
- all32766 neighbor-center cylinders through14,1386 adjacent-center transitions,
 1540 moving period windows,2543 paid lifts and190 paid determinant comparisons;
- the one-source endpoint driver, the whole17180-row positive-conductor clock
  palette, all offsets at right cuts26 through48 for the383 content test,
  and actual right-anchor lifts after moving both cuts;
- all synchronized top rows on the explicit nine- and twenty-macro sources,
  the60 paid signed pencil combinations, the two stated primitive-repetition
  fixtures,81 selected junction-content identities, the complete modulus13
  phase cycle and2664 nonzero native quinary rows;
- the inherited4591/6811 terminal-phase controls and the complete134-row
  same-source reset.

The exact fixture parameters and prices are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/finite_witnesses|the finite-witness account]].
The universal algebra in L10256–L10258 is proved on their claim pages;
these finite tests are refutation tests of its interfaces and examples, not
an independent review or an infinite-source exclusion certificate. No cached
success output supplies mathematical standing.

`util/README.md` describes the files in `util/`.
