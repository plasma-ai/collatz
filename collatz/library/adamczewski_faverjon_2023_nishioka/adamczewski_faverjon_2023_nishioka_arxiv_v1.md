# A new proof of Nishioka’s theorem in Mahler’s method

Boris Adamczewski and Colin Faverjon

## Abstract.

In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (*e.g.*, a variant of the $p$-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently obtained by Philippon [22] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

## 1. Introduction

Throughout this paper, we let $q\geq 2$ denote a fixed integer. An *$M_{q}$-function* is a power series $f(z)\in\overline{\mathbb{Q}}[[z]]$ satisfying a linear equation of the form

$$p_{0}(z)f(z)+p_{1}(z)f(z^{q})+\cdots+p_{m}(z)f(z^{q^{m}})=0\,,$$

where $p_{0}(z),\ldots,p_{m}(z)\in\overline{\mathbb{Q}}[z]$ are not all zero. In the study of $M_{q}$-functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form

$$\left(\begin{array}[]{c}f_{1}(z)\\
\vdots\\
f_{m}(z)\end{array}\right)=A(z)\left(\begin{array}[]{c}f_{1}(z^{q})\\
\vdots\\
f_{m}(z^{q})\end{array}\right)\,, \tag{1.1}$$

where $A(z)\in{\rm GL}_{m}(\overline{\mathbb{Q}}(z))$ and $f_{1}(z),\ldots,f_{m}(z)\in\overline{\mathbb{Q}}[[z]]$. Then, each power series $f_{i}(z)$ is an $M_{q}$-function. We recall that an $M_{q}$-function is meromorphic in the open unit disc of $\mathbb{C}$ (see, for instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point $\alpha\in\mathbb{C}$ is said to be *regular* with respect to (1.1) if the matrix $A(\alpha^{q^{k}})$ is both well-defined and invertible for all integers $k\geq 0$.

In this framework, the main aim of Mahler’s method is to transfer results about the absence of algebraic (resp. linear) relations between the functions $f_{1}(z),\ldots,f_{m}(z)$ over $\overline{\mathbb{Q}}(z)$ to the absence of algebraic (resp. linear) relations over $\overline{\mathbb{Q}}$ between their values at non-zero algebraic points lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel-Shidlovskii theorem in the theory of Siegel $E$-functions (see [25]). Given a field $\mathbb{K}$, a field extension $\mathbb{L}$ of $\mathbb{K}$, and elements $a_{1},\ldots,a_{m}$ in $\mathbb{L}$, we let ${\rm tr.deg}_{\mathbb{K}}(a_{1},\ldots,a_{m})$ denote the transcendence degree over $\mathbb{K}$ of the field extension $\mathbb{K}(a_{1},\ldots,a_{m})$.

**Theorem 1.1 (Nishioka’s theorem).** Let $f_{1}(z),\ldots,f_{m}(z)$ be $M_{q}$-functions related by a $q$-Mahler system of the form (1.1) and let $\alpha\in\overline{\mathbb{Q}}$, $0<|\alpha|<1$, be regular with respect to this system. Then

$${\rm tr.deg}_{\overline{\mathbb{Q}}}(f_{1}(\alpha),\ldots,f_{m}(\alpha))={\rm tr.deg}_{\overline{\mathbb{Q}}(z)}(f_{1}(z),\ldots,f_{m}(z))\,.$$

Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers from some limitation which prevent it to cover important applications (see the discussion in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following refinement of Nishioka’s theorem, which we called *lifting theorem* (or *théorème de permanence* in French), is needed.

**Theorem 1.2 (Lifting theorem).** Let $f_{1}(z),\ldots,f_{m}(z)$ be $M_{q}$-functions related by a $q$-Mahler system of the form (1.1) and let $\alpha\in\overline{\mathbb{Q}}$, $0<|\alpha|<1$, be regular with respect to this system. Then for any homogenous polynomial $P\in\overline{\mathbb{Q}}[X_{1},\ldots,X_{m}]$ such that

$$P(f_{1}(\alpha),\ldots,f_{m}(\alpha))=0\,,$$

there exists a polynomial $\overline{P}\in\overline{\mathbb{Q}}[z,X_{1},\ldots,X_{m}]$, homogeneous in $X_{1},\ldots,X_{m}$, such that

$$\overline{P}(z,f_{1}(z),\ldots,f_{m}(z))=0 \text{and} \overline{P}(\alpha,X_{1},\ldots,X_{m})=P(X_{1},\ldots,X_{m}).$$

Again, Theorem 1.2 has an analog in the theory of $E$-functions: the lifting theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey series [5, 6]. A slightly weaker version of Theorem 1.2 was first proved by Philippon [22]. Theorem 1.2 was then deduced in [1] from Philippon’s lifting theorem. In [1, 22], the lifting theorem is derived from Nishioka’s theorem. Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem 1.2 from theorems of the type of Theorem 1.1.

The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic independence criterion due to Philippon [23]. However, Philippon’s criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20, 21]. The main improvement comes from the introduction of the so-called *relation matrices* whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 22], we first prove the lifting theorem and then deduce Nishioka’s theorem by using a classical argument, as in Shidlovskii’s proof of the Siegel-Shidlovskii theorem (see [25] or [10]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler’s method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3]. In order to avoid the proofs of Theorems 1.1 and 1.2 being buried in tedious computations, we occasionally just outline the main argument and provide more detail in the appendix at the end of the paper. There, we also prove some auxiliary results that can be used to make our proofs of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

## 2. Lifting the linear relations

We first prove Theorem 1.2 in the particular case of linear relations.

**Theorem 2.1.** Let $f_{1}(z),\ldots,f_{m}(z)$ be $M_{q}$-functions related by a $q$-Mahler system of the form (1.1), and let $\alpha\in\overline{\mathbb{Q}}$, $0<|\alpha|<1$, be regular with respect to this system. Let $L\in\overline{\mathbb{Q}}[X_{1},\ldots,X_{m}]$ be a linear form such that

$$L(f_{1}(\alpha),\ldots,f_{m}(\alpha))=0\,.$$

Then, there exists $\overline{L}\in\overline{\mathbb{Q}}[z,X_{1},\ldots,X_{m}]$, linear in $X_{1},\ldots,X_{m}$, such that

$$\overline{L}(z,f_{1}(z),\ldots,f_{m}(z))=0 \text{and} \overline{L}(\alpha,X_{1},\ldots,X_{m})=L(X_{1},\ldots,X_{m})\,.$$

The proof of this theorem is dividing in three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the relation matrices. Then, we construct an auxiliary function and use it to prove a key lemma about the structure of the linear relations between $f_{1}(z),\ldots,f_{m}(z)$. Finally, we show how this lemma allows us to lift any linear relation over $\overline{\mathbb{Q}}$ between $f_{1}(\alpha),\ldots,f_{m}(\alpha)$ into a linear relation over $\overline{\mathbb{Q}}(z)$ between $f_{1}(z),\ldots,f_{m}(z)$. Throughout this section, we keep the notation of Theorem 2.1.

### 2.1. Notation

Let $d$ be a positive integer and $R$ be a commutative ring. Given an indeterminate $x$, we let $R[[x]]$ denote the ring of formal power series with coefficients in $R$. If $R\subset\mathbb{C}$, we let $R\{x\}$ denote the ring of convergent power series with coefficients in $R$, that is those elements of $R[[x]]$ that are analytic in some neighborhood of the origin. Given a $d$-tuple of non-negative integers ${\boldsymbol{k}}=(k_{1},\ldots,k_{d})$, we set $|{\boldsymbol{k}}|:=k_{1}+\cdots+k_{d}$. If $X_{1},\ldots,X_{d}$ are indeterminates, we set $\boldsymbol{X}^{\boldsymbol{k}}:=X_{1}^{k_{1}}\cdots X_{d}^{k_{d}}$. The total degree of a polynomial in $R[X_{1},\ldots,X_{d}]$ is defined by

$$\deg\left(\sum_{{\boldsymbol{k}}\in K}a_{{\boldsymbol{k}}}\boldsymbol{X}^{{\boldsymbol{k}}}\right):=\max\{|{\boldsymbol{k}}|:{\boldsymbol{k}}\in K\,,\,a_{{\boldsymbol{k}}}\not=0\}\,.$$

Given an $m\times n$ matrix $M:=(m_{i,j})$ with coefficients in $R$ and an $m\times n$ matrix ${\boldsymbol{\mu}}=(\mu_{i,j})$ with nonnegative integer coefficients, we set

$$M^{\boldsymbol{\mu}}:=\prod_{\begin{subarray}{c}1\leq i\leq m\\
1\leq j\leq n\end{subarray}}m_{i,j}^{\mu_{i,j}}\,.$$

We use the standard Landau notation $\mathcal{O}$. We also use the notation $\gg$ as follows. Writing that some property holds true for all integers $\lambda\gg 1$ means that the corresponding property holds true for all $\lambda$ large enough; writing that some property holds true for all integers $\lambda_{1}\gg\lambda_{2},\lambda_{3}$ means that the corresponding property holds true for all $\lambda_{1}$ that is sufficiently large w.r.t. $\lambda_{2}$ and $\lambda_{3}$; writing that some property holds true for all integers $\lambda_{1}\gg\lambda_{2}\gg\lambda_{3}$ means that the corresponding property holds true for all $\lambda_{1}$ that is sufficiently large w.r.t. $\lambda_{2}$, assuming that $\lambda_{2}$ is itself sufficiently large w.r.t. $\lambda_{3}$.

### 2.2. Relation matrices

To shorten the notation, we set

$${\boldsymbol{f}}(z):=(f_{1}(z),\ldots,f_{m}(z))^{\top}\,.$$

For every integer $k\geq 0$, we set

$$A_{k}(z):=A(z)A(z^{q})\cdots A(z^{q^{k-1}})\,,$$

so that $A_{0}(z)={\rm I}_{m}$, the identity matrix of size $m$, $A_{1}(z)=A(z)$, and

$${\boldsymbol{f}}(z)=A_{k}(z){\boldsymbol{f}}(z^{q^{k}})\,,\quad\quad\forall k\geq 0\,. \tag{2.1}$$

Let $\boldsymbol{Y}:=(y_{i,j})_{1\leq i,j\leq m}$ denote a matrix of indeterminates. Given a field $\mathbb{K}$ and a non-negative integer $\delta_{1}$, we let $\mathbb{K}[\boldsymbol{Y}]_{\delta_{1}}$ denote the set of polynomials of degree at most $\delta_{1}$ in each indeterminate $y_{i,j}$. Given two non-negative integers $\delta_{1}$ and $\delta_{2}$, we let $\mathbb{K}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$ denote the set of polynomials $P\in\mathbb{K}[\boldsymbol{Y},z]$ of degree at most $\delta_{1}$ in every indeterminate $y_{i,j}$ and of degree at most $\delta_{2}$ in $z$. The identity theorem and the fact that $\alpha$ is a regular point with respect to (1.1) ensure that every polynomial $P\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$ is well-defined at the point $(A_{k}(\alpha),\alpha^{q^{k}})$ for all $k\gg 1$. Set

$$\mathcal{I}:=\{P\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]\ :\ P(A_{k}(\alpha),\alpha^{q^{k}})=0\,,\;\forall k\gg 1\}\,.$$

#### 2.2.1. Estimates for the dimension of certain vector spaces

Let $\delta_{1}$ and $\delta_{2}$ be two non-negative integers. Set $\mathcal{I}(\delta_{1}):=\mathcal{I}\cap\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]_{\delta_{1}}$ and $\mathcal{I}(\delta_{1},\delta_{2}):=\mathcal{I}\cap\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$. Note that $\mathcal{I}(\delta_{1},\delta_{2})$ is a vector subspace of $\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$, and let $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$ denote a complement to $\mathcal{I}(\delta_{1},\delta_{2})$ in $\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$.

**Lemma 2.2.** Let $d(\delta_{1},\delta_{2})$ denote the dimension of $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$ over $\overline{\mathbb{Q}}$. There exists a positive integer $c_{1}(\delta_{1})$, that does not depend on $\delta_{2}$, such that

$$d(\delta_{1},\delta_{2})\sim c_{1}(\delta_{1})\delta_{2}\,,\mbox{ as $\delta_{2}$ tends to infinity. }$$

*Proof.* Set $h:=(\delta_{1}+1)^{m^{2}}$ and let ${\boldsymbol{\nu}}_{1},\ldots,{\boldsymbol{\nu}}_{h}$ denote an enumeration of the set of all matrices in ${\mathcal{M}}_{m}(\mathbb{Z}_{\geq 0})$ whose entries are at most $\delta_{1}$. Any polynomial $P\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]_{\delta_{1}}$ has a unique decomposition of the form

$$P(\boldsymbol{Y},z):=\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\,,$$

where $p_{j}(z)\in\overline{\mathbb{Q}}(z)$, $1\leq j\leq h$. Since, by definition, $\mathcal{I}(\delta_{1})$ does not contain any non-zero elements of $\overline{\mathbb{Q}}$, it is a strict $\overline{\mathbb{Q}}(z)$-subspace of $\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]_{\delta_{1}}$. Thus, there exist an integer $d\geq 1$ and $d$ vectors of polynomials $(b_{i,1}(z),\ldots,b_{i,h})\in\overline{\mathbb{Q}}[z]^{h}$, $1\leq i\leq d$, which are linearly independent over $\overline{\mathbb{Q}}(z)$ and such that for all $p_{1}(z),\ldots,p_{h}(z)\in\overline{\mathbb{Q}}(z)$:

