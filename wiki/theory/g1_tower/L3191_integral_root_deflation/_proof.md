---
name: theory/g1_tower/L3191_integral_root_deflation/_proof
desc: Successive odd states give positive integral deflated coefficients and elementary integer division characterizes the root branch.
tags: []
sources: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:10:00Z
---

# theory/g1_tower/L3191_integral_root_deflation/_proof

***

Define $H_j=2^{E_j-1}(x_{t_j}+1)$. It is a positive integer even if
$E_j=0$, because $x_{t_j}$ is odd. Before the first odd time the initial
integer is divided by $2^{E_0}$, whence
$2H_0=M+2^{E_0}=Y+c_0$.

Between odd times $t_{j-1}$ and $t_j$, the shortcut odd step is followed
by $e=E_j-E_{j-1}$ even steps. Thus
$x_{t_j}=(3x_{t_{j-1}}+1)/2^{e+1}$, and directly

$$2H_j=3H_{j-1}+2^{E_j}-2^{E_{j-1}}=3H_{j-1}+c_j.$$

These initial and recursive equations are exactly the coefficient equations
for $(2-3q)G=f+Y$. Therefore $G_j=H_j$, proving the integral positive
coefficient identity without replacing the orbit by a formal realizer.
Equivalently,

$$2^{j+1}G_j=3^jY+\sum_{i=0}^jc_i2^i3^{j-i}.$$

Suppose now that the kernel pair vanishes on the actual image root. The
integer polynomial $A=B+YP$ has root $2/3$. If $A$ is nonzero of degree
$m$, multiplying $A(2/3)=0$ by $3^m$ and reducing modulo three shows that
its leading coefficient is divisible by three. Subtract its integer leading
multiple of $2-3q$; the remainder has lower degree and the same root.
Induction proves $A=(2-3q)D$ with $D\in\mathbb Z[q]$ and
$\deg D\le n-1$. The zero polynomial uses $D=0$.

Now

$$Pf-B=P(f+Y)-(B+YP)=(2-3q)(PG-D).$$

The factor $2-3q$ is a unit in $\mathbb Q[\![q]\!]$, so the order-$N$
conditions on the two sides are equivalent. Conversely this factorization
immediately gives the root identity. This proves the characterization.

For $ax+\eta$, the same calculation uses $Y=(a-2)M+\eta$,
$c_j=\eta(2^{E_j}-2^{E_{j-1}})$, and factor $2-aq$; the identity is
$2G_j=2^{E_j}((a-2)x_{t_j}+\eta)$. The minus control has negative
deposits and the multiplier-five control retains $Y=3M+1$.
The cycle controls have bounded depths. These algebraic identities alone
do not exclude them or prove an H1 height estimate.
