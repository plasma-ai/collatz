---
name: theory/g1_tower/L12226_full_prefix_price/_proof
desc: "Integral full-prefix lift, complete content jets, two-sided original norm bounds, composition, and a strict finite primitive gain."
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# theory/g1_tower/L12226_full_prefix_price/_proof

Use the notation of [[theory/g1_tower/L12226_full_prefix_price/_index|L12226]].
All degree-$k$ polynomials are padded with zero coefficients. The content of
a nonzero integral polynomial is the positive gcd of all its coefficients.

## Complete lift

At an odd step the affine state $(p-2)x+1$ is multiplied by $p/2$;
at an even step it becomes half its sum with one. Summing every even letter
in a prefix gives

$$
F=P+2^E z^O F_e,\qquad
\Pi=p^OP(2/p),\qquad p^OC+\Pi=2^TC_e.                 \tag{1}
$$

The polynomial $P$ has nonnegative integral coefficients and degree at most
$O$. A cut inside an even block includes just the even letters preceding
that cut; no shallow block is suppressed.

Let $S_e(z,Y)=\sum_{j=0}^kQ_j(z)Y^j$ be an integral contact with coefficient
cap $D_e$, and $J_e(Z)=p^{D_e}S_e(2/p,-Z)$. Define

$$
S_s(z,Y)=\sum_{j=0}^k Q_j(z)(2^Ez^O)^{k-j}(Y-P(z))^j.
$$

This polynomial is integral, has coefficient cap at most $D_e+kO$, and
satisfies

$$
S_s(z,F)=2^{kE}z^{kO}S_e(z,F_e).
$$

Thus formal contact order $N$ becomes $N+kO$ with an additional entire
residual factor $2^{kE}$. Clearing by $p^{D_e+kO}$ gives exactly

$$
J_s(X)=\sum_{j=0}^k a_j2^{(k-j)T}(p^OX+\Pi)^j.         \tag{2}
$$

At the one actual source, (1) gives
$J_s(C)=2^{kT}J_e(C_e)$. In particular, $2^{N+kT}$ divides this integer,
and actual-root escape is preserved in both directions.

## Content and original norm

The transformation (2) is integral. Over the localization at any odd prime
other than $p$, its triangular matrix is invertible. Its inverse over
$\mathbb Z_p$ has denominators dividing $p^{kO}$, as follows by substituting
$X=(2^TZ-\Pi)/p^O$ in $2^{-kT}J_s(X)$.
Consequently

$$
\frac{\operatorname{odd}(g_s)}{\operatorname{odd}(g_e)}=p^\kappa,
\qquad 0\le\kappa\le kO.
$$

More explicitly, with $v_p(0)=+\infty$,

$$
\kappa=
\min_{0\le i\le k}\left\{iO+
v_p\left(\sum_{j=i}^k {j\choose i}a_j2^{(k-j)T}\Pi^{j-i}\right)\right\}
-\min_jv_p(a_j).                                      \tag{3}
$$

This is a simultaneous condition on all coefficients, not a condition
only on $J_e(C_e)$.

The triangle inequality and the positive identity (1) give
$\|J_s\|_C\le2^{kT}\|J_e\|_{C_e}$. To bound cancellations in the other
direction put $S=\Pi/p^O$, $\alpha=C/(C+S)$, and

$$
f(y)=J_e(C_e y),\qquad
g(x)=2^{-kT}J_s(Cx)=f(\alpha x+1-\alpha).
$$

For a degree-at-most-$k$ polynomial, the inverse affine substitution has
coefficient $\ell^1$ operator norm at most
$((2-\alpha)/\alpha)^k=(1+2S/C)^k$. Indeed each monomial of degree $j$
has inverse-substitution coefficient norm $((2-\alpha)/\alpha)^j$.
This proves

$$
(1+2S/C)^{-k}\le
\frac{\|J_s\|_C}{2^{kT}\|J_e\|_{C_e}}\le1.             \tag{4}
$$

Subtracting the full primitive margins of L12222 gives

$$
G_s-G_e=\kappa\log_2p+
\log_2\frac{2^{kT}\|J_e\|_{C_e}}{\|J_s\|_C}\ge0.       \tag{5}
$$

All binary content has already been charged in the remaining conductor.
No coefficient-lift height is bounded here.

Conditionally on a fixed-source estimate
$S=O_C((O+1)^{1/6})$, (4) bounds the second term in (5) by
$(k/6)\log_2(O+1)+O_C(1)$, for fixed $k$.
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|L11053 supplies that prefix estimate on a divergent positive ternary orbit]]
at its own author standing. Thus a linear-in-$O$ gain for the transported
same class would have to come from complete ternary content.

## Composition

For successive prefixes, substituting their two instances of (1) yields

$$
T=T_1+T_2,\quad O=O_1+O_2,\quad
\Pi=p^{O_2}\Pi_1+2^{T_1}\Pi_2.
$$

Substitution in (2) then gives equality of the two successive operators
and the single combined operator, coefficient by coefficient.
Both content ratios and norm ratios telescope. Local cancellation gains
cannot be counted as independent extra allowances.

## A literal strict-gain control

Take $p=3,d=2,m=5,n=6,N=14$, exit source $C_e=45$ and run-start
source $C_s=20$. Two odd steps from $x=19$ reach $x=44$.
Use bands $b_0=n-1$, $b_j=n-2+jd$ and

$$
\begin{aligned}
Q_0&=Q_1=Q_2=0,\\
Q_3&=z^6(3-3z+z^2+41z^3-26z^4),\\
Q_4&=z^6(-1+z+z^2-7z^3+74z^4+12z^5-32z^6).
\end{aligned}
$$

Every contact row below 14 vanishes. Set $Q'_j=z^{(4-j)d}Q_j$ and
clear the run-start image at cap $D'=n-1+4d$, whereas the exit cap is
$D=n-2+4d$. Writing $J(X)=\sum(-1)^jA_jX^j$ gives

$$
\begin{array}{c|c|c}
 &\text{exit}&\text{run start}\\ \hline
A&(0,0,0,394560,533056)&(0,0,0,526080,1599168)\\
g&64&192\\
J(C)&2149908480000&251658240000\\
\|J\|_C&2221817040000&260075520000
\end{array}
$$

In general this staggered normalization satisfies

$$
A'_j=2^{(4-j)d}p^{1-(4-j)d}A_j,\qquad
G'-G=\left(\min_j(v_p(A_j)+jd)-\min_jv_p(A_j)\right)\log_2p.
$$

The gain lies between zero and $4d\log_2p$; here it is exactly
$8\log_2 3$. Both complete margins remain negative. This refutes equality
of corresponding primitive prices, not any actual-source integer bound.
The finite contact and every displayed integer are reconstructed by the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|complete replay]].