$$\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\in\mathcal{I}(\delta_{1})\Leftrightarrow\sum_{j=1}^{h}b_{i,j}(z)p_{j}(z)=0\;\;\;\;\forall i,\;1\leq i\leq d\,. \tag{2.2}$$

Since these polynomials only depend on $\delta_{1}$ (and $\mathcal{I}$), there exists $\delta^{\prime}_{1}\geq 0$, which only depends on $\delta_{1}$ (and $\mathcal{I}$), such that

$$b_{i,j}(z)=:\sum_{\kappa=0}^{\delta_{1}^{\prime}}b_{i,j,\kappa}z^{\kappa}\,,\quad\quad b_{i,j,\kappa}\in\overline{\mathbb{Q}}\,.$$

Let us consider $P(\boldsymbol{Y},z)=\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\in\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$ and set

$$p_{j}(z)=:\sum_{\lambda\in\mathbb{Z}}p_{j,\lambda}z^{\lambda}\,,$$

where the numbers $p_{j,\lambda}$ belong to $\overline{\mathbb{Q}}$ and $p_{j,\lambda}:=0$ if $\lambda>\delta_{2}$ or $\lambda<0$. By (2.2), $P$ belongs to $\mathcal{I}(\delta_{1},\delta_{2})$ if and only if

$$\sum_{j=1}^{h}\sum_{\kappa=0}^{\delta_{1}^{\prime}}b_{i,j,\kappa}p_{j,\gamma-\kappa}=0\,,\quad\quad\forall(\gamma,i)\,,\,0\leq\gamma\leq\delta_{2}+\delta^{\prime}_{1}\,,\,1\leq i\leq d\,. \tag{2.3}$$

The number of linearly independent equations in (2.3) is equal to the dimension of $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$. As $\delta_{2}$ tends to infinity, it is equivalent to the number of linearly independent equations in (2.3) such that $\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}$. When $\gamma$, $\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}$, is fixed, the number of linearly independent equations in (2.3) does not depend on $\gamma$. Hence there exists a positive integer $c(\delta_{1})$ which does not depend on $\delta_{2}$ such that

$$\dim\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\sim c(\delta_{1})\delta_{2}\,,\mbox{ as $\delta_{2}$ tends to infinity,}$$

as wanted. A more detailed argument is provided in Section A.1. ∎

**Lemma 2.3.** For every pair of non-negative integers $(\delta_{1},\delta_{2})$, one has

$$\dim\mathcal{I}^{\perp}(2\delta_{1},\delta_{2})\leq 2^{m^{2}}\dim\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\,.$$

*Proof.* Every $P\in\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_{1},\delta_{2}}$ can be decomposed as

$$P(\boldsymbol{Y},z)=\sum_{\ell=1}^{2^{m^{2}}}e_{\ell}(\boldsymbol{Y})^{\delta_{1}}P_{\ell}(\boldsymbol{Y},z)\,, \tag{2.4}$$

where we let $e_{1}(\boldsymbol{Y}),\ldots,e_{2^{m^{2}}}(\boldsymbol{Y})$ denote the $2^{m^{2}}$ distinct monomials of degree at most $1$ in each $y_{i,j}$, and where the polynomials $P_{\ell}(\boldsymbol{Y},z)$ all belong to $\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$. If each polynomial $P_{\ell}$ belongs to $\mathcal{I}(\delta_{1},\delta_{2})$ then $P\in\mathcal{I}(2\delta_{1},\delta_{2})$. Hence, the decomposition (2.4) defines a linear map

$$\left(\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}/\mathcal{I}(\delta_{1},\delta_{2})\right)^{2^{m^{2}}}\mapsto\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_{1},\delta_{2}}/\mathcal{I}(2\delta_{1},\delta_{2})$$

that is surjective. The result follows. ∎

#### 2.2.2. Nullstellensatz and relation matrices

In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix ${\boldsymbol{\phi}}$, whose coordinates are all algebraic over $\overline{\mathbb{Q}}(z)$, and which we call a *relation matrix*. Such a matrix encodes the linear relations over $\overline{\mathbb{Q}}(z)$ between the functions $f_{1}(z),\ldots,f_{m}(z)$ and is the cornerstone of the proof of Theorem 2.1.

We first prove the following lemma.

**Lemma 2.4.** The set $\mathcal{I}$ is a radical ideal of $\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$.

*Proof.* Checking that $\mathcal{I}$ is an ideal of $\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$ is not difficult. If $P_{1},P_{2}\in\mathcal{I}$, then $P_{1}+P_{2}$ vanishes at $(A_{k}(\alpha),\alpha^{q^{k}})$ for all $k\gg 1$ and hence $P_{1}+P_{2}\in\mathcal{I}$. Now let $P_{1}\in\mathcal{I}$ and $P_{2}\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$. On the one hand, $P_{1}(A_{k}(\alpha),\alpha^{q^{k}})=0$ for all $k\gg 1$ and $P_{2}(\boldsymbol{Y},z)$ is well-defined at $(A_{k}(\alpha),\alpha^{q^{k}})$ for $k\gg 1$. We deduce that

$$P_{1}(A_{k}(\alpha),\alpha^{q^{k}})P_{2}(A_{k}(\alpha),\alpha^{q^{k}})=0\quad\quad\forall k\gg 1\,.$$

Hence $P_{1}P_{2}\in\mathcal{I}$. Let $P\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$ be such that $P^{r}\in\mathcal{I}$ for some $r$. If $k$ is a non-negative integer such that $P(A_{k}(\alpha),\alpha^{q^{k}})^{r}=0$, then $P(A_{k}(\alpha),\alpha^{q^{k}})=0$. Hence $P\in\mathcal{I}$ and $\mathcal{I}$ is a radical ideal. ∎

Throughout this article, we let $\mathbb{A}\subset\bigcup_{d\geq 1}\overline{\mathbb{Q}}((z^{1/d}))$ denote the algebraic closure of $\overline{\mathbb{Q}}(z)$ in the field of Puiseux series. By the Newton-Puiseux Theorem, $\mathbb{A}$ is algebraically closed.

**Lemma 2.5.** There exists a matrix ${\boldsymbol{\phi}}(z)\in{\rm GL}_{m}(\mathbb{A})$ such that

$$P({\boldsymbol{\phi}}(z),z)=0\,,$$

for all polynomials $P\in\mathcal{I}$.

*Proof.* Let us consider the affine algebraic set $\mathcal{V}$ associated with the radical ideal $\mathcal{I}$. That is,

$${\mathcal{V}}:=\{{\boldsymbol{\phi}}(z)\in\mathcal{M}_{m}(\mathbb{A})\ :\ P({\boldsymbol{\phi}}(z),z)=0\,,\;\forall P\in\mathcal{I}\}\,.$$

According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]), $\mathcal{V}$ is non-empty as soon as $\mathcal{I}$ is a proper ideal of $\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$. But the definition of $\mathcal{I}$ implies that non-zero constant polynomials do not belong to $\mathcal{I}$. Hence $\mathcal{V}$ is non-empty.

Now, let us assume by contradiction that $\det{\boldsymbol{\phi}}(z)=0$ for all ${\boldsymbol{\phi}}(z)$ in $\mathcal{V}$. By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial $\det\boldsymbol{Y}$ belongs to the radical of the ideal $\mathcal{I}$. Hence $\det\boldsymbol{Y}\in\mathcal{I}$ for $\mathcal{I}$ is radical. Thus, $\det A_{k}(\alpha)=0$ for $k\gg 1$. This provides a contradiction since $A_{k}(\alpha)$ is invertible for all $k\geq 0$. We thus deduce that there exists an invertible matrix ${\boldsymbol{\phi}}(z)$ in $\mathcal{V}$, as wanted. ∎

**Definition 2.6.** A matrix ${\boldsymbol{\phi}}(z)\in{\rm GL}_{m}(\mathbb{A})$ satisfying the property of Lemma 2.5 is called a *relation matrix*.

The next lemma plays a central role in the proof of Theorem 2.1.

**Lemma 2.7.** Let ${\boldsymbol{\phi}}(z)\in{\rm GL}_{m}(\mathbb{A})$ be a relation matrix. Then

$$P\left({\boldsymbol{\phi}}(z)A_{k}(z),z^{q^{k}}\right)=0\,,$$

for all $P\in\mathcal{I}$ and all $k\geq 0$.

*Proof.* Let $P\in\mathcal{I}$, ${\boldsymbol{\phi}}(z)\in{\rm GL}_{m}(\mathbb{A})$ be a relation matrix, and $k$ be a non-negative integer. Set $Q(\boldsymbol{Y},z):=P(\boldsymbol{Y}A_{k}(z),z^{q^{k}})\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$. For every $\ell\gg 1$, the polynomial $Q(\boldsymbol{Y},\alpha^{q^{\ell}})$ is well-defined and we have

$$Q(A_{\ell}(\alpha),\alpha^{q^{\ell}})=P(A_{\ell}(\alpha)A_{k}(\alpha^{q^{\ell}}),(\alpha^{q^{\ell}})^{q^{k}})=P(A_{k+\ell}(\alpha),\alpha^{q^{k+\ell}})=0\,,$$

since $A_{\ell}(\alpha)A_{k}(\alpha^{q^{\ell}})=A_{k+\ell}(\alpha)$. Hence $Q\in\mathcal{I}$ and

$$P({\boldsymbol{\phi}}(z)A_{k}(z),z^{q^{k}})=Q({\boldsymbol{\phi}}(z),z)=0\,,$$

as wanted. ∎

#### 2.2.3. Analyticity and relation matrices

We address now the question of the analyticity of relation matrices.

**Lemma 2.8.** Let ${\boldsymbol{\phi}}(z)\in{\rm GL}_{m}(\mathbb{A})$ be a relation matrix. Then the three following properties holds for $k\gg 1$.

- The point $\alpha^{q^{k}}$ belongs to the disc of convergence of each of the functions $f_{1}(z),\ldots,f_{m}(z)$.

- Each coordinate of ${\boldsymbol{\phi}}(z)$ defines an analytic function on some neighborhood of $\alpha^{q^{k}}$.

- The matrix ${\boldsymbol{\phi}}(\alpha^{q^{k}})$ is invertible.

*Proof.* Since $\lim_{k\to\infty}\alpha^{q^{k}}=0$ and $f_{1}(z),\ldots,f_{m}(z)$ are analytic on some neighborhood of $0$, Property (a) holds for $k\gg 1$. Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, for $k\gg 1$, $\alpha^{q^{k}}$ is neither a singularity of one of the coordinates of ${\boldsymbol{\phi}}(z)$ nor a zero of $\det{\boldsymbol{\phi}}(z)$. We deduce that Properties (b) and (c) hold for $k\gg 1$. ∎

### 2.3. The key Lemma

Let

$$L(X_{1},\ldots,X_{m})=:\sum_{j=1}^{m}\tau_{j}X_{i}\in\overline{\mathbb{Q}}[X_{1},\ldots,X_{r}]\,$$

be defined as in Theorem 2.1. Set ${\boldsymbol{\tau}}:=(\tau_{1},\ldots,\tau_{m})\in\overline{\mathbb{Q}}^{m}$ and $\boldsymbol{X}:=(X_{1},\ldots,X_{m})^{\top}$, so that $L(\boldsymbol{X})={\boldsymbol{\tau}}\boldsymbol{X}$. Given a matrix of indeterminates $\boldsymbol{Y}:=(y_{i,j})_{1\leq i,j\leq m}$, we set

$$F(\boldsymbol{Y},z):=\sum_{i,j}\tau_{i}y_{i,j}f_{j}(z)={\boldsymbol{\tau}}\boldsymbol{Y}{\boldsymbol{f}}(z)\in\overline{\mathbb{Q}}\{z\}[\boldsymbol{Y}]\,,$$

where we recall that ${\boldsymbol{f}}(z):=(f_{1}(z),\ldots,f_{m}(z))^{\top}$. Note that $F$ is a linear form in $\boldsymbol{Y}$. Evaluating at $({\rm I}_{m},\alpha)$, where ${\rm I}_{m}$ is the identity matrix of size $m$, we obtain that

$$F({\rm I}_{m},\alpha)=\sum_{i=1}^{m}\tau_{i}f_{i}(\alpha)=L({\boldsymbol{f}}(\alpha))=0\,. \tag{2.5}$$

**Remark 2.9.** We have $F(\boldsymbol{Y},z)\in\overline{\mathbb{Q}}[\boldsymbol{Y},{\boldsymbol{f}}(z)]\subset\overline{\mathbb{Q}}\{z\}[\boldsymbol{Y}]$. Also, $F(\boldsymbol{Y},z)$ can be seen as an element of $\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$, as we will sometimes do in what follows.

#### 2.3.1. Iterated relations

For every $k\geq 0$, Equality (2.1) implies the following equality in $\mathbb{A}[\boldsymbol{Y}]$:

$$\begin{align*}F(\boldsymbol{Y},z)&=&{\boldsymbol{\tau}}\boldsymbol{Y}{\boldsymbol{f}}(z) \tag{2.6}\\ &=&{\boldsymbol{\tau}}\boldsymbol{Y}A_{k}(z){\boldsymbol{f}}(z^{q^{k}})\\ &=&F(\boldsymbol{Y}A_{k}(z),z^{q^{k}})\,.\end{align*}$$

