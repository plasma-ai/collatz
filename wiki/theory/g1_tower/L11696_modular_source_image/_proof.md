---
name: theory/g1_tower/L11696_modular_source_image/_proof
desc: |
  A finite lattice quotient gives the weighted bound and pays both original residuals.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11696_modular_source_image/_proof

***

## Exact module

Fix d=16, alpha=log2(3), q=2/3, z=2^(d+2)/3^(d+1), and

    B_i=sum_(j=0)^i floor(sqrt j),
    c_i=i(i-1)/2+B_i, f_i=q^c_i, F(X)=sum_i f_i X^i.

The native unit-gap depths are d_i=d+i+floor(sqrt i). For its complete
prefix of L rows,

    3^d C_L/3^P_L=F_L(z),   F_L(X)=sum_(i<L)f_i X^i,
    K_L=c_L+(d+2)L.

Let m=3r,n=2r,L=m+n+1 and

    E=m(m+1)/2+mn+(d+2)L,
    h_j=j(m+n-j),
    q_j=2^(mj) a_j/3^h_j,  a_j in Z,
    Q(X)=sum_(j=0)^n q_j X^j,
    P(X)=[Q(X)F(X)]_(degree<=m).

For k>m require

    v2([X^k]QF)+(d+2)k >= E.                             (M1)

The convention v2(0)=infinity is used only in this inequality.
These are requirements on individual coefficients, not just on an
evaluated source congruence.

## Index bound

For a fixed k the jth coefficient of the linear form [X^k]QF has binary
order

    mj+c_(k-j),

since all its denominators are odd. Divide the whole row by its least
binary power and clear the remaining odd denominator. If the remaining
required precision is b>0, impose one integer linear congruence modulo
2^b. Its index is at most 2^b, even when previous congruences are present:
the quotient embeds into the cyclic group Z/(2^b).

For k=m+s, 1<=s<=n, minimizing the affine quadratic gives

    min_(0<=j<=n) [mj+(k-j)(k-j-1)/2]
       =m(m-1)/2+ms.

The minimum is at j=s-1 and j=s. As B_i>=0, the actual minimum is no
smaller. Thus the required residual order obeys

    b_s <= (m+d+2)(n+1-s).                               (M2)

For k=L=m+n+1 the affine minimum is attained at j=n and the required
residual order is zero. For larger k the minimum grows and the required
order decreases, so those coefficients need no constraint. Consequently
(M1) defines a full-rank finite-index lattice Lambda in Z^(n+1), with

    log2 det Lambda <= I=(m+d+2)n(n+1)/2.                 (M3)

For example a sufficiently large common power of two times Z^(n+1)
satisfies every congruence, proving full rank. No rank assumption on an
exact Toeplitz cancellation system has entered this construction.

## Weighted box construction

Put

    w_j=2^(mj) z^j/3^h_j,
    W(a)=sum_j w_j |a_j|=sum_j |q_j|z^j.

Let D=det Lambda, p=n+1 and R=2(D product_j w_j)^(1/p).
The box of integer points with 0<=a_j<=floor(R/w_j) contains more than
product_j(R/w_j)=2^p D points. Two have the same class in
Z^p/Lambda. Their nonzero difference lies in Lambda and satisfies

    max_j w_j |a_j| <= 2 (D product_j w_j)^(1/(n+1)).

Hence

    log2 W <= 1+log2(n+1)+C(m,n,d),                       (M4)
    C(m,n,d)=n(m+d+2)-alpha*n(3m+n+3d+2)/6.

This follows directly from (M3), sum j=n(n+1)/2 and
sum j^2=n(n+1)(2n+1)/6. In particular,

    C(3r,2r,d)=(6-11alpha/3)r^2+O_d(r).

The result is a nonzero coefficient vector. It does not promise a unit
head, a specified coset, a nonzero source-image pair, or a nonzero value.

## Every original-source denominator and residual

Set

    H0=[m(m-1)+n(n+1)]/2+(d+1)m,
    h=H0+B_m.

A P contribution at indices 0<=j<=min(k,n), k<=m, has ternary denominator
exponent at most

    j(m+n-j)+(k-j)(k-j-1)/2+(d+1)k+B_(k-j).

For fixed j the affine part increases with k, and at k=m its maximum
in j is attained at n. This gives H0; B_(k-j)<=B_m gives h. The largest
Q denominator after multiplication by 3^d is at most
mn+(d+1)n-d, which is <=H0 when m>=n and d>=0. Thus

    A_tilde=3^(h+d)Q(z), B_tilde=3^h P(z)

are integers. Every odd denominator is explicitly paid by 3^h.

Since f_i<=1 and 0<z<1/4,

    |Q(z)|<=W,
    |P(z)|<=W/(1-z)<4W/3.

Because 3^d>=4/3,

    max(|A_tilde|,|B_tilde|) <= 3^(h+d)W.                 (M5)

At any ordinary source realizing the complete prefix, including its
endpoint, the exact identity is

    A_tilde*u0+B_tilde
      =3^h Q(z)3^(d-P_L)2^K_L u_L
          -3^h[Q(z)F_L(z)-P(z)].                        (M6)

The native endpoint has binary order at least K_L, since every q_j and
z is 2-integral. Also

    K_L-E=n(n+1)/2+B_L >=0.

The carry residual has order at least E by (M1). Terms from F-F_L have
individual evaluated orders at least E as well: their f-index is at
least L and all extra q_j z^j factors are 2-integral. Therefore using
F_L instead of the formal infinite series preserves the bound. No
endpoint or residual is omitted.

If the pair (A_tilde,B_tilde) is nonzero, let g be its entire positive
content. The primitive pair (A,B) has certified precision at least
E-v2(g). Its ordinary height is H=max(|A_tilde|,|B_tilde|)/g, so

    [E-v2(g)]-log2 H
      >= E-alpha(h+d)-log2 W + log2(g)-v2(g)
      >= E-alpha(h+d)-log2 W.                            (M7)

All outside common factors are refunded only through this exact
primitive division. They are never omitted from the original height.

Combining (M4), (M7) gives the explicit potential gain

    E-alpha(h+d)-1-log2(n+1)-C(m,n,d).

Its quadratic coefficient at m=3r,n=2r is

    (27-17alpha)/6 > 0,

because 2^27=134217728 > 129140163=3^17. Also
B_m<= (m+1)sqrt(m)=O(m^(3/2)). Thus the explicit potential gain tends
to infinity:

    potential gain >= [(27-17alpha)/6]r^2
                      -O_d(r^(3/2)+r+log r).            (M8)

This is a rigorous formal height result, including the complete native
pullback and any primitive binary refund. It is not an assertion that
the particular Minkowski vector has nonzero evaluated value.


## Removing the zero-image obstruction

The map from coefficients to (3^d Q(z),P(z)) has rank two: the first
two columns have different partial source sums, because their last
positive summand differs. Its rational kernel consequently has dimension
n-1, and a short lattice vector can lie there. A first-minimum estimate
alone does not rule that out.

The [deflation argument](deflation.md) removes every common factor
1-X/z without reducing the potential gain. It yields the nonzero pair
in the claim and its certified precision e_r. This closes precisely the
zero-pair issue. A nonzero pair can still be proportional to (1,-u_0),
so no integer-source exclusion follows without another nonvanishing input.

The [[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|specified ternary coset]] gives a separate construction
with an integer nonroot guard. Its height cannot be inferred from M4:
the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|exact unguarded examples]] lie within M4
and fail that guard. Neither construction is an arbitrary-H1 supplier.
