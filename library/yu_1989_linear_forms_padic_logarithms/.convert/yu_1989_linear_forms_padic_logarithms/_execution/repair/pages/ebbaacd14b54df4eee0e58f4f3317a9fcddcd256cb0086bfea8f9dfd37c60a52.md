**Remark.** By the remark at the end of the last section, $(\beta^{p^\chi})^{p^{-\theta}z}=\exp(p^{-\theta}z\log\beta^{p^\chi})$ is a normal function.

**Proof.** (For details see Lemma 2 in Yu [36].) By considering $(\gamma-1)^p$ it is easy to verify that for integral $\gamma\in C_p$ we have

$$(1.5)\qquad \operatorname{ord}_p(\gamma^p-1)\geq\min\bigl(p\operatorname{ord}_p(\gamma-1),1+\operatorname{ord}_p(\gamma-1)\bigr).$$

The lemma is evidently true if $\chi=0$. If $\chi\geq1$, then we obtain by inductive use of (1.5) that

$$(1.6)\qquad \operatorname{ord}_p(\beta^{p^j}-1)\geq p^j/e_p\quad\text{for }j=0,1,\ldots,\chi-1.$$

On combining (1.6) for $j=\chi-1$ with (1.5) we obtain the required conclusion

$$\operatorname{ord}_p(\beta^{p^\chi}-1)\geq\min\left(\frac{p^\chi}{e_p},\frac{p^{\chi-1}}{e_p}+1\right)>\theta+\frac{1}{p-1}.$$

For later references, note that by (1.3) and (1.4) we have

$$(1.7)\qquad \theta\leq1\quad\text{and}\quad\frac{p^\chi}{e_p}\leq\frac{p^\chi}{e_p\theta}\leq2+\frac{1}{p-1}.$$

Let

$$G=N_{K_p/\mathbb Q}p-1=p^{f_p}-1.$$

It is well known (see Hasse [17], p. 220) that if $m$ is a positive rational integer with $(p,m)=1$, then $K_p$ contains the $m$th roots of unity if and only if $m\mid G$. In particular, $K_p$ contains the $G$th roots of unity. In the remaining part of this paper, let $\zeta$ be a fixed $G$th primitive root of unity in $K_p$.

For any integral elements $\alpha,\beta$ in $K_p$ we write

$$\alpha\equiv\beta\pmod p,$$

if $\operatorname{ord}_p(\alpha-\beta)\geq1$. Obviously, this defines an equivalence relation on

$$O_p=\{\alpha\in K_p\mid\operatorname{ord}_p\alpha\geq0\}.$$

**LEMMA 1.3.** For any $\alpha\in K_p$ with $\operatorname{ord}_p\alpha=0$, there exists $r\in\mathbb Z$ with $0\leq r<G$ such that

$$e_p\operatorname{ord}_p(\alpha\zeta^r-1)=\operatorname{ord}_p(\alpha\zeta^r-1)\geq1.$$

**Proof.** By Hasse [17], p. 153, 155, 220, we see that the set

$$\{0,1,\zeta,\zeta^2,\ldots,\zeta^{G-1}\}$$

is a complete residue system of $O_p$ mod $p$. Since $\operatorname{ord}_p\alpha=0$, there exists $r'\in\mathbb Z$ with $0\leq r'<G$ such that

$$\alpha\equiv\zeta^{r'}\pmod p.$$

Let $r\in\mathbb Z$ satisfy $r\equiv-r'\pmod G$ and $0\leq r<G$. We get then

$$\alpha\zeta^r\equiv1\pmod p,$$

and the lemma follows at once.

**1.4. A lemma for extrapolation.**

**LEMMA 1.4.** *Suppose that $\theta>0$ is a rational number, $q>0$ is a rational prime with $q\neq p$, and $M>0$, $R>0$ are rational integers with $q\mid R$. Suppose further that $F(z)$ is a $p$-adic normal function and*

$$(1.8)\qquad \min_{\substack{1\leq s\leq R,\ (s,q)=1\\ t=0,\ldots,M-1}}\left(\operatorname{ord}_p\frac{F^{(t)}(sp^\theta)}{t!}+t\theta\right)\geq\left(1-\frac1q\right)RM\theta+M\operatorname{ord}_pR!+(M-1)\frac{\log R}{\log p}.$$

*Then for all $l\in\mathbb Z$, we have*

$$\operatorname{ord}_pF\left(\frac{l}{q}p^\theta\right)\geq\left(1-\frac1q\right)RM\theta.$$

**Remark.** Here $\log R$ and $\log p$ denote the usual logarithms for positive real numbers.

**Proof.** By Theorem A of the Appendix, the unique polynomial $Q(z)$ of degree at most $\left(1-\frac1q\right)RM-1$ satisfying

$$Q^{(t-1)}(sp^\theta)=F^{(t-1)}(sp^\theta),\qquad 1\leq s\leq R,\ (s,q)=1,\quad 1\leq t\leq M$$

is given by the formula

$$(1.9)\qquad\begin{aligned}
Q(z)={}&\sum_{\substack{s=1\\(s,q)=1}}^R\sum_{t=1}^M\frac{F^{(t-1)}(sp^\theta)}{(t-1)!}(-1)^{M-t}(z-sp^\theta)^{t-1}\\
&\quad\times\left\{\prod_{\substack{j=1\\(j,q)=1\\j\neq s}}^R\left(\frac{z-jp^\theta}{(s-j)p^\theta}\right)^M\right\}\\
&\quad\times\sum_{h=1}^{M-t}(-1)^{h-1}
\sum_{\substack{\lambda_1+\cdots+\lambda_{M-t}=M-t\\
\lambda_i=0\ (i<h)\\
\lambda_i\geq1\ (i\geq h)}}
\prod_{i=1}^{M-t}\frac{1}{\lambda_i!}
\left(\frac{\partial}{\partial\eta}\right)^{\lambda_i}\\
&\qquad\qquad\times
\left\{(z-\eta)\prod_{\substack{k=1\\(k,q)=1\\k\neq s}}^R
\left(\frac{\eta-kp^\theta}{(s-k)p^\theta}\right)^M\right\}_{\eta=sp^\theta}.
\end{aligned}$$

where the second line of (1.9) reads as 1 when $t=M$. Let

$$E_s(z)=\prod_{\substack{k=1\\(k,q)=1\\k\neq s}}^R\frac{z-kp^\theta}{(s-k)p^\theta},$$

$$A_{s,t}(z)=(z-sp^\theta)^{t-1}(E_s(z))^M,$$

$$B_{s,\lambda}(z)=\frac{1}{\lambda!}\left(\frac{\partial}{\partial\eta}\right)^\lambda\{(z-\eta)(E_s(\eta))^M\}_{\eta=sp^\theta}.$$