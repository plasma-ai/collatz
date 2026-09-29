value, there are usually several embeddings $\sigma$ of $k$ into $\mathbb{C}_p$ to which this place is associated; their number $d_v$ is the *local degree at $v$*; this is the degree of the extension $k_v/\mathbb{Q}_p$. Hence

$$
d=\sum_{v\mid p}d_v.
$$

The numbers $(|\alpha_1^{(p)}|_p,\ldots,|\alpha_d^{(p)}|_p)$ are the same as the numbers $(|\alpha|_v; v\mid p)$ where each $|\alpha|_v$ is repeated $d_v$ times; this can be written

$$
\prod_{i=1}^d(X-|\alpha_i^{(p)}|_p)=\prod_{v\mid p}(X-|\alpha|_v)^{d_v}.
$$

Let again $k$ be a number field of degree $d$. For each place $v$ of $k$ we have defined a local degree $d_v$ which satisfies

$$
\begin{cases}
d_v=[k_v:\mathbb{Q}_p] & \text{if } v\mid p,\\
d_v=[k_v:\mathbb{R}] & \text{if } v\in M_k^\infty.
\end{cases}
$$

The *product formula* reads

$$
\prod_{v\in M_k}|x|_v^{d_v}=1 \qquad\text{for }x\in k,\ x\ne0.
$$

The relations $d=\sum_{v\in M_k^\infty}d_v=\sum_{v\mid p}d_v$ can be generalized as follows : if $k'$ is a finite extension of $k$, one defines a map from $M_{k'}$ onto $M_k$ by mapping $w$ onto the restriction $v$ of $w$ on $k$; one writes : $w\mid v$; then

$$
\tag{3.1}
\sum_{w\mid v}[k'_w:k_v]=[k':k]
$$

(cf. for instance [L1] Chap. 2 §1 p.39 cor.1).

Let $\alpha$ be an algebraic number; when $k$ is a number field which contains $\alpha$, we define

$$
h(\alpha)=\frac{1}{d}\sum_{v\in M_k}d_v\log\max\{1,|\alpha|_v\}.
$$

This is the (Weil) *absolute logarithmic height* of the number $\alpha$. Using (3.1), one checks that it does not depend on the choice of the number field $k$ containing $\alpha$, but only on $\alpha$.

*Example.* For two rational integers $a,b$ which are relatively prime,

$$
h(a/b)=\log\max\{|a|,|b|\}.
$$

**Property 3.2.** — *For algebraic numbers $\alpha_1$ and $\alpha_2$,*

$$
\tag{3.3}
h(\alpha_1\alpha_2)\leq h(\alpha_1)+h(\alpha_2)
$$

*and*

$$
\tag{3.4}
h(\alpha_1+\alpha_2)\leq\log 2+h(\alpha_1)+h(\alpha_2).
$$

*Moreover, for any algebraic number $\alpha\ne0$ and for any $n\in\mathbb{Z}$,*

$$
\tag{3.5}
h(\alpha^n)=|n|h(\alpha).
$$

*Proof.* The upper bound (3.3) is a consequence of the upper bound

$$
\max\{1,xy\}\leq\max\{1,x\}\max\{1,y\}\qquad\text{for all }x\geq0,\ y\geq0,
$$