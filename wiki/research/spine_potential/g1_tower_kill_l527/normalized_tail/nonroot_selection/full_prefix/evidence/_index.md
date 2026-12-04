---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence
desc: "Deterministic exact checks for complete contact arithmetic, symmetric powers, full-prefix pricing and the scoped finite calibrations."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence/main.py|main.py]]: ...

***

From the repository root, run the complete author check:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence/main.py

It also runs under Python optimization:

    uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence/main.py

The expected runtime is tens of seconds on a workstation. All obligations
use integers or reduced rational numbers through Python and python-flint.
Logarithms are printed diagnostics and never determine success.
Every obligation uses the shared Checker and fails with a nonzero exit,
including under optimization. The final Checker summary is generated
from the checks run; no cached output is an input.

The only implementation dependency outside this evidence directory is
the retained exact source/contact core at
wiki/theory/g1_tower/L3350_root_pinned_quotient/evidence/util/core.py.
Inputs are deterministic seeds, explicit finite gap lists or the two
infinite-word formulas truncated to the stated exact window. Paths resolve
relative to the files. No private scratch file, external source, network,
approximate solver or machine-local path is needed.

## Checked clauses and input domain

The optional --suite argument selects one of the following suites.
Default all runs every row.

| Suite | Exact coverage |
| --- | --- |
| geometry | L3890's complete minor index, root/value splitting, metric lower bound and shear; actual seeds \(27,6171,7,17\) in the stated controls; the cyclic nonunit-slope witness; balanced and one-even-gap formal words at \(n=8,12,16,24,32\); prefix realizers at lengths \(32,64,128,256,512\); 116 Desnanot--Jacobi identities |
| packets | Both retained prefixes at five separated \((r,n)\) pairs and two late gaps; all 6558 specified derivative cases; the zero derivative at \(n=6,8,16,24,32\) in three charts; eight overlapping-prefix comparisons; 90 all-overlap gcd, Schur and signed convolution cases |
| actual | All 35 normal nonzero-pivot cuts at \(4\le n\le32\) from positive seeds \(27,6171\), five's seed \(7\) and signed-three seed \(17\); full-bank last-deposit identity, inverse divisibility, complete minor gcd and selected full-metric checks |
| inverse | Fixed and alternating paired words, 64 anchor transitions, eight fixed-case pivots, seven deflated inverse checks, six full image/norm transformations, and four odd-phase alternating inverse tests |
| filters | Four exact alternating phase cuts through \(n=181\), thirteen minimal balanced filters on unchanged actual sources, boundary support and rank, full determinant and inverse recovery on every nonempty normal tested case of size at most forty |
| pricing | Exact bank projection, shear counterexample, four weighted-prefix contact cuts, the specified finite weight grid, zero-pivot witness, shift covariance and retained formal/random-word tests |
| powers | 54 companion quadratic cases and 520 exact symmetric tensors through degree five at thirteen actual shortest-root cuts |
| reciprocal | The full finite packet word at \(n=6,12,24\) in three charts and unchanged actual seed \(27\) at \(n=8,16,24\); least realizers and replay, primitive residue content, polynomial interpolation, moments, reduced outside denominator, exact contact lift and paid reset |

The geometry checker independently enumerates every complementary minor
for its cuts with \(n\le8\), checking weighted Cauchy--Binet and the
saturated area against the coefficient Gram matrix. For the scalar shear
formula it searches the entire proved candidate range when its cutoff is
at most 1000; larger cutoffs retain only the exact Gauss selector and
the stated lower/upper inequalities, and are not reported as exhaustive
scalar searches. Smith forms compute the complete maximal-minor gcd,
not a list of selected divisors.

Minimal-filter search solves rational linear systems for each smaller
balanced degree before accepting a solution with \(U_0=1\) and
\(Ug=D\bmod q^n\). Rational and even denominators remain explicit.
Normality and base invertibility at the four formal phase cuts are finite
observations; the all-order filter identity and price bounds are written
proofs in L3894.

## Limits and controls

The checks support the precise finite witnesses and test the displayed
identities against separately constructed matrices. They do not prove an
asymptotic estimate from a table, certify cofinal cheap filtered recovery, identify
contact and reciprocal norms, or confer independent verification.
The all-order arguments are the author-recorded proofs of L3890--L3894 and L3896, together with the exact projection and regularization arguments in the pricing page.

The signed-three and five controls retain the offset, admissible bank,
entire initial prefix and full coefficient metric. A formal word's positive
real envelope is never asserted to be an integer realization.
The strict mismatch certificates are checked by rational norm inequalities;
no actual tested bank is excluded. The full-source mechanism remains
distinct from nonlinear three-phase moments and normalized affine tails.

`util/README.md` describes the files in `util/`.
