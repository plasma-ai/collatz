---
name: theory/g2_divergence/L778_centered_weighted_short_span/_proof
title: Proof of the centered lift and short-span codimension estimate
desc: |
  Centering makes the sum of row-height exponents floor(r^2/4).
  A diagonal integer lift clears the numerator and supplies additional
  valuation. Counting fibers outside the span of all short differences
  gives the codimension bound, with the escape hypothesis explicit.
tags: []
sources: []
created: 2026-10-21T00:03:55Z
updated: 2026-10-21T00:03:55Z
---

# Proof of the centered lift and short-span codimension estimate

***

Use the notation of the
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|claim]].
All spans and codimensions below are over Q. Coefficient norms are real
`l1` norms. The subscript in `F_2(x)` specifies the 2-adic evaluation.

## The centered matrix and its integral lift

The order equations for a degree-d denominator are

```text
sum_(k=0..d) q_k b_(j-k)=0,       d+1<=j<=d+r.        (1)
```

First set

```text
m=min_(0<=k<=d)[S_(a-k)-S_(d-k)].
```

Every interval counted in this minimum has length a-d inside
`[0,a)`. Its complement has length d. Consequently
`0<=m<=S_(a-d)` and `S_a-m<=d`. Define the positive integers

```text
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m]
   =2^S_a/[3^m b_(a-k)].                             (2)
```

The indices `a-k` are nonnegative because `a>=d`. Substitute
`q_k=L_k u_k` in (1). After division by `2^S_a/3^m`, its entry
is `b_(j-k)/b_(a-k)=(2/3)^e`. For `h=j-a>=0`, multiply
the row by `3^h`; for `h<0`, multiply it by `2^(-h)`.
These operations give exactly N_r in the statement. When h is
nonnegative, `0<=e<=h`; when h is negative, `h<=e<=0`.
Thus every resulting entry is an integer between one and `3^|h|`.

For even `r=2ell`, the row offsets are `1-ell,...,ell`, whose
absolute values sum to `ell^2`. For odd `r=2ell+1`, they are
`-ell,...,ell`, whose absolute values sum to `ell(ell+1)`. In both cases

```text
R_r=sum_(j=d+1..d+r)|j-a|=floor(r^2/4).               (3)
```

Every L_k is nonzero. This diagonal substitution and the nonzero row
scalings therefore identify the rational kernels exactly; P is uniquely
determined by Q. They do not claim that (2) covers every integral pair.

For `0<=j<=d` and `k<=j`, the contribution to the numerator
coefficient is

```text
q_k b_(j-k)
 =u_k 2^[S_a-S_(a-k)+S_(j-k)]
       3^[S_(a-k)-S_(j-k)-m].                        (4)
```

Both exponents are nonnegative: `j<=d<=a` gives
`S_(a-k)-S_(j-k)>=S_(a-k)-S_(d-k)>=m`. They sum
to S_a-m. Thus P is integral. The coefficients of Q have the same
nonnegative-exponent property. Each term in (4) has absolute value
at most `3^(S_a-m) |u_k|`; consequently

```text
||Q||_1<=3^(S_a-m) ||u||_1,
||P||_1<=n 3^(S_a-m) ||u||_1.                        (5)
```

Equations (1) prove order at least `d+r+1=3r+1`. This proves
the entire integral lift, including the numerator height.

## An anisotropic box argument

Let H be a positive integer. Apply N_r to the integer box
`{0,...,H}^n`. Row j takes at most `nH3^|j-a|+1` values.
Since `n3^|j-a|>1`, the number of images is strictly below

```text
n^r (H+1)^r 3^R_r.                                  (6)
```

For `H_0=n3^ceil(r/4)`,

```text
(H_0+1)^(r+1)>n^(r+1)3^[(r+1)ceil(r/4)]
                >n^r 3^R_r.                         (7)
```

The last comparison uses `(r+1)ceil(r/4)>=R_r` and `n>1`.
There are more box points than images. Their nonzero difference
has integer coordinates, lies in the kernel and has sup norm at
most H_0. This proves the sharper one-vector clause.

For the short-span clause, let `rho=rank N_r`, let `K=ker_Q N_r`,
and let W be the span of all integer kernel vectors of sup norm
at most H. Write `s=dim W` and `c=dim K-s=n-rho-s`.
The positive matrix has rho>=1. Choose rho independent rows of N_r.
Their values determine all row values, and their row exponents
have sum at most R_r.
The number of distinct images is therefore strictly below

```text
n^rho (H+1)^rho 3^R_r.                               (8)
```

Any two box points in one fiber differ by a vector in W. A set
of s coordinate projections is injective on W: take a nonzero
s-by-s coordinate minor of a basis matrix. The same projection
is injective on an affine translate of W. Therefore a fiber
contains at most `(H+1)^s` box points. Combining this with (8)
and the total `(H+1)^n` gives

```text
(H+1)^c < n^rho 3^R_r.                              (9)
```

Now set `H=n^(4p)3^(pr)`, with `1<=p<=4`. If
`c>=r/(4p)`, then

```text
(H+1)^c > H^c >= n^r 3^(r^2/4) >= n^rho 3^R_r,
```

contradicting (9). Hence `c<r/(4p)`. Fractional exponents in
this comparison are inequalities between positive real numbers;
H itself and every counted point are integral. In particular,
at p=4 the integer codimension is at most `ceil(r/16)-1`.
Rank deficiency has not been discarded.

