---
name: theory/models_computation/L9646_same_type_relative_grammar_lift/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9646_same_type_relative_grammar_lift/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

Let T=2^a, Q=3^k, D_0=T-Q>0 and alpha=(T+Q)/D_0.
Write p_U=B_U/D_0 and p_V=B_V/D_0. The two-block closed source gives
delta=pi(VU)-pi(UV) and p_U-p_V=alpha delta. Put M=2^(a+1).
Let n^-<0<n^+ be the nearest nonzero integers congruent to delta
modulo M in the 2-adic sense. The hypothesis is exactly n^-<delta<n^+.

The relative cylinder of an edge U->V is the class of delta modulo M;
that of V->U is its negative. This follows by using the two-block fixed
points as representatives of the actual U,V and UV cylinders. The
classes on UU and VV are zero. By L9638 the cross-edge windows are

    (p_U-alpha n^+/2, p_U-alpha n^-/2),
    (p_V+alpha n^-/2, p_V+alpha n^+/2).

They intersect precisely when n^-<delta<n^+. Each self-edge window,
(p_U-alpha M/2,p_U+alpha M/2) or its V version, contains its corresponding
cross-edge window, since n^+<=M and -n^-<=M. Thus all four windows share
a center. A mixed cyclic word has unequal fixed points because delta!=0,
so the exact-zero exception is excluded by L9638.

All cut values lie between p_U and p_V. Each block contains an exponent
one unless all its exponents are at least two. In that exceptional case
every positive block fixed point is at most one; the native odd rational
cycle could be integral only at the terminal all-two word. For the literal
unit compilation stated here an exponent-one edge is an explicit extra
hypothesis: choose a cut value x and its nearest odd integer r, then
e_cut-r(-3e_j+2e_(j+1)) has nonzero magnitude below one. Its sum is even,
support at most three, mass at most 5 max(p_U,p_V)+6 and height at most
3 max(p_U,p_V)+4. The original conductor is retained.

If delta is an integer, the hypothesis fails. The nonintegral source with
U=(1,1,2,1,1,3,3), V=(4,1,2,1,1,1,2) has delta=-2, and is an explicit
failure of unit-weight relative certification, not a counterexample to the
conditional theorem. Changing the weights to (3,5) yields an all-four-edge
certificate as checked in the shared evidence.
