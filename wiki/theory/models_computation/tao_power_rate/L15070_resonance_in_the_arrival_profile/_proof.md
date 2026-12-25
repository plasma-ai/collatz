---
name: theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile/_proof
desc: |
  Write the scaled dual in unimodular coordinates.
  In the exact date law group each progression by
  the denominator of the nearby resonance.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile/_proof

***

For [[theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile/_index|L15070]]
## The dual

Complete $N$ to integer coordinates $(N,K)$ of determinant
one with $t-\theta j=\omega N-PK$. Indeed write
$t-j=rN-bK$ and $j=sN+aK$. Replacing $t/\sqrt v$ by
$N/\sqrt v$ in the scaled grid is a bounded change with
bounded inverse since $N=(Pt-(b-a)(t-\theta j))/\theta$.
For the lattice $m\mathbb Z\times\mathbb Z$ the dual
after scaling has vectors
$$
      (\sqrt v(l/m+k\alpha),-k/P),\qquad l,k\in\mathbb Z.
$$
Bounded length forces bounded $k$. The case $k=0$ and
then minimization over $l$ for each fixed positive $k$
give the stated criterion by L15068. If $m\alpha\bmod1$
tends to $1/2$ and $v=m^2/\|2m\alpha\|^2$, the expression
at one diverges while the expression at two equals one.

For a varying subset as in L15069 take $m\to\infty$ with
$m/\theta$ tending modulo one to an irrational point.
Let $X=2^{m^4}$, $R=3\cdot 2^{m^4-m-2}$, and select
$\{1,R\}$, using $N=t$. We have $v=m+\log_2(4/3)$, so
$m$ is too large on this scale. But only $2^iR$ can
visit $R$, giving $m+1$ starts. The law differs by
$o(1)$ from that at one even after conditioning, since
one has positive visit density. At one the height is
$m^4$ and $m\|km/\theta\|\to\infty$ for each fixed
positive $k$. Thus the residues tend to uniformity.

## The integrated error

Use the general clock law `arrival_profile` in
`paper/parts/p04_backward_tree/arrival_profiles.tex` with
the multiplier defined in L14158 to obtain the date weights
$\varphi((N-Av)/B_v)\Psi(\alpha N-v/P)/B_v$
with $A=(a+b)/(2\gamma)$. The total error is $o(1)$.
For $N=c+lm$ and $u=(N-Av)/B_v$ the phase is
$$
 pc/(km)+(\alpha-p/(km))Av-v/P+pl/k+\tau u.
$$
Fix $l$ modulo $k$ and sum over that progression.
The mesh $km/B_v$ tends to zero, and continuity of the
periodic profile and the Gaussian tail give uniform
Riemann sum estimates for $c$ and bounded $\tau$.
Since $p$ permutes the classes modulo $k$, multiplying
the model mass of a class by $m$ gives $H_{k,\tau}$
at the sum of the first three terms up to uniform $o(1)$.
Modulo $1/k$ those phases are an equally weighted grid
of size $m/\gcd(p,m)$ tending to infinity since $p/m$
tends to $k\alpha$, irrational by the determinant and
irrationality of $\theta$. The $H_{k,\tau}$ have a common
modulus of continuity and period $1/k$, so the grid
average of the absolute deviations gives the integral.
