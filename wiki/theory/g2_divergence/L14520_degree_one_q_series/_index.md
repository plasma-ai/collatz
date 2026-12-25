---
name: theory/g2_divergence/L14520_degree_one_q_series
desc: |
  Polynomial lower bounds for linear forms in values and
  derivatives of a q-series with degree-one denominator
  factors throughout Rochev's degree-one range. Includes
  the q-exponential, q-logarithm and sums of reciprocals of
  second-order recurrence terms.
tags: []
sources: []
id: L14520
statement: |
  Fix a number field K, place w, q in K with Q=abs(q)_w>1.
  Normalize by ordinary modulus and abs(p)_p=1/p. Write
  d=[K:Q_rational]/[K_w:Q_rational_under_w], H for absolute
  projective multiplicative height (scalar H(z)=H(1,z)),
  lambda=d log_Q H(q). For P(Y)=p1 Y+p0 over K, p1 nonzero,
  P(q^i) nonzero for i>=1, put f(z)=sum_(n>=0)
  z^n/product_(1<=i<=n) P(q^i). Fix m>=1 nonzero points
  a_j in K outside p0 q^(positive integers) with pairwise
  ratios outside q^Z, multiplicities s_j>=1, s=sum s_j.
  Put alpha=(2s+[p0=0])/(6s^2), beta=1/(3(s+1))+
  [p0=0]/(6(s+1)^2), Z(a,b)=sum_(i>=0)(ai+b)^(-2)/pi^2.
  If P(1) nonzero put C=Z(m+2,s+1)+Z(m+2,s+2), except
  C=5/32-289/(900pi^2)-Z(4,1) when m=2 and s_1=s_2=2.
  If P(1)=0 put C=2Z(m+1,s+1), except C=1/6-41/(36pi^2)
  when m=1,s=2. Set L=(2/3+alpha)/(2/3-beta-C).
  For lambda<L the numbers 1,f^(r)(a_j) for 0<=r<s_j
  are independent over K. For every eps>0 the absolute
  value at w of their linear form with nonzero coefficient
  vector eta over K is greater than max_i abs(eta_i)_w
  times H(eta)^(-d/(1-(lambda/L)^(1/3))-eps) for sufficiently
  large H(eta). For P=Y-1 write E=f. The same large-height
  exponent bounds distances from E(a) to K with L=12/5
  for a nonzero outside -q^(positive integers), and from
  J(a)=a E'(-a)/E(-a) with L=L0=30pi^2/(14pi^2+41)
  for a nonzero outside q^(positive integers), always
  a in K and lambda<L. Both values then lie outside K.
  With K the rationals and ordinary modulus, lambda<6/5,
  E(a) also satisfies abs(A(E(a)))>length(A)^(-1/(1-
  (5lambda/6)^(1/3))-eps) for every nonzero integer polynomial
  of degree <=2 of sufficiently large length (sum of
  absolute coefficients), with the same restrictions on a
  for E. For integral abs(q)>=2 the exponent 17 suffices.
  For nonzero integers r,t with D=r^2+4t>0 let U,V be the
  roots of X^2-rX-t in order of decreasing modulus, take
  K=Q_rational(sqrt D), w real, q=U/V. If lambda<L0,
  u_0=0, u_1 nonzero in K, u_(n+2)=r u_(n+1)+t u_n,
  k>=1 integral, b nonzero in K with abs(b)<abs(U)^k,
  then sum_(n>=1) b^n/u_(kn) lies outside K and has
  the same distance bound as J. [map: none]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T02:27:04Z
updated: 2026-12-24T02:27:04Z
---

# theory/g2_divergence/L14520_degree_one_q_series

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14520_degree_one_q_series/_proof|_proof]]: Use a rational approximation identity for consecutive
orders, divide out powers of z and cyclotomic factors,
then sort the mixed rows of a translated determinant.
A tangent to the resulting cubic gives the exponent.

***

