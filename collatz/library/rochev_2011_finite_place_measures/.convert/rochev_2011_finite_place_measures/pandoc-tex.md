# Linear independence measures for values of certain $q$-series

I. Rochev

## Abstract

We prove, in a quantitative form, linear independence results for values of a certain class of $q$-series, which generalize classical $q$-hypergeometric series. These results refine our recent estimates.

## Main result

Let $\mathbb K$ be an algebraic number field of degree $\varkappa=[\mathbb K:\mathbb Q]$, ${\mathcal M_\mathbb K}$ the set of all places of $\mathbb K$. For $v\in{\mathcal M_\mathbb K}$ we normalize the absolute value ${|\cdot|_v}$ as follows:

1.  $|p|_v=p^{-1}$ for finite $v|p$;

2.  $|x|_v=|x|$ for $x\in\mathbb Q$ if $v|\infty$.

Then for $\alpha\in\mathbb K^*$ we have the so-called product formula $$\begin{equation*}
%\label{eq-product-formula}
\prod_{v\in{\mathcal M_\mathbb K}}|\alpha|_v^{\varkappa_v}=1,
\end{equation*}$$ where $\varkappa_v=[\mathbb K_v:\mathbb Q_v]$ are the local degrees.

For a vector $\vec\alpha=(\alpha_0,\alpha_1,\ldots,\alpha_n)\in\mathbb K^{n+1}$ its (projective) absolute (multiplicative) height $H(\vec\alpha)$ is given by $$\begin{equation*}
H(\vec\alpha)=\prod_{v\in{\mathcal M_\mathbb K}}|\vec\alpha|_v^{\varkappa_v/\varkappa},\qquad|\vec\alpha|_v=\max\{|\alpha_0|_v,|\alpha_1|_v,\ldots,|\alpha_n|_v\}.
\end{equation*}$$ (In fact, by the product formula, $H(\cdot)$ is well defined on the projective space $\mathbb{KP}^n$.) In particular, for $\alpha\in\mathbb K$ its absolute height is given by $$\begin{equation*}
H(\alpha)=H\bigl((1,\alpha)\bigr)=\prod_{v\in{\mathcal M_\mathbb K}}\max\left\{|\alpha|_v^{\varkappa_v/\varkappa},1\right\}.
\end{equation*}$$ In view of the product formula, for $\alpha\in\mathbb K^*$ and any $v\in{\mathcal M_\mathbb K}$ we have the so-called fundamental inequality $$\begin{equation*}
\bigl|\log|\alpha|_v\bigr|\leqslant\frac\varkappa{\varkappa_v}\log H(\alpha).
\end{equation*}$$

Suppose $q\in\mathbb K$ and $w\in{\mathcal M_\mathbb K}$ satisfy $|q|_w>1$ and $|q|_v\leqslant 1$ for all $v\in{\mathcal M_\mathbb K}\setminus\{w\}$. Further assume that polynomials $P(x,y)\in\mathbb K[x,y]$, $Q(x)\in\mathbb K[x]$ satisfy $d:=\deg_yP(x,y)\geqslant 1$ and $P(n,q^n)Q(n)\ne0$ for all $n\in{\mathbb Z_{>0}}$. Put $$\begin{equation}
\label{eq-Pinz}
\Pi_n(z)=\prod_{k=1}^nP(k,z^k)/Q(k)\qquad(n\in{\mathbb Z_{\geqslant 0}})
\end{equation}$$ and consider the function $$\begin{equation*}
f(z)=\sum_{n=0}^\infty\frac{z^n}{\Pi_n(q)},\qquad z\in\mathbb C_w,
\end{equation*}$$ where $\mathbb C_w$ is the completion of the algebraic closure of $\mathbb K_w$.

The function $f(z)$ is entire. Indeed, let $$\begin{equation*}
P(x,y)=\sum_{\nu=0}^dp_\nu(x)y^\nu;
\end{equation*}$$ then for all sufficiently large $n\in{\mathbb Z_{>0}}$ we have $$\begin{equation*}
|p_d(n)|_w\geqslant H\bigl(p_d(n)\bigr)^{-\varkappa/\varkappa_w}\geqslant n^{-c},\qquad c=\mathrm{const}.
\end{equation*}$$ Hence for large $n$ we have $$\begin{equation*}
|P(n,q^n)|_w\geqslant\frac12n^{-c}|q|_w^{dn}
\end{equation*}$$ and the assertion follows.

