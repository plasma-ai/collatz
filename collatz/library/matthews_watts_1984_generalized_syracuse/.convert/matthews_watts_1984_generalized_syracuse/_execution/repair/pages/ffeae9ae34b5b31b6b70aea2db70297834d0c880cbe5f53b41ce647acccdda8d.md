Hence the series $\sum_{i=0}^{\infty}t_i(n)d^i$ is absolutely convergent to $s$, say. To prove that $n\ne s$, we first note that it suffices to assume that $T^K(n)\ne0$ for all $K\geq0$. Equations (2.2) and (2.3) then give

$$
n-\sum_{i=0}^{K-1}t_i(n)d^i
=n\prod_{i=0}^{K-1}\left(1-\frac{r_i(n)}{m_i(n)T^i(n)}\right).
\tag{2.10}
$$

However the infinite product $\prod_{i=0}^{\infty}\left(1-\frac{r_i(n)}{m_i(n)T^i(n)}\right)$ is absolutely convergent, as by Theorem 1(b), the series $\sum_{i=0}^{\infty}1/T^i(n)$ is absolutely convergent.

Hence $n-s\ne0$.

**3. Measure-theoretic results.** From now on we regard $T$ as a mapping $T:\mathbb{Z}_d\to\mathbb{Z}_d$ of the ring of $d$-adic integers. With the Haar measure on $\mathbb{Z}_d$ normalised so that $\mu(\mathbb{Z}_d)=1$, the congruence class $B(y,d^a)=\{x\in\mathbb{Z}_d\mid x\equiv y\pmod{d^a}\}$ has measure $1/d^a$.

**LEMMA 3.** $T$ is measure-preserving. (i.e. $T^{-1}(A)$ is measurable for each measurable subset $A$ of $\mathbb{Z}_d$ and $\mu(T^{-1}(A))=\mu(A)$.)

Proof. It suffices to verify the result for a congruence class. Then it is easily verified that

$$
T^{-1}(B(y,d^a))=\bigcup_{i=1}^{d}B\left(\frac{r_i+dy}{m_i},d^{a+1}\right),
$$

a disjoint union of $d$ congruence classes, each of measure $1/d^{a+1}$.

**LEMMA 4.** With $x_i(n)$ defined as in Section 2, and $x_{i_0},\ldots,x_{i_{K-1}}\in R_d$, we define

$$
\Delta_{x_{i_0},\ldots,x_{i_{K-1}}}
=\{n\in\mathbb{Z}_d\mid x_0(n)=x_{i_0},\ldots,x_{K-1}(n)=x_{i_{K-1}}\}.
\tag{3.1}
$$

Then

$$
\Delta_{x_{i_0},\ldots,x_{i_{K-1}}}
=B\left(\frac{r_{i_0}}{m_{i_0}}+\cdots+\frac{r_{i_{K-1}}d^{K-1}}{m_{i_0}\cdots m_{i_{K-1}}},d^K\right).
\tag{3.2}
$$

Proof. From (2.2), as $T^K(n)\in\mathbb{Z}_d$, we have for $n\in\mathbb{Z}_d$,

$$
n\equiv\sum_{i=0}^{K-1}t_i(n)d^i\pmod{d^K},
\quad\text{where}\quad
t_i(n)=\frac{r_i(n)}{m_0(n)\cdots m_i(n)}.
\tag{3.3}
$$

Then if $n\in\Delta_{x_{i_0},\ldots,x_{i_{K-1}}}$, we have

$$
x_0(n)=x_{i_0},\ldots,x_{K-1}(n)=x_{i_{K-1}}
$$

and hence

$$
m_0(n)=m_{i_0},\ldots,m_{K-1}(n)=m_{i_{K-1}}
\quad\text{and}\quad
r_0(n)=r_{i_0},\ldots,r_{K-1}(n)=r_{i_{K-1}}.
$$

Hence from (3.3)

$$
n\in B\left(\frac{r_{i_0}}{m_{i_0}}+\cdots+\frac{r_{i_{K-1}}d^{K-1}}{m_{i_0}\cdots m_{i_{K-1}}},d^K\right).
$$

The converse is also straightforward.

**LEMMA 5.** Let $A$ and $B$ be congruence classes in $\mathbb{Z}_d$, $A=B(a,d^\alpha)$, $B=B(b,d^\beta)$. Then, if $K\geq\beta$ we have

$$
\text{(i)}\quad
T^{-K}(A)\cap B
=\bigcup\Delta_{x_0(b),\ldots,x_{\beta-1}(b),c_\beta,\ldots,c_{K-1},x_0(a),\ldots,x_{\alpha-1}(a)},
\tag{3.4}
$$

where $c_\beta,\ldots,c_{K-1}\in R_d$, a disjoint union of $d^{K-\beta}$ congruence classes (mod $d^{K+\alpha}$),

$$
\text{(ii)}\quad
\mu(T^{-K}(A)\cap B)=\mu(A)\mu(B).
\tag{3.5}
$$

Proof. From (2.2), with $n$ replaced by $T^K(n)$, we have

$$
T^K(n)\equiv m_0(n)\cdots m_{K-1}(n)
\sum_{i=0}^{\alpha-1}t_{K+i}(n)d^i
\pmod{d^\alpha}.
\tag{3.6}
$$

Also

$$
a\equiv\sum_{i=0}^{\alpha-1}t_i(a)d^i\pmod{d^\alpha},
\tag{3.7}
$$

$$
b\equiv\sum_{i=0}^{\beta-1}t_i(b)d^i\pmod{d^\beta},
\tag{3.8}
$$

$$
n\equiv\sum_{i=0}^{\beta-1}t_i(n)d^i\pmod{d^\beta}.
\tag{3.9}
$$

Then $n\in T^{-K}(A)\cap B\Rightarrow T^K(n)\in A$ and $n\in B$

$\Rightarrow$ r.h.s. of (3.6) and (3.7) are congruent (mod $d^\alpha$)

and r.h.s. of (3.8) and (3.9) are congruent (mod $d^\beta$),

$$
\begin{aligned}
&\Rightarrow x_K(n)=x_0(a),\ldots,x_{K+\alpha-1}(n)=x_{\alpha-1}(a);\\
&\qquad x_0(n)=x_0(b),\ldots,x_{\beta-1}(n)=x_{\beta-1}(b).
\end{aligned}
$$