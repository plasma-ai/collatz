---
name: theory/g1_tower/L3970_complete_source_function_zero/_proof
desc: "A coefficient-valuation-spread bound for nonlinear formal functions in the complete binary-defect source."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3970_complete_source_function_zero/_proof

***

[[theory/g1_tower/L3970_complete_source_function_zero/_index|Claim and exact scope]].

For a binary sequence epsilon_i, put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5,
    E_n=sum_(0<=i<=n) epsilon_i,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    C=16r^7, h_k=sum_(j<k)f_j,
    Phi(Z)=sum_(n>=0) f_n Z^n, T(Z)=Phi(Z)-f_0.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these exact coefficients and their valuations]]
with the complete blocks `1^(7+5i+epsilon_i)0(11010)^(5+i)`.
After the complete prefix `1110`, the original two-adic source is
`xi=-(35+C Phi(1))/27`; the prefix coordinate is `(27xi+19)/16`.
The value `Phi(1)` in this source identity is a two-adic sum. Its real sum
must not be substituted for it.

## Valuation proof

Put

    Phi(Z)=sum_(n>=0) f_n Z^n, T(Z)=Phi(Z)-f_0,
    a_n=v2(f_n)=5n^2+33n+E_n, E_n=sum_(j<=n) epsilon_j.

Here epsilon_j is any binary defect in the complete calibrated word, not
only TM. For n>=1,

    a_(n+1)-2a_n+a_(n-1)=10+epsilon_(n+1)-epsilon_n >= 9.   (10)

Thus for any e,k>=1, the coefficient of Z^(e k) in T(Z)^e has valuation

    v2([Z^(e k)]T^e)=e a_k.                               (11)

To prove (11), among ordered e-tuples of positive indices with sum e k,
strict convexity makes the tuple (k,...,k) the unique minimum of the sum of
the a-indices. Its coefficient is one. Every other product has strictly
larger valuation, so cannot cancel it. More generally the minimum at an
arbitrary total index is attained by the balanced indices. The lower bound at total index n is 5n^2/e+33n; equality of the quadratic
scale is exact along multiples n=e k by (11). Thus polynomial degree
consumes part of the contraction. No upper bound at every other index
is needed here.

Let P(Z,Y) be a nonzero rational polynomial of Y-degree e>=1 and Z-degree
at most m. Let W be the difference between the greatest and least
2-valuations of its nonzero coefficients. Set

    k=4(m+e+W+10), j*=deg_Z([Y^e]P), N=e k+j*.

Then the coefficient of Z^N in P(Z,T(Z)) is nonzero. In particular,

    ord_(Z=0) P(Z,T(Z)) <= 4e(m+e+W+10)+m.                 (12)

Proof. The term from the highest Y-power and highest Z-power in that
coefficient is p_(e,j*)[Z^(e k)]T^e, whose valuation is
v2(p_(e,j*))+e a_k by (11). A different term of Y-degree e has Z-index
j<j*, so its total T-index is e k+delta with delta>0. Convexity raises
its valuation by at least delta(10k+38), more than W.

For 1<=i<e, the total T-index is at least e k-m. Since E_n>=0, every
coefficient of T^i at index l has valuation at least 5l^2/i+33l.
Meanwhile e a_k<=5e k^2+34e k+e. For e>=2 the difference is therefore at
least

    5(e k-m)^2/(e-1)+33(e k-m)-(5e k^2+34e k+e)
      >= (5e/(2(e-1))) k^2-e k-33m-e > W.

The first inequality uses k>=4m; the last follows from k>=4e,
k>=4W and k>=40. Y-degree zero contributes nothing because N>m. Thus
the displayed term is the unique valuation minimum. When e=1 there is
no intermediate positive Y-degree to consider. This proves (12). The
case e=0 is the ordinary bound ord P<=m.

It follows that T, and hence Phi, is transcendental as a *formal
function* over Q(Z). No specialization theorem has been used. Translating
between Phi and T is rational and does not change this conclusion, but
the coefficient valuation spread in (12) must be measured after that
translation.

## Integrality and controls

The proof uses formal series and rational coefficients, not an integer
orbit. Its specialization is therefore a separate obligation. Complete
constant-depth blocks on the actual `3x-1` and `5x+1` cycles have linear
valuation growth and fail the strict quadratic curvature used here.
[[theory/g1_tower/L3971_positive_integer_specialization_countermodel/_index|L3971 shows directly that even strict quadratic curvature does not by itself exclude an integer special value]].
