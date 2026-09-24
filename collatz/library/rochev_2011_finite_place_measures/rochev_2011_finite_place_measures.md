# Linear independence measures for values of certain $q$-series

I. Rochev[^1]

## Abstract

We prove, in a quantitative form, linear independence results for values of a certain class of $q$-series, which generalize classical $q$-hypergeometric series. These results refine our recent estimates.

## 1 Main result

Let $\mathbb{K}$ be an algebraic number field of degree $\varkappa=[\mathbb{K}:\mathbb{Q}]$, ${\mathcal{M}_{\mathbb{K}}}$ the set of all places of $\mathbb{K}$. For $v\in{\mathcal{M}_{\mathbb{K}}}$ we normalize the absolute value ${|\cdot|_{v}}$ as follows:

1.  $|p|_{v}=p^{-1}$ for finite $v|p$;

2.  $|x|_{v}=|x|$ for $x\in\mathbb{Q}$ if $v|\infty$.

Then for $\alpha\in\mathbb{K}^{*}$ we have the so-called product formula

$$\prod_{v\in{\mathcal{M}_{\mathbb{K}}}}|\alpha|_{v}^{\varkappa_{v}}=1,$$

where $\varkappa_{v}=[\mathbb{K}_{v}:\mathbb{Q}_{v}]$ are the local degrees.

For a vector $\vec{\alpha}=(\alpha_{0},\alpha_{1},\ldots,\alpha_{n})\in\mathbb{K}^{n+1}$ its (projective) absolute (multiplicative) height $H(\vec{\alpha})$ is given by

$$H(\vec{\alpha})=\prod_{v\in{\mathcal{M}_{\mathbb{K}}}}|\vec{\alpha}|_{v}^{\varkappa_{v}/\varkappa},\qquad|\vec{\alpha}|_{v}=\max\{|\alpha_{0}|_{v},|\alpha_{1}|_{v},\ldots,|\alpha_{n}|_{v}\}.$$

(In fact, by the product formula, $H(\cdot)$ is well defined on the projective space $\mathbb{KP}^{n}$.) In particular, for $\alpha\in\mathbb{K}$ its absolute height is given by

$$H(\alpha)=H\bigl((1,\alpha)\bigr)=\prod_{v\in{\mathcal{M}_{\mathbb{K}}}}\max\left\{|\alpha|_{v}^{\varkappa_{v}/\varkappa},1\right\}.$$

In view of the product formula, for $\alpha\in\mathbb{K}^{*}$ and any $v\in{\mathcal{M}_{\mathbb{K}}}$ we have the so-called fundamental inequality

$$\bigl|\log|\alpha|_{v}\bigr|\leqslant\frac{\varkappa}{\varkappa_{v}}\log H(\alpha).$$

Suppose $q\in\mathbb{K}$ and $w\in{\mathcal{M}_{\mathbb{K}}}$ satisfy $|q|_{w}>1$ and $|q|_{v}\leqslant 1$ for all $v\in{\mathcal{M}_{\mathbb{K}}}\setminus\{w\}$. Further assume that polynomials $P(x,y)\in\mathbb{K}[x,y]$, $Q(x)\in\mathbb{K}[x]$ satisfy $d:=\deg_{y}P(x,y)\geqslant 1$ and $P(n,q^{n})Q(n)\neq 0$ for all $n\in{\mathbb{Z}_{>0}}$. Put

$$\Pi_{n}(z)=\prod_{k=1}^{n}P(k,z^{k})/Q(k)\qquad(n\in{\mathbb{Z}_{\geqslant 0}}) \tag{1.1}$$

and consider the function

$$f(z)=\sum_{n=0}^{\infty}\frac{z^{n}}{\Pi_{n}(q)},\qquad z\in\mathbb{C}_{w},$$

where $\mathbb{C}_{w}$ is the completion of the algebraic closure of $\mathbb{K}_{w}$.

The function $f(z)$ is entire. Indeed, let

$$P(x,y)=\sum_{\nu=0}^{d}p_{\nu}(x)y^{\nu};$$

then for all sufficiently large $n\in{\mathbb{Z}_{>0}}$ we have

$$|p_{d}(n)|_{w}\geqslant H\bigl(p_{d}(n)\bigr)^{-\varkappa/\varkappa_{w}}\geqslant n^{-c},\qquad c=\mathrm{const}.$$

