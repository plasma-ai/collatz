---
name: theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction/_proof
desc: "Three exact native cycles admit no smaller integer target cycle with any boundary in their source hull."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction/_proof

***

The exact source at phase zero is $kC_w/(2^A-3^\ell)$.
Iteration of each displayed word gives odd integer states, exact
valuations, and the stated extrema. Their normalized unit-offset
denominators are respectively 5, 13, 71; none is an ordinary unit-offset
integer source.

For each source maximum M, take all odd integers in the finite set
$\{1,3,\ldots,M-2\}$. Keep the exact native successor edge precisely
when it remains in that set. Every positive integer cycle of maximum
strictly less than M is a directed cycle of this finite partial function,
and conversely. No escape threshold, iteration cutoff, or restriction to
primitive offset classes is involved.

The evidence visits every vertex, follows its successors until exit or
the first repetition or an already completed path, and records the cycles
at repetitions. Distinct traversals are joined through a completed-vertex
set, and recorded cycles are canonically rotated to their minima. This
is a complete finite enumeration, not evidence for an extrapolated range.
It returns:

| k | Vertices | Source minimum | Source maximum | Smaller cycle maxima |
| --- | ---: | ---: | ---: | --- |
| 5 | 1386 | 187 | 2773 | 1,5,37,49 |
| 13 | 278 | 319 | 557 | 1,13 |
| 71 | 17379 | 3985 | 34759 | 71,151,307 |

Each smaller maximum is below the source minimum. Any convex combination
of source states lies in the closed source hull, so cannot be a phase of
one of these target cycles. This conclusion is independent of the
target clock, packet lengths, number of source traversals, or boundary
representation. It requires that the target be an actual native integer
cycle; fractional formal paths are not covered or excluded.

The missing ingredient for a universal ordinary-source selector therefore
cannot be only native integrality, a normalized height at least 17, and
positive boundary transport valid uniformly in the offset. The property
that the normalized source has denominator 1 remains a possible additional
input. The finite result gives no impossibility theorem on that domain.
