---
name: theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_proof
desc: "Primitive planes retain a finite original-source cutoff and an integer payment at each one-point transition."
tags: []
sources: []
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:20:00Z
---

# theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_proof

***

## Complete row and source cutoff

[[theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_index|L10719 supplies the affine source congruence and the whole periodic rows]].
For blocks replace $3^a,3^b,2^u,2^c$ by $P^u,P^c,Q^u,Q^c$.
The same derivation works for the stated positive carry alphabet.
The real carry $S_i=-X3/(X1-X2)$ of each periodic continuation satisfies

$$
S_{\min}=\frac{C_{\min}}{P-Q}
\le S_i\le \frac{C_{\max}}{P-Q}=S_{\max},
$$

by summing its geometric carry series.

Put $U=\alpha+\gamma m$, $V=\beta-\gamma m$. The exact plane
equation gives

$$
P^u(UP^c+VQ^c)=\gamma(m(X1-X2)-X3).                    \tag{1}
$$

Since $P$ is odd and $L\ge c$, equation (1) proves $Q^c\mid U$.
For $U\ne0$ this gives the finite valuation cutoff. In the exceptional
case $U=0$, $\gamma\ne0$, the full terminal obligation includes

$$
2^{\ell(L-c)+v_2(\gamma)}\mid V.                    \tag{2}
$$

If $\gamma=0$, then $\alpha P^c+\beta Q^c=0$; strict monotonicity
of $(P/Q)^c$ permits at most one c. If $U=0$, $\gamma\ne0$, put
$B=\beta/\gamma$. Substituting $X3=-S_i(X1-X2)$ in the plane
equation gives

$$
(P/Q)^c=\frac{B+S_i}{m+S_i}.
$$

The left side exceeds one, hence $B>m$. The right side decreases with
$S_i$, so its value is at most $(B+S_{\min})/(m+S_{\min})$.
This proves the remaining finite cutoff. It is a bound for one plane;
it does not assert that only finitely many planes occur.

## Transition identity and full content

Eliminate X3 between two primitive plane equations through the same row.
After removing $P^u$ this gives

$$
(\gamma'\alpha-\gamma\alpha')P^c+
(\gamma'\beta-\gamma\beta')Q^c=0.
$$

Coprimality of $P^c$ and $Q^c$ yields the integer t in the statement.
If t were zero and $\gamma\gamma'\ne0$, the normals would be
proportional and the planes equal. Keeping the same m at both endpoints,

$$
\gamma'U-\gamma U'=tQ^c,\qquad
\frac{U}{\gamma}-\frac{U'}{\gamma'}=
\frac{tQ^c}{\gamma\gamma'}.                         \tag{3}
$$

The source cancels in the difference, not in its integer endpoints.
An absolute transition has lower price $Q^c/|\gamma\gamma'|$, not one.
All three coordinates of each normal must be included in its primitive
reduction.

For adjacent unnormalized planes there is also the exact identity

$$
(X_0\mathbin\times X_1)\mathbin\times
(X_1\mathbin\times X_2)=\det(X_0,X_1,X_2)X_1.
$$

It follows by expansion, or by dotting both sides with each independent
basis vector. Dividing the two normals divides the right side by both
full contents. Thus taking the dual determinant alone does not add a
second arithmetic gain.

## Fixed positive counterexample

At the block endpoints, the source 121 follows
$121,137,155,175$ under the words $101,101,110$. Its rows are

$$
Y_1=(9,8,-7),\quad Y_2=(81,64,-119),\quad
Y_3=(729,512,-1391).
$$

The first pair lies on $(7,-7,1)$, the second on $(439,-405,81)$.
Their determinant is $-9216$, their source values are $128$ and
$10240$, and $81\cdot7-439=2\cdot64$. The binary cutoffs are 7 and
11, including the one and two extra within-block bits. This refutes
free gluing from one shared point even on one actual finite positive
history; it makes no assertion of divergence.

The zero-source exception also occurs finitely: $(-121,137,1)$ contains
$Y_1$ and has $U=0$. Its real cutoff allows $c=1$ but not $c\ge2$,
since $9\cdot126\le8\cdot142$ and
$81\cdot126>64\cdot142$.
