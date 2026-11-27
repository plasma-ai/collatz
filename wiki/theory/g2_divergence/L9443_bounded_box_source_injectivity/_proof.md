---
name: theory/g2_divergence/L9443_bounded_box_source_injectivity/_proof
title: "Proof: Source-preserving repairs cannot stay in a narrow coefficient box"
desc: "Evaluation at P/Q is injective on integer coefficient boxes of radius B with 2B<Q; a local source-null correction has an explicit mass cost."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# Proof: Source-preserving repairs cannot stay in a narrow coefficient box

***

## Box injectivity

The difference of two polynomials in the box has coefficients
of absolute value at most 2B. If nonzero and vanishing at P/Q,
its leading coefficient must be divisible by Q. This is
impossible when 2B<Q. Different supports cause no problem:
pad both polynomials with zeros.

Compare a proposed correction with X gamma after one shift.
If the latter has left the seed zero line, a distinct zero-valued
correction cannot preserve its polynomial source and retain the
same box with 2B<Q. Changing the source or enlarging the box
is outside the claim.

## Cost of one local unit

Put f_i=X^i(QX-P)(X-1), with coefficients (P,-P-Q,Q).
The binary recurrence gives

    f_i.y=P y_i-(P+Q)y_(i+1)+Q y_(i+2)
         =(P-Q)(s_i-s_(i+1)).

It has zero coefficient sum and positive mass P+Q. On the at
most three modified coordinates, the triangle inequality gives

    ||gamma+j f_i||_1
      >= ||gamma||_1+||j f_i||_1-2 sum_(a=i)^(i+2)|gamma_a|
      >= 2k+2|j|(P+Q)-6B.

Half the one-norm of a zero-sum polynomial is its positive mass.
This proves the cost bound without restricting B.

The fixed 48-macro witness has shifted k=805, B=86 and value -2D.
Every available digit-change unit correction requires |j|=2,
so costs at least 1289. Checking all 26 available changes gives
minimum 1416 within this single-unit family, with box 658.
It restores the seed zero line; the entire content is the full
absolute source 235717432148925. No optimum over arbitrary
multi-unit or source-changing corrections is claimed.

For a Boolean filter, a nonzero local correction raises the
budget by at least P+Q-3, or 368 in the ternary system.
These bounds leave open a priced construction changing the
source or allowing growing coefficients.
