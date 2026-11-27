---
name: theory/g1_tower/L3317_growing_gaussian_cancellation/_proof
desc: |
  An exact Gaussian identity cancels a growing block of source groups,
  while weighted norm convergence pays the original integer form.
tags: []
sources: []
created: 2026-10-28T02:11:00Z
updated: 2026-10-28T02:11:00Z
---

# theory/g1_tower/L3317_growing_gaussian_cancellation/_proof

[[theory/g1_tower/L3317_growing_gaussian_cancellation/_index|..]]

***

This is a complete author proof of L3317, with no independent
verification recorded. Write t=2^g and lambda=log_2(3). The parameters
a,g are positive integers and b is a nonnegative integer. Set

$$
 p_i=\frac{ai(i+1)}2+bi,\qquad s_i=ai+b,\qquad
 \Phi(Z)=(t-1)\sum_{i\ge0}t^i Z^{p_i}.
$$

The real radius is one, because log(c_i)/p_i tends to zero and
infinitely many coefficients are nonzero. At xi=2/3 the series
converges both really and dyadically; these are distinct values.
The ordinary cumulative identity is
1+(t-1)sum_(i<j)t^i=t^j.

For the associated reset word, after any fixed initial block the
odd-start depths are d_j=aj+b and the even blocks have length g.
Writing tau_j for the odd-start time, successive start scores
3d_j-2tau_j differ by 3a-2(d_j+g), so they eventually decrease
to minus infinity. Even-block times are eventually dominated by
the next odd start, since 3d_(j+1)-2g tends to infinity. At an
odd time with remaining depth u, present domination requires
5u>=3d_(j+1)-2g. Hence every sufficiently late present-dominated
depth tends to infinity. This proves formal H1 for the reset word;
it does not assert an ordinary integer realization.

## The finite identity

The Gaussian polynomials are defined by

$$
 {n\brack h}_q={n-1\brack h}_q+
                 q^{n-h}{n-1\brack h-1}_q,
 \qquad {0\brack0}_q=1,
$$

with an out-of-range entry zero. They have nonnegative integral
coefficients, degree h(n-h), and satisfy

$$
 \sum_{h=0}^r(-x)^h q^{h(h-1)/2}{r\brack h}_q
       =\prod_{v=0}^{r-1}(1-xq^v).                    \tag{1}
$$

The recurrence proves integrality, degree and (1) by induction.
It also proves the product formula
{r choose h}_q=prod_(v=1..h)(1-q^(r-h+v))/(1-q^v),
as a rational identity and hence at every real 0<q<1.
In particular its value is at most (1-q)^(-h).

Fix integers j>r>=1 and put

$$
 B=\sum_{h=0}^r(-t)^h Z^{hs_j}{r\brack h}_{Z^a},\quad
 D=p_{j-1}+\frac{ar(r+1)}2,\quad N=p_j+rs_j.          \tag{2}
$$

In B Phi group the terms with source index i and denominator index
h by l=i+h. For l>=r, the entire group is

$$
 (t-1)t^l Z^{p_l}
 \prod_{v=0}^{r-1}(1-Z^{a(j-l+v)}).                  \tag{3}
$$

Indeed p_(l-h)+hs_j=p_l+ah(j-l)+ah(h-1)/2, so (1)
applies. Formula (3) is zero for j<=l<=j+r-1.

All groups with l<j have degree at most D. For r<=l<j, (3)
has degree

$$
 d_l=p_l+ar(j-l)+\frac{ar(r-1)}2,
$$

which increases with l; its last value is D. For 0<=l<r the
sum stops at h=l. Its h-th summand has degree
p_l+ah(j+r-l)-ah(h+1)/2. This increases through h=l,
so its largest degree is l(a(j+r-l)+b). These degrees increase
through l=r-1 and are strictly below r s_j, the degree at l=r.
This also covers j=r+1. Finally deg B=r s_j and
D-rs_j=p_(j-r-1)>=0.

For l>=j+r rewrite (3) with positive exponents as

$$
 (-1)^r(t-1)t^l Z^{e_l}
       \prod_{v=0}^{r-1}(1-Z^{a(l-j-v)}),\qquad
 e_l=p_l+ar(j-l)+\frac{ar(r-1)}2.                    \tag{4}
$$

Here e_(j+r)=N and
e_(l+1)-e_l=a(l+1-r)+b>0. Thus with A=[B Phi]_(<=D)
the residual consists exactly of (4), for l>=j+r. Its first
coefficient, at degree N, is (-1)^r(t-1)t^(j+r), which is
nonzero. This proves the stated contact, including all earlier
source terms. Also N>D, directly from (2) and j>r.

## Exact dyadic precision

Every factor 1-xi^m with positive integer m is a 2-adic unit:
its numerator 3^m-2^m is odd. Consequently the dyadic order of
the l-th group (4) is exactly e_l+gl. Those orders increase
strictly. Their infinite sum therefore has the order of its
first group,

