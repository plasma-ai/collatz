From our choice of $\mathcal V$ and our hypothesis on $S'_1\cdots S'_{n+1}$, we deduce

$$
\frac{n+1}{d+1}L_0^{n-d}\operatorname{Card}\left(\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)\right)>2^nS'_1\cdots S'_{n+1}\geq(n+1)L_0^nL_1,
$$

hence

$$
\operatorname{Card}\left(\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)\right)>(d+1)L_0^dL_1.
$$

Combining this with the previous inequality, we deduce

$$
\operatorname{Card}\left(\left(\Sigma+(0\times T_\Phi)\right)/(0\times T_\Phi)\right)>(d+1)L_0^dL_1
$$

which implies $\mathcal W_1\neq0$.

Assume now $\Phi\neq0$; then $T_\Phi$ is a finite group, hence is contained in $K_{\mathrm{tors}}^*$, and, according to lemma 10.4, the number of distinct points in

$$
\left\{\alpha_1^{s_1}\cdots\alpha_{n+1}^{s_{n+1}};\ \underline{s}\in\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)\right\}
$$

modulo torsion is at least $(4\max\{S'_i\})^{-1}\operatorname{Card}\left(\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)\right)$. The hypothesis $L_0\geq4S'_i$ together with the previous lower bound, shows that this number is greater than

$$
(d+1)L_0^{d-1}L_1.
$$

We deduce that the number of elements in $\left(\Sigma+(\mathcal W_1\times T_\Phi)\right)/(\mathcal W_1\times T_\Phi)$ is greater than $(d+1)L_0^{d-1}L_1$; since we already know that $\delta$ is at least 1, we get a contradiction. From the condition $\mathcal W_1\times T_\Phi\neq K^d\times K^*$ we conclude $\Phi=0$ and $\delta<d$.

Let $\theta:\mathcal V\to K^d$ be the linear map which sends $(z_1,\ldots,z_{n+1})$ onto the point $(z_{n-d+1}+z_{n+1}\beta_{n-d+1},\ldots,z_n+[[illegible]]z_{n+1}\beta_n)$. Using once more the assumption that $e_1,\ldots,e_{n-d}$ are linearly independent modulo $\mathcal V$, we deduce that $\theta$ is surjective with kernel $K(\beta_1,\ldots,\beta_n,-1)$. We define $\mathcal W=\theta^{-1}(\mathcal W_1)$. Hence $\mathcal W$ is a vector subspace of $\mathcal V$, of dimension $\delta+1<d+1$, containing $(\beta_1,\ldots,\beta_n,-1)$, such that

$$
\operatorname{Card}\left(\left((\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1))+\mathcal W\right)/\mathcal W\right)\leq\frac{d+1}{\delta+1}L_0^{d-\delta}.
$$

We apply lemma 10.3 to the canonical map

$$
\psi:K^{n+1}/\mathcal W\longrightarrow K^{n+1}/\mathcal V
$$

with

$$
\mathcal C=\sigma_{\mathcal W}(\mathbb Z^{n+1}(\underline{S}'))=(\mathbb Z^{n+1}(\underline{S}')+\mathcal W)/\mathcal W,
$$

$$
\psi(\mathcal C)=\sigma_{\mathcal V}(\mathbb Z^{n+1}(\underline{S}'))=(\mathbb Z^{n+1}(\underline{S}')+\mathcal V)/\mathcal V
$$

and

$$
\mathcal C\cap\ker\psi=\sigma_{\mathcal W}(\mathbb Z^{n+1}(2\underline{S}'-1))\cap\ker\psi=(\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)+\mathcal W)/\mathcal W
$$

We get

$$
\begin{aligned}
\operatorname{Card}\left((\mathbb Z^{n+1}(\underline{S}')+\mathcal W)/\mathcal W\right)
&\leq \operatorname{Card}\left((\mathbb Z^{n+1}(\underline{S}')+\mathcal V)/\mathcal V\right)\cdot\operatorname{Card}\left((\mathcal V\cap\mathbb Z^{n+1}(2\underline{S}'-1)+\mathcal W)/\mathcal W\right)\\
&\leq \frac{d+1}{\delta+1}L_0^{d-\delta}\cdot\frac{n+1}{d+1}L_0^{n-d}\\
&\leq \frac{n+1}{\delta+1}L_0^{n-\delta}.
\end{aligned}
$$

Since $\dim\mathcal W=\delta+1<d+1$, this contradicts the minimality of $\dim\mathcal V$. $\square$

**1** The main proof In this section we prove the following result.