The point $\alpha$ being regular with respect to (1.1), we deduce from (2.5) that

$$F(A_{k}(\alpha),\alpha^{q^{k}})=0\,,\quad\quad\forall k\geq 0\,. \tag{2.7}$$

#### 2.3.2. The matrices ${\boldsymbol{\Theta}}_{k}(z)$

From now on, we fix a relation matrix ${{\boldsymbol{\phi}}}(z)$ and a non-negative integer $k_{0}$ satisfying the properties of Lemma 2.8. Set

$$\xi:=\alpha^{q^{k_{0}}}\,. \tag{2.8}$$

Item (a) in Lemma 2.8 ensures the existence of a positive real number $r_{1}<1$ such that $0<|\xi|<r_{1}$ and such that all the power series $f_{1}(z),\ldots,f_{m}(z)$ have a radius of convergence larger than $r_{1}$. Then, by Item (b) in the same lemma, we can choose $r_{2}>0$ satisfying $0<|\xi|+r_{2}<r_{1}$ and such that the coefficients of the matrix ${\boldsymbol{\phi}}(z)$ are analytic on the disc $\mathcal{D}(\xi,r_{2})$. For every $k\geq k_{0}$, we set

$${\boldsymbol{\Theta}}_{k}(z):=A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}{\boldsymbol{\phi}}(z)A_{k-k_{0}}(z)\, \tag{2.9}$$

so that we have ${\boldsymbol{\Theta}}_{k}(\xi)=A_{k}(\alpha)$, for every $k\geq k_{0}$.

**Remark 2.10.** By Lemma 2.8, the coefficients of ${\boldsymbol{\Theta}}_{k_{0}}(z)$ are analytic on the disc $\mathcal{D}(\xi,r_{2})$. On the other hand, one has

$${\boldsymbol{\Theta}}_{k}(z)={\boldsymbol{\Theta}}_{k-1}(z)A(z^{q^{k-1-k_{0}}})\,,\quad\quad\forall k>k_{0}\,.$$

This implies that, for every $k\geq k_{0}$, the coefficients of ${\boldsymbol{\Theta}}_{k}(z)$ are analytic on some neighborhood of $\xi$, that is on some disc $\mathcal{D}(\xi,r_{k})\subset\mathcal{D}(\xi,r_{2})$. In what follows, we will consider the expression $F({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$. Formally, it is a polynomial in $f_{1}(z^{q^{k-k_{0}}}),\ldots,f_{m}(z^{q^{k-k_{0}}})$ and the coordinates of ${\boldsymbol{\Theta}}_{k}(z)$. Note that it also defines an analytic function on $\mathcal{D}(\xi,r_{k})\subset\mathcal{D}(\xi,r_{2})$. In addition, $F({\boldsymbol{\Theta}}_{k_{0}}(z),z)$ is analytic on $\mathcal{D}(\xi,r_{2})$. Indeed, the functions $f_{1}(z),\ldots,f_{m}(z)$ are analytic on $\mathcal{D}(0,r_{1})\supset\mathcal{D}(\xi,r_{2})$, while our choice of $k_{0}$ ensures that the coordinates of ${\boldsymbol{\Theta}}_{k_{0}}(z)$ are analytic on $\mathcal{D}(\xi,r_{2})$.

#### 2.3.3. The key lemma

The end of the section is devoted to proof of the following result.

**Lemma 2.11.** One has $F({\boldsymbol{\Theta}}_{k_{0}}(z),z)=0$.

In what follows, we argue by contradiction, assuming that

$$F({\boldsymbol{\Theta}}_{k_{0}}(z),z)\not=0\,. \tag{2.10}$$

We divide the proof of Lemma 2.11 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an auxiliary function by considering some sort of Padé approximant of type I for the first powers of $F(\boldsymbol{Y},z)$. In Step (UB) we compute some upper bound for the absolute value of the evaluation of our auxiliary function at $(A_{k}(\alpha),\alpha^{q^{k}})$, for large $k$, by means of analytic estimates. In Step (NV) we prove that our auxiliary function is non-vanishing at $(A_{k}(\alpha),\alpha^{q^{k}})$ for infinitely many $k$. In Step (LB), we provide a lower bound for the absolute value of the evaluation of our auxiliary function at $(A_{k}(\alpha),\alpha^{q^{k}})$, for infinitely many $k$, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction.

Step (AF). Given a formal power series $E:=\sum_{\lambda\geq 0}e_{\lambda}(\boldsymbol{Y})z^{\lambda}\in\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$ and an integer $p>0$, we let

$$E_{p}:=\sum_{\lambda=0}^{p-1}e_{\lambda}(\boldsymbol{Y})z^{\lambda}\in\overline{\mathbb{Q}}[\boldsymbol{Y},z]$$

denote the truncation of $E$ at order $p$ with respect to $z$. We recall that $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$ is a complement to $\mathcal{I}(\delta_{1},\delta_{2})$ in $\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$.

**Lemma 2.12.** Let $\delta_{1}\geq 0$ and $\delta_{2}\gg\delta_{1}$ be two integers. Let $p:=\left\lfloor\frac{\delta_{1}\delta_{2}}{2^{m^{2}+2}}\right\rfloor$. Then there exist polynomials $P_{i}\in\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$, $0\leq i\leq\delta_{1}$, not all zero, such that the formal power series

$$E(\boldsymbol{Y},z):=\displaystyle\sum_{j=0}^{\delta_{1}}P_{j}(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{j}\in\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$$

satisfies $E_{p}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=0$ for all $k\geq k_{0}$.

*Proof.* Set

$$\mathcal{J}(\delta_{1},\delta_{2}):=\{P\in\overline{\mathbb{Q}}[z,\boldsymbol{Y}]\ :\ P(A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}\boldsymbol{Y},z)\in\mathcal{I}(\delta_{1},\delta_{2})\}\,.$$

The $\overline{\mathbb{Q}}$-vector spaces $\mathcal{J}(\delta_{1},\delta_{2})$ and $\mathcal{I}(\delta_{1},\delta_{2})$ have same dimension. This follows directly from the fact that the map

$$\begin{array}[]{ccc}\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}&\rightarrow&\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}\\
P(\boldsymbol{Y},z)&\mapsto&P(A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}\boldsymbol{Y},z)\end{array}$$

is an isomorphism, the matrix $A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}$ being invertible. Furthermore, we have

$$P({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=0\,,\quad\quad\forall P\in\mathcal{J}(\delta_{1},\delta_{2}),\;\forall k\geq k_{0}\,. \tag{2.11}$$

Indeed, if $P\in\mathcal{J}(\delta_{1},\delta_{2})$, then $P(A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}\boldsymbol{Y},z)\in\mathcal{I}(\delta_{1},\delta_{2})$, and Lemma 2.7 implies that

$$P(A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}{\boldsymbol{\phi}}(z)A_{k}(z),z^{q^{k}})=0\,,\quad\quad\forall k\geq 0\,.$$

For $k\geq k_{0}$, replacing $k$ by $k-k_{0}$ in the previous equality, we obtain that

$$P(A_{k_{0}}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_{0}}})^{-1}{\boldsymbol{\phi}}(z)A_{k-k_{0}}(z),z^{q^{k-k_{0}}})=0\,.$$

