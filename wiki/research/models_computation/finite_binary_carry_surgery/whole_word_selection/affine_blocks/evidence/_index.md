---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence
title: "Evidence for phase quotients and affine block selection"
desc: "Recomputed exact word, ideal, compiler, native-phase and complete-height checks, with all finite domains and fixed witnesses retained in executable inputs."
created: 2026-10-28T12:40:00Z
updated: 2026-12-04T04:00:12Z
---

# Evidence for phase quotients and affine block selection

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/main.py

The same checks must pass with `python -O`. Use `--details` to print
the compact calculated witnesses and counts. The entry point uses
`tools.Checker`; every helper condition remains active under optimization.
No cached computation or file digest is trusted.

## Scope and arithmetic

The code uses exact integers, Fraction, and the installed python-flint
package for rational polynomials, determinants and Hermite normal form.
FLINT is restricted to one thread. The default run uses small finite
domains and is expected to take under a minute, with memory far below
4 GiB. It creates no output files. All fixed input words, tail lists,
expected counts and exact witnesses are literals beside the entry point.

It checks:

- The coprime phase quotient on 8,947 words and full support on
  128,232 distinct pairs. All pairs are checked through k=8; at
  k=9,10 the first 100 necklaces per type supply a fixed cross-section.
- The all-type quotient on 240 words, with 4,809 full-support pairs,
  including noncoprime types. The general support proof is L9594;
  these finite checks do not replace it.
- Ordered-seam formulas on 1,905 deterministic signed-offset inputs,
  original native and rational controls, and the exact offset-235 range.
- All coprime types 8<=k<=12 with 3^k<2^p<4^k, including the
  97,877 necklaces with k>=9. Norm-eligible sources, exact ideal
  classes, localized quotients and the width counterexample are
  recomputed. A direct combination generator checks the necklace
  recursion at small types; determinants check the resultant calculation.
- The separate coprime offset-pair domain through k=12 at common
  offsets <=200 coprime to 6. It is not all small-offset cycles.
- The scalar resonance examples, bounded carry rows and ordinary
  prefix failures; longer scalar runs through five copies of 1101.
- The full finite two-length compiler domains stated in the research
  pages, three native affine languages, every exact affine phase
  inequality, the fixed-map tail cutoff, and the 17-state graph with
  varying offsets over tails 0 through 8.
- Every positive closed tail word through six blocks over {0,2,3},
  the larger prime-resonance witnesses, native parities at every
  phase, both exact complete maxima, and the full doubled divisor.

## Limits and ownership

The general results are
[[theory/models_computation/L9594_phase_quotient_support/_index|L9594]]
and [[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]].
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/_index|owning argument]]
states the remaining arbitrary-source coverage gap. None of these
checks proves L526, certifies a nonterminal unit source, or earns an
independent verification tier. Native offset fixtures are verified at
their own offsets and are not transferred to offset 1 by division.

`util/README.md` describes the files in `util/`.
