---
name: theory/models_computation/pair_trace/L7787_six_weight_source_tail/_proof
desc: "Proof of L7787: Ordinary-source positivity bounds every six-weight window tail and proves all first-bit windows at every horizon."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7787_six_weight_source_tail/_proof

Let $x=T^n(m)$, $o=o_n(m)$, $\lambda=3^o/2^n$ and $\theta=x/\lambda$.
The positive carry identity gives $\theta\ge m$ for every ordinary
$m\ge1$. Put $u=3^{o-h}$ and $\alpha=\log_3 6>8/5$, the last inequality
following from $6^5>3^8$. The normalized source contribution is

$$
u^\alpha(1-u\theta/j)_+
\le c_\alpha(j/m)^\alpha,
\qquad c_\alpha=\max_{0\le v\le1}v^\alpha(1-v).
$$

Since $\alpha>3/2$, $c_\alpha$ is strictly less than the maximum at
exponent $3/2$. That maximum occurs at $v=3/5$ and has square
$108/3125<9/256$, so $c_\alpha<3/16$.
For integer $M\ge1$ the decreasing integral comparison gives

$$
\sum_{m>M}m^{-\alpha}\le\int_M^\infty t^{-\alpha}\,dt
=\frac{M^{1-\alpha}}{\alpha-1}.
$$

Multiplying by $c_\alpha j^\alpha$ proves the asserted strict tail bound,
because $c_\alpha/(\alpha-1)<(3/16)/(3/5)=5/16$.
For $M=j^3$, the exponent is $3-2\alpha<-1/5$, proving the stated
cubic-tail estimate, including $j=1$ by the preceding strict constant.

For $j=1$ the whole source sum is at most

$$
c_\alpha\left(1+\int_1^\infty t^{-\alpha}\,dt\right)
=c_\alpha\left(1+\frac1{\alpha-1}\right)
<\frac3{16}\frac83=\frac12.
$$

This proves every first-bit window without induction. For the $3x-1$
control the inequality $\theta\ge m$ fails; for $5x+1$ the exponent
$\log_5 6$ does not satisfy the constant bound used here.
