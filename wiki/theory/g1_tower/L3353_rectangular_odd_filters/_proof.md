---
name: theory/g1_tower/L3353_rectangular_odd_filters/_proof
desc: Complete odd division licenses real mass-one filters as infima, while exact rectangular fibres and a one-deposit source delimit the available norm saving.
tags: []
sources: []
created: 2026-10-27T10:40:00Z
updated: 2026-10-27T10:40:00Z
---

# theory/g1_tower/L3353_rectangular_odd_filters/_proof

***

Write Z_(2) for the rationals with odd denominator, and odd(g) for
the positive odd part of a nonzero integer g. Let a be an odd prime,
q0=2/a, and f an integer formal series. For n<N define

    K_(n,N)={(P,C): deg P,deg C<=n, Pf-C=O(q^N)}.

The integer kernel is saturated in its coefficient space. The numerator
is determined by P. Put

    omega_l=2^l a^(n-l), x_l=omega_l P_l,
    p(t)=sum_l x_l t^l=a^n P(q0 t),
    g_j=f_j q0^j, S_j=sum_(i=0..j) g_i,
    w=(u,v)=a^n(P(q0),C(q0)).

Then

    sum_l x_l g_(j-l)=0 (n<j<N),
    u=sum_l x_l, v=sum_l x_l S_(n-l).                 (1)

All sums in (1) retain f_0. The coefficient norms are the ordinary
one-norm and Euclidean norm of x. The complete odd-saturated image is
the set of integer images of K_(n,N) over Z_(2); it is not coefficient
content. When its rank is two, the guard is a|u and a not dividing v.
The [primitive quotient theorem](../L3348_primitive_character_quotient/_index.md)
identifies the guarded minimum with the odd-normalized lift infimum.

## Fibre and degree enlargement

If u=v=0, both P and C are divisible by 2-aq. Their quotients have
degree at most n-1. Since 2-aq is a unit as a formal series over Q,
division preserves contact order N. Conversely multiplication of a
pair in K_(n-1,N) by this factor gives a zero-image pair. Over Z_(2),
polynomial long division uses only the odd leading coefficient -a,
so the same equality holds. Both P and C must be divided.

For n+1<N the pair (P/a,C/a) lies in K_(n+1,N) over Z_(2).
Its image and its weighted coefficient vector equal the old ones.
Thus old integer odd-saturated images remain available, each real
fibre minimum can only decrease, and so can the guarded minimum.
If B is an integer basis of the kernel, I its image matrix and
E=B diag(omega_l^2) B^t, that minimum is computed using

    Q=(I^t E^(-1) I)^(-1).                            (2)

This is meaningful whenever I has rank two. Extra kernel directions
are zero-image directions, not extra affine coordinates.

## Arbitrary scalar filters with the complete odd price

Start with an integer pair with nonzero image and let h=odd(gcd(u,v)).
Fix a real polynomial b(t)=sum_(j=0..d)b_j t^j, b(1)=1, n+d<N.
Choose positive odd D tending to infinity. For j>=1 choose integers
c_j with 2^j c_j/D tending to b_j, and put

    c_0=D-sum_(j=1..d)2^j c_j,
    R_D(q)=sum_(j=0..d)a^j c_j q^j.

Then c_0 is odd and R_D(q0)=D. The pair (P R_D,C R_D) still has
contact order N and degree at most n+d. Its image at the new degree
is a^d D w, whose full odd content is exactly a^d D h. Consequently
the normalized image is unchanged, and its normalized weighted
polynomial is

    (p(t)/h)b_D(t), b_D(t)=sum_j(2^j c_j/D)t^j -> b(t).

This proves the asserted limit construction. It also applies after
an initial odd clearing denominator. Real fibre minimizers follow
by the odd reconstruction in L3348 and a diagonal choice of the two
approximations. An even denominator in b is not used as an exact
integral lift. Every strict inequality in the limiting norm has a
sufficiently close integer realization. Image precision and guard
are unchanged because the normalized image itself is unchanged.