This proof constructs neither a small basis by elimination nor a
vector outside a prescribed hyperplane. It proves that actual
bounded integer vectors span a subspace of the stated codimension.

## The valuation paid for by the same lift

For `j>d+r` and `k<=d`, one has `j>a`. Thus

```text
v_2(q_k b_(j-k))
 >= S_a-S_(a-k)+S_(j-k) >= S_a                       (10)
```

for nonzero terms. The order already proved removes all earlier
remainder coefficients. Since `v_2(x)=9`, convergence of the
remainder and the ultrametric inequality give

```text
v_2(Q(x)F_2(x)-P(x)) >= 9(3r+1)+S_a                 (11)
```

unless it vanishes. Suppose `F_2(x)=A/217` with a fixed integer
A. Because Q and P are integral of degree at most d,

```text
I=729^d[AQ(x)-217P(x)] in Z.                         (12)
```

Both 217 and 729 are odd, so (11) gives the stated valuation.
The real bound follows from (5), `0<x<1`, and the triangle
inequality. If I is nonzero, `J=I/2^S_a` is an integer and

```text
v_2(J)>=27r+9,
|J| <= (|A|+217)(n+1)729^(2r)
           [3^(S_a-m)/2^S_a] ||u||_1.               (13)
```

For `||u||_infinity<=H_(r,4)=n^16 3^(4r)`, use
`||u||_1<=nH_(r,4)` and
`3^(S_a-m)/2^S_a=(3/2)^(S_a-m)2^(-m)<=(3/2)^(2r)`.
Apart from the factor `(|A|+217)n^17(n+1)`, the right side is

```text
E_r=729^(2r)(3/2)^(2r)3^(4r)=3^(18r)/2^(2r).
```

It satisfies

```text
E_r/2^(27r)=[3^18/2^29]^r,
3^18=387420489 < 536870912=2^29.                     (14)
```

Therefore `E_r/2^(27r)` tends to zero exponentially. The fixed
A and the polynomial factor in r do not change this limit. For
all sufficiently large r the bound in (13) is smaller than
`2^(27r+9)`, which a nonzero J cannot satisfy. Thus I=0 for
every vector defining W_(r,4), and linearity gives its vanishing
on that entire rational span.

## The exact remaining nonvanishing condition

For a literal positive 222/322 realizer,
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777's
necessary seed identity]] gives `A=217-128z` and its aperiodicity
argument applies. At unbounded normal indices s, L777 gives two
degree-s, order-2s integer pairs with determinant `c_s X^(2s)`,
where `c_s!=0`. At `r=ceil(s/2)` and `s>=5` they belong to
the present order space. Since x is nonzero, their evaluated
determinant is nonzero, so the functional with coefficients A and
-217 cannot vanish on both. This holds for every fixed integer A.
The invertible diagonal lift above carries those levels
to K, without a change of source or an extra hypothesis.

If the functional is nonzero on W_(r,4) at unbounded levels,
at least one bounded integer generator has nonzero evaluation
there. Equations (13)--(14) exclude that possibility under the
seed identity, proving the stated conditional exclusion.

The codimension estimate alone cannot provide this last premise.
One evaluation hyperplane can contain W_(r,4) whenever its
codimension in K is positive. Unbounded nonvanishing on K and
a large bounded span in K are not identified. No original-SM
jump or collision premise is used or weakened. The uniform
short-escape conclusion remains open.

## A prime-three sufficient test after a literal shift

Write Z_t for the successive actual macro anchors and set
`U_t=Z_t+4`, `A_t=217-128Z_t`. Direct composition gives

```text
U_(t+1) = (729/512) U_t                         if eta_t=0,
U_(t+1) = (729/1024)(3U_t-4)                    if eta_t=1,
A_(t+1) = -[3^(6+eta_t)/2^(2+eta_t)] Z_t.             (15)
```

Every U_(t+1) is an integer. Since its displayed denominator is
coprime to 729, (15) implies `729|U_(t+1)` for both choices.
Thus `Z_t=-4 mod 729` for every t>=1, so `3` does not divide
Z_t there. The literal first depth in macro t is `2+eta_t`,
and hence `v_2(Z_t)=2+eta_t`. The last formula in (15) is
therefore an integer identity, with

```text
v_3(A_t)=6+eta_(t-1),                t>=2.            (16)
```

Fix any t>=2. The shifted source `eta_(t+j)` and its fixed
positive anchor Z_t satisfy the same necessary seed identity.
Use (1)--(14) for that shifted source, retaining its own cumulative
counts and its fixed `A=A_t`. For arbitrary integral Q and P
of degree at most d, write `p_d=[X^d]P`. All terms of
`729^dP(512/729)` below degree d are divisible by 729. Since
`729|A_t`, the cleared evaluation obeys

```text
I = -217*512^d p_d  (mod 729).                       (17)
```

Both 217 and 512 are units modulo 729. Consequently
`p_d not=0 (mod 729)` implies I!=0. Under the seed identity,
the box H_(r,4) makes I=0 at all sufficiently large r, so every
budgeted lifted numerator instead has `729|p_d` there. Producing
a budgeted vector violating that congruence at unbounded r for one
fixed shifted source would contradict actual realization.

This test is sufficient only. A nonzero I can also be divisible
by 729, and a nonzero integer functional on the full kernel need
not take a value outside `729 Z` on the bounded vectors. In
particular, neither rational rank nor a vector in a reduced kernel
modulo three establishes the required short integral lift. ∎