By (2.9), we thus have $P({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=0$.

Let $p$ be as in the lemma and let us consider the three $\overline{\mathbb{Q}}$-linear maps:

$$\begin{aligned}\left\{\begin{array}[]{cc}\left(\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\right)^{\delta_{1}+1}\\
(P_{0}(\boldsymbol{Y},z),\ldots,P_{\delta_{1}}(\boldsymbol{Y},z))\end{array}\right.\\ \big\downarrow\\ \left\{\begin{array}[]{c}\overline{\mathbb{Q}}[\boldsymbol{Y}]_{2\delta_{1}}[[z]]\\
E(\boldsymbol{Y},z):=\sum_{j=0}^{\delta_{1}}P_{j}(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{j}\end{array}\right.\\ \big\downarrow\\ \left\{\begin{array}[]{c}\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_{1},p-1}\\
E_{p}(\boldsymbol{Y},z)\end{array}\right.\\ \big\downarrow\\ \left\{\begin{array}[]{c}\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_{1},p-1}/\mathcal{J}(2\delta_{1},p-1)\\
E_{p}(\boldsymbol{Y},z)\mod\mathcal{J}(2\delta_{1},p-1)\end{array}\right.\end{aligned}$$

Note that these maps are well-defined. By Lemma 2.2, the dimension of the $\overline{\mathbb{Q}}$-vector space $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$ is at least equal to $\frac{c_{1}(\delta_{1})}{2}\delta_{2}$, assuming that $\delta_{2}$ is large enough. It follows that

$$\dim_{\overline{\mathbb{Q}}}\left(\left(\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\right)^{\delta_{1}+1}\right)\geq\frac{c_{1}(\delta_{1})}{2}(\delta_{1}+1)\delta_{2}\,. \tag{2.16}$$

For every pair of non-negative integers $(u,v)$, set

$$\overline{\mathcal{J}}(u,v):=\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{u,v}/\mathcal{J}(u,v)\,.$$

Since $\mathcal{J}(\delta_{1},\delta_{2})$ and $\mathcal{I}(\delta_{1},\delta_{2})$ have same dimension, Lemma 2.3 implies that

$$\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(2\delta_{1},p-1)\leq 2^{m^{2}}\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(\delta_{1},p-1)\,.$$

Now, if $\delta_{2}$ is sufficiently large, Lemma 2.2 ensures that

$$\dim_{\overline{\mathbb{Q}}}\overline{\mathcal{J}}(\delta_{1},p-1)\leq 2c_{1}(\delta_{1})p\,.$$

On the other hand, the choice of $p$ ensures that

$$2^{m^{2}}\left(2c_{1}(\delta_{1})p\right)<\frac{c_{1}(\delta_{1})}{2}(\delta_{1}+1)\delta_{2}$$

and (2.16) implies that

$$\dim_{\overline{\mathbb{Q}}}\left(\left(\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\right)^{\delta_{1}+1}\right)>\dim_{\overline{\mathbb{Q}}}\left(\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_{1},p-1}/\mathcal{J}(2\delta_{1},p-1)\right)\,.$$

Hence the $\overline{\mathbb{Q}}$-linear map defined by

$$(P_{0}(\boldsymbol{Y},z),\ldots,P_{\delta_{1}}(\boldsymbol{Y},z))\mapsto E_{p}(\boldsymbol{Y},z)\mod\mathcal{J}(2\delta_{1},p-1)$$

has a non-trivial kernel. We deduce the existence of polynomials $P_{0},\ldots,P_{\delta_{1}}$ in $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$, not all zero, such that $E_{p}\in\mathcal{J}(2\delta_{1},p-1)$. By (2.11), we obtain that $E_{p}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=0$ for all $k\geq k_{0}$. This ends the proof. ∎

Let $E\in\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$ be a formal power series satisfying the properties of Lemma 2.12 and let $v_{0}$ be the smallest index such that the polynomial $P_{v_{0}}$ is non-zero. Then the formal power series

$$\mathfrak{E}(\boldsymbol{Y},z):=\sum_{j\geq v_{0}}P_{j}(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{j-v_{0}}\in\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]\,$$

is the auxiliary function that we were looking for. Note that we have

$$\mathfrak{E}(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{v_{0}}=E(\boldsymbol{Y},z)\,. \tag{2.17}$$

Warning. The function $\mathfrak{E}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$ can be though of as a simultaneous Padé approximant of type I for the first $\delta_{1}$th powers of $F({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$. However, we have to be careful: $F({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$ it is not necessarily a power series in $z$. It is a linear combination of $f_{1}(z^{q^{k-k_{0}}}),\ldots,f_{m}(z^{q^{k-k_{0}}})$ whose coefficients are only known to be algebraic over $\overline{\mathbb{Q}}(z)$. We only know that $F({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$ is analytic in some neighborhood of the point $\xi$.

Step (UB). The aim of this step is to prove that there exists a real number $c_{2}>0$ such that

$$|\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})|\leq e^{-c_{2}q^{k}\delta_{1}\delta_{2}}\,,\quad\quad\forall k\gg\delta_{2}\gg\delta_{1}\,. \tag{2.18}$$

According to Remark 2.10, the functions $\mathfrak{E}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$, $F({\boldsymbol{\Theta}}_{k_{0}}(z),z)^{v_{0}}$, and $E({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})$ are all analytic on the disc $\mathcal{D}(\xi,r_{k})$. Hence they respectively have power series expansions of the form

$$\begin{align*}\quad\mathfrak{E}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})&=:&\sum_{\lambda=0}^{+\infty}e_{\lambda,k}(z-\xi)^{\lambda}\,,\quad e_{\lambda,k}\in\mathbb{C}\,, \tag{2.19}\\ F({\boldsymbol{\Theta}}_{k_{0}}(z),z)^{v_{0}}&=:&\sum_{\lambda=0}^{+\infty}a_{\lambda}(z-\xi)^{\lambda}\,,\quad a_{\lambda}\in\mathbb{C}\,, \tag{2.20}\\ \quad E({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})&=:&\sum_{\lambda=0}^{+\infty}\epsilon_{\lambda,k}(z-\xi)^{\lambda}\,,\quad\epsilon_{\lambda,k}\in\mathbb{C}\,. \tag{2.21}\end{align*}$$

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (2.18).

**Lemma 2.13.** Let $p$ be defined as in Lemma 2.12. There exists a real number $\gamma>0$ that does not depend on the integers $\delta_{1},\delta_{2}$, $\lambda$, and $k$, and such that

$$|\epsilon_{\lambda,k}|\leq e^{-\gamma q^{k}p}\,,\quad\quad\forall k\gg\delta_{2}\gg\delta_{1},\lambda\,.$$

Using (2.6), we get that

$$F({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=F({\boldsymbol{\Theta}}_{k_{0}}(z),z)\,,\;\;\forall k\geq k_{0}\,.$$

By (2.17), we thus have

$$\mathfrak{E}({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})F({\boldsymbol{\Theta}}_{k_{0}}(z),z)^{v_{0}}=E({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})\,, \tag{2.22}$$

for all $k\geq k_{0}$ and all $z\in\mathcal{D}(\xi,r_{k})$. We use now our assumption that $F({\boldsymbol{\Theta}}_{k_{0}}(z),z)$ is non-zero (see (2.10)). There thus exists at least one non-zero coefficient $a_{\lambda}$ in (2.20). Let us consider the least integer $\lambda_{0}$ such that $a_{\lambda_{0}}\not=0$. Identifying the coefficients of $(z-\xi)^{\lambda_{0}}$ in the power series expansion of both sides of (2.22) with the help of (2.19), (2.20), and (2.21), we obtain that

$$e_{0,k}a_{\lambda_{0}}=\epsilon_{\lambda_{0},k}\,,\;\;\forall k\geq k_{0}\,. \tag{2.23}$$

Since ${\boldsymbol{\Theta}}_{k}(\xi)=A_{k}(\alpha)$ (see (2.9)) and $a_{\lambda_{0}}$ depends only on $\delta_{1}$ but not on $k$, we infer from Lemma 2.13, Equality (2.23), and the definition of $p$ (see Lemma 2.12), the existence of a real number $c_{2}>0$ that does not depend on $\delta_{1}$, $\delta_{2}$, and $k$, such that

$$\begin{aligned}\left|\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})\right|&=&\left|\mathfrak{E}({\boldsymbol{\Theta}}_{k}(\xi),\xi^{q^{k-k_{0}}})\right|\\ &=&|e_{0,k}|\\ &=&|\epsilon_{\lambda_{0},k}|/|a_{\lambda_{0}}|\\ &\leq&e^{-c_{2}q^{k}\delta_{1}\delta_{2}}\,,\quad\quad\forall k\gg\delta_{2}\gg\delta_{1}\,.\end{aligned}$$

This proves the upper bound (2.18), as wanted.

Now, it remains to prove Lemma 2.13.

*Proof of Lemma 2.13.* Set

$$G(\boldsymbol{Y},z):=E(\boldsymbol{Y},z)-E_{p}(\boldsymbol{Y},z)\in\overline{\mathbb{Q}}\{z\}[\boldsymbol{Y}]\,,$$

where $p$ is defined as in Lemma 2.12. By Lemma 2.12, we have

$$G({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})=E({\boldsymbol{\Theta}}_{k}(z),z^{q^{k-k_{0}}})\,,\quad\quad\forall k\geq k_{0}\,. \tag{2.24}$$

Let ${\boldsymbol{\nu}}_{1},\ldots,{\boldsymbol{\nu}}_{s}$ denote an enumeration of all the $m\times m$ matrices with coefficients in the set $\{0,1,\ldots,2\delta_{1}\}$. There exists a unique decomposition of the form

$$G(\boldsymbol{Y},z)=:\sum_{i=1}^{s}\sum_{\lambda=p}^{\infty}g_{\lambda,i}z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{i}}\,,$$

where $g_{\lambda,i}\in\overline{\mathbb{Q}}$. For every $i$, $1\leq i\leq s$, we define the formal power series

$$G_{i}(z):=\sum_{\lambda=p}^{\infty}g_{\lambda,i}z^{\lambda}\in\overline{\mathbb{Q}}[[z]]\,.$$

By definition of $F(\boldsymbol{Y},z)$, these series belong to $\overline{\mathbb{Q}}[z,{\boldsymbol{f}}(z)]$. In particular, they are analytic on some disc $\mathcal{D}(0,r)$ with $r>r_{1}$ (where $r_{1}$ is defined at the beginning of Section 2.3.2). From the Cauchy-Hadamard inequality, there exists a positive real number $\gamma_{1}(\delta_{1},\delta_{2})$ such that

$$|g_{\lambda,i}|\leq\gamma_{1}(\delta_{1},\delta_{2})r_{1}^{-\lambda}\,,\quad\quad\forall\lambda\geq 0\,. \tag{2.25}$$

For every $k\geq k_{0}$, $G_{i}(z^{q^{k-k_{0}}})$ can thus be written as

$$G_{i}(z^{q^{k-k_{0}}})=:\sum_{\lambda=q^{k-k_{0}}p}^{\infty}g_{\lambda,i,k}z^{\lambda}\,, \tag{2.26}$$

with $g_{\lambda,i,k}\in\overline{\mathbb{Q}}$. Furthermore, this power series is absolutely convergent on the disc $\mathcal{D}(0,r_{1})$. Since $r_{1}\leq 1$, we deduce from (2.25) that

$$|g_{\lambda,i,k}|\leq\gamma_{1}(\delta_{1},\delta_{2})r_{1}^{-\lambda q^{k_{0}-k}}\leq\gamma_{1}(\delta_{1},\delta_{2})r_{1}^{-\lambda}\,, \tag{2.27}$$

for all $\lambda\geq 0$, $i\in\{1,\ldots,s\}$, and $k\geq k_{0}$. On the other hand, every function $G_{i}(z^{q^{k-k_{0}}})$, $1\leq i\leq s$, $k\geq k_{0}$, is analytic on the disc $\mathcal{D}(\xi,r_{k})$. Thus, we can write

$$G_{i}(z^{q^{k-k_{0}}})=:\sum_{\lambda=0}^{\infty}h_{\lambda,i,k}(z-\xi)^{\lambda}\,, \tag{2.28}$$

where $h_{\lambda,i,k}\in\mathbb{C}$. Since by assumption $\mathcal{D}(\xi,r_{k})\subset\mathcal{D}(0,r_{1})$, the two power series expansions (2.26) and (2.28) match on $\mathcal{D}(\xi,r_{k})$. Using the equality

$$z^{\gamma}=((z-\xi)+\xi)^{\gamma}=\sum_{\lambda=0}^{\gamma}\binom{\gamma}{\lambda}\xi^{\gamma-\lambda}(z-\xi)^{\lambda} \tag{2.29}$$

and identifying, for every $\lambda\geq 0$, the coefficients of $(z-\xi)^{\lambda}$ in (2.26) and (2.28), we deduce that

$$h_{\lambda,i,k}=\sum_{\begin{subarray}{c}\gamma\geq q^{k-k_{0}}p\\
\gamma\geq\lambda\end{subarray}}\binom{\gamma}{\lambda}g_{\gamma,i,k}\xi^{\gamma-\lambda}\,. \tag{2.30}$$

For $\gamma\geq\lambda$, one has

$$\binom{\gamma}{\lambda}=\frac{\gamma!}{(\gamma-\lambda)!\lambda!}\leq\gamma^{\lambda}\,. \tag{2.31}$$

Given $\lambda\geq 0$, we have that $\lambda<q^{k-k_{0}}p$ as soon as $k$ is large enough, and since $|\xi|<r_{1}$, we infer from (2.27) and (2.30) the existence of a real number $\gamma_{2}>0$ that does not depend on $\delta_{1}$, $\delta_{2}$, $\lambda$, and $k$, such that

$$|h_{\lambda,i,k}|\leq e^{-\gamma_{2}q^{k}p}\,,\quad\quad\forall k\gg\delta_{1},\delta_{2},\lambda\,. \tag{2.32}$$

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in $z-\xi$ of ${\boldsymbol{\Theta}}_{k}(z)^{{\boldsymbol{\nu}}_{i}}$, $1\leq i\leq s$. Given a power series $Q(z)\in\overline{\mathbb{Q}}\{z\}$ and $k\geq 0$, we write

$$Q(z^{q^{k-k_{0}}})=:\sum_{\lambda=0}^{\infty}q_{\lambda,k}(z-\xi)^{\lambda}\,.$$

For all $k$ large enough, $\xi^{q^{k-k_{0}}}$ belongs to the domain of analyticity of $Q(z)$. Using again (2.29) and (2.31) we obtain that, for every $\lambda\geq 0$, $|q_{\lambda,k}|=\mathcal{O}(1)$ as $k$ tends to infinity, where the underlying constant in the $\mathcal{O}$ notation depends both on $Q(z)$ and $\lambda$. Fix some $\lambda\geq 0$. Let $v\geq 0$ be an integer such that the coordinates of $z^{v}A(z)$ have no poles at $0$. The coordinates of $z^{v}A(z)$ are convergent power series at $0$, and the points $\xi^{q^{k-k_{0}}}$ belong to their domain of analyticity for $k$ large enough. Then, the coefficients of $(z-\xi)^{\lambda}$ in the power series expansion in $z-\xi$ of each of the coordinates of $z^{vq^{k-k_{0}}}A(z^{q^{k-k_{0}}})$ belong to $\mathcal{O}(1)$ as $k$ tends to infinity. Using (2.29), we write

$$\begin{aligned}z^{-vq^{k-k_{0}}}=&\,\xi^{-vq^{k-k_{0}}}\left(1+\sum_{\lambda=1}^{vq^{k-k_{0}}}\binom{vq^{k-k_{0}}}{\lambda}\xi^{-\lambda}(z-\xi)^{\lambda}\right)^{-1}\\ =&\,\xi^{-vq^{k-k_{0}}}+\\ &\quad\quad\sum_{\lambda=1}^{\infty}\left(\xi^{-vq^{k-k_{0}}}\sum_{t=1}^{\lambda}\sum_{\lambda_{1}+\cdots+\lambda_{t}=\lambda}\prod_{i=1}^{t}\binom{vq^{k-k_{0}}}{\lambda_{i}}\xi^{-\lambda_{i}}\right)(z-\xi)^{\lambda}\\ =:&\,\sum_{\lambda=0}^{\infty}r_{\lambda,k}(z-\xi)^{\lambda}\,.\end{aligned}$$

Using (2.31), we deduce the existence of a real number $\gamma_{3}>0$ which does not depend on $k$ and such that $|r_{\lambda,k}|=\mathcal{O}(e^{\gamma_{3}q^{k}})$ as $k$ tends to infinity. It follows that the absolute value of the coefficient of $(z-\xi)^{\lambda}$, in the power series expansion in $z-\xi$ of each of the coordinates of $A(z^{q^{k-k_{0}}})$, belongs to $\mathcal{O}(e^{\gamma_{3}q^{k}})$ as $k$ tends to infinity, where the underlying constant in the $\mathcal{O}$ notation depends on $\lambda$ but not on $\delta_{1}$, $\delta_{2}$, and $k$.

By Remark 2.10, the monomial ${\boldsymbol{\Theta}}_{k}(z)^{{\boldsymbol{\nu}}_{i}}$ is analytic on $\mathcal{D}(\xi,r_{k})$ for every $i$, $1\leq i\leq s$, and every $k\geq k_{0}$. Thus, we can write

$${\boldsymbol{\Theta}}_{k}(z)^{{\boldsymbol{\nu}}_{i}} =: \sum_{\lambda=0}^{+\infty}\theta_{\lambda,i,k}(z-\xi)^{\lambda}\,, \tag{2.33}$$

where $\theta_{\lambda,i,k}\in\mathbb{C}$. Using the recurrence relation

$${\boldsymbol{\Theta}}_{k+1}(z)={\boldsymbol{\Theta}}_{k}(z)A(z^{q^{k-k_{0}}})\,,$$

we obtain the existence of a real number $\gamma_{4}(\lambda)>0$ that does not depend on $i$, $\delta_{1}$, $\delta_{2}$, and $k$, such that the absolute value of the coefficient of $(z-\xi)^{\lambda}$ in each of the coordinates of ${\boldsymbol{\Theta}}_{k}(z)$ is at most $e^{\gamma_{4}(\lambda)q^{k}}$. Since $|{\boldsymbol{\nu}}_{i}|\leq 2m^{2}\delta_{1}$ for each $i$, there exists a real number $\gamma_{5}(\lambda)>0$ that does not depend on $i$, $\delta_{1}$, $\delta_{2}$, and $k$, such that

$$|\theta_{\lambda,i,k}|<e^{\gamma_{5}(\lambda)\delta_{1}q^{k}}\,,\quad\quad\forall i,\,1\leq i\leq s,\,\forall k\geq k_{0}\,. \tag{2.34}$$

From (2.21), (2.24), (2.28), and (2.33), we deduce that

$$\sum_{i=1}^{s}\left(\sum_{\lambda=0}^{+\infty}h_{\lambda,i,k}(z-\xi)^{\lambda}\right)\left(\sum_{\lambda=0}^{+\infty}\theta_{\lambda,i,k}(z-\xi)^{\lambda}\right)=\sum_{\lambda=0}^{+\infty}\epsilon_{\lambda,k}(z-\xi)^{\lambda}\,. \tag{2.35}$$

Finally, identifying the coefficents of $(z-\xi)^{\lambda}$ in both sides of (2.35), we have

$$\epsilon_{\lambda,k}=\sum_{i=1}^{s}\sum_{\gamma=0}^{\lambda}h_{\gamma,i,k}\theta_{\lambda-\gamma,i,k}\,.$$

Note that $p\gg\delta_{1}$ when $\delta_{2}\gg\delta_{1}$. Inequalities (2.32) and (2.34) imply the existence of a real number $\gamma_{6}>0$ that does not depend on $\delta_{1}$, $\delta_{2}$, $\lambda$, and $k$, and such that

$$|\epsilon_{\lambda,k}|\leq e^{-\gamma_{6}q^{k}p}\,,\quad\quad\forall k\gg\delta_{2}\gg\delta_{1},\lambda\,.$$

Setting $\gamma:=\gamma_{6}$, this ends the proof. ∎

Step (NV). Let us first recall that by (2.7) we have

$$F(A_{k}(\alpha),\alpha^{q^{k}})=0\,,\quad\quad\forall k\geq 0\,.$$

By construction of our auxiliary function, we deduce that

$$\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})=P_{v_{0}}(A_{k}(\alpha),\alpha^{q^{k}})\,.$$

Furthermore, since this construction ensures that $P_{v_{0}}\notin\mathcal{I}$, there exists an infinite set of positive integers $\mathcal{E}$ such that

$$P_{v_{0}}(A_{k}(\alpha),\alpha^{q^{k}})\not=0\,,\quad\quad\forall k\in\mathcal{E}\,.$$

Without any loss of generality, we assume that $k\geq k_{0}$ for all $k\in\mathcal{E}$.

Step (LB). Given an algebraic number $\beta$, we let $h(\beta)$ denote the absolute logarithmic Weil height of $\beta$ (see [26, Chapter 3] or Section A.2 for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers $\beta$ and $\gamma$, one has (see [26, Property 3.3]):

$$\begin{align*}h(\beta+\gamma)&\leq&h(\beta)+h(\gamma)+\log 2\\ h(\beta\gamma)&\leq&h(\beta)+h(\gamma) \tag{2.36}\\ h(\beta^{n})&=&|n|h(\beta),\quad\beta\not=0,\;n\in\mathbb{Z}\,.\end{align*}$$

Let $P:=\sum_{{\boldsymbol{k}}\in K}a_{{\boldsymbol{k}}}\boldsymbol{X}^{\boldsymbol{k}}\in\overline{\mathbb{Q}}[X_{1},\ldots,X_{n}]$, and $\beta_{1},\ldots,\beta_{n}\in\overline{\mathbb{Q}}$, we deduce from [26, Lemma 3.7] that

$$h(P(\beta_{1},\ldots,\beta_{n}))\leq\sum_{i=1}^{n}\log(1+\deg_{X_{i}}(P))+\sum_{i=1}^{n}(\deg_{X_{i}}P)h(\beta_{i})+\sum_{{\boldsymbol{k}}\in K}h(a_{\boldsymbol{k}})\,. \tag{2.37}$$

Given a number field ${\bf k}$, we have the fundamental *Liouville inequality* (see [26, p. 82]):

$$\log|\beta|\geq-[{\bf k}:\mathbb{Q}]h(\beta)\,,\quad\quad\forall\beta\not=0\in{\bf k}\,. \tag{2.38}$$

We are going to use (2.38) to find a lower bound for $|\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})|$. A simple computation by induction on $k$ shows that the height of each coordinate of $A_{k}(\alpha)$ is at most $\gamma q^{k}$ for some $\gamma>0$ that does not depend on $k$ (see Section A.2 for more detail). The polynomial $P_{v_{0}}(\boldsymbol{Y},z)$ has degree at most $\delta_{1}$ in each indeterminate $y_{i,j}$ and degree at most $\delta_{2}$ in $z$. Furthermore, its coefficients are algebraic numbers which only depend on the parameters $\delta_{1}$ and $\delta_{2}$. Using (2.36) and (2.37), we obtain that the height of the algebraic number $P_{v_{0}}(A_{k}(\alpha),\alpha^{q^{k}})$ is at most $cq^{k}\delta_{2}$ for some constant $c$ that does not depend on $\delta_{1}$, $\delta_{2}$, and $k$, assuming that $k\gg\delta_{2}\geq\delta_{1}$. Since these algebraic numbers belong to a fixed number field, Liouville’s inequality ensures the existence of $c_{3}>0$ that does not depend on $\delta_{1}$, $\delta_{2}$, and $k$, and such that

$$|\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})|=|P_{v_{0}}(A_{k}(\alpha),\alpha^{q^{k}})|\geq e^{-c_{3}q^{k}\delta_{2}}\,,\quad\quad\forall k\in\mathcal{E},k\gg\delta_{2}\geq\delta_{1}\,. \tag{2.39}$$

We are now ready to end the proof of our key lemma.

*Proof of Lemma 2.11.* By Inequalities (2.18) and (2.39), we obtain that

$$e^{-c_{3}q^{k}\delta_{2}}\leq|\mathfrak{E}(A_{k}(\alpha),\alpha^{q^{k}})|\leq e^{-c_{2}q^{k}\delta_{1}\delta_{2}}\,,\quad\quad\forall k\in\mathcal{E},\,k\gg\delta_{2}\gg\delta_{1}\,.$$

We deduce that

$$c_{3}\geq c_{2}\delta_{1}\,.$$

Since $c_{2}$ and $c_{3}$ are positive numbers which do not depend on $\delta_{1}$, this provides a contradiction, as soon as $\delta_{1}$ is large enough. ∎

### 2.4. End of the proof of Theorem 2.1

The coordinates of ${\boldsymbol{\phi}}(z)$ being algebraic over $\overline{\mathbb{Q}}(z)$, they generate a finite extension of $\overline{\mathbb{Q}}(z)$. Let $\mathbf{k}\subset\mathbb{A}$ denote this extension and let $\gamma\geq 1$ be the degree of $\mathbf{k}$. We recall that $\mathbb{A}$ is the algebraic closure of $\overline{\mathbb{Q}}(z)$ in the field of Puiseux series. Choosing a primitive element $\varphi(z)$ in $\mathbf{k}$, we obtain a decomposition of the form

$${\boldsymbol{\phi}}(z)=:\sum_{j=0}^{\gamma-1}{\boldsymbol{\phi}}_{j}(z)\varphi(z)^{j}\,, \tag{2.40}$$

where the matrices ${\boldsymbol{\phi}}_{j}(z)$, $0\leq j\leq\gamma-1$, have coefficients in $\overline{\mathbb{Q}}(z)$. Let $d(z)\in\overline{\mathbb{Q}}[z]$ denote a common denominator of the coordinates of the matrices ${\boldsymbol{\phi}}_{j}(z)$. Without any loss of generality, we can assume that in (2.8) the integer $k_{0}$ has been chosen large enough so that $\varphi(z)$ is analytic at $\xi=\alpha^{q^{k_{0}}}$ and $d(\alpha^{q^{k_{0}}})\neq 0$. Let $q(z)$ denote the least common multiple of the denominators of the coordinates of the matrix $A_{k_{0}}^{-1}(z)$. Since $\alpha$ is assumed to be regular with respect to the Mahler system (1.1), we have that $q(\alpha)\not=0$.

By Lemma 2.11, we know that $F({\boldsymbol{\Theta}}_{k_{0}}(z),z)=0$, and substituting $z^{q^{k_{0}}}$ for $z$, we obtain that $F({\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}}),z^{q^{k_{0}}})=0$. The function $F(\boldsymbol{Y},z)$ being linear in $\boldsymbol{Y}$, we deduce that