Hence for large $n$ we have

$$|P(n,q^{n})|_{w}\geqslant\frac{1}{2}n^{-c}|q|_{w}^{dn}$$

and the assertion follows.

In this note we prove the following theorem.

**Theorem 1.** Assume that the polynomials $P(x,y),Q(x)$ satisfy (at least) one of the following two conditions:

\(a\)  
$p_{d}(x)$ does not depend on $x$, or

\(b\)  
$p_{0}(x)$ and $Q(x)$ do not depend on $x$.

Let $m\in{\mathbb{Z}_{>0}}$, $d_{0}\in\mathbb{Z}_{\geqslant d}$. Suppose numbers $\alpha_{j}\in\mathbb{K}^{*}$ and $s_{j,k}\in{\mathbb{Z}_{>0}}$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_{0}$) satisfy the following three conditions:

\(i\)  
$\alpha_{i}\alpha_{j}^{-1}\notin q^{\mathbb{Z}}$ for $i\neq j$,

\(ii\)  
$s_{j,k}\leqslant\deg p_{d}(x)$ for $1\leqslant j\leqslant m$ and $d\leqslant k<d_{0}$, and

\(iii\)  
if $\deg p_{0}(x)=\deg Q(x)$, then $\alpha_{j}\notin(a/b)q^{\mathbb{Z}_{>0}}$ for all $j$, where $a$ and $b$ are the leading coefficients of $p_{0}(x)$ and $Q(x)$, respectively.

Then the numbers

$$1,f^{(\sigma)}(\alpha_{j}q^{k})\qquad(1\leqslant j\leqslant m,0\leqslant k<d_{0},0\leqslant\sigma<s_{j,k})$$

are linearly independent over $\mathbb{K}$. Moreover, there exist (effective) positive constants $C_{0}=C_{0}(P,Q,q)$ and $H_{0}=H_{0}(P,Q,q,m,d_{0},\alpha_{j},s_{j,k})$ such that for any vector $\vec{A}=(A_{0},A_{j,k,\sigma})\in\mathbb{K}^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec{0}\}$ we have

$$\left|A_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})\right|_{w}\geqslant|\vec{A}\,|_{w}\exp\left(-C_{0}m^{2/3}(\log H)^{4/3}\right),$$

where $H=\max\{H(\vec{A}\,),H_{0}\}$.

In the case $\mathbb{K}=\mathbb{Q}$, $|\cdot|_{w}=|\cdot|$, $Q(x)=1$ the qualitative part of Theorem 1 was essentially proved by Bézivin [1]. Moreover, Bézivin’s result implies that in this case the corresponding assertion is valid (with $d_{0}=1$ and slightly more restrictive conditions posed on $\alpha_{j}$) even if the polynomial $P(x,y)$ does not satisfy conditions (a)–(b) of Theorem 1.

Recently the author [2] proposed a quantitative variant of Bézivin’s method; in particular, a weak version of Theorem 1 was proved, with the estimate of the form $\exp\bigl(-C_{0}m(\log H)^{2}\bigr)$. A modification of this method was proposed in [3] for the case when the polynomials $P(x,y),Q(x)$ do not depend on $x$. In this case a much stronger result than Theorem 1 is valid: the estimate for the linear form is polynomial in $H$ and the conditions posed on $q$ can be weakened. In [3] for simplicity only the case $\mathbb{K}=\mathbb{Q}$, ${|\cdot|_{w}=|\cdot|}$ was considered but extension to the general case is straightforward (cf., e. g., [4]).

Note that Theorem 1 allows one to describe all linear dependences (over $\mathbb{K}$) among values of the function $f(z)$ and its derivatives at points of the field $\mathbb{K}$ (if the number $q$ and the polynomials $P(x,y),Q(x)$ satisfy the aforementioned conditions). Indeed, the function $f(z)$ satisfies the functional equation

$$P\left(z\frac{\mathrm{d}}{\mathrm{d}z},D_{q}\right)\bigl(f(z)\bigr)=P(0,1)+Q\left(z\frac{\mathrm{d}}{\mathrm{d}z}\right)\bigl(zf(z)\bigr),\qquad D_{q}f(z):=f(qz), \tag{1.2}$$

