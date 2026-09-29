where $\bar{b}_\nu=\bar{0}$ for all $\nu>u$. If $v$ is a place of $\mathbb{K}$ such that $|q|_v<1$, it follows that

$$
\|\bar{f}_\nu\|_v\leq c_{13}^{\nu+1} \tag{7.3}
$$

for some constant $c_{13}\geq 1$ depending on $v$ and (5.1). Furthermore, the recursion (7.2) implies that for any place $w$,

$$
\|\bar{f}_\nu\|_w\leq (2m+t)^{\delta(w)\nu}\|\bar{\zeta}_1\|_w^{\nu+1}\|q\|_w^{*\binom{\nu}{2}}, \tag{7.4}
$$

where $\delta(w)=1$ if $w\mid\infty$, $\delta(w)=0$ if $w$ is finite, and $\bar{\zeta}_1$ is a constant vector with coordinates in $\mathbb{K}$ depending on (5.1) (as are also other $\bar{\zeta}_i$ later).

Thus it follows that (5.1) has a unique analytic solution $\bar{f}(z)$ with components $f_i(z)$ converging in a neighbourhood of the origin in $\mathbb{K}_v$. By using (5.1) these can be continued and we have $f_i(z)\in\mathbb{K}_v$ for all $z\in\mathbb{K}$ satisfying $a(q^kz)\neq 0$, $k=0,1,\ldots$. Furthermore, for all those $z$,

$$
\bar{f}(z)=-\sum_{n=0}^{\infty}\frac{q^{s\binom{n}{2}}z^{sn}}{[a(z)]_{n+1}}(\mathcal{C}^{-1})^{n+1}\bar{b}(q^nz).
$$

We now construct Padé type approximations of the second kind for the components of $\bar{f}(z)$. These are given in the following

**LEMMA 7.1.** *Suppose that $0<\delta<1$, and let $n$ denote a positive integer. There exist polynomials $B(z)$ and $A_i(z)$, $i=1,\ldots,m$, in $\mathbb{K}[z]$ of degree $\leq mn$, not all identically zero, such that the components $L_i(z)$ of*

$$
\bar{L}(z)=B(z)\bar{f}(z)+\bar{A}(z),\qquad \bar{A}(z)={}^{t}(A_1(z),\ldots,A_m(z)),
$$

*satisfy*

$$
\operatorname{ord}L_i(z)\geq\sigma:=(m+1)n-[\delta n]. \tag{7.5}
$$

*Furthermore, if $\eta=((m+1-\delta)^3-m^3)/(6\delta)$ and a place $v_0$ is given, the following estimates are valid (in $H(B)$ and $|B|_v$ we denote by $B$ the vector having the coefficients of $B(z)$ as components):*

$$
H(B)\leq2^{O(n)}H(q)^{\eta n^2},\qquad \|B\|_w\leq1\quad\text{for all }w\neq v_0, \tag{7.6}
$$

*and*

$$
\|\bar{A}\|_w^*\leq c_{14}^{\delta(w)\eta}\|\bar{\zeta}_2\|_w^n\|q\|_w^{*m^2n^2/2}H(q)^{\epsilon(w)\eta n^2}, \tag{7.7}
$$

*where $\epsilon(v_0)=1$ and $\epsilon(w)=0$ if $w\neq v_0$. If $v\neq v_0$, then*

$$
\|\bar{L}(z)\|_v\leq2^{\delta(v)O(n)}c_{13}^{\sigma+1}\|z\|_v^\sigma\quad\text{for all }\|z\|_v<1/(2c_{13}). \tag{7.8}
$$

*The constants in $O(n)$ depend on the system (5.1).*

*Proof.* Write $B(z)=\sum_{j=0}^{mn}b_jz^j$ with unknown coefficients $b_j$. Then

$$
B(z)\bar{f}(z)=\sum_{\nu=0}^{\infty}\left(\sum_{j=0}^{\min(\nu,mn)}b_j\bar{f}_{\nu-j}\right)z^\nu,
$$