---
name: theory/g1_tower/L3464_gradient_contact_metric/_proof
desc: Polynomial division identifies the complete kernel, and discrete-gradient energy bounds compare its dual defect covariance.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g1_tower/L3464_gradient_contact_metric/_proof

Use the degree weights $w_{D,j}=2^j3^{D-j}$ and the squared norm
$\sum_jw_{D,j}^2(a^2p_j^2+b^2q_j^2)$ on the rational contact
space, extended to the reals. The evaluation map is
$(P,Q)\mapsto(3^DP(2/3),3^DQ(2/3))$. Rank two gives a positive
definite quotient matrix $H$.

Let $\delta$ be the vector of the next $r$ coefficient defects,
at indices $L,\ldots,L+r-1$. Write $u(v)$ for the least lift of
the image row $v$, and $R v=\delta(u(v))$. All other lifts are
$u(v)+z$ with $z$ in the evaluation kernel, orthogonal to $u(v)$.
If $S$ is the covariance of $\delta$ restricted to this kernel,
the least correction solving $\delta(z)=-Rv$ has squared norm
$v^tR^tS^{-1}Rv$. Therefore

$$
 H_{\rm new}=H+R^tS^{-1}R.
$$

Independence of the new contacts on the old space, together with full
evaluation rank after imposing them, makes their restrictions to the
evaluation kernel independent. To see this, a linear combination
vanishing on the kernel factors through evaluation. Every image has a
lift annihilating all new defects, so that factor vanishes on every
image, contradicting independence unless the combination is zero.
Thus $S$ is positive definite under the stated hypotheses.

Both components of an evaluation-zero pair are divisible by
$1-3X/2$. Since its constant term is a unit, division preserves
contact order. Consequently the map

$$
 u\longmapsto z=\tfrac13(1-3X/2)u
$$

is an isomorphism from $K(D-1,L)$ onto the entire evaluation kernel
of $K(D,L)$. No directions have been omitted. If $t_j$ are the
weighted coefficients of one component of $u$, then the corresponding
weighted coefficients of $z$ are $t_j-t_{j-1}$, with
$t_{-1}=t_D=0$. Thus

$$
 D^{-2}\sum_{j=0}^{D-1}t_j^2
 \le\sum_{j=0}^D(t_j-t_{j-1})^2
 \le4\sum_{j=0}^{D-1}t_j^2.
$$

For the lower bound use $t_j=\sum_{i=0}^j(t_i-t_{i-1})$ and
Cauchy--Schwarz, then sum over $j$; the sum of the resulting
$j+1$ factors is at most $D^2$. The upper bound follows from the
triangle inequality for a vector and its shift. The inequalities hold
on both components, with their fixed weights $a,b$, and on every
contact subspace.

All defects below $L$ vanish. Hence the block defect of the displayed
map is $J\delta(u)/3$, where $J$ has diagonal 1 and
subdiagonal $-3/2$. Let $T_-$ be the covariance of $\delta$ in
the lower-degree norm, and set $Z=JT_-J^t/9$. The energy inequalities,
by inversion of positive definite Gram matrices and compression by
the defect map, give

$$
 Z/4\preceq S\preceq D^2 Z.
$$

They also identify the defect ranks. Inverting on the independent
defect space gives $S^{-1}\preceq4Z^{-1}\preceq4D^2S^{-1}$.
Substitution in the exact contact update proves

$$
 H_{\rm new}\preceq H+4R^tZ^{-1}R
 \preceq4D^2H_{\rm new}.
$$

If the displayed consecutive defects are redundant, first form their
covariances and then compress all matrices by the same full-rank
coordinate map onto their independent defect space. A singular matrix
is never inverted. This retains the inequalities; it does not replace
the consecutive-defect matrix $J$ by an unjustified smaller bidiagonal
matrix.

The retained burst example at $(D,L,r)=(80,145,5)$ has a certified
upper norm ratio at most $2^{11/2}$, while the exact metric ratio has
dyadic cap $2^{7/2}$. At the moved original-bank source, all 67
contacts from $L=86$ at $D=80$ have upper cap $2^{36}$ and exact
dyadic cap $2^{35}$. These are finite checks. An upper bound on an
exact metric up to a polynomial factor is not a bound on that metric
relative to the source's available divisibility.