therefore, for any $\alpha\in\mathbb{K}^{*}$ and $s\geqslant\deg p_{d}(x)$ the number $f^{(s)}(\alpha)$ can be expressed as a linear combination of the numbers $1$, $f^{(\sigma)}(\alpha)$ with $0\leqslant\sigma<\deg p_{d}(x)$, and $f^{(\sigma)}(\alpha q^{-\nu})$ with $1\leqslant\nu\leqslant d$ and $\sigma\geqslant 0$. It follows that, given numbers $\beta_{1},\ldots,\beta_{l}\in\mathbb{K}^{*}$ and $t\in{\mathbb{Z}_{>0}}$, there exist $\alpha_{j}$ and $s_{j,k}$ satisfying the conditions of Theorem 1 such that the numbers $f^{(\tau)}(\beta_{j})$ ($1\leqslant j\leqslant l$, $0\leqslant\tau<t$) can be expressed as linear combinations of $1,f^{(\sigma)}(\alpha_{j}q^{k})$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_{0}$, $0\leqslant\sigma<s_{j,k}$). Hence any relation

$$B_{0}+\sum_{j=1}^{l}\sum_{\tau=0}^{t-1}B_{j,\tau}f^{(\tau)}(\beta_{j})=0$$

can be rewritten in the form

$$A_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})=0,$$

where $A_{0},A_{j,k,\sigma}$ are certain linear combinations of $B_{0},B_{j,\tau}$. It follows from Theorem 1 that the coefficients $B_{0},B_{j,\tau}$ must satisfy the system of linear equations $A_{0}=A_{j,k,\sigma}=0$. In other words, all linear dependences among values of the function $f(z)$ and its derivatives at points of the field $\mathbb{K}$ follow from the functional equation (1.2).

Theorem 1 is a simple consequence of results of [2]. Since the case $\deg_{x}P(x,y)=\deg Q(x)=0$ was considered in [3], in what follows we assume that $\deg_{x}P(x,y)+\deg Q(x)>0$. In Section 2 we summarize the required results from [2]. In Section 3 we use them to construct auxiliary linear forms. In the final section Theorem 1 is proved.

## 2 Summary

Let $m\in{\mathbb{Z}_{>0}}$, $d_{0}\in\mathbb{Z}_{\geqslant d}$, $\alpha_{j}\in\mathbb{K}^{*}$ ($1\leqslant j\leqslant m$), $s_{j,k}\in{\mathbb{Z}_{>0}}$ ($1\leqslant j\leqslant m$, $0\leqslant k<d_{0}$). By $\vec{x}$ denote the vector of variables $\vec{x}=(x_{0},x_{j,k,\sigma})$, where $1\leqslant j\leqslant m$, $0\leqslant k<d_{0}$, $0\leqslant\sigma<s_{j,k}$. Furthermore, put

$$\begin{gathered}s_{j}=\max_{0\leqslant k<d_{0}}s_{j,k}\qquad(1\leqslant j\leqslant m),\\ S=s_{1}+\ldots+s_{m}.\end{gathered}$$

Consider the polynomials

$$\begin{gather*}u_{n}=u_{n}(z,\vec{x})=\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\sigma!\binom{n}{\sigma}(\alpha_{j}z^{k})^{n-\sigma}x_{j,k,\sigma}\in\mathbb{K}[z,\vec{x}], \tag{2.1}\\ v_{n}=v_{n}(z,\vec{x})=\Pi_{n}(z)\cdot\left(x_{0}+\sum_{k=0}^{n}\frac{u_{k}(z,\vec{x})}{\Pi_{k}(z)}\right)\in\mathbb{K}[z,\vec{x}], \tag{2.2}\end{gather*}$$

where $\Pi_{n}(z)$ is given by (1.1).

### 2.1 First case

Suppose the polynomial $P(x,y)$ satisfies condition (a) of Theorem 1, i. e.,

$$P(x,y)=p_{d}y^{d}+\sum_{\nu=0}^{d-1}p_{\nu}(x)y^{\nu},\qquad p_{d}\in\mathbb{K}^{*}.$$

Put $h=\deg Q(x)$,

$$g_{1}=\max\left\{\max_{1\leqslant\nu\leqslant d}\frac{\deg p_{d-\nu}(x)}{\nu},\frac{h}{d}\right\}>0.$$

Further, let $\mathcal{B}$ be the backward shift operator given by

$$\mathcal{B}\bigl(\xi(n)\bigr)=\xi(n-1).$$

