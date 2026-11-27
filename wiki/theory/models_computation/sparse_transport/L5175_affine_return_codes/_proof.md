---
name: theory/models_computation/sparse_transport/L5175_affine_return_codes/_proof
title: "Irrational affine return seeds and finite source bounds"
desc: "Unequal q-binomial Pad\u00e9 degrees exclude affine growing centers and bound the length and clock of a finite affine phase on its own positive integer."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# Irrational affine return seeds and finite source bounds

This is the author proof of [[theory/models_computation/sparse_transport/L5175_affine_return_codes/_index|L5175]]. [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the finite and infinite seed formulas]]. [[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies the original entry and rank used in the final specialization]].

**Theorem AP.** Let integers b>=19 and d>=1 be fixed, and let
`k_i=b+d(i-1)`. The L5172 seed is irrational in Q_2. Finite prefixes of this
code on an ordinary integer have the source-height bound below.

Put

    q=(2/3)^d,        u=2^11(2/3)^b,
    T_q(X)=sum_(ell>=0)q^(ell(ell-1)/2) X^ell.

Then `K_n=bn+d n(n-1)/2`, so

    Z_0=-(C/2^11)(T_q(u)-1).                             (AP1)

The direct index-analytic/Strassmann proposal does not supply a proof:
`2^P(n)` for a growing exponent polynomial is not continuous as a function of
n in Z_2 (n=2^j tends to zero 2-adically while these values tend to zero,
not their value at n=0). The following finite q-binomial construction avoids
that interpolation entirely.

### 1 Exact forms and denominator degree

For integers m>=n>=1 define

    Q_(m,n)(X)=sum_(k=0)^n (-1)^k [n;k]_q q^(km) X^k,
    P_(m,n)(X)=the degree-m truncation of Q_(m,n)(X) T_q(X).

The Gaussian binomial is an integer polynomial of degree k(n-k).
For ell>=n the q-binomial product identity gives

    [X^ell](Q T_q)=q^binom(ell,2)(q^(m+1-ell);q)_n.       (AP2)

This vanishes for ell=m+1,...,m+n. At ell=m+n+1 it equals

    (-1)^n q^[m(m+2n+1)/2] product_(i=1)^n(1-q^i).        (AP3)

It is nonzero. A term contributing to a P coefficient at t<=m has largest
q-degree

    k(m+n-k)+binom(t-k,2),       0<=k<=min(n,t).

For fixed t this increases up to the allowed last k, because m>=n and t<=m.
Its maximum over t is

    D=mn+binom(m-n,2)=(m^2+n^2-m+n)/2.                  (AP4)

The Q coefficients have degree at most mn<=D. Hence

    Lambda=3^(dD+bm)

clears every coefficient of Q(uX) and P(uX) to an integer. It is odd.

### 2 Exact valuation and real bounds

The factors `(1-q^i)` are binary units. For ell>=m+n+1, replacing the
negative powers in (AP2) by positive ones shows that the valuations of its
terms at X=u increase by

    d(ell-n)+b+11 > 0

from ell to ell+1. Therefore

    v2(Q(u)T_q(u)-P(u))
      = V=d m(m+2n+1)/2+(b+11)(m+n+1).                  (AP5)

Also Q(u) is an odd 2-adic unit. This proves evaluated nonvanishing, not just
nonvanishing of a formal series.

For the real coefficient norms, q<=2/3 and u<15/16; the latter
follows from `2^34<15*3^19`. The elementary product
bound gives

    (q;q)_infinity >= (1/3)^3 (1-3(2/3)^4)
                      =11/729 >1/128.

The Gaussian product ratio then bounds `[n;k]_q<128`. Consequently

    ||Q(uX)||_1 <2048,       ||P(uX)||_1 <32768.          (AP6)

These constants hold for all b>=19,d>=1,m>=n. They refer only to finite
polynomials, so they impose no equality between real and 2-adic values.

### 3 The margin that the diagonal construction missed

Set `m=3r,n=2r`. Then

    D=(13r^2-r)/2,
    V=d(21r^2+3r)/2+(b+11)(5r+1).

Use `log2(3)<8/5`, certified by `3^5<2^8`. Exact subtraction gives

    V-(8/5)(dD+3br)
      = Delta_r
      = (d/10)r^2+(23d/10)r+(b/5+55)r+b+11.             (AP7)

This tends to infinity. If T_q(u)=A/B were rational, the nonzero integer
`Lambda(AQ(u)-BP(u))` would have valuation at least V and absolute value
at most `Lambda(2048|A|+32768|B|)`, contradicting (AP7) for large r.
Thus (AP1) is irrational.

The diagonal choice m=n gives a leading valuation/denominator-degree ratio
3/2, below log2(3). The ratio for m/n=3/2 is 21/13, above 8/5. The larger
family of Padé degrees is the substantive repair. The argument uses the displayed finite q-binomial identity and elementary
height bounds. No external value theorem is a premise.

### 4 A finite bound for the unchanged source

Suppose one positive integer Z_0 executes the first L affine-code macros.
Let `alpha=1-2^11 Z_0/C`. The finite seed identity gives

    v2(alpha-T_q(u)) >= M_L+11.                         (AP8)

The omitted formal tail begins at exponent M_(L+1), higher still. For
`L=5r+1`,

    M_L+11-V = d(2r^2+r)+11 >0.

Thus the nonzero integer

    J_r=Lambda[(C-2^11 Z_0)Q(u)-C P(u)]

has exact valuation V. By (AP6),

    |J_r| < 2^30 (Z_0+1) Lambda.

The elementary constants are ample:
`34816*C<2^30` and `2048*2^11=2^22`. Therefore every such prefix satisfies

    log2(Z_0+1) > Delta_r-30.                           (AP9)

This holds for the same Z_0, not a newly selected CRT representative. In
particular its affine-code phase cannot be infinite. For a general prefix
length L>=6, apply (AP9) with `r=floor((L-1)/5)`. It gives, for example,

    L < 5 sqrt(10[log2(Z_0+1)+30]/d)+6.

It also bounds the actual macro clock. Since L<=5(r+1)<=10r,

    M_L <= 50dr^2+10(b+11)r <=500 Delta_r
         <500[log2(Z_0+1)+30].                         (AP10)

For L5170's original pair, `Y_0=3^14 v-1`, `Z_0=3^14 v+7`, and
`R=2^15 v`. The exact inequality `Z_0+1<=146R<256R` yields

    log2 R > Delta_r-38,
    M_L <500(log2 R+38)       for L>=6.                (AP11)

The restriction to an affine-coded phase is essential. Its exit need not be
an original-record payment, and the height at a later entry can be larger.
No global clock bound or full occupation bound follows from (AP10)/(AP11).


## A sharper logarithm bound

The same nonzero integer form has exact valuation V for a prefix of
5r+1 macros, independently of the chosen upper bound for log2(3).
Thus for any lambda>log2(3) the same proof gives

    log2(Z_0+1)>V-lambda(dD+3br)-30.

In particular, lambda=127/80 is valid because `3^80<2^127`.
This version supplies the later-window bound.
