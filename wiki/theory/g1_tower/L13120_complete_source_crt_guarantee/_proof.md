---
name: theory/g1_tower/L13120_complete_source_crt_guarantee/_proof
title: "Complete source CRT cosets and their covering guarantee \u2014 proof"
desc: "Complete author argument with original source, full content and explicit scope limits."
tags: []
sources: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:01:04Z
---

# Complete source CRT cosets and their covering guarantee — proof

***

Use the positive shortcut map T(x)=(3x+1)/2 for odd x and
T(x)=x/2 for even x. One ordinary positive seed x0 is fixed and C=x0+1.
At a maximal even block of length r, let L and E count all preceding
odd and even steps and put T0=L+E. Its literal deposit is
b=2^T0(2^r-1)/3^L. The prefix a is the sum of EVERY earlier deposit.
For y=x+1 the odd rule is y -> 3y/2 and an even block is
y -> (y+2^r-1)/2^r. Induction therefore gives the exact source identity
C+a=2^T0(x_before+1)/3^L. The before-block state is even, so
v2(C+a)=T0. All prefix denominators are powers of 3.

## 2. Exact content from both ternary primes

Work in K=Q(eta), eta^2+eta+3=0, eta'=-1-eta. Let O=Z[eta], and use the
two ternary valuations associated to eta and eta', normalized to give
v_pi(eta)=v_pi'(eta')=1. These are the two simple roots modulo 3. At 2,
the polynomial is irreducible and the residue field is F4. Set

    theta=eta/3=1/eta',  L_theta=Z+Z theta=theta O.

For alpha=u+v eta in O[1/3], let 3^h be its LEAST coordinate
denominator. If h>0, put r=v_pi(alpha), s=v_pi'(alpha). Then
min(r,s)=-h. For H_alpha(X)=Norm(3^h X+3^h alpha), the ENTIRE content
is 3^kappa, with

    kappa=min(h, 2h+r+s).                                 (B)

Here 2h+r+s>=0. If r=s=-h the constant coefficient has valuation
zero. Otherwise the trace has valuation min(r,s)=-h, and the three
coefficient valuations are 2h, h, 2h+r+s. This proves (B), including
the rational case. For h=0 the monic leading coefficient gives content
one. The leading coefficient is a power of 3, so no other prime content
has been omitted. A zero alpha is handled directly, rather than assigned
a finite valuation.

This identity exposes actual denominator cancellation. It does not
license replacing either prime by the deliberately forced one.

## 3. The entire simultaneous local coset

Suppose a current alpha and a complete source term phi satisfy

    v_pi(alpha)>=q, v_pi(phi)=q,
    v2(C+alpha)>=t, v2(phi)=t.

Choose integers b>=0 and s>=1. At b=0 the binary condition is empty. An update beta=alpha+phi*c, c in L_theta,
must satisfy v_pi(beta)>=q+s and v2(C+beta)>=t+b. These conditions impose
one residue modulo pi^s and TWO binary coordinate residues modulo 2^b.
Their full solution set is the affine lattice

    c0 + 2^b eta^s L_theta
       = c0 + Lambda O,  Lambda=2^b eta^s theta.            (C)

The index in L_theta is exactly 2^(2b)3^s. To see existence without a
dimension count, first set the two coordinates of c0=d+e theta modulo
2^b; then change d by a multiple of 2^b to get its required residue
modulo pi^s. The difference module is the intersection of two coprime
principal ideals, hence their product in (C). This includes every local
residue direction. A short generator submodule is not substituted for it.

The quadratic norm is

    Norm(u+v eta)=(u-v/2)^2+11v^2/4.

The complex lattice O has covering radius R=3/sqrt(11). Its fundamental
triangulation has congruent triangles with side lengths 1,sqrt(3),sqrt(3),
area sqrt(11)/4 and circumradius 3/sqrt(11); these acute triangles tile
the plane. In particular every coset (C) has a correction satisfying

    |c| <= R*2^b*3^((s-1)/2).                             (D)

This is an exact two-dimensional closest-point problem. For a target
u+v eta, enumerate q=floor(v)-1,...,floor(v)+2, and the two integers p
nearest u+(q-v)/2. The norm formula excludes all other q and p. The
checker compares this finite method with larger integer boxes and keeps
all minimum ties. The point (8+5eta)/11 attains R^2=9/11.

The construction follows one deterministic nearest tie in its finite
multi-step trajectories. Although EACH local coset is complete, this is
not a global optimization over every sequence of local choices.

## 4. Arbitrary bulk digits and real budgets

Keep k complete deposits b_j^lit=2^Tj(2^rj-1)/3^Lj and the entire previous
prefix a. Give block j any integers b_j>=0 and s_j>=1 of new binary
and ternary digits, and any positive real budget weight w_j. Define

    B_j=sum_(i<j)b_i, S_j=sum_(i<j)s_i,
    m_j=L_j-G+S_j-nu_j,
    beta_j=ceil(log2(R*3^((m_j+s_j-1)/2)/w_j)),
    t0=min(v2(C+a), min_j(T_j-beta_j-B_j-b_j)),
    t_j=t0+B_j,
    Phi_j=2^tj(2^rj-1)eta^mj/3^Lj.

Assume t0>=0. Apply (C) at every block. The current good-prime order is
S_j-G and binary order at least t_j. Equations (C)-(D) give

    v_pi(alpha_final)>=S_k-G,
    v2(C+alpha_final)>=B_*:=t0+B_k,
    |alpha_final-a|<=M:=sum_j w_j b_j^lit.                 (E)

