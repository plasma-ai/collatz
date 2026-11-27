---
name: theory/g1_tower/L3227_aligned_dissection_descent/_proof
desc: "Explicit inverse of aligned phase subdivision and its partial-sum norm bound."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# theory/g1_tower/L3227_aligned_dissection_descent/_proof

***

Put $S=X^L$ and $D_j=C_j/c_j$. Write
$B(X)=\sum_{r=0}^{L-1}X^rB_r(S)$. Multiplication and folding show
that the multiplier of $G_j(S)$ is

$$
c_j\left(\sum_{r<L-j}B_r(S)+S\sum_{r\ge L-j}B_r(S)\right).
$$

Subtracting neighboring multiplier equations gives the unique solution

$$
B_r=\frac{D_{L-r}-D_{L-r-1}}{S-1}\quad(1\le r<L),
\qquad B_0=D_0-\sum_{r=1}^{L-1}B_r.
$$

The aligned values at one make these quotients polynomials. For $r>0$
their degree is at most $n-1$, and $\deg B_0\le n$. Thus
$\deg B\le Ln$. If $n=0$ all the quotients vanish. Conversely the
residue polynomials of any $B$ of degree at most $Ln$ have exactly
these degree bounds and give aligned $D_j$ of degree at most $n$.
Their common value is $B(1)$. This proves the bijection and the exact
folding identity, without assuming independence of the series $G_j$.

For $P(1)=0$ and $\deg P\le n$, the coefficients of $P/(S-1)$ are
negative partial sums of the coefficients of $P$. Hence
$\|P/(S-1)\|_1\le n\|P\|_1$ and

$$
\sum_{r>0}\|B_r\|_1\le2n\sum_j\|D_j\|_1,
\qquad
\|B\|_1\le\|D_0\|_1+2\sum_{r>0}\|B_r\|_1
\le(4n+1)\sum_j\|D_j\|_1.
$$

The factors $1/c_j$ remain inside this bound. In particular dissection
neither gives free coefficient height nor replaces block sums by
individual zero coefficients.
