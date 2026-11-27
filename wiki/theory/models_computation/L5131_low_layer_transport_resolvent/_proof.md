---
name: theory/models_computation/L5131_low_layer_transport_resolvent/_proof
title: "Proof of L5131"
desc: "A two-class triangular decomposition and exact geometric tails give the constant 46 for the nonnegative restricted resolvent."
tags: []
sources: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# Proof of L5131

Put p=3/5 and b(1,v)=v^(-p). Partition S into C, the units
v=1 modulo 6 with v>=7, and D, the units v=5 modulo 6.

The fiber of a target (1,u) is the single odd integer 2u-1.
Every source (1,v) contributing to this target therefore satisfies

\[
3v=2^\ell(2u-1)+1,\qquad \ell\ge1. \tag{1}
\]

Conversely, every positive odd unit v obtained from (1) gives this
edge. The halving exponent is unique, so no source is counted twice.
If u belongs to D, then 3 divides 2u-1 and (1) is impossible.
Thus all D target rows of A are zero.

For u in C, the integer m=2u-1 is 1 modulo 3. Equation (1) requires
ell odd. To obtain a C source, require v=1 modulo 3, equivalently

\[
2^\ell m=2\pmod9.
\]

The powers of two modulo 9 have period six, with the odd powers
2,8,5. Multiplication by m permutes these three residues. Exactly
one e in {1,3,5} gives all such sources, at ell=e modulo 6.
These sources are automatically primitive: the displayed residue makes
3v exactly divisible by 3. They are odd, and the excluded value v=1
cannot map to a target u>=7.

Using (1), and retaining the whole geometric tail, gives

\[
\frac{(A_{CC}b)(1,u)}{b(1,u)}
\le\left(\frac{3u}{2u-1}\right)^p
       \frac{2^{-pe}}{1-2^{-6p}}. \tag{2}
\]

If e=1, the congruence says u=1 modulo 9. Together with u=1 modulo
6 and u>1 this gives u>=19. The numerator in (2) is therefore at
most (57/74)^p. If e>=3, u>=7 instead gives the smaller bound
(21/104)^p. The exact inequalities

\[
\left(\frac{57}{74}\right)^3<\left(\frac78\right)^5,
\qquad 2^{18}>12^5
\]

imply (57/74)^p<7/8 and 2^(-6p)<1/12. Consequently

\[
A_{CC}b\le\frac{21}{22}b. \tag{3}
\]

For D sources, equation (1) instead requires 2^ell m=5 modulo 9.
It again selects a single odd class modulo six. Now use u>=7 and
e>=1 to bound its numerator by (21/26)^p<1. The same denominator
bound yields

\[
A_{CD}b\le\frac{12}{11}b. \tag{4}
\]

All other target rows vanish. Thus the full occupation in D equals
g_D, and the full C forcing, including the one possible injection
from D, is g_C+A_CD g_D. It is bounded above by (23/11)G b.
Repeated positivity and (3) give

\[
\sum_{t=0}^{\infty}A_{CC}^t(g_C+A_{CD}g_D)
\le\frac{23G}{11}\sum_{t=0}^{\infty}
          \left(\frac{21}{22}\right)^t b
=46G b.
\]

This bounds the nonnegative partial sums and hence their monotone
limit. On D the bound g_D<=G b is stronger. Finally,
sum_{v>=1} v^(-6/5) is finite, proving the stated square-norm bound.
All sums here retain their full inverse tails, and only actual integral
solutions of (1) enter the restricted operator.
