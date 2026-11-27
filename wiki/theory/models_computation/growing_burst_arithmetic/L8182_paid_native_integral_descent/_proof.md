---
name: theory/models_computation/growing_burst_arithmetic/L8182_paid_native_integral_descent/_proof
title: "Argument for L8182"
desc: "Complete author argument and exact scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# Argument for L8182

***

## Exact finite data and primitive price

Use the full source normalization of
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]]:

\[
W_j=V+q_j=2^{a_j}v_j/3^{K_j},\quad
a_{j+1}=a_j+e_j+k_{j+1},\quad K_j=\sum_{i<j}k_i,
\quad a_0=K_0=q_0=0.
\]

All k_j,e_j are the actual complete conductors of one original, and v_j
is odd. The positive increments are
q_(j+1)-q_j=(2^e_j-1)2^a_j/3^K_(j+1).
There are enough native data through index 2T. These identities do not
assume divergence. Write qbar_j=q_(2j) and u_j=qbar_(j+1)-qbar_j.
The kernel constraints telescope to the earlier expression

\[
B(p)=\sum_i p_i\lambda^i q_{2(T-i)}
    =\sum_i p_i\lambda^i q_{2(n+1-i)}.\tag{1}
\]

The difference is the sum of the t vanishing kernel equations. D_n is
an odd common denominator of A=p(lambda) and this earlier B. Since
0<lambda<1 and q_j is nondecreasing,

\[
|A|+|B|\le L_n\|p\|_1.\tag{2}
\]

For a nonzero affine image put g=gcd(D_n A,D_n B) and
(a,c)=(D_n A,D_n B)/g. Odd denominator clearing does not change a
two-adic certificate. The primitive certificate is b=beta(p)-v_2(g).
Its exact gain is

\[
b-\log_2(|a|+|c|)
=\beta(p)-\log_2\big(D_n(|A|+|B|)\big)
 +\log_2(\operatorname{oddpart}(g))\ge C_{n,t}(p).\tag{3}
\]

Thus all content is retained; no unknown cancellation is spent.
If aV+c is nonzero, its integrality gives

\[
2^b\le |aV+c|\le (|a|+|c|)V.\tag{4}
\]

C remains defined for a nonzero polynomial whose affine image is zero;
it is then a budget for a possible descendant, not a nonzero-row gain.

## Integral exact sequence

If A=0, the primitive integer polynomial Pz-Q divides p in Z[z]. Write
p=(Pz-Q)r, and set

\[
E_h=\sum_i r_i\lambda^i u_{n-1+h-i}.
\]

The old constraints are Q(E_h-E_(h+1))=0, for 1<=h<=t,
and B(p)=-Q E_(t+1). Therefore B=0 is precisely the additional condition
that makes all t+1 E_h vanish. Conversely these new equations imply
the old equations and A=B=0. This proves the exact equality of integer
lattices, with no saturation or rational-to-integral step omitted.
For t=0 the same computation says B=-Q E_1.

## The fully paid increment

The coefficient norm satisfies

\[
\|p\|_1=\|(Pz-Q)r\|_1\ge(P-Q)\|r\|_1.\tag{5}
\]

Solving the coefficient equations from the leading end gives

\[
r_i=\sum_{h=i+1}^{n}\frac{Q^{h-i-1}p_h}{P^{h-i}}.
\tag{6}
\]

P is odd and a_(2(T-i))>=a_(2(T-h)) for h>i. Each contribution in (6),
after adding its new weight 7i+a_(2(T-i)), has valuation at least
beta(p)-7. Hence beta(r)>=beta(p)-7.
For every index i of D_(n-1), the index i+1 term in D_n has exponent
five larger. Also L_n>=L_(n-1). Therefore

\[
D_n\ge P D_{n-1},\qquad
C_{n-1,t+1}(r)-C_{n,t}(p)
\ge\log_2(P-Q)+\log_2 P-7
=\log_2\frac{P(P-Q)}Q.\tag{7}
\]

This increment is approximately 7.77030255455 bits. The proof has no
bound on the conductors, no good-minor assumption and no infinite limit.
In forward rational coordinates division by z-1 has the sharp estimate
||d||_1<=(n/2)||w||_1, attained at w=z^n-1. That coordinate bound does
not contradict (7); it omits the integer normalization and decreasing
odd denominator used here.

## Finite signed nonvanishing and the original source

Put f_j=W_(2j), w_j=p_(n-j)lambda^(n-j), and f_T=V+q_(2T).
Then

\[
AV+B=f_TA-\sum_{j=0}^n w_j(f_T-f_{j+t+1}).\tag{8}
\]

The absolute remainder is bounded by

\[
E=\sum_j|w_j|(f_T-f_{j+t+1})
 \le\|w\|_1\big(q_{2T}-q_{2(t+1)}\big).
\]

Thus V|A|>E certifies nonvanishing; |A|>E is a sufficient source-free
criterion for V>=1. Everything is read from the same finite prefix.
It does not supply a relation meeting that criterion at a useful price.

For the whole ternary original n_0=2^k_0 V-1, the primitive pullback of
(a,c) has coefficients

