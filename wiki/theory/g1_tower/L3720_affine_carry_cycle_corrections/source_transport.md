---
name: theory/g1_tower/L3720_affine_carry_cycle_corrections/source_transport
title: Signed source-prefix transport
desc: The exact boundary cost minus complete Schur saving, its growing-space term and actual-source tests of the unresolved cumulative estimate.
tags: []
sources: []
created: 2026-10-27T15:45:00Z
updated: 2026-10-27T15:45:00Z
---

# Signed source-prefix transport

## Exact accounting when the original source grows

Let x_t=T_(a,c)^t(n), F_N=sum_(t<N)s^t u^x_t, and
A_N=I+M_(F_N)^*M_(F_N). In a fixed finite bidisk monomial space containing
one, let P project onto its nonconstant monomials and let h_N minimize
E_N(h)=<h,A_N h> with h(0,0)=1. Put m_N=s^N u^x_N. The exact update is

    D_N=A_(N+1)-A_N
       =I+M_(F_N)^*M_(m_N)+M_(m_N)^*M_(F_N),
    delta_N=<h_N,D_N h_N>
       =||h_N||^2+2 Re<h_N F_N,h_N m_N>.                 (1)

The monomial multiplier is an isometry; this accounts for the I term.
Write B_(N+1)=P A_(N+1)P on the tangent space and
r_N=P D_N h_N. The old normal equations give P A_N h_N=0, so

    h_(N+1)=h_N-B_(N+1)^(-1)r_N,
    E_(N+1)^min=E_N^min+delta_N
                     -<r_N,B_(N+1)^(-1)r_N>.           (2)

This follows by completing the full positive quadratic form; B>=I.
The saving is nonnegative, but delta_N has no fixed sign. For the actual
source n=1, F_1=u, F_2=u+s u^2 and h=(1-su)^2 give

    E_1(h)=12,     E_2(h)=10.

The direction h=1 has positive increment one. Thus D_N is indefinite
even on an actual source, and a positive rank-one Gram update is false.

If the monomial space grows, formula (2) still holds with
r_N=P_new A_(N+1)h_N. One may replace this by P_new D_N h_N only when
h_N is also stationary against the newly admitted directions. The old
gradient in those directions is otherwise an additional term. An entire
block can be appended at once by replacing m_N with its graph B; then
delta=||hB||^2+2 Re<hF,hB>. Grouping a return does not delete its cost.

At a chosen final cut N, choose the monomial space from that source cut,
hold it fixed through all preceding cuts, and use (2) from the empty
prefix. This gives the exact two-index accounting identity

    E_N^min=1+sum_(t<N)(delta_(N,t)-saving_(N,t)).          (3)

Both the space and its earlier minimizers can depend on final N. This
dependence must remain explicit in any cofinal argument.

Displayed decimal values below are rounded; the evidence retains and recomputes exact rational values.

Exact finite tests using all positive source-difference monomials at
the final cut give:

| source | final N | sum delta | sum saving | final energy |
|---|---:|---:|---:|---:|
| 255 | 14 | 15.2293065 | 3.2154318 | 13.0138747 |
| 65535 | 23 | 25.1619312 | 6.2835783 | 19.8783529 |
| 27 | 24 | 26.9209679 | 7.2643307 | 20.6566372 |
| signed 5 | 18 | 9.7983863 | 4.9331751 | 5.8652113 |
| quinary 13 | 21 | 15.0652444 | 4.7766582 | 11.2885862 |

Every equality was checked by a separate full convolution in the author replay. These are
finite spaces and cuts, not bounds for the full variational infimum.
Equation (3) needs an ordinary-source bound on its signed sum. The source
equation alone does not yet provide one.


## Remaining source estimate

At cofinal cuts of one hypothetical positive ternary H1 source, the open
input is that the right side of (3) is o(sqrt(J_n,3(N))), with J the
[[theory/g1_tower/L3717_ordered_character_corrections/arithmetic_consumer|fixed-source arithmetic ladder]].
Both indices N,t matter: the earlier minimizers depend on the final-cut
space. The source residue stabilizes to n once 2^N>n, but an inequality
connecting that stabilization to this signed balance has not been proved.
The [carry-cycle construction](_proof.md) gives paid finite savings and
a mixed-window repair; neither controls the cumulative sum.
