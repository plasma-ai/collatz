We recall that $\|\cdot\|$ denotes the distance to the nearest integer. This implies that

$$
\left|\sum_{n_i\in\{0,\ldots,9\}\backslash\{a_0\}}e(n_i\theta)\right|\leq 7+2\exp(-\|\theta\|^2/2)\leq 9\exp\left(-\frac{\|\theta\|^2}{20}\right).
$$

For the final inequality we used the convexity of $\exp(-x^2)$. We substitute this bound into our expression (10.2) for $F_Y$, which gives for $Y=10^k$

$$
\begin{aligned}
F_Y(t)&=\prod_{i=0}^{k-1}\frac{1}{9}\left|\sum_{n_i\in\{0,\ldots,9\}\backslash\{a_0\}}e(n_i10^it)\right|\\
&\leq\exp\left(-\frac{1}{20}\sum_{i=0}^{k-1}\|10^it\|^2\right).
\end{aligned}
$$

If $t=a/q_1q_2$ with $q_1>1$, $(q_1,10)=1$ and $(a,q_1)=1$, then $\|10^it\|\geq 1/q_1q_2$ for all $i$. Similarly, if $t=a/q_1q_2+\eta$ with $a,q_1,q_2$ as above, with $|\eta|<Y^{-2/3}/2$ and with $q=q_1q_2<Y^{1/3}$ then for $i\leq k/3$ we have $\|10^it\|\geq 1/q-10^i|\eta|\geq 1/2q$. However, if $\|10^it\|<1/20$ then $\|10^{i+1}t\|=10\|10^it\|$. Thus, for any interval $\mathcal I\subseteq[0,k/3]$ of length $\log q/\log 10$, there must be some integer $i\in\mathcal I$ such that $\|10^i(a/q+\eta)\|>1/200$. This implies that

$$
\sum_{i=0}^{k}\left\|10^i\left(\frac{a}{q}+\eta\right)\right\|^2\geq\frac{1}{10^5}\left\lfloor\frac{\log Y}{3\log q}\right\rfloor.
$$

Substituting this into the bound for $F$, and recalling we assume $q<Y^{1/3}$ gives the result. \hfill $\square$

**Lemma 10.2** (Markov moment bound). Let $J$ be a positive integer. Let $\lambda_{t,J}$ be the largest eigenvalue of the $10^J\times 10^J$ matrix $M_t$, given by

$$
(M_t)_{i,j}=
\begin{cases}
G(a_1,\ldots,a_{J+1})^t,&\text{if }i-1=\displaystyle\sum_{\ell=1}^{J}a_{\ell+1}10^{\ell-1},\ j-1=\displaystyle\sum_{\ell=1}^{J}a_{\ell}10^{\ell-1}\\
&\text{for some }a_1,\ldots,a_{J+1}\in\{0,\ldots,9\},\\
0,&\text{otherwise,}
\end{cases}
$$

where

$$
G(t_0,\ldots,t_J)=\sup_{|\gamma|\leq 10^{-J-1}}\frac{1}{9}\left|\frac{e\left(\sum_{j=0}^{J}t_j10^{-j}+10\gamma\right)-1}{e\left(\sum_{j=0}^{J}t_j10^{-j-1}+\gamma\right)-1}-e\left(\sum_{j=0}^{J}\frac{a_0t_j}{10^{j+1}}+a_0\gamma\right)\right|.
$$

Then we have that

$$
\sum_{0\leq a<10^k}F_{10^k}\left(\frac{a}{10^k}\right)^t\ll_{J,t}\lambda_{t,J}^k.
$$

*Proof.* We recall the product formula (10.3) with $Y=10^k$

$$
F_Y(\theta)=\prod_{i=1}^{k}\frac{1}{9}\left|\frac{e(10^i\theta)-1}{e(10^{i-1}\theta)-1}-e(a_0 10^{i-1}\theta)\right|,
$$

where we interpret the term in parentheses as 9 if $\|10^{i-1}\theta\|=0$. Writing $\theta=\sum_{i=1}^{k}t_i10^{-i}$ for $t_i\in\{0,\ldots,9\}$, we see that the $(k-j)^{th}$ term in the product depends only on $t_{k-j},\ldots,t_k$. Moreover, the value of the term is mainly dependent on the first few of these digits by continuity. Thus we may approximate the absolute