For $1\leqslant j\leqslant m$ and $k\in\mathbb{Z}$ introduce the difference operator

$$\mathcal{A}_{k,j}=\mathcal{I}-\alpha_{j}q^{k}\mathcal{B},$$

where $\mathcal{I}$ is the identity operator, $\mathcal{I}\bigl(\xi(n)\bigr)=\xi(n)$.

Finally, for $l\geqslant 0$, $n\geqslant(S+mh)l+m\sum_{k=0}^{l-1}\lfloor g_{1}k\rfloor$ put

$$v_{l,n}(\vec{x})=\prod_{k=0}^{l-1}\prod_{j=1}^{m}\mathcal{A}_{d_{0}-1-d-k,j}^{s_{j}+h+\lfloor g_{1}k\rfloor}\bigl(v_{n}(q,\vec{x})\bigr):=\left(\prod_{k=0}^{l-1}\prod_{j=1}^{m}\mathcal{A}_{d_{0}-1-d-k,j}^{s_{j}+h+\lfloor g_{1}k\rfloor}\right)\bigl(v_{n}(q,\vec{x})\bigr)\in\mathbb{K}[\vec{x}].$$

Then we have the following lemma.

**Lemma 1.** Assume that $\vec{\omega}=(\omega_{0},\vec{\omega}_{1})=(\omega_{0},\omega_{j,k,\sigma})\in\mathbb{C}_{w}^{1+\sum_{j,k}s_{j,k}}$ satisfies

$$\omega_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})=0.$$

Then for all $l\geqslant 0$, $n\geqslant(S+mh)l+m\sum_{k=0}^{l-1}\lfloor g_{1}k\rfloor$ we have the estimate

$$|v_{l,n}(\vec{\omega})|_{w}\leqslant|\vec{\omega}_{1}|_{w}|q|_{w}^{-ln+mg_{1}l^{3}/6+c(n+1)},$$

where the constant $c>0$ depends only on the polynomials $P,Q$ and the numbers $q,m,d_{0},\alpha_{j},s_{j,k}$.

*Proof.* See [2, Lemma 3.2]. ∎

**Remark 1.** Note that an estimate of the form

$$|v_{l,n}(\vec{\omega})|_{w}\ll_{l}|\vec{\omega}_{1}|_{w}|q|_{w}^{-ln+cn}$$

is trivial. Indeed, we have

$$v_{n}(q,\vec{\omega})=-\sum_{j=n+1}^{\infty}\frac{u_{j}(q,\vec{\omega})}{\prod_{k=n+1}^{j}P(k,q^{k})/Q(k)}=\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}A_{j,k,\sigma},$$

where every $A_{j,k,\sigma}$ has an asymptotic expansion of the form

$$A_{j,k,\sigma}\sim\sum_{i=0}^{\infty}P_{i}(n)(\alpha_{j}q^{k-d-i})^{n}\qquad\text{as $n\to\infty$},$$

with $P_{i}(z)\in\mathbb{K}[z]$, $\deg P_{i}\leqslant\sigma+h+g_{1}i$. The required estimate follows immediately.

### 2.2 Second case

In this subsection we assume that the polynomials $p_{0}(x)=p_{0}$ and $Q(x)=1$ do not depend on $x$. Put

$$\begin{gathered}\varepsilon_{0}=\begin{cases}0&\text{if $p_{0}=0$},\\
1&\text{if $p_{0}\neq 0$},\end{cases}\\ g_{2}=\max_{1\leqslant\nu\leqslant d}\frac{\deg p_{\nu}(x)}{\nu}>0.\end{gathered}$$

For $0\leqslant j\leqslant m$ and $k\in\mathbb{Z}$ introduce the difference operator

$$\mathcal{A}_{k,j}=\begin{cases}\mathcal{I}-p_{0}z^{k}\mathcal{B}&\text{if $j=0$},\\
\mathcal{I}-\alpha_{j}z^{k}\mathcal{B}&\text{if $1\leqslant j\leqslant m$},\end{cases}$$

where $\mathcal{I},\mathcal{B}$ are same as above. Note that if $p_{0}=0$, then $\mathcal{A}_{k,0}=\mathcal{I}$.

For $l\geqslant 0$, $n\geqslant(S+\varepsilon_{0})l+(m+\varepsilon_{0})\sum_{k=0}^{l-1}\lfloor g_{2}k\rfloor$ put

