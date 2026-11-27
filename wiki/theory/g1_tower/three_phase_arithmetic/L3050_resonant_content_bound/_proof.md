---
name: theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/_proof
desc: Gaussian Taylor coefficients and finite differences prove the resonant factorial
  content gain.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/_proof

***

Author argument; not independently examined. All conclusions are lower
bounds. No upper bound on the true content is asserted.

Use the following moments and parameters:

    w_j = q^{p_j} X - eta sum_{l=0}^j 2^l q^{p_j-p_l},
    p_j = phi(j)+dj,  q=a/2,  W_n=det(w_{i+j}),
    phi(3b+r)=3b(b+1)/2+r(b+1), 0<=r<3.

Here a is odd and positive, d>=1, eta=+1 or -1. Suppose p>=5, p does
not divide a, m=ord_p(a/2), H=3m, epsilon=(-1)^(m+1), and

    2^H = epsilon mod p,
    s=min(v_p(a^m-2^m),v_p(2^H-epsilon)) >=1.

Let B be the backward shift of the moment index and Delta=1-epsilon B^H.
Put c=s-1/(p-1)>0 and define

    L(0)=0,
    L(r)=max(0, v_p(r!)-floor(log_p r)+ceil(c floor(r/2)))  (r>=1).

The coefficientwise estimate is

    Delta^r w_j in p^{L(r)} Z_p[X],  j>=rH.                 (FD)

One may replace L(r) by max(L(r),s floor(r/2)), using the [elementary bound](elementary_bound.md).
No multiplication of nested-period divisors is used.

Consequently

    v_p(content_X W_n) >=
       min_{pi in S_n} sum_{i=0}^{n-1}
           L(floor(i/H)+floor(pi(i)/H)),                    (F)

where a zero polynomial is assigned content valuation +infinity. In
particular, with p,H,s fixed,

    v_p(content_X W_n) >=
       (s+1/(p-1)) n^2/(2H) - O_{p,H,s}(n log(n+1)).        (A)

At a=3, p=5 this gives

    liminf_{n -> infinity} v_5(content_X W_n)/n^2 >= 5/48.

The same conclusion holds for the M-content after X=-a^d M, since p is
coprime to a. Thus the leading quadratic lower rate suggested by the nested
period test is proved. The exact nested-period inequality in the linked research sketch remains open.

## 1. A Gaussian finite-difference estimate

Let A(t)=u exp(A_2 t^2+A_1 t), where u is a p-adic unit and
A_1,A_2 are in p^s Z_p. For any nonnegative integer t, write

    A(t+z)/A(t)=exp(alpha z^2+beta z), alpha,beta in p^s Z_p.

The coefficient a_l of z^l is a sum over a+2b=l of
beta^a alpha^b/(a!b!). Legendre's formula gives

    v_p(beta^a alpha^b/(a!b!))
        >= (s-1/(p-1))(a+b) >= c ceil(l/2).

Thus v_p(a_l)>=ceil(c ceil(l/2)). The positive value of c implies
uniform convergence on z in Z_p. Ordinary forward differences satisfy

    Delta_1^r A(t)
      = A(t) r! sum_{l>=r} a_l S(l,r),

where S(l,r) is an integer Stirling number of the second kind. This follows
by applying the finite difference to z^l; convergence justifies the finite
linear combination of the series. Hence, for r>=0,

    v_p(Delta_1^r A(t)) >=
       v_p(r!)+ceil(c ceil(r/2)).                           (G)

The assertion includes r=0. Products of two such Gaussian functions have
the same form and satisfy the same estimate.

## 2. Partial sums cost only a logarithm

Let B(t) be another such Gaussian, and set

    F(t)=sum_{v=0}^{t-1} B(v),  t>=0.

All F(t) are p-adically integral. For k>=1,
Delta_1^k F(t)=Delta_1^{k-1} B(t), so (G) applies at order k-1.
Use the finite-difference product rule for A(t)F(t). In a term with j
differences on A and k=r-j>=1 on F, its valuation is at least

    v_p(binomial(r,j))+v_p(j!)+v_p((k-1)!)
       +ceil(c ceil(j/2))+ceil(c ceil((k-1)/2)).

The factorial part is v_p(r!)-v_p(k), and

    v_p(k)<=floor(log_p r),
    ceil(j/2)+ceil((r-j-1)/2)>=floor(r/2).

