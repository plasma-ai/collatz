---
name: theory/g0_cycles/L2003_constant_height_phase_bounds/_proof
desc: "Exact run sharing, the backward sum expansion, and the cyclic maximum-profile inequalities."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2003_constant_height_phase_bounds/_proof

***

Use the positive integer source and run notation of
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005]].
Write $\kappa=a/t$, $\Lambda=2^a/3^t>1$, and
$\psi_i=\sum_{j<i}\alpha_j-i\kappa$, extended periodically.
Let $d_k=\max_i\psi_i-\psi_{i_k}$ be its depth at run start $i_k$.

The sum $S_i=l_i+B\sigma_i$ satisfies
$2^{\alpha_i}S_{i+1}=3S_i+B+1$. Its exact backward expansion is

$$
S_i=(B+1)\frac{\Lambda}{\Lambda-1}\Phi_i,\qquad
\Phi_i=\frac13\sum_{m=0}^{t-1}
2^{\phi(i-1-m)-\phi(i)},\qquad
\phi(j)=\sum_{k<j}\alpha_k-j\log_2 3.
$$

Since $\phi(j)=\psi_j+j(\kappa-\log_2 3)$ with positive drift, each
backward summand is at most $2^{d_k}$ at a run start. L2005 gives
$S_{i_k}>F2^{E_k}$. Therefore

$$
E_k<d_k+H+\Omega_F,\qquad
\Omega_F=\Omega-\log_2F,\qquad
\Omega=\log_2(1+2^{-H})+\log_2(t/3)
+\log_2\frac{\Lambda}{\Lambda-1}.                              \tag{1}
$$

Here and below $\log_2$ has base 2; bounds for $\ln$ use the natural base.
We first retain $F$, although the finite-reversal conclusion can discard
it by using $F\ge1$.

Assume $1<\kappa<2$. Choose a run containing a global maximum of $\psi$,
at a phase after $s$ of its $n$ normal steps. Its reversal increases
$\psi$ by at least $H+1-\kappa>0$. The drop from the chosen maximum to
the phase before this reversal is therefore at least $H+1-\kappa$.
Each remaining normal step drops by at most $\kappa-1$, so

$$n-s\ge\frac{H+1-\kappa}{\kappa-1}.$$

Also $E-d\ge n+1+s(\kappa-1)\ge n+1$, because the remaining normal
letters and the reversal's excess over $H$ are all at least one.
Equation (1) gives $n+1<H+\Omega_F$. Combining these inequalities yields

$$\gamma_F=(\kappa-1)\Omega_F-(2-\kappa)H>0.                    \tag{2}$$

The depth immediately after this run is less than $\gamma_F$.
For any run the exact depth relation and $q_k\le E_k$ give

$$
d_{k+1}=d_k-E_k-H+q_k\kappa
<\kappa d_k+\gamma_F.
$$

Starting the cyclic chain just after the chosen run bounds the next $r$
depths by $\gamma_F(\kappa^j-1)/(\kappa-1)$ for $1\le j\le r$.
Sum (1), using $\sum_k(E_k+H)=a$, to obtain

$$
a<\frac{\gamma_F}{\kappa-1}
\left(\sum_{j=1}^{r}\kappa^j-r\right)+r(2H+\Omega_F).           \tag{3}
$$

These phase bounds are uniform in the period. Integrality enters through
the nonzero integral quotient $c_k\ge1$ in L2005; positivity alone does
not supply it.
