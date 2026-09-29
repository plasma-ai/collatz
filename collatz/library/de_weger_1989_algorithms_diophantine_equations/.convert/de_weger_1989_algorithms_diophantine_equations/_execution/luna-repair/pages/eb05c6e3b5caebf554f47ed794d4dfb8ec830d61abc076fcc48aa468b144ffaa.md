$$
\Lambda = \beta + \sum_{i=1}^{n} x_i \cdot \vartheta_i ,
$$

where $\beta, \vartheta_i \in \Omega_p$ such that $\beta/\vartheta_j, \vartheta_i/\vartheta_j \in \mathbb{Q}_p$ and $x_i \in \mathbb{Z}$ for all $i,j$, and $n \geq 2$. We assume that $\operatorname{ord}_p(\vartheta_i)$ is minimal for $i=n$, and that $\operatorname{ord}_p(\beta) \geq \operatorname{ord}_p(\vartheta_n)$. Put

$$
\vartheta'_i = -\vartheta_i/\vartheta_n \quad \text{for } i=1,\ldots,n-1,\quad \beta'=\beta/\vartheta_n ,
$$

$$
\Lambda' = \Lambda/\vartheta_n = \beta' - \sum_{i=1}^{n-1} x_i \cdot \vartheta'_i + x_n .
$$

Then $\beta', \vartheta'_i \in \mathbb{Z}_p$ for all $i$. As p-adic approximation lattices we take the lattices $\Gamma_\mu$ that were defined for the homogeneous case, i.e. for any $\mu \in \mathbb{N}_0$ the lattice $\Gamma_\mu$ that is associated to the matrix $\mathcal{B}_\mu$ (see Section 3.11). Further put

$$
\underline{y} = (0,\ldots,0,\beta'^{(\mu)})^T = \sum_{i=1}^{n} s_i \cdot \underline{c}_i \in \mathbb{Z}^{n} ,
$$

where $\underline{c}_1,\ldots,\underline{c}_n$ is a reduced basis of $\Gamma_\mu$, and $s_i \in \mathbb{R}$. By Lemma 3.5 or 3.6 we can compute a lower bound for $\ell(\Gamma,\underline{y})$. This is useful in view of the following lemma.

LEMMA 3.15. The set $\Gamma_\mu(\underline{y}) = \Gamma_\mu + \underline{y}$ is equal to the set

$$
\Gamma_\mu(\underline{y}) = \{(x_1,\ldots,x_n)^T \in \mathbb{Z}^n \mid \operatorname{ord}_p(\Lambda') \geq \mu \}.
$$

Proof. Let $\underline{x} = (x_1,\ldots,x_n)^T$ satisfy $\underline{x}-\underline{y} \in \Gamma_\mu$. Note that

$$
\underline{x}-\underline{y} = (x_1,\ldots,x_{n-1},x_n-\beta'^{(\mu)})^T .
$$

By Lemma 3.13 we have

$$
\operatorname{ord}_p\left(\sum_{i=1}^{n-1} x_i \cdot \vartheta'_i-(x_n-\beta'^{(\mu)})\right) \geq p^\mu .
$$

The left hand side is just $\operatorname{ord}_p(\Lambda')$, which proves the lemma. $\square$

Obviously, the length of the shortest vector in $\Gamma_\mu(\underline{y})$ (a translated lattice) is equal to $\ell(\Gamma_\mu,\underline{y})$ (unless in the case $\underline{y} \in \Gamma_\mu$, i.e. $s_i \in \mathbb{Z}$ for all $i$). We have the following useful lemma.