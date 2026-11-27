---
name: theory/g2_divergence/L11071_evaluation_kernel_charge/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11071_evaluation_kernel_charge/_proof

***

This proves [[theory/g2_divergence/L11071_evaluation_kernel_charge/_index|the stated conditional result]].

Since $\gcd(a,b)=1$, the primitive polynomial $aX-b$ divides $B$
over $\mathbb Z[X]$ whenever $B(b/a)=0$. One direct proof removes
the leading term successively: the rational-root equation implies
that the leading coefficient is divisible by $a$; subtract the
corresponding integer multiple of $aX-b$ and iterate.

Writing $T_j=\sum_{i=0}^{h-1}\gamma_i e_{j-i}$ gives
$E_k=aT_{k-1}-bT_k$. Thus contact imposes
$aT_{h+j-1}=bT_{h+j}$, $1\leq j\leq K$. Coprimality gives
$b^K\mid T_h$, and for $t=T_h/b^K\in\mathbb Z$,

$$
T_{h+j}=a^j b^{K-j}t\quad(0\leq j\leq K).
$$

On the actual ordinary path, the state recurrence immediately gives

$$
S_{h+1}(B)=\sum_i\gamma_i(ay_{h-i}-by_{h+1-i})
=-MT_h=-Mb^Kt.
$$

Let $x=b/a$ and $\ell=h+K+1$. Choose any binary continuation after
the finite contact. Absolute convergence and $ax=b$ give

$$
\sum_{j\geq0}E_{\ell+j}x^j
=aT_{\ell-1}=a^{K+1}t.
$$

Since $|E_k|\leq Q(B)$, the left side has absolute value at most
$Q(B)/(1-x)$. Therefore
$Q(B)\geq(a-b)a^K|t|$. The full price of
[[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065]]
has zero evaluation term and remaining cost
$cQ/a^K\geq M|t|$. This coefficient inequality uses no ordinary
extension: an arbitrary binary tail suffices for the telescoping
identity. Its interpretation as the state charge uses the original
ordinary states.

If the $T$-matrix has full row rank $K+1$, its map on $\mathbb Q^h$
is onto. Requiring its image to lie on the one-dimensional line
$(b^K,ab^{K-1},\ldots,a^K)t$ leaves dimension $h-K$, and the
$t=0$ subspace has dimension $h-K-1$. Clearing denominators produces
integer vectors with nonzero $t$, so these are also the lattice ranks.
Every spanning bank must contain a row with nonzero integer $t$,
which costs at least $M$.

A cheap bank of the full contact lattice may express an expensive
real-evaluation-zero direction by a large integer combination of its
rows. Consequently the conclusion rules out discarding that kernel's
cost, not every possible weighted bank. For the finite actual GE
source in the evidence, $h=8$, $K=4$ gives kernel rank four, $t$-image
$\mathbb Z$, and a nonzero source charge of magnitude $115$.
Three returned kernel rows are paid and source-zero; that observation
cannot be used to omit the remaining direction.
