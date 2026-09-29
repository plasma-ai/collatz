prime. Note that for each $D$ at most one of the primes $2$, $3$, $5$, $7$ splits, so $t\leq 1$. In the final column of Table II we give for the splitting prime $p_i$ a generator $\pi_i$ of the ideal $\mathfrak{p}_i^{h_i}$. In Table III, when $\mathfrak{p}_i$ and $\mathfrak{p}_j$ are not principal, but $\mathfrak{p}_i\cdot\mathfrak{p}_j$ is, we give a generator of it. The autor is grateful to R.J. Kooman (Leiden) for checking these tables.

From Tables II and III it is easy to find all possibilities for $I$, $I'$ and $\alpha$. We may assume $I'=\emptyset$. In Table IV we give all possible $I$, $I_U$, $\alpha$ (we give primes $p_i$ instead of indices $i$). An asterisk (*) appears when $(\alpha)\neq(\alpha')$. The set $I_U$ is found by checking $G_\alpha$ (mod $p_i$) for all $p_i$.

There are 54 cases with $I=\emptyset$ (the "symmetric" cases), and 54 cases with $I\neq\emptyset$ (the "asymmetric" cases). We start with the symmetric cases. This incorporates all cases with $D=3,5,35,42,210$, when none of the primes $2$, $3$, $5$, $7$ splits in $\mathbb{Q}(\sqrt{D})$. Now, $t=0$, hence equation (7.10) becomes

$$
G_\alpha(n)=\frac{\alpha}{2\sqrt{D}}\cdot\epsilon^n-\frac{\alpha'}{2\sqrt{D}}\cdot\epsilon'^n=\pm\prod_{i\in I_U}p_i^{u_i}. \tag{7.22}
$$

With $A=\epsilon+\epsilon'\in\mathbb{Z}$, $B=N\epsilon=\epsilon\cdot\epsilon'=\pm1$, we have for all $n\in\mathbb{Z}$

$$
G_\alpha(n+2)=A\cdot G_\alpha(n+1)-B\cdot G_\alpha(n).
$$

Since $(\alpha)=(\alpha')$, there is an $n_0\in\mathbb{Z}$ such that $\alpha'=\pm\epsilon^{n_0}\cdot\alpha$. Hence

$$
|G_\alpha(n_0-n)|=|G_\alpha(n)|
$$

for all $n\in\mathbb{Z}$, which explains why we call these cases "symmetric". In this situation we can apply elementary congruence arguments, as explained in Section 4.5. We have the following result.

LEMMA 7.9. Let $\{p_1,\ldots,p_4\}=\{2,3,5,7\}$. Equation (7.1) with conditions (7.2) and $I=\emptyset$ has exactly 91 solutions, that appear in Table I marked with an asterisk (*).

Sketch of proof. In Table V we give the necessary data for these 54 cases. We explain this table, and leave many details to the reader to check. For each $p=2,3,5,7$ we give $\ell_1$, $n_1$, $a_1$, $h_2,\ldots,h_7$. If for a $p$ only $\ell_1$ is given, then $p^{\ell_1+1}\nmid G_\alpha(n)$ for all $n\in\mathbb{Z}$, and $p^{\ell_1}\mid G_\alpha(n)$ for at least one $n\in\mathbb{Z}$. If $n_1$, $a_1$ are given, then