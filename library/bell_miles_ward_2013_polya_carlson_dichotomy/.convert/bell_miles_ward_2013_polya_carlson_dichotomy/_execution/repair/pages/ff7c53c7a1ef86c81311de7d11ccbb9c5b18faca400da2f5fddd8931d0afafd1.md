Moreover, since $|\xi_j|_v\ne 1$ for all $v\in P_j^\infty$, $j=1,\ldots,k$, there is a dominant term $w_J$ in the expansion (11), for which

$$
|w_J|=\prod_{j=1}^{k}|\xi_j|_{S_j^{\prime\prime}}\prod_{v\in P_j^\infty}\max\{|\xi_j|_v,1\}=\prod_{j=1}^{k}\prod_{v\in P_j^\infty\cup\mathcal{P}(\mathbb{K}_j)}\max\{|\xi_j|_v,1\},
$$

and $|w_J|>|w_I|$ for all $I\ne J$ (note that $\log|w_J|$ is the topological entropy, as given by [8]). Furthermore, by (11),

$$
\zeta_\theta(z)=\exp\left(\sum_{I\in\mathcal{I}}d_I\sum_{n\geqslant 1}\frac{f(n)(w_Iz)^n}{n}\right).
$$

If $S_j\setminus S_j'=\varnothing$ for all $j=1,\ldots,k$, then $f(n)\equiv 1$, and it follows immediately that $\zeta_\theta$ is rational.

Now suppose that $S_j\setminus S_j'\ne\varnothing$ for some $j$. As noted in Lemma 1, we need only exhibit a natural boundary at the circle of convergence for

$$
\sum_{I\in\mathcal{I}}d_I\sum_{n\geqslant 1}f(n)(w_Iz)^n
$$

to exhibit one for $\zeta_\theta(z)$. Moreover, $\limsup_{n\to\infty}f(n)^{1/n}=1$, so for each $I\in\mathcal{I}$, the series

$$
\sum_{n\geqslant 1}f(n)(w_Iz)^n
$$

has radius of convergence $|w_I|^{-1}$, and since $|w_J|^{-1}<|w_I|^{-1}$ for all $I\ne J$, this means that it suffices to show that the circle of convergence $|z|=|w_J|^{-1}$ is a natural boundary for $\sum_{n\geqslant 1}f(n)(w_Iz)^n$. But this is the case precisely when $\sum_{n\geqslant 1}f(n)z^n$ has the unit circle as a natural boundary, and this has already been dealt with by Lemma 17. $\Box$

We conclude with the following example.

**Example 18.** Suppose $X$ is a two dimensional solenoid, so $\widehat{X}\hookrightarrow\mathbb{Q}^{2}$. Consider an automorphism $\theta:X\to X$ dual to multiplication by the matrix $A=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ on $\widehat{X}$. In the case $X=\mathbb{T}^{2}$, $\theta$ is the well-known cat map which has dynamical zeta function

$$
\zeta_\theta(z)=\frac{(1-z)^2}{(1-\xi z)(1-\eta z)}, \tag{12}
$$

where $\xi=(3+\sqrt{5})/2$ and $\eta=\xi^{-1}=(3-\sqrt{5})/2$. More generally, the method of [11, Sec. 4] shows that there are natural $\mathbb{Z}[\xi^{\pm1}]$-module embed-
dings $\mathbb{Z}[\xi^{\pm1}]\hookrightarrow\widehat{X}\hookrightarrow\mathbb{Q}(\xi)$, where $\widehat{X}$ is considered as a $\mathbb{Z}[\xi^{\pm1}]$-module by identifying multiplication by $A$ with multiplication by $\xi$. Dynamically, this means that the cat map on $\mathbb{T}^{2}$ is always an algebraic factor of $(X,\theta)$. Further-
more, the places appearing in (10) are a subset of $\mathcal{P}^{\infty}(\mathbb{Q}(\xi))\cup\mathcal{P}(\mathbb{Q}(\xi))$ and, by expanding the product over infinite places, this formula simplifies to

$$
\operatorname{\mathsf{F}}_\theta(n)=(\xi^n+\eta^n-2)|\xi^n-1|_S,
$$