In this note we prove the following theorem.

**Theorem 1**. *Assume that the polynomials $P(x,y),Q(x)$ satisfy (at least) one of the following two conditions:*

\(a\)  
*$p_d(x)$ does not depend on $x$, or*

\(b\)  
*$p_0(x)$ and $Q(x)$ do not depend on $x$.*

*Let $m\in{\mathbb Z_{>0}}$, $d_0\in\mathbb Z_{\geqslant d}$. Suppose numbers $\alpha_j\in\mathbb K^*$ and $s_{j,k}\in{\mathbb Z_{>0}}$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_0$) satisfy the following three conditions:*

\(i\)  
*$\alpha_i\alpha_j^{-1}\notin q^\mathbb Z$ for $i\ne j$,*

\(ii\)  
*$s_{j,k}\leqslant\deg p_d(x)$ for $1\leqslant j\leqslant m$ and $d\leqslant k<d_0$, and*

\(iii\)  
*if $\deg p_0(x)=\deg Q(x)$, then $\alpha_j\notin(a/b)q^{\mathbb Z_{>0}}$ for all $j$, where $a$ and $b$ are the leading coefficients of $p_0(x)$ and $Q(x)$, respectively.*

*Then the numbers $$\begin{equation*}
1,f^{(\sigma)}(\alpha_jq^k)\qquad(1\leqslant j\leqslant m,0\leqslant k<d_0,0\leqslant\sigma<s_{j,k})
\end{equation*}$$ are linearly independent over $\mathbb K$. Moreover, there exist (effective) positive constants $C_0=C_0(P,Q,q)$ and $H_0=H_0(P,Q,q,m,d_0,\alpha_j,s_{j,k})$ such that for any vector $\vec A=(A_0,A_{j,k,\sigma})\in\mathbb K^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec0\}$ we have $$\begin{equation*}
\left|A_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)\right|_w\geqslant|\vec A\,|_w\exp\left(-C_0m^{2/3}(\log H)^{4/3}\right),
\end{equation*}$$ where $H=\max\{H(\vec A\,),H_0\}$.*

In the case $\mathbb K=\mathbb Q$, $|\cdot|_w=|\cdot|$, $Q(x)=1$ the qualitative part of Theorem 1 was essentially proved by Bézivin [1]. Moreover, Bézivin’s result implies that in this case the corresponding assertion is valid (with $d_0=1$ and slightly more restrictive conditions posed on $\alpha_j$) even if the polynomial $P(x,y)$ does not satisfy conditions (a)–(b) of Theorem 1.

Recently the author [2] proposed a quantitative variant of Bézivin’s method; in particular, a weak version of Theorem 1 was proved, with the estimate of the form $\exp\bigl(-C_0m(\log H)^2\bigr)$. A modification of this method was proposed in [3] for the case when the polynomials $P(x,y),Q(x)$ do not depend on $x$. In this case a much stronger result than Theorem 1 is valid: the estimate for the linear form is polynomial in $H$ and the conditions posed on $q$ can be weakened. In [3] for simplicity only the case $\mathbb K=\mathbb Q$, ${|\cdot|_w=|\cdot|}$ was considered but extension to the general case is straightforward (cf., e. g., [4]).

