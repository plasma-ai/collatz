**Théorème 2.1. (Critère cyclotomique)** *Soit $n > 4$ un entier distinct de $6$ et $12$. Une paire de Lehmer $(\alpha,\beta)$ est $n$-défectueuse si et seulement si $\Phi_n(\alpha,\beta) \in \{\pm 1,\pm P'(n)\}$. De plus, une paire de Lehmer $(\alpha,\beta)$ est 12-défectueuse si et seulement si $\Phi_{12}(\alpha,\beta) \in \{\pm 1,\pm 2,\pm 3,\pm 6\}$.*

*Démonstration.* $(\Rightarrow)$ : soit $n \in \mathbb{N}^*$ tel que $n > 4$ et $n \ne 6$ et soit $(\alpha,\beta)$ une paire de Lehmer $n$-défectueuse. Soit $r$ un diviseur premier de $\Phi_n$. On a donc $r \mid \tilde{u}_n$ et d’après la proposition précédente, $r$ ne divise pas $\alpha\beta$ et il existe $k \geq 0$ tel que $n = m_r r^k$. Comme $\tilde{u}_n$ n’admet pas de diviseur primitif, par minimalité de $m_r$ il vient :

$$
(2.15)\quad n = m_r r^k \text{ avec } k \geq 1,
$$

ou

$$
(2.16)\quad n = m_r \text{ et } r \mid (\alpha^2-\beta^2)^2.
$$

D’après le corollaire 2.3, on a donc :

$$
(2.17)\quad r =
\begin{cases}
P'(n) & \text{si } n \ne 12,\\
2 \text{ ou } 3 & \text{si } n = 12.
\end{cases}
$$

Il nous reste à montrer que $r$ divise exactement $\Phi_n$. Pour cela, on distingue les cas (2.15) et (2.16) :

• $n = m_r r^k$, $k \geq 1$ : tout d’abord, comme $m_r$ divise $n/r$, d’après le corollaire 2.2, $r$ divise $\tilde{u}_{n/r}$. On distingue alors les cas $r > 2$ et $r = 2$ :

– Si $r > 2$, d’après l’assertion 5 de la proposition 2.1, il vient que $r$ divise exactement $\tilde{u}_n/\tilde{u}_{n/r}$. Comme $\Phi_n$ divise également $\tilde{u}_n/\tilde{u}_{n/r}$, $r$ divise exactement $\Phi_n$.

– Si $r = 2$ et $2$ ne divise pas $(\alpha^2-\beta^2)^2$, d’après le corollaire 2.3, on a $m_2 = 3$ et donc $n = 3.2^k$, $k \geq 2$ (car $n \ne 6$). Par ailleurs, $\Phi_3 = \tilde{u}_3 = \alpha^2+\beta^2-\alpha\beta$. Donc comme $2$ ne divise ni $\alpha\beta$ ni $\alpha^2+\beta^2$, $\Phi_3$ est pair. De plus, $\Phi_3-\Phi_6 = 2\alpha\beta \equiv 2 \mod 4$. Donc $4$ divise $\Phi_3$ ou $\Phi_6$ et donc $4$ divise $\tilde{u}_3$ ou $\tilde{u}_6$. Dans tous les cas, $4$ divise $\tilde{u}_6$ (car $3 \mid 6 \Rightarrow \tilde{u}_3 \mid \tilde{u}_6$ d’après l’assertion 2 de la proposition 2.1). Enfin, toujours d’après l’assertion 2 de la proposition 2.1, comme $6$ divise $n/2$, $4$ divise également $\tilde{u}_{n/2}$ et d’après la proposition 2.1, $6, 2$ divise exactement $\tilde{u}_n/\tilde{u}_{n/2}$. Il en est donc de même pour $\Phi_n$.

– Enfin, si $r = 2$ et $2 \mid (\alpha^2-\beta^2)^2$, d’après le corollaire 2.3, $m_2 = 4$ et donc $n = 2^k$, $k \geq 3$. On démontre par récurrence sur $k$ que pour tout $k \geq 3$, $2$ divise exactement $\Phi_{2^k}$. En effet, comme $2$ divise $(\alpha-\beta)^2(\alpha+\beta)^2$, $2$ divise l’un des deux facteurs et donc $2$ divise $\alpha^2+\beta^2 = (\alpha-\beta)^2+2\alpha\beta = (\alpha+\beta)^2-2\alpha\beta$. Ainsi, $4$ divise $(\alpha^2+\beta^2)^2 = \alpha^4+\beta^4+2(\alpha\beta)^2$. Donc comme $\alpha\beta \equiv 2 \mod 4$, $2$ divise exactement $\Phi_8 = \alpha^4+\beta^4$. On montre de même que si $2$ divise $\alpha^{2^{k-1}}+\beta^{2^{k-1}} = \Phi_{2^k}$ alors $2$ divise exactement $\alpha^{2^k}+\beta^{2^k} = \Phi_{2^{k+1}}$.