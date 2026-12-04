---
name: theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_proof
title: "Degree dichotomy for the full comparison module: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Degree dichotomy for the full comparison module: argument

***

The rows (X^N,0) and (F,1) are a basis: write A=BF+X^N C.
Their determinant is X^N. For a row let its leading position be the
last component attaining the row degree, giving B priority on a tie.
When the two rows have the same leading position, subtract the monomial
multiple of the lower-degree row that cancels the leading coefficient
of the other row in that position. The sum of twice the row degrees plus
the leading-position indices strictly decreases. The procedure terminates
with distinct leading positions and preserves both the module basis and
its determinant, up to the sign of a row interchange.

The leading coefficient vectors are then independent: the row led in
the A position has leading vector (a,0), a!=0, and the row led in B
has nonzero second leading coefficient. No highest-degree terms of a
polynomial combination can cancel. This proves predictable degree.
It also proves that the determinant has degree r0+r1, so r0+r1=N.

Evaluation at u has nonzero determinant, since u!=0. If r1<=d both
independent rows are available. If r1>d, predictable degree forces the
coefficient of v1 to vanish in every row of degree at most d. Thus the
evaluated space has rank one. (The nonzero v0 is available because
r0<=N/2<=d for N>=2; for N=1, r0=0.) In this case r0=N-r1<N-d.

A common divisor of the components of v0 divides the determinant X^N,
so it is a constant times X^s. Since r0<N, its B component is nonzero.
The relation A-BF=0 modulo X^N gives ord_X A>=ord_X B, hence
s=ord_X B. After division, the pair (A0,B0) is coprime, B0(0)!=0,
and matches only N'=N-s coefficients; the loss of s coefficients is
essential. Its degree r<=r0-s, and r0+floor(3N/4)<N gives N>=4r0+1.
Consequently N'>=4r+3s+1>=4r+1.

If B0(u)=0 the common evaluated line is vertical; otherwise its ratio
is A0(u)/B0(u). The result classifies the **full rational space**. It
does not infer full rank from the span of a bounded-height sample, nor
does rational rank two bound the heights of two independent integer rows.
Native integrality enters only the separate dividend consumer.
