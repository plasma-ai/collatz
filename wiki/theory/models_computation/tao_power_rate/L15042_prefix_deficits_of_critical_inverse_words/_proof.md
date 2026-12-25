---
name: theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words/_proof
desc: |
  Count words by an independent walk weighted at its final
  step. Use the first exit from a narrowing interval.
tags: []
sources:
  - "M. Fang and O. Zeitouni, Consistent minimal displacement of branching random walks (2010), Theorem 1 of arXiv:0912.1392v1"
  - "B. Jaffuel, The critical barrier for the survival of branching random walk with absorption (2012), Theorem 1.2, DOI 10.1214/11-AIHP453"
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words/_proof

***

For [[theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words/_index|L15042]]
## A weighted ordinary walk

Give bit one to $z\mapsto(2z-1)/3$ and bit zero to doubling.
For $r>0$ ones at times $S_i$ through date $j$, legality
means $\nu_3(y-\sum_{i=1}^r3^{i-1}2^{-S_i})=r$.
Indeed this says the final value is a unit and the forward
formulas preserve units. Thus two lifts out of $2\cdot3^r$
invertible classes modulo $3^{r+1}$ work. For $r=0$ all
roots work. In both cases the probability for the word is

$$
            3^{-r}=p^r(1-p)^{j-r}\exp(\ell D_j)
$$

by the defining equation for $p$. Summing gives the expected
number of qualifying words as an expectation under independent
bits with bias $p$ and the displayed weight. At horizon $n$
the first $n+1$ trits decide the event.

## Confinement

In this independent walk the increments of $D_j$ are centered
and bounded, with variance $v=p(1-p)$. Put $h=n^{1/3}$.
For continuous functions $u<g$ on $[0,T]$, $0<T\le1$, the
probability that $D_i/h$ stays between $u(i/n)$ and $g(i/n)$
for $0\le i\le j\le nT$ is at most

$$
     \exp\left(-\ell c h\int_0^{j/n}(g-u)^{-2}\,ds+o(h)\right)
$$

uniformly in $j$. Enlarge a fixed interval of width $L$ at
both ends by $L^{2/3}$ and use a positive half period of
sine with maximum one on the enlarged interval. Its minimum
on the original interval is at least a constant times
$L^{-1/3}$. Taylor expansion for one step gives multiplier
$1-\pi^2 v/(2(L+2L^{2/3})^2)$ with absolute error $O(L^{-3})$.
The sine remains nonnegative at exit. Killing exiting paths,
dividing by the lower bound and iterating gives an upper
bound $O(L^{1/3})\exp[-m(\pi^2v/2+o(1))/L^2]$ for $m$ steps.
Use a fixed partition of time, bounding each piece by its
enclosing interval, also at the last partial piece. Every
width is comparable to $h$ and $n/h^2=h$. Refine the
partition after the limit in $n$.

## The boundary

Choose $u(0)=-d<0$ and $u'=c/(g-u)^2$. Through a fixed
$T$ with positive minimum gap, a first exit below at date
$j$ has expected prefix count at most
$\exp(-\ell dh+o(h))$ by confinement to $j-1$ and weight
at most $\exp(\ell h u(j/n))$. The expected count still
inside through $\lfloor nT\rfloor$ is at most
$\exp(\ell h(g(T)-u(T)-d)+o(h))$. Sum over the exit times.

For $g=a$ use $u(s)=a-A(1-s)^{1/3}$, $d=A-a$. Let $T$
increase to one after the probability estimate.

For $g(s)=a s^{1/3}+d$, first set $d=1$ and write $w=g-u$.
At $s>0$, $z=w/s^{1/3}$ satisfies
$3s z'=a-z-3c/z^2$. Its right hand side is at most $a-B<0$
by minimizing over $z>0$. The positive gap therefore reaches
zero in finite time. For general $d$ the gap is
$d w(s/d^3)$. Choose $d$ small, then stop at fixed $T<1$
with gap positive and below $d/2$. This gives the other
bound for sufficiently large $n$.

Apply Borel–Cantelli along countable sequences of $a$ tending
to the respective thresholds. For an infinite word with limsup
strictly below $B$, finitely many initial deviations would be
absorbed by $d n^{1/3}$ at every large horizon.
