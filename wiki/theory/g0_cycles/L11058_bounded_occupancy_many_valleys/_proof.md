---
name: theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_proof
desc: "An expanding sequence of AB pairs followed by a contracting A run has bounded reciprocal mass but arbitrarily many valleys."
tags: []
sources: []
created: 2026-10-28T23:40:00Z
updated: 2026-10-28T23:40:00Z
---

# theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_proof

Write the literal maps as

$$
A(S)=\lambda S+q/r,\qquad B(S)=\kappa S+Q/R,
$$

where $p=3^{27}$, $r=2^{43}$, $q=265188496472939$,
$P=3p$, $R=2r$, $Q=660012150190657$, $\lambda=p/r$ and
$\kappa=P/R$. Direct integer comparisons give
$0<\lambda<1<\rho=\lambda\kappa$ and $\kappa>1$.
Put

$$
f=\frac q{r-p}>0,\qquad
c=\frac{\kappa q/r+Q/R}{\rho-1}>0.
$$

Then $A(S)=f+\lambda(S-f)$ and
$B(A(S))=\rho(S+c)-c$.

## Exact closure and minimum

For $k\ge1$, the least positive odd $d_0$ with
$\rho^k\lambda^{d_0}<1$ exists because $\lambda<1$.
Set $d=d_0+2$. The word $(AB)^kA^d$ has odd length $J=2k+d$ and
total slope $\Lambda=\rho^k\lambda^d$. Minimality gives

$$
\lambda^4\le\Lambda<\lambda^2.                       \tag{1}
$$

For the lower bound when $d_0>1$, use
$\rho^k\lambda^{d_0-2}\ge1$. When $d_0=1$, use
$\rho^k\lambda^3>\lambda^4$.

The starting boundary value $z$, just before the first A, solves
$z=A^d((B\circ A)^k(z))$. Hence

$$
z=\frac{f+\Lambda c-(f+c)\lambda^d}{1-\Lambda},
\qquad
z-f=\frac{\Lambda(f+c)(1-\rho^{-k})}{1-\Lambda}>0.    \tag{2}
$$

The boundaries before each A of the AB pairs are
$V_j=\rho^j(z+c)-c$, increasing in $j$. Their intermediate values
$A(V_j)$ decrease from $V_j$ and then increase under B to $V_{j+1}$.
The final A run decreases strictly from $V_k$ to $z$. Therefore the cyclic
boundary sequence has exactly $k$ strict local minima, one after each A
of an AB pair. Its global minimum is

$$
s=A(z)=f+\lambda(z-f).                                \tag{3}
$$

These are the literal blocks of
[[theory/g0_cycles/L2729_one_exception_s_conductor/_proof|L2729's reflected full-U construction]].
Odd J makes the concatenation antiperiodic in U. Each block has the same
legal positive physical exponent paths as that construction. The full
physical slope is $\Lambda^2<1$ and all its unit forcing terms are positive,
so its unique closed rational physical phases are positive. Their paired
S boundary recurrence is the one just solved. Thus this is a positive
rational full-U source. No ordinary-S admission is used.

## Uniform reciprocal bound

On the expanding part $V_j\ge\rho^j z\ge\rho^j s$ and
$A(V_j)\ge\lambda V_j$. Its contribution to O is at most

$$
\frac{1+\lambda^{-1}}{1-\rho^{-1}}.
$$

A value $h$ steps before $z$ on the final A run is
$f+(z-f)\lambda^{-h}$. Since $z\ge s>f$, summing a larger infinite
geometric series bounds that part by
$[s/(s-f)]/(1-\lambda)$. Consequently

$$
O\le\frac{1+\lambda^{-1}}{1-\rho^{-1}}
       +\frac{s}{(s-f)(1-\lambda)}.                  \tag{4}
$$

The remaining factor is bounded uniformly. From (1)-(3),

$$
s\le M:=\frac{f+\lambda^2c}{1-\lambda^2},\qquad
s-f\ge\beta:=
\frac{\lambda^5(f+c)(1-\rho^{-1})}{1-\lambda^4}>0.
$$

Substituting $s/(s-f)\le M/\beta$ in (4) gives a constant independent
of k. The valley count k is unbounded, proving the assertion.

The family lives on the rational full-U domain. Its conclusion neither
supplies an ordinary competing cycle nor rules out a theorem that uses
the additional ordinary S conductor. In particular, a weighted-valley
estimate requires its own bridge before an unweighted few-minima result
can be applied.
