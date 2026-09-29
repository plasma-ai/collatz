and *degenerate* otherwise. It is clear that if $\Gamma$ is infinite and if $(1)$ has a *degenerate* solution then $(1)$ has infinitely many *degenerate* solutions. For non-degenerate solutions we have the following result.

**THEOREM 1.** *The number of non-degenerate solutions of $(1)$ is at most $C_1 = C_1(n, \Gamma)$, where $C_1$ is a number depending only on $n$ and $\Gamma$.*

This is a refinement of a result of Evertse [2] and van der Poorten and Schlickewei [11] (cf. Lemma 1 in §3 and the Remark made after the lemma) on the finiteness of the number of non-degenerate solutions of $(1)$.

For $n = 1$, Theorem 1 is trivial. For $n = 2$, the solutions of $(1)$ are all non-degenerate. In the case $n = 2$ an explicit expression for $C_1$ has been evaluated by Evertse and Győry [6]. As we mentioned above, for $n > 2$ we are not able to make explicit the bound $C_1$ occurring in Theorem 1.

Let $k \geq 1$ be an integer. As a generalization of equation $(1)$, consider the *system of weighted unit equations*

$$
\left.
\begin{aligned}
\alpha_{11}x_1+\cdots+\alpha_{1n}x_n&=\alpha_{10}\\
&\vdots\\
&\vdots\\
\alpha_{k1}x_1+\cdots+\alpha_{kn}x_n&=\alpha_{k0}
\end{aligned}
\right\}
\quad\text{in }x_1,\ldots,x_n\in\Gamma
\tag{3}
$$

where $\alpha_{ij}\in K$ for $i=1,\ldots,k$ and $j=0,\ldots,n$, and at least one of the $\alpha_{i0}$ is different from zero. We shall say that a solution $(x_1,\ldots,x_n)$ of $(3)$ is *degenerate* if $\sum_{j\in J}\alpha_{ij}x_j=0$ for $i=1,\ldots,k$ and for a proper non-empty subset $J$ of $\{1,\ldots,n\}$, and *non-degenerate* otherwise. In §4 we shall deduce from Theorem 1 the following

**THEOREM 2.** *The number of non-degenerate solutions of $(3)$ is at most $C_2 = C_2(n, \Gamma)$, where $C_2$ is a number depending only on $n$ and $\Gamma$.*

For $k = 1$ Theorem 2 reduces to Theorem 1, hence Theorem 2 and Theorem 1 are equivalent.

In the remainder of this section it will be assumed that $n \geq 2$. In §4 we shall prove in an elementary way that Theorem 1 is equivalent also to the following theorem.

**THEOREM 3.** *All solutions of $(1)$ are contained in the union of at most $C_3 = C_3(n, \Gamma)$ $(n - 1)$-dimensional linear subspaces of $K^n$, where $C_3$ is a number depending only on $n$ and $\Gamma$.*