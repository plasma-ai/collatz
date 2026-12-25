---
name: theory/g2_divergence/L14513_bilateral_hankel_determinants
desc: |
  A one-point Tschakaloff value lies outside the base number
  field for lambda below 3.054719 and has a polynomial
  approximation bound there. For rational data the method
  excludes degree at most three below 1.01823. On each
  fixed arithmetic ramp the eventual exponent is 5.3801.
tags: []
sources: []
id: L14513
statement: |
  Let K be a number field, w a place, q,alpha nonzero in K,
  Q=abs(q)_w>1, d=degree of K over the rationals divided by
  the local degree at w. Use absolute values extending the
  usual rational ones (complex modulus, abs(p)_p=1/p) and absolute
  multiplicative height H. Put lambda=d log_Q H(q) and
  theta=sum_(i>=0) alpha^i q^(-i(i+1)/2) in K_w. For tau,c>=0,
  tau+2c<=1, b=tau+c<1 set h=(1-tau)/2,
  Z=sum_(i>=0)(3i+2)^(-2)/(6 sum_(i>=1)i^(-2)),
  D=1/6+2h^2+cb^2/4, R=D-h^2+(h-c)^3/3-(1+c)^3 Z-1/54+c^3/6.
  On [0,1] set F(u)=0 for u<b and otherwise
  F(u)=D-((2-tau)^3-(2u-tau)^3)/12+(u^2(u-b)-u c^2)/2.
  If lambda R<F(1), theta is outside K and there exist real E,S
  with E>lambda R, S>0 and E-S(1-u)<=F(u) on [0,1]. For every such
  line and eps>0, abs(theta-eta)_w>H(eta)^(-dS/(E-lambda R)-eps)
  for all eta in K of sufficiently large height. At K rational
  and w=p also abs(r theta-a)_p>max(abs(a),r)^(-S/(E-lambda R)-eps)
  for all integers a,r with r>0 of sufficiently large pair size.
  At (tau,c)=(.287,.052), F(1)/R>3.054719.
  Over the rationals, if E>3 lambda R with the same line
  conditions, theta has no degree <=3 over the rationals. Set
  mu_j=S/(E-j lambda R). For every eps>0, j=1,2,3 and algebraic eta
  of degree j in the local algebraic closure, abs(theta-eta)_w
  is at least a positive constant times H(eta)^(-j(mu_j+eps)),
  uniformly in eta. For every eps>0, each nonzero polynomial A
  in Z[X] of degree <=3 with sufficiently large sum L of absolute coefficients
  satisfies abs(A(theta))_w>L^(-mu_3-e-eps) with e=1 at infinity
  and e=2 otherwise. For lambda<1.01823 such a line exists
  at (tau,c)=(.287,.052).
  At lambda=1, exponents 580 for root height and 195 at infinity
  or 196 at finite places for polynomial length suffice at large
  height or length. For shortcut T(x)=x/2 on even x, (3x+1)/2
  on odd x in Z_2, the unique start xi with any fixed finite
  parity prefix followed by 1^(D0+gj) 0^G for j=0,1,... and
  fixed integers D0,g,G>=1 is irrational and satisfies
  v_2(r xi-a)<5.3801 log_2 max(abs(a),r) for all integer a,r
  with r>0 of sufficiently large pair size. Thresholds may
  depend on all fixed data. [map: shortcut T on Z_2]
status: proved
tier: 0
depends_on: [L30]
created: 2026-12-24T01:19:52Z
updated: 2026-12-24T01:20:01Z
---

# theory/g2_divergence/L14513_bilateral_hankel_determinants

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14513_bilateral_hankel_determinants/_proof|_proof]]: Filter a bilateral sequence before taking a Hankel
determinant. Divide by powers of z and cyclotomic factors.
Control every translated coefficient by an assignment
inequality and apply the product formula to one evaluation
or to a product over conjugates.

[[theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence/_index|evidence/]]: Enclose the one-point series constant and verify three supporting
lines. Test the bilateral recurrence and column powers, then
minimize the Taylor costs over all permutations through order six.

***

**A Hankel determinant using negative indices gives a polynomial
approximation bound for one Tschakaloff value when
$\lambda<3.054719$.**

## Statement

Fix a number field $K$, a place $w$ of $K$ and $q,\alpha\in K^\times$
with $Q=|q|_w>1$. Each place $v$ extends the usual modulus or
$|p|_p=1/p$ on the rationals. Write $\kappa=[K:\mathbb Q]$ and
$\kappa_v=[K_v:\mathbb Q_{v_0}]$ for $v$ over $v_0$. Set
$$
\begin{aligned}
 H(x)&=\prod_v\max(1,|x|_v)^{\kappa_v/\kappa},
 &d&=\kappa/\kappa_w,\\
 \lambda&=d\log_Q H(q),
 &\theta&=\sum_{i\ge0}\alpha^i q^{-i(i+1)/2}\in K_w .
\end{aligned}
$$
This is absolute multiplicative height, computed in any
number field containing its argument. On the rationals it
is the maximum absolute reduced numerator or denominator.

Choose $\tau,c\ge0$ with $\tau+2c\le1$, $b=\tau+c<1$.
Put $h=(1-\tau)/2$ and
$$
\begin{aligned}
 Z&=\frac{\sum_{i\ge0}(3i+2)^{-2}}{6\sum_{i\ge1}i^{-2}},
 &D&=\frac16+2h^2+\frac{cb^2}4,\\
 R&=D-h^2+\frac{(h-c)^3}3-(1+c)^3 Z-\frac1{54}+\frac{c^3}6 .
