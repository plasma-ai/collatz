*Proof.* Since the convergences in (4) are uniform, we have

$$\lim_{i\to\infty}\frac{g_i}{\|g_i\|}\circ\frac{h_i}{\|h_i\|}=b_1b_2.$$

Observe the following: If $\{\gamma_i\}_{i=1}^{\infty}\subseteq\mathrm{GL}_d(\mathcal{K})$ and $\gamma_i/\lambda_i$ converge to a nonzero linear transformation for a sequence of scalars $\{\lambda_i\}_{i=1}^{\infty}\subset\mathcal{K}$, then $\gamma_i/\|\gamma_i\|$ is convergent, too. This proves the lemma. $\square$

This lemma implies that if $b_1,b_2\in\overline{\Gamma}$, and $b_1b_2\neq 0$, then $\lambda b_1b_2\in\overline{\Gamma}$. This property is crucial for us. Denote by $r$ the minimum of the ranks of the elements in $\overline{\Gamma}$. If $b_1\in\overline{\Gamma}$ is of rank $r$ and if $V^+(b_1)\cap V^-(b_2)\neq\{0\}$ for some $b_2\in\overline{\Gamma}$, then $b_1b_2=0$, whence $V^+(b_1)\subset V^-(b_2)$.

We will use the following lemma to construct the first element of $S'$. This lemma is a variant of [1, Lemma 5.15].

**Lemma 23.** Let $\mathbb{G}$ be a Zariski-connected algebraic group, and let $\rho_1,\ldots,\rho_m$ be irreducible representations defined over local fields $\mathcal{K}_i$. Let $\Gamma\leq\mathbb{G}(\mathbb{Q})$ be Zariski-dense. For each $1\leq i\leq m$ denote by $r_i$ the minimal rank of an element in $\overline{\rho_i(\Gamma)}$.

Then for each $1\leq i\leq m$ there is a $b_i\in\overline{\rho_i(\Gamma)}$ and there is a sequence of elements $\{h_j\}_{j=1}^{\infty}\subseteq\Gamma$ such that the following hold.

1. For each $1\leq i\leq m$, $V^+(b_i)\cap V^-(b_i)=\{0\}$ and $\dim V^+(b_i)=r_i$.

2. For each $1\leq i\leq m$, we have

$$\lim_{j\to\infty}\rho_i(h_j)/\|\rho_i(h_j)\|=b_i.$$

*Proof.* Let $1\leq k\leq m$ and assume that $\{h_j\}_{j=1}^{\infty}\subseteq\Gamma$ is a sequence such that for each $i$ we have $\rho_i(h_j)/\|\rho_i(h_j)\|\to b_i$ for some linear transformation $b_i$, and 1. holds for $i<k$. We show below that we can replace $\{h_j\}_{j=1}^{\infty}$ with another sequence such that 1. holds for $i=k$ as well. Then the Lemma follows by induction.

Let $\{h_j'\}_{j=1}^{\infty}\subseteq\Gamma$ be a sequence such that $\rho_k(h_j')/\|\rho_k(h_j')\|\to b_k'$, where $b_k'$ is a linear transformation of rank $r_k$. By taking a subsequence we can assume that $\rho_i(h_j')/\|\rho_i(h_j')\|\to b_i'$ for some linear transformation $b_i'$ for all $1\leq i\leq m$. Take two elements $g_1,g_2\in\Gamma$. We consider the sequence

$$\{\widetilde{h}_j=g_1h_j'g_2h_j\}_{j=1}^{\infty}$$

By Lemma 22 we get that for all $1\leq i\leq m$ we have

$$\rho_i(\widetilde{h}_j)/\|\rho_i(\widetilde{h}_j)\|\to\lambda_i\rho_i(g_1)b_i'\rho_i(g_2)b_i$$

provided $\rho_i(g_1)b_i'\rho_i(g_2)b_i\neq 0$. Then for each $i$, there is a nonempty Zariski-open subset $X_i$ of $\mathbb{G}(\mathcal{K}_i)$ such that for $g_2\in X_i$ we have

$$\rho_i(g_2)(V^+(b_i))\nsubseteq V^-(b_i').$$