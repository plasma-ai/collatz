**§ 21. Proof of the corollaries**

To prove Theorem 2.2, we reduce it to Theorem 2.1 by eliminating the dependent logarithms. We may assume without loss of generality that $r$ is the maximal number of independent logarithms.

If $r = 1$, then some $\alpha \in \mathbb{K}^*$ satisfies

$$
\ln \alpha_j = \pm m_j \ln \alpha,\quad m_j \in \mathbb{N},\quad 1 \leq j \leq n,
$$

where $A = H_{\varkappa}(\alpha) \leq \min\{A_j : 1 \leq j \leq n\}$ and $|\Lambda| \geq |\ln \alpha|$. Then the estimate follows directly from Liouville's inequality (as in § 6):

$$
|\Lambda| \geq \exp(-D \ln 2 - A).
$$

Hence we shall assume that $n \geq r > 1$.

Let us consider the case $r = n$, $b_n = 0$. For example, suppose that $b_{n-1} \ne 0$. By induction, we can apply the estimate (2.3) for $n - 1$:

$$
\begin{aligned}
-\ln |\Lambda| &\leq C(n - 1)C_0D^2 A_1 \dots A_{n-1}\ln(1.5eB_{n-1}D\ln(eD)),\\
B_{n-1} &= \max\{|b_j|A_j/A_{n-1}: 1 \leq j \leq n - 1\} \geq 1
\end{aligned}
$$

(since for $j = n - 1$ we have $|b_{n-1}| \geq 1$). Estimating the component $1/A_{n-1}$ in $B_{n-1}$ by (5.3) and passing to $B$, we get

$$
-\ln |\Lambda| \leq C(n - 1)C_0D^2 A_1 \dots A_{n-1}\ln((1.5D\ln(eD))^2eBA_n). \qquad (21.1)
$$

The problem is whether we can introduce an extra factor $x = A_n \geq 0.16$ into the right-hand side of (21.1) and divide the expression under the logarithm sign by $x$. If so, the right-hand side of (21.1) is a function of the form $f(x) = ax\ln(b/x)$, which increases on the interval $1 \leq x \leq b/e$ (including $A_n$), and for $x = 1$ we simply get (21.1). Hence, if $A_n \geq 1$, then the estimate (2.5) is obtained from (21.1) by majorizing the logarithm by $2W_0$ and passing to $C(n) > 4e^2C(n - 1)$. If $0.16 \leq A_n \leq 1$, then we replace $A_n$ by 1 under the logarithm sign in (21.1) and introduce an extra factor $A_n$ as we pass to $C(n)$. This also yields (2.5), which completes the proof of the case $b_n = 0$.

Suppose now that $1 < r < n$. We may also assume that $b_i \ne 0$, $i > r$. Otherwise we omit the zero terms in the linear form and the factors $A_i \geq 0.16$ in the estimate, which is compensated by improving the estimate as we pass to $C(n')$ with a smaller number $n'$ of terms. Here the case $b_n = 0$ is similar to the situation when $r = n$. Moreover, using (2.4) for dependent logarithms, we get

$$
A_1 \dots A_n\xi_0(r)0.16^{r-n}D\ln(e^{n+4}D) \geq 1 \qquad (21.2)
$$

and similar estimates for a smaller number of factors.

The preliminary part of the proof is done as in § 6, using (21.2) instead of (5.1), (5.2). We may also assume that conditions (6.1)–(6.4) hold with (6.2) replaced (according to (21.2)) by

$$
B \geq 0.99\frac{1}{n\xi_0(r)}0.16^{n-r}C(n)C_0D,
$$