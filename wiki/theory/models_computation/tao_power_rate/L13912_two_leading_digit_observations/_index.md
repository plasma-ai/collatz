---
name: theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations
desc: |
  Read the second leading digit at two consecutive odd
  returns chosen from the first seven input bits. Their
  frequency difference gives the escape density at late
  dates and a normal transition at earlier dates.
tags: []
sources: []
id: L13912
statement: |
  For positive integer y let Z_0 be its odd part and
  Z_(i+1) the odd part of 3Z_i+1. Write M for binary
  mantissa in [1,2), B(z)=[M(z)>=3/2]. Put a=floor(64M(y)).
  For integer n>=0 let h be the first in 0..52 with
  floor(64M(3^(n+h)a))=64. It exists. Set N=n+h,
  U=B(Z_N), V=B(Z_(N+1)). If U=1 or if V=0 with Z_(N+1)>1,
  a nontrivial cycle has already repeated an odd site.
  On a fixed input escape is equivalent to reading 01
  for every n, and entry to an extra cycle to some U=1.
  For y uniform in [2^b,2^(b+1)), all or only odd, set
  beta=2-log_2 3, A=Phi((beta n-b)/sqrt(2b/beta)).
  Let e be the escape density, r the density reaching one,
  D=sum_C d_C(2-H_C/J_C) over extra cycles with basin
  densities d_C, shortcut periods H_C and odd periods J_C.
  As integer b tends to infinity, uniformly in n>=0,
  E U=A D+o(1), E(V-U)=1-A+A e+o(1), and the probability
  of three zero bits starting at N is A r+o(1).
  The total variation between the laws of Z_N and Z_(N+1)
  equals E(V-U)+o(1). In particular liminf E V <= 1/2 at
  n=floor(b/beta) iff all positive integers reach one.
  [map: positive shortcut T and its odd returns]
status: proved
tier: 0
depends_on: [L13778, L13817, L13889, L13897]
created: 2026-12-16T10:03:12Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_proof|_proof]]: Align the initial mantissa, bound the product
before a repeat and separate arrivals by cycle phase.

[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence/_index|evidence/]]: Check the product divided by the last mantissa
below the second cutoff of L13889.

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Start at
$Z_0=\operatorname{odd}(y)$ and put $Z_{i+1}=\operatorname{odd}(3Z_i+1)$,
where $\operatorname{odd}$ strips all powers of two. Write
$M(z)=z/2^{\lfloor\log_2 z\rfloor}$ and $B(z)=[M(z)\ge3/2]$.
Thus $B$ reads the second digit from the left in binary, zero at one.

## A fixed start

Take $a=\lfloor64M(y)\rfloor$, the first seven binary digits
with zeros appended if needed. For any integer $n\ge0$ take the
first $0\le h\le52$ such that the first seven digits of $3^{n+h}a$
are $1000000$. Such an $h$ always exists. Use this same shift for
all observations. Put
$$
 N=n+h,\qquad U=B(Z_N),\qquad V=B(Z_{N+1}),\qquad W=B(Z_{N+2}).
$$
If $U=1$, two sites among $Z_0,\ldots,Z_{N-1}$ agree on an
extra cycle. If $V=0$ with $Z_{N+1}>1$, two sites among
$Z_0,\ldots,Z_N$ agree on an extra cycle. Here an extra cycle
is any positive cycle other than the one through 1.

* Escape is equivalent to $UV=01$ at every base date $n$.
* Eventual entry to an extra cycle is equivalent to $U=1$
  at some base date.
* The triple $UVW$ is $000$ exactly when $Z_{N+1}=1$.

A single $01$ does not certify escape. At $y=19,n=0$ the shift
is 3 and the observations start at $17,13$ on the way to 1.

## Uniform starts

Let $y$ be uniform on the integers of $[2^b,2^{b+1})$, or on
the odd integers there. Set
$$
 \beta=2-\log_2 3,\qquad
 A=\Phi\left(\frac{\beta n-b}{\sqrt{2b/\beta}}\right),
 \qquad D=\sum_{C\ {\rm extra}} d_C(2-H_C/J_C).
$$
Here $\Phi$ is the standard normal distribution function,
$H_C,J_C$ are the least shortcut and odd periods, and $d_C$
is the natural density of the basin among all positive integers.
Write $e$ for the density of escape and $r$ for the density
reaching one. As integer $b\to\infty$, uniformly over all
integers $n\ge0$ chosen before the draw,
$$
 \begin{aligned}
 \mathbb E U &= A D+o(1),\\
 \mathbb E(V-U) &= 1-A+Ae+o(1),\\
 \Pr(UVW=000) &= A r+o(1),\\
 {\rm TV}(\mathcal L(Z_N),\mathcal L(Z_{N+1}))
     &=\mathbb E(V-U)+o(1).
 \end{aligned}
$$
Total variation is the supremum over events. In particular the
single digit attains it up to $o(1)$. At $n=5b$ the difference
of the two means tends to $e$. At $n=\lfloor b/\beta\rfloor$,
$\liminf\mathbb E V\le1/2$ is equivalent to convergence of all
positive starts. The upper bound is open.

Compare [[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
for low digits at a fixed shortcut date.

## Roadmap

The critical-date upper bound on the lower limit of the mean
would decide convergence. The digit comparison leaves it open.