**For a linear denominator factor, every point configuration in
Rochev's range admits a polynomial lower bound for linear forms
in the values and their derivatives.**

## Statement

Let $K$ be a number field. Normalize its absolute values by
the usual real or complex modulus and $|p|_p=1/p$. For $v$
over $v_0$ put $d_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$.
Use the maximum norm $\|\cdot\|_v$ and absolute heights
$$
 H(\eta)=\prod_v\|\eta\|_v^{d_v},\qquad H(z)=H((1,z)).
$$
Fix a place $w$ and $q\in K$ with
$Q=|q|_w>1$. Put $d=1/d_w$ and $\lambda=d\log_Q H(q)$.

Let $P(Y)=p_1Y+p_0$ over $K$, with $p_1\ne0$ and
$P(q^i)\ne0$ for every integer $i\ge1$. Define
$$
 f(z)=\sum_{n\ge0}\frac{z^n}{\prod_{i=1}^n P(q^i)}.
$$
Fix $m\ge1$ points $a_j\in K^\times$ such that
$a_j\notin p_0 q^{\mathbb Z_{>0}}$ and $a_j/a_i\notin q^{\mathbb Z}$
for $i\ne j$. Fix positive integers $s_j$, with $s=\sum_j s_j$.
Write
$$
 \alpha=\frac{2s+[p_0=0]}{6s^2},\qquad
 \beta=\frac1{3(s+1)}+\frac{[p_0=0]}{6(s+1)^2},
 \qquad Z(a,b)=\frac1{\pi^2}\sum_{i\ge0}(ai+b)^{-2}.
$$
For $P(1)\ne0$ set $C=Z(m+2,s+1)+Z(m+2,s+2)$, except
that for $m=2$ and $s_1=s_2=2$ use
$C=5/32-289/(900\pi^2)-Z(4,1)$.
For $P(1)=0$ set $C=2Z(m+1,s+1)$, except that for
$m=1$ and $s=2$ use $C=1/6-41/(36\pi^2)$.

Put
$$
 L=\frac{2/3+\alpha}{2/3-\beta-C},\qquad
 \mu(L)=\frac{d}{1-(\lambda/L)^{1/3}}\quad(\lambda<L).
$$
If $\lambda<L$, then $1$ and all $f^{(r)}(a_j)$,
$0\le r<s_j$, are linearly independent over $K$.
For each $\varepsilon>0$, every $\eta\in K^{1+s}\setminus\{0\}$
of sufficiently large height satisfies
$$
 \left|\eta_0+\sum_{j=1}^m\sum_{r=0}^{s_j-1}
 \eta_{j,r}f^{(r)}(a_j)\right|_w
 >\|\eta\|_w H(\eta)^{-\mu(L)-\varepsilon}.
$$
All thresholds can depend on the fixed data and $\varepsilon$.

**Applications.** Take $P(Y)=Y-1$, write $E_q=f$ and set
$J_q(a)=a E_q'(-a)/E_q(-a)$. Each of the following values
$\xi$ lies outside $K$ and satisfies
$|\xi-\theta|_w>H(\theta)^{-\mu(L)-\varepsilon}$ for all
$\theta\in K$ of sufficiently large height, for every
$\varepsilon>0$, when $\lambda<L$ with the indicated $L$.

- For $E_q(a)$ take $a\in K^\times$ outside $-q^{\mathbb Z_{>0}}$
  and $L=12/5$.
- For $J_q(a)$ take $a\in K^\times$ outside $q^{\mathbb Z_{>0}}$
  and $L=L_0=30\pi^2/(14\pi^2+41)$.
- For $\sum_{n\ge1} b^n/u_{kn}$ take nonzero integers $r,t$,
  $D=r^2+4t>0$, $K=\mathbb Q(\sqrt D)$ at the specified real
  embedding, $u_0=0$, $u_1\in K^\times$ and
  $u_{n+2}=r u_{n+1}+t u_n$. Let $U,V$ be the roots of
  $X^2-rX-t$ with $|U|>|V|$. Use $q=U/V$, $L=L_0$,
  $k\in\mathbb Z_{>0}$ and $b\in K^\times$ with $|b|<|U|^k$.

