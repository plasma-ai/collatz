in the right-hand side of $(5.6.2)$ is a $p$-adic integer. Moreover, as $\frac{a_{k+s}}{i_1\cdot i_2\cdots i_n}=\frac{a_{k+s}}{j_1\cdot j_2\cdots j_n}$ whenever $j_1,j_2,\ldots,j_n$ is a permutation of $i_1,i_2,\ldots,i_n$, the sum $\sigma_s$ is a multiple of $n!$, i.e., $\frac{\sigma_s}{n!}\in\mathbb{Z}_p$. This proves the lemma. $\square$

The rest of the proof of the theorem follows from a general result of Y. Amice, [1]: The result implies that any $\mathcal{B}$-function is analytic of order 1; this constitutes the first claim of Theorem 5.5.

Indeed, according to [1, Ch. III, Sec. 10, Th. 3, Cor. 1(c)] the function $f(x)=\sum_{i=0}^{\infty}a_i\cdot i!\binom{x}{i}$ ($a_i\in\mathbb{Q}_p$) is locally analytic of order $n$ on $\mathbb{Z}_p$ (that is, $f(a+p^nh)=\sum_{i=0}^{\infty}p^{in}h^i\frac{f^{(n)}(a)}{i!}$ for $h\in\mathbb{Z}_p$) if and only if

$$\lim_{i\to\infty}\left(\frac{i}{p-1}\cdot\left(1-\frac{1}{p^n}\right)-\log_p\|a_i\|_p\right)=+\infty,$$

which obviously holds with $n=1$ for any $\mathcal{B}$-function $f$ in force of the definition of the class $\mathcal{B}$, see $(5.4.1)$. $\square$

Now we state the main result of the section.

**5.7 Theorem.** Let the function $f$ lie in $\mathcal{B}$. The function $f$ is ergodic on the sphere $S_{p^{-r}}(y)$ of sufficiently small[^7] radius $p^{-r}$ if and only if one of the following alternatives holds:

1. Whenever $p$ is odd, then simultaneously

   - $f(y)\equiv y\pmod{p^{r+1}}$,
   - $f'(y)$ generates the whole group of units modulo $p^2$.

2. Whenever $p=2$, then simultaneously

   - $f(y)\equiv y\pmod{2^{r+1}}$,
   - $f(y)\not\equiv y\pmod{2^{r+2}}$,
   - $f'(y)\equiv 1\pmod{4}$.

*Proof.* As it immediately follows from Theorem 5.5, for every $g\in\mathcal{B}$ and all $k\in\mathbb{Z}_p$, $k=1,2,3,\ldots$ the following equality holds

$$g(a+p^kh)=g(a)+g'(a)\cdot p^kh+p^{2k}h^2\cdot\hat{g}(h), \tag{5.7.1}$$

for a suitable $\mathcal{C}$-function $\hat{g}$ of variable $h$.[^8]

Since $f(y)=y+p^rz$ for a suitable $z\in\mathbb{Z}_p$ in view of Proposition 5.1, we deduce from $(5.7.1)$ that the following equalities hold:

$$f(y+p^rs+p^{r+1}S)=f(y)+(p^rs+p^{r+1}S)\cdot f'(y)+p^{2r}\cdot(s+pS)^2\cdot\hat{w}(s+pS)=
y+p^rz+p^rs\cdot f'(y)+p^{r+1}S\cdot f'(y)+p^{2r}\cdot v(s)+p^{2r+1}\cdot w(S), \tag{5.7.2}$$

---

[^7]: $p^{-r}<1$ in case $p>3$, and $p^{-r}<\frac{1}{p}$ in case $p\leq 3$

[^8]: Of course, coefficients of series $(5.4.1)$ that represents the function $p^{2k}\cdot g\in\mathcal{B}$ depend also on $a$ and $k$, but this is of no importance at the moment