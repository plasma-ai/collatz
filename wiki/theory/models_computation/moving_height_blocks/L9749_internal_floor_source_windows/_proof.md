---
name: theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_proof
desc: |
  Proof of L9749, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_proof

***

## Carry accounting

Put q_i=C_i/d^i when c=1. The full affine identity gives

\[
q_{i+1}=q_i+\frac{x+q_i}{d n_i},\qquad
1+q_T/x=\prod_{i=0}^{T-1}\left(1+\frac1{d n_i}\right).
\]

The asserted geometric bound follows from n_i>=x/R. For RT<dx,
expand the product bound and use binom(T,k)<=T^k; the geometric series
bounds its excess by (RT/(dx))/(1-RT/(dx)). Multiplying by x gives
the rational bound. In particular RT<=x implies q_T<=RT/(d-1).
For c=-1 put b_i=-C_i/d^i. Positivity of the actual iterates implies
b_i<x, and b_(i+1)=b_i+(x-b_i)/(d n_i). Each increment is at most
R/d, giving 0<b_T<=RT/d.

## Exact source windows

Let h=floor(log2 x), X=2^h, D=d^T and N=2^A z. For c=1 and
RT<dX set G=RTX/(dX-RT). The bound decreases as x increases, so
0<C_T/D<=G. Therefore

\[
\left\lceil N/D-G\right\rceil\le x\le
\left\lfloor (N-1)/D\right\rfloor.
\]

For c=-1 the corresponding interval is

\[
\lfloor N/D\rfloor+1\le x\le\lfloor N/D+RT/d\rfloor.
\]

Intersect with odd x in [2^h,2^(h+1)) and 1<x<=U<=z. The strict
side uses the nonzero integer C_T, not a rounding convention. These are
necessary intervals, not sufficient word-membership conditions. Where
RT>=dX the geometric bound remains valid; the algorithm below instead
checks the finitely many small source heights directly.

## Complete fixed-endpoint cover for 3x+1

For J unpaid blocks set K_1=h+1 and K_(i+1)=bitlength(3^K_i-2).
By the integer endpoint cap, t_i<=K_i, so T<=T_max=sum_i K_i.
Let L(v)=min{t:3^t>=v+2}. Every boundary is at least x, and the last
is z. Thus

\[
T\ge(J-1)L(2^h+1)+L(z),\qquad A\ge J(h+1),\qquad A\ge T.
\]

If L(z)>K_J there is no such source. For a remaining T and binade
cutoffs lo,hi, the source interval requires

\[
3^T\,lo<2^A z\le3^T(hi+G).
\]

Integer bit lengths give finite exact bounds on A. Generate every such
(T,A) interval and replay each candidate from its own original through J
actual blocks. Discard an original as soon as a boundary is below it;
accept only the specified endpoint and the floor on every pre-edge value.
This procedure is complete because every native source obeys all the
outer guards and lies in its own (T,A) interval.

For fixed J, K_i=O_J(h) and T_max=O_J(h). For fixed J,R, sufficiently
large h has RT_max<=2^h, whence G<=RT/2=O_(J,R)(h). At each T, the
ratio (hi+G)/lo is less than 3, so at most two integer A occur. There
are O_J(h) cells of width O_(J,R)(h), hence O_(J,R)(h^2) candidate
entries per source height and O_(J,R)((log U)^3) through U. The remaining
small heights depend only on J,R and are replayed directly. Integer
sizes and native replay costs are polynomial in log U+log z at fixed
J,R. This is not a polynomial cover of variable endpoint space.

## Verification and scope

The evidence checks all odd originals below 2^12 through five unpaid
boundaries for each of the three maps. It separately checks 2,012 exact
(T,A) cover obligations at R in {1,2,4,16}. For the retained original
panel it checks 189 R=16 source-window inclusions, including the source
4934522710657, which first descends at boundary fourteen but already
descends internally on its first odd edge. The floor is never inferred
from an endpoint alone.

The proof is author-recorded. It imports only the stated native cap and
affine interface from L9733. It does not exclude the control cycles or
supply the missing uniform endpoint bound.
