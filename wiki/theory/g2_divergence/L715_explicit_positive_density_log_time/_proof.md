---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/_proof
title: Proof of L715 (explicit positive-density logarithmic-time convergence)
desc: |
  Proof of L715: Mazur's quantitative mixing, convergent unit seed,
  all-history height and ordinary-clock argument, with its native
  proof-module and constant map.
tags: []
sources:
  - https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/
created: 2026-09-07T00:00:00Z
updated: 2026-09-07T00:00:00Z
---

# Proof of L715 (explicit positive-density logarithmic-time convergence)

***

The theorem and substantive formal proof are due to Lech Mazur. This page
explains their organization in the corpus; it claims no new convergence result.
The [[../library/mazur_2026_positive_density_log_time/_index|source digest]] gives
the paper's interfaces, and [[../library/mazur_2026_positive_density_log_time/section_8|Section 8]]
records the finite arithmetic formulas.

## Mathematical argument

The ordinary map applies `n/2` at even starts and `3n+1` at odd starts. The
proof uses the accelerated odd map for its internal valuation and residue
analysis, then accounts for every ordinary step when returning to the theorem.

1. **Quantitative mixing.** Finite Fourier and stopped-renewal estimates give a
   fine-scale Syracuse mixing bound with an explicit sixth-power decay budget.
   The renewal cases, fresh-coordinate estimates and Fourier cancellation
   establish the budget; the final theorem does not assume mixing from a caller.
2. **A convergent seed in the required residue class.** The reverse construction
   supplies an odd unit-supported root `r` with the required marked mass,
   `16^b <= r < M_bound`, and `Tao.syracuse r = 1`. The existence theorem is
   [`exists_onePeriod_bounded_successful_full_core_mark`](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Section8/UnitSupportedFrozenSeed.lean),
   specialized at `b = densityFloor` and `N = seedGeneration b mixingCoefficient`.
   The identity [`ConstantsBridge.seedRootBound_eq`](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Section8/ConstantsBridge.lean)
   identifies its strict upper bound with the fixed arithmetic `M_bound`. The
   final constants use that bound independently of which witness is selected.
3. **Positive retained mass and source counting.** Transport, variation and
   target-selection estimates retain enough marked mass for the supported
   target count. The fixed-modulus density-height estimate converts that mass
   into a lower source count. This is ordinary counting of starting integers;
   neither odd-only normalization nor logarithmic density is the public measure.
4. **A fixed cutoff for every later scale.** The all-history height bound makes
   the generation and overlap thresholds effective. Its explicit generation
   `J` and height exponent `B` give `X0 = 32(2^B M_bound + 1)`. At or above this
   cutoff the count is at least `cX`, where `c = 3/(256 M_bound 2^m)`.
5. **Ordinary logarithmic time.** The valuation-list bridge and clock estimates
   show that each retained source reaches one within `(523/50) log n` ordinary
   steps. Weakening the coefficient to `262/25` preserves the same `c` and `X0`.

The resulting lower count applies at every natural `X >= X0`. It implies
positive lower natural density for the qualifying set; it does not prove a
density limit or convergence for every positive start.

## Native proof organization

All native files lie under
`lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/`, with declarations
in `Collatz.L715` and its nested namespaces. The source's Tao, ND and Terras
namespace suffixes remain where they preserve useful lemma correspondence.

| Family | Mathematical role |
| --- | --- |
| Basic | Ordinary source map, strict counting, finite probability and expectations. |
| Syracuse | Odd-map dynamics, affine valuations and the ordinary-step bridge. |
| Fourier | Characters, residue geometry and cancellation. |
| Renewal | Stopped paths, endpoint estimates, restart bounds and the three renewal cases. |
| Mixing | Conductor reduction and the explicit fine-scale mixing estimate. |
| Transfer | Reverse paths, compatible histories, variation and incidence. |
| Selection | Unit-supported targets, first-hit selection and successful roots. |
| Counting | Supported-target counts, finite capacity and cancellation bounds. |
| Time | Logarithmic hitting predicates and ordinary-clock estimates. |
| Section8 | Explicit parameter budgets, seed, coefficient/cutoff correspondence and final support. |

These families organize the argument; they do not impose a linear import order.
Individual source dependencies cross family boundaries. The portable
`Attribution/source-map.json` records every adapted source module and its
original path at the release commit. Each module retains its source
attribution, and the original code notices accompany the proof.

`Constants.lean` contains only finite arithmetic recipes. In particular its
coefficient and cutoff do not depend on a proof-carrying analytic packet or on
choosing a convergent orbit. `Section8/ConstantsBridge.lean` proves their exact
equality to the adapted native copies of the corrected release's unit-seed
definitions. The source map ties those copies to the upstream files. Symbolic
equations are proved before specializing the enormous numbers, so the kernel
need not evaluate those numbers to establish their correspondence.

`Statement.lean` uses the corpus's ordinary `Collatz.collatzC`, natural
logarithms, positive starts and `Nat.count` strictly below `X`. Its named parts
assert positivity of the coefficient, positivity of the cutoff and the sharp
uniform count bound. `Proof.lean` assembles those parts directly from the
unit-seed theorem; comparisons to earlier source coefficient/cutoff choices
are unnecessary for this endpoint.

`Correspondence.lean` shows that the bounded hitting witness is equivalent to a
least hitting witness within the same clock and that the count is the filtered
strict interval `[1,X)`. It also proves clock monotonicity and the boundary
counts at 0, 1 and 2. These are author-side interface lemmas. Independent
whole-statement fidelity requires a separate retained assessment and does not follow
merely from these lemmas or from successful Lean compilation.
