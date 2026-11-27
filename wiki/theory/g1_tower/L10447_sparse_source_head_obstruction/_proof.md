---
name: theory/g1_tower/L10447_sparse_source_head_obstruction/_proof
title: Exact rational control on the automatic support
desc: A recursive odd remainder fixes the dyadic value, and real positivity forces exponential head height.
created: 2026-10-28T18:12:00Z
updated: 2026-10-28T18:12:00Z
---

# Exact rational control on the automatic support

Put $q=2/3$ and $R_0=-81$. Given a negative odd integer $R_i$ and
$d=d_{i+1}$, let $u_i$ be the least nonnegative residue of
$R_i-2^{d+1}$ modulo $2^{d+2}$, and put

$$
R_{i+1}=3^d\frac{R_i-u_i}{2^{d+1}}.
$$

Then $u_i$ is positive and odd, $u_i<2^{d+2}$, and the quotient defining
$R_{i+1}$ is a negative odd integer. The identity

$$
R_i=u_i+2q^dR_{i+1}
$$

telescopes to

$$
-81=\sum_{i=0}^{N-1}2^iu_iq^{S_i}
       +2^Nq^{S_N}R_N.                              \tag{1}
$$

The remainder has binary valuation exactly $N+S_N\to\infty$.
Thus the dyadic series has the stated value. On the other hand
$S_i=\tfrac12i^2+O(i)$ and
$\log_2(2^iu_i)<i+d_{i+1}+2=O(i)$, so its real series converges
to a strictly positive number. The binary order of $2^iu_i$ is exactly
$i$. In particular all three support and price properties are explicit.
The first coefficient is $u_0=47$. A literal initial zero block has
coefficient $2^r-1$; $47$ has no such form.

Now suppose the asserted lower bound fails for arbitrarily large $n$.
Write $H=\|Q\|_\infty$ and orient $Q$ so that $q_0\geq1$.
Since the other terms start at $J$,

$$
\left|\sum_{j\geq J}q_jq^j\right|
\leq3Hq^J\leq\tfrac12,
\qquad Q(q)\geq\tfrac12.                           \tag{2}
$$

Let $P=[QF_*]_{\leq n}$ and $N=n+m+1$. The cancellation hypotheses
give $QF_*-P=O(z^N)$. For real $q$, the coefficient bounds above give

$$
|(QF_*-P)(q)|\leq H\,2^{o(n)}q^N=o(1).            \tag{3}
$$

For detail, on the tail each convolution coefficient is bounded by
$(n+1)H\exp(C\sqrt{k})$. For $k\geq N$, its sum against $q^k$
is at most $H\exp(O(\sqrt n))q^N$, since the exponential decay in $k$
dominates $\exp(C\sqrt k)$. The assumed bound on $H$ is only
$q^{-J}/6$, with $J<N$, so (3) tends to zero. Equations (2)--(3)
and $F_*(q)>0$ imply $P(q)>0$ for large $n$.

The nonzero ordinary integer

$$
L=3^n\bigl(P(q)+81Q(q)\bigr)>0
$$

is divisible by $2^N$, using (1) in $\mathbb Q_2$ and the exact formal
cancellation. Its real size is at most $C_0 3^nH$ for a fixed $C_0$:
the coefficientwise absolute series gives $|P(q)|\leq3HF_*(q)$ and
$|Q(q)|\leq3H$. Consequently

$$
N\leq n\log_2 3+J\log_2(3/2)+O(1),
$$

contradicting
$1+4/5-\log_2 3-(1/10)\log_2(3/2)>0$.
This proves the exponential lower bound. It establishes no bound for
the different series with all $u_i=1$.
