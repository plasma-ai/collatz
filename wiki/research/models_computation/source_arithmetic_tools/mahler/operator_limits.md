---
name: research/models_computation/source_arithmetic_tools/mahler/operator_limits
title: "Full prices and exact limits of operator repairs"
desc: "Source-preserving shifts, an exact operator-image bound, dyadic truncation prices and cancelling minor groups delimit specific repairs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Full prices and exact limits of operator repairs

***

Use the notation of
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete quadratic source]].
These results delimit particular operations, not all nonlinear relations.

## The natural shift preserves the source-pair line

Set (T lambda)_0=0 and (T lambda)_(j+1)=q^j lambda_j. Then

```text
A_t T lambda=q^t A_(t+1)lambda,
W_(j+1)q^j=q^(-J)W_j,
(U,V)(T lambda)=q^(-J)(U,V)(lambda) when A_0 lambda=0.
```

The extra term in V is q^(binom(J,2)-J) A_0 lambda. Thus
T maps Gamma(n,d,J) to Gamma(n-1,d+1,J), and every available
iterate through row loss n preserves the value-zero hyperplane.
Clearing and primitive-normalizing cannot change this. The identity
holds for arbitrary h, including the positive-integer profile control.

The actual h recurrence in the
[[research/models_computation/source_arithmetic_tools/mahler/contact|contact problem]]
has coefficients indexed by J+t+j. Freezing them at t=0 gives

```text
(B lambda)_j     += z0*z1*r^(epsilon_(J+j+1)+epsilon_(J+j+2))*lambda_j,
(B lambda)_(j+1) -= (z0+z1)*r^epsilon_(J+j+2)*lambda_j,
(B lambda)_(j+2) += lambda_j.
```

The base row cancels, but the later rows need not. At the exact
Thue instances (n,d,J)=(6,10,14) and (8,14,19), imposing both
A lambda=0 and A_out B lambda=0 leaves only zero. These two
failures do not exclude wider stacked kernels.

## Complete finite narrow-operator classes

Allow all rational c_(s,j) in (B lambda)_(j+s)+=c_(s,j)lambda_j,
0<=s<=w, and require A(n-ell,d+w,J)B Gamma(n,d,J)=0.
The independent shifts T^a, 0<=a<=min(w,ell), solve this linear
system. For n=8,10, d=ceil(5n/3), J=floor(12n/5), on the
Thue, zero and specified seeded tapes, all w<=2, 0<=ell<=w
have only those shifts. Width-three dimensions are:

| n | ell=0 | ell=1 | ell=2 |
| --- | --- | --- | --- |
| 8 | 4 | 11 | 18 |
| 10 | 1 | 2 | 8 |

All 48 modular ranks at 2147483647 reach the upper bound from
the row count and known shifts, certifying the rational rank. This
is a finite classification, not an asymptotic operator theorem.

For the retained nonzero joint-zero input v at (n,d,J)=(8,14,19),
w=3, ell=0, put I_v={Bv:B in this whole rational operator
space} intersect Z^18. The
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|evidence]]
recomputes the operator space, checks its image span and checks
saturation of a supplied integer basis. I_v has rank 4 inside the
rank-10 output kernel. Every x in I_v with nonzero coefficient
pair has ||Wx||_infinity>2^18133.

For the exact certificate, round W_j upward to powers of two
less than 2W_j. The first retained basis vector has U=V=0;
all subsequent exact Gram--Schmidt squared lengths exceed
4*18*2^(2*18133). An integral combination outside the first
line has a last nonzero integer coefficient, so its corresponding
orthogonal component has at least that length. The rounded
Euclidean norm is at most 2sqrt(18) times the actual weighted
sup norm, proving the bound for every such combination.

Saturation includes all rational application-denominator refunds.
The bound fixes v and the operator class, and does not exclude
special refunds in the final primitive two-coordinate pair.
The dense joint-zero-domain operation of
[[theory/models_computation/L11183_common_root_height_contraction/_index|L11183]]
is outside this class and has its own proved common-content refund.

## Dyadic compression and the complete truncation bill

For X=Z sigma_Q, sigma_Q g(Z)=g(QZ), induction gives

```text
X^m g(Z)=Q^binom(m,2)Z^m g(Q^m Z),
D_(2^ell)(Q,Z)=product_(j<ell)(1-X^(2^j))1.
```

Expansion gives the Thue signs. With N=2^ell,
Theta_N(Q,z)=sum_(k<N)Q^binom(k,2)z^k and
F_m(q,z)=sum_(k<m)q^binom(k,2)r^E_k z^k on the Thue tape,
even and odd separation gives

```text
F_(2N)(q,z)=((1+r)/2)Theta_N(q^4,rqz^2)
          +((1-r)/2)D_N(q^4,rqz^2)
          +rz Theta_N(q^4,rq^3z^2).
```

This is not scalar multiplication: at N=4 the operator gives
1-Z-QZ^2+Q^3Z^3, whereas (1-Z)(1-QZ^2) has coefficient Q
at Z^3. The discrepancy Q^3-Q is nonzero here.

The direct complete truncation H_m has raw pair (27,35+cH_m)
and exact odd denominator 3^D_m, where

```text
D_m=8binom(m-1,2)+30(m-1)+E_(m-1)+22.
```

The last deposit uniquely has the lowest 3-valuation. Clearing
gives a=27*3^D_m and b prime to 3, so the entire gcd is 1.
The first omitted deposit gives
v2(a xi+b)=11+10binom(m,2)+38m+E_m. Bounded positive
real heads give height D_m log_2(3)+O(1). The margin's leading
coefficient is 5-4log_2(3)<0. Exact integer margins for
m=4,8,16,32,64,128 are 1,-46,-270,-1232,-5215,-21411.
Operator compression alone does not pay these evaluated truncations.

## Raw minor nondegeneracy fails

For a permutation sigma and a choice of positive exponential
components, a square n-minor expands into terms

```text
sign(sigma)*7^u*(-51)^(n-u)/5^n
 *2^(10T+38K+E+5D+28u)
 *3^(-8T-27K-E-3D-15u),
```

where T=sum t*sigma(t), K=sum(J+t+sigma(t)),
E=sum E_(J+t+sigma(t)), u counts positive choices and D
sums their J+t+sigma(t). Grouping equal powers of 2 and 3
retains their full coefficients and any additional prime factors.
At J=floor(12n/5) on the Thue tape:

| n | Raw terms | Nonzero groups | Zero groups |
| --- | --- | --- | --- |
| 3 | 48 | 32 | 0 |
| 4 | 384 | 174 | 0 |
| 5 | 3840 | 958 | 30 |
| 6 | 46080 | 4543 | 319 |

The evidence compares the grouped sum with the rational determinant.
Thus the raw expansion has proper zero subsums. Removing those
groups does not prove nondegeneracy of the remainder; growing
term count, coefficient height, determinantal content and arbitrary
dual integers remain unpaid. Counting exceptional subspaces alone
does not bound the height of a useful source direction.

The [[theory/models_computation/L11185_weighted_odd_dual_distance/_index|full weighted dual criterion]]
retains the missing metric. Common-root contraction removes joint
zero pairs. The remaining
[[research/models_computation/source_arithmetic_tools/mahler/contact|source-value contact supplier]]
must use the actual numerator at the affordable height. These
failures do not prove that such a supplier is impossible.