For nonnegative b with mass one, the triangle inequality for translated
coefficient vectors proves contraction of both norms. For uniform b,
the triangle inequality instead grouping translated copies of b gives

    ||p b||_2<=||p||_1 ||b||_2=||p||_1/sqrt(d+1).

For every real mass-one b, including signed b,
||p b||_1>=|(p b)(1)|=|u|. If p has coefficients of one sign,
its one-norm is already |u|. Dimension and scalar averaging therefore
give no universal strict contraction in that norm.

## Source precision and integer ceiling

For the full odd-index source let e_m be the number of even steps
following m odd steps and before the next odd step, J_m=sum_(i<=m)e_i,
J_-1=0, and

    f_m=eta 2^J_(m-1)(2^e_m-1), eta in {1,-1}.

At an actual chart bank Y=(a-2)x+eta, the
[original-source identity](../L3350_root_pinned_quotient/_index.md)
gives Y=-f(q0) in Z_2. Since Pf-C has no term of order below N,
every remaining term P_l f_(k-l) q0^k has valuation at least

    k+J_(k-l-1)>=N+J_(N-n-1)=M.

Multiplication by a^n and division by odd content preserve this
precision. If the normalized image is guarded, uY+v is a nonzero
integer, because it is nonzero modulo a. By (1),

    2^M<=|uY+v|<=||x||_1 (|Y|+sum_(j<=n)|g_j|).

At positive three-map sources this gives

    mu_(n,N)>=2^M/((Y+S_n)sqrt(n+1)).                 (3)

Increasing degree by one replaces the elementary bound M by
M-e_(N-n-1). The scalar construction above nevertheless retains the
old image's already proved M. Its new coefficient estimate must pay
the source sum at its final degree. Neither this lower bound nor the
image lattice index is automatically the exact value ideal.

## One-deposit calibration

Let f=q^m modulo q^N, 1<=m<=n<N<=n+m. Contact kills exactly the
coefficient slots n-m+1 through N-m-1. The remaining blocks are
0 through n-m and N-m through n, of lengths

    L=n-m+1, H=n-N+m+1.

The low block image is generated over Z_(2) by (a^m,2^m);
the high block image by (2^(N-m),0). To see the first assertion,
divide each low-block generator by its odd a-power and observe that
its remaining multiplier is 2^l; slot zero supplies a unit. The
first high slot similarly supplies its smallest power of two.
The resulting integer intersection is exactly

    v=2^m V, u=a^m V+2^(N-m)U, U,V in Z.

Indeed integrality of v with V in Z_(2) forces V in Z, and then
integrality of u forces U in Z. The two weighted block sums are
a^m V and 2^(N-m)U. Equal real coefficients in each block minimize
the Euclidean norm, proving

    Q(u,v)=(a^m V)^2/L+(2^(N-m)U)^2/H.

The guard is V nonzero modulo a and U zero modulo a. The minimum
is attained at V=1 or -1, U=0, and equals a^m/sqrt(L).
The corresponding one-norm infimum is a^m. Real equal coefficients
are paid by odd approximation; alternatively any same-sign low-block
lift has exactly that one-norm. For example n=64,N=115,m=51 gives
fifteen kernel directions and no additional one-norm saving.

This prefix starts with m odd steps. Any positive integer chart bank
realizing it has Y>=2^m. Allowing m to grow changes the required bank;
this is not a cofinal counterexample at one fixed positive integer.

## Controls and scope

The algebra and precision work for a=5 and either source sign.
The one-deposit metric is unchanged by reversing the source sign,
after reflecting v. For five, an actual chart bank must additionally
satisfy Y=1 modulo three when eta=1. Positive 3x-1 cycles are valid
finite controls but need not have cofinal rank two.

The source-specific upper estimate needed to contradict (3) on
every hypothetical positive-integer H1 orbit is open. Extra dimension,
the filter identity, and finite successful exclusions of incompatible
formal banks do not establish it.