$$F\left(\frac{d(z^{q^{k_{0}}})q(z)}{d(\alpha^{q^{k_{0}}})q(\alpha)}{\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}}),z^{q^{k_{0}}}\right)=0\,.$$

Writing ${\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}})={\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}})A_{k_{0}}(z)^{-1}A_{k_{0}}(z)$ and using (2.6), we get that

$$F\left(\frac{d(z^{q^{k_{0}}})q(z)}{d(\alpha^{q^{k_{0}}})q(\alpha)}{\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}})A_{k_{0}}(z)^{-1},z\right)=0\,. \tag{2.41}$$

Now, let us consider the linear form in $X_{1},\ldots,X_{n}$ defined by:

$$Q(z,\boldsymbol{X}):={\boldsymbol{\tau}}\left(\frac{d(z^{q^{k_{0}}})q(z)}{d(\alpha^{q^{k_{0}}})q(\alpha)}{\boldsymbol{\Theta}}_{k_{0}}(z^{q^{k_{0}}})A_{k_{0}}(z)^{-1}\right)\boldsymbol{X}\,.$$

Thus, the coefficient of each $X_{i}$ in $Q(z,\boldsymbol{X})$ belongs to $\overline{\mathbb{Q}}[z,\varphi(z^{q^{k_{0}}})]$. Since $\varphi(z^{q^{k_{0}}})$ is analytic at $\alpha$, the coefficients of $Q(z,\boldsymbol{X})$ are analytic at $\alpha$. Moreover, since ${\boldsymbol{\Theta}}_{k_{0}}(\alpha^{q^{k_{0}}})={\boldsymbol{\Theta}}_{k_{0}}(\xi)=A_{k_{0}}(\alpha)$, we deduce that

$$Q(\alpha,\boldsymbol{X})={\boldsymbol{\tau}}\boldsymbol{X}=L(\boldsymbol{X})\,.$$

Finally, it follows from (2.41) that

$$Q(z,{\boldsymbol{f}}(z))=0\,.$$

There is only one point left to address: we have lifted the linear relation between $f_{1}(\alpha),\ldots,f_{m}(\alpha)$ into a linear relation between $f_{1}(z),\ldots,f_{m}(z)$, but this relation is over $\overline{\mathbb{Q}}[z,\varphi(z^{q^{k_{0}}})]$. Since the field $\overline{\mathbb{Q}}(z,{\boldsymbol{f}}(z))$ is a regular extension of $\overline{\mathbb{Q}}(z)$ (see [1, Lemme 3.2]), we have that $\overline{\mathbb{Q}}(z)({\boldsymbol{f}}(z))$ and $\mathbb{A}$ are linearly disjoint over $\overline{\mathbb{Q}}(z)$ (see [14, Chapter VIII]). Let $\delta$ denote the degree of $\varphi(z^{q^{k_{0}}})$ over $\overline{\mathbb{Q}}(z)$, so that the functions $\varphi(z^{q^{k_{0}}})^{j}$, $0\leq j\leq\delta-1$, are linearly independent over $\overline{\mathbb{Q}}(z)$. Since $\overline{\mathbb{Q}}(z)({\boldsymbol{f}}(z))$ and $\mathbb{A}$ are linearly disjoint over $\overline{\mathbb{Q}}(z)$, these functions remain linearly independent over $\overline{\mathbb{Q}}(z)({\boldsymbol{f}}(z))$. Thus, splitting the linear form $Q$ as

$$Q(z,\boldsymbol{X})=:\sum_{j=0}^{\delta-1}Q_{j}(z,\boldsymbol{X})\varphi(z^{q^{k_{0}}})^{j}\,,$$

where $Q_{j}(z,\boldsymbol{X})\in\overline{\mathbb{Q}}[z,\boldsymbol{X}]$ are linear forms, we deduce that

$$Q_{j}(z,{\boldsymbol{f}}(z))=0\,,\quad\quad\forall j,\;0\leq j\leq\delta-1\,.$$

Finally, setting

$$\overline{L}(z,\boldsymbol{X}):=\sum_{j=0}^{\delta-1}Q_{j}(z,\boldsymbol{X})\varphi(\alpha^{q^{k_{0}}})^{j}\in\overline{\mathbb{Q}}[z,\boldsymbol{X}]\,,$$

we obtain that $\overline{L}(z,{\boldsymbol{f}}(z))=0$ and $\overline{L}(\alpha,\boldsymbol{X})=L(\boldsymbol{X})$, as wanted. This ends the proof of Theorem 2.1. ∎

## 3. From linear to algebraic relations

In this section, we end the proof of Theorem 1.2. In order to deduce Theorem 1.2 from Theorem 2.1, the key observation is that, given $M_{q}$-functions $f_{1}(z),\ldots,f_{m}(z)$ related by a $q$-Mahler system, the $M_{q}$-functions obtained by considering all monomials of a given degree in $f_{1}(z),\ldots,f_{m}(z)$ are also related by a $q$-Mahler system with no additional singularity.

Let us first recall some notation. Let $A=(a_{i,j})$ and $B$ be matrices with entries in a given commutative ring, with dimension, respectively, $(m,n)$ and $(p,q)$. The Kronecker product of $A$ and $B$ is the matrix $A\otimes B$, of size $(mp,nq)$ with block decomposition

$$A\otimes B:=\left(\begin{array}[]{ccc}a_{1,1}B&\cdots&a_{1,n}B\\
\vdots&\ddots&\vdots\\
a_{m,1}B&\cdots&a_{m,n}B\end{array}\right)\,.$$

If $d\geq 1$ is an integer, we also let

$$A^{\otimes d}:=\underbrace{A\otimes\cdots\otimes A}_{d\text{ times }}\,,$$

denote the $d$th Kronecker power of the matrix $A$.