For $E_q(a)$ with the conditions above, rational $q,a$,
ordinary modulus and $\lambda=\log H(q)/\log|q|<6/5$,
every nonzero $A\in\mathbb Z[X]$ of degree at most two
and sufficiently large length $\mathcal L(A)$, the sum of
absolute coefficients, satisfies
$$
 |A(E_q(a))|>\mathcal L(A)^{-1/(1-(5\lambda/6)^{1/3})-\varepsilon}.
$$
In particular $E_q(a)$ has degree greater than two or is
transcendental. For integral $|q|\ge2$ the exponent $17$
suffices at large length.

## What it says

The same threshold controls independence and a power of
height. The proof uses the number of rows in a determinant
that change when the constant coefficient is varied. The
minimum cost of the unchanged rows is cubic in their number.

## What it does not give

The proof gives no common height cutoff as points, multiplicities
or the denominator factor vary. It does not cover arbitrary
degree factors or prove a frequency bound for Collatz orbits.

## What was on file and what is new

[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev's Theorem 1.1]]
gives the same degree-one threshold with an exponential of
a negative multiple of $(\log H)^{3/2}$.
[[../library/rochev_2010_q_hypergeometric_measures/theorem_1|The polynomial estimate in the 2010 note]]
uses rational data at infinity. For $p_0\ne0$ in degree
one its condition on reduced $q=q_1/q_2$ is
$\log|q_2|/\log|q_1|<1/M$, equivalently
$\lambda<M/(M-1)$ with $M=s+1+\sqrt{s(s+1)}$.
The discussion after
[[../library/rochev_2011_finite_place_measures/theorem_1|Theorem 1 of the shorter 2011 note]]
also points out that the polynomial method extends to
general fields and places.

For $P(Y)=Y-1$, $m=s=1$, the 2010 threshold is
$(2+\sqrt2)/(1+\sqrt2)=\sqrt2$. At the real place
$q=5/2$, $a=1$ gives $3/2<\log 5/\log(5/2)<2$,
since $(5/2)^3<5^2$ and $(5/2)^2>5$. Thus $E_{5/2}(1)$
is within the present polynomial range $12/5$ and outside
the 2010 range. The present estimate need not give the
better exponent where both apply.

[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_index|L14482]]
gives a polynomial bound for one Tschakaloff value at a finite
place with rational data. The present determinant starts at
index zero and allows $p_0\ne0$,
several points and derivatives.

**The search behind this comparison.** The claim ledger and
nearby cards were checked for Rochev, Tschakaloff, Hankel
determinants and the $q$-exponential and $q$-logarithm.
The comparison is confined to the corpus.

## Standing

Proved at tier 0. Working notes supplied the statement and
the Taylor expansion. A separate GPT-family reader examined
the proposed proof and gave a sorting argument for the mixed
rows. That reading was separate from the card author.
Independence from the writer of the working notes is
unverified. The card author derived the argument below,
including the consecutive orders, signed allocations for the
two exceptional factors and the uniform quadratic estimate.
No verification record is filed.

**Dependency roles.** The three sources and the one-point
claims above supply comparisons. The proof derives
the determinant estimates directly, including the factors
used in Rochev's argument.

## How to verify

In the [proof](_proof.md) check the degree of the rational
approximation identity in Section 1, the index restrictions
in Sections 2 and 3 and both signed allocations in Section 3.
Compare the product formula in Section 4 with the mixed
coefficient estimate in Section 5. Check the field dependence
for quadratic roots in Section 6.

## Roadmap

The polynomial bound leaves the parameter dependence of the
cutoff open. The
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|comparison of point counts and thresholds]]
explains the separate difficulty with longer periodic schedules.
