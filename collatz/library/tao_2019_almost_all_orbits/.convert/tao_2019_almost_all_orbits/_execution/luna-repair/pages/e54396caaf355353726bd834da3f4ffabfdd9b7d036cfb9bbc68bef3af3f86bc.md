for all $j=1,\ldots,J$. The event $B_{y^{\alpha^{-1}}}$ occurs with probability $1-O(y^{-c})$, thanks to (1.19) and the fact that $\mathbf{N}_y\leq y^\alpha\leq N_0$. Summing the telescoping series, we conclude that

$$
\mathbb{P}(B_{y^{\alpha^{J-1}}})\geq 1-O(\log^{-c}y)
$$

(note that the $O(y^{-c})$ error can be absorbed into the $O(\log^{-c}y)$ term). By construction, $y\geq N_0^{1/\alpha^2}$ and $y^{\alpha^J}=x$, so

$$
\mathbb{P}(B_{x^{1/\alpha}})\geq 1-O(\log^{-c}N_0).
$$

If $B_{x^{1/\alpha}}$ holds, then $\operatorname{Pass}_{x^{1/\alpha}}(\mathbf{N}_x)$ lies in the Syracuse orbit $\operatorname{Syr}^{\mathbb{N}}(\mathbf{N}_x)$, and thus $\operatorname{Syr}_{\min}(\mathbf{N}_x)\leq \operatorname{Syr}_{\min}(\operatorname{Pass}_{x^{1/\alpha}}(\mathbf{N}_x))\leq N_0$. We conclude that for any $x\geq 2$, one has

$$
\mathbb{P}(\operatorname{Syr}_{\min}(\mathbf{N}_x)>N_0)\ll\log^{-c}N_0.
$$

By definition of $\mathbf{N}_x$ (and using the integral test to sum the harmonic series $\sum_{N\in 2\mathbb{N}+1\cap[x,x^\alpha]}\frac{1}{N}$), we conclude that

$$
\sum_{N\in 2\mathbb{N}+1\cap[x,x^\alpha]:\operatorname{Syr}_{\min}(N)>N_0}\frac{1}{N}
\ll\frac{1}{\log^c N_0}\log x
\tag{3.1}
$$

for all $x\geq 2$. Covering the interval $2\mathbb{N}+1\cap[1,x]$ by intervals of the form $2\mathbb{N}+1\cap[y,y^\alpha]$ for various $y$, we obtain the claim. $\square$

Now let $f:2\mathbb{N}+1\to[0,+\infty)$ be such that $\lim_{N\to\infty}f(N)=+\infty$. Set $\tilde{f}(x):=\inf_{N\in 2\mathbb{N}+1:N\geq x}f(N)$, then $\tilde{f}(x)\to\infty$ as $x\to\infty$. Applying Theorem 3.1 with $N_0:=\tilde{f}(x)$, we conclude that

$$
\sum_{N\in 2\mathbb{N}+1\cap[1,x]:\operatorname{Syr}_{\min}(N)>f(N)}\frac{1}{N}
\ll\frac{1}{\log^c\tilde{f}(x)}\log x
$$

for all sufficiently large $x$. Since $\frac{1}{\log^c\tilde{f}(x)}$ goes to zero as $x\to\infty$, we conclude from telescoping series that the set $\{N\in 2\mathbb{N}+1:\operatorname{Syr}_{\min}(N)>f(N)\}$ has zero logarithmic density, and Theorem 1.6 follows.

## 4. 3-ADIC DISTRIBUTION OF ITERATES

In this section we establish Proposition 1.9. Let $n,\mathbf{N},c_0,n'$ be as in that proposition; in particular, $n'\geq(2+c_0)n$. In this section we allow implied constants in the asymptotic notation, as well as the constants $c>0$, to depend on $c_0$.

We first need a tail bound on the size of the $n$-Syracuse valuation $\vec{a}^{(n)}(\mathbf{N})$:

**Lemma 4.1 (Tail bound).** *We have*

$$
\mathbb{P}(|\vec{a}^{(n)}(\mathbf{N})|\geq n')\ll 2^{-cn}.
$$

*Proof.* Write $\vec{a}^{(n)}(\mathbf{N})=(\mathbf{a}_1,\ldots,\mathbf{a}_n)$, then we may split

$$
\mathbb{P}(|\vec{a}^{(n)}(\mathbf{N})|\geq n')=\sum_{k=0}^{n-1}\mathbb{P}(\mathbf{a}_{[1,k]}<n'\leq\mathbf{a}_{[1,k+1]})
$$