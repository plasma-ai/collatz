**Lemma 26.** *For all $1 \leq i$, we have*

$$
\begin{aligned}
T(n_i)&<k_i\cdot\frac{3}{4}\cdot\frac{1}{X_0},\\
T(n_i)+T(n_{i+1})&<(k_i+k_{i+1})\cdot\frac{3}{4}\cdot\frac{1}{X_0},\\
\text{or }T(n_i)+T(n_{i+1})+T(n_{i+2})&<(k_i+k_{i+1}+k_{i+2})\cdot\frac{3}{4}\cdot\frac{1}{X_0}.
\end{aligned}
$$

*Proof.* As in the proofs of Lemma 11 and Corollary 13, let $k_i$ be the exact number of o-steps following $n_i$ and $\ell_i$ the exact number of e-steps following them, such that we have

$$
n_{i+1}=C^{k_i+\ell_i}(n_i).
$$

If $k_i=1$, there exists a nonnegative integer $a$ with $n_i=4\cdot a+1$ such that $C^2(n_i)=3\cdot a+1$. Since $C^2(n_i)\geq X_0+1$, we have $n_i\geq\frac{4}{3}\cdot X_0+1>\frac{4}{3}\cdot X_0$ and, therefore, $T(n_i)<\frac{3}{4}\cdot\frac{1}{X_0}$.

If $k_i=3$, we know $T(n_i)<\frac{19}{9}\cdot\frac{1}{X_0}<3\cdot\frac{3}{4}\cdot\frac{1}{X_0}$.

If $k_i\geq4$, we have $T(n_i)<3\cdot\frac{1}{X_0}\leq k_i\cdot\frac{3}{4}\cdot\frac{1}{X_0}$.

This only leaves the case $k_i=2$ for further investigation. There we have $T(n_i)=\frac{5}{3}\cdot\frac{1}{n_i}$. If $\ell_i\geq2$, we know from the cited proofs that $n_i>2X_0$ and, therefore, $T(n_i)<\frac{5}{6}\cdot\frac{1}{X_0}<2\cdot\frac{3}{4}\cdot\frac{1}{X_0}$.

Thus, let $k_i=2$ and $\ell_i=1$. Then there exists a nonnegative integer $a$ with $n_i=8\cdot a+3$ and $n_{i+1}=9\cdot a+4$. If $k_{i+1}=1$, we have $n_{i+1}\geq\frac{4}{3}\cdot X_0+1$ and $n_i\geq\frac{32}{27}\cdot X_0+\frac{1}{3}>\frac{32}{27}\cdot X_0$. With this, we get

$$
T(n_i)<\frac{5}{3}\cdot\frac{27}{32}\cdot\frac{1}{X_0}=\frac{45}{32}\cdot\frac{1}{X_0}<2\cdot\frac{3}{4}\cdot\frac{1}{X_0}.
$$

In the case $k_i=2$ and $\ell_i=1$ we generally have $n_{i+1}>\frac{9}{8}\cdot n_i$. Thus, if $k_{i+1}\geq5$, we get

$$
\begin{aligned}
T(n_i)+T(n_{i+1})&<\left(\frac{5}{3}+3\cdot\frac{9}{8}\right)\cdot\frac{1}{X_0}=\frac{121}{24}\cdot\frac{1}{X_0}\\
&<7\cdot\frac{3}{4}\cdot\frac{1}{X_0}\leq(k_i+k_{i+1})\cdot\frac{3}{4}\cdot\frac{1}{X_0}.
\end{aligned}
$$

If $k_i=2,\ell_i=1$ and $k_{i+1}=4$, with the better estimate $T(n_{i+1})<\frac{65}{27}\cdot\frac{1}{n_{i+1}}$ the following inequality holds:

$$
\begin{aligned}
T(n_i)+T(n_{i+1})&<\left(\frac{5}{3}+\frac{65}{27}\cdot\frac{9}{8}\right)\cdot\frac{1}{X_0}=\frac{105}{24}\cdot\frac{1}{X_0}\\
&<6\cdot\frac{3}{4}\cdot\frac{1}{X_0}=(k_i+k_{i+1})\cdot\frac{3}{4}\cdot\frac{1}{X_0}.
\end{aligned}
$$

This leaves $k_i=2,\ell_i=2$ and $k_{i+1}\in\{2,3\}$. If $\ell_{i+1}\geq2$, we have $n_{i+1}>2X_0$ as above and, therefore, $n_{i+1}\geq2X_0+1$ and, hence, $n_i=\frac{8}{9}\cdot n_{i+1}-\frac{5}{9}>\frac{16}{9}\cdot X_0$. With this, we get

$$
T(n_i)<\frac{5}{3}\cdot\frac{9}{16}\cdot\frac{1}{X_0}<2\cdot\frac{3}{4}\cdot\frac{1}{X_0}.
$$