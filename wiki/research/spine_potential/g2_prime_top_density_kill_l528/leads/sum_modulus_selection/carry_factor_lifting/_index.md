---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting
title: Carry-factor descent and the integral lifting gap
desc: |
  Exact carry factors explain a failure of dense-relation nonvanishing
  and can be stripped integrally inside the height budget. A qualifying
  window has controlled real conditioning but a large integer escaping
  minimum. Neither observation supplies the uniform selector height.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T14:35:59Z
---

# Carry-factor descent and the integral lifting gap

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/evidence/_index|evidence/]]: Replays the qualifying r=613 archive, dense carry cancellation and
exact factor descent. Integer residual certificates prove real
singular-value bounds for the window and its sum-row augmentation.

***

**Standing.** Author investigation by Plasma AI. The algebraic statements
below are proved directly. The conditioning comparison is an exact finite
certificate, with floating arithmetic used only to propose a rational
inverse. No independent verification or asymptotic height estimate is
claimed.

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
lead's]] conventions:

```text
alpha=128/243, beta=243/128,
F(X)=sum_(j>=0) a_j X^j,  a_j in {-1,1},
M_r[i,k]=a_(2r+1+i-k),  0<=i<r, 0<=k<=2r,
Lambda_r=ker_Z M_r.
```

The target is one fixed c<5 and unbounded actual full, untrapped
5-or-23 jump levels in E_r<r/10, carrying either an integral escaping
vector of height at most 2^(cr), or integral vectors of that height
spanning the entire rational kernel. A low-dimensional quotient or a
small real solution is not that construction. Extension beyond pair
balance, P5 and L528 remain separate.

## Dense relations can have identically zero tail value

Put T_j=sum_(m>=0) a_(j+m) alpha^m in Z_2. For an integer polynomial
G(X)=sum g_k X^k and a start i, define

```text
d_m=sum_k g_k a_(i+k+m),
D(X)=128X-243,
Q(X)=D(X)G(X),
c_m=sum_k q_k a_(i+k+m)=128d_(m+1)-243d_m.
```

The tail recurrence 128T_(j+1)-243T_j=-243a_j gives, for every
infinite sign sequence,

```text
sum_k q_k T_(i+k)=-243d_0.                            (1)
```

If d_0,...,d_(R-1)=0 and d_R is nonzero, with R>=1, then
c_0,...,c_(R-2)=0 and

```text
c_(R-1)=128d_R,
v_2(c_(R-1))=7+v_2(d_R),
sum_(m>=0) c_m alpha^m=0.                             (2)
```

The first nonzero term therefore need not determine the valuation of
the sum. This does not affect
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797's
relation-run bound]], whose hypothesis v_2(c_R)<=6 prevents this
cancellation. It defeats the extension that simply deletes that
hypothesis for dense relations.

This occurs inside the retained qualifying r=613 window of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|integral-quotient
certificate]]. Take

```text
G=(1-X^302)(1+X^2+...+X^312),  Q=(128X-243)G.
```

Here G has degree 614, height one and weight 302. It is
anti-reciprocal, and at i=1 its forward relation vanishes for 1225
shifts. Q has degree 615, height 243, weight 112042, coefficient
gcd one, and Q(1)=0. Its forward relation vanishes for 1224 shifts;
its convolution also vanishes throughout the original M_613 window.
It is a primitive integer kernel vector at the same actual full,
untrapped, low-collision level. It escapes neither modulus.

For any extension that is not eventually periodic, G eventually fails.
Otherwise its fixed recurrence, with nonzero leading coefficient,
determines successive signs from finitely many sign states, forcing
eventual periodicity.
At the first failure, (2) applies and Q has zero tail value.
The evidence checks the finite relations and a constant-tail algebra
specialization: its first nonzero d is d_1227=-2 and its first nonzero
c is c_1226=-256. That specialization is only an exact telescope
check; it is not an aperiodic rational-value example.

## What removing the carry factor actually proves

There is a useful exact normalization. Let r>=1, {u,v}={128,243},
C(X)=uX-v, and let a nonzero Q in Lambda_r satisfy

```text
Q=C G in Q[X],       H=||Q||_infinity,
2r H < 115 * 243^r.                                  (3)
```

Then G is integral, has degree at most 2r-1, and

```text
||G||_infinity <= H/115,
[GF]_j=0 for 2r<=j<=3r.                              (4)
```

In particular G belongs to the same Lambda_r. Both orientations of
the carry factor are included: 243X-128 vanishes at alpha, whereas
128X-243 is the factor in the forward-tail identity (1).

To prove integrality without a denominator assumption, divide by
uX-v from the highest degree. If Q has degree d, its vanishing at
v/u gives

```text
sum_(k=0)^d q_k v^k u^(d-k)=0.
```

Modulo u this forces u to divide q_d, since gcd(u,v)=1. Subtract
(q_d/u)X^(d-1)(uX-v) and repeat. Every quotient coefficient is an
integer. For the height, let T=max|g_k|. When v=243, a coefficient
-vg_k+ug_(k-1) at a maximal g_k has magnitude at least 115T.
When u=243 use ug_k-vg_(k+1) instead, with coefficients outside
the support set to zero. Thus H>=115T.

Set b_j=[GF]_j. The order equations give
u b_(j-1)=v b_j for 2r+1<=j<=3r. Coprimality implies an
integer t with