\end{aligned}
$$
Set $F(u)=0$ for $0\le u<b$. For $b\le u\le1$ set
$$
 F(u)=D-\frac{(2-\tau)^3-(2u-\tau)^3}{12}
       +\frac{u^2(u-b)-uc^2}{2}.
$$

**Field bound.** If $\lambda R<F(1)$, then $\theta\notin K$
and there exists a line
$$
 E-S(1-u)\le F(u)\quad(0\le u\le1),\qquad S>0,\quad E>\lambda R .
$$
For each such line and every $\varepsilon>0$,
$$
 |\theta-\eta|_w>H(\eta)^{-dS/(E-\lambda R)-\varepsilon}
$$
for all $\eta\in K$ of sufficiently large height. With
$K=\mathbb Q$, $w=p$ prime, the bound also holds with left
side $|r\theta-a|_p$ and height $H_*=\max(|a|,r)$ for
integers $a,r$ with $r>0$ and $H_*$ sufficiently large.
The pair need not be reduced. At $(\tau,c)=(0.287,0.052)$,
$F(1)/R>3.054719$.

**Degrees through three.** Take $K=\mathbb Q$ and a line
as above with $E>3\lambda R$. At $(\tau,c)=(0.287,0.052)$
this is possible whenever $\lambda<1.01823$.
Then $\theta$ is transcendental or has
degree at least four over $\mathbb Q$. Put
$\mu_j=S/(E-j\lambda R)$ for $1\le j\le3$. For every
$\varepsilon>0$, uniformly over roots $\eta$ of degree $j$
over $\mathbb Q$ in an algebraic closure of $\mathbb Q_w$,
$$
 |\theta-\eta|_w\gg_\varepsilon H(\eta)^{-j(\mu_j+\varepsilon)}.
$$
For every $\varepsilon>0$ and every nonzero $A\in\mathbb Z[X]$
of degree at most three
with sufficiently large length $\mathcal L(A)$, the sum
of the absolute values of its coefficients,
$$
 |A(\theta)|_w>\mathcal L(A)^{-\mu_3-e_w-\varepsilon},
 \qquad e_\infty=1,\qquad e_p=2 .
$$
At $\lambda=1$ one can take exponent $580$ for root height,
$195$ for length at infinity and $196$ for length at a finite
place, all for sufficiently large height or length. This
includes every integer $|q|\ge2$ at infinity.

**Parity application.** On $\mathbb Z_2$ let $T(x)=x/2$ for
even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For any fixed finite
binary word $v$ and integers $D_0,g,G\ge1$, the unique $\xi$
with successive departure parities
$$
 v\prod_{j\ge0}1^{D_0+gj}0^G
$$
is irrational and satisfies $v_2(r\xi-a)<5.3801\log_2 H_*$
for all sufficiently large pairs as above, with $v_2(2)=1$.
All thresholds and implied constants can depend on the
fixed data of their assertions.

## What it says

The choice of determinant for excluding degree three differs
from the one giving the ramp exponent. On each fixed ramp,
a rational of odd denominator matching $k$ initial parities
requires log height greater than $k/5.3801$ in base two
for all sufficiently large $k$.

## What it does not give

At $q=3/2$ and $w=2$, $\lambda=\log_2 3$ exceeds the stated
cubic range. The ramp result gives no common height cutoff
as the schedule varies and no bound for arbitrary schedules
as in the open
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|upper odd density problem]].

## What was on file and what is new

For $P(y)=y$ at one point without derivatives,
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev (2011), Theorem 1.1]]
has threshold $F(1)/R$ at $\tau=c=0$ and a bound with
$(\log H)^{3/2}$ in the exponent.
[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_index|L14482]]
gives a polynomial bound for rational data at finite places
using nonnegative starting indices, with eventual exponent
$5.53981$ on these ramps. Here the recurrence runs across
index zero. A difference operator applied before forming
the matrix changes both its cyclotomic factors and its
Taylor estimates. This raises the field threshold above three
and lowers the eventual ramp exponent.
[[theory/g2_divergence/L14483_linear_ramp_prefix_bound/_index|L14483]]
gives an all-heights estimate for positive integer starts
for the specific runs of lengths
$1,2,\ldots$ with one even step between runs.

**The search behind "new".** The ledger and nearby claims
were checked for Tschakaloff values, Hankel determinants,
ramp bounds and the two numerical thresholds. This comparison
is confined to the corpus.

## Standing

Proved at tier 0. Working notes supplied the statements,
bilateral construction and parameters. Separate GPT-family readers
examined the order, height and degree arguments. A Fable
reader independently examined the original source. These
readings were separate from the card author. Independence
from the writers of the notes is unverified. The proof counts
both difference operators, bounds the shifts and keeps them
fixed across both orders. The card author derived the
one-point argument below, including the assignment inequalities,
the one-sided estimate at the cutoff and the product over
conjugates. No verification record is filed.

**Dependency roles.** The tier 1
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]]
identifies prescribed shortcut parities with a unique start
and finite parity agreement with binary congruence in the
application. The proof derives the determinant and height
bounds directly. Rochev's theorem and L14482 give context.

## How to verify

Check the two consecutive orders in Section 2 of the
[proof](_proof.md), the factors in Sections 3 and 4 and
the assignment inequalities in Section 5. Sections 6 to 8
track the local degrees and the polynomial length. Section 9
gives rational comparisons to replay with the
[exact checks](evidence/_index.md).

## Roadmap

The one-point bound leaves open how to control the height
threshold as the prescribed gaps change. The
[[research/g2_divergence/growth_ceiling_l984/_index|growth ceiling survey]]
describes the wider orbit question.
