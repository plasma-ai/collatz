---
name: theory/g1_tower/L3746_reference_cost_and_outer/common_outer
desc: A common time outer factor yields an explicit normalized complete graph energy; an exact source-5 calculation disproves the longer-graph pointwise half-branch bound with every tail included.
tags: []
sources: []
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3746_reference_cost_and_outer/common_outer

***

All statements here are author-recorded. Integrals and Hardy norms use
normalized Haar measure. The coefficients may be measurable in u; only time
analyticity is used. This is the direct logarithmic-mass formulation, not a
claim of bidisk-origin normalization.

## Construction and complete normalization

For the same original integer source and a finite m put

    W_m=1+|F_m(s,u)|^2+|F_m(s,u^a)|^2,
    M_joint,m=integral_(s,u) log W_m.

For fixed u define b_m(s,u) by exponentiating minus one half the analytic
Poisson integral of log W_m. The real part of that integral is its harmonic
extension, so b_m is zero-free and time analytic, has positive initial
coefficient, and satisfies

    |b_m|^2=1/W_m,
    log b_m(0,u)=-1/2 integral_s log W_m,
    ||b_m||_s^2+||b_m F_m(u)||_s^2+||b_m F_m(u^a)||_s^2=1.          (1)

These assertions also follow by the elementary outer construction for a
strictly positive trigonometric polynomial. Here 1<=W_m<=1+2m^2 ensures
bounded logarithms and all integrability statements directly.

Set C_m=exp(M_joint,m/2) and h=C_m b_m. Then

    integral_u log|h(0,u)|=0,
    ||h||_2^2+||h F_N(s,u^2)||_2^2
      =exp(M_joint,m) integral_(s,u) [(1+|F_N(s,u^2)|^2)/W_m].       (2)

Equation (2) charges every coefficient of both infinite Hardy series. The
finite time Taylor polynomials of h keep its initial coefficient and converge
in the complete graph norm: time projection converges in L2 and multiplication
by the fixed F_N has norm at most N. Thus supports can grow while preserving
the initial logarithmic normalization, with complete energy tending to (2).

Time Jensen and then ordinary Jensen give

    M_N<=log(||h||_2^2+||hF_N(s,u^2)||_2^2),                        (3)

where Haar invariance identifies the mass at u^2 with M_N. A cofinally bounded
right side of (2) would supply the intended mass bound. No such H1 estimate is
proved. Simply making the unnormalized energy small omits C_m^2.

## A fully charged reference bound

Extend the actual parity selector P to all time rows and define the bounded
operator

    R^(m)=f_0(u^2)I+s[(I-P)M_(F_m(u))+u^c P M_(F_m(u^a))].

Its first m+1 rows on the first m+1 coordinates agree with the literal
reference R_(m+1). Let x=||b_m||_s and let y be the norm of the selected
branch product in brackets. Orthogonality of P and I-P gives x^2+y^2<=1.
Consequently the entire output of R^(m), not only its leading rows, satisfies

    ||b_m||_s^2+||R^(m)b_m||_s^2
       <=x^2+(x+y)^2<=(3+sqrt(5))/2.                              (4)

The last constant is the larger eigenvalue of the real matrix with rows
(2,1) and (1,1). By the pointwise constrained minimum,
tau_R,m+1 |b_m(0,u)|^2 is no greater than the left side of (4). Taking
logarithms, integrating, and using (1) proves

    T_R,m+1<=M_joint,m+log((3+sqrt(5))/2).                          (5)

Finally, with A=|F_m(u)|^2 and B=|F_m(u^a)|^2, the pointwise inequalities
1+A<=1+A+B<=(1+A)(1+B), followed by Haar invariance under u -> u^a,
give M_m<=M_joint,m<=2M_m. Thus (5) alone does not bound the reference cost.

## Exact two-term balance

For m=2 write d=x_1-x_0 and

    z=u^d+u^(ad), X=(5+sqrt(25-4|z|^2))/2, r=-z/X.

