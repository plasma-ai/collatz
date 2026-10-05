In this chapter we suppose $c_0$, $c_1$, $c_2$, $c_3$ to be real numbers satisfying the following conditions (4.2), (4.3), (4.4):

$$
\tag{4.2}
2\leq c_0\leq 2^4,\qquad 2\leq c_1\leq 7/2,\qquad c_2\geq 5/2,\qquad 2^4\leq c_3\leq 2^8;
$$

$$
\tag{4.3}
\begin{aligned}
\left(1-\frac{1}{c_3n}\right)\left(1-\frac{1}{h_1}\right)\left(1-\frac{1}{q}\right)^2
&\geq\left(\frac{1}{h_4}+\frac{1}{h_5}\right)\left(1+\frac{1}{c_0-1}\right)c_1
+\left(1+\frac{1}{c_0-1}\right)\frac{1}{c_2}\\
&\quad+\left(\frac{1}{q}+\frac{1}{c_0-1}\right)\left(1+\frac{1}{h_0}\right)
\left(2+\frac{1}{p-1}\right)\frac{1}{c_3};
\end{aligned}
$$

$$
\tag{4.4}
\begin{aligned}
c_1\geq{}&\left(1+\frac{1}{h_6}\right)\left(2+\frac{1}{p-1}\right)\\
&+\left\{2+\frac{1}{h_6}+\frac{\log h_0}{h_0}
+\frac{1}{h_0}\cdot\frac{\log q}{q}\right\}
\cdot\frac{2+\frac{1}{p-1}}{nq^n}\cdot\frac{1}{c_3}.
\end{aligned}
$$

The existence of such real numbers $c_0$, $c_1$, $c_2$, $c_3$ will be proved in Chapter 5.

Let

$$
\tag{4.5}
W^*=\max(W,n\log(2^{11}nqD)),
$$

where $W$ is a real number satisfying (0.9), and let $U$ be a real number satisfying

$$
\tag{4.6}
\begin{aligned}
U={}&(1+\varepsilon_1)(1+\varepsilon_2)c_0c_1c_2^nc_3^{2n+2}
\frac{n^{2n+2}}{n!}q^{2n}(q-1)\\
&\times\frac{G(2+1/(p-1))^n}{(f_p\log p)^{n+2}}
D^{n+2}V_1\ldots V_n(W^*)^2.
\end{aligned}
$$

**PROPOSITION 2.** *Suppose that (0.5)–(0.8) hold. Then*

$$
\operatorname{ord}_p(\alpha_1^{b_1}\ldots\alpha_n^{b_n}-1)<U.
$$

**4.2. Notations.** The following 6 formulas will be referred as (4.7).

$$
Y=\frac{e_pf_p\log p}{q^nD}U,
$$

$$
S=q\left[\frac{c_3nDW^*}{f_p\log p}\right],
$$

$$
T=\left[\frac{Uf_p\log p}{q^nD}\cdot\frac{1}{c_1c_3W^*\theta}\right]
=\left[\frac{Y}{c_1c_3W^*e_p\theta}\right],
$$

$$
\tag{4.7}
\begin{aligned}
L_j&=\left[\frac{Ue_pf_p\log p}{q^nD}\cdot\frac{1}{c_1c_2np^*SV_j}\right]
=\left[\frac{Y}{c_1c_2np^*SV_j}\right]\quad(1\leq j\leq n),\\
L&=\max_{1\leq j<n}L_j=L_1\quad(\text{see (0.2)}),
\end{aligned}
$$

$$
\begin{aligned}
X_0={}&\left(D\prod_{j=1}^{n}(L_j+1)\right)e^T
\left(1+\frac{(n-1)(B_nL_1+B'L_n)}{T}\right)^T\\
&\times\exp\left(p^*S\sum_{j=1}^{n}L_jV_j+nD\max_{1\leq j\leq n}V_j\right).
\end{aligned}
$$

The following 11 inequalities (4.8)–(4.18), which can be established in almost the same way as in § 3.2, will be required later. We give only the proofs of (4.11) and (4.14), and omit the proof of the rest.

$$
\tag{4.8}
(L_1+1-G)\ldots(L_n+1-G)\geq c_0G\left(1-\frac{1}{q}\right)S\binom{T+n-1}{n-1},
$$

$$
\tag{4.9}
\frac{1}{n}q^{n-1}ST\theta>
\left(1-\frac{1}{c_3n}\right)\left(1-\frac{1}{h_1}\right)\frac{1}{c_1}U,
$$

$$
\tag{4.10}
p^*S\sum_{j=1}^{n}L_jV_j\leq\frac{1}{c_1c_2}Y,
$$

$$
\tag{4.11}
T\leq\frac{1}{h_0}\left(2+\frac{1}{p-1}\right)\frac{1}{c_1c_3}Y,
$$

$$
\tag{4.12}
T\log\left(1+\frac{(n-1)q(B_nL_1+B'L_n)}{T}\right)
\leq\left(2+\frac{1}{p-1}\right)\frac{1}{c_1c_3}Y,
$$

$$
\tag{4.13}
nD\max_{1\leq j\leq n}V_j\leq\frac{1}{h_4}Y,
$$

$$
\tag{4.14}
\log(D(L_1+1)\ldots(L_n+1))\leq\frac{1}{h_5}Y,
$$

$$
\tag{4.15}
\left(\left(1-\frac{1}{q}\right)\frac{1}{n}q^{-J}T+1\right)\operatorname{ord}_p b_n
\leq\left(1+\frac{1}{h_6}\right)\frac{2+1/(p-1)}{nq^n}\cdot\frac{1}{c_1c_3}U,
$$

$$
\tag{4.16}
\begin{aligned}
\left(\left(1-\frac{1}{q}\right)\frac{1}{n}q^{-J}T+1\right)q^{J+k}S
\left(\frac{1}{p-1}+\left(1-\frac{1}{q}\right)\theta\right)\\
\leq\left(1+\frac{1}{h_6}\right)\left(2+\frac{1}{p-1}\right)\frac{1}{c_1}U,
\end{aligned}
$$

$$
\tag{4.17}
\begin{aligned}
\left(1-\frac{1}{q}\right)\frac{1}{n}q^{-J}T
\frac{\log(q^{J+k}S)}{\log p}\\
\leq\left(1+\frac{\log h_0}{h_0}+\frac{1}{h_0}\cdot\frac{\log q}{q}\right)
\frac{2+1/(p-1)}{nq^n}\cdot\frac{1}{c_1c_3}U.
\end{aligned}
$$

(In (4.15)–(4.17), $J$, $k$ are integers with $0\leq J\leq\frac{\log L_n}{\log q}$, $0\leq k\leq n-1.)

$$
\tag{4.18}
L_1+\ldots+L_{n-1}\leq T.
$$