*Proof of Theorem 1.2.* Let $d$ denote the total degree of $P$ and ${\boldsymbol{\lambda}}_{1},\ldots,{\boldsymbol{\lambda}}_{t}$ be an enumeration of the set $\{{\boldsymbol{\lambda}}\in(\mathbb{Z}_{\geq 0})^{m}\,:\,|{\boldsymbol{\lambda}}|=d\}$. Then, we have

$$P=:\sum_{j=1}^{t}p_{j}\boldsymbol{X}^{{\boldsymbol{\lambda}}_{j}}\,,$$

where $p_{j}\in\overline{\mathbb{Q}}$ and $\boldsymbol{X}:=(X_{1},\ldots,X_{m})$. Set ${\boldsymbol{f}}(z):=(f_{1}(z),\ldots,f_{m}(z))^{\top}$. The coordinates of the vector ${\boldsymbol{f}}(z)^{\otimes d}$ are precisely the monomials of degree $d$ in $f_{1}(z),\ldots,f_{m}(z)$, with some of them appearing several times (for example, the product $f_{1}(z)f_{2}(z)$ appears twice in ${\boldsymbol{f}}(z)^{\otimes 2}$). Using [12, Lemma 4.2.10] or (i) of Lemma A.2 in Section A.3 and a straightforward induction on $d$, we obtain that

$${\boldsymbol{f}}(z)^{\otimes d}=A(z)^{\otimes d}{\boldsymbol{f}}(z^{q})^{\otimes d}\,. \tag{3.1}$$

Since $\alpha$ is a regular point with respect to the system (1.1) the matrix $A(z)$ is well-defined and invertible at $\alpha^{q^{k}}$ for all integers $k\geq 0$. The entries of the matrix $A(z)^{\otimes d}$ being products of the entries of $A(z)$, the matrix $A(z)^{\otimes d}$ is well-defined at $\alpha^{q^{k}}$ for all integers $k\geq 0$. Furthermore, since $\det A(\alpha^{q^{k}})\neq 0$ we have $\det A(\alpha^{q^{k}})^{\otimes d}\neq 0$ (see [12, Corollary 4.2.11] or (ii) of Lemma A.2 in Section A.3), for all integers $k\geq 0$. Hence $\alpha$ is a regular point with respect to the system (3.1).

For each $j$, $1\leq j\leq t$, let $\mathcal{I}_{j}\subset\{1,\ldots,m^{d}\}$ denote the set of integers $i$ for which the $i$th entry of $\boldsymbol{X}^{\otimes d}$ is $\boldsymbol{X}^{{\boldsymbol{\lambda}}_{j}}$. For each $j$, we pick an integer $i_{j}$ in $\mathcal{I}_{j}$. Let $Y_{1},\ldots,Y_{m^{d}}$ be a family of indeterminates and let us consider the linear form $L$ defined by

$$L(Y_{1},\ldots,Y_{m^{d}}):=\sum_{j=1}^{t}p_{j}Y_{i_{j}}\,.$$

We also let $g_{1},\ldots,g_{m^{d}}$ denote the coordinates of ${\boldsymbol{f}}(z)^{\otimes d}$. By construction $g_{i}(z)={\boldsymbol{f}}(z)^{{\boldsymbol{\lambda}}_{j}}$ when $i\in\mathcal{I}_{j}$. Thus,

$$L(g_{1}(\alpha),\ldots,g_{m^{d}}(\alpha))=\sum_{j=1}^{t}p_{j}g_{i_{j}}(\alpha)=P(f_{1}(\alpha),\ldots,f_{m}(\alpha))=0\,.$$

By Theorem 2.1, there exists $\overline{L}\in\overline{\mathbb{Q}}[z,Y_{1},\ldots,Y_{m^{d}}]$ linear in $Y_{1},\ldots,Y_{m^{d}}$, such that

$$\overline{L}(z,g_{1}(z),\ldots,g_{m^{d}}(z))=0\quad\text{ and }\quad\overline{L}(\alpha,Y_{1},\ldots,Y_{m^{d}})=L(Y_{1},\ldots,Y_{m^{d}})\,.$$

Write $\overline{L}=:\sum_{i=1}^{m^{d}}l_{i}(z)Y_{i}$, where $l_{0}(z),\ldots,l_{m^{d}}(z)\in\overline{\mathbb{Q}}[z]$. We deduce that

$$l_{i}(\alpha)=\left\{\begin{array}[]{cl}p_{j}&\text{ if }i=i_{j}\text{\lx@nobreakspace for some }j,\,1\leq j\leq t\,,\\
0&\text{ otherwise}\,.\end{array}\right.$$

Now, set

$$\overline{P}(z,X_{1},\ldots,X_{m}):=\sum_{j=1}^{t}\left(\sum_{i\in\mathcal{I}_{j}}l_{i}(z)\right)\boldsymbol{X}^{{\boldsymbol{\lambda}}_{j}}\,.$$

On the one hand, we have

$$\begin{aligned}\overline{P}(z,f_{1}(z),\ldots,f_{m}(z))&=&\sum_{j=1}^{t}\left(\sum_{i\in\mathcal{I}_{j}}l_{i}(z)\right){\boldsymbol{f}}(z)^{{\boldsymbol{\lambda}}_{j}}\\ &=&\sum_{i=1}^{m^{d}}l_{i}(z)g_{i}(z)\\ &=&\overline{L}(z,g_{1}(z),\ldots,g_{m^{d}}(z))=0\,,\end{aligned}$$

while, on the other hand, we have

$$\overline{P}(\alpha,\boldsymbol{X})=\sum_{j=1}^{t}\left(\sum_{i\in\mathcal{I}_{j}}l_{i}(\alpha)\right)\boldsymbol{X}^{{\boldsymbol{\lambda}}_{j}}=\sum_{j=1}^{t}p_{j}\boldsymbol{X}^{{\boldsymbol{\lambda}}_{j}}=P(\boldsymbol{X})\,.$$

This ends the proof. ∎

## 4. Deducing Nishioka’s theorem from the lifting theorem

In this section, we show how to deduce Nishioka’s theorem from the lifting theorem.

*Proof of Theorem 1.1.* We first note that the inequality

$${\rm tr.deg}_{\overline{\mathbb{Q}}}(f_{1}(\alpha),\ldots,f_{m}(\alpha))\leq{\rm tr.deg}_{\overline{\mathbb{Q}}(z)}(f_{1}(z),\ldots,f_{m}(z))$$

always holds. Hence we only have to prove that

$$t_{\alpha}:={\rm tr.deg}_{\overline{\mathbb{Q}}}(f_{1}(\alpha),\ldots,f_{m}(\alpha))\geq{\rm tr.deg}_{\overline{\mathbb{Q}}(z)}(f_{1}(z),\ldots,f_{m}(z))=:t_{z}\,. \tag{4.1}$$

Let $d\geq 0$ be an integer. We let $\varphi_{\alpha}(d)$ denote the dimension of the $\overline{\mathbb{Q}}$-vector space spanned by the monomials of degree at most $d$ in $f_{1}(\alpha),\ldots,f_{m}(\alpha)$. We also let $\varphi_{z}(d)$ denote the dimension of the $\overline{\mathbb{Q}}(z)$-vector space spanned by the monomials of degree at most $d$ in $f_{1}(z),\ldots,f_{m}(z)$. Note that the functions $1,f_{1}(z),\ldots,f_{m}(z)$ are related by the $q$-Mahler system of size $m+1$:

$$\left(\begin{array}[]{c}1\\
f_{1}(z)\\
\vdots\\
f_{m}(z)\end{array}\right)=\left(\begin{array}[]{c|ccc}1&&&\\
\hline\cr&&&\\
&&A(z)&\\
&&&\end{array}\right)\left(\begin{array}[]{c}1\\
f_{1}(z^{q})\\
\vdots\\
f_{m}(z^{q})\end{array}\right)\,. \tag{4.2}$$

Furthermore, the point $\alpha$ remains regular with respect to this new system. Applying Theorem 1.2 to (4.2), we obtain that

$$\varphi_{\alpha}(d)\geq\varphi_{z}(d),\,\quad\forall d\geq 0\,. \tag{4.3}$$

By a result of Hilbert, $\varphi_{\alpha}(d)$ and $\varphi_{z}(d)$ are polynomials in $d$ of degree respectively equal to $t_{\alpha}$ and $t_{z}$ when $d\gg 1$ (see, for instance, the discussion around the Hilbert-Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers $\beta$ and $\gamma$ such that

$$\varphi_{\alpha}(d)\leq\beta d^{t_{\alpha}}\ \text{ and }\ \varphi_{z}(d)\geq\gamma d^{t_{z}}\,,\quad\quad\forall d\gg 1\,.$$

Using (4.3), we deduce (4.1) as wanted. ∎

**Remark 4.1.** In the proof of Theorem 1.1, we do not need the full strength of Hilbert’s result. Suitable estimates for $\varphi_{\alpha}(d)$ and $\varphi_{z}(d)$ can be easily achieved by elementary means (see Section A.4).

**Remark 4.2.** At the end of our proof of Theorem 1.2, we used the fact that the field extension $\overline{\mathbb{Q}}(z,f_{1}(z),\ldots,f_{m}(z))$ is a regular extension of $\overline{\mathbb{Q}}(z)$. We stress that this argument is not needed to deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every $\overline{\mathbb{Q}}$-linear relation between $f_{1}(\alpha),\ldots,f_{m}(\alpha)$ can be lifted into a linear relation over the algebraic closure $\mathbb{A}$ of $\overline{\mathbb{Q}}(z)$ between $f_{1}(z),\ldots,f_{m}(z)$. Then we could reproduce the previous argument, just replacing $\overline{\mathbb{Q}}(z)$ by $\mathbb{A}$. We would derive the main result since

$${\rm tr.deg}_{\overline{\mathbb{Q}}(z)}(f_{1}(z),\ldots,f_{m}(z))={\rm tr.deg}_{\mathbb{A}}(f_{1}(z),\ldots,f_{m}(z))\,,$$

$\mathbb{A}$ being by definition algebraic over $\overline{\mathbb{Q}}(z)$.

## Appendix A Addendum to the proofs of Theorems 1.1 and 1.2

In Sections A.1 and A.2, we provide more details about some auxiliary results used in the proof of Theorem 2.1. We also give in Sections A.3 and A.4 the proof of two elementary auxiliary results that can be used to make the proof of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

### A.1. Computation of the dimension of $\mathcal{I}^{\perp}(\delta_{1},\delta_{2})$

We provide here a more detailed argument for the proof of Lemma 2.2.

*Proof of Lemma 2.2.* Set $h:=(\delta_{1}+1)^{m^{2}}$ and let ${\boldsymbol{\nu}}_{1},\ldots,{\boldsymbol{\nu}}_{h}$ denote an enumeration of the set of all matrices in ${\mathcal{M}}_{m}(\mathbb{Z}_{\geq 0})$ whose entries are at most $\delta_{1}$. Any polynomial $P\in\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]_{\delta_{1}}$ has a unique decomposition of the form

$$P(\boldsymbol{Y},z)=:\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\,,$$

where $p_{j}(z)\in\overline{\mathbb{Q}}(z)$, $1\leq j\leq h$. Since, by definition, $\mathcal{I}(\delta_{1})$ does not contain any non-zero elements of $\overline{\mathbb{Q}}$, it is a strict $\overline{\mathbb{Q}}(z)$-subspace of $\overline{\mathbb{Q}}(z)[\boldsymbol{Y}]_{\delta_{1}}$. Thus, there exist an integer $d\geq 1$ and $d$ vectors of polynomials $(b_{i,1}(z),\ldots,b_{i,h})\in\overline{\mathbb{Q}}[z]^{h}$, $1\leq i\leq d$, which are linearly independent over $\overline{\mathbb{Q}}(z)$ and such that for all $p_{1}(z),\ldots,p_{h}(z)\in\overline{\mathbb{Q}}(z)$:

$$\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\in\mathcal{I}(\delta_{1})\Leftrightarrow\sum_{j=1}^{h}b_{i,j}(z)p_{j}(z)=0\;\;\;\;\forall i,\;1\leq i\leq d\,. \tag{A.1}$$

Since none of the vectors $(b_{i,1}(z),\ldots,b_{i,h}(z))$ is zero, we can choose the polynomials $b_{i,j}(z)$ so that for every $i$, $1\leq i\leq d$, there exists $j_{i}$, $1\leq j_{i}\leq h$, such that

$$b_{i,j_{i}}(0)\not=0\,. \tag{A.2}$$

Since these polynomials only depend on $\delta_{1}$ (and $\mathcal{I}$), there exists a non-negative integer $\delta^{\prime}_{1}$, which only depends on $\delta_{1}$ (and $\mathcal{I})$, such that they can be written as

$$b_{i,j}(z)=:\sum_{\kappa=0}^{\delta_{1}^{\prime}}b_{i,j,\kappa}z^{\kappa}\,,$$

where the numbers $b_{i,j,\kappa}$ belong to $\overline{\mathbb{Q}}$. For every integer $\kappa$ such that $\kappa>\delta^{\prime}_{1}$ or $\kappa<0$, we also set $b_{i,j,\kappa}:=0$. Now, let us consider a polynomial $P(\boldsymbol{Y},z)=\sum_{j=1}^{h}p_{j}(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\in\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}}$ and set

$$p_{j}(z)=:\sum_{\lambda=0}^{\delta_{2}}p_{j,\lambda}z^{\lambda}\,,$$