Then W_2=X|1-rs|^2, X>=4 and |r|<=1/2. Hence
b_2=1/[sqrt(X)(1-rs)]. Its first J coefficients form

    b_2^[J]=(1/sqrt(X)) sum_(j<J) r^j s^j,
    |b_2^[J]|^2 W_2=|1-r^J s^J|^2.                              (6)

The complete joint energy is 1+|r|^(2J). The initial and terminal coefficients
of b_2^[J] F_2(u) and b_2^[J] F_2(u^a) have equal moduli. The other
coefficients have moduli proportional to |r+u^d| and |r+u^(ad)|, which are
equal since r is a real multiple of u^d+u^(ad). Therefore every actual parity
selector takes exactly half the combined branch energy.

For the infinite b_2 this improves (4) to (5+sqrt(17))/4: maximize
x^2+(x+y)^2 under x^2+2y^2=1. The same bound multiplied by
1+|r|^(2J) applies to (6), including every terminal row. This balance uses
only a two-term graph, not a ternary H1 gain.

## Exact full-tail failure at three terms

Take source 5 under 3x+1 and a primitive cube root omega. After removing a
unit scalar, its two branch graphs are

    f(s)=1+s+omega^2 s^2, g(s)=1+s+s^2,
    W=7+w_1s+w_2s^2+conjugate terms,
    w_1=2-omega, w_2=-omega.

Let X be the unique root in (5938044252/10^9,5938044253/10^9) of

    P(X)=X^6-7X^5+6X^4+X^3+6X^2-7X+1,

and put

    beta_1=[(2X-1)+(2-X)omega]/(X^2-1), beta_2=-omega/X,
    b(s)=1/[sqrt(X)(1+beta_1s+beta_2s^2)].                         (7)

The endpoint signs of P and its positive derivative on this interval prove
existence and uniqueness there. Exact coefficient comparison gives
W=X|1+beta_1s+beta_2s^2|^2. The inequalities |beta_1|<1/2 and
|beta_2|<1/5 show the factor is zero-free in the closed disk, so (7) is the
common outer function with positive initial coefficient.

Set q=bf, w=bg and D_j=|q_j|^2-|w_j|^2. The actual source is
5,8,4,2,1,2,1,..., so its selector signs obey

    e_j=1-2p_j=-(-1)^j+2 1_(j=2).

The selected complete branch energy minus half the sum of both complete
branch energies is therefore

    E_sel=(1/2)sum_j e_j D_j=D_2-(1/2)sum_j(-1)^j D_j.             (8)

No tail is omitted in the following evaluation. With b_j the coefficients of
b, define A_k=sum_(j>=k)(-1)^j b_j conjugate(b_(j-k)). All sums converge
absolutely. The recurrence b_j=-beta_1 b_(j-1)-beta_2 b_(j-2), with negative
indices zero, gives

    k_1=X w_1/(X^2-1),
    A_0=1/{X[1+|beta_1|^2-|beta_2|^2
                 +2 Re(beta_1 conjugate(beta_2) k_1)]},
    A_1=k_1 A_0, A_2=beta_1 A_1-beta_2 A_0.                       (9)

For example A_1-beta_2 conjugate(A_1)=beta_1 A_0; solving it gives A_1,
and the squared recurrence gives the equation for A_0. Expansion of f and g
then yields

    D_2=(2/X)Re[(omega-1)(beta_1^2-beta_2-beta_1)],
    sum_j(-1)^j D_j=2Re[(omega-1)(A_2-A_1)].                       (10)

The retained rational interval certificate evaluates (8)-(10) and proves

    61/1000<E_sel<611/10000.

It also checks the root bracket, positive derivative and zero-free bounds.
Thus the full three-term selector need not take at most half the combined
branch energy, even for an ordinary positive source. The all-level H1 estimate remains open. A separate
[[theory/g1_tower/L3748_haar_selector_counterexample/_index|full Haar counterexample at four terms]] refutes the
universal averaged half-energy substitute, with the inverse tail and
quadrature error included.
