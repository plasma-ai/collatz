where we denote $\overline{A}_{l,\lambda}(z) := P(l,\lambda,q)A_{l,\lambda}(z)$, $\overline{B}_{l,\lambda}^{(p,t,u)}(z) := P(l,\lambda,q)B_{l,\lambda}^{(p,t,u)}(z)$ and

$\overline{R}_{l,\lambda}^{(p,t,u)}(z) := P(l,\lambda,q)R_{l,\lambda}^{(p,t,u)}(z)$. Furthermore, the division by $(1-q;q)_{\lfloor l/d\rfloor}^{-N}$ has no effect on the estimate of $|R_{l,\lambda}^{(p,t,u)}(z)|_v$ in Lemma 3, since $|(1-q;q)_{\lfloor l/d\rfloor}^{-N}|_v=1$, if $v$ is finite, and

$$
\left|\frac{1}{(1-q;q)_{\lfloor l/d\rfloor}^{N}}\right|_v
\leq \left(\frac{1}{1-|q|_v}\right)^{N\lfloor l/d\rfloor}
\leq c_8^l,
$$

if $v|\infty$. Now we can directly apply formula (15) of Lemma 2 and also restate formula (19) of Lemma 3 as

$$
\left|\overline{R}_{l,\lambda}^{(p,t,u)}(z)\right|_v
\leq c_9^{l+\lambda}|q|_v^{\lambda l+\frac{1}{2d}l^2-f(l,\lambda)}|z|_v^{\rho+1},
\qquad (21)
$$

where $\lambda l+\frac{1}{2d}l^2-f(l,\lambda)>0$, if we choose $\lambda=\lfloor\eta l\rfloor-c_{10}$ (as in Lemma 4) with

$$
\eta>\frac{1}{2d(d-n)}\bigl(n(1+nDU)-N-1\bigr).
\qquad (22)
$$

### 3. Proof of Theorem 1

In this section we shall prove Theorem 1. We consider a linear form

$$
L:=A+\sum_{p=0}^{d-1}\sum_{t=1}^{D}\sum_{u=0}^{U-1}B^{(p,t,u)}f^{<u>}(\alpha_tq^p)
\qquad (23)
$$

where $\underline{V}=(A,B^{(0,1,0)},\ldots,B^{(d-1,D,U-1)})\in K^{dDU+1}$, $\underline{V}\neq\underline{0}$. Lemma 4 tells us that the number of zeros of $\Delta_l(z)$ different from $z=0$ is less than $\binom{dDU+1}{2}$, and in our proof we shall use a point $z_0\neq0$, for which $\Delta_l(z_0)\neq0$. In order to work at such a point we shall iterate the functional equation (3) $k\in\mathbb{N}$ times by the operator $J_z$.

We denote $P(x)=x^d$ and $Q(x)=1+q_1x+\cdots+q_nx^n$, $n<d$, and then (3) implies

$$
\{1+q_1q^{-1}J_z+\cdots+q_nq^{-n}J_z^n-zJ_z^d\}f(z)=Q(q^{-1}),
$$

which leads us to an equation

$$
zf(q^dz)=-Q(q^{-1})+f(z)+a_1f(qz)+\cdots+a_nf(q^nz),
\qquad (24)
$$

where $a_j=q_j/q^j$, $j=1,\ldots,n$. This equation gives us a matrix representation

$$
J_zF(z)=\mathcal{A}(z)F(z),
\qquad (25)
$$