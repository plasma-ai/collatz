---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/sources_and_controls
title: "Published scope, controls and interfaces"
desc: "The exact fixed-dimensional loss, distinct rational-power theorem scopes and actual signed and quinary cycle controls."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Published scope, controls and interfaces

***

The literal control tests retain the actual multiplier and affine carry:

| Map, source | Return p,Q | Full signed affine B | (p-Q)x+B |
| --- | --- | --- | --- |
| 3x-1, 5 | 9,8 | -5 | 0 |
| 3x-1, 17 | 2187,2048 | -2363 | 0 |
| 5x+1, 13 | 125,128 | 39 | 0 |
| 5x+1, 17 | 125,128 | 51 | 0 |

The native shifted chart is z=(q-2)x+c for multiplier q and affine
constant c; its even-run carry is c*(1-2^(-e)). The negative control
loses positive carry and may have zero expanding real anchor. The
quinary positive cycles have a contracting full return multiplier;
their normalized anchor is unbounded on repeated periods. The
L6000 count/carry proof also uses the ternary inequality allowing a
threshold between 1/2 and 1/log2(3), which five lacks. Finite kernel
identities transport algebraically, but the positive bounded-anchor
consumer and a putative useful-row supplier cannot be transported
without their hypotheses. No finite five-map trace proves divergence.

**The two FLP theorems have different hypotheses and conclusions.** Theorem 1.1 requires t<=1/q and gives the O(x^gamma) count.
Our interval s=106/115, t=1/115 fails that width condition.
Theorem 1.2 instead requires t>=1/q and

    q t-1 <= (p-q)s <= q-p t.

It **does apply** here, since

    13/115 <= 106 <= 14477/115.

It gives at most one point per unit interval, not the counting
exponent and not emptiness. For this particular narrow interval the
uniqueness can be rederived directly: two candidate real numbers with
the same integer part have fractional differences less than t;
`q*Delta(g_next)=p*Delta(f)-q*Delta(f_next)` has absolute value below
(p+q)t=371/115<q, so their next integer parts coincide. Induction and
rho>1 force the two real numbers equal. This leaves the possible one
candidate for each original integer, exactly the obstruction here.
Dubickas 2009 Theorem 1 excludes torus intervals of length 1/p for
1<q<p<q^2; our nearest-integer arc has width 2/p. Its hypotheses
therefore do not supply USL or native source separation.

L5196's imported theorem fixes forms, places, dimension and exponent,
and supplies no growth bound on C_r. The required full-target rate is
the bounded critical residual in the full-target sketch. The calibration row
consumer requires unbounded G (or simply a row that actually exceeds
the fixed original price), not merely a bounded residual. Its cheap
first minimum does not price the first **useful** direction. L8191 is
the full-variable analogue with all coefficients and native guards.

Interfaces remain separate:

- content_crosslevel: TW supplies actual affine rows and content
  bookkeeping, not membership in that owner's delayed bank or its
  cofinal nonzero paid gain. The reported better construction rate is
  not imported as a useful-row supplier.
- variable_gap: no cheaper original, bounded full envelope, or common
  future is constructed.
- pair_trace_r5: no cofinal arrival, return or occupation lower bound
  follows from the finite kernels or L6000.
- sparse_transport: the repeated short-chain tests retain the original
  source and companion; neither a fixed-point energy estimate nor
  renewal-phase extinction has been proved.

The exact source statements are held in
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|FLP Theorem 1.1, which supplies the narrow-band count]],
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|FLP Theorem 1.2, which supplies only uniqueness per unit interval]],
and [[../library/dubickas_2009_powers_small_interval/_index|Dubickas's width-threshold statement]].
The direct uniqueness proof here is sufficient for this specialization;
no complete verification of either source proof is asserted.