Note that Theorem 1 allows one to describe all linear dependences (over $\mathbb K$) among values of the function $f(z)$ and its derivatives at points of the field $\mathbb K$ (if the number $q$ and the polynomials $P(x,y),Q(x)$ satisfy the aforementioned conditions). Indeed, the function $f(z)$ satisfies the functional equation $$\begin{equation}
\label{eq-functional-equation}
P\left(z\frac{\mathrm{d}}{\mathrm{d}z},D_q\right)\bigl(f(z)\bigr)=P(0,1)+Q\left(z\frac{\mathrm{d}}{\mathrm{d}z}\right)\bigl(zf(z)\bigr),\qquad D_qf(z):=f(qz),
\end{equation}$$ therefore, for any $\alpha\in\mathbb K^*$ and $s\geqslant\deg p_d(x)$ the number $f^{(s)}(\alpha)$ can be expressed as a linear combination of the numbers $1$, $f^{(\sigma)}(\alpha)$ with $0\leqslant\sigma<\deg p_d(x)$, and $f^{(\sigma)}(\alpha q^{-\nu})$ with $1\leqslant\nu\leqslant d$ and $\sigma\geqslant 0$. It follows that, given numbers $\beta_1,\ldots,\beta_l\in\mathbb K^*$ and $t\in{\mathbb Z_{>0}}$, there exist $\alpha_j$ and $s_{j,k}$ satisfying the conditions of Theorem 1 such that the numbers $f^{(\tau)}(\beta_j)$ ($1\leqslant j\leqslant l$, $0\leqslant\tau<t$) can be expressed as linear combinations of $1,f^{(\sigma)}(\alpha_jq^k)$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_0$, $0\leqslant\sigma<s_{j,k}$). Hence any relation $$\begin{equation*}
B_0+\sum_{j=1}^l\sum_{\tau=0}^{t-1}B_{j,\tau}f^{(\tau)}(\beta_j)=0
\end{equation*}$$ can be rewritten in the form $$\begin{equation*}
A_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)=0,
\end{equation*}$$ where $A_0,A_{j,k,\sigma}$ are certain linear combinations of $B_0,B_{j,\tau}$. It follows from Theorem 1 that the coefficients $B_0,B_{j,\tau}$ must satisfy the system of linear equations $A_0=A_{j,k,\sigma}=0$. In other words, all linear dependences among values of the function $f(z)$ and its derivatives at points of the field $\mathbb K$ follow from the functional equation (eq-functional-equation).

Theorem 1 is a simple consequence of results of [2]. Since the case $\deg_xP(x,y)=\deg Q(x)=0$ was considered in [3], in what follows we assume that $\deg_xP(x,y)+\deg Q(x)>0$. In Section 2 we summarize the required results from [2]. In Section 3 we use them to construct auxiliary linear forms. In the final section Theorem 1 is proved.

## Summary

Let $m\in{\mathbb Z_{>0}}$, $d_0\in\mathbb Z_{\geqslant d}$, $\alpha_j\in\mathbb K^*$ ($1\leqslant j\leqslant m$), $s_{j,k}\in{\mathbb Z_{>0}}$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_0$). By $\vec x$ denote the vector of variables $\vec x=(x_0,x_{j,k,\sigma})$, where $1\leqslant j\leqslant m$, $0\leqslant k<d_0$, $0\leqslant\sigma<s_{j,k}$. Furthermore, put $$\begin{gather*}
s_j=\max_{0\leqslant k<d_0}s_{j,k}\qquad(1\leqslant j\leqslant m),\\
S=s_1+\ldots+s_m.
\end{gather*}$$

Consider the polynomials $$\begin{gather}
\label{eq-un}u_n=u_n(z,\vec x)=\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\sigma!\binom n\sigma(\alpha_jz^k)^{n-\sigma}x_{j,k,\sigma}\in\mathbb K[z,\vec x],\\
\label{eq-vn}v_n=v_n(z,\vec x)=\Pi_n(z)\cdot\left(x_0+\sum_{k=0}^n\frac{u_k(z,\vec x)}{\Pi_k(z)}\right)\in\mathbb K[z,\vec x],
\end{gather}$$ where $\Pi_n(z)$ is given by (eq-Pinz).

### First case

Suppose the polynomial $P(x,y)$ satisfies condition (a) of Theorem 1, i. e., $$\begin{equation*}
P(x,y)=p_dy^d+\sum_{\nu=0}^{d-1}p_\nu(x)y^\nu,\qquad p_d\in\mathbb K^*.
\end{equation*}$$ Put $h=\deg Q(x)$, $$\begin{equation*}
g_1=\max\left\{\max_{1\leqslant\nu\leqslant d}\frac{\deg p_{d-\nu}(x)}\nu,\frac hd\right\}>0.
\end{equation*}$$

Further, let $\mathcal B$ be the backward shift operator given by $$\begin{equation*}
%\label{eq-mcB}
\mathcal B\bigl(\xi(n)\bigr)=\xi(n-1).
\end{equation*}$$ For $1\leqslant j\leqslant m$ and $k\in\mathbb Z$ introduce the difference operator $$\begin{equation*}
\mathcal A_{k,j}=\mathcal I-\alpha_jq^k\mathcal B,
\end{equation*}$$ where $\mathcal I$ is the identity operator, $\mathcal I\bigl(\xi(n)\bigr)=\xi(n)$.