Indeed |Phi_j c_j|/b_j^lit is at most
R*2^(t_j+b_j-T_j)*3^((m_j+s_j-1)/2), which is at most w_j by the paid
definition of t0. Negative m_j are allowed. The construction changes
no original source or prefix.

Both ternary primes give the unconditional denominator bound

    H=max(G, max_j(L_j-nu_j+1)).                          (F)

At pi, every correction is integral in L_theta and the current term
has order S_j-G>=-G. At pi', L_theta has order at least -1 and Phi_j
has order nu_j-L_j. Thus all coordinates of alpha_final have denominator
dividing 3^H. The entire polynomial cleared with 3^H has content at least

    3^K0, K0=min(H, H-G+S_k).

The second argument is nonnegative because H>=G. This is a conservative
full-clearing bound: if the least denominator is smaller, its extra
clearing factors remain in the ENTIRE content, not in a free change of
normalization.

When C+alpha_final!=0, the genuine primitive polynomial J satisfies

    g(J)>=(t0+B_k)-(H-K0/2)log2(3)-log2(1+a+M)=:g_cov.   (G)

The nonroot condition is automatic at sufficiently late windows when
M tends to zero, since C+a>0; otherwise it must be checked directly.
All rational images are retained as affine squares. The finite checker
also retains the rational exact-root control alpha=-C.

## 5. Why the generic bound cannot prove the supplier

This is an UPPER bound on the LOWER GUARANTEE g_cov. It is NOT an
upper bound on g(J), the optimized primitive gain, or the complete
family of source lifts.

Write L,T,nu,r,w for the last block, S=S_k, and U=2^r-1. The last
constraint in t0 and (F) imply

    B_* <= T-lambda*(L-G+S-nu-1)-log2 R+log2 w,
    H >= L-nu+1.

If S<=G, K0=H-G+S; if S>=G, K0=H. In both cases, subtracting the
full norm price gives

    g_cov <= T-(L-nu)log2(3)+log2(w/R)
              -lambda*max(S-G,0)-log2(1+a+M).             (H)

But 3^nu<=U and the last literal deposit is 2^T U/3^L. Therefore

    2^(2g_cov) <= [w b_last^lit/(R(1+a+M))]^2
                    *3^(-max(S-G,0))
                 <= [M/(R(1+a+M))]^2 < 11/9.             (I)

Thus, for EVERY number of blocks, EVERY positive bulk-digit schedule
and EVERY positive allocation of real budget, this generic guarantee
is strictly below log2(sqrt(11)/3), about 0.14475. Giving a deep run
more ternary or binary digits, or distributing the available real mass
unevenly, cannot make (G) an unbounded supplier. This exact limitation
decides against pursuing just sharper generic digit counts or another
uniform covering-radius estimate in this construction.

If the real weights have a fixed upper bound along late windows of a
divergent source with the held real summability property, there is a
stronger source-height form. Let a_last be the full literal prefix at
the last block and x_after=x_before/2^r. The original source identity
and 3^nu<=2^r-1 give

    2^T 3^nu/3^L < (C+a_last)/x_after.

The right side tends to zero because the full source mass is bounded
and x_after tends to infinity. Hence g_cov tends to minus infinity.
Equation (I) itself needs neither H1 nor summability.

More generally, (I) already gives g_cov tending to minus infinity
whenever M tends to zero. Bounded weights on consecutive windows
whose starting point tends to infinity in a summable deposit sequence
have M bounded by a constant times that sequence's remaining tail.
This proves the decay clause under precisely the stated summability
hypothesis, without requiring a separate growth estimate for x_after.

## 6. The residue-sensitive repair is different

The actual minimum distance rho_j in (C), rather than its worst bound
R, can permit a larger starting clock. Test each candidate paid t0,
run the EXACT local closest-point operation, and reject it at the first
stage where every local correction exceeds w_j b_j^lit. This rejection
is complete for that current alpha, not for all alternative histories.
All contacts, original coefficients, least denominators and contents
are then recomputed. The shared finite evidence includes an actual clock increase
and primitive gains larger than the bound in (I).

For any accepted trajectory let h be its actual least denominator,
kappa its exact content, e=v2(C+alpha_final)-B_*, and
ell=1+|Tr(alpha_final)|+Norm(alpha_final). If t0_cov is the clock used
for (G), define Delta=t0-t0_cov. Exact subtraction gives

    g(J)-g_cov = Delta+e
       +[2(H-h)+kappa-K0]*log2(3)/2
       +log2((1+a+M)/sqrt(ell)).                           (J)

All the terms after Delta are nonnegative. The bracket is the extra
ENTIRE content when cleared at 3^H. In late bounded-weight windows,
the last logarithm tends to zero. The missing estimate is therefore
source-dependent clock saving, excess binary precision and extra full
content sufficient to overcome the negative g_cov at THE SAME windows.
Neither number of CRT solutions, nearest-point existence, nor positivity
establishes that estimate. It is still a whole-H1 closing supplier.

An attempted additional repair was to multiply the norm-Euclidean
factor R<1 over the successive blocks. This does not follow: the local
divisors Lambda_j and centers change with the literal source; the
next divisor is not the preceding remainder. Even reduction by the
fixed lattice admits the stationary Voronoi representative
(8+5eta)/11 with norm 9/11 at every repetition. One cannot deduce
an R^k contraction from the local R bound. A Euclidean-chain version
would need an exact source-compatible divisor/remainder recursion
and its full clocks; none is supplied here.
