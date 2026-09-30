*Proof of Proposition 9.5.* Let us observe that the function

$$
b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(z)^{(t^2+1)\delta_1}E(\Theta_l(z),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}z)
$$

is analytic on $\mathcal{D}(\xi,r_2)$, so it has a Taylor expansion on this polydisc of the form

$$
\tag{9.33}
b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(z)^{(t^2+1)\delta_1}E(\Theta_l(z),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}z)
=\sum_{\lambda\in\mathbb{N}^N}e_{\lambda,l}(z-\xi)^\lambda,
$$

with $e_{\lambda,l}\in\mathbb{C}$. Let $v_0$ be defined by (9.13). Then $F(\Theta_{l_0}(z),z)^{v_0}$ is analytic on $\mathcal{D}(\xi,r_2)$, so that

$$
\tag{9.34}
F(\Theta_{l_0}(z),z)^{v_0}
=\sum_{\lambda\in\mathbb{N}^N}a_\lambda(z-\xi)^\lambda,
$$

with $a_\lambda\in\mathbb{C}$. Using (9.6), we get that

$$
F(\Theta_l(z),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}z)
=F(\Theta_{l_0}(z),z),\quad \forall l\geq l_0.
$$

This equality is a priori valid for $z$ in $\mathcal{D}(\xi,\eta_l)$ (see Remark 9.2), but it extends to $\mathcal{D}(\xi,r_2)$ by analytic continuation. By (9.15), we thus have

$$
\tag{9.35}
E(\Theta_l(z),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}z)F(\Theta_{l_0}(z),z)^{v_0}
=E'(\Theta_l(z),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}z),
$$

for all $l\geq l_0$ and all $z\in\mathcal{D}(\xi,\eta_l)$. By (9.10), $F(\Theta_{l_0}(z),z)$ is nonzero and there thus exists at least one nonzero coefficient $a_\lambda$ in (9.34). Let us consider an index $\lambda_0$ such that $a_{\lambda_0}\ne0$ with $|\lambda_0|$ minimal. Multiplying both sides of (9.35) by $b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(z)^{(t^2+1)\delta_1}$, and identifying the coefficients in $(z-\xi)^{\lambda_0}$ in their power series expansion on $\mathcal{D}(\xi,r_2)$ with the help of (9.29), (9.33), and (9.34), we obtain that

$$
e_{0,l}a_{\lambda_0}=\epsilon_{\lambda_0,l},\quad \forall l\geq l_0.
$$

Since $\Theta_l(\xi)=\mathbf{R}_{\mathbf{k}_l}(\boldsymbol{\alpha})$, we infer from Lemma 9.8 and the fact that $p=\left\lfloor\frac{\delta_1^{1/N}\delta_2}{2^{(t^2+2)/N}}\right\rfloor$ (cf. Lemma 9.4), the existence of a real number $\beta_1>0$ that does not depend on $\delta_1,\delta_2$, and $l$, such that

$$
\tag{9.36}
\begin{aligned}
&\left|b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)^{(t^2+1)\delta_1}E(\mathbf{R}_{\mathbf{k}_l}(\boldsymbol{\alpha}),T_{\mathbf{k}_l}\boldsymbol{\alpha})\right|\\
&=\left|b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)^{(t^2+1)\delta_1}E(\Theta_l(\xi),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}\xi)\right|\\
&=|e_{0,l}|\\
&\leq e^{-\beta_1e^l\delta_1^{1/N}\delta_2},\quad \forall l\in\mathcal{Z}_1,\ l\gg\delta_1,\delta_2.
\end{aligned}
$$

Now, it just remains to find a lower bound for $\left|b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)^{(t^2+1)\delta_1}\right|$. By (9.26), there exists a positive real number $\beta_2$ that does not depend on $l$, $\delta_1$, and $\delta_2$, such that the degree of the polynomial $b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(z)^{(t^2+1)\delta_1}$ is at most equal to $\beta_2e^l\delta_1$. Furthermore, the height of its coefficients it at most equal to $\beta_3^l\delta_1$ for some positive real number $\beta_3$. Thus, there exists a positive real number $\beta_4$ such that

$$
\tag{9.37}
\log H\left(b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)^{(t^2+1)\delta_1}\right)\leq\beta_4e^l\delta_1.
$$

Each $\boldsymbol{\alpha}_i$ being by assumption regular w.r.t. (7.1.i), $b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)\ne0$ for all $l\geq l_0$. Since the numbers $b_{\mathbf{k}_l-\mathbf{k}_{l_0}}(\xi)$, $l\geq l_0$, belong to some fixed number