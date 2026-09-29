*Then the numbers $1, f^{(\sigma)}(\alpha_j q^k)$, $1 \leq j \leq m$, $0 \leq k < d_0$, $0 \leq \sigma < s_{j,k}$, are linearly independent over $\mathbb{K}$. Moreover, if we write*

$$
\mathfrak{c}_1 =
\begin{cases}
\displaystyle \frac{8}{15}\sqrt{\frac{2}{mg_1}} & \text{if } p_d(x) \text{ is independent of } x,\\
0 & \text{otherwise,}
\end{cases}
\tag{1.20}
$$

$$
\mathfrak{c}_2 =
\begin{cases}
\displaystyle \frac{8}{15}\sqrt{\frac{2}{(m+\varepsilon_0)g_2}} & \text{if } p_0(x) \text{ and } Q(x) \text{ are independent of } x,\\
0 & \text{otherwise,}
\end{cases}
\tag{1.21}
$$

$$
C_0 = \frac{2d\mathfrak{D}^3\log |q|_w}{3((\mathfrak{c}_1+\mathfrak{c}_2)\log H(q))^2},
$$

*then for any $\varepsilon > 0$ there exists a positive constant $H_0 = H_0(P,Q,q,m,d_0,\alpha_j,s_{j,k},\varepsilon)$ such that for any vector*

$$
\bar{\eta}=(\eta_0,\eta_{j,k,\sigma})\in\mathbb{K}^{1+\sum_{j=1}^m\sum_{k=0}^{d_0-1}s_{j,k}}\setminus\{\bar{0}\},
$$

*the inequality*

$$
\left|\eta_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\eta_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)\right|_w\geq|\bar{\eta}|_w\exp(-(C_0+\varepsilon)(\log H)^2)
$$

*holds, where $H=\max\{H(\bar{\eta});H_0\}$.*

In particular, we obtain the following result for the function

$$
H_q(z)=\sum_{n=0}^{\infty}\frac{z^n}{n!q^{n(n+1)/2}}
$$

(see also [2], [11]).

**Corollary 1.4.** *Let $q$ be an integer in an imaginary quadratic field $\mathbb{K}$, $|q|>1$, let $d_0,s_0\in\mathbb{Z}_{>0}$, and suppose that numbers $\alpha_1,\ldots,\alpha_m\in\mathbb{K}^*$ satisfy the condition $\alpha_j\alpha_k^{-1}\notin q^{\mathbb{Z}}$ for $1\leq j,k\leq m$, $j\ne k$. Then the numbers $1,H_q^{(\sigma)}(\alpha_j)$, $1\leq j\leq m$, $0\leq\sigma<s_0$, and $H_q(\alpha_jq^k)$, $1\leq j\leq m$, $1\leq k<d_0$, are linearly independent over $\mathbb{K}$. Moreover, for any $\varepsilon>0$ there exists a positive constant $H_0=H_0(q,m,\alpha_j,d_0,s_0,\varepsilon)$ such that for any vector $\bar{\eta}=(\eta_0,\eta_{j,k,\sigma})\in\mathbb{Z}_{\mathbb{K}}^{1+(s_0+d_0-1)m}\setminus\{\bar{0}\}$ the inequality*

$$
\left|\eta_0+\sum_{j=1}^m\left(\sum_{\sigma=0}^{s_0-1}\eta_{j,0,\sigma}H_q^{(\sigma)}(\alpha_j)+\sum_{k=1}^{d_0-1}\eta_{j,k,0}H_q(\alpha_jq^k)\right)\right|\geq\exp(-(C_0+\varepsilon)(\log H)^2)
$$

*holds, where $H=\max\{H(\bar{\eta});H_0\}$ and $C_0=75m/(8\log|q|)$.*

Corollary 1.4 refines the corollary in [2] for the function $H_q(z)$, where the corresponding qualitative result was proved for the field $\mathbb{K}=\mathbb{Q}$ of rational numbers under the condition $|\alpha_j\alpha_k^{-1}|\notin |q|^{\mathbb{Z}}$, $j\ne k$. Note that in Corollary in [2], the values