$$
 v_2((B\Phi-A)_2(\xi))=N+g(j+r).                    \tag{5}
$$

This deduction uses the evaluated infinite tail, rather than
replacing its order by formal contact. Including a fixed prefix
f=F+2^e Z^k Phi gives V=N+g(j+r)+e+k.

## Bounded real coefficient price and nonvanishing

For a polynomial or absolutely convergent series H, write
||H||_xi=sum_i |H_i|xi^i. Positivity of the Gaussian coefficients
and their product bound give, with q=xi^a,

$$
 \|B-1\|_\xi\le\sum_{h=1}^r
  \left(\frac{t\xi^{s_j}}{1-q}\right)^h.
$$

The expression z_j=t xi^(s_j)/(1-q) tends to zero. For z_j<1,
the displayed sum is at most z_j/(1-z_j), uniformly in r.
Thus B tends to 1 in this coefficient norm for any r<j.
Truncation to degree D is a contraction in the norm. Therefore

$$
 \|A-\Phi\|_\xi\le
    \|B-1\|_\xi\|\Phi\|_\xi+
                  \sum_{p_i>D}(t-1)t^i\xi^{p_i}
       \longrightarrow0.                           \tag{6}
$$

In particular B(xi)>0 and A(xi)>0 eventually. For a fixed
F with nonnegative integer coefficients, deg F<=k, put
C=BF+2^e Z^k A and n=D+k. Its evaluation is eventually positive.
The entire coefficient graph has the integer price

$$
 P=\sum_{i=0}^n(|B_i|+|C_i|)2^i3^{n-i}
    =3^n(\|B\|_\xi+\|C\|_\xi).                   \tag{7}
$$

By (6), the factor in parentheses tends to
1+F(xi)+2^e xi^k Phi_R(xi)>0. Hence log_2 P=lambda D+O(1).
Every coefficient of the prefix and both full graph blocks have
been charged; no odd index or evaluated gcd saving is needed.

Take r=floor(5j/8). From (2) and (5),

$$
 \frac{D}{j^2}\longrightarrow\frac{89a}{128},\qquad
 \frac{V}{j^2}\longrightarrow\frac{144a}{128},
$$

and therefore

$$
 \lim_{j\to\infty}\frac{V-\log_2 P}{j^2}
   =\frac{a(144-89\lambda)}{128}>\frac a{80}>0.       \tag{8}
$$

The strict bound follows from 3^5=243<256=2^8, so lambda<8/5.
All estimates concern growing r, not a fixed-order limit.

## The same positive integer

Suppose f_2(xi)=-Y for one fixed ordinary positive integer Y. Define
u=3^n B(xi) and v=3^n C(xi). Both are ordinary integers and
eventually positive. The compatibility equation and (5) imply
that uY+v has dyadic order V. On the other hand,

$$
 0<uY+v\le\max(1,Y)P.
$$

Equation (8) makes this impossible. This evaluates every form at
the same Y; finite lattice realizers never replace that assumption.

## Controls and the perturbation boundary

At multiplier m the clearing price is m^n and xi=2/m. If r/j
tends to theta in (0,1), the corresponding leading saving is
a(1+2theta-log_2(m)(1+theta^2))/2. Its maximum over real theta
is a(1-lambda_m+1/lambda_m)/2. For m=5, lambda_m>2 makes
this negative. The price mechanism consequently does not transport
to multiplier five. For a negative source sign, the positive-form
argument fails because the numerator coordinate need not be positive.
Neither observation changes the exact cyclic roots.

The cancellation identity depends on the exact quadratic p_i. For
s_i=i+6+eta_i with Thue eta_i, direct substitution at j=16,r=10
has D=273 but its first residual degree is 274, in place of the
proposed N=461. Its full paid margin is negative. Replacing the
formula by the determinant of consecutive source differences and
removing the entire polynomial gcd does not repair all tested
instances: at j=16,r=8 the reduced pair has degree 323, contact
425 and raw paid margin about -73.24 bits; its evaluated odd
content is one. These facts are replayed in the evidence.

For exact quadratic support the corresponding determinant's extra
Vandermonde factors cancel. In the displayed perturbed case much
less degree cancels. The examples refute the claim that this
determinant family is automatically paid at these parameters; they
do not give an asymptotic obstruction for every choice of parameters
or for the full coefficient lattice. A growing-order construction
for unrestricted perturbations remains open.

In fact the evidence retains a positive full-source row at the same
D187,L264 cut as the negative j12,r6 determinant example. Its
complete original-prefix price has saving greater than 31 bits,
with guaranteed infinite-tail precision 282. Thus the chosen
determinant loses where the full source has a paid form. This is
a finite exact witness, not a cofinal rate.
