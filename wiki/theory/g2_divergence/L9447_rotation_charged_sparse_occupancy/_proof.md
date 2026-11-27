---
name: theory/g2_divergence/L9447_rotation_charged_sparse_occupancy/_proof
title: "Proof: Rotation-charged occupancy for one or two phase rows"
desc: "Rational block averaging, a weighted prefix estimate and the two phase sectors give the charged sparse occupancy bound."
tags: []
sources: []
created: 2026-10-28T08:57:55Z
updated: 2026-10-28T08:57:55Z
---

# Proof: Rotation-charged occupancy for one or two phase rows

***

Use the three-digit code c of
[[theory/g2_divergence/L9446_affine_ternary_pair_agreement/_index|L9446]].
All measure statements disregard the finitely many floor endpoints.

## A uniform short-interval comparison

Let 1/3<=r<=3, r!=1. Fix an integer Q>=1080 with 1/Q<|r-1|.
Pigeonhole the Q+1 fractional parts 0,r,...,Qr into Q intervals of
length 1/Q. Their difference gives integers 1<=q<=Q and p with
|r-p/q|<=1/(qQ). Reduction preserves this inequality and q<=Q.
Since r>=1/3 and Q>=1080, p is positive. The inequality
1/Q<|r-1| excludes p/q=1.

On any interval of length q, compare the functions

    c(u+alpha), c(r u+beta)

with the same first function and a second function of slope p/q
that agrees at the interval's initial point. Their second arguments
differ by at most 1/Q. The code can change only within distance 1/Q
of the 27 grid points j/27 on the unit circle. The rational second
coordinate traverses p whole periods. Thus the fraction of comparison
errors is at most 54/Q, uniformly in both offsets.

After scaling this interval to [0,1), L9446 bounds rational agreement
by 8/27. Tile any interval of length L by complete q-blocks and one
remainder shorter than q. With B=8/27+54/Q, its agreement measure
is therefore at most

    B L+Q.                                                     (3)

This proves an all-interval inequality, including arbitrary starting
points and affine offsets. It does not assume that a finite interval
already contains a common period of the original two frequencies.

## Logarithmic weight

Suppose an agreement indicator f on [a,b], a>0, satisfies (3)
on every initial subinterval. Its cumulative measure F(v) is at most
B(v-a)+Q. Integration by parts gives

    integral_a^b f(u) du/u
      =F(b)/b+integral_a^b F(u) du/u^2
      <=B log(b/a)+Q/a.                                       (4)

## The actual two-clock sectors

Take selected rows s<t, put d=t-s and beta=frac(d rho). It lies
strictly between zero and one, since no positive power of two is
a power of three. Rotation of theta lets us use
u=H 3^theta for the first row. For theta<beta the second row's
argument is r_+ u; for theta>=beta it is r_- u, where

    r_+=3^(K_d)/2^d, r_-=3^(K_d-1)/2^d.

In particular 1/3<r_-<1<r_+<3 and
min(1-r_-,r_+-1)>=eta_M. Taking Q=Q_M gives
1/Q<=eta_M/2, so (3) applies in each sector.

Apply (4) on [H,H 3^beta] and [H 3^beta,3H]. Since
dtheta=du/(u log 3) and log 3>1, their total agreement measure
is at most

    8/27+54/Q+2Q/(H log 3)
      <=8/27+54/1080+2/40
      =107/270<2/5.                                           (5)

This proves the two-row case, with the full logarithmic phase measure.
Clock sectors of very small length remain covered by the same estimate.

For one selected row, the periodic set c(u)=0 has period-one measure
8/27. Tiling gives every prefix an upper discrepancy at most one.
The same weighted argument on [H,3H] bounds its phase measure by
8/27+1/(H log 3), which is smaller than (5) for H>=40Q_M.

The parity of an aligned row multiplier, either one or three, is one.
Thus C_s is precisely the three parity coordinates of the successive
refinement differences in the clean original-pd phase model. If
H=3^h R and R>=1, the single integer choice 3^h>=40Q_M suffices for
every allowed limiting R, including R=1.

## Scope, source price and controls

This argument improves only the refinement budget for sparse
characters. Actual-pd occurrences still require the original phase
extraction and its onset. For a selected full pair, the factor 3^h,
all coefficients, the original past and the full gcd remain payable.
Nothing in (5) selects a nonzero primitive pair of unbounded surplus.

The affine pair lemma is a statement about real periodic functions;
it is intentionally not an exclusion theorem for integer trajectories.
Its phase-only proof would not distinguish a signed cycle by itself.
Such cycles lack the divergent original-pd sampling premise. Replacing
three by five changes both the code and all arithmetic constants; the
ternary constants are not transported. A source-null full-digit filter
still reduces to a constant of primitive precision zero. No part of
the argument treats such a row or a zero evaluation as a supplier.

The pair theorem cannot be inserted for a character with more selected
rows by pairwise decorrelation: L9446's exact higher-support examples
demonstrate that logical gap. The remaining problem must retain the
two-prime frequency restriction, the sector geometry and any growing
support dependence.