Finally, for $l\geqslant 0$, $n\geqslant(S+mh)l+m\sum_{k=0}^{l-1}\lfloor g_1k\rfloor$ put $$\begin{equation*}
%\label{eq-vln-first-case}
v_{l,n}(\vec x)=\prod_{k=0}^{l-1}\prod_{j=1}^m\mathcal A_{d_0-1-d-k,j}^{s_j+h+\lfloor g_1k\rfloor}\bigl(v_n(q,\vec x)\bigr):=\left(\prod_{k=0}^{l-1}\prod_{j=1}^m\mathcal A_{d_0-1-d-k,j}^{s_j+h+\lfloor g_1k\rfloor}\right)\bigl(v_n(q,\vec x)\bigr)\in\mathbb K[\vec x].
\end{equation*}$$

Then we have the following lemma.

**Lemma 1**. *Assume that $\vec\omega=(\omega_0,\vec\omega_1)=(\omega_0,\omega_{j,k,\sigma})\in\mathbb C_w^{1+\sum_{j,k}s_{j,k}}$ satisfies $$\begin{equation*}
\omega_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)=0.
\end{equation*}$$ Then for all $l\geqslant 0$, $n\geqslant(S+mh)l+m\sum_{k=0}^{l-1}\lfloor g_1k\rfloor$ we have the estimate $$\begin{equation*}
|v_{l,n}(\vec\omega)|_w\leqslant|\vec\omega_1|_w|q|_w^{-ln+mg_1l^3/6+c(n+1)},
\end{equation*}$$ where the constant $c>0$ depends only on the polynomials $P,Q$ and the numbers $q,m,d_0,\alpha_j,s_{j,k}$.*

*Proof.* See [2, Lemma 3.2]. ◻

*Remark 1*. Note that an estimate of the form $$\begin{equation*}
|v_{l,n}(\vec\omega)|_w\ll_l|\vec\omega_1|_w|q|_w^{-ln+cn}
\end{equation*}$$ is trivial. Indeed, we have $$\begin{equation*}
%\label{eq-tail-of-series}
v_n(q,\vec\omega)=-\sum_{j=n+1}^\infty\frac{u_j(q,\vec\omega)}{\prod_{k=n+1}^jP(k,q^k)/Q(k)}=\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}A_{j,k,\sigma},
\end{equation*}$$ where every $A_{j,k,\sigma}$ has an asymptotic expansion of the form $$\begin{equation*}
A_{j,k,\sigma}\sim\sum_{i=0}^\infty P_i(n)(\alpha_jq^{k-d-i})^n\qquad\text{as $n\to\infty$},
\end{equation*}$$ with $P_i(z)\in\mathbb K[z]$, $\deg P_i\leqslant\sigma+h+g_1i$. The required estimate follows immediately.

### Second case

In this subsection we assume that the polynomials $p_0(x)=p_0$ and $Q(x)=1$ do not depend on $x$. Put $$\begin{gather*}
\varepsilon_0=\begin{cases}
0&\text{if $p_0=0$},\\
1&\text{if $p_0\ne0$},
\end{cases}\\
g_2=\max_{1\leqslant\nu\leqslant d}\frac{\deg p_\nu(x)}\nu>0.
\end{gather*}$$

For $0\leqslant j\leqslant m$ and $k\in\mathbb Z$ introduce the difference operator $$\begin{equation*}
\mathcal A_{k,j}=\begin{cases}
\mathcal I-p_0z^k\mathcal B&\text{if $j=0$},\\
\mathcal I-\alpha_jz^k\mathcal B&\text{if $1\leqslant j\leqslant m$},
\end{cases}
\end{equation*}$$ where $\mathcal I,\mathcal B$ are same as above. Note that if $p_0=0$, then $\mathcal A_{k,0}=\mathcal I$.

For $l\geqslant 0$, $n\geqslant(S+\varepsilon_0)l+(m+\varepsilon_0)\sum_{k=0}^{l-1}\lfloor g_2k\rfloor$ put $$\begin{equation*}
v_{l,n}=v_{l,n}(z,\vec x)=\prod_{k=0}^{l-1}\prod_{j=0}^m\mathcal A_{k,j}^{s_j+\lfloor g_2k\rfloor}(v_n)\in\mathbb K[\vec x][z],\qquad s_0:=1.
\end{equation*}$$

