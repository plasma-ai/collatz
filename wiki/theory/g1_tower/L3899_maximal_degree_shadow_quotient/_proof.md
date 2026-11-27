---
name: theory/g1_tower/L3899_maximal_degree_shadow_quotient/_proof
desc: Adjacent coefficient images determine the exact dyadic lattice; its explicit dual metric compares successive minima with complete rational reconstruction.
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# theory/g1_tower/L3899_maximal_degree_shadow_quotient/_proof

***

Use the notation of the claim. Every series below is evaluated in Z_2
when theta occurs. Only finite partial sums are used at the real place.

## The complete image

At H=N-1 there are no contact equations beyond C=[Pf]_(<=H).
Write w_l=2^l a^(H-l). The coefficient monomial q^l has image

$$
I_l=(w_l,w_l F_{H-l}),\qquad 0\le l\le H.
$$

These pairs are integral. Every omitted term in Pf-C has degree at
least N and source index at least one, so its coefficient is divisible
by 2^J_0. Consequently every I_l, and every odd-local integral image,
belongs to the residue lattice

$$
L_E=\{(u,v)\in\mathbb Z^2:\theta u+v=0\pmod {2^E}\}.
$$

Its index in Z^2 is M. For 0<=l<H the adjacent difference is exactly

$$
2I_l-aI_{l+1}=(0,2^N f_{H-l}).                 \tag{1}
$$

The first nonzero f_r with r>=1 has v2(f_r)=J_0. Also
gcd(w_0,...,w_H)=1, since w_0=a^H and w_H=2^H are coprime.
The raw image therefore has an element with first coordinate one
and, by (1), a vertical element with exact valuation E. The index
of this rank-two image has two-valuation at most E. Containment in
L_E gives the reverse inequality. Complete odd saturation removes
exactly the odd part of the index and preserves containment in L_E,
because odd numbers are units modulo M. The resulting lattice has
index M, and is therefore precisely L_E.

This proof uses the complete specialized image. It makes no assertion
that a proper subset of coefficient directions or selected odd primes
has the same image.

## The real metric and allowed lifts

In the weighted coordinates x_l=w_l P_l, the coefficient norm is
sum_l x_l^2 and the two image coordinates are
sum_l x_l and sum_l x_l F_(H-l). Thus the image Gram matrix is

$$
D=\sum_{j=0}^{H}
\begin{pmatrix}1&F_j\\F_j&F_j^2\end{pmatrix},\qquad Q=D^{-1}.       \tag{2}
$$

It is positive definite, since some F_j differs from F_0.
For z in Lambda, an odd multiple of z has an integer coefficient
lift, so z has an odd-denominator lift P_0. The difference between
its real minimizing lift and P_0 lies in the real kernel of a
rational matrix. An integer basis spans that kernel. Approximation
of its real coordinates by rationals with odd denominators gives
odd-denominator lifts with the same image and norms approaching
the real minimum. Clearing these odd denominators gives normalized norms
approaching the real minimum from above. Removing further odd image
content can only decrease those normalized norms.

## Shadows and two-dimensional transference

The dual of L_E consists exactly of

$$
M^{-1}(A,b),\qquad A,b\in\mathbb Z,\quad A=b\theta\pmod M.
$$

For such a character its squared dual norm is

$$
M^{-2} d(A,b)^2,
\qquad d(A,b)^2=\sum_{j=0}^{H}(A+bF_j)^2.                 \tag{3}
$$

Let delta be the minimum of d(A,b) over the nonzero dual numerators,
including b=0. Elementary planar transference gives

$$
\frac{M}{\delta}\le\lambda_2
\le\frac{2M}{\sqrt3\,\delta}.                            \tag{4}
$$

