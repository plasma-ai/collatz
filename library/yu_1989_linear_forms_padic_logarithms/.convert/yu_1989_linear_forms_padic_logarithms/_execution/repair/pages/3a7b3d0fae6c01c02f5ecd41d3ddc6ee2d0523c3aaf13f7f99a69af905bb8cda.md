$$
\tag{0.10}
W\geq
\begin{cases}
\displaystyle
\max\left\{
\log\left(1+\frac{4B}{5n}\right),\log B_0,\frac{f_p\log p}{D}
\right\},
&\displaystyle\text{if }\min_{1\leq j\leq n}\operatorname{ord}_p b_j>0,\\[6pt]
\displaystyle
\max\left\{
\log\left(1+\frac{4B}{5n}\right),\frac{f_p\log p}{D}
\right\},
&\displaystyle\text{if }\min_{1\leq j\leq n}\operatorname{ord}_p b_j=0.
\end{cases}
$$

To check this it is sufficient to reorder $\alpha_1,\ldots,\alpha_n; b_1,\ldots,b_n$ as $\alpha_{i_1},\ldots,\alpha_{i_n}; b_{i_1},\ldots,b_{i_n}$ so that $\operatorname{ord}_p b_{i_n}=\min_{1\leq j\leq n}\operatorname{ord}_p b_j$ and $V_{i_1}\leq\cdots\leq V_{i_{n-1}}$ and then to apply Theorem 2.

Studies with G. Wüstholz are in progress so as to remove the Kummer condition (0.6) and the appearance of $V_{n-1}^{+}$ in the bounds of Theorem 1. This can now be achieved by the recent work of Wüstholz concerning multiplicity estimates in connexion with Baker's theory of linear forms in logarithms of algebraic numbers. (See Wüstholz [35].) Furthermore it seems certain that a combination of Kummer theory with multiplicity estimates will yield very sharp effective bounds.

The research of this paper was done when I was enjoying the hospitality of the Max-Planck-Institut für Mathematik, Bonn, with the support of an Alexander von Humboldt-Fellowship. I am very grateful to Professor F. Hirzebruch, the director of the MPI, for his constant care and encouragement. I wish to thank Professor G. Wüstholz for suggesting the topic of the title and for helpful advice and also to thank Professors A. Baker, D. W. Masser, R. Tijdeman and M. Waldschmidt for their encouragement.

I am greatly indebted to the referee of this paper for helpful proposals to improve the exposition and to shorten some proofs.

**Chapter 1. $p$-Adic analysis**

In this chapter we work in $C_p$ introduced in the Introduction. Thus $C_p$ is a complete non-archimedean valued field of characteristic zero with residue class field of characteristic $p$, and $\operatorname{ord}_p z$ ($z\in C_p$) is the additive valuation of $C_p$ such that

$$
\operatorname{ord}_p p=1.
$$

Throughout this chapter, the variable $z$ takes values from $C_p$. If $\operatorname{ord}_p z\geq 0$, we say that $z$ is integral.

**1.1. $p$-Adic exponential and logarithmic functions in $C_p$.** We record the following facts, which can be found in Hasse [17], pp. 262–274.

(a) The exponential series

$$
\exp(z)=\sum_{n=0}^{\infty}\frac{z^n}{n!}
$$

has the region of convergence $\operatorname{ord}_p z>1/(p-1)$, where

$$
\exp(z_1+z_2)=\exp(z_1)\exp(z_2)\quad\text{and}\quad\operatorname{ord}_p(\exp(z)-1)=\operatorname{ord}_p z.
$$

(b) The logarithmic series

$$
\log(1+z)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}z^n}{n}
$$

has the region of convergence $\operatorname{ord}_p z>0$, where

$$
\log((1+z_1)(1+z_2))=\log(1+z_1)+\log(1+z_2).
$$

In the subregion $\operatorname{ord}_p z>1/(p-1)$,

$$
\operatorname{ord}_p\log(1+z)=\operatorname{ord}_p z.
$$

(c) For $\operatorname{ord}_p z>1/(p-1)$, we have

$$
\log\exp(z)=z\quad\text{and}\quad\exp(\log(1+z))=1+z.
$$

(d) For $\operatorname{ord}_p x>1/(p-1)$ and integral $z$, we define

$$
(1+x)^z=\exp(z\log(1+x)).
$$

(Note that, for $z\in\mathbb Z$, this definition coincides with the usual powers.) Thus, by (c), we have

$$
\log(1+x)^z=z\log(1+x).
$$

Furthermore for integral $z,z'$ and $x,x'$ with $\operatorname{ord}_p x>1/(p-1)$, $\operatorname{ord}_p x'>1/(p-1)$, we have

$$
\begin{aligned}
(1+x)^{z+z'}&=(1+x)^z(1+x)^{z'},&
(1+x)^{zz'}&=((1+x)^z)^{z'},\\
(1+x)^z(1+x')^z&=((1+x)(1+x'))^z.
\end{aligned}
$$

Note that for $\beta_1,\ldots,\beta_m\in C_p$, with

$$
\tag{1.1}
\operatorname{ord}_p(\beta_j-1)>1/(p-1)\quad(1\leq j\leq m)
$$

and integral $z_1,\ldots,z_m\in C_p$, we have

$$
\operatorname{ord}_p(\log\beta_j)=\operatorname{ord}_p(\beta_j-1)>1/(p-1)\quad(1\leq j\leq m),
$$

hence

$$
\operatorname{ord}_p(z_1\log\beta_1+\cdots+z_m\log\beta_m)>1/(p-1).
$$

Thus, by (d) and (a),

$$
\begin{aligned}
\tag{1.2}
\operatorname{ord}_p(\beta_1^{z_1}\cdots\beta_m^{z_m}-1)
&=\operatorname{ord}_p(\exp(z_1\log\beta_1+\cdots+z_m\log\beta_m)-1)\\
&=\operatorname{ord}_p(z_1\log\beta_1+\cdots+z_m\log\beta_m).
\end{aligned}
$$

**1.2. Normal series and functions.** For the $p$-adic analytic parts of the proofs of our theorems, instead of using Schnirelman integral [29] (see also Adams [1]), which yields a $p$-adic analogue of the Cauchy integral formula, we