Define the ($z$-)*order* of a formal Laurent series $\xi(z)=\sum_{n\in\mathbb Z}a_nz^n\ne0$ as $$\begin{equation*}
\mathop{\mathrm{ord}}_z\xi(z)=\min\{n\mid a_n\ne0\};
\end{equation*}$$ furthermore, put $\mathop{\mathrm{ord}}_z0=+\infty$.

Then the following assertion holds.

**Lemma 2**. *For all $l\geqslant 0$, $n\geqslant(S+\varepsilon_0)l+(m+\varepsilon_0)\sum_{k=0}^{l-1}\lfloor g_2k\rfloor$ we have $$\begin{equation*}
\mathop{\mathrm{ord}}_zv_{l,n}\geqslant ln-(m+\varepsilon_0)g_2l^3/6-c(n+1),
\end{equation*}$$ where the constant $c>0$ depends only on the polynomial $P$ and the numbers $m,d_0,s_{j,k}$.*

*Proof.* See [2, Lemma 3.3]. ◻

### Non-vanishing lemma

For $n\geqslant 1$ put $$\begin{equation*}
V_n=V_n(z,\vec x)=\det(v_{i+j})_{i,j=0}^{n-1}\in\mathbb K[z,\vec x].
\end{equation*}$$

Then we have the following non-vanishing lemma.

**Lemma 3**. *Assume that the polynomials $P,Q$ and the numbers $\alpha_j,s_{j,k}$ satisfy the conditions of Theorem 1, $\vec\omega\in\mathbb C_w^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec0\}$. Then for any $n_0\in{\mathbb Z_{>0}}$ there is an integer $n$ within the range $n_0\leqslant n\leqslant c_1n_0+c_0$ such that $V_n(q,\vec\omega)\ne0$, where $c_1=c_1(P,Q),c_0=c_0(Q,m,d_0,s_{j,k})$ are certain positive constants.*

*Proof.* See [2, Lemma 4.3]. ◻

## Main proposition

We begin with some notation. Suppose $$\begin{equation*}
A(\vec z\,)=A(z_1,\ldots,z_n)=\sum_{\vec\nu}A_{\vec\nu}z_1^{\nu_1}\ldots z_n^{\nu_n}\in\mathbb K[\vec z\,]
\end{equation*}$$ is a polynomial; then for $v\in{\mathcal M_\mathbb K}$ we put $$\begin{equation*}
|A|_v=\begin{cases}
\sum_{\vec\nu}|A_{\vec\nu}|_v&\text{if $v|\infty$},\\
\max_{\vec\nu}|A_{\vec\nu}|_v&\text{if $v\nmid\infty$}.
\end{cases}
\end{equation*}$$ Furthermore, put $$\begin{gather*}
H(A)=\prod_{v\in{\mathcal M_\mathbb K}}|A|_v^{\varkappa_v/\varkappa},\\
H_w(A)=\prod_{v\in{\mathcal M_\mathbb K}\setminus\{w\}}|A|_v^{\varkappa_v/\varkappa}.
\end{gather*}$$

In the following proposition we assume the hypotheses of Theorem 1; we also keep the notation from the previous section.

**Proposition 1**. *There exists a constant $g_0=g_0(P,Q)\in{\mathbb Z_{>0}}$ such that for any positive integers $l,n$ with $n\geqslant mg_0l^2+Sl$ there is a linear form $L_{l,n}(\vec x)\in\mathbb K[\vec x]$ satisfying the following three conditions:*

1.   *For any $\vec\omega=(\omega_0,\vec\omega_1)=(\omega_0,\omega_{j,k,\sigma})\in\mathbb C_w^{1+\sum_{j,k}s_{j,k}}$ such that $$\begin{equation*}
    \omega_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)=0
    \end{equation*}$$ we have $$\begin{equation*}
    |L_{l,n}(\vec\omega)|_w\leqslant|\vec\omega_1|_w|q|_w^{-ln+mg_0l^3/2+O(n)}.
    \end{equation*}$$*

2.   *The following estimates are valid: $$\begin{gather*}
    H(L_{l,n})\leqslant H(q)^{dn^2/2+O(n^{3/2})},\\
    H_w(L_{l,n})\leqslant H(q)^{O(n\log n)}.
    \end{gather*}$$*