Here is a direct proof of the constant. After an isometry from Q to
the Euclidean metric, take a Gauss-reduced basis u,v with
|u|<=|v| and |<u,v>|<=|u|^2/2. Its lengths are the first two
successive minima. In dimension two the dual lattice is a rotated
copy of the primal divided by its area. Thus its shortest length
is |u|/area, and lambda_2 times that length is the reciprocal sine
of the angle between u and v, between one and 2/sqrt(3).

For b>=1, write h(A,b)=|A|+bS. Equation (3) gives
d(A,b)<=sqrt(N) h(A,b). The minimum h exists, since bounding h
bounds both integer coordinates. Applying this to its minimizing
pair and then (4) proves the claimed lower bound for lambda_2.

For the reverse comparison, put x=A+b f_0 and
y=A+b F_H. All f_j have one sign, so |y-x|=bT. Hence

$$
|x|+bT\le 2|x|+|y|
\le\sqrt5\sqrt{x^2+y^2}\le\sqrt5\,d(A,b).
$$

Moreover

$$
|A|+bS\le |x|+bT+2b|f_0|
\le K(|x|+bT).
$$

It follows that every b!=0 dual numerator has
d(A,b)>=h/(sqrt(5)K), after changing its overall sign when needed.
For b=0, a nonzero numerator has |A|>=M and d(A,0)>=M sqrt(N).
Choosing b=1 and a centered representative A of theta modulo M
shows h<=M/2+S. Under S<=M this is at most 3M/2, so the b=0
numerators obey the same lower bound. Therefore
delta>=h/(sqrt(5)K). The upper bound in (4) proves

$$
\lambda_2\le\sqrt{20/3}\,K M/h.                           \tag{5}
$$

Combining (5) with the lower bound gives the stated logarithmic
interval, without an asymptotic extrapolation.

## Lower precisions add no better floor

If A=b theta modulo 2^e for e<=E, then
(2^(E-e)A,2^(E-e)b) is an E-precision shadow and has height
2^(E-e)h(A,b). Thus

$$
\frac{2^e}{h(A,b)}\le\frac{M}{h}.
$$

The full-precision minimizing shadow attains equality in the maximum.
Even denominators b are allowed here. Requiring reduced odd b would
be a different optimization and would invalidate this scaling argument.

## Integer banks and the root direction

Suppose theta=Y is integral. A shadow not proportional to (Y,1)
satisfies

$$
(|A|+bS)(|Y|+S)\ge S M,                                  \tag{6}
$$

because the nonzero integer A-bY is divisible by M and
S|A-bY|<=S(|A|+b|Y|)<=(|A|+bS)(|Y|+S).
If MT>N(|Y|+S)^2, then SM>(|Y|+S)^2 since S>=T and N>=2.
Thus (Y,1) uniquely minimizes h; proportional pairs with b>1 have
larger height.

The primitive root vector r=(1,-Y) belongs to Lambda. Put
P_Y^2=sum_j(Y+F_j)^2. Formula (2) gives

$$
\|r\|_Q=\frac{P_Y}{\sqrt{\det D}},\qquad
\det D=\sum_{i<j}(F_i-F_j)^2\ge T^2.
$$

Every nonroot image has nonzero integer bank value divisible by M,
so Cauchy--Schwarz gives its norm at least M/P_Y. Also
P_Y^2<=N(|Y|+S)^2<MT<=M sqrt(det D). Hence r is strictly shorter
than every nonroot image. It generates the first-minimum direction;
the shortest nonroot and r then realize the second successive minimum.
This proves the asserted equality with the nonroot minimum.

## Computing the shadow minimum

For rational S>0, use the metric diag(S^2,1) in coordinates (b,A)
and Gauss-reduce the basis (1,theta modulo M),(0,M) to u,v. If
u has b!=0, its L1 height is at most sqrt(2)||u||. Any candidate
iu+jv with |j|>=2 has Euclidean norm at least sqrt(3)||v||,
and if |j|<=1 and |i|>=3 its projection on u is already larger
than sqrt(2)||u||. Thus enumeration with |i|,|j|<=3 contains an
L1 minimizer in this case.

