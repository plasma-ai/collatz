---
name: theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums
desc: |
  A sum over decreasing exponents recovers the density of
  each cyclic basin. At any single duration only the cycle
  through one contributes on the square root scale.
tags: []
sources: []
id: L14521
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on the positive integers.
  For integers n>=1 and h, take all integer strings
  h>e_1>...>e_n=0. Put P=sum_i 3^(i-1) 2^e_i. Let a be the
  odd integer in (0,2*3^n) with 2^h a=P mod 3^n, and put
  x=(2^h a-P)/3^n. Then x is a positive odd integer.
  Sum 1/x for n(2^h a-P)<P to obtain V_n(h), and restrict
  to a=y to obtain V_(n,y)(h). The latter vanishes unless
  y is periodic. For each positive cycle C write k_C for
  its odd count, beta_C for its length divided by k_C and
  d_C for its natural basin density. Write c=ln(4/3)/2,
  rho=d_{1,2}. As n tends to infinity the measures placing
  mass V_n(h)/n at h/n converge weakly to c times the sum
  over C of d_C times the uniform law on [beta_C,2], with
  a point mass for beta_C=2. For a fixed odd y on C the
  restricted limit is the C term divided by k_C. Both
  limits hold also for h<=3n. The mass for h<=2n tends to
  c(sum_C d_C-rho/2). Uniformly in h, V_n(h)/sqrt(n) equals
  c rho K((h-2n)/sqrt(n))+o(1), with
  K(s)=integral from 0 to 1 of exp(-s^2/(4u))/sqrt(4 pi u) du.
  The same local limit holds retaining just a=1 without the
  inequality. If R_n is the latter sum at h=2n and R_0=1,
  sqrt(pi/n) R_n and 2 sqrt(pi n) (R_n-R_(n-1)) both tend
  to c rho. Either limit equals c exactly when all starts
  reach one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13784, L14132, L14169]
created: 2026-12-24T03:24:56Z
updated: 2026-12-24T03:24:56Z
---

# theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_proof|_proof]]: Sum the first visit recurrence over one point per cycle.
A completed circuit shifts the remaining durations. The
shifts agree at one and separate on any other cycle.

***

Use $T(2v)=v$ and $T(2v+1)=3v+2$. If positive cycles besides
$1,2$ exist, the number of odd sites on each is more than half
its length. In the limit below the cycle through one gives an
atom. The other cycles contribute uniform measures on intervals.

## Finite sums

For integers $n\ge1,h$ take the strings of integers
$h>e_1>\cdots>e_n=0$. Put

$$
 P(e)=\sum_{i=1}^n3^{i-1}2^{e_i},\qquad
 x=\frac{2^h a-P(e)}{3^n},
$$

where $a$ is the unique odd number in $(0,2\cdot3^n)$ with
$2^ha\equiv P(e)\pmod{3^n}$. Then $x$ is positive and odd.
For $y$ positive and odd define

$$
 V_{n,y}(h)=\sum_{\substack{e,\ a=y\\n(2^ha-P(e))<P(e)}}\frac1x,
 \qquad V_n(h)=\sum_y V_{n,y}(h).
$$

At any depth $n$ a positive contribution requires $y$ to
be periodic. The real inequality forces a repeated odd departure.

## Distribution of the duration

For each cycle $C$ let $k_C$ count its odd sites, let $\beta_C$
be its length divided by $k_C$, and let $d_C$ be the natural
density of its basin. Put $\rho=d_{\{1,2\}}$ and
$\kappa=\tfrac12\ln(4/3)$. Write $\nu_C$ for the uniform
probability on $[\beta_C,2]$, taking the point mass at 2 for
the cycle through one. As $n\to\infty$,

$$
 \frac1n\sum_{h\in\mathbb Z}V_n(h)\delta_{h/n}
 \ \Longrightarrow\ \kappa\sum_C d_C\nu_C .
$$

For $V_{n,y}$ with $y$ on $C$ the limit is
$\kappa d_C\nu_C/k_C$. Both statements hold also with
$h\le3n$. At the endpoint with a possible atom,

$$
 \lim_{n\to\infty}\frac1n\sum_{h\le2n}V_n(h)
   =\kappa\left(\sum_C d_C-\frac{\rho}{2}\right).
$$

The sum of all basin densities is the density of bounded
orbits by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
In particular the two totals through $2n$ and $3n$ determine
the densities of visits to one, of visits to other cycles
and of escape.

Uniformly in $h$,

$$
 \frac{V_n(h)}{\sqrt n}
 =\kappa\rho K\left(\frac{h-2n}{\sqrt n}\right)+o(1),
 \qquad K(s)=\int_0^1\frac{e^{-s^2/(4u)}}{\sqrt{4\pi u}}\,du .
$$

The same formula holds for the sum over all strings with $a=1$,
omitting the inequality. At $h=2n$ this means taking

$$
 R_n=\sum_{\substack{2n>e_1>\cdots>e_n=0\\
                  P(e)\equiv4^n\bmod 3^n}}\frac{3^n}{4^n-P(e)} .
$$

With $R_0=1$ we have

$$
 \sqrt{\pi/n}\,R_n\longrightarrow\kappa\rho,\qquad
 2\sqrt{\pi n}\,(R_n-R_{n-1})\longrightarrow\kappa\rho.
$$

Either limit equals $\kappa$ if and only if all starts visit
one. These identities do not evaluate $\rho$.

## Related results

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
gives the difference formula at one. Summation gives the
first formula for $R_n$ as well. The law over all $h$ includes
the contributions of other cycles, even if there are infinitely
many. The real value $2^{-h}P(e)$ and its residue $a$ use the
same reversed gaps as
[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_index|L14511]].
The weight here uses their difference. The moment estimates
after deletion are not needed.
