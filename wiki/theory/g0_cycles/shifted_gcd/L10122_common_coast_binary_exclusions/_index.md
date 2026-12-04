---
name: theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions
title: "L10122: Qualified mechanical and two-run common-coast exclusions"
desc: "Whole-rotation defects and whole-divisor cancellation exclude two binary word classes at arbitrary length."
tags: []
sources: []
id: "L10122"
statement: "Let alpha=3^266/2^422, beta=3^267/2^423 and K=1551848006402113504948370330097145984603738386486617026684794267558205. For the maps A(Z)=alpha*Z+K and B(Z)=beta*Z+K, no positive ordinary integer cyclic itinerary is a rotation of either (i) A^r B^n with r,n>=1, or (ii) the mechanical binary word with bits floor((j+1)n/m)-floor(jn/m), 0<n<m and gcd(m,n)=1. The arbitrary-length conclusion consumes the published logarithm estimate in L328 with its stated source qualification. No exclusion of arbitrary binary switching is asserted."
status: "proved"
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# L10122: Qualified mechanical and two-run common-coast exclusions

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_proof|_proof]]: A unit rotation defect or two whole-run divisibilities contradict the qualified denominator bound.

[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/evidence/_index|evidence/]]: Exact mechanical-word defects, two-run identities and exponential-tail constants.

***

The [proof](_proof.md) uses the complete closing equation. It covers all
counts in the stated classes, without an enumeration bound. The logarithm
estimate is consumed at its published-source standing, not re-derived.

**Dependency roles.** The
[[theory/g1_tower/L328_rhin87_effective_measure/_index|normalized published logarithm estimate]]
supplies the only infinite-range analytic input.
The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|normal form]]
identifies these maps with the physical return family; the exclusion itself
is proved directly for the displayed maps. The
[[theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_index|two-run cancellation in the integer cell]]
is methodological context, and the cancellation needed here is written out.

**Standing.** Author-recorded, tier 0, with the explicit published-input
qualification. See the [exact checks](evidence/_index.md).

## Roadmap

The two specified classes are excluded. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|unbounded closing-divisor sketch]]
retains arbitrary switching and other coast alphabets as open obligations.