$$v_{l,n}=v_{l,n}(z,\vec{x})=\prod_{k=0}^{l-1}\prod_{j=0}^{m}\mathcal{A}_{k,j}^{s_{j}+\lfloor g_{2}k\rfloor}(v_{n})\in\mathbb{K}[\vec{x}][z],\qquad s_{0}:=1.$$

Define the ($z$-)*order* of a formal Laurent series $\xi(z)=\sum_{n\in\mathbb{Z}}a_{n}z^{n}\neq 0$ as

$$\ord_{z}\xi(z)=\min\{n\mid a_{n}\neq 0\};$$

furthermore, put $\ord_{z}0=+\infty$.

Then the following assertion holds.

**Lemma 2.** For all $l\geqslant 0$, $n\geqslant(S+\varepsilon_{0})l+(m+\varepsilon_{0})\sum_{k=0}^{l-1}\lfloor g_{2}k\rfloor$ we have

$$\ord_{z}v_{l,n}\geqslant ln-(m+\varepsilon_{0})g_{2}l^{3}/6-c(n+1),$$

where the constant $c>0$ depends only on the polynomial $P$ and the numbers $m,d_{0},s_{j,k}$.

*Proof.* See [2, Lemma 3.3]. ∎

### 2.3 Non-vanishing lemma

For $n\geqslant 1$ put

$$V_{n}=V_{n}(z,\vec{x})=\det(v_{i+j})_{i,j=0}^{n-1}\in\mathbb{K}[z,\vec{x}].$$

Then we have the following non-vanishing lemma.

**Lemma 3.** Assume that the polynomials $P,Q$ and the numbers $\alpha_{j},s_{j,k}$ satisfy the conditions of Theorem 1, $\vec{\omega}\in\mathbb{C}_{w}^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec{0}\}$. Then for any $n_{0}\in{\mathbb{Z}_{>0}}$ there is an integer $n$ within the range $n_{0}\leqslant n\leqslant c_{1}n_{0}+c_{0}$ such that $V_{n}(q,\vec{\omega})\neq 0$, where $c_{1}=c_{1}(P,Q),c_{0}=c_{0}(Q,m,d_{0},s_{j,k})$ are certain positive constants.

*Proof.* See [2, Lemma 4.3]. ∎

## 3 Main proposition

We begin with some notation. Suppose

$$A(\vec{z}\,)=A(z_{1},\ldots,z_{n})=\sum_{\vec{\nu}}A_{\vec{\nu}}z_{1}^{\nu_{1}}\ldots z_{n}^{\nu_{n}}\in\mathbb{K}[\vec{z}\,]$$

is a polynomial; then for $v\in{\mathcal{M}_{\mathbb{K}}}$ we put

$$|A|_{v}=\begin{cases}\sum_{\vec{\nu}}|A_{\vec{\nu}}|_{v}&\text{if $v|\infty$},\\
\max_{\vec{\nu}}|A_{\vec{\nu}}|_{v}&\text{if $v\nmid\infty$}.\end{cases}$$

Furthermore, put

$$\begin{gathered}H(A)=\prod_{v\in{\mathcal{M}_{\mathbb{K}}}}|A|_{v}^{\varkappa_{v}/\varkappa},\\ H_{w}(A)=\prod_{v\in{\mathcal{M}_{\mathbb{K}}}\setminus\{w\}}|A|_{v}^{\varkappa_{v}/\varkappa}.\end{gathered}$$

In the following proposition we assume the hypotheses of Theorem 1; we also keep the notation from the previous section.

**Proposition 1.** There exists a constant $g_{0}=g_{0}(P,Q)\in{\mathbb{Z}_{>0}}$ such that for any positive integers $l,n$ with $n\geqslant mg_{0}l^{2}+Sl$ there is a linear form $L_{l,n}(\vec{x})\in\mathbb{K}[\vec{x}]$ satisfying the following three conditions:

1.  For any $\vec{\omega}=(\omega_{0},\vec{\omega}_{1})=(\omega_{0},\omega_{j,k,\sigma})\in\mathbb{C}_{w}^{1+\sum_{j,k}s_{j,k}}$ such that

    $$\omega_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})=0$$

    we have

    $$|L_{l,n}(\vec{\omega})|_{w}\leqslant|\vec{\omega}_{1}|_{w}|q|_{w}^{-ln+mg_{0}l^{3}/2+O(n)}.$$

