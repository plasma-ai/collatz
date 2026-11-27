---
name: theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_proof
desc: A fixed-order evaluation kernel and overlapping Pade spaces prove cofinal rank two.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_proof

***

Let Phi be a formal power series over Q and let V(D,L) be the vector space of
pairs (P,Q) with degree at most D and QPhi-P of formal order at least L.
All spaces in a difference of dimensions use the same L.

## Evaluation rank

For any nonzero x in Q,

    ker(ev_x:V_(D,L)->Q^2)=(X-x)V_(D-1,L).

Both factors vanish at x exactly when the pair is divisible by X-x, and
X-x is a formal power series unit, so division keeps order L. Therefore

    delta(D,L)=dim V_(D,L)-dim V_(D-1,L) in {0,1,2},

independent of the nonzero rational evaluation point. The L on the right
is fixed; it is not L(D-1).

If V is nonzero, delta is at least one: a nonzero polynomial pair has a
nonzero evaluation at some nonzero rational x, and delta is independent of
x. If delta=1, every two pairs in V have identically zero determinant
P Q'-P' Q, since that polynomial vanishes at every nonzero rational x.
Thus all nonzero pairs represent the same rational function P/Q when L>D.
In that range Q cannot be zero for a nonzero pair.

For Phi=A/B reduced, with d=max(deg A,deg B), D>=d and L>D+d, the identity
QA-PB=O(X^L) forces QA=PB by degree. Hence delta=1. This verifies the cycle
side of the rank test.

## Cofinal rank two

A slightly more general form is useful. Let L_D be nondecreasing and suppose

    L_D>D,
    L_D-D -> infinity,
    L_(D+1)<=2D+1 eventually.                                (4)

Then Phi is rational if and only if delta(D,L_D)=1 for all sufficiently
large D. In particular every nonrational Phi has cofinally many delta=2.
The choice floor(tD)+1, 1<t<2, meets (4).

The rational direction was just proved. For the converse, assume delta=1
for all D from some D_0 onwards. Let R_D denote the common rational
function represented by the nonzero pairs in V_(D,L_D). The overlap

    V_(D,L_(D+1)) subset V_(D,L_D) intersect V_(D+1,L_(D+1))

is nonzero: there are 2D+2 coefficients and at most L_(D+1)<=2D+1 linear
conditions. Every nonzero overlap pair has Q nonzero. Hence R_D=R_(D+1).
There is a single reduced rational function a/b for all these spaces.

Put d=max(deg a,deg b). If bPhi-a is nonzero, let nu be its finite formal
order. Every pair in the common rational line is H(a,b), with polynomial
H, so a degree-D pair has error order at most

    deg H+nu <= D-d+nu.

It cannot belong to V_(D,L_D) once L_D-D>nu-d. This contradicts the
nonzero dimension guaranteed in (4). Thus bPhi-a=0, proving rationality.
The zero rational function is covered by taking a=0,b=1.

For the reset Phi the coefficient supports are e_j, with

    e_(j+1)-e_j=d_(j+1),
    [X^e_j]Phi=(2^g_j-1)2^G_j>0.

H1 supplies unbounded depths among the complete reset anchors, even though
many intermediate depths can remain small. Thus Phi has arbitrarily long
zero strings arbitrarily far out and infinitely many nonzero coefficients.
If Phi were A/B with B(0) nonzero, its coefficients beyond deg A would
satisfy a recurrence of order deg B. One sufficiently late zero string of
that length would force all subsequent coefficients to vanish, a
contradiction. This proves formal nonrationality on every
H1 tape. It uses only unbounded depths, so it also applies to some H2 tapes.
It gives no uniform bound on the gaps between rank-two indices and no
rank guarantee inside a prescribed moving tail window.


## Scope and checks

The factorial-supported series has rank one at D=3, rank two at D=4 through
7, and rank one at D=8 through 15 for L=floor(9D/5)+1. The conclusion is
cofinal rank two, not eventual rank two. The exact checks compare four
nonzero rational evaluation points and preserve the three rational cyclic
controls. No claim is made about the size of the integral kernel.
