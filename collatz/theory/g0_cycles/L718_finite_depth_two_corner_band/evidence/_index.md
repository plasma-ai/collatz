---
name: theory/g0_cycles/L718_finite_depth_two_corner_band/evidence
desc: |
  Exact evidence for L718: invariant phase cylinders, an adaptive union
  and bounded recount, complete candidate accounting, direct endpoint
  walks, finite block checks and a uniform threshold bound, with three
  planted controls and separately scoped small-cell and Haar comparisons.
tags: []
sources: []
created: 2026-09-12T00:42:51Z
updated: 2026-09-12T00:50:34Z
---

# theory/g0_cycles/L718_finite_depth_two_corner_band/evidence

[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|..]]

[[theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py|main.py]]: ...

***

[main.py](main.py) recomputes the finite construction underlying
[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718's exact certificate-firing count]].
All counting and threshold decisions use Python integers and
`Fraction`; the shared `tools.Checker` harness reports failures by a
nonzero exit. There is no random sampling, Python `assert`, or cached
success input.

## Retained program and inputs

The driver retains the finite-band construction, exact inputs and checks
from the research lead. The research entry point delegates to this file,
so both paths run the same computation. The source is present here and
requires no historical checkout or private file to run. The planted
split-automatic mode explicitly labels its disabled class comparison as
skipped; that comparison is active in the default run.

The exact inputs are the cell constants and the two tie-audited edges
from L369, pinned in the source. The recorded C1, C2 and forty-family
counts are comparison targets, not substitutes for their recomputation.
The driver imports the repository's shared `tools` package and has no
path-relative data dependency.

## Coverage

1. Reconstruct the phase endpoints and first-order population from the
   two band edges.
2. Check the closed-form residue classes against the profile definitions
   on 15,000 deterministic phases inside and outside the band.
3. Construct the adaptive alpha-test cylinder union using closed-form
   classes and binary lifting, check pairwise disjointness, compare the
   integer firing threshold with rational search, and perform a bounded
   rectangular recount with complete firing/complement accounting.
   Direct odd-map walks check the first and last member of every occupied
   cylinder.
4. Compare the partition with direct phase evaluation on five fixed
   blocks of one million phases. Quick mode instead uses three blocks of
   200,000 phases.
5. Check the global integer bounds `g <= 39`, `d,h <= 108`,
   `e <= 172`, `D_2 + 2E_2 <= 576`, and
   `j_2 <= 168 < K`. The proof explains why these bounds cover every
   member of both valuation tails, including jumps larger than the
   first firing valuation.
6. Recover the forty-cylinder sub-family as ten cylinders fixing (g,d,h)
   with automatic e >= 1: count 171,492,287,507, mass 327/1024, and
   refinements (7,1,31,1). These cylinders do not fix the full second
   crossing jump.
7. Compare the word-based partial sum, closed form and displacement
   identity on 23,929 small algebraic instances. These include 770
   instances with an alpha pass, a failing threshold and no resulting
   kill. Check the band inequality on 37 small real-cell candidates.
8. Recompute the capped Haar sum for comparison with L620's bracket and
   the finite count. This leg uses the provisional L620(C) phase law and
   (D) bracket; neither is a premise of L718's finite count. The
   threshold-aware Haar event remains distinct from the finite band.

The [proof](../_proof.md) supplies the exhaustive reduction and the
certificate implication. Finite blocks and endpoint witnesses are
checks of that reduction, not a full per-candidate orbit scan. This
driver does not certify a larger L369 slice, clear the residual
candidates, or audit the repaired whole L620 statement.

## Run and controls

From the repository root:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py
```

The default run takes about twenty seconds, depending on the machine,
and exits 0 exactly when all 37 checks pass. Add `--quick` for smaller
direct-evaluation blocks; the exact whole-band count and threshold
checks remain in that mode.

Each of the following commands must exit 1:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py --quick --control split-automatic
uv run --no-sync python collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py --quick --control small-K
uv run --no-sync python collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py --quick --control omit-upper
```

`split-automatic` inserts spurious splits at the automatic first levels
of d, h and e; exact counts, accounting and direct evaluation detect the
defect. In this control mode the closed-form/lift mismatch comparison is
disabled and prints `[skip]`. The default comparison is active, and the
planted run's other failed checks produce exit 1.

`small-K` substitutes 500 in the sufficient finite-band threshold guard,
which must fail at `576 > 240`. It does not reconstruct a different
physical band or change the separate Haar calculation.
`omit-upper` drops the inclusive last phase from the adaptive
construction, so full-band accounting and exact count comparisons must
fail.
