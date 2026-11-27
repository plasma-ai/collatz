---
name: theory/g1_tower/L10464_one_sided_affine_source_bound/_proof
title: Proof of the one-sided affine source bound
desc: Exact normal contact gives an integer floor; the source identity separates sign from the complete positive upper size.
created: 2026-10-29T07:20:00Z
updated: 2026-10-29T07:20:00Z
---

# Proof of the one-sided affine source bound

Use the notation and hypotheses of the statement. Since $\deg Q_j\leq d$
for every $j$, each $3^dQ_j(2/3)$ is an integer. Formal contact gives
$Q(z,F(z))=\sum_{l\geq N}r_lz^l$ with integral $r_l$. Evaluating the
convergent $2$-adic series at $\rho=2/3$ gives

$$
 I=3^dQ(\rho,-C)=\sum_{l\geq N}r_l2^l3^{d-l}.
$$

Every term on the right has $2$-adic valuation at least $N$. Thus the
ordinary integer $I$ is divisible by $2^N$. No real convergence is
needed for this step.

Write $A_s(X)=(c_0-X)^s-c_0^s$. Since $s$ is odd,

$$
 A_s(F)=-(F-c_0)^s-c_0^s,
 \qquad A_s(-C)=(C+c_0)^s-c_0^s.
$$

The determined $Q_0$ therefore gives the anchor contribution $tB$.
The contribution of one correction coefficient is exactly

$$
 x_{j,a}\rho^a\left((-C)^j-[F^j]_{<n-a}(\rho)\right).
$$

Separating its positive and negative parts proves $I/3^d=tB+P-H$.
Here $B>0$. If $H<tB$, then

$$
 0<I\leq3^d(tB+P).
$$

Divisibility of the positive integer $I$ proves the stated floor.

Suppose now $S=F_{\mathbb R}(\rho)<\infty$. Nonnegative
coefficients give

$$
 B\leq B_*=(C+c_0)^s+(S-c_0)^s,
 \qquad |D_{j,a}|\leq C^4+\max(1,S)^4=M_*.
$$

Consequently

$$
 tB+P\leq\max(B_*,M_*)
       \left(t+\sum_{j,a}|x_{j,a}|\rho^a\right),
$$

which proves the second floor. Zero values of $D_{j,a}$ cause no
difficulty; the weighted coefficient norm is only a sufficient upper
bound on the relevant source cost.

## Same-order conditional exclusion

Put $\gamma=2-\log_2 3>0$. If one unchanged source admitted lifts at
an unbounded set of normal orders satisfying $H<tB$ and

$$
 \log_2(tB+P)\leq(\gamma-\epsilon)n+o(n)
 \quad\text{for some fixed }\epsilon>0,
$$

then $\log_2 I<2n-2$ eventually, contradicting the integer floor.
When $S<\infty$, it suffices to bound
$\log_2(t+\sum|x_{j,a}|\rho^a)$ by the same expression. L10463
supplies $S<\infty$ on a hypothetical divergent ordinary orbit.
Obtaining these lifts on every actual H1 orbit would prove L527;
no such supplier is proved here.

The absolute-error sufficient rule $P+H<tB$ and
$\log_2 t\leq(\gamma-\epsilon)n+o(n)$ also closes, since
$tB+P<2tB$ and $B$ is bounded. The one-sided rule permits helpful
terms that this sufficient rule rejects, but still pays them in the
upper size. It is not an unweighted coefficient-norm conclusion.

Every parameter, source and estimate must refer to the same orders.
No intersection of separately cofinal sets is used. If a genuine
source has $I=0$, then $H=tB+P\geq tB$, so the strict sign condition
cannot remove a source zero. Multiplier five replaces the positive
margin by $2-\log_2 5<0$. A negative source need not have the positive
anchor baseline required by this statement.
