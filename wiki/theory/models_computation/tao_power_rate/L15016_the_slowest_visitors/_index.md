---
name: theory/models_computation/tao_power_rate/L15016_the_slowest_visitors
desc: |
  Interpolate between a count at a prescribed time and the
  number of late visitors. An upper bound in one class at each
  scale limits the longest visits in all classes.
tags: []
sources:
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 and Theorem 2.2"
id: L15016
statement: |
  On positive integers use T(2v)=v and T(2v+1)=3v+2. Let t(x)
  be the time to first reach 1, zero at 1, infinite on a miss.
  Let V={x:t(x)<infinity}, D=limsup_{x in V, x to infinity}
  t(x)/ln x. Put mu=2/ln(4/3), f(p)=H_2(p)-p log_2 3 with
  binary entropy H_2, p_* the root of f in (1/2,1),
  Gamma=1/(ln 2-p_* ln 3), xi(a)=a ln(2) f((ln 2-1/a)/ln 3).
  For c>mu put N_X(c)=#{x<=X in V:t(x)>=c ln X} and
  F(c)=limsup_{X to infinity} ln(1+N_X(c))/ln X.
  For any function M(X)>=1 with ln M(X)=o(ln X), define F_M
  by using the least count in one class modulo any integer
  1<=m<=M(X) at each X. For mu<a<Gamma, a<c<b<=D, b finite,
  (b-a) F_M(c)>=(b-c) xi(a)+(c-a) F(b).
  At every continuity point of F, F_M(c)=F(c).
  For any positive integer K(X)=X^o(1), let L(X) be the least
  over these classes of the K(X)-th largest time t(x) for x<=X
  in V in that class, counting ties and using zero for a missing
  entry. Then limsup L(X)/ln X=D=inf{c>mu:F_M(c)=0}, where
  the infimum of the empty set is infinity.
  For mu<a<min(c,Gamma), F_M(c)<xi(a) implies
  D<=c+(c-a) F_M(c)/(xi(a)-F_M(c)).
  D=infinity iff F_M(c)=1 for all c>mu. If F_M(c)=xi(c)
  at some mu<c<Gamma, then D<=c-xi(c)/xi'(c).
  Equality F_M(c)=xi(c) along a sequence increasing to Gamma,
  or F_M(Gamma)=0, implies D=Gamma.
  If V omits any start, adding misses to all the counts gives
  exponent one for every c>mu even after minimizing.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14179]
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:19:54Z
---

# theory/models_computation/tao_power_rate/L15016_the_slowest_visitors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_proof|_proof]]: Send many starts to each slow visitor at one common date.
The targets then separate the counts.

***

**A late visitor generates more late visitors, many in every
class of small modulus.**

## Statement

Let $V$ be the set of visitors to $1$, with first visit times
$t(x)$. Let $D$ be the limit superior of $t(x)/\ln x$ on
$V$. Count the visitors up to $X$ with $t(x)\ge c\ln X$.
Write $F(c)$ for the upper logarithmic exponent of this count,
using $\ln(1+\text{count})/\ln X$. For $1\le M(X)=X^{o(1)}$,
write $F_M(c)$ for the exponent after taking the minimum count
at each $X$ over the classes modulo $m\le M(X)$.

With $\mu,\Gamma,\xi$ as in the statement, take
$\mu<a<\Gamma$, $a<c<b\le D$ and $b$ finite. Then

$$
 F_M(c)\ge\frac{b-c}{b-a}\xi(a)+\frac{c-a}{b-a}F(b).
$$

One can recover $D$ from the largest times even after
discarding $K(X)-1$ visitors per class for any positive
integer $K(X)=X^{o(1)}$. Take the least remaining maximum
over the classes, divide by $\ln X$ and take the limit
superior. This gives $D$.

If $F_M(c)<\xi(a)$, the right side bounds $D$ by

$$
 c+\frac{(c-a)F_M(c)}{\xi(a)-F_M(c)}.
$$

Thus $F_M(\Gamma)=0$ would give $D=\Gamma$, the prediction
of Lagarias and Weiss. This is a sufficient condition. The
count may be nonzero even at exponent zero.

## Standing

Proved, tier 0. The proof uses the common first visit date and
lower bound on $D$ in [[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]].
The title of the corresponding result in the paper is
“Interpolation of late arrival counts”. The upper bound on $D$
is conditional on an upper estimate for the count. The argument
does not establish that estimate.

## How to verify

Check the threshold using $X=4YR$, the disjointness at the
common date and the passage to $b=D$ when $F(D)=0$. The
argument for misses uses a single target.

## Roadmap

- [x] Transfer exponents from all visitors to the least count.
- [ ] Bound the count at the limiting time ratio.
