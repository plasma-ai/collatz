---
name: theory/g1_tower/L3292_five_phase_aligned_volume/_proof
desc: |
  Cyclotomic and multiplier-prime content combine with real tail-minor
  decay and an ordered coefficient assignment to save aligned volume.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:04:00Z
---

# theory/g1_tower/L3292_five_phase_aligned_volume/_proof

***

This is an author-recorded proof. Use
[[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|L3291]]
for its definitions, exact dyadic normalization and rank. Here c=3,
L=log2(3), and q=3/2 unless q is explicitly treated as an indeterminate.
All error constants may depend on the fixed h,d.

## Cyclotomic content

As a formal polynomial, Z_(n,a)(q,M) is in Z[q,M]. At a primitive
mth root of unity, m>=2, the recurrence

    w_s=q^(d+ceil(s/h))w_(s-1)-eta*2^s

has coefficients periodic in s with period hm. The product of its
homogeneous coefficients over that period is independent of its starting
index: shifting the interval by one changes the exponent by m.
Call this product A. Writing the period's inhomogeneous term as 2^s C_s,
one has C_(s+hm)=C_s at the root of unity. Thus

    w_(s+2hm)-(A+2^(hm))w_(s+hm)+A*2^(hm)w_s=0.

On the mixed grid this is a column recurrence of order 2m. Apply it to
columns j>=2m in descending order, using a polynomial representative
for A. The operation is unitriangular and every entry in each of those
columns is divisible by Phi_m(q). Therefore

    Phi_m(q)^max(n-2m,0) divides Z_(n,a)(q,M).

Distinct cyclotomic factors and q are coprime before specialization.
The homogeneous values Phi_m(3,2) are odd. Their contribution to the
integer content has logarithm

    sum_(m>=2) max(n-2m,0) log2 Phi_m(3,2)
      =L n^3/(4 pi^2)+o(n^3).

Here log2 Phi_m(3,2)=phi_Euler(m)L+O(tau(m)), by the divisor product
and bounded logarithms of 1-(2/3)^r. For completeness, inserting
phi_Euler(m)=m sum_(k|m)mu(k)/k and summing gives
sum_(m<=x)phi_Euler(m)=3x^2/pi^2+O(x log x), using
sum mu(k)/k^2=1/zeta(2)=6/pi^2. Summation of this estimate against
n-2m gives the displayed cubic constant; the divisor-function errors
contribute O(n^2 log n). Excluding m=1 changes only O(n) terms.

## A multiplier-prime content divisor

For this paragraph let B be backward shift by h in the moment index and
let ord_q mean the least formal q-exponent. Put

    F_k(B)=product_(s=0)^(h-1)(1-2^h q^(hk+s)B),
    U_(l,j)=product_(k=0)^(l-1)F_k(B)w_j.

The h-step recurrence is w_j=q^(j+hd)w_(j-h)+G_j. Its h source
summands in G_j have respective ratios 2^h q^s, 0<=s<h, when j
increases by h. Hence F_0 annihilates G. Commuting a shift across
q^j lowers the index of F by one. Induction gives the exact identity

    U_(l,j)=q^(j+hd) F_-1(B) U_(l-1,j-h), l>=1.

Extend the recurrence formally to all integer indices only for this
algebra. The minimum of p_j on the integers is -C_d, with
C_d=hd(d+1)/2. For negative j, backward recurrence expresses w_j
using exponents p_j-p_l for j<l<=0; convexity bounds these below
by min(p_j,0)>=-C_d. Powers of two are rational constants here, so
ord_q w_j>=-C_d at all integer indices.

The coefficient of B^k in F_-1 has order k(k-1)/2-hk. Inducting in
the preceding identity, the minimum over 0<=k<=h occurs at k=h,
and gives

    ord_q U_(l,j)>=lj-h(h+1)l^2/2+hdl-C_d.

For column j of the original n by n determinant choose

    l_j=min(floor(j/h),floor((a+n-1+(h-1)j+hd)/(h(h+1)))).

These levels are nondecreasing. Applying the corresponding filter to
column j only uses earlier nonnegative columns, with coefficient one
on column j; apply all operations in descending j. The determinant
is unchanged. Reverse rearrangement of the row indices in its minimum
valuation assignment gives the formal divisor q^Q, where

    Q=max(0,sum_(j<n)[l_j(a+n-1+(h-1)j+hd)
                     -h(h+1)l_j^2/2]-n C_d).

Write sigma=a/n in [0,1] and u=1+sigma. The leading profile of l_j/n
is min(x/h,(u+(h-1)x)/(h(h+1))); its breakpoint is x=u/2.
Integration of the displayed quadratic on the two intervals yields

    Q=beta_h(sigma)n^3+O(n^2),
    beta_h(sigma)=[u^2+u(h-1)+(h-1)^2/3-u^3/6]/[2h(h+1)].