where the numbers $p_{j,\lambda}$ belong to $\overline{\mathbb{Q}}$. We also set $p_{j,\lambda}:=0$ if $\lambda>\delta_{2}$ or $\lambda<0$. By (A.1), $P$ belongs to $\mathcal{I}(\delta_{1},\delta_{2})$ if and only if

$$\sum_{j=1}^{h}\sum_{\kappa=0}^{\delta_{1}^{\prime}}b_{i,j,\kappa}p_{j,\gamma-\kappa}=0\,,\quad\quad\forall(\gamma,i)\,,\,0\leq\gamma\leq\delta_{2}+\delta^{\prime}_{1}\,,\,1\leq i\leq d\,. \tag{A.3}$$

For each $\delta_{2}\geq\delta^{\prime}_{1}$, we let $V(\delta_{1},\delta_{2})$ denote the $\overline{\mathbb{Q}}$-vector subspace of the dual of $\overline{\mathbb{Q}}[\boldsymbol{Y},z]$ spanned by the linear forms

$$L_{\gamma,i}:\sum_{j=1}^{h}\sum_{\lambda}p_{j,\lambda}z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}}\mapsto\sum_{j=1}^{h}\sum_{\kappa=0}^{\delta^{\prime}_{1}}b_{i,j,\kappa}p_{j,\gamma-\kappa}\,,\;\;\quad\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\,,1\leq i\leq d\,. \tag{A.4}$$

Since in (A.3) and (A.4) the parameter $\gamma$ runs over the same interval up to a finite set that does not depend on $\delta_{2}$, it follows that

$$\dim\mathcal{I}^{\perp}(\delta_{1},\delta_{2})=\dim V(\delta_{1},\delta_{2})+\mathcal{O}(1)\,, \tag{A.5}$$

as $\delta_{2}$ tends to infinity. For every $\delta_{2}\geq\delta_{1}^{\prime}$, we set

$$c(\delta_{1},\delta_{2}):=\dim V(\delta_{1},\delta_{2}+1)-\dim V(\delta_{1},\delta_{2})\,.$$

#### Frist claim.

We have $c(\delta_{1},\delta_{2})\geq 1$ for all $\delta_{2}\geq\delta_{1}$.

*Proof of the first claim.* Let us observe that, for every $(\gamma,\lambda,i,j)$, we have

$$L_{\gamma,i}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})=b_{i,j,\gamma-\lambda}\,. \tag{A.6}$$

Hence $L_{\gamma,i}(z^{\delta_{2}+1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})=0$ for all $\gamma\leq\delta_{2}$ and all $(i,j)$, while for every $i$, $1\leq i\leq d$, we infer from (A.6) and (A.2) that $L_{\delta_{2}+1,i}(z^{\delta_{2}+1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j_{i}}})=b_{i,j_{i},0}=b_{i,j_{i}}(0)\not=0$. We deduce that $L_{\delta_{2}+1,i}$ does not belong to $V(\delta_{1},\delta_{2})$ and hence $c(\delta_{1},\delta_{2})\geq 1$. ∎

#### Second claim.

The sequence $(c(\delta_{1},\delta_{2}))_{\delta_{2}\geq\delta^{\prime}_{1}}$ is non-increasing.

*Proof of the second claim.* Note that, by definition, $c(\delta_{1},\delta_{2})$ is equal to the number of linear forms in $\{L_{\delta_{2}+1,i}:1\leq i\leq d\}$ which are linearly independent over $V(\delta_{1},\delta_{2})$. Let us assume that some of these linear forms, say $L_{\delta_{2}+1,i_{1}},\ldots,L_{\delta_{2}+1,i_{t}}$ are linearly dependent over $V(\delta_{1},\delta_{2})$, that is

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+1,i_{k}}\in V(\delta_{1},\delta_{2})\,,$$

where $\theta_{1},\ldots,\theta_{t}$ are algebraic numbers, not all zero. Then we are going to show that we also have

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+2,i_{k}}\in V(\delta_{1},\delta_{2}+1)\,. \tag{A.7}$$

The second claim follows directly from (A.7).

By assumption, we can write

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+1,i_{k}}=\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma,i}\,,$$

where the $\eta_{\gamma,i}$ are algebraic numbers. In order to prove (A.7), we show more precisely that

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+2,i_{k}}=\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma+1,i}$$

or, equivalently, that

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+2,i_{k}}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})=\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma+1,i}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})\,,$$

for all $(\lambda,j)$, $\lambda\geq 0$, $1\leq j\leq h$. If $\lambda>0$, we have

$$\begin{aligned}\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+2,i_{k}}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})&=&\sum_{k=1}^{t}\theta_{k}b_{i_{k},j,\delta_{2}+2-\lambda}\\ &=&\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+1,i_{k}}(z^{\lambda-1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})\\ &=&\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma,i}(z^{\lambda-1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})\\ &=&\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}b_{i,j,\gamma+1-\lambda}\\ &=&\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma+1,i}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})\,.\end{aligned}$$

If $\lambda=0$, we have

$$\sum_{k=1}^{t}\theta_{k}L_{\delta_{2}+2,i_{k}}(\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})=\sum_{k=1}^{t}\theta_{k}b_{i_{k},j,\delta_{2}+2}=0$$

and

$$\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}L_{\gamma+1,i}(\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j}})=\sum_{\begin{subarray}{c}\delta^{\prime}_{1}\leq\gamma\leq\delta_{2}\\
1\leq i\leq d\end{subarray}}\eta_{\gamma,i}b_{i,j,\gamma+1}=0\,.$$

This ends the proof of the second claim. ∎

#### End of the proof of Lemma 2.2

It follows from the two claims that the sequence $(c(\delta_{1},\delta_{2}))_{\delta_{2}\geq\delta^{\prime}_{1}}$ is eventually constant. Let $c(\delta_{1})\geq 1$ denote its limit. Then $c(\delta_{1})$ is an integer which does not depend on $\delta_{2}$ and we have

$$\dim V(\delta_{1},\delta_{2})\sim c(\delta_{1})\delta_{2}\,,\mbox{ as $\delta_{2}$ tends to infinity. }$$

By (A.5), we deduce that

$$\dim\mathcal{I}^{\perp}(\delta_{1},\delta_{2})\sim c(\delta_{1})\delta_{2}\,,\mbox{ as $\delta_{2}$ tends to infinity,}$$

as wanted. ∎

### A.2. Height computations

In Section 2.3, we obtained an upper bound for the logarithmic Weil height of the algebraic numbers $P_{v_{0}}(A_{k}(\alpha),\alpha^{q^{k}})$ during Step (LB). To that end, we claimed that the height of the coordinates of $A_{k}(\alpha)$ belong to $\mathcal{O}(q^{k})$ as $k$ tends to infinity. We provide here a proof of this claim.

We first recall the definition of the (absolute) logarithmic Weil height of an algebraic number. Let $\bf k$ be a number field. The absolute logarithmic height of a projective point $(\alpha_{0}:\cdots:\alpha_{n})\in\mathbb{P}_{n}(\bf k)$ is defined by

$$h(\alpha_{0}:\cdots:\alpha_{n}):=\frac{1}{[\bf k:\mathbb{Q}]}\sum_{\nu\in M_{\bf k}}d_{\nu}\log\max\{|\alpha_{0}|_{\nu},\ldots,|\alpha_{n}|_{\nu}\}\,,$$

where $\nu$ runs over a complete set $M_{\bf k}$ of non-equivalent places of $\bf k$, $d_{\nu}=[{\bf k}_{\nu}:\mathbb{Q}_{p}]$[^1], and where the absolute values $|\cdot|_{\nu}$ are normalized so that the product formula holds:

$$\prod_{\nu\in M_{\bf k}}|x|_{\nu}^{d_{\nu}}=1\,,\quad\quad\forall x\not=0\in{\bf k}\,.$$

We also set $h(\alpha):=h(1:\alpha)$ for all $\alpha\in\bf k$, so that $h(0)=0$. We recall that the height of an algebraic number $\alpha$ does not depend on the choice of the number field ${\bf k}$ containing it. Let $\mathcal{S}$ be a finite set of places of ${\bf k}$ containing the Archimedean ones – that is the places such that $\nu_{|\mathbb{Q}}=\infty$. An element $\alpha\in{\bf k}$ such that $|\alpha|_{\nu}\leq 1$ for every $\nu\in M_{\bf k}\setminus\mathcal{S}$ is called an $\mathcal{S}$-integer. We recall that $\mathcal{S}$-integers form a ring and that for every $\mathcal{S}$-integer $\alpha$ one has

$$h(\alpha)=\frac{1}{[\bf k:\mathbb{Q}]}\sum_{\nu\in\mathcal{S}}d_{\nu}\log\max\{1,|\alpha|_{\nu}\}\,. \tag{A.8}$$

For every $k\geq 0$, we set $A_{k}(z)=:(a_{i,j}^{(k)}(z))_{1\leq i,j\leq m}$, so that $A(z)=(a_{i,j}^{(1)}(z))_{1\leq i,j\leq m}$.

**Lemma A.1.** Let $\bf k$ denote the number field generated over $\mathbb{Q}$ by $\alpha$ and the coefficients of the rational functions that form the coordinates of $A(z)$. Then there exists a positive real number $\gamma$ such that for every integers $k$, $i$, and $j$, $k\geq 0$, $1\leq i,j\leq m$, $a_{i,j}^{(k)}(\alpha)$ belongs to $\bf k$ and $h(a_{i,j}^{(k)}(\alpha))\leq\gamma q^{k}$.

*Proof.* A straightforward induction using the relation

$$A_{k+1}(z)=A_{k}(z)A(z^{q^{k}}) \tag{A.9}$$

shows that all the coefficients $a_{i,j}^{(k)}(\alpha)$ belong to $\bf k$.

We first assume that $A(z)$ has coefficients in $\overline{\mathbb{Q}}[z]$. There exists a finite set of places $\mathcal{S}$ of $\bf k$ (containing the Archimedean ones) such that all the coefficients of all the coordinates of $A(z)$ and $\alpha$ are $\mathcal{S}$-integers. Then, it follows from (A.9) that all the numbers $a_{i,j}^{(k)}(\alpha)$ are also $\mathcal{S}$-integers (since the latter form a ring). Let $\nu$ be an element of $\mathcal{S}$. There exists a positive real number $\gamma_{1}(\nu)\geq 1$ that does not depend on $k$ such that

$$|a_{i,j}^{(1)}(\alpha^{q^{k}})|_{\nu}\leq e^{\gamma_{1}(\nu)q^{k}}\,,\quad\quad\forall k\geq 0\,,1\leq i,j\leq m\,.$$

Set $\gamma_{1}:=\max\{\gamma_{1}(\nu):\nu\in\mathcal{S}\}$.

Let us prove by induction on $k$ that for all $\nu\in\mathcal{S}$:

$$|a_{i,j}^{(k)}(\alpha)|_{\nu}\leq e^{\gamma_{2}q^{k}}\,,\quad\quad\forall k\geq 0,1\leq i,j\leq m\,, \tag{A.10}$$

where $\gamma_{2}:=\gamma_{1}+\log m$. The result is trivial for $k=0$, since $A_{0}(z)={\rm I}_{m}$. Let us assume that the result holds for some $k\geq 0$. We infer from (A.9) that

$$a_{i,j}^{(k+1)}(\alpha)=\sum_{\ell=1}^{m}a_{i,\ell}^{(k)}(\alpha)a_{\ell,j}^{(1)}(\alpha^{q^{k}})\,.$$

It follows that

$$\begin{aligned}|a_{i,j}^{(k+1)}(\alpha)|_{\nu}&\leq&\sum_{\ell=1}^{m}|a_{i,\ell}^{(k)}(\alpha)|_{\nu}\,|a_{\ell,j}^{(1)}(\alpha^{q^{k}})|_{\nu}\\ &\leq&me^{(\gamma_{1}+\gamma_{2})q^{k}}\\ &\leq&e^{\gamma_{2}q^{k+1}}\,.\end{aligned}$$

This proves (A.10). We deduce from (A.8) that

$$\begin{aligned}h(a_{i,j}^{(k)}(\alpha))&=&\frac{1}{[\bf k:\mathbb{Q}]}\sum_{\nu\in\mathcal{S}}d_{\nu}\log\max\{1,|a_{i,j}^{(k)}(\alpha)|_{\nu}\}\\ &\leq&\gamma_{3}q^{k}\,,\end{aligned}$$

where $\gamma_{3}:=\frac{\gamma_{2}}{[\bf k:\mathbb{Q}]}\sum_{\nu\in\mathcal{S}}d_{\nu}$. Taking $\gamma:=\gamma_{3}$, this proves the lemma when $A(z)$ has polynomial coefficients.

We prove now the general case where the coordinates of $A(z)$ are rational functions. Let $b(z)\in\overline{\mathbb{Q}}[z]$ denote the least common multiple of the denominators of the coordinates of $A(z)$. Hence the matrix $b(z)A(z)$ has coefficients in $\overline{\mathbb{Q}}[z]$. For every $k\geq 0$, we set

$$b_{k}(z):=b(z)b(z^{q})\cdots b(z^{q^{k-1}})\,, \tag{A.11}$$

