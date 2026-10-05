Note that these maps are well-defined. By Lemma 8.6, the dimension of the $\overline{\mathbb{Q}}$-vector space $\mathcal{I}^c(\delta_1,\delta_2)$ is at least equal to $\frac{c_1(\delta_1)}{2}\delta_2^N$, assuming that $\delta_2$ is large enough. It follows that

$$
\dim_{\overline{\mathbb{Q}}}\left(\prod_{j=0}^{\delta_1}\mathcal{I}^c(\delta_1,\delta_2)\right) \geq \frac{c_1(\delta_1)}{2}(\delta_1+1)\delta_2^N.
\tag{9.12}
$$

For every pair of nonnegative integers $(n,m)$, set

$$
\overline{\mathcal{J}}(n,m):=\overline{\mathbb{Q}}[\mathbf{Y},\mathbf{z}]_{n,m}/\mathcal{J}(n,m).
$$

Since $\mathcal{J}(\delta_1,\delta_2)$ and $\mathcal{I}(\delta_1,\delta_2)$ have same dimension, Lemma 8.7 implies that

$$
\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(2\delta_1,p-1)\leq 2^{t^2}\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(\delta_1,p-1).
$$

Now, if $\delta_2$ is sufficiently large, Lemma 8.6 ensures that

$$
\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(\delta_1,p-1)\leq 2c_1(\delta_1)p^N.
$$

On the other hand, the choice of $p$ ensures that

$$
2^{t^2}(2c_1(\delta_1)p^N)<\frac{c_1(\delta_1)}{2}(\delta_1+1)\delta_2^N
$$

and (9.12) implies that

$$
\dim_{\overline{\mathbb{Q}}}\left(\prod_{j=0}^{\delta_1}\mathcal{I}^c(\delta_1,\delta_2)\right)>\dim_{\overline{\mathbb{Q}}}\left(\overline{\mathbb{Q}}[\mathbf{Y},\mathbf{z}]_{2\delta_1,p-1}/\mathcal{J}(2\delta_1,p-1)\right).
$$

Hence the $\overline{\mathbb{Q}}$-linear map defined by

$$
(P_0(\mathbf{Y},\mathbf{z}),\ldots,P_{\delta_1}(\mathbf{Y},\mathbf{z}))\mapsto E'_p(\mathbf{Y},\mathbf{z})\bmod\mathcal{J}(2\delta_1,p-1)
$$

has a nontrivial kernel. We deduce the existence of polynomials $P_0,\ldots,P_{\delta_1}$ in $\mathcal{I}^c(\delta_1,\delta_2)$, not all zero, such that $E'_p\in\mathcal{J}(2\delta_1,p-1)$. By (9.11), we obtain that $E'_p(\Theta_l(\mathbf{z}),T_{\mathbf{k}_l-\mathbf{k}_{l_0}}\mathbf{z})=0$ for all $l\in\mathcal{Z}_1$, $l\geq l_0$. This ends the proof. $\square$

Let $E'$ be a formal power series satisfying the properties of Lemma 9.4 and let $v_0$ be the smallest index such that the polynomial $P_{v_0}$ is nonzero:

$$
v_0:=\min\{j:0\leq j\leq\delta_1\text{ and }P_j\neq 0\}.
\tag{9.13}
$$

Then the formal power series

$$
E(\mathbf{Y},\mathbf{z}):=\sum_{j=v_0}^{\delta_1}P_j(\mathbf{Y},\mathbf{z})F(\mathbf{Y},\mathbf{z})^{j-v_0}\in\overline{\mathbb{Q}}[\mathbf{Y}][[\mathbf{z}]]
\tag{9.14}
$$

is the auxiliary function that we were looking for. Note that we have

$$
E(\mathbf{Y},\mathbf{z})F^{v_0}(\mathbf{Y},\mathbf{z})=E'(\mathbf{Y},\mathbf{z}).
\tag{9.15}
$$