3.   *For any $\vec\omega\in\mathbb C_w^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec0\}$ and $l_0,n_0\in{\mathbb Z_{>0}}$ with $n_0\geqslant mg_0l_0^2+Sl_0$ there exists an integer $n$ with $n_0\leqslant n\leqslant g_0n_0+O(1)$ such that $L_{l_0,n}(\vec\omega)\ne0$.*

*The constants in the Landau symbols $O(\cdot)$ depend only on $P,Q,q,m,d_0,\alpha_j,s_{j,k}$.*

*Remark 2*. In fact, the inequality $n\leqslant g_0n_0+O(1)$ in condition [condition-3-proposition] of Proposition 1 can be replaced by $n\leqslant n_0+O(l_0)$ (cf., e. g., [3, Section 3]).

The proof of the proposition is divided into two parts according to whether the polynomials $P,Q$ satisfy condition (a) or (b) of Theorem 1. Before we proceed let us make some preliminary remarks.

Without loss of generality we can assume that $Q(x)\in{\mathbb Z_\mathbb K}[x]$. Furthermore, let $D\in{\mathbb Z_{>0}}$ be a general denominator of the numbers $\alpha_j$ and coefficients of the polynomial $P(x,y)$. Put $$\begin{equation*}
I_n=D^n\prod_{k=1}^nQ(k)\in{\mathbb Z_\mathbb K}\setminus\{0\}.
\end{equation*}$$ It follows from (eq-un)–(eq-vn) that $I_nv_n\in{\mathbb Z_\mathbb K}[z,\vec x]$. Moreover, $v_n$ is homogeneous in $\vec x$ with $\deg_{\vec x}v_n=1$, $\deg_zv_n=dn^2/2+O(n)$.

### Case (a)

We keep the notation from Subsection 2.1. Let us show that we can take $$\begin{equation*}
L_{l,n}(\vec x)=q^{\sum_{k=0}^{l-1}\sum_{j=1}^m(s_j+h+\lfloor g_1k\rfloor)(k+1)}v_{l,n}(\vec x).
\end{equation*}$$

It follows from Lemma 1 that condition [condition-1-proposition] of the proposition holds (provided that $g_0$ is large enough).

Further, since $$\begin{equation*}
L_{l,n}(\vec x)=\prod_{k=0}^{l-1}\prod_{j=1}^m(q^{k+1}\mathcal I-\alpha_jq^{d_0-d}\mathcal B)^{s_j+h+\lfloor g_1k\rfloor}\bigl(v_n(q,\vec x)\bigr),
\end{equation*}$$ it is readily seen that $I_nL_{l,n}(\vec x)=A(q,\vec x)$ for some polynomial $A(z,\vec x)\in{\mathbb Z_\mathbb K}[z,\vec x]$ with $\deg_zA\leqslant dn^2/2+mg_1l^3/3+O(n)=dn^2/2+O(n^{3/2})$. Hence for finite $v\in{\mathcal M_\mathbb K}$ we have $$\begin{equation*}
|L_{l,n}|_v\leqslant|I_n|_v^{-1}\max\{|q|_v,1\}^{dn^2/2+O(n^{3/2})}.
\end{equation*}$$

For a polynomial $A(\vec z\,)=A(z_1,\ldots,z_n)=\sum_{\vec\nu}A_{\vec\nu}z_1^{\nu_1}\ldots z_n^{\nu_n}\in\mathbb K[\vec z\,]$ put $$\begin{equation*}
\mathcal L(A)=\sum_{\vec\nu}\hbox{\vrule width.4pt%
 \vbox{{\hrule height.4pt}\vskip 3pt\hbox{\,$\mathstrut A_{\vec\nu}$\,}}\vrule width.4pt},
\end{equation*}$$ where $\hbox{\vrule width.4pt%
 \vbox{{\hrule height.4pt}\vskip 3pt\hbox{\,$\mathstrut \alpha$\,}}\vrule width.4pt}=\max_{v|\infty}|\alpha|_v$ (in other words, $\hbox{\vrule width.4pt%
 \vbox{{\hrule height.4pt}\vskip 3pt\hbox{\,$\mathstrut \alpha$\,}}\vrule width.4pt}$ is the maximum of absolute values of $\alpha$’s conjugates). It follows from (eq-un)–(eq-vn) that $\mathcal L(v_n)\leqslant\exp\bigl(O(n\log n)\bigr)$. Hence for archimedean $v\in{\mathcal M_\mathbb K}$ we have $$\begin{equation*}