If u has b=0, reduction gives |v_A|<=|u_A|/2 and
|v_b|S>=sqrt(3)|u_A|/2. Therefore h(v)<2|v_b|S, whereas
every candidate with |j|>=2 has height at least 2|v_b|S.
For |j|=1 the centered v_A already minimizes the height over i.
The same finite enumeration is complete, even when S>M and the
shortest Euclidean vector has b=0. This is an exact algorithm,
not a finite precision approximation to the shadow minimum.

## Cofinal rate dichotomy under polynomial source growth

Now fix the source and suppose S_N=O((N+1)^C). A first nonzero
deposit after index zero bounds T and S below by a positive constant
at all sufficiently large orders. Thus K is bounded, S<=M eventually,
and (4)-(5) give, at N=2n,

$$
r_n=2-\log_2 a-\frac{\log_2 h_N}{n}
       +O\!\left(\frac{\log(n+2)}n\right),               \tag{7}
$$

where h_N uses S_(N-1) and precision E=N+J_0.

For completeness, a pigeonhole bound gives h_N<=3 sqrt(M S_(N-1))
once S_(N-1)<=M. Choose B=ceil(sqrt(M/S_(N-1))) and consider
the B+1 residues k theta modulo M, 0<=k<=B. Either two coincide,
or two successive sorted residues differ by at most M/B. Their
difference gives 1<=b<=B and |A|<=M/B. Its height is at most
M/B+B S_(N-1)<=2 sqrt(M S_(N-1))+S_(N-1).
Consequently

$$
\limsup_{n\to\infty}\frac{\log_2 h_{2n}}n\le1.            \tag{8}
$$

If theta=A_0/b_0 is rational in lowest terms, its denominator is
odd and it is an exact shadow of polynomial height. Every
nonproportional shadow obeys the cross-product bound
h_N(A,b)h_N(A_0,b_0)>=S_(N-1)M. The right side grows
exponentially while the square of the exact shadow height grows
polynomially. Thus h_N=|A_0|+b_0 S_(N-1) eventually, and
log2(h_(2n))/n tends to zero.

If theta is irrational, fix any 0<tau<1/2. Suppose, for a
contradiction, that h_N<=2^(tau N) at every sufficiently large
even N. Choose minimizing shadows (A_N,b_N). Consecutive even
orders have common precision N+J_0. Since S_(N+1)>=S_(N-1),
their heights measured with the smaller S_(N-1) have product at
most 2^(tau N+tau(N+2)). If their rational ratios differed,
the cross-product bound would force that product to be at least
S_(N-1)2^(N+J_0), which is larger for all sufficiently large N.
Therefore the rational ratios are eventually all the same.

This constant ratio must equal theta. To see the precision after
reducing fractions, let (A_*,b_*) be its fixed primitive pair.
Write (A_N,b_N)=k_N(A_*,b_*). Since
k_N<=b_N<=h_N/S_(N-1), the lost precision v2(k_N) is at most
tau N+O(1). The primitive pair therefore agrees with theta to
precision at least (1-tau)N-O(1), tending to infinity. Its
denominator must be odd, and theta=A_*/b_*, a contradiction.

Thus h_N>2^(tau N) for infinitely many even N, for every tau<1/2.
Together with (8) this proves limsup log2(h_(2n))/n=1 for
irrational theta. Equation (7) proves the two asserted rate laws.
At a=3, 1-log2(3)<2/5<2-log2(3), so the cofinal 2/5 test is
equivalent to irrationality under the stated growth hypothesis.

The bounded gap between these consecutive even precisions is
essential in this proof. No claim is made for an arbitrary sparse
sequence of prescribed normal orders, a pointwise finite-prefix
threshold, or a real source with unrestricted exponential growth.

All formulas retain eta=-1 and a=5. At five both rates are below
2/5, so that particular threshold no longer distinguishes rationality.