so that $b_{0}(z)=1$, $b_{1}(z)=b(z)$, and the matrix $b_{k}(z)A_{k}(z)$ has coefficients in $\overline{\mathbb{Q}}[z]$. It follows from the first part of the proof that the height of the coordinates of the matrix $b_{k}(\alpha)A_{k}(\alpha)$ is at most $\gamma_{4}q^{k}$, for some positive real number $\gamma_{4}$ which does not depend on $k$. Using (2.36) and (2.37), we obtain that $h(b(\alpha^{q^{k}}))=\mathcal{O}(q^{k})$ as $k$ tends to infinity. By (2.36), we deduce that there exists a real number $\gamma_{5}>0$ such that

$$h(b_{k}(\alpha))\leq\gamma_{5}q^{k},\quad\quad\forall k\geq 0\,.$$

Finally, (2.36) implies that

$$h(a_{i,j}^{(k)}(\alpha))\leq(\gamma_{4}+\gamma_{5})q^{k}$$

and the lemma holds with $\gamma:=\gamma_{4}+\gamma_{5}$. ∎

### A.3. Kronecker product

For the sake of completeness, we provide a proof of the basic properties that we used about Kronecker product in Section 3.

**Lemma A.2.** The following properties hold.

1.  If $A$,$B$, $C$, and $D$ are matrices such that the products $AB$ and $CD$ are well-defined, then $(AB)\otimes(CD)=(A\otimes C)(B\otimes D)$.

2.  If $A$ and $B$ are two square matrices respectively of size $m$ and $n$, then

    $$\det(A\otimes B)=(\det A)^{n}(\det B)^{m}\,.$$

    In particular, if $A$ is a square matrix of size $m$ and $d\geq 1$ is an integer, then

    $$\det A^{\otimes d}=(\det A)^{md}\,.$$

*Proof.* Let us first prove (i). Set $A:=(a_{i,j})_{i,j}$ and $B:=(b_{j,k})_{j,k}$. Then we have the block matrix decompositions

$$A\otimes C=(a_{i,j}C)_{i,j},\ \text{ and }\ B\otimes D=(b_{j,k}D)_{j,k}\,.$$

According to this block decomposition, the $(i,k)$th block of $(A\otimes C)(B\otimes D)$ is

$$\sum_{j}a_{i,j}b_{j,k}CD\,.$$

In the mean time, $AB=(\sum_{j}a_{i,j}b_{j,k})_{i,k}$ and thus, the $(i,k)$th block of $(AB)\otimes(CD)$ is precisely $\sum_{j}a_{i,j}b_{j,k}CD$.

Now, let us prove (ii). Consider the matrix $A\otimes{\rm I}_{n}$. After a suitable permutation of the rows and the columns, one obtains the matrix ${\rm I}_{n}\otimes A$, which is a block diagonal matrix. Hence

$$\det(A\otimes{\rm I}_{n})=\det({\rm I}_{n}\otimes A)=(\det A)^{n}\,.$$

Similarly, $\det({\rm I}_{m}\otimes B)=(\det B)^{m}$. We infer from (i) that

$$A\otimes B=(A{\rm I}_{m})\otimes({\rm I}_{n}B)=(A\otimes{\rm I}_{n})({\rm I}_{m}\otimes B)\,.$$

Hence

$$\det(A\otimes B)=\det({\rm I}_{n}\otimes A)\det({\rm I}_{m}\otimes B)=(\det A)^{n}(\det B)^{m}$$

as wanted. The last property follows now by induction on $d$. ∎

### A.4. Hilbert’s theorem about transcendence degree

In Section 3, we use a result of Hilbert to deduce Theorem 1.1 from Theorem 1.2. Let $\mathbb{K}$ be a field, $\mathbb{L}$ be a field extension of $\mathbb{K}$, $\xi_{1},\ldots,\xi_{m}\in\mathbb{L}$, and $\varphi(d)$ denote the dimension of the $\mathbb{K}$-vector space formed by the polynomials in $\xi_{1},\ldots,\xi_{m}$ of total degree at most $d$. Hilbert’s theorem states that $\varphi(d)$ is a polynomial with degree $t:={\rm tr.deg}_{\mathbb{K}}(\xi_{1},\ldots,\xi_{m})$ for all $d$ large enough. As mentionned in Remark 4.1, we do not need the full strength of Hilbert’s theorem. The following elementary lemma is indeed sufficient to deduce Theorem 1.1.

**Lemma A.3.** We continue with the notation above. There exist two positive real numbers $\gamma_{1}$ and $\gamma_{2}$ that does not depend on $d$ and such that

$$\gamma_{1}d^{t}\leq\varphi(d)\leq\gamma_{2}d^{t},\quad\forall d\geq 1\,.$$

*Proof.* Suppose first that $t=0$. Then, $\mathbb{K}(\xi_{1},\ldots,\xi_{m})$ is a finitely generated extension of $\mathbb{K}$ which is algebraic over $\mathbb{K}$. It follows that it has finite degree, say $\delta$, over $\mathbb{K}$. Then, for any $d$,

$$1\leq\varphi(d)\leq\delta\,.$$

Taking $\gamma_{1}=1$ and $\gamma_{2}=\delta$, this proves the lemma when $t=0$. Suppose now that $t\geq 1$. Without any loss of generality, we can assume that $\xi_{1},\ldots,\xi_{t}$ are algebraically independent over $\mathbb{K}$.

We first prove the lower bound. By assumption, all the monomials in $\xi_{1},\ldots,\xi_{t}$ are linearly independent over $\mathbb{K}$. Since there are $\binom{d+t}{t}$ distinct monomials in $\xi_{1},\ldots,\xi_{t}$ of degree at most $d$, we obtain that

$$\varphi(d)\geq\binom{d+t}{t}\geq\frac{d^{t}}{t!}\,\cdot$$

Taking $\gamma_{1}=(t!)^{-1}$, we obtain the expected lower bound.

Now, let us prove the upper bound by induction on $m\geq t$, the integer $t$ being fixed. Suppose that $m=t$, then

$$\varphi(d)=\binom{d+t}{t}\leq(t+1)d^{t}\,.$$

We assume now that $m>t$ and that the upper bound holds when considering $m-1$ elements in $\mathbb{L}$. By assumption, $\xi_{m}$ is algebraic over $\mathbb{K}(\xi_{1},\ldots,\xi_{m-1})$. We first prove the case where $\xi_{m}$ is integer over $\mathbb{K}[\xi_{1},\ldots,\xi_{m-1}]$. In that case, there exist an integer $\delta\geq 1$ and polynomials $P_{0},\ldots,P_{\delta-1}\in\mathbb{K}[X_{1},\ldots,X_{m-1}]$ such that

$$\xi_{m}^{\delta}=\sum_{i=0}^{\delta-1}P_{i}(\xi_{1},\ldots,\xi_{m-1})\xi_{m}^{i}\,.$$

Let $d_{0}$ denote the maximum of the degree of $P_{0},\ldots,P_{\delta-1}$. Let $d\geq\delta$, then any polynomial of degree at most $d$ in $\xi_{1},\ldots,\xi_{m}$ can be decomposed as

$$Q_{0}(\xi_{1},\ldots,\xi_{m-1})+Q_{1}(\xi_{1},\ldots,\xi_{m-1})\xi_{m}+\cdots+Q_{\delta-1}(\xi_{1},\ldots,\xi_{m-1})\xi_{m}^{\delta-1}\,,$$

where $Q_{1},\ldots,Q_{\delta-1}$ are polynomials of degree at most $(1+d_{0})d$. By induction, there exists a positive number $\gamma$ such that there are at most

$$\gamma((1+d_{0})d)^{t}$$

linearly independent polynomials in $\xi_{1},\ldots,\xi_{m-1}$ whose degree is at most $(1+d_{0})d$. Setting $\gamma_{2}:=\delta\gamma(1+d_{0})^{t}$, we obtain the expected upper bound when $\xi_{m}$ is integer over $\mathbb{K}[\xi_{1},\ldots,\xi_{m-1}]$.

In the general case, there exists a polynomial $p\in\mathbb{K}[X_{1},\ldots,X_{m-1}]$ such that $p(\xi_{1},\ldots,\xi_{m-1})\xi_{m}$ is integer over $\mathbb{K}[\xi_{1},\ldots,\xi_{m-1}]$. Let $d_{1}$ denote the degree of $p$. Then the multiplication by $p(\xi_{1},\ldots,\xi_{m-1})^{d}$ induces an injection between the vector space of polynomials of degree at most $d$ in $\xi_{1},\ldots,\xi_{m}$ and the vector space of polynomials of degree at most $d(d_{1}+1)$ in $\xi_{1},\ldots,\xi_{m-1},p(\xi_{1},\ldots,\xi_{m-1})\xi_{m}$. The dimension of the latter is at most

$$\gamma(d_{1}+1)^{t}d^{t}$$

for some $\gamma>0$, since $p(\xi_{1},\ldots,\xi_{m-1})\xi_{m}$ is integer over $\mathbb{K}[\xi_{1},\ldots,\xi_{m-1}]$. Setting $\gamma_{2}:=\gamma(d_{1}+1)^{t}$, we obtain the expected upper bound. ∎

## References

- [1]  B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques, Proc. London Math. Soc. 115 (2017), 55–90.
- [2]  B. Adamczewski et C. Faverjon, Méthode de Mahler, transcendance et relations linéaires: aspects effectifs, J. Théor. Nombres Bordeaux 30 (2018), 557–573.
- [3]  B. Adamczewski and C. Faverjon, Mahler’s method in several variables and finite automata, preprint 2020, arXiv:2012.08283 \[math.NT\], 52 pp.
- [4]  B. Adamczewski et C. Faverjon, A new proof of Nishioka’s theorem in Mahler’s method, preprint 2022, arXiv: \[math.NT\], 27 pp.
- [5]  Y. André, Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité, Annals of Math. 151 (2000), 705–740.
- [6]  Y. André, Séries Gevrey de type arithmétique II. Transcendance sans transcendance, Annals of Math. 151 (2000), 741–756.
- [7]  Y. André, Solution algebras of differential equations and quasi-homogeneous varieties$:$ a new differential Galois correspondence, Ann. Sci. Éc. Norm. Supér. 47 (2014), 449–467.
- [8]  F. Beukers, A refined version of the Siegel–Shidlovskii theorem, Annals of Math. 163 (2006), 369–379.
- [9]  P. Dumas, Récurrences mahlériennes, suites automatiques, études asymptotiques, Thèse de doctorat, Université de Bordeaux I, Talence, 1993.
- [10]  N. I. Fel’dman and Yu. V. Nesterenko, Transcendental numbers. Number theory IV, *Encyclopaedia Math. Sci.* 44, Springer, Berlin, 1998.
- [11]  G. Fernandes, *Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka*, Ann. Inst. Fourier (Grenoble) 68 (2018), 2553–2580.
- [12]  R. A. Horn and C. R. Johnson, Topics in matrix analysis, Cambridge University Press, Cambridge, 1994.
- [13]  K. K. Kubota, On the algebraic independence of holomorphic solutions of certain functional equations and their values, Math. Ann. 227 (1977), 9–50.
- [14]  S. Lang, Algebra, revised third edition, *Graduate Texts in Mathematics* 211, Springer-Verlag, New York, 2002.
- [15]  J. H. Loxton and A. J. van der Poorten, Arithmetic properties of the solutions of a class of functional equations, J. reine angew. Math. 330 (1982), 159–172.
- [16]  K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendente Funktionen, Math. Z. 32 (1930), 545–585.
- [17]  L. Naguy and T. Szamuely, *A general theory of André’s solution algebras*, Ann. Inst. Fourier (Grenoble) 70 (2020), 2003–2129.
- [18] Yu. V. Nesterenko, *Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers* (Russian), Izv. Akad. Nauk SSSR Ser. Mat. 41 (1977), 253–284, 477.
- [19] Ku. Nishioka, New approach in Mahler’s method, J. reine angew. Math. 407 (1990), 202–219.
- [20] Ku. Nishioka, *Algebraic independence by Mahler’s method and S-unit equations*, Compos. Math. 92 (1994), 87–110.
- [21] Ku. Nishioka, *Algebraic independence of Mahler functions and their values*, Tohoku Math. J. 48 (1996), 51–70.
- [22]  P. Philippon, Groupes de Galois et nombres automatiques, J. Lond. Math. Soc. 92 (2015), 596–614.
- [23]  P. Philippon, *Critères pour l’indépendance algébrique*, Publ. Math. Inst. Hautes Études Sci. 64 (1986), 5–52.
- [24]  B. Randé, Équations fonctionnelles de Mahler et applications aux suites $p$-régulières, Thèse de doctorat, Université de Bordeaux I, Talence, 1992.
- [25]  A. B. Shidlovskii, Transcendental numbers, *De Gruyter Studies in Mathematics* 12, Walter de Gruyter & Co., Berlin, 1989.
- [26]  M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential function in several variables, *Grundlehren der Mathematischen Wissenschaften* 326, Springer-Verlag, Berlin, 2000.
- [27]  O. Zariski and P. Samuel, Commutative algebra II, *Graduate Texts in Math.* 29 Springer-Verlag, New York-Heidelberg, 1975.

[^1]: Here we let ${\bf k}_{\nu}$ denote the completion of ${\bf k}$ with respect to $\nu$ and $\nu|_{\mathbb{Q}}=p$, with the convention that if $\nu|_{\mathbb{Q}}=\infty$ then $\mathbb{Q}_{p}=\mathbb{R}$ and ${\bf k}_{\nu}$ is either $\mathbb{R}$ if the place is real or $\mathbb{C}$ if the place is complex.
