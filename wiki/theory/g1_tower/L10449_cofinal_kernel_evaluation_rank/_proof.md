---
name: theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_proof
title: Proof of cofinal full evaluation rank
desc: Exact row-space duality and a consecutive-order uniqueness argument, including the missing-column and pole cases.
created: 2026-10-28T20:40:00Z
updated: 2026-10-28T20:40:00Z
---

# Proof of cofinal full evaluation rank

[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|Claim and scope]]

Write $F=\sum_{k\geq0}c_kz^k$, setting coefficients at negative indices to
zero. It suffices to consider sufficiently large $n$, so $m\geq1$.
Suppose the evaluation image has rank at most one. Choose rational
$(\alpha,\beta)\ne(0,0)$ annihilating it. The functional
$\alpha P(q)+\beta Q(q)$ vanishes on the kernel of the $m$ rows
$A_{s,j}=c_{n+s-j}$, where $1\leq s\leq m$ and
$0\leq j\leq n-\epsilon$. It is therefore in their row space. There
are rational $\mu_s$ such that

$$
q^j\left(\alpha\sum_{u=0}^{n-j}c_uq^u+\beta\right)
 =\sum_{s=1}^m\mu_sc_{n+s-j}.                         \tag{1}
$$

Put $\nu_s=\mu_s/q^n$ and $H=(\alpha F+\beta)/(1-z/q)$.
Reversing $j$ by $t=n-j$ shows
$[z^t]H=\sum_s\nu_sc_{t+s}$ for $\epsilon\leq t\leq n$.
Define

$$
V=\sum_{s=1}^m\nu_sz^{m-s},\qquad
U=\sum_{s=1}^m\nu_sz^{m-s}\sum_{t=0}^{s-1}c_tz^t.
$$

Both degrees are at most $m-1$. If $\epsilon=0$, then
$z^mH=VF-U+O(z^{n+m+1})$. If $\epsilon=1$, the unspecified
constant coefficient of $H$ instead gives

$$
z^mH=VF-U+\kappa z^m+O(z^{n+m+1})                    \tag{2}
$$

for a rational $\kappa$. Set $\kappa=0$ in the first case. Multiplying
(2) by $1-z/q$ yields

$$
WF=R+O(z^{n+m+1}),\qquad
W=(1-z/q)V-\alpha z^m,
$$

$$
R=(1-z/q)U+\beta z^m-\kappa z^m(1-z/q).              \tag{3}
$$

Here $\deg W\leq m$, $\deg R\leq m+\epsilon$, and
$W(q)=-\alpha q^m$, $R(q)=\beta q^m$. They are not both zero.
Moreover $W\ne0$: otherwise (3) would force $R=0$, since its degree
is below $n+m+1$. This includes $\alpha=0$, where the approximant
has a pole at $q$ before possible common-factor cancellation.

Let $e=\operatorname{ord}_0W\leq m$. Equation (3) implies $z^e\mid R$.
Divide both polynomials by $z^e$, writing $W',R'$ and $D=m-e$.
Then $W'(0)\ne0$, $\deg W'\leq D$, $\deg R'\leq D+\epsilon$, and

$$
F-R'/W'=O(z^{n+D+1}).                               \tag{4}
$$

If evaluation is deficient at consecutive orders $n,n+1$, the cross
product $R'_nW'_{n+1}-R'_{n+1}W'_n$ has degree at most
$D_n+D_{n+1}+\epsilon$, and order at least

$$
\min(n+D_n+1,\ n+D_{n+1}+2).
$$

Since $D_i\leq\lfloor\rho i\rfloor$ and $\rho<1$, for all large
$n$ this order strictly exceeds that degree, also when $\epsilon=1$.
Thus the two rational functions coincide. If every sufficiently late
order were deficient, consecutive chaining would give one rational
function matching $F$ to unbounded order, contradicting nonrationality.

Finally, nonzero rational diagonal changes of coefficient coordinates
are invertible over $\mathbb Q$. They preserve the evaluation rank.
Any rational representative can be made integral in those coordinates
by clearing denominators. None of these steps bounds that denominator
or the resulting vector height. This proves the stated theorem.
