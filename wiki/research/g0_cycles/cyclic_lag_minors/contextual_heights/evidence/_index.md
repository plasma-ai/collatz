---
name: research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence
desc: "Exact replay of paid affine contexts, closed bridges, macro-height reductions, finite gap graphs and cyclic core parsings."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence

[[research/g0_cycles/cyclic_lag_minors/contextual_heights/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/main.py
```

The default and `--quick` modes have identical full coverage. The driver uses
one process, exact integers and `fractions.Fraction`, with explicit exceptions
underlying `tools.Checker`; checks survive optimized Python. It creates a new
ignored output directory on each invocation, so cached reports cannot satisfy
a check. A failed module gives a nonzero exit. No network, Lean or external
symbolic package is used. Runtime is several minutes on the retained sources.

## Inputs and checked clauses

The sibling `height_rotation/evidence/assets/sources.json` supplies the exact
five stress words, comparison profiles, native signed and multiplier-five
sources, eighteen interleavings, and the native offset control. The input is
resolved relative to this file, not to the current working directory.

* `assets/mixed_bridge_choices.txt` records the actual 160294 choices of the
  eight-denominator blocks; zero denotes numerator 5 and one numerator 7.
  Its retained constants are E=27227 and the prefix/suffix generated from
  the ordinary shadow 1279. The replay checks every needed minimum and seam
  inequality analytically and reconstructs the complete ordered numerator.
* `assets/ifs_tail_digits.json` records all 763 numerators and the complete
  28-word alphabet. The replay regenerates that alphabet, checks each chosen
  branch and both seams, and independently rebuilds all 7294 literal rows.
* `assets/convergents.json` holds only the thirteen exact rational u/q inputs
  for the fixed-boundary table. Fresh rational logarithm enclosures check
  their required approximation properties; their names confer no warrant.
* The constant bridge is specified by L=136701,E=79954 and the same exact
  shadow contexts. No discovery search or rounded multiplier is an input.

The modules run in dependency order. Affine forms, all 117370 pairs on each
485-row source, bin refinement and noninteger-root guards precede their native
control checks. The fixed-boundary table is checked with exact atanh tails.
The pair algorithm is compared against all pairs on 148 small words; its six
large random examples are exploratory floating observations, not certified
height inequalities. A separately tested exact inequality certifies the
retained mixed-bridge pair.

Gap graphs retain their phase anchors. Intermediate one-, two- and three-run
filters are recomputed. The adaptive-core theorem then checks every logarithm
rounding for 1<=K<1950000, all remaining total inequalities, and every positive
ordinary start through 76006 to one, without an orbit cutoff. Its sharper
filter consumes only that same invocation's regenerated remainder. Context
parsings cover the declared periods and h=7,16,32; 792 independent exhaustive
small tiling comparisons validate the cyclic minimization and a separate
three-run bridge replay pays both seams.

## Limits

The written proofs establish the reductions to finite domains. The checks do
not reverify the global minimum premise motivating (H), provide an independent
review, or establish a uniform ordinary-source cover. The macro theorem needs
none of the large bridge inputs; they are retained for the separate bridge and
selector claims. All output is disposable and carries no standing of its own.
