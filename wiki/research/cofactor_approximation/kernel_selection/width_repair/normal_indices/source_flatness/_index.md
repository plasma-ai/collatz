---
name: research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness
title: "Source flatness and the missing height bound"
desc: "Exact source-content transport exposes the quantitative binary supplier without supplying it."
tags: []
sources: []
created: 2026-10-28T23:25:01Z
updated: 2026-10-28T23:25:01Z
---

# Source flatness and the missing height bound

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/_index|evidence/]]: Exact lattice identities, ordinary controls, Fibonacci lifts and terminal-clock diagnostics.

***

The [[theory/models_computation/L9264_source_flatness_content_transport/_index|source-flatness theorem]]
unifies the necessary lattice constraints behind the
[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|normal-index and width consumers]].
For an actual GE_bin source, p=243,q=128 and d=2m, a nonzero source
functional forces a primitive dual vector of norm at most ||w||/q^m.
The exponential rate is about -5.15 bits per m, up to the fixed original
height. A sufficiently short relation with nonzero source evaluation
would contradict this bound; supplying it remains open.

The source functional can vanish at an individual scale. At the unbounded
normal indices of L9262, its nonzero certificate, padded with zeros,
ensures the needed qualification. Flatness is necessary, not a proved
converse characterization of an ordinary positive source.

## Content and height are distinct

The exact balanced-width law is c_(m+1)=t_m c_m/(q alpha_m), where
c_m=a_(m,2m)/q^m, alpha_m is the content removed by adding two columns,
and t_m the relative source-image index from the new row. Zero images
use the theorem's gcd laws directly. The scalar sequence c_m=alpha_m=1,
t_m=q satisfies this law at every scale. It supplies no contradiction.

Exact tests cover 155 balanced transitions on three infinite ordinary
ternary sources and two fixed finite binary sources. On b_0=13 and
106, c=alpha=1 and t=3 throughout; on the random finite binary source,
c=alpha=1 and t=128. On a period-defect binary source, stored content
undergoes large cancellations, including alpha=128^2 and t=1.

All tested coordinate lifts on the ternary sources 13 and 106 have l1
norm at most 39 and 53. At m=32,d=64, every nonzero-source relation
nevertheless has l2 norm at least 880737 and 115096, respectively, by
the exact source bound. Cheap added-coordinate lifts do not supply a
cheap complete basis: the source-carrying direction remains expensive.
The binary Fibonacci family in the theorem also disproves polynomial
lift-height control from unit index alone; it does not refute the
sufficient larger exponential rate or a balanced-width construction.

## Other finite diagnostics and their limits

For b_0=106, exact rational Gram-Schmidt certificates show that the
normalized source dual vector is shortest at m=12,16,...,48 with d=2m.
The test does not certify it at m=8. This is sharpness on an infinite
ordinary control, not binary exclusion.

Across 66 seeded binary shortened kernels through r=384, their primitive
minor gcds are at most 16 and the measured logarithmic heights resemble
sqrt(r!) times an exponential factor. Extrapolation beyond these data
is heuristic. It does not refute a quantitative bound on an unbounded
subsequence of hypothetical source indices. Nor does finite realizability
of every binary word rule out a uniform structural estimate: its positive
representatives grow with the word length.

The normalized terminal comparison remains
[[theory/models_computation/L9243_normalized_terminal_comparison/_index|open]].
Exact completed-clock margins for h=2,4,...,16 are
35,38,241,0,0,0,0,0. They refute a monotone-margin shortcut, not the
actual comparison. A proof must control the target endpoint at the
completed donor clock without assuming target convergence.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/_index|reproducible evidence]]
includes every stated diagnostic. No finite binary source is described
as infinite, no LLL upper bound is treated as a lower bound, and no
source height or original clock is replaced when a window changes.

## Remaining construction

The exact row and column laws close the content-bookkeeping step.
The missing input is a binary-specific relation or lift bound which
survives row restriction and has nonzero source evaluation at the same
original. A useful-direction bound can allow expensive complementary
directions. This quantitative supplier is not provided by scalar content,
unit indices or the general lattice identities. Its sufficient exponential
rate remains unrefuted. The full original-preserving capture sketch,
eta separation, successor transfer and both additional block exclusions
remain open; no strictly weaker keystone classification is claimed.
