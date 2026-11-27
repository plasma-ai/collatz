---
name: theory/g1_tower/L3432_affine_depth_bank_irrationality/_proof
desc: |
  Explicit polynomial cancellation gives a quadratic divisibility gain over rational height.
tags: []
sources: []
created: 2026-10-26T13:45:00Z
updated: 2026-10-26T13:45:00Z
---

# theory/g1_tower/L3432_affine_depth_bank_irrationality/_proof

***

First take d_j=Aj+D and g_j=G, with A,D,G positive integers. Then

    S_(j+1)=Aj(j+1)/2+D(j+1),
    T_j=Aj(j+1)/2+(D+G)j.

Put

    q=(2/3)^A,       z=2^(A+D+G)/3^(A+D),
    f_q(x)=sum_(k>=0) q^(k(k-1)/2) x^k.

At z the series converges both over the reals and over Q_2: its real
terms decay quadratically in the exponent, and its dyadic valuations
tend quadratically to infinity. The bank is

    rho=-eta (2^G-1) f_q(z)/3^D.                              (1)

We prove that the dyadic value f_q(z) is irrational.

## Finite polynomial cancellation

For 0<=j<=n define the integer polynomial

    G_(n,j)(q)=sum_(0<=h_1<...<h_j<n)
                     q^(h_1+...+h_j-j(j-1)/2).

The empty sum gives G_(n,0)=1. Its exponents lie between zero and
j(n-j), its coefficients are nonnegative, and for 0<q<1 its value is
at most binom(n,j). Expanding a finite product gives

    product_(h=m..m+n-1)(1-q^h t)
     =sum_(j=0..n)(-1)^j q^(mj+j(j-1)/2)G_(n,j)(q)t^j.       (2)

Take m=2n and set

    Q_n(x)=sum_(j=0..n)(-1)^j q^((m-1)j)G_(n,j)(q)x^j.

Let P_n(x) be the part of Q_n(x)f_q(x) in degrees less than m.
For every k>=n, (2) gives the exact product coefficient

    [x^k](Q_n f_q)
     =q^(k(k-1)/2) product_(h=m..m+n-1)(1-q^(h-k)).            (3)

Indeed, dividing its jth contribution by q^(k(k-1)/2) leaves
(-1)^j G_(n,j) q^((m-1)j-kj+j(j+1)/2), which is precisely the
jth term of (2) at t=q^(-k). The coefficients for m<=k<m+n
vanish. The remainder R_n=Q_n(z)f_q(z)-P_n(z) begins at k=3n.

## Exact dyadic error

For k>=3n and m<=h<m+n, h-k<0. Thus
v2(1-q^(h-k))=A(h-k), and the valuation of the kth evaluated
term in (3) is

    e(k)=A[k(k-1)/2-nk+nm+n(n-1)/2]+k(A+D+G).                (4)

Its successive difference is A(k-n)+(A+D+G)>0. The first term
is the unique least-valuation term of the convergent remainder, so

    v2(R_n)=e(3n)=4An^2+(A+3D+3G)n=:E_n.                    (5)

In particular R_n is nonzero for every n.

## Denominator and ordinary size

The jth coefficient of Q_n is an integer polynomial in q of degree
at most j(3n-1-j), hence at most n(2n-1). In a coefficient of
P_n at position k<2n, the contribution indexed by j<=min(k,n) has
q-degree at most

    j(3n-1-j)+(k-j)(k-j-1)/2.                               (6)

For fixed k this increases with j through the allowed range: its
difference from j to j+1 is 3n-k-1-j>0. For k<n its maximum is
k(3n-1-k). For n<=k<=2n-1 the maximum is
n(2n-1)+(k-n)(k-n-1)/2. The largest value over both ranges is

    Dq_n=(5n^2-5n+2)/2.

This also bounds the q-degrees of Q_n, and both evaluations have
z-degree at most 2n-1. Since q and z have denominators 3^A and
3^(A+D), the odd integer 3^J_n clears both evaluations, where

    J_n=A Dq_n+(A+D)(2n-1)
       =A n(5n-1)/2+(2n-1)D.                               (7)

For their ordinary absolute values, the coefficient estimate after
(2) gives

    |Q_n(z)| <= (1+q^(2n-1)z)^n <= (1+z)^n,
    |P_n(z)| <= f_q(z)_real (1+z)^n.                        (8)

For the second inequality, dominate the truncated product by the
convolution of absolute values and then by the full positive real
series. The finite positive constant f_q(z)_real is used only as an
ordinary bound, not identified with a rational dyadic value.

## Rationality contradiction

Suppose the dyadic f_q(z) were one fixed rational a/b, with a,b
integers and b>0. Formula (7) makes

    N_n=3^J_n(a Q_n(z)-b P_n(z))

an integer. By (5) it is nonzero and v2(N_n)=E_n+v2(b). But (8)
gives

    |N_n| <= (|a|+b f_q(z)_real) 3^J_n (1+z)^n.              (9)

The exponent excess has a positive quadratic coefficient:

    E_n-J_n log2 3-n log2(1+z)
      =A(4-(5/2)log2 3)n^2+O_(A,D,G)(n),
    4-(5/2)log2 3 > 0.                                    (10)

The last inequality is exactly 2^8>3^5. Therefore (9) is eventually
smaller than 2^(E_n+v2(b)), the least nonzero integer absolute value
with that valuation. This contradiction proves irrationality of
f_q(z) and, by (1), of rho.

## Finite prefixes and controls

For any finite prefix put E_0=0 and

    E_(j+1)=3^d_j E_j+eta(2^g_j-1)2^T_j.

Splitting the defining series at s shows that the bank rho_s of the
normalized tail is

    rho_s=(3^S_s rho+E_s)/2^T_s.

The tail is irrational by the preceding proof. A rational original
rho would give a rational rho_s, a contradiction. This affine identity
preserves the use of one original bank.

When A=0 the series instead gives
rho=eta(2^G-1)/(2^(D+G)-3^D). It equals one for the 3x+1 cycle with
D=1,G=1,eta=1 and for the 3x-1 cycle with D=2,G=1,eta=-1.
The slope and positive quadratic gain are essential. Replacing the
multiplier by 5 changes (10) to A(4-(5/2)log2 5)<0. These approximants
then give no integer contradiction; no prohibition on other
approximants is asserted.
