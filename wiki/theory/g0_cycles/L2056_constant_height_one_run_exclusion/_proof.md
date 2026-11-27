---
name: theory/g0_cycles/L2056_constant_height_one_run_exclusion/_proof
desc: "Proof of L2056: No positive constant-height source has at most one normal run of ones in each reversal block."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2056_constant_height_one_run_exclusion/_proof

***

Use $B,c,W$ and the clock of L2057. Anchor each block at the start of its
run of ones. For a block with no ones, choose any cut of its normal word.
For $\alpha\ge2$, put

$$f_\alpha(w)=\frac{3w+c(2^\alpha-2)}{2^\alpha}.$$

On $[0,\infty)$ this is positive, preserves $[0,2c)$, and is at most
$\max(w,2c)$: its fixed point is
$c(2^\alpha-2)/(2^\alpha-3)\le2c$.

The word between anchors is $1^{m_i},Q_i,\rho_i,P_{i+1}$.
Its image of zero is in $(0,2c)$, since the ones leave zero fixed,
$Q_i$ puts it in $[0,2c)$, and the reversal sends that interval into
$(0,2c)$. Thus every offset satisfies $0<\mu_i<2c$.
Odd sign parity supplies an anchor $0<W<2c$. At $H=1$ this is
impossible for a nonzero even integer. At $H\ge2$, the clock implies
$m\le H-1$.

Propagate the interval. The ones and $Q_i$ send such an anchor to a
positive value below $2c(3/2)^{H-1}$. Its reversal output is positive
because

$$6(3/2)^{H-1}<2^{H+1}+2.$$

At $H=2$ this is $9<10$; at $H\ge3$ the stronger inequality with
$2^{H+1}$ follows from $2(3/4)^H<1$. The output is also below
$c(1+1/B)<2c$, and $P_{i+1}$ preserves the interval. Every anchor
therefore lies in $(0,2c)$ and every $m_i\le H-1$.

Writing $u_i=|P_i|+|Q_i|$, we obtain

$$n_i=u_i+m_i+1,\qquad
A_i\ge2u_i+m_i+H+1\ge2n_i.$$

Summing contradicts $a<2t$ from L2057. Integrality is used both in the
clock's magnitude and in the latter source inequality. Scaling the
forcing enlarges the anchor interval and destroys the stated bound on
$m_i$. The argument does not transfer unchanged to arbitrary forcing.
