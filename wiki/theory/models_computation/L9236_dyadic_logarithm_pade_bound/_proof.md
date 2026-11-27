---
name: theory/models_computation/L9236_dyadic_logarithm_pade_bound/_proof
title: "Proof of the logarithm Padé bound"
desc: "Formal remainder identity, a unique minimal 2-adic term and a real height comparison."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Proof of the logarithm Padé bound

## One-log Padé identity and exact valuation

Let

    Q_n(x)=sum_(k=0)^n binom(n,k)^2 (1+x)^k

and let P_n be the part of degree at most n of Q_n(x)log(1+x). The exact
remainder identity is

    Q_n(x)log(1+x)-P_n(x)
     = x^(2n+1) integral_0^1 t^n(1-t)^n/(1+xt)^(n+1) dt.       (M1)

Here is an algebraic derivation. Vandermonde's identity gives the coefficient
of x^k in Q_n as `q_k=binom(n,k)binom(2n-k,n)`. The partial fraction identity

    sum_(k=0)^n (-1)^k q_k/(m-k)
      = product_(j=n+1)^(2n)(m-j) / product_(k=0)^n(m-k)

follows by matching the residues at each simple pole m=k; both sides vanish
at infinity. For integer m>n, multiplying this by `(-1)^(m+1)` gives the
coefficient of x^m in Q_n(x)log(1+x). It vanishes for n<m<=2n. At
m=2n+1+j it equals

    c_j=(-1)^j (n+j)!^2/[j! (2n+j+1)!].                      (M2)

Expanding `(1+xt)^(-n-1)` and integrating each term with
`integral_0^1 t^(n+j)(1-t)^n dt=(n+j)! n!/(2n+j+1)!` gives exactly these
coefficients on the right of (M1). Thus the formal identity holds. Equality
near x=0 extends the real identity along x>0, where both sides are analytic;
the rational coefficient identity is also valid in the 2-adic disc used below.
No equality of a real and 2-adic logarithmic value is being asserted.

Take n=2^k, n>=2, and x=8. From `v2(m!)=m-s_2(m)`, for 0<=j<n,

    v2(c_j)=-1-v2(j+1).

The j=0 term of (M1) has valuation 6n+2. For 1<=j<n the increase is
`3j-v2(j+1)>0`. For j>=n, use

    c_j=(-1)^j binom(n+j,j)/[(2n+j+1)binom(2n+j,n)].

The valuation of the denominator is at most
`2 floor(log_2(2n+j+1))`; the bound on a binomial valuation follows at once from
binary carries, or from the factorial identity. Since `2n+j+1<=3j+1` and
`3j>=2 floor(log_2(3j+1))` for j>=2, all these terms have valuation at least
6n+3. The first term is therefore the unique minimum. The infinite series
converges 2-adically, and

    v2(Q_n(8)log(9)-P_n(8))=6n+2.                         (M3)

Put D_n=lcm(1,...,n). Each coefficient of P_n has denominator dividing D_n:
it is a sum of integer coefficients of Q_n divided by integers at most n.
Also `v2(D_n)=k`. Multiplication by D_n gives the stated exact valuation.

## An elementary height bound and what it does prove

The elementary inequality

    D_n<=4^(n-1)

follows by induction. `D_n` divides
`D_ceil(n/2) * binom(n,floor(n/2))`: any prime-power exponent not already
present in the first factor has its largest prime power in `(ceil(n/2),n]`,
which contributes a carry to the binomial coefficient. For even n=2m use
`binom(2m,m)<=4^m`; for odd n=2m+1 use
`binom(2m+1,m)<=4^m`, since its two equal central terms sum to at most 2^(2m+1).
Together with the inductive bound these give precisely 4^(n-1).

Moreover

    Q_n(8)=sum binom(n,k)^2 9^k
           <=(sum binom(n,k)3^k)^2=16^n.

For real x=8, (M1) is positive. The elementary inequality
`16t(1-t)<=1+8t` on [0,1] gives a remainder at most `8*4^n`.
Since `Q_n(8)>=9^n`, this is smaller than `log(9)Q_n(8)` for n>=2;
thus `0<P_n(8)<log(9)Q_n(8)`. Suppose the 2-adic log(9) were a rational a/b,
with a,b ordinary integers and b>0. The nonzero integer

    I_n=a D_n Q_n(8)-b D_n P_n(8)

has real magnitude at most a fixed constant times 64^n. But (M3) gives

    v2(I_n)=v2(b)+6n+log_2(n)+2,

so its magnitude is at least `4n*64^n`. This is a contradiction for sufficiently
large powers of two n. Thus log(9), and hence lambda and L, are irrational.

This elementary argument does NOT prove their transcendence. In particular it
does not exclude eta=c/d when d>1: that supposition makes lambda algebraic,
not necessarily rational. It does exclude an ordinary integer eta. It does not
bound how close eta can be to large ordinary integers.

For the special rational approximation `-8/3^(h+3)`, the nonzero integer one
instead forms contains `3^(h+3)D_nP_n(8)`. Its real height grows by that factor.
The precision in (M3) does not overcome it at the target h+2. This is the
precise remaining failure of this one-log repair.
