---
name: theory/g1_tower/L3284_nonperiodic_padded_product_supply/_proof
desc: |
  Exact rotation-product jets and a strict Monge minor give short supply;
  positive-orbit clock growth provides the required nonperiodic windows.
tags: []
sources: []
created: 2026-10-26T14:20:00Z
updated: 2026-10-26T14:20:00Z
---

# theory/g1_tower/L3284_nonperiodic_padded_product_supply/_proof

***

## The finite-window index bound

We first allow integers n>=1 and 1<=m with `2m-2<=n`. Put
`K=n-2m+2`, `b=floor(log2 n)`, and assume successive T_j differ
by at least `2b+1`, for j=0,...,n+m-2. Define

    U_r=T_(n-1+r),
    P_0=L_(n-1)^n,
    P_r=L_(r-1)^r L_(n-1+r)^(n-r),             1<=r<m,
    W_0=n U_0,
    W_r=r T_(r-1)+(n-r)U_r,
    V=max_r W_r,
    S_r=2^(V-W_r)P_r,
    G=sum_r Z S_r+2^V Z[X]_(degree<=n).

All coefficients are integers. The slope of each L_j is odd, so
choosing k differentiated factors in a product loses at most
`k U_(m-1)` in valuation. Consequently every Q in G has

    v2(H_k(Q)(rho))>=max(0,V-k U_(m-1)).                   (1)

The padding preserves this because rho is in Z_2.

For `0<=k<=n-r`, the kth Hasse coefficient of P_r contains the term
which differentiates only its n-r high-index factors. That term has
valuation `W_r-kU_r+v2(binomial(n-r,k))`. Any term differentiating
l>=1 low-index factors instead gains at least
`l(U_r-T_(r-1))` before its binomial valuation is counted. The high
and low indices are n places apart, so this gain is larger than b.
For N<=n the formula

    v2(binomial(N,k))
      =sum_(h>=1)(floor(N/2^h)-floor(k/2^h)-floor((N-k)/2^h))

is a sum of at most b terms, each zero or one. Thus the indicated
term is unique at its least valuation. The same formula for r=0 is
immediate from the power of one affine form. After alignment,

    v2(H_k(S_r)(rho))=V-kU_r+v2(binomial(n-r,k)).          (2)

Take rows r=0,...,m-1 and columns `k=K,...,K+m-1`. Each column
is at most n-r for every row, so (2) applies throughout the minor.
The adjacent mixed difference of its valuation matrix is
`-(U_(r+1)-U_r)` plus a correction of absolute value at most 2b.
It is strictly negative. Summing over rectangles shows that swapping
an inversion strictly reduces an assignment's valuation. Therefore
the increasing assignment is the unique least term of the determinant.
Its exact valuation is

    mV-sum_(r=0)^(m-1)(K+r)U_r+B,
    B=sum_(r=0)^(m-1)v2(binomial(n-r,K+r)),  0<=B<=mb.     (3)

Taylor translation at rho is a determinant-one change of coordinates
over Z_2 and preserves the padding module. Complete the minor with
`2^V` times the coordinate rows for the omitted Taylor columns. The
result is a full-rank submodule of the translated padded lattice.
Since G contains `2^V Z^(n+1)`, its index is a power of two. Equation
(3) gives the integer-index bound

    log2[Z^(n+1):G]
      <=(n+1)V-sum_(r=0)^(m-1)(K+r)U_r+mb.              (4)

The completed rows are used locally over Z_2. No rationality of rho,
full rank of the unpadded product rows, or equality with an odd
saturation is assumed.

## Fixed constants and two short polynomials

Set n=64, m=6, K=54, b=6, and U=U_5. The clock-ratio hypothesis
gives `U_r>=(3/5)^(5-r)U`, so

    sum_r U_r >= (1+3/5+...+(3/5)^5)U=(7448/3125)U,
    sum_r(54+r)U_r/64
      >=(54/64)(7448/3125)U=(2+137/12500)U.               (5)

Also W_r<=64U and hence V/64<=U. Let d be the index in (4).
L3164's lattice-counting argument gives two independent vectors of
coefficient sup norm at most B_0 whenever `(B_0+1)^64>d`.
Choose `B_0=ceil(d^(1/64))`. Their coefficient 1-norms are at most
`65 B_0<=130 d^(1/64)`. Substituting (4)-(5) and using
`36/64+log2(130)<8` yields

    max(log2||p||_1,log2||q||_1)
      <=V-(1+137/12500)U+8.                              (6)

Equation (1) gives the stated Hasse bounds. In particular, the
first-jet-adjusted height margin is at least `(137/12500)U-8`.

## Sampling actual positive integer orbits

Let T_eta be the shortcut map with odd branch `(3x+eta)/2`, eta=1
or -1, and even branch x/2, on a forward orbit of positive integers.
For both signs,

    x_t+1 <= (3/2)^t (x_0+1).                            (7)

Indeed the odd step satisfies this one-step inequality, as does the
even step. At an odd state y=x_t, the next odd state occurs h steps
later, where `h=v2(3y+eta)`. The positive integer `3y+eta` is at
most `3(y+1)`, so, with `a=log2 3` and
`C=log2(3(x_0+1))`,

    t_next <= a t+C.                                    (8)

There are infinitely many odd states: a positive even integer cannot
remain even through infinitely many halvings.

Fix D=13. From an odd time t, choose the first later odd time u with
`u>=t+D`. Its preceding odd time v is less than t+D. Applying (8),

    t+D<=u<=a(t+D)+C.

Since `a<5/3` (equivalently `3^3<2^5`), every sufficiently late
chosen time has `u<=5t/3`. Iterating this rule produces an infinite
sequence with both clock hypotheses. Every window of 69 consecutive
chosen times has U tending to infinity as the window moves forward.
This selection includes all intervening orbit letters in its exact
clock; no depth or regularity is imposed on shallow bursts.

To keep a fixed bank M, start with `x_0=cM+d`, where c is an odd
integer. The shortcut cocycle writes

    2^t x_t=A_t M+B_t,

with A_t odd and A_t,B_t integers, using the actual intervening word.
At selected odd times, `v2(A_t M+B_t)=t` exactly. Thus these affine
forms meet the finite-window hypotheses with rho=M. A standard exit
from an initial odd run has `x_0=3^d_0 M-1`, so this interface keeps
the original bank rather than introducing separate finite realizers.
For the seed seven, d_0=3 and M=1 give x_0=26; the same bank-one
root is retained in every later window.

The abstract finite-window argument also applies to multiplier five
and either sign whenever its clock hypotheses hold. The universal
sampling estimate (8) then has `a=log2 5>2` and does not give the
required ratio. Positive multiplier-five cycles with bounded gaps
nevertheless do meet the clock hypotheses at late times and remain
valid controls.

## What is still needed for an orbit exclusion

At a hypothetical fixed integer bank M, sufficiently short polynomials
from (6) satisfy Q(M)=Q'(M)=0: both are divisible by the stated
powers of two and their ordinary absolute values are smaller. If p,q
had squarefree common gcd, L3164 would produce a squarefree
`p+tq`, 0<=t<=126, with norm at most 127 times their maximum norm.
Its value and derivative could not both vanish at M, contradicting
(1) and (6) as U tends to infinity. This is the valid closing
implication; its common-gcd premise remains unproved on H1.

For cyclic controls the short polynomials do have a common repeated
root at their bank. The result supplies height and jet control, not
escape from that root. H1 must enter a further arithmetic argument;
it does not enter (1)-(8). No inference from separate finite lattice
realizers to one infinite integer occurs.