2.  The following estimates are valid:

    $$\begin{gathered}H(L_{l,n})\leqslant H(q)^{dn^{2}/2+O(n^{3/2})},\\ H_{w}(L_{l,n})\leqslant H(q)^{O(n\log n)}.\end{gathered}$$

3.  For any $\vec{\omega}\in\mathbb{C}_{w}^{1+\sum_{j,k}s_{j,k}}\setminus\{\vec{0}\}$ and $l_{0},n_{0}\in{\mathbb{Z}_{>0}}$ with $n_{0}\geqslant mg_{0}l_{0}^{2}+Sl_{0}$ there exists an integer $n$ with $n_{0}\leqslant n\leqslant g_{0}n_{0}+O(1)$ such that $L_{l_{0},n}(\vec{\omega})\neq 0$.

The constants in the Landau symbols $O(\cdot)$ depend only on $P,Q,q,m,d_{0},\alpha_{j},s_{j,k}$.

**Remark 2.** In fact, the inequality $n\leqslant g_{0}n_{0}+O(1)$ in condition 3 of Proposition 1 can be replaced by $n\leqslant n_{0}+O(l_{0})$ (cf., e. g., [3, Section 3]).

The proof of the proposition is divided into two parts according to whether the polynomials $P,Q$ satisfy condition (a) or (b) of Theorem 1. Before we proceed let us make some preliminary remarks.

Without loss of generality we can assume that $Q(x)\in{\mathbb{Z}_{\mathbb{K}}}[x]$. Furthermore, let $D\in{\mathbb{Z}_{>0}}$ be a general denominator of the numbers $\alpha_{j}$ and coefficients of the polynomial $P(x,y)$. Put

$$I_{n}=D^{n}\prod_{k=1}^{n}Q(k)\in{\mathbb{Z}_{\mathbb{K}}}\setminus\{0\}.$$

It follows from (2.1)–(2.2) that $I_{n}v_{n}\in{\mathbb{Z}_{\mathbb{K}}}[z,\vec{x}]$. Moreover, $v_{n}$ is homogeneous in $\vec{x}$ with $\deg_{\vec{x}}v_{n}=1$, $\deg_{z}v_{n}=dn^{2}/2+O(n)$.

### 3.1 Case (a)

We keep the notation from Subsection 2.1. Let us show that we can take

$$L_{l,n}(\vec{x})=q^{\sum_{k=0}^{l-1}\sum_{j=1}^{m}(s_{j}+h+\lfloor g_{1}k\rfloor)(k+1)}v_{l,n}(\vec{x}).$$

It follows from Lemma 1 that condition 1 of the proposition holds (provided that $g_{0}$ is large enough).

Further, since

$$L_{l,n}(\vec{x})=\prod_{k=0}^{l-1}\prod_{j=1}^{m}(q^{k+1}\mathcal{I}-\alpha_{j}q^{d_{0}-d}\mathcal{B})^{s_{j}+h+\lfloor g_{1}k\rfloor}\bigl(v_{n}(q,\vec{x})\bigr),$$

it is readily seen that $I_{n}L_{l,n}(\vec{x})=A(q,\vec{x})$ for some polynomial $A(z,\vec{x})\in{\mathbb{Z}_{\mathbb{K}}}[z,\vec{x}]$ with $\deg_{z}A\leqslant dn^{2}/2+mg_{1}l^{3}/3+O(n)=dn^{2}/2+O(n^{3/2})$. Hence for finite $v\in{\mathcal{M}_{\mathbb{K}}}$ we have

$$|L_{l,n}|_{v}\leqslant|I_{n}|_{v}^{-1}\max\{|q|_{v},1\}^{dn^{2}/2+O(n^{3/2})}.$$

For a polynomial $A(\vec{z}\,)=A(z_{1},\ldots,z_{n})=\sum_{\vec{\nu}}A_{\vec{\nu}}z_{1}^{\nu_{1}}\ldots z_{n}^{\nu_{n}}\in\mathbb{K}[\vec{z}\,]$ put

$${\mathcal{L}{(A)}} = {\sum\limits_{\overset{\rightarrow}{\nu}}{}}$$