This gives the bound inside L(r). The term with j=r uses F(t) integral
and (G), and satisfies the same lower bound. All shifted arguments in the
product rule are nonnegative. Integrality supplies the maximum with zero.
We conclude

    v_p(Delta_1^r (A F)(t)) >= L(r).

This is an estimate for the actual integral values of the partial sums;
no unproved assertion of integral power-series coefficients for F is made.

## 3. The moment sequence is a finite sum of these forms

Let omega and tau be the Teichmuller lifts of q and 2. Since p does not
divide m or H, the definition of s gives

    q=omega exp(lambda), 2=tau exp(mu),
    lambda,mu in p^s Z_p, omega^m=1, tau^H=epsilon.

For j=r+Ht, 0<=r<H, the function p_{r+Ht} is a quadratic polynomial in
t with coefficients in Z_p, and

    omega^{p_{r+Ht}}=epsilon^t omega^{p_r}.

Split the finite sum defining w_j according to l=h+Hv, 0<=h<H. After
dividing w_{r+Ht} by epsilon^t, its homogeneous factor is a unit times

    A_r(t)=exp(lambda p_{r+Ht}).

In each residue h the summand, apart from a constant unit, is

    B_h(v)=exp(mu(h+Hv)-lambda p_{h+Hv}).

The root-of-unity factors are constant in v because tau^H=epsilon and
omega^{p_{h+Hv}}=epsilon^v omega^{p_h}. The upper endpoint of the
v-sum is t if h<=r, and t-1 otherwise. Therefore the normalized moment
is a finite linear combination of

    A_r(t) X,  A_r(t) F_h(t),  A_r(t) B_h(t),

with integral constant coefficients, where F_h(t)=sum_{v=0}^{t-1}B_h(v).
Every A_r and B_h is a unit times a Gaussian of the form in section 1.
Both X-coefficients and constant coefficients satisfy the estimate in
section 2. The offset sign only multiplies constant terms by a unit.

On a fixed residue class, Delta is the ordinary backward difference after
the unit normalization epsilon^t. A backward difference at t>=r is a
forward difference at the nonnegative index t-r. This proves (FD) and
checks its endpoint condition j>=rH.

## 4. The determinant and its cofinal lower rate

Apply Delta^{floor(i/H)} to row i and Delta^{floor(j/H)} to column j.
These are unit lower triangular transformations. The entry becomes

    Delta^{floor(i/H)+floor(j/H)} w_{i+j}.

Its smallest input index is i+j-H floor(i/H)-H floor(j/H)>=0. The
coefficientwise estimate (FD), followed by the determinant expansion,
gives (F).

Legendre's formula also gives

    L(r) = gamma r+O_{p,s}(log(r+1)),
    gamma=(s+1/(p-1))/2.

For an explicit one-sided version, if r>=1 and ell=floor(log_p r),

    L(r) >= gamma r-2ell-1-c/2.

Every permutation in (F) has the same sum of its r arguments,
2 sum_{i<n} floor(i/H). Their maximum is 2 floor((n-1)/H).
Consequently (F) is at least

    2 gamma sum_{i<n} floor(i/H)-O_{p,s}(n log(n+1)).

The sum is n^2/(2H)+O_H(n), which proves (A).

## Tests, controls, and exact limitation

[The evidence driver](evidence/main.py) checks (FD) coefficientwise modulo p^300,
retaining both the constant and X coefficient. The tested ranges are
(a,p,r_max)=(3,5,160),(3,23,80),(5,41,80). Every observed minimum is
strictly below the working precision, and all satisfy (FD). At p=5 the
stronger, still unproved exact guess

    v_p(Delta^r w)=s floor(r/2)+v_p(floor(r/2)!)

equals the tested minima for every r<=160; at p=23 the minima are often
strictly larger. These finite equalities are not premises of the proof.

The multiplier-5 and both-sign arguments have exactly the same analytic
form. For actual 5x+1 charts the additional condition y=1 mod3 remains;
these polynomial divisors neither enforce it nor exclude an orbit. A
content divisor gives an orbit contradiction only when paired with the
correct nonvanishing statement and a sufficiently strong height margin.

For a finite set of fixed primes, the explicit lower divisor supplied by
(A) has only quadratic logarithmic growth. This is not a bound on the
actual content at those primes. The necessary all-prime cubic surplus
estimate in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus|the cofinal surplus sketch]] remains completely open.