```text
b_(2r+s)=u^s v^(r-s)t,  0<=s<=r.                     (5)
```

One endpoint is 243^r t. But |b_j|<=||G||_1<=2rH/115,
so (3) forces t=0, proving (4).

Condition (3) holds for every r>=1 when H<=2^(5r). Indeed
2r(32/243)^r<115; the left side is at most its first value,
since the ratio of consecutive values is at most 64/243<1.
Repeated exact carry-factor division therefore terminates with a
nonzero integral polynomial in the same order kernel and strictly
smaller height.

This is division of an existing factor, not a license to add
arbitrary carry corrections. Also C(1)=+115 or -115: a multiple
cannot escape either selected prime, and its quotient may still fail
to escape. The example above descends to G with G(1)=0. Nor does
stripping a family preserve its rational rank: distinct multiples
can descend to the same polynomial. No full spanning family follows.

For Q in Lambda_r and U in Z[X] with deg U<=2r-1, the correction
Q+C U belongs to Lambda_r exactly when b_j=[UF]_j satisfies
the recurrence in (5). If ||U||_1<243^r, that recurrence forces
all b_j in (5) to vanish. Thus a bounded legal correction already
lies in an extended order kernel. The missing bounded integral
lift has not been removed.

## Carry-free is not a nonvanishing theorem

The elementary expansion

```text
T_(i+k)=beta^k T_i-sum_(j=0)^(k-1) beta^(k-j)a_(i+j)
```

shows that, for any Q of degree d,

```text
sum_k q_k T_(i+k)=Q(beta)T_i-B_(Q,i),
B_(Q,i)=sum_(k=1)^d q_k sum_(j=0)^(k-1) beta^(k-j)a_(i+j).
                                                               (6)
```

Here B_(Q,i) is rational and uses only the first d letters.
If Q(beta) is nonzero, vanishing is exactly the prescribed rational
value T_i=B_(Q,i)/Q(beta). Removing the factor 128X-243 excludes
the extension-independent cancellation in (1), but it does not
exclude this rational value for the particular source under attack.

More precisely, fix those d letters and vary all later letters.
Two continuations that first differ at a later position have
distinct T_i: the first difference has valuation 7m+1 and every
later term has strictly larger valuation. Thus the left side of
(6) can vanish for every continuation only if Q(beta)=0 and
B_(Q,i)=0. Exact division then returns the carry-factor case.
This characterizes universal cancellation, not cancellation on a
hypothetical rational-value source.

## Controlled real conditioning does not control the integral lift

The same r=613 literal prefix gives a direct test of a real
least-squares approach. Let A be M_613 with the all-ones row
appended. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/evidence/_index|exact
evidence]] proves

```text
sigma_min(M_613)>1/200,
sigma_min(A)>2^(-15),
2^704<h_5(613)<2^708.                                 (7)
```

The singular values in (7) are the least row singular values.
Thus the comparison includes the sum functional as well as the
homogeneous matrix. It is not caused by forgetting the extra row.
There is also a rational vector q in ker_Q M_613 with sum q_k=1
and ||q||_infinity<700: divide the retained primitive generator R
by the nonzero integer R(1). This rational vector is not an
integral modular witness.

Here is the exact certificate behind the spectral bounds. For
B=MM^t, or B=AA^t, the program proposes an integer matrix C by
rounding a floating inverse at denominator D=2^40. It accepts only
the integer inequalities

```text
e=||BC-DI||_infinity < D/16,
s=||C||_infinity < K(D-e),
```

with K=40000 for M and K=2^30 for A; matrix infinity norm means
maximum absolute row sum. The Neumann series for BC/D shows
||B^(-1)||_infinity<=s/(D-e)<K. Since B is a real symmetric
Gram matrix, its least eigenvalue is greater than 1/K.
Consequently sigma_min(M)>1/200 and sigma_min(A)>2^(-15).
Floating eigenvalues are not evidence for either assertion.

The unchanged quotient certificate proves the all-witness height
inequality in (7), actual jump, full/untrapped ranks and E_613<613/10.
The new driver reruns those obligations before the comparison.
Hence merely replacing an integer correction by a controlled real
inverse omits an essential step even at a qualifying window.
This finite example does not refute an eventual bound with rate c<5:
its explicit integer witness is comfortably inside that budget.

## Post-mortem and remaining sketch

The attempted repair sought to control the primitive remaining
quotient by the realizer's carry relation or by a real inverse for
the order equations. Carry compatibility with the selected primes
holds, and exact factor division decreases height and preserves the
same window in (3). Dense nonvanishing without a valuation hypothesis
is false, however; carry-free nonvanishing still needs a rational-value
exclusion; and a real inverse supplies no bounded integral correction.

The spectral comparison decides against using real conditioning alone
as that correction estimate. The carry-factor test decides against
unrestricted dense nonvanishing. Neither rejects a construction with
additional arithmetic hypotheses, and neither is an asymptotic
obstruction to the selector.

No uniform-height link has moved. A successful continuation must
bound an actual integral escaping lift, or the primitive heights of
a full rational spanning family, on unbounded eligible levels.
Exact factor descent can normalize such a construction; it cannot
construct its starting family. No such new uniform estimate is
currently justified here. The original SM height obligation remains,
with its candidate seed and forcing interfaces at their stated standing.