|v_n(q,\cdot)|_v\leqslant\max\{|q|_v,1\}^{dn^2/2+O(n)}\exp\bigl(O(n\log n)\bigr).
\end{equation*}$$ This implies that $$\begin{equation*}
|L_{l,n}|_v\leqslant\max\{|q|_v,1\}^{dn^2/2+O(n^{3/2})}\exp\bigl(O(n\log n)\bigr).
\end{equation*}$$

Taking into account the estimate $$\begin{equation*}
\prod_{v\nmid\infty}|I_n|_v^{-\varkappa_v/\varkappa}=\prod_{v|\infty}|I_n|_v^{\varkappa_v/\varkappa}\leqslant\hbox{\vrule width.4pt%
 \vbox{{\hrule height.4pt}\vskip 3pt\hbox{\,$\mathstrut I_n$\,}}\vrule width.4pt}\leqslant\exp\bigl(O(n\log n)\bigr)
\end{equation*}$$ and recalling that $|q|_v\leqslant 1$ for all $v\ne w$, we obtain condition [condition-2-proposition] of the proposition.

Condition [condition-3-proposition] follows from Lemma 3. Indeed, if $v_{l_0,n}(\vec\omega)=0$ for all $n$ with $n_0\leqslant n\leqslant N_0$, then we have $V_n(q,\vec\omega)=0$ for $n_0+1\leqslant n\leqslant N_0/2+1$.

This concludes the proof of the proposition in the first case.

### Case (b)

Without loss of generality, we can assume that $Q(x)=1$.

We keep the notation from Subsection 2.2. Let us show that we can take $$\begin{equation*}
L_{l,n}(\vec x)=q^{-\mathop{\mathrm{ord}}_zv_{l,n}}v_{l,n}(q,\vec x).
\end{equation*}$$

Suppose $\vec\omega=(\omega_0,\vec\omega_1)=(\omega_0,\omega_{j,k,\sigma})\in\mathbb C_w^{1+\sum_{j,k}s_{j,k}}$ satisfies $$\begin{equation*}
\omega_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)=0.
\end{equation*}$$ This implies that $$\begin{equation*}
|v_n(q,\vec\omega)|_w=\left|-\sum_{j=n+1}^\infty\frac{u_j(q,\vec\omega)}{\prod_{k=n+1}^jP(k,q^k)/Q(k)}\right|_w\leqslant|\vec\omega_1|_w|q|_w^{O(n)}.
\end{equation*}$$ Therefore, $$\begin{equation*}
|v_{l,n}(q,\vec\omega)|_w\leqslant|\vec\omega_1|_w|q|_w^{(m+\varepsilon_0)g_2l^3/3+O(n)},
\end{equation*}$$ and condition [condition-1-proposition] of the proposition follows from Lemma 2.

Further, we have $$\begin{gather*}
I_nv_{l,n}\in{\mathbb Z_\mathbb K}[z,\vec x],\\
\deg_zv_{l,n}\leqslant dn^2/2+O(n^{3/2}).
\end{gather*}$$ Therefore, if $v\nmid\infty$, then $$\begin{equation*}
|L_{l,n}|_v\leqslant|I_n|_v^{-1}\max\{|q|_v,1\}^{dn^2/2+O(n^{3/2})}.
\end{equation*}$$ Moreover, $$\begin{equation*}
\mathcal L(v_{l,n})\leqslant\exp\bigl(O(n\log n)\bigr),
\end{equation*}$$ hence for $v|\infty$ we have $$\begin{equation*}
|L_{l,n}|_v\leqslant\max\{|q|_v,1\}^{dn^2/2+O(n^{3/2})}\exp\bigl(O(n\log n)\bigr).
\end{equation*}$$ These estimates imply condition [condition-2-proposition] of the proposition.

Condition [condition-3-proposition] follows from Lemma 3.

Proposition 1 is proved.

## Proof of Theorem 1

