---
name: theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_proof
desc: |
  Send many starts to each slow visitor at one common date.
  The targets then separate the counts.
tags: []
sources:
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 and Theorem 2.2"
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:19:54Z
---

# theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_proof

***

For [[theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_index|L15016]]
## Distinct targets

If $3\nmid y$, set $w(y)=y$. Otherwise write $y=2^ku$ with
$u$ odd and use

$$
 w(y)=2^k(3u+1)=2^{k+1}T(u).
$$

This is prime to three. After $k+1$ steps the two paths agree,
and since $u\ge3$ neither has reached $1$ before then. In
particular $t(w(y))=t(y)$ and $y\le w(y)\le4y$.
A fixed $k$ and $w=3y+2^k$ determine $y$. Thus the multiplicity
for $y\le Y$ is at most $2+\lfloor\log_2Y\rfloor$.

## Counting at a common date

First let $b<D$. Take $Y\to\infty$ with $N_Y(b)>0$ and
$\ln N_Y(b)/\ln Y\to F(b)$. This is possible even for
$F(b)=0$ since there are arbitrarily large visitors $Y$
with $t(Y)>b\ln Y$. Set

$$
 R=4^{-c/(c-a)}Y^{(b-c)/(c-a)},\qquad X=4YR.
$$

Then $a\ln R+b\ln Y=c\ln X$, $R\to\infty$ and $M(X)=R^{o(1)}$.
Apply [[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
with this ratio and the bound $M(X)$ viewed as a function
of $R$. For every distinct $w=w(y)$ from the count at $Y$,
there are at least $R^{\xi(a)-o(1)}$ starts up to $Rw\le X$
in each allowed class first reaching $w$ at time
$h=\lceil a\ln R\rceil$. The estimate is uniform in $w$ and the
class. Since $t(w)\ge b\ln Y$, we have $w>2$ for large $Y$.
An earlier visit to $1$ would preclude reaching $w$. Thus
$t(x)=h+t(w)\ge c\ln X$. The target is $T^h x$, so two targets
cannot count the same start. Even the least count at $X$
is therefore at least

$$
 \frac{N_Y(b) R^{\xi(a)-o(1)}}{2+\lfloor\log_2Y\rfloor}.
$$

Divide logarithms by $\ln X$. The factors on the right give
$\frac{c-a}{b-a}F(b)$ and $\frac{b-c}{b-a}\xi(a)$ respectively.
If $b=D<\infty$ and $F(b)>0$, the proof applies verbatim.
For $b=D$ and $F(b)=0$ take $c<b'<b$, omit the nonnegative
term involving $F(b')$ and let $b'\uparrow b$.

## Upper bounds

For $c<D$ let $b\downarrow c$ with $a$ fixed. This gives
$F(c+)\le F_M(c)\le F(c)$, since $F$ is nonincreasing.
The same comparison holds at and above $D$, where $F(c+)=0$.

For $\mu<c<D$ the inequality with $a<c<b<D$ gives $F_M(c)>0$.
At arbitrarily large $X$ the least count is at least $X^\eta$
for some $\eta>0$, hence exceeds $K(X)$. At those scales
$L(X)\ge c\ln X$. For $c>D$ there is eventually no visitor
with time at least $c\ln X$. These two implications give both
the rank formula and the identity for the infimum.

If $F_M(c)<\xi(a)$ and $D>c$, omit the term involving $F(b)$
and solve for every $c<b<D$. This gives the stated upper
bound on $D$. When $D\le c$ the conclusion already holds.
Since $\xi(\mu)=1$, $F_M(c)<1$ for any $c>\mu$ implies
$D<\infty$ by taking $a$ near $\mu$. If $D<\infty$, $F_M(c)=0$
for $c>D$.

With $p=(\ln 2-1/a)/\ln 3$, differentiation gives

$$
 \xi'(\mu)=0,\qquad
 \xi''(a)=-1/(a^3(\ln 3)^2p(1-p)).
$$

Thus $\xi'$ is negative and finite up to and including $\Gamma$
from the right of $\mu$. If $F_M(c)=\xi(c)$ in the interior,
let $a\uparrow c$ to get $D\le c-\xi(c)/\xi'(c)$. Since
$\xi(\Gamma)=0$ and $D\ge\Gamma$ by L14179, this proves the
sequence assertion. For $F_M(\Gamma)=0$ apply the upper bound
directly at $c=\Gamma$.

## Misses

If $y$ misses $1$, so does $w(y)$. Every predecessor of this
fixed target misses. For any $\mu<a<\Gamma$, L14179 at ratio
$X/w(y)$ gives at least $X^{\xi(a)-o(1)}$ such starts in
every allowed class. With misses included each of them counts
at every threshold $c\ln X$. Let $a\downarrow\mu$ and use the
trivial upper bound $X$.
