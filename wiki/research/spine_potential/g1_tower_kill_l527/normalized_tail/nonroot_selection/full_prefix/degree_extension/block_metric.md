---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/block_metric
desc: Full shifted Gram matrices give an exact degree-extension metric; finite repairs survive while a uniform one-degree contraction fails.
tags: []
sources: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/block_metric

***

The formulas here are author-recorded. They estimate the real quotient
defined in [[theory/g1_tower/L3897_variable_degree_contact/_index|L3897]],
whose complete lattice and odd-local reconstruction must be retained
separately. In particular a rational real minimizer may have an even
denominator.

## Full block formula

Let x_1,x_2 be the weighted coefficient rows of a balanced contact
basis and let I be its two-row image matrix. For k=H-n, make W_k
from shift^j x_i for 0<=j<=k and i=1,2, padding with zeros to
length H+1. Let I_k repeat the two rows of I at each shift. Then

$$
G_k=W_kW_k^t,\qquad
Q_{n+k,2n}=(I_k^tG_k^{-1}I_k)^{-1}.
$$

L3897's rational parametrization proves the rows are a full basis.
Indeed the real shift is the degree-H lift q^j P_i/(a^(k-j)2^j);
its weighted coefficients are precisely the shifted row and its
image is unchanged. The even denominator here is used to calculate
a real minimum only. Image membership is still computed from the
complete odd-local integer kernel. L3897 supplies actual integer
witnesses approaching that minimum with arbitrarily small slack.

For one extra degree put E_ij=<x_i,x_j>, T_ij=<x_i,shift x_j>, and

$$
B=2E-T-T^t,\quad C=T-E,\quad K=(T-T^t)/2.
$$

The zero-image kernel in these coordinates is spanned by
shift x_i-x_i. It has Gram matrix B and cross Gram matrix C
with the old lifts. Orthogonal projection therefore gives

$$
E_{\rm new}=E-CB^{-1}C^t
=E-\left(\frac14+\frac{K_{12}^2}{\det B}\right)B.
$$

For the second equality, C=-B/2+K and K is skew. The two cross
terms cancel and KB^(-1)K^t=(K_12^2/det B)B for every symmetric
two-dimensional B. The matrix B is positive definite because the
finite difference map is injective on finite coefficient sequences.
The image-coordinate metric is I^(-1)E_new I^(-t). No scalar pivot
or off-diagonal inverse is omitted.

## A bound that is too weak, and a false stronger bound

For a row x of length H+1, padded by zeros at both ends, telescoping
and Cauchy--Schwarz give

$$
\|x\|^2\le\frac{(H+1)(H+2)}2\|x-\operatorname{shift}x\|^2.
$$

The average of x and its shift has the same real image and squared
norm ||x||^2-||x-shift x||^2/4. Consequently

$$
Q_{H+1,N}\le
\left(1-\frac1{2(H+1)(H+2)}\right)Q_{H,N}.
$$

This is a universal all-order inequality. Across at most n added
degrees it gives only O(1/n) logarithmic improvement, whereas the
supplier may need a linear improvement. That exact estimate is too
weak; it does not disprove degree extension.

The proposed stronger inequalities B>=E/2 and
Q_(n+1,2n)<=3Q_(n,2n)/4 are false at critical n=150. The complete
critical word generator is retained in the linked evidence imports.
An additional legal finite-prefix counterexample to B>=E/2 has
n=12 and successive gaps
(4,3,0,0,3,2,2,0,1,2,3,0,3,3,0,0,3,3,3,4,3,4,3,4).
The checker recomputes E and B and tests their exact principal minors.

At the same critical n=150, the full block formula gives
Q_(n+k,2n)<=3Q_(n,2n)/4 for k=2,4,8, with no loss of guaranteed
source precision. Thus a source-conditioned block estimate remains
a credible repair. No uniform block length or cofinal selection has
been established.

## Paid finite comparisons

The displayed rates are approximate values of
(log2 R-n log2 a-J_(N-H-1))/n, where R is the complete second
minimum. All pass/fail decisions in the evidence use the exact
inequality R^10<=a^(10n)2^(10J_(N-H-1)+4n).

| Source and normal order | Balanced H=n rate | H=n+1 rate | Guaranteed bits lost |
| --- | --- | --- | --- |
| Critical, n=60 | approximately 0.732434 | approximately 0.258723 | 0 |
| Paired, n=28 | approximately 0.994211 | approximately -0.281905 | 0 |
| Alternating, n=18 | approximately 0.721103 | approximately -0.401608 | 0 |
| Actual seed 27, n=13 | approximately 0.562771 | approximately 0.370195 | 0 |

The critical n=28,119,150,181 tests also pass with one extra degree
after paying precision; n=28 loses two guaranteed bits and the
other three lose none. Critical n=60,H=91 retains E=152; H=92
crosses a deposit and loses two guaranteed bits. The paired images
at H=28 and H=29 have the same index, 2^65, so that gain is in
the lift metric rather than a fresh odd index.

Explicit odd-cleared witnesses at critical (n,H)=(60,61) use odd
denominators of 1903 and 1917 bits. Their full image content pays
those denominators and their costs lie within a factor 1025/1024
of the real minima. One real minimizer has an even denominator.
At actual seed 27,(n,H)=(13,14), both real minima have even
denominators; the allowed approximations retain the exact root Y=28.
The signed-three and five controls are also retained, including
five's Y=3x+1 congruent to 1 modulo 3 and the actual seed-seven
root Delta(s)=9(s-7)/4096 at s=7,M=1,Y=8.

These are finite second-minimum comparisons. A balanced first vector
at a negative rational root can already be nonroot at every positive
integer bank. Therefore a failed balanced second-minimum test does
not refute the weaker bank-specific supplier.

## Coverage by an earlier order

For an earlier normal m<=n, multiplication by q^(2(n-m)) sends its
degree-m contact pair to degree H=2n-m with order N=2n. Image and
weighted norm both scale by 4^(n-m). Thus

$$
R_{2n-m,2n}\le4^{n-m}R_{m,2m}.
$$

The clock in the new guaranteed precision is J_(m-1), exactly the
old clock. The normalized logarithmic cost increases by
(n-m)log2(4/a). This can cover intermediate cuts but cannot create
a cofinal strict margin from one fixed finite witness: at a=3 its
limiting slope is log2(4/3)>2/5. The new one-degree metric gains
are not explained by this shift alone.

The remaining task is the [joint block and complete-minor supplier](_index.md).
Hadamard estimates for the actual-bank series cost quadratic bits;
real monotonicity and divisibility separately do not control its
ordinary size or locate a nonroot class.
