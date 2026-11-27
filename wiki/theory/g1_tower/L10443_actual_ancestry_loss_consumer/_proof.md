---
name: theory/g1_tower/L10443_actual_ancestry_loss_consumer/_proof
title: Proof of the actual-ancestry loss consumer
desc: Positive raw depth mass survives paid merging and bounded absorption; Jensen's inequality makes logarithmic block costs sublinear.
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# Proof of the actual-ancestry loss consumer

All logarithms are base two. Put $a=\log_2 3$, $z=h-1$,
$B_s=(1-2(2/3)^s)^{-1}$ and $c=\operatorname{out}(M)$.
Use the notation and complete raw identities of
[[theory/g1_tower/L10441_complete_block_ancestry/_index|L10441]].

## The paid normalization estimate

A block $[l,r]$ created by the $h$-merge rule has ternary phase at least
$\alpha_l-z(r-l)$. For a singleton this follows from $v_3(A_l)\geq0$.
At a merge with left endpoint $l$ and left end $i$, the right phase is
at least the left phase minus $z$. The phase of their sum is at least
the smaller phase, even in a tie. Induction gives the asserted bound,
including any additional cancellation.

Divide the block sum by $2^{\beta_l}3^{\alpha_l-z(r-l)}$ and by
$\prod_{u=l}^r A_u$. The contribution of raw index $i$ is bounded by

$$
3^{z(r-l)}\prod_{u=l}^{i-1}
\frac{2^{G_u+d_{u+1}}}{3^{d_{u+1}+o_{u+1}}A_u}
\leq 3^{z(r-l)}[2(2/3)^s]^{i-l}.
$$

Here $A_u\geq2^{G_u-1}$, each depth is at least $s$, and any omitted
toll factors are at least one. Thus each primitive block coefficient obeys

$$
C_{[l,r]}\leq B_s3^{z(r-l)}\prod_{u=l}^r A_u.         \tag{1}
$$

Now absorb initial whole blocks under the same phase-gap rule. Suppose
$j$ blocks comprising $J$ raw resets have been absorbed, with clock
$q=\sum_{i<J}K_i$. The source phase falls by at most $z$ at each
absorption. Writing $D_J=\sum_{i<J}D_i$ and $w=v_3(M)$, the actual
absorbed prefix therefore satisfies

$$
2^qm_J=3^{D_J}M+E_J,\qquad
v_3(m_J)\geq D_J+w-zj.                              \tag{2}
$$

Put $\lambda_J=\log(1+E_J/(3^{D_J}M))$. In $y=x+1$ coordinates
each even step contributes a multiplicative correction $1+1/y$ with
$y\geq3$, and there are at most $q$ such steps. Hence
$\lambda_J\leq(2-a)q$. Ordinary positive integrality in (2) gives

$$
(a-1)q\leq\log c+azj\leq\log c+azJ,
\quad
\operatorname{out}(m_J)\leq c\,2^{-(a-1)q}3^{zJ}.    \tag{3}
$$

Since $J\leq q/s$, (3) implies

$$
q\leq\frac{\log c}{\gamma},\qquad C_0\leq c,
\qquad\gamma=a-1-az/s>0.                            \tag{4}
$$

This is a bound from the one original source, uniform in the endpoint and
the chosen eligible absorption. If all blocks are absorbed, $K=q$ is bounded.
For a nonempty tail put $N=K-q$ and $\widehat X=2^Nm_k$.
Multiplying (1) over the disjoint surviving ancestries and using (4) gives

$$
R_{\rm norm}\geq R-(1-\epsilon)q-(az+\log B_s)k,
\quad
R=K-\log M-\sum_i\log A_i-\epsilon\log(2^Km_k).      \tag{5}
$$

No final ternary phase was removed from $\widehat X$. Removing it would
increase this loss by $\epsilon a v_3(m_k)$ and would change the supplier.

## H1 supplies a linear lower loss

Assume an ordinary positive-integer orbit satisfies H1. By
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's recurrence and clearance characterization]]
and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's exit inequality]],
we can fix one sufficiently late pd anchor and select successive pd anchors
thereafter, all with depth at least $s$, with

$$
2G_i<3d_{i+1},\qquad
F:=\sum_{i<k}d_{i+1}>\tfrac25 K,\qquad k=o(K).       \tag{6}
$$

The last assertion uses that the selected depths tend to infinity. It
would not follow by selecting every anchor above a fixed threshold.
All constants below refer to the one fixed starting anchor.

The full raw carry has $\log A_i<G_i+(a-1)o_i\leq aG_i$.
Starting at exit zero, where $y=3^{d_0}M$, every shortcut step increases
$y$ by at most a factor $3/2$. There are $K$ steps to exit $k$,
where $y=3^{d_k}m_k$. Consequently
$2^Km_k\leq3^{K+d_0}M$. Equations (5)--(6) give

$$
R>\left(1-(3/5+\epsilon)a\right)K
 -(1+\epsilon)\log M-\epsilon a d_0.                 \tag{7}
$$

Since $3^5<2^8$, $a<8/5$, and the coefficient in (7) exceeds
$3/125$. By (4)--(6), $R_{\rm norm}\geq R-o(K)$.

Let $t$ be the number of surviving blocks. Their clocks sum to $N$,
and $t\leq k=o(K)$. Concavity gives

$$
\sum_{j=1}^t\log(2+K'_j)
\leq t\log(2+N/t)=o(K).                             \tag{8}
$$

The empty case cannot persist at unbounded endpoints by (4). The assumed
supplier contradicts (7)--(8), proving the conditional L527 conclusion.

## What the integer companions remove from the supplier

For each surviving full block apply
[[theory/g1_tower/L10442_integer_companion_cut/_index|L10442]].
With its endpoint depth, carry $S_j=3^{e_j}C_j$, and priced cut $T_j$,
the exact identity is

$$
R_{\rm norm}=\sum_j(d_{\rm end(j)}+ae_j-T_j-\Lambda_j)
 -\log C_0-\epsilon\log\widehat X.                  \tag{9}
$$

The number of odd states in the integer suffix is at most its word length,
hence at most $K'_j$. Therefore

$$
0\leq\sum_j\Lambda_j\leq\tfrac16\sum_j\log(3K'_j+1)
\leq\tfrac13\sum_j\log(2+K'_j).                     \tag{10}
$$

The final inequality follows from $3K'+1\leq(K'+2)^2$. A bound for
the sum without $\Lambda_j$ implies the loss supplier by nonnegativity;
the converse follows by increasing $A_{\rm source}$ by $1/3$.
This proves precisely the stated equivalence, not the truth of either bound.

The positive tolls and integer lower bound in (2)--(3) are essential.
Native negative-three tolls have the opposite sign. With multiplier five,
even the unpriced mass margin $1-(3/5)\log_2 5$ is negative, since
$5^3>2^5$. These controls receive no contradiction from this consumer.
