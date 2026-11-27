---
name: research/models_computation/arithmetic_frieze/embedding
title: "Finite cyclic embedding and the decoder restriction"
desc: "The explicit finite LP pattern preserves literal integer cycle equations but has no smaller-cycle literal-variable decoder."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# Finite cyclic embedding and the decoder restriction

***

For independent variables X_i over Z[m], use F_i=mX_(i-1)+1 and define

    Y_i=(mX_(i-1)+1)/X_i,
    D=product Y_i-m^n,
    C_k=sum_(r=0)^(n-1)m^(n-1-r) product_(s=1)^r Y_(k+s).

Here Y_i is the incoming branch divisor. The closure identity is
D X_k=C_k. The
[[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_index|complete finite-pattern theorem]]
gives exactly 2n+1 cluster variables, the X's, Y's and D, and
2^n+n-1 unordered clusters. Its proof includes all mutation polynomials
and normalizers, not just a cyclic list of separately integral equations.

At a literal positive integer cycle, every Y_i is an actual power of
two and product Y_i=product(m+1/x_i)>m^n. All listed variables are
therefore positive integers. Integrality uses the original integer labels
of one closed cycle and its actual valuations; no scaling is introduced.
For a path, freezing X_0 and using the same linear exchanges on successive
vertices makes a forward sweep return the incoming divisors. The prefixes
7->11->17, 11->17->13 and 7->11->17->13 give (2,2), (2,4), and
(2,2,4). This is an adjacent-diamond construction, not a closed-cycle
decoder.

For a nonterminal 3x+1 source, all odd labels are at least 5 and every
Y_i<(max x_i). Leaving one smallest X unmutated gives a mixed cluster
of smaller maximum. However the
[[theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction/_index|literal decoder obstruction]]
shows why this cannot solve the target: a different cycle shares no old
label, the Y's are even, and the only new odd value D>1 cannot be a
positive integer 3x+1 fixed point. Recovering X_i=C_i/D instead is a
faithful decoder of exactly the original cycle.

## An integral positive frieze without a unit

Consider the arithmetic cycle of odd integers

    31,47,71,107,161,121,91,137,103

with outgoing divisors (2,2,2,2,4,4,2,4,10). It gives D=797.
Every cluster variable is a positive integer greater than 1. The closing
divisor 10 is not dyadic: the native successor of 103 is 155.
Thus a unitary-frieze argument cannot rely only on coefficient 3, the
positive unit, odd original labels, even divisors and global positive
integrality. A dyadic-specific premise would still be needed.

Even when a unit is reached, it need not have belonged to the source.
For the ordinary A3 seed 1->2<-3, the positive integral mutation chain

    (3,5,3) -> (3,2,3) -> (1,2,3) -> (1,2,1) -> (1,1,1)

starts with no unit. The
[[research/models_computation/outside_lookout/frieze_mutation|original unit-transfer test]]
retains its complete finite calibration. A terminal auxiliary cluster
therefore needs a separate faithful transfer to the original integer cycle.

The rational calibrations have D=5 and 7 and closure numerators
(19,31,49) and (5,11), respectively. The native 5x+1 controls both
have D=3. The native 3x-1 controls have D=-1 and -139 and satisfy
D x_i=-C_i; they do not satisfy this positive-unit construction.

## What can reopen the decoder step

An arithmetic decoder using functions outside the finite variable list,
or an enlarged algebra with new odd variables, is outside L5621. The
[[research/models_computation/arithmetic_frieze/auxiliary_returns|mutable-unit enlargement]]
does create such values and can contain all labels of a different native
control cycle. Its still-missing implication is native return and strict
whole-maximum descent, not the existence of additional integers alone.