The formal degree of every coefficient is at most E_a. Consequently
specialization and multiplication by 2^E_a turns the product of the
formal q and cyclotomic divisors into an integer divisor

    3^Q product_(m>=2)Phi_m(3,2)^max(n-2m,0)

of the full content C_a. This remains true when specialized factors
share ordinary primes: their product divided the polynomial before
specialization. These are lower divisors, never upper bounds on content.

## Real tail minors

Let rho_R be the real sum of the bank series and put M=rho_R+Y.
It converges since successive absolute summand ratios are at most
2/q^(d+1)<=8/9. No equality with the dyadic rho is asserted. The entry
splits exactly as

    w_s(q,-3^d M)=-3^d q^p_s Y+eta T_s,
    T_s=sum_(r>=1)2^(s+r)q^(-p_r-B(s,r)).

For [Y^k]Z put m=n-k and expand by a homogeneous k-minor and a
complementary tail m-minor. The former has absolute value at most

    k! 3^(dk) q^sum_(i=m)^(n-1)p_(a+(h+1)i).

For the tail minor use its Cauchy--Binet factorization from L3291.
Expand each of its two finite determinants, bounding by m! times the
term with least q-exponent cost. Replacing increasing row indices,
column indices, and levels by 0,...,m-1, 0,...,m-1, and 1,...,m
cannot increase this bound's decay cost. For any subsequent increment
of a level, the weight ratio is at most 8/9 and the other costs cannot
decrease. Summing increasing level sets is bounded by allowing
independent nonnegative increments, at total factor at most 9^m.

The extracted powers 2^(a+i+hj), and the first-level powers 2^r,
cost O(n^2) bits. Factorials and the Laplace subset count are also
absorbed by O(n^2 log n). The remaining q-decay at the first levels is
the sum of p_r, the column assignment, and the B assignment. Write

    p_s=s^2/(2h)+(d+1/2)s+c_s,
    c_s=r(h-r)/(2h), s congruent r modulo h, 0<=r<h.

The periodic c_s are bounded. Thus the cubic decay of a tail minor is

    log_q |tail minor|<=-R_h m^3-a m^2/(2h)+O(n^2 log n),
    R_h=(h+2)/(6h).

The three contributions are respectively m^3/(6h), m^3/6, and
m^3/(6h)+a m^2/(2h). This retains the tail determinant, not only its
entries. Uniformly for sigma=a/n,t=k/n in [0,1], define

    f_h(sigma,t)=[(h+1+sigma)^3
      -(h+1+sigma-(h+1)t)^3]/[6h(h+1)],
    psi_h(sigma,t)=R_h(1-t)^3+sigma(1-t)^2/(2h).

The coefficient bound is therefore

    log2 |[Y^k] Z_(n,a)(rho_R+Y)|
      <=(L-1)(f_h(sigma,t)-psi_h(sigma,t))n^3+O(n^2 log n).

Zero coefficients satisfy the associated nonlogarithmic inequality.

## Aligned coefficient volume

Primitive division and lower alignment cancel E_a. Since
R(n,a)=(R_h+sigma/(2h))n^3+O(n^2), each aligned coefficient satisfies

    log2 |[Y^k] S_a(rho_R+Y)| <= V+n^3[
      -R_h-sigma/(2h)-L beta_h(sigma)-L/(4 pi^2)
      +(L-1)(f_h(sigma,t)-psi_h(sigma,t))]+o(n^3).

Real Taylor translation has determinant one. In the coefficient
determinant its maximizing degree assignment is increasing, because

    partial_sigma partial_t(f_h-psi_h)
      =[h+2+sigma-(h+2)t]/h>=0.

The row-only terms do not affect this rearrangement. The determinant
expansion costs at most a further (n+1)! factor. The three integrals
along sigma=t are

    integral_0^1 (R_h+t/(2h))dt=1/6+7/(12h),
    integral_0^1 beta_h(t)dt=(8h^2+20h+13)/(48h(h+1)),
    integral_0^1 (f_h(t,t)-psi_h(t,t))dt=(3h^2+10h+8)/(24h).

Summing yields the stated determinant inequality. This bound alone
would allow a singular matrix; L3291 makes it nonsingular when h|n.
At h=5 direct simplification gives delta_5. The exact estimates
3/2<L<8/5 and pi^2<10 give

    delta_5>167/120-(1283/1440)(8/5)+3/80=13/3600.

Finally [[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|L3164]]
provides two independent coefficient vectors of sup norm at most B
whenever (B+1)^n exceeds the lattice index. Taking B just above the
nth root of the determinant bound, and multiplying by n+1 for the
polynomial 1-norm, gives

    log2||Q_i||_1<=V-delta_5 n^3+o(n^3).

The extra V/n from using n rather than n+1 is O(n^2). Absorbing it and
the little-o term gives the claimed delta_5/2 bound eventually. The
quadratic first-jet loss of L3291 is smaller than this cubic saving,
but neither counting nor that comparison proves the missing common-gcd
condition.