Take $n_0=mg_0l^2+Sl$, where $l\in{\mathbb Z_{>0}}$ will be chosen later. It follows from Proposition 1 that there is an integer $n$ with $mg_0l^2+O(l)\leqslant n\leqslant mg_0^2l^2+O(l)$ such that $L_{l,n}(\vec A\,)\ne0$. By the product formula, we have $$\begin{equation*}
|L_{l,n}(\vec A\,)|_w^{\varkappa_w/\varkappa}=\prod_{v\in{\mathcal M_\mathbb K}\setminus\{w\}}|L_{l,n}(\vec A\,)|_v^{-\varkappa_v/\varkappa}\geqslant\prod_{v\in{\mathcal M_\mathbb K}\setminus\{w\}}\bigl(|L_{l,n}|_v|\vec A\,|_v\bigr)^{-\varkappa_v/\varkappa}=|\vec A\,|_w^{\varkappa_w/\varkappa}\bigl(H_w(L_{l,n})H(\vec A\,)\bigr)^{-1},
\end{equation*}$$ therefore, $$\begin{equation*}
|L_{l,n}(\vec A\,)|_w\geqslant|\vec A\,|_w\bigl(H_w(L_{l,n})H\bigr)^{-\varkappa/\varkappa_w}\geqslant|\vec A\,|_wH^{-\varkappa/\varkappa_w}|q|_w^{O(l^2\log l)}.
\end{equation*}$$

Let $\vec\omega=(\omega_0,\omega_{j,k,\sigma})$ be given by $$\begin{gather*}
\omega_{j,k,\sigma}=A_{j,k,\sigma},\\
\omega_0=-\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k).
\end{gather*}$$ It follows from Proposition 1 that $$\begin{equation*}
|L_{l,n}(\vec\omega)|_w\leqslant|\vec A\,|_w|q|_w^{-ln+mg_0l^3/2+O(n)}\leqslant|\vec A\,|_w|q|_w^{-mg_0l^3/2+O(l^2)}.
\end{equation*}$$ Take $l=\Bigl\lfloor\left(\frac{3\log H}{mg_0\log H(q)}\right)^{1/3}\Bigr\rfloor$. Then we have $$\begin{equation*}
|L_{l,n}(\vec\omega)|_w\leqslant\frac12|L_{l,n}(\vec A\,)|_w,
\end{equation*}$$ provided $H_0$ (and hence $H$) is sufficiently large. Therefore, $$\begin{equation*}
|L_{l,n}(\vec A\,)-L_{l,n}(\vec\omega)|_w\geqslant\frac12|L_{l,n}(\vec A\,)|_w\geqslant\frac12|\vec A\,|_w\bigl(H_w(L_{l,n})H\bigr)^{-\varkappa/\varkappa_w}.
\end{equation*}$$

On the other hand, we have $$\begin{equation*}
|L_{l,n}(\vec A\,)-L_{l,n}(\vec\omega)|_w\leqslant|L_{l,n}|_w|A_0-\omega_0|_w.
\end{equation*}$$ Thus, $$\begin{equation*}
\left|A_0+\sum_{j=1}^m\sum_{k=0}^{d_0-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_jq^k)\right|_w=|A_0-\omega_0|_w\geqslant\frac12|\vec A\,|_w\bigl(H(L_{l,n})H\bigr)^{-\varkappa/\varkappa_w},
\end{equation*}$$ and Theorem 1 follows from Proposition 1.

## References

**[1]** J.-P. Bézivin, “Indépendance linéaire des valeurs des solutions transcendantes de certaines équations fonctionnelles II”, *Acta Arith.* **55**:3 (1990), 233–240.

**[2]** I. Rochev, “Linear independence of values of certain $q$-series” (in Russian), *Izv. RAN. Ser. Mat.* **75**:1 (2011), 181–224; [`http://mi.mathnet.ru/eng/izv4062`](http://mi.mathnet.ru/eng/izv4062).

**[3]** I. Rochev, “New linear independence measures for values of $q$-hypergeometric series”, preprint, available at [`arXiv: 1006.5413v1`](http://arxiv.org/abs/1006.5413v1).

**[4]** O. Sankilampi, K. Väänänen, “On the values of Heine series at algebraic points”, *Results Math.* **50**:1–2 (2007), 141–153; [`DOI: 10.1007/s00025-006-0240-2`](http://dx.doi.org/10.1007/s00025-006-0240-2).