\[
\frac{(a,\ a+2^{k_0}c)}{\eta},\quad
\eta=\gcd(a,2^{k_0}),\quad
b_{\rm original}=b+k_0-v_2(\eta).
\tag{9}
\]

This is the entire gcd because gcd(a,c)=1. Its height and original
evaluation are paid again. In particular an initial long Mersenne burst
stays in K_j,D_n and the coefficients; V is not a new cheaper original.

## Cancelling source-zero rows

Suppose p,q are independent in the same kernel, their evaluations at V
vanish, and A(p),A(q) are nonzero. Let N_p=P^n A(p), N_q=P^n A(q),
g=gcd(N_p,N_q), and c=(N_q/g)p-(N_p/g)q. This is a nonzero integral
affine-zero row, so r=c/(Pz-Q) belongs to the next kernel.
With H=max(||p||_1,||q||_1), beta_0=min(beta(p),beta(q)) and

\[
C_{\rm pair}=\frac{|N_q|\|p\|_1+|N_p|\|q\|_1}{gH},\quad
B_{\rm pair}=\beta_0-\log_2(D_nL_nH),
\]

integer combination cannot decrease the raw certificate below beta_0,
and its coefficient norm is at most C_pair H. Consequently

\[
C_{n-1,t+1}(r)\ge B_{\rm pair}
+\log_2\frac{P(P-Q)}Q-\log_2 C_{\rm pair}.\tag{10}
\]

Both input heights and the full normalized multipliers are present.
Taking a source-zero p and a known affine-zero z gives the pair p,p+z,
whose normalized multipliers are one and C_pair<=2. This rebasing pays
the height and certificate of z and its lift. It constructs no bound
for that joint price and no guarantee that the descendant is nonzero at V.

## Complete image-volume identity

For T=2m, n=2m-t-1 and a nonsingular m-square matrix
(u_(1+i+j)), let K_t=K_(n,t). Then rank K_t=2m-2t, K_m=0, and every
Phi_t has rank two, by the finite argument of
[[theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank/_index|L8178]].
Define gamma_t=covol((Pz-Q)K_(t+1))/covol(K_(t+1)), with covol(0)=1,
and let J_t be the two-dimensional Jacobian of Phi_t on span(K_t).
Orthogonal projection to the complement of its kernel gives

\[
\det I_t=\frac{D_n^2J_t\operatorname{covol}(K_t)}
 {\gamma_t\operatorname{covol}(K_{t+1})},\qquad
I_t=D_n\Phi_t(K_t)\subseteq\mathbb Z^2.\tag{11}
\]

This follows by extending a basis of the integer kernel to a basis of
K_t, projecting the extension, and applying the Jacobian on that
two-dimensional complement. The kernel is saturated because its target
is torsion-free. The determinant of I_t is the gcd of all its two-square
image minors, not one chosen pair or separately primitive rows.

For an integer basis with Gram matrix G and integer image matrix Y,
the equivalent exact squared identity is

\[
\det(Y^T G^{-1}Y)\det G
  =(\det I_t)^2\operatorname{covol}((Pz-Q)K_{t+1})^2.\tag{12}
\]

Every element (a,c) of I_t obeys aV+c=0 mod 2^beta_t, where
beta_t=min_(0<=i<=n)(7i+a_(2(T-i))). Hence det I_t>=2^beta_t.
Multiplying (11) cancels the kernel covolumes, since K_0=Z^(2m) and
K_m=0, and yields

\[
\sum_{t=0}^{m-1}\beta_t\le
2\sum_t\log_2D_n+\sum_t\log_2J_t-\sum_t\log_2\gamma_t.\tag{13}
\]

The coefficient-shift operator is an isometry in Euclidean norm;
triangle and reverse-triangle inequalities therefore give
(P-Q)^d<=gamma_t<=(P+Q)^d, d=rank K_(t+1).
Neither (11) nor (13) estimates the last useful direction away from
the source-zero line. The corresponding failed replacements are recorded
in L8184 and L8185 and in the signed-descent research page.

## Controls and remaining scope

The integral sequence is algebraic and transports to the actual signed
and quinary maps. For multiplier five, P=3125 and Q=128 give a larger
local increment, approximately 16.15894384 bits. Actual positive cycles
through 5 for 3x-1 and through 13 for 5x+1 retain source-zero descendants
in the tested banks, despite positive local increments. Their full
pullback uses ((q-2)a, carry*a+2^k_0 c) and its entire gcd.
The ternary finite sign test uses positive-one carry; the global good-order
argument additionally needs the stated two-limit premise. Neither is
silently transported to a control that lacks it.

A change of lambda chart only rewrites the same weighted polynomial after
clearing diagonal denominators. It leaves the primitive descendant image
and certificate unchanged; the initial coefficient and denominator costs
change. The evidence checks charts 1/3 and 1/9 as well as 128/243.

The proved improvement concerns a given exact affine-zero input. Obtaining
cheap inputs, lifts and an eventual source-nonzero output on one unchanged
integer remains open. No growing-dimensional Subspace Theorem or estimate
for that escaping height is a premise of this result.
