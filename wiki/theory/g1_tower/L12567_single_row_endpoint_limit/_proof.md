---
name: theory/g1_tower/L12567_single_row_endpoint_limit/_proof
desc: |
  Exact single-row endpoint gain and its half-clock limit, including all quantifiers, costs and scope limitations.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# theory/g1_tower/L12567_single_row_endpoint_limit/_proof

***

Use d,N,rho and the native columns of
[[theory/g1_tower/L12566_dyadic_source_endpoint_branch/_index|L12566's explicit dyadic branch]].
Freeze t_ell=0 for ell<d and t_d=1/3, keeping every higher coordinate
and integer lift. The remaining row indexed by a=d-r, 1<=r<=d, is

    e_(j,a)=u_(j,a)+f_(j,r)/3
                       +sum_(ell=d+1..N-1) f_(j,ell-a)tau_ell/2^N.

Let M_j(r) be the minimum k+v2(f_(j,k)) for nonzero coefficients k>r,
with infinity for an empty tail. The dyadic sum has denominator dividing
2^K, K=max(0,d+r-M_j(r)). Terms beyond the contact matrix have
k>=d+r and cannot increase K. If f_(j,r) is nonzero modulo three, the
row cannot vanish: a dyadic rational cannot cancel its nonzero third.
The numerator over 3*2^K is nonzero modulo three. Therefore

    |e_(j,a)|/rho^a >= 2^(-K+(log2(3)-1)*(d-r))/3
       = 2^(-gamma*d+min(M_j(r),d+r)-log2(3)*r)/3.

This statement concerns this frozen branch. It is not an asserted bound
for every representative in the entire selected dual coset.

## The complete half-clock maximum

Put R_j=j(j+3)/2, E_j=1+floor(R_j/2), E_-1=0 and
c_(R_j)=2^E_j-2^E_(j-1), with other coefficients zero. Then c_0=1
and c_k<=2^(1+k/2). For each r>=1 the next support k satisfies
k<=r+sqrt(2r)+3. Indeed if R_i<=r<R_(i+1), its gap is i+2 and
i<=sqrt(2r). Nonnegativity and c_0=1 make [z^k]F^j positive there
for j=1,2. Both coefficients are at most 4(k+1)2^(k/2): for F^2
bound each of its k+1 convolution summands by 4*2^(k/2).
Since v2(q)<=log2(q) for positive integers,

    M_j(r)-log2(3)*r
      <= (3/2)*k+2+log2(k+1)-log2(3)*r.

For r>=4096, sqrt(2r)<=r/32, k<=25r/24 and k+1<=2r.
Also log2(3)>19/12, since 3^12>2^19. The inequality
3+log2(r)<=r/256 holds at 4096 and its right-minus-left derivative
is positive thereafter. Consequently

    M_j(r)-log2(3)*r <= -r/48+r/256 = -13r/768 < 0.

The finite range 1<=r<4096 is checked by
[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|L12568's exact full-prefix minima]].
The prefix through 7999 suffices: for every r in this range a positive
coefficient has k+v2(f_(j,k))<8000, whereas every unretained k is at
least 8000. Rational comparisons give the complete eligible maxima:

| power | r | M_j(r) | a minimizing k | maximum 2^M_j(r)/3^r |
| --- | ---: | ---: | ---: | --- |
| F | 54 | 93 | 65 | 2^93/3^54 |
| F^2 | 5 | 11 | 7 | 2^11/3^5 |

Both ratios exceed one, while the analytic tail is below one. These are
therefore all-order maxima. Taking min(M_j(r),d+r) only decreases them.

This word has full formal H1: after block j the next odd run has length
j+2, while the even block lengths grow at half that rate. At any late
time of depth at most B, the next odd anchor has potential 3d-2t larger
by at least 2j+O(1)-5B. The potential tends to minus infinity, because
time is quadratic in j and depth is linear; future maxima are attained
and occur arbitrarily late. All sufficiently late present-dominated
times therefore have depth greater than B. Its real deposit mass is at
most 2*(2^(3/2)/3)^R_j and is summable. The compatible 2-adic word
need not be an orbit of any ordinary positive integer.

Thus this specific denominator bound gives no unbounded gain even under
formal H1 and finite real mass. It does not exclude integral combinations
of several rows or use of additional actual-source information.

## The ordinary odd cofactor

On an actual positive orbit let r be a deposit, b the next deposit, and
E the cumulative even clock after the complete block at r. The source
identity at that time reads W=C+F_<=r(rho)=2^E rho^r y, with y=x+1.
The next complete odd run has length b-r, hence y=2^(b-r)u with u a
positive odd integer. Later support and the even clock both increase, so
M_1(r)=b+E. Therefore

    2^M_1(r)/3^r = W/u <= W.

This is where ordinary positive integrality enters the row-gain bound.
Dropping the odd cofactor would lose an essential part of the formula.
The formula alone does not establish a cofinal selected price.

More generally, if c_k>=0, c_0>0, c_k<=poly(k)2^(theta*k) with
 theta<log2(3)-1, and the next support after r is r+o(r), every fixed
power F^j has the same exponential coefficient envelope and is positive
at that support. Hence its row gain is at most
-(log2(3)-1-theta)r+o(r). Taking a fixed higher power does not repair
this row-by-row estimate.
