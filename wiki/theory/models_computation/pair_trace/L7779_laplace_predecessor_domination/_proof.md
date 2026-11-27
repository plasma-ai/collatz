---
name: theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_proof
desc: "An injective positive predecessor comparison proves the uniform high-scale Laplace sign."
tags: []
sources: []
created: 2026-10-27T22:50:46Z
updated: 2026-10-27T22:50:46Z
---

# theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_proof

***

Use the notation of [[theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_index|the statement]]
and put $a=(3/2)^{1/4}$. The exact affine iteration gives

$$
\theta_n(m)=m+
 \sum_{\substack{u<n\\x_u(m)\text{ odd}}}\frac{1}{3\lambda_u(m)}.
$$

Thus $\theta_n(m)\ge m$, it is nondecreasing in $n$, and
$f_n(m)\le a^n$. Each sum in the statement is bounded by
$a^n\sum_{m\ge1}e^{-zm}=a^n/(e^z-1)$.

For each positive $m\equiv2\pmod3$, set $p=(2m-1)/3$. This is a positive
odd integer, $T(p)=m$, and different $m$ give different $p$. Following the
first branch gives

$$
f_{n+1}(p)=a f_n(m),\qquad
\theta_{n+1}(p)=\frac23\theta_n(m).
$$

Every individual step multiplies $f$ by at most $a$, so
$f_{n+1}(p)\le a f_n(p)$ and consequently $f_n(p)\ge f_n(m)$.
Monotonicity of the positive carry also gives

$$
\theta_n(p)\le\theta_{n+1}(p)=\frac23\theta_n(m),\qquad
\theta_n(m)-\theta_n(p)\ge\frac{m}{3}\ge\frac23.
$$

It follows term by term that

$$
f_n(m)e^{-z\theta_n(m)}
 \le e^{-2z/3} f_n(p)e^{-z\theta_n(p)}.
$$

Sum over the injective predecessor assignment and bound its image by all
positive sources. This proves $Z_n(z)\le e^{-2z/3}E_n(z)$. Subtracting
$E_n(z)/3$ proves

$$
d_n(z)\le\left(e^{-2z/3}-\frac13\right)E_n(z),
$$

which is nonpositive for $z\ge(3/2)\log3$.

The comparison concerns the same ordinary sources at every horizon.
For the $3x-1$ control the additive carry is negative, so the monotonicity
step reverses; this proof does not supply its forbidden homogeneous bound.
