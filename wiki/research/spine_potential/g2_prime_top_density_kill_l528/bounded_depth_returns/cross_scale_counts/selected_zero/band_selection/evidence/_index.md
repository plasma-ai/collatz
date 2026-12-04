---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence
title: "Evidence for selected geometric bands and guarded switches"
desc: |
  Complete CRT profiles, ordinary source runs and native word families
  check the exact finite scope of the lacunary selected consumers.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:34:50Z
---

# Evidence for selected geometric bands and guarded switches

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/main.py|main.py]]: ...

***

This entry point supports the finite statements in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|the selected-band construction]],
its [run-scope account](../run_scope.md) and its
[guarded-switch tests](../guarded_switches.md). It checks formulas
supporting L4965-L4967, but does not replace their proofs or verify
the open uniform estimate L4968. Passing gives author evidence only,
not independent review, P5 exclusion or L528.

## Reproduce

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/main.py
```

The default check uses one thread, integers and rational fractions,
ordinarily takes under a minute and requires less than 4 GiB. It
writes no files and performs no network or random discovery search.
Inputs resolve relative to the entry point. Checks remain active
under `python -O`. The standard `--quick` option reduces the word
cost to 24 and profile band cap to 40, and omits the full permutation
families. It prints the reduced coverage explicitly; it does not
certify the omitted ranges.

## Inputs and coverage

The mathematical implementation dependency outside this folder is
the canonical
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/_index|affine CRT cylinder generator]].
It enumerates full first-crossing words and lifts their exact residues
to ordinary integers with every band, positivity and terminal guard.
Repository `Checker` and `evidence_parser` provide reporting only.

`assets/run_seeds.json` retains 72 exact positive source records:
the seed, requested run cost and witnessed complete run cost. These
were obtained by lifting finite depth-word cylinders. Their run costs
are replayed, not trusted as cached output. `assets/native_histories.json`
retains three ordinary edge witnesses in bands 60,91,136, including
the full words, affine states, endpoint depths and sources. The larger
band inputs were found by individual exact CRT word lifts; they
support memberships, not complete large-band counts or sampled densities.

The default entry point has seven check groups:

1. Replay all retained source runs, the 987 anchor occurrences, exact
   sufficient-window implications and relaxed-window comparisons.
2. Enumerate every depth word of cost at most 48, compare its common
   all-two response with appended emitted bits, distinguish every
   equal-cost response and verify the explicit denominator family.
   Check the positive signed fixed anchor and quinary band skip.
3. Reconstruct complete CRT sets for all eleven geometric families
   through band 60, all 48 pair and 37 triple prefixes, their 82 and
   30 nonempty cells, exact polynomial coefficients, block defects,
   owner charges and retained canonical profiles.
4. Enumerate literal selected pairs and triples on the small native
   graphs, check ordinary persistent-zero and mixed-zero controls,
   and retain the original nonzero band-40 edge.
5. Replay all six native history words, deposits and endpoint guards,
   test each coordinate with the independent direct predicates, and
   reconstruct the complete smaller bands needed for the failure of
   automatic smallest-band death.
6. Check every adjacent one-coordinate switch of the band-60 and
   band-91 witnesses, the exact carry law and real-interval failure.
7. Enumerate all guarded past-tail and future-multiset permutations
   of those two witnesses. Deduplicate, directly verify original
   memberships, restore current and terminal states separately, and
   recompute all selected counts and scaled pair defects.

The final group regenerates the integer families from small word
witnesses instead of requiring a large saved integer list. The finite
profile families overlap; they are not independent samples. A tested
restricted family's successful contraction supplies no bound for its
cross-terms with every other family.
