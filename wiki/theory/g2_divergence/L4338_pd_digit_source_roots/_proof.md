---
name: theory/g2_divergence/L4338_pd_digit_source_roots/_proof
title: Pd digit roots and the complete initial prefix kernel — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Pd digit roots and the complete initial prefix kernel — proof

***

Write

\[
 z_{t+1}=3z_t/2\ (z_t\text{ even}),\qquad
 z_{t+1}=(z_t+1)/2\ (z_t\text{ odd}),\qquad
 P_t(z)=2^tz_t.
\]

Call these branches E and C. A time T is pd when
\(3d_{T+h}-2h\le3d_T\) for all \(h\ge0\), where \(d_t=v_2(z_t)\).
All prefixes and evaluations below belong to this one ordinary integer z.

## A finite binary expansion in actual deposit positions

Let \(e=v_2(y)\ge1\) and \(H=\lfloor\log_2y\rfloor+1\). List the actual
C positions before H as

\[
 e=v_0<v_1<\cdots<v_{m-1}<H,\qquad v_m=H,\qquad g_i=v_{i+1}-v_i.
\]

The last endpoint H is only a digit boundary. For a true gap g after a C
at relative time v, the depth at v+1 is g-1. The pd inequality gives
\(3g\le3e+2v+5\). A truncated last gap is no larger than the true gap,
so the same inequality holds for it. Also \(g\le H-v\). Adding twice
this inequality to the preceding one proves

\[
 5g_i\le2H+3e+5,\qquad g_i\le G.
\]

Put \(b_i=\lfloor y/2^{v_i}\rfloor\bmod2^{g_i}\). Ordinary integrality
and \(2^e\mid y<2^H\) give the finite identity
\(y=\sum_i b_i2^{v_i}\). At a C position the complete prefix difference is

\[
 D_i=P_{T+v_i+1}-P_{T+v_i}=(0,2^{T+v_i}).
\]

Consequently

\[
 R_0=P_T-\sum_i b_iD_i=(a_T,E_T-2^Ty)=a_T(1,-z).
\]

Its actual merged original coefficient norm is no greater than
\(1+2\sum_i b_i\le1+2H(2^G-1)\). For e bounded this is
\(O_e(Hy^{2/5})\). This is an upper bound, not an assertion that the
displayed representation minimizes the norm.

## Saturation, including the expanding relations

The adjacent carries are
\(2^{g_i}D_i-D_{i+1}=0\), for \(0\le i<m-1\).
They generate the entire integer relation kernel of the dyadic D columns:
eliminate the last D coefficient successively using its coefficient -1.
At every E time in the window, the complete-pair relation is
\(P_{t+1}-3P_t=0\), with original cost four.

There are H-m expanding relations, m-1 carries, and one root. Eliminate
each expanding successor using its coefficient-one relation. The remaining
integer coordinates are \(P_T,D_0,\ldots,D_{m-1}\). A zero evaluated row
with coefficient s on \(P_T\) differs from \(sR_0\) by a relation among the
D columns; the carries generate precisely those relations. All eliminations
are integral. Thus these H independent rows are a saturated basis of the
whole rank-H evaluated kernel on H+1 original prefixes. The evaluated
prefix gcd is \(2^{T+e}\), also exhibited by \(D_0\).

## The carry restriction and why it does not survive completion

For \(F=sR_0+\sum h_i(2^{g_i}D_i-D_{i+1})\), with s odd, the coefficient
sum is s and the complete leading coordinate is odd at every shifted row.
At shift 1, each shifted D evaluation is divisible by \(2^{T+e+1}\):
its index is at least T+e, and both the shifted C difference and the shifted
E difference have this divisibility. Meanwhile
\(P_{T+1}(z)=3\cdot2^Ty\) has valuation T+e. Hence the shifted F has
exact evaluation valuation T+e, and it is nonzero. Its full content is odd.

If W is the polynomial of original coefficients at relative positions,
then \(W(1)=s\) and \(W(2)=s(1-y)\). For support span S and coefficient
norm B this forces \(B2^S\ge |s|(y-1)\). This identity concerns the carry
family only. An E relation has coefficient sum -2 and nonzero W(2);
adding it preserves the odd genuine class but can cancel the first failure.
Neither the span inequality nor the forced first failure is a restriction
on the full kernel.

## Controls and evidence

The globally pd depth-one integers
\(y=2(2^k+1)/3\), k odd, start with \(EC^k\) and reach the positive cycle.
Their H-bit windows have arbitrarily many carry generators whose complete
first-shift images all vanish. Adding an E relation restores rank two;
generator count alone does not give a useful nonzero short row.

The finite evidence checks digit identities, saturated completions and
full first outputs. The sign control changes deposits to -\(2^t\), and
the quinary control changes E relations to \(P_{t+1}-5P_t\), retaining
\(z=3x+1\equiv1\pmod3\). The ternary pd cost is not silently transferred
to those maps. Signed cycles retain genuine forms that vanish at every
shift. The finite binary expansion uses an ordinary integer; it is not a
finite expansion for an arbitrary 2-adic point.
