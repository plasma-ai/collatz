---
name: theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision/_proof
desc: |
  Sum the bivariate lattice estimate over the possible
  common lengths before convolving the signed error.
tags: []
sources: []
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision/_proof

***

For [[theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision/_index|L15036]]
## Local estimate

Use $E_i,\pi_l$ from L15035. Write $\eta_k$ for the sum
law of $k$ independent $Q$ gaps and use a superscript star
for its diagonal embedding. Then
$$
 A_n=\eta_n^*+\sum_{i=1}^n E_i*R_{n-i},\qquad
 R_N=\sum_{l=0}^N\eta_{N-l}^{*} * (\pi_l\otimes\pi_l).
$$
For $l>0$ the summand at $s,t$ equals
$$
 \phi_{v(N-l)+l}(c-aN-bl)\phi_{4l}(d)+O(N^{-1/2}l^{-1}).
$$
Indeed in Fourier variables $z$ for the mean, $h$ for
the difference, the Jacobian is one. The centered logarithm
has error $O(N|z|^3+l|h|^3)$ beyond the quadratic near zero.
Integrate with the Gaussian bound. On $|z|>\pi$ the fair factors
cost $O(e^{-c_0 l})$ for a positive constant $c_0$ and the shared
factor costs $O((1+N-l)^{-1/2})$ after integration. The
$l=0$ mass is $O(N^{-1/2})$, exponentially small away from
the lower end by a fixed fraction of $N$.

Use $l/\sqrt N$ at the lower end, with an integrable inverse
square root at zero. In the interior center $l$ at $(c-aN)/b$
and scale by $\sqrt N$. At the upper end use $(N-l)/\sqrt N$.
In the last two cases discard $|c-aN-bl|$ above a sufficiently
large multiple of $\sqrt{N\ln N}$ by the exponential moment.
The remaining summed errors are $o(N^{-1/2})$. In the first
case they are $O(N^{-1/2}\ln(2N))$. The resulting Gaussian
integrals are those in the statement without $D$.
For $E_i$ omit terms with $i+s'+t'>n^{1/8}$ at negligible
cost by its absolute moments. All other shifts retain the
limits uniformly, giving the factor $D$.

At fixed duration the $Q$ law is uniform over compositions
and each word has weight $3^n 2^{-2s}$. Divide $A_n(s,s)$
by $\eta_n(s)$ and use its local normal limit.
