---
name: theory/g1_tower/L12586_quadratic_source_plateau/_proof
title: "The full quadratic source plateau and literal valuation floor \u2014 proof"
desc: |
  Root-centred integral contact, the sharpened original-value floor and the ordinary depth clock.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# The full quadratic source plateau and literal valuation floor — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

Use v2(0)=infinity. Let S=F+C=(2-3z)G. [[theory/g1_tower/L12585_positive_source_kernel/_index|The positive integral source quotient]] supplies the integral G. The ordinary source identity gives

    g_j=2^(E_j)(x_j+1)/2,
    rho^j g_j=(C+F_<=j(rho))/2.

Here x_j is the odd input at ordinal j and E_j is the preceding total even
count, including the complete even block at j. The literal identity is
`1+sum_(a<=j)c_a=2^E_j`.

For arbitrary native A set

    Q1=P1-2C P2,  R=P0-C P1+C^2 P2,
    h=G Q1+(2-3z)G^2 P2.

This change of coordinates is integral and unimodular. Contact is exactly

    R=-[(2-3z)h]_<m,
    2h_k=3h_(k-1),  m<=k<=N-1.

Consequently `h_(m-1)=2^(m-2)t`, t is integral, and telescoping at rho gives

    I_A=3^(m-1)A(rho,-C)=-2^N t.

For hhat_k=rho^k h_k, the window is constant and

    ||R||_w=2 sum_(k=0)^(m-1)|hhat_k-hhat_(k-1)|, hhat_(-1)=0.

The original price and `||Q1||_w+||P2||_w+TV(hhat)` are equivalent up to
constants depending only on this fixed C. This is the WHOLE integer lattice,
with variable t, not a primitive-value or prescribed-image fiber.

For n>=m a nonzero c_n has valuation E_(n-1). In a convolution summand
c_i c_(n-i), one index is at least ceil(n/2). Define

    epsilon_2(m)=min{v2(c_n),v2([F^2]_n): n>=m, nonzero}.

Then epsilon_2(m)>=E_(ceil(m/2)-1). Every coefficient of the contact tail of
A uses c_n or [F^2]_n with n>=m. Evaluation at rho proves

    2^(N+epsilon_2(m)) divides I_A,
    selected A => log2||A||_w >= gamma(m-1)+epsilon_2(m)-2log2 C.   (R2)

The shared exact evidence checks COMPLETE HNF bases without LLL. It certifies the
infinite minimum in epsilon_2 rather than merely sampling it: after finding
a candidate e from m<=n<T, it checks `E_(ceil(T/2)-1)>=e`. Monotonicity then
excludes a smaller valuation beyond T. It checks the exact plateau, integral
t, source value and total variation. All eleven cases passed: C28 at
m5,14,26,56, C4099 at m4, C704 and C837800 at m20,50, and a captured cycle
at m4,12. In particular C28/m56 has epsilon_2=20, safe E_half=10 and image
valuation excess 31; C4099/m4 has 4,2,6 respectively. All actual C are fixed.

Depth satisfies d_j=v2(x_j+1), hence v2(g_j)=E_j+d_j-1. Positivity and
ordinary integrality of the SAME x_j give

    kappa_j=d_j+E_j-beta j <=log2(C+F_<=j(rho)).                    (LC)

This is necessary for an ordinary realization and far from sufficient.

For completeness, write Y=X+C. The coefficient change A=R+Q1Y+P2Y^2
is integral and unimodular, and A(z,F)=R+(2-3z)h. Vanishing in degrees
m through N-1 gives the stated recurrence. Its successive denominators
force 2^(m-2)|h_(m-1). Evaluation of the truncated difference at rho
telescopes to R(rho)=-2h_(m-1)rho^(m-1), proving I=-2^N t.
The inverse change P1=Q1+2CP2, P0=R+CQ1+C^2P2 also proves equivalence of
the full original norm and ||Q1||_w+||P2||_w+TV(hhat), with constants
depending only on the unchanged C.

For the floor, every contact-tail coefficient of A at k>=N uses c_(k-a)
or [F^2]_(k-a) with a<=m-2, hence k-a>=m. Each term of its 2-adic
value has valuation at least N+epsilon_2(m). Multiplication by the odd
integer 3^(m-1) does not lower this valuation. On the real side
|I|<=3^(m-1)C^2||A||_w since C>=1. These two inequalities give the floor.
For the clock, 2^d_j<=x_j+1 is an inequality of ordinary positive integers;
multiplying by 2^E_j rho^j proves LC. Formal word integrality is insufficient.
