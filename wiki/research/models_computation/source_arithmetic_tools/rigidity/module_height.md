---
name: research/models_computation/source_arithmetic_tools/rigidity/module_height
title: "Useful module pairs and their primitive height"
desc: "The exact remaining quantitative input after cofinal balanced normal orders, with the failed determinant estimate and native-transfer limits."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T07:24:30Z
---

# Useful module pairs and their primitive height

***

[[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_index|The full-module theorem]] starts with the actual endpoint
in the basis (c,cE_M-p y_M X^M),(0,(pX-q)X^M). Its determinant has a
simple root at beta=q/p. A basis differential and reduction preserve the
nonzero source value -c^2 p beta^M. On cofinal normal orders M=2n-1,
the remainder degree is at most n-1 and its precision is 2n-2.

This removes the need to assume a simple root or cofinal balance in this
particular constant-ratio construction. It does not identify this full
module with a selected class in a different graded contact module.

## Exact price and the remaining supplier

If t=D0/g is the complete denominator-clearing/content factor and d the
primitive degree, the useful value and bill satisfy

    Z=-t c^2 q^M p^(d+1-M),
    h=|Z|/q^(M-1)=t c^2 q p^(d+1-M) in Z_(>0),
    B=p^d[p y0 H_beta(A)+c H_beta(P)]>=|Z|.

In particular t>=p^(M-d-1)/(c^2 q). Rational degree reduction preserves
the value but does not preserve integer height for free. For a homogeneous
native ratio, however, common scalar clearing cancels; counting this
factor again as an independent penalty would be wrong.

The open bound is [[theory/models_computation/fixed_source_rigidity/L11284_binary_primitive_remainder_height/_index|primitive height below the q^2/p threshold]],
with a fixed exponential margin and one source-dependent constant. The
threshold values are 64/9, 16384/243 and 4194304/2187 at the respective
native ratios. The useful pairs must be acquired on cofinal normal orders
of the same hypothetical path. No bounded-gap assertion is available.

## First determinant estimate

For H_n=(y_(i+j+1)), replace row i by q row_i-p row_(i-1), from bottom
to top. The first row remains (y1,...,yn); every other entry is c e_(i+j).
Hadamard's inequality gives, for binary digits,

    q^(2n-2)|det H_n|^2
      <= (sum_(j=1)^n y_j^2)(n c^2)^(n-1).

The first row is bounded by the same original, y_j<=eta lambda^j with
eta=y0+c/(p-q). This removes a quadratic growth exponent from separately
bounding every state row, but still leaves an n^(n/2) determinant factor.
Routine cofactor bounds do not give a fixed exponential bound for the
primitive normal form. An upper bound on a determinant alone also says
nothing about cancellation by the full denominator/content ideal.

This is an exact failure of the attempted upper estimate, not a lower
bound for an optimal useful row. The finite evidence checks the squared
inequality on 21 odd-length paths, using the full digit range in the
full-digit controls. Thirteen tested normal orders have balanced degrees
and the claimed reduced degree. All 48 module cases have nonzero values
and bills at least the divisibility threshold.

## Exact contact alternative

[[theory/models_computation/fixed_source_rigidity/L11286_bordered_hankel_content/_index|The bordered-Hankel calculation]] exposes the full forced content
and its remaining odd cofactor price. Its direction generally differs
from the module differential; finite comparisons do not identify them.
Even an odd state determinant can lose primitive conductor through the
cofactor's 2-part.

[[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|The saturated contact lattice]] repairs this loss: cofinal odd
digit orders give a parity-selected useful row with the entire conductor,
including the full original chart and shifted carry bank. Its
[[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|rational quotient coordinates]] account exactly for all clearing
and affine content and admit a finite exact norm minimization.
[[theory/models_computation/fixed_source_rigidity/L11289_index_one_lift_overhead/_index|The index-one family]] shows why a cheap projected direction need
not have a cheap polynomial lift.

The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_height|current quantitative sketch]] asks for a binary-specific upper
bound on that explicit paid norm at the unchanged original. The cofactor
ratios and the locations of successive odd orders remain uncontrolled.
Growth of unrelated finite lifted sources refutes no eventual same-source
estimate. The full differential construction above remains an alternative;
no exponentially saving primitive-height theorem is asserted for either.

## Native interfaces left open

For a literal selected head at N=2n-2 and deg_z Q_j<=n-2, the requested
bound ||q||_1<=2^((2-log2(3)-epsilon)n), with a unit head modulo 3 or
another valid nonroot guard, remains unsupplied. There is no proved map
preserving selected class, formal degree, correction lattice, specialization
indices, and endpoint ratio from this scalar module to that native module.
The endpoint ratio is D_act/D_twin=3^L P_twin/P_act; neither endpoint is
silently set to a unit.

An alternative source-conditioned class-lift interface asks for a
representative of a nonzero class whose complete acquisition price is
below one. Both its contact and degree vary, so a large restricted index
is not free. Another native interface requires an upper acquisition price
for a primitive Q>z or two independent nonconstant good rays on one actual
DIV+H2 source. Where a finite real tail exists, its reported necessary
product J1 J2>(1+c)^2/[2(C_infinity-c)] is a lower price, not that upper
supplier; formal H2 need not have a finite tail. These are conditional
interface requirements, not theorems imported into L11283.