where     =maxv\|∞⁡\|α\|v\hbox{\vrule width=0.4pt\vbox{{\hrule height=0.4pt}\vskip 3.0pt\hbox{\\\$\mathstrut\alpha\$\\}}\vrule width=0.4pt}=\max\_{v\|\infty}\|\alpha\|\_{v} (in other words,      $\mathstrut\alpha$    is the maximum of absolute values of $\alpha$’s conjugates). It follows from (2.1)–(2.2) that $\mathcal{L}(v_{n})\leqslant\exp\bigl(O(n\log n)\bigr)$. Hence for archimedean $v\in{\mathcal{M}_{\mathbb{K}}}$ we have

$$|v_{n}(q,\cdot)|_{v}\leqslant\max\{|q|_{v},1\}^{dn^{2}/2+O(n)}\exp\bigl(O(n\log n)\bigr).$$

This implies that

$$|L_{l,n}|_{v}\leqslant\max\{|q|_{v},1\}^{dn^{2}/2+O(n^{3/2})}\exp\bigl(O(n\log n)\bigr).$$

Taking into account the estimate

$$\prod\limits_{v \nmid \infty}|I_{n}|_{v}^{- ϰ{}_{v}/ϰ} = \prod\limits_{v|\infty}|I_{n}|_{v}^{ϰ_{v}/ϰ} \leqslant {}$$

and recalling that $|q|_{v}\leqslant 1$ for all $v\neq w$, we obtain condition 2 of the proposition.

Condition 3 follows from Lemma 3. Indeed, if $v_{l_{0},n}(\vec{\omega})=0$ for all $n$ with $n_{0}\leqslant n\leqslant N_{0}$, then we have $V_{n}(q,\vec{\omega})=0$ for $n_{0}+1\leqslant n\leqslant N_{0}/2+1$.

This concludes the proof of the proposition in the first case.

### 3.2 Case (b)

Without loss of generality, we can assume that $Q(x)=1$.

We keep the notation from Subsection 2.2. Let us show that we can take

$$L_{l,n}(\vec{x})=q^{-\ord_{z}v_{l,n}}v_{l,n}(q,\vec{x}).$$

Suppose $\vec{\omega}=(\omega_{0},\vec{\omega}_{1})=(\omega_{0},\omega_{j,k,\sigma})\in\mathbb{C}_{w}^{1+\sum_{j,k}s_{j,k}}$ satisfies

$$\omega_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})=0.$$

This implies that

$$|v_{n}(q,\vec{\omega})|_{w}=\left|-\sum_{j=n+1}^{\infty}\frac{u_{j}(q,\vec{\omega})}{\prod_{k=n+1}^{j}P(k,q^{k})/Q(k)}\right|_{w}\leqslant|\vec{\omega}_{1}|_{w}|q|_{w}^{O(n)}.$$

Therefore,

$$|v_{l,n}(q,\vec{\omega})|_{w}\leqslant|\vec{\omega}_{1}|_{w}|q|_{w}^{(m+\varepsilon_{0})g_{2}l^{3}/3+O(n)},$$

and condition 1 of the proposition follows from Lemma 2.

Further, we have

$$\begin{gathered}I_{n}v_{l,n}\in{\mathbb{Z}_{\mathbb{K}}}[z,\vec{x}],\\ \deg_{z}v_{l,n}\leqslant dn^{2}/2+O(n^{3/2}).\end{gathered}$$

Therefore, if $v\nmid\infty$, then

$$|L_{l,n}|_{v}\leqslant|I_{n}|_{v}^{-1}\max\{|q|_{v},1\}^{dn^{2}/2+O(n^{3/2})}.$$

Moreover,

$$\mathcal{L}(v_{l,n})\leqslant\exp\bigl(O(n\log n)\bigr),$$

hence for $v|\infty$ we have

$$|L_{l,n}|_{v}\leqslant\max\{|q|_{v},1\}^{dn^{2}/2+O(n^{3/2})}\exp\bigl(O(n\log n)\bigr).$$

These estimates imply condition 2 of the proposition.

Condition 3 follows from Lemma 3.

Proposition 1 is proved.

## 4 Proof of Theorem 1

Take $n_{0}=mg_{0}l^{2}+Sl$, where $l\in{\mathbb{Z}_{>0}}$ will be chosen later. It follows from Proposition 1 that there is an integer $n$ with $mg_{0}l^{2}+O(l)\leqslant n\leqslant mg_{0}^{2}l^{2}+O(l)$ such that $L_{l,n}(\vec{A}\,)\neq 0$. By the product formula, we have

