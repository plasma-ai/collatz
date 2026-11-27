---
name: theory/g1_tower/L3220_h1_joint_prime_atom_density/_proof
desc: "Fixed-term concentration upgrades pd exit mass to a positive all-times diagonal atom bound in both prime places, without excluding that atom. Proof."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g1_tower/L3220_h1_joint_prime_atom_density/_proof

***

Put $\alpha=\log_2 3$, $p=(\alpha-1)/\alpha$. Let consecutive selected
pd anchors be $c_i$, depths $d_i$, exits $e_i=c_i+d_i$, and gaps
$G_i=c_{i+1}-e_i$. H1 makes these depths tend to infinity.
L1453 gives $G_i<3d_{i+1}/2$ and selected deep-run mass at least
$(2/5)e_i-O(1)$ before $e_i$, with every shallow intervening letter
retained in the denominator.

Fix one old anchor and apply L1452 with exactly one moving selected run.
For every fixed $\varepsilon>0$ its constant depends on that one bank,
not on the later selection, and

$$d_{i+1}\le(p+\varepsilon)e_{i+1}+O_{M,\varepsilon}(1).$$

First let $i\to\infty$ and then $\varepsilon\downarrow0$. As
$e_{i+1}=c_{i+1}+d_{i+1}$, this yields

$$\limsup\frac{d_{i+1}}{c_{i+1}}\le\alpha-1,\qquad
\liminf\frac{e_i}{c_{i+1}}\ge1-\frac32(\alpha-1).$$

For any fixed integer $V\ge1$, a deep run has

$$x_{c_i+r}+1=3^r2^{d_i-r}m_i,\qquad0\le r\le d_i,$$

with integer $m_i$. Discard at most $2V$ positions from each run;
at every remaining position both $v_2(x_t+1)$ and $v_3(x_t+1)$ are
at least $V$. The number of selected runs up to an exit is $o(e_i)$,
because their depths tend to infinity and the runs are disjoint.
Thus their retained joint-cylinder mass at exits is at least
$(2/5)e_i-o(e_i)$.

Between an exit and the next deep anchor, this mass can be diluted no
more than by replacing denominator $e_i$ by $c_{i+1}$. During the next
deep run, apart from its first and last $V$ positions, numerator and
denominator both increase by one, so the fraction increases. Its boundary
loss is $o(1)$. Consequently for every fixed $V$,

$$\liminf_{T\to\infty}\frac1T
\#\{t<T:v_2(x_t+1)\ge V,\ v_3(x_t+1)\ge V\}
\ge\frac25\left(1-\frac32(\alpha-1)\right)
=1-\frac35\alpha=\eta.$$

Since $3^5<2^8$, $\alpha<8/5$ and $\eta>1/25$.
Each cylinder is clopen in the compact space $\mathbb Z_2\times\mathbb Z_3$.
Pass to any weak limit, then decrease the cylinders to their intersection
$\{(-1,-1)\}$. Continuity from above of probability measures proves the
atom bound. The same argument at exit times gives $2/5$.

The shortcut map on the product space is continuous: its branch is
selected by the clopen parity subsets of $\mathbb Z_2$, division by two
is continuous on the relevant first-coordinate domain and is a unit
operation in $\mathbb Z_3$. Telescoping empirical averages of a continuous
test function proves invariance of every weak limit.

## The proposed measure closure is false

The diagonal measure

$$\mu=\frac25\delta_{(-1,-1)}+
\frac3{10}\delta_{(1,1)}+\frac3{10}\delta_{(2,2)}$$

is invariant, since $-1$ is fixed and $1,2$ form a two-cycle. Its odd
mass is $7/10$ and its mean homogeneous logarithmic multiplier is positive,
because $3^7>2^{10}$. It meets both atom bounds. Thus these measure
properties and a positive drift inequality cannot exclude the proposed
configuration. This is a counterexample to that closure, not an actual
positive-integer H1 orbit. The explicit formal H1 burst realization of the
joint empirical measure is described in the research page's alternatives.

The arithmetic premise cannot be dropped: L1453's depth-cubing formal
word has exit mass above $2/5$ but arbitrarily small intervening density.
The cyclic controls fail tending pd depths and distinctness. Replacing
multiplier three by five also destroys the strict $3^5<2^8$ comparison.
No analogous five-map exclusion is asserted.