$$|L_{l,n}(\vec{A}\,)|_{w}^{\varkappa_{w}/\varkappa}=\prod_{v\in{\mathcal{M}_{\mathbb{K}}}\setminus\{w\}}|L_{l,n}(\vec{A}\,)|_{v}^{-\varkappa_{v}/\varkappa}\geqslant\prod_{v\in{\mathcal{M}_{\mathbb{K}}}\setminus\{w\}}\bigl(|L_{l,n}|_{v}|\vec{A}\,|_{v}\bigr)^{-\varkappa_{v}/\varkappa}=|\vec{A}\,|_{w}^{\varkappa_{w}/\varkappa}\bigl(H_{w}(L_{l,n})H(\vec{A}\,)\bigr)^{-1},$$

therefore,

$$|L_{l,n}(\vec{A}\,)|_{w}\geqslant|\vec{A}\,|_{w}\bigl(H_{w}(L_{l,n})H\bigr)^{-\varkappa/\varkappa_{w}}\geqslant|\vec{A}\,|_{w}H^{-\varkappa/\varkappa_{w}}|q|_{w}^{O(l^{2}\log l)}.$$

Let $\vec{\omega}=(\omega_{0},\omega_{j,k,\sigma})$ be given by

$$\begin{gathered}\omega_{j,k,\sigma}=A_{j,k,\sigma},\\ \omega_{0}=-\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}\omega_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k}).\end{gathered}$$

It follows from Proposition 1 that

$$|L_{l,n}(\vec{\omega})|_{w}\leqslant|\vec{A}\,|_{w}|q|_{w}^{-ln+mg_{0}l^{3}/2+O(n)}\leqslant|\vec{A}\,|_{w}|q|_{w}^{-mg_{0}l^{3}/2+O(l^{2})}.$$

Take $l=\Bigl\lfloor\left(\frac{3\log H}{mg_{0}\log H(q)}\right)^{1/3}\Bigr\rfloor$. Then we have

$$|L_{l,n}(\vec{\omega})|_{w}\leqslant\frac{1}{2}|L_{l,n}(\vec{A}\,)|_{w},$$

provided $H_{0}$ (and hence $H$) is sufficiently large. Therefore,

$$|L_{l,n}(\vec{A}\,)-L_{l,n}(\vec{\omega})|_{w}\geqslant\frac{1}{2}|L_{l,n}(\vec{A}\,)|_{w}\geqslant\frac{1}{2}|\vec{A}\,|_{w}\bigl(H_{w}(L_{l,n})H\bigr)^{-\varkappa/\varkappa_{w}}.$$

On the other hand, we have

$$|L_{l,n}(\vec{A}\,)-L_{l,n}(\vec{\omega})|_{w}\leqslant|L_{l,n}|_{w}|A_{0}-\omega_{0}|_{w}.$$

Thus,

$$\left|A_{0}+\sum_{j=1}^{m}\sum_{k=0}^{d_{0}-1}\sum_{\sigma=0}^{s_{j,k}-1}A_{j,k,\sigma}f^{(\sigma)}(\alpha_{j}q^{k})\right|_{w}=|A_{0}-\omega_{0}|_{w}\geqslant\frac{1}{2}|\vec{A}\,|_{w}\bigl(H(L_{l,n})H\bigr)^{-\varkappa/\varkappa_{w}},$$

and Theorem 1 follows from Proposition 1.

## References

- [1] J.-P. Bézivin, “Indépendance linéaire des valeurs des solutions transcendantes de certaines équations fonctionnelles II”, *Acta Arith.* 55:3 (1990), 233–240.
- [2] I. Rochev, “Linear independence of values of certain $q$-series” (in Russian), *Izv. RAN. Ser. Mat.* 75:1 (2011), 181–224; http://mi.mathnet.ru/eng/izv4062.
- [3] I. Rochev, “New linear independence measures for values of $q$-hypergeometric series”, preprint, available at arXiv: 1006.5413v1.
- [4] O. Sankilampi, K. Väänänen, “On the values of Heine series at algebraic points”, *Results Math.* 50:1–2 (2007), 141–153; DOI: 10.1007/s00025-006-0240-2.

[^1]: Research is supported by RFBR (grant˜No.˜09-01-00371a).
