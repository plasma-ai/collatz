# A new proof of Nishioka’s theorem in Mahler’s method

Boris Adamczewski; Colin Faverjon

## Abstract

In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (*e.g.*, a variant of the $p$-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently obtained by Philippon [22] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

## Introduction

Throughout this paper, we let $q\geq 2$ denote a fixed integer. An *$M_q$-function* is a power series $f(z)\in\overline{\mathbb Q}[[z]]$ satisfying a linear equation of the form $$p_0(z)f(z) + p_1(z)f(z^q)+\cdots +p_m(z)f(z^{q^m})=0\,,$$ where $p_0(z),\ldots,p_m(z)\in\overline{\mathbb Q}[z]$ are not all zero. In the study of $M_q$-functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form $$\begin{equation}
\label{eq:P2-MahlerSystem}
\left(\begin{array}{c}f_1(z) \\ \vdots \\ f_m(z)\end{array}\right)
=
A(z)
\left(\begin{array}{c}f_1(z^q) \\ \vdots \\ f_m(z^q)\end{array}\right)\,,
\end{equation}$$ where $A(z) \in {\rm GL}_m(\overline{\mathbb Q}(z))$ and $f_1(z),\ldots,f_m(z)\in\overline{\mathbb Q}[[z]]$. Then, each power series $f_i(z)$ is an $M_q$-function. We recall that an $M_q$-function is meromorphic in the open unit disc of $\mathbb C$ (see, for instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point $\alpha\in\mathbb C$ is said to be *regular* with respect to (eq:P2-MahlerSystem) if the matrix $A(\alpha^{q^k})$ is both well-defined and invertible for all integers $k\geq 0$.

In this framework, the main aim of Mahler’s method is to transfer results about the absence of algebraic (resp. linear) relations between the functions $f_1(z),\ldots,f_m(z)$ over $\overline{\mathbb Q}(z)$ to the absence of algebraic (resp. linear) relations over $\overline{\mathbb Q}$ between their values at non-zero algebraic points lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel-Shidlovskii theorem in the theory of Siegel $E$-functions (see [25]). Given a field $\mathbb K$, a field extension $\mathbb L$ of $\mathbb K$, and elements $a_1,\ldots,a_m$ in $\mathbb L$, we let ${\rm tr.deg}_{\mathbb K}(a_1,\ldots,a_m)$ denote the transcendence degree over $\mathbb K$ of the field extension $\mathbb K(a_1,\ldots,a_m)$.

**Theorem 1** (Nishioka’s theorem). *Let $f_1(z),\ldots,f_m(z)$ be $M_q$-functions related by a $q$-Mahler system of the form (eq:P2-MahlerSystem) and let $\alpha \in \overline{\mathbb Q}$, $0< \vert \alpha \vert < 1$, be regular with respect to this system. Then $${\rm tr.deg}_{\overline{\mathbb Q}}(f_1(\alpha),\ldots,f_m(\alpha)) = {\rm tr.deg}_{\overline{\mathbb Q}(z)}(f_1(z),\ldots,f_m(z))\, .$$*

Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers from some limitation which prevent it to cover important applications (see the discussion in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following refinement of Nishioka’s theorem, which we called *lifting theorem* (or *théorème de permanence* in French), is needed.

**Theorem 2** (Lifting theorem). *Let $f_1(z),\ldots,f_m(z)$ be $M_q$-functions related by a $q$-Mahler system of the form (eq:P2-MahlerSystem) and let $\alpha \in \overline{\mathbb Q}$, $0< \vert \alpha \vert < 1$, be regular with respect to this system. Then for any homogenous polynomial $P \in \overline{\mathbb Q}[X_1,\ldots,X_m]$ such that $$P(f_{1}(\alpha),\ldots,f_{m}(\alpha)) = 0\,,$$ there exists a polynomial $\overline{P}\in \overline{\mathbb Q}[z,X_1,\ldots,X_m]$, homogeneous in $X_1,\ldots,X_m$, such that $$\begin{eqnarray*}
\overline{P}(z,f_{1}(z),\ldots,f_{m}(z)) = 0 & \mbox{ and } &
\overline{P}(\alpha,X_1,\ldots,X_m)=P(X_1,\ldots,X_m).
\end{eqnarray*}$$*

Again, Theorem 2 has an analog in the theory of $E$-functions: the lifting theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey series [5, 6]. A slightly weaker version of Theorem 2 was first proved by Philippon [22]. Theorem 2 was then deduced in [1] from Philippon’s lifting theorem. In [1, 22], the lifting theorem is derived from Nishioka’s theorem. Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem 2 from theorems of the type of Theorem 1.

The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic independence criterion due to Philippon [23]. However, Philippon’s criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20, 21]. The main improvement comes from the introduction of the so-called *relation matrices* whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 22], we first prove the lifting theorem and then deduce Nishioka’s theorem by using a classical argument, as in Shidlovskii’s proof of the Siegel-Shidlovskii theorem (see [25] or [10]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler’s method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3]. In order to avoid the proofs of Theorems 1 and 2 being buried in tedious computations, we occasionally just outline the main argument and provide more detail in the appendix at the end of the paper. There, we also prove some auxiliary results that can be used to make our proofs of Theorems 1 and 2 as elementary and self-contained as possible.

## Lifting the linear relations

We first prove Theorem 2 in the particular case of linear relations.

**Theorem 3**. *Let $f_1(z),\ldots,f_m(z)$ be $M_q$-functions related by a $q$-Mahler system of the form (eq:P2-MahlerSystem), and let $\alpha \in \overline{\mathbb Q}$, $0 < \vert \alpha \vert < 1$, be regular with respect to this system. Let $L \in \overline{\mathbb Q}[X_1,\ldots,X_m]$ be a linear form such that $$L(f_{1}(\alpha),\ldots,f_{m}(\alpha)) = 0\, .$$ Then, there exists $\overline{L}\in \overline{\mathbb Q}[z,X_1,\ldots,X_m]$, linear in $X_1,\ldots,X_m$, such that $$\begin{eqnarray*}
\overline{L}(z,f_{1}(z),\ldots,f_{m}(z)) = 0 & \mbox{ and } &
\overline{L}(\alpha,X_1,\ldots,X_m)=L(X_1,\ldots,X_m)\,.
\end{eqnarray*}$$*

The proof of this theorem is dividing in three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the *relation matrices*. Then, we construct an auxiliary function and use it to prove a *key lemma* about the structure of the linear relations between $f_1(z),\ldots,f_m(z)$. Finally, we show how this lemma allows us to lift any linear relation over $\overline{\mathbb Q}$ between $f_{1}(\alpha),\ldots,f_{m}(\alpha)$ into a linear relation over $\overline{\mathbb Q}(z)$ between $f_1(z),\ldots,f_m(z)$. Throughout this section, we keep the notation of Theorem 3.

### Notation

Let $d$ be a positive integer and $R$ be a commutative ring. Given an indeterminate $x$, we let $R[[x]]$ denote the ring of formal power series with coefficients in $R$. If $R\subset \mathbb C$, we let $R\{x\}$ denote the ring of convergent power series with coefficients in $R$, that is those elements of $R[[x]]$ that are analytic in some neighborhood of the origin. Given a $d$-tuple of non-negative integers ${\boldsymbol{k}}=(k_1,\ldots,k_d)$, we set $\vert {\boldsymbol{k}}\vert :=k_1+\cdots +k_d$. If $X_1,\ldots,X_d$ are indeterminates, we set $\boldsymbol{X}^{\boldsymbol{k}}:= X_1^{k_1}\cdots X_d^{k_d}$. The total degree of a polynomial in $R[X_1,\ldots,X_d]$ is defined by $$\deg \left(\sum_{{\boldsymbol{k}}\in K} a_{{\boldsymbol{k}}}\boldsymbol{X}^{{\boldsymbol{k}}}\right):= \max \{\vert {\boldsymbol{k}}\vert : {\boldsymbol{k}}\in K\,, \, a_{{\boldsymbol{k}}}\not=0\}\,.$$

Given an $m\times n$ matrix $M:=(m_{i,j})$ with coefficients in $R$ and an $m\times n$ matrix ${\boldsymbol{\mu}}=(\mu_{i,j})$ with nonnegative integer coefficients, we set $$M^{\boldsymbol{\mu}}:= \prod_{\substack{1\leq i\leq m\\1\leq j\leq n }} m_{i,j}^{\mu_{i,j}}\, .$$

We use the standard Landau notation $\mathcal O$. We also use the notation $\gg$ as follows. Writing that some property holds true for all integers $\lambda\gg1$ means that the corresponding property holds true for all $\lambda$ large enough; writing that some property holds true for all integers $\lambda_1\gg \lambda_2,\lambda_3$ means that the corresponding property holds true for all $\lambda_1$ that is sufficiently large w.r.t. $\lambda_2$ and $\lambda_3$; writing that some property holds true for all integers $\lambda_1\gg \lambda_2\gg \lambda_3$ means that the corresponding property holds true for all $\lambda_1$ that is sufficiently large w.r.t. $\lambda_2$, assuming that $\lambda_2$ is itself sufficiently large w.r.t. $\lambda_3$.

### Relation matrices

To shorten the notation, we set $${\boldsymbol f}(z):=(f_1(z),\ldots,f_m(z))^\top\,.$$ For every integer $k\geq 0$, we set $$A_k(z) :=A(z)A(z^q)\cdots A(z^{q^{k-1}})\,,$$ so that $A_0(z)={\rm I}_m$, the identity matrix of size $m$, $A_1(z)=A(z)$, and $$\begin{equation}
\label{eq:P2-Mahleritere}
{\boldsymbol f}(z)=A_k(z){\boldsymbol f}(z^{q^k})\,,\quad\quad \forall k \geq 0\,.
\end{equation}$$ Let $\boldsymbol{Y}:=(y_{i,j})_{1\leq i,j\leq m}$ denote a matrix of indeterminates. Given a field $\mathbb K$ and a non-negative integer $\delta_1$, we let $\mathbb K[\boldsymbol{Y}]_{\delta_1}$ denote the set of polynomials of degree at most $\delta_1$ in each indeterminate $y_{i,j}$. Given two non-negative integers $\delta_1$ and $\delta_2$, we let $\mathbb K[\boldsymbol{Y},z]_{\delta_1,\delta_2}$ denote the set of polynomials $P\in \mathbb K[\boldsymbol{Y},z]$ of degree at most $\delta_1$ in every indeterminate $y_{i,j}$ and of degree at most $\delta_2$ in $z$. The identity theorem and the fact that $\alpha$ is a regular point with respect to (eq:P2-MahlerSystem) ensure that every polynomial $P\in \overline{\mathbb Q}(z)[\boldsymbol{Y}]$ is well-defined at the point $(A_k(\alpha),\alpha^{q^k})$ for all $k\gg 1$. Set $$\begin{equation*}
\mathcal I:= \{P \in \overline{\mathbb Q}(z)[\boldsymbol{Y}] \ : \ P(A_k(\alpha), \alpha^{q^k})= 0\, , 
\; \forall k\gg 1 \} \, .
\end{equation*}$$

#### Estimates for the dimension of certain vector spaces

Let $\delta_1$ and $\delta_2$ be two non-negative integers. Set $\mathcal I(\delta_1) := \mathcal I \cap  \overline{\mathbb Q}(z)[\boldsymbol{Y}]_{\delta_1}$ and $\mathcal I(\delta_1,\delta_2):=\mathcal I\cap \overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$. Note that $\mathcal I(\delta_1,\delta_2)$ is a vector subspace of $\overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$, and let $\mathcal I^{\perp}(\delta_1,\delta_2)$ denote a complement to $\mathcal I(\delta_1,\delta_2)$ in $\overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$.

**Lemma 4**. *Let $d(\delta_1,\delta_2)$ denote the dimension of $\mathcal I^\perp(\delta_1,\delta_2)$ over $\overline{\mathbb Q}$. There exists a positive integer $c_1(\delta_1)$, that does not depend on $\delta_2$, such that $$d(\delta_1,\delta_2) \sim c_1(\delta_1)\delta_2 \,, \mbox{ as $\delta_2$ tends to infinity. }$$*

*Proof.* Set $h:=(\delta_1+1)^{m^2}$ and let ${\boldsymbol{\nu}}_1,\ldots,{\boldsymbol{\nu}}_h$ denote an enumeration of the set of all matrices in ${\mathcal M}_m(\mathbb{Z}_{\geq 0})$ whose entries are at most $\delta_1$. Any polynomial $P \in \overline{\mathbb Q}(z)[\boldsymbol{Y}]_{\delta_1}$ has a unique decomposition of the form $$P(\boldsymbol{Y},z):= \sum_{j=1}^h p_{j}(z) \boldsymbol{Y}^{{\boldsymbol{\nu}}_j}\, ,$$ where $p_{j}(z) \in \overline{\mathbb Q}(z)$, $1 \leq j \leq h$. Since, by definition, $\mathcal I(\delta_1)$ does not contain any non-zero elements of $\overline{\mathbb Q}$, it is a strict $\overline{\mathbb Q}(z)$-subspace of $\overline{\mathbb Q}(z)[\boldsymbol{Y}]_{\delta_1}$. Thus, there exist an integer $d\geq 1$ and $d$ vectors of polynomials $(b_{i,1}(z),\ldots,b_{i,h}) \in \overline{\mathbb Q}[z]^h$, $1\leq i \leq d$, which are linearly independent over $\overline{\mathbb Q}(z)$ and such that for all $p_1(z),\ldots,p_h(z) \in \overline{\mathbb Q}(z)$: $$\begin{equation}
\label{eq:P2-conditionI}
\sum_{j=1}^h p_j(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_j} \in \mathcal I(\delta_1) \Leftrightarrow \sum_{j=1}^h b_{i,j}(z)p_j(z) = 0 
\;\;\;\; \forall i,\; 1 \leq i \leq d\, .
\end{equation}$$ Since these polynomials only depend on $\delta_1$ (and $\mathcal I$), there exists $\delta'_1\geq 0$, which only depends on $\delta_1$ (and $\mathcal I$), such that $$b_{i,j}(z)=:\sum_{\kappa =0}^{\delta_1'} b_{i,j,\kappa} z^\kappa\, , \quad\quad b_{i,j,\kappa}\in\overline{\mathbb Q}\,.$$ Let us consider $P(\boldsymbol{Y},z)=\sum_{j=1}^h p_j(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_j} \in \overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$ and set $$p_j(z) =: \sum_{\lambda \in \mathbb{Z}} p_{j,\lambda} z^\lambda \, ,$$ where the numbers $p_{j,\lambda}$ belong to $\overline{\mathbb Q}$ and $p_{j,\lambda}:=0$ if $\lambda >\delta_2$ or $\lambda < 0$. By (eq:P2-conditionI), $P$ belongs to $\mathcal I(\delta_1,\delta_2)$ if and only if $$\begin{equation}
\label{eq: gammarange}
\sum_{j=1}^h \sum_{ \kappa=0}^{\delta_1'} b_{i,j,\kappa}  p_{j,\gamma-\kappa} = 0 \, , \quad\quad \forall (\gamma,i)\,, \, 0\leq \gamma \leq  \delta_2+\delta'_1\,,\, 1\leq i\leq d\,.
\end{equation}$$ The number of linearly independent equations in (eq: gammarange) is equal to the dimension of $\mathcal I^{\perp}(\delta_1,\delta_2)$. As $\delta_2$ tends to infinity, it is equivalent to the number of linearly independent equations in (eq: gammarange) such that $\delta'_1 \leq \gamma \leq \delta_2$. When $\gamma$, $\delta'_1 \leq \gamma \leq \delta_2$, is fixed, the number of linearly independent equations in (eq: gammarange) does not depend on $\gamma$. Hence there exists a positive integer $c(\delta_1)$ which does not depend on $\delta_2$ such that $$\dim \mathcal I^{\perp}(\delta_1,\delta_2) \sim c(\delta_1)\delta_2  \,, \mbox{ as $\delta_2$ tends to infinity,}$$ as wanted. A more detailed argument is provided in Section 5.1. ◻

**Lemma 5**. *For every pair of non-negative integers $(\delta_1,\delta_2)$, one has $$\dim \mathcal I^{\perp}(2\delta_1,\delta_2) \leq 2^{m^2}\dim \mathcal I^{\perp}(\delta_1,\delta_2) \,.$$*

*Proof.* Every $P\in \overline{\mathbb Q}[\boldsymbol{Y},z]_{2\delta_1,\delta_2}$ can be decomposed as $$\begin{equation}
\label{eq:P2-pl}
P(\boldsymbol{Y},z)=\sum_{\ell=1}^{2^{m^2}} e_\ell(\boldsymbol{Y})^{\delta_1}P_\ell(\boldsymbol{Y},z) \,,
\end{equation}$$ where we let $e_1(\boldsymbol{Y}),\ldots,e_{2^{m^2}}(\boldsymbol{Y})$ denote the $2^{m^2}$ distinct monomials of degree at most $1$ in each $y_{i,j}$, and where the polynomials $P_\ell(\boldsymbol{Y},z)$ all belong to $\overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$. If each polynomial $P_\ell$ belongs to $\mathcal I(\delta_1,\delta_2)$ then $P \in \mathcal I(2\delta_1,\delta_2)$. Hence, the decomposition (eq:P2-pl) defines a linear map $$\left(\overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}/ \mathcal I(\delta_1,\delta_2)\right)^{2^{m^2}} \mapsto \overline{\mathbb Q}[\boldsymbol{Y},z]_{2\delta_1,\delta_2}/ \mathcal I(2\delta_1,\delta_2)$$ that is surjective. The result follows. ◻

#### Nullstellensatz and relation matrices

In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix ${\boldsymbol{\phi}}$, whose coordinates are all algebraic over $\overline{\mathbb Q}(z)$, and which we call a *relation matrix*. Such a matrix encodes the linear relations over $\overline{\mathbb Q}(z)$ between the functions $f_1(z),\ldots,f_m(z)$ and is the cornerstone of the proof of Theorem 3.

We first prove the following lemma.

**Lemma 6**. *The set $\mathcal I$ is a radical ideal of $\overline{\mathbb Q}(z)[\boldsymbol{Y}]$.*

*Proof.* Checking that $\mathcal I$ is an ideal of $\overline{\mathbb Q}(z)[\boldsymbol{Y}]$ is not difficult. If $P_1,P_2 \in \mathcal I$, then $P_1+P_2$ vanishes at $(A_k(\alpha),\alpha^{q^k})$ for all $k\gg 1$ and hence $P_1+P_2 \in \mathcal I$. Now let $P_1 \in \mathcal I$ and $P_2\in \overline{\mathbb Q}(z)[\boldsymbol{Y}]$. On the one hand, $P_1(A_k(\alpha),\alpha^{q^k})=0$ for all $k \gg 1$ and $P_2(\boldsymbol{Y},z)$ is well-defined at $(A_k(\alpha),\alpha^{q^k})$ for $k\gg 1$. We deduce that $$P_1(A_k(\alpha),\alpha^{q^k})P_2(A_k(\alpha),\alpha^{q^k})=0\quad\quad  \forall k\gg 1\,.$$ Hence $P_1P_2 \in \mathcal I$. Let $P\in \overline{\mathbb Q}(z)[\boldsymbol{Y}]$ be such that $P^r \in \mathcal I$ for some $r$. If $k$ is a non-negative integer such that $P(A_k(\alpha),\alpha^{q^k})^r =0$, then $P(A_k(\alpha),\alpha^{q^k})=0$. Hence $P \in \mathcal I$ and $\mathcal I$ is a radical ideal. ◻

Throughout this article, we let $\mathbb A\subset \bigcup_{d \geq 1}\overline{\mathbb Q}((z^{1/d}))$ denote the algebraic closure of $\overline{\mathbb Q}(z)$ in the field of Puiseux series. By the Newton-Puiseux Theorem, $\mathbb A$ is algebraically closed.

**Lemma 7**. *There exists a matrix ${\boldsymbol{\phi}}(z) \in  {\rm GL}_m(\mathbb A)$ such that $$P({\boldsymbol{\phi}}(z),z) = 0\, ,$$ for all polynomials $P \in \mathcal I$.*

*Proof.* Let us consider the affine algebraic set $\mathcal V$ associated with the radical ideal $\mathcal I$. That is, $${\mathcal V}:=\{{\boldsymbol{\phi}}(z) \in \mathcal M_m(\mathbb A)\ : \ P({\boldsymbol{\phi}}(z),z) = 0 \,, \; \forall P \in \mathcal I\}\, .$$ According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]), $\mathcal V$ is non-empty as soon as $\mathcal I$ is a proper ideal of $\overline{\mathbb Q}(z)[\boldsymbol{Y}]$. But the definition of $\mathcal I$ implies that non-zero constant polynomials do not belong to $\mathcal I$. Hence $\mathcal V$ is non-empty.

Now, let us assume by contradiction that $\det {\boldsymbol{\phi}}(z)=0$ for all ${\boldsymbol{\phi}}(z)$ in $\mathcal V$. By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial $\det \boldsymbol{Y}$ belongs to the radical of the ideal $\mathcal I$. Hence $\det \boldsymbol{Y}\in \mathcal I$ for $\mathcal I$ is radical. Thus, $\det A_k(\alpha)=0$ for $k\gg 1$. This provides a contradiction since $A_k(\alpha)$ is invertible for all $k\geq 0$. We thus deduce that there exists an invertible matrix ${\boldsymbol{\phi}}(z)$ in $\mathcal V$, as wanted. ◻

**Definition 8**. A matrix ${\boldsymbol{\phi}}(z) \in  {\rm GL}_m(\mathbb A)$ satisfying the property of Lemma 7 is called a *relation matrix*.

The next lemma plays a central role in the proof of Theorem 3.

**Lemma 9**. *Let ${\boldsymbol{\phi}}(z) \in  {\rm GL}_m(\mathbb A)$ be a relation matrix. Then $$P\left({\boldsymbol{\phi}}(z) A_k(z),z^{q^k}\right) = 0\, ,$$ for all $P \in \mathcal I$ and all $k \geq 0$.*

*Proof.* Let $P \in \mathcal I$, ${\boldsymbol{\phi}}(z) \in  {\rm GL}_m(\mathbb A)$ be a relation matrix, and $k$ be a non-negative integer. Set $Q(\boldsymbol{Y},z):=P(\boldsymbol{Y}A_k(z),z^{q^k}) \in \overline{\mathbb Q}(z)[\boldsymbol{Y}]$. For every $\ell \gg 1$, the polynomial $Q(\boldsymbol{Y},\alpha^{q^\ell})$ is well-defined and we have $$Q(A_\ell(\alpha),\alpha^{q^\ell}) 
= P(A_\ell(\alpha) A_k(\alpha^{q^\ell}),(\alpha^{q^\ell})^{q^k})
=P(A_{k+\ell}(\alpha),\alpha^{q^{k+\ell}}) = 0\, ,$$ since $A_\ell(\alpha) A_k(\alpha^{q^\ell})=A_{k+\ell}(\alpha)$. Hence $Q \in \mathcal I$ and $$P({\boldsymbol{\phi}}(z) A_k(z),z^{q^k})=Q({\boldsymbol{\phi}}(z),z)=0\,,$$ as wanted. ◻

#### Analyticity and relation matrices

We address now the question of the analyticity of relation matrices.

**Lemma 10**. *Let ${\boldsymbol{\phi}}(z) \in  {\rm GL}_m(\mathbb A)$ be a relation matrix. Then the three following properties holds for $k \gg 1$.*

- *The point $\alpha^{q^{k}}$ belongs to the disc of convergence of each of the functions $f_{1}(z),\ldots,f_{m}(z)$.*

- *Each coordinate of ${\boldsymbol{\phi}}(z)$ defines an analytic function on some neighborhood of $\alpha^{q^{k}}$.*

- *The matrix ${\boldsymbol{\phi}}(\alpha^{q^{k}})$ is invertible.*

*Proof.* Since $\lim_{k\to\infty} \alpha^{q^{k}} =0$ and $f_1(z),\ldots,f_m(z)$ are analytic on some neighborhood of $0$, Property (a) holds for $k\gg 1$. Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, for $k\gg 1$, $\alpha^{q^{k}}$ is neither a singularity of one of the coordinates of ${\boldsymbol{\phi}}(z)$ nor a zero of $\det {\boldsymbol{\phi}}(z)$. We deduce that Properties (b) and (c) hold for $k\gg 1$. ◻

### The key Lemma

Let $$L(X_1,\ldots,X_m)=: \sum_{j=1}^m \tau_j X_i  \in \overline{\mathbb Q}[X_1,\ldots,X_r]\,$$ be defined as in Theorem 3. Set ${\boldsymbol{\tau}}:=(\tau_1,\ldots,\tau_m) \in \overline{\mathbb Q}^m$ and $\boldsymbol{X}:=(X_1,\ldots,X_m)^\top$, so that $L(\boldsymbol{X})={\boldsymbol{\tau}}\boldsymbol{X}$. Given a matrix of indeterminates $\boldsymbol{Y}:=(y_{i,j})_{1\leq i,j\leq m}$, we set $$\begin{equation*}
\label{eq:P2-defF}
F(\boldsymbol{Y},z):=\sum_{i,j} \tau_i y_{i,j} f_j(z) = {\boldsymbol{\tau}}\boldsymbol{Y}{\boldsymbol f}(z) \in \overline{\mathbb Q}\{z\}[\boldsymbol{Y}]\, ,
\end{equation*}$$ where we recall that ${\boldsymbol f}(z) := (f_1(z),\ldots,f_m(z))^\top$. Note that $F$ is a linear form in $\boldsymbol{Y}$. Evaluating at $({\rm I}_m,\alpha)$, where ${\rm I}_m$ is the identity matrix of size $m$, we obtain that $$\begin{equation}
\label{eq:P2-annulationF}
F({\rm I}_m,\alpha)=\sum_{i=1}^m  \tau_if_i(\alpha) =L({\boldsymbol f}(\alpha)) = 0 \,.
\end{equation}$$

*Remark 11*. We have $F(\boldsymbol{Y},z)  \in \overline{\mathbb Q}[\boldsymbol{Y},{\boldsymbol f}(z)]\subset\overline{\mathbb Q}\{z\}[\boldsymbol{Y}]$. Also, $F(\boldsymbol{Y},z)$ can be seen as an element of $\overline{\mathbb Q}[\boldsymbol{Y}][[z]]$, as we will sometimes do in what follows.

#### Iterated relations

For every $k \geq 0$, Equality (eq:P2-Mahleritere) implies the following equality in $\mathbb A[\boldsymbol{Y}]$: $$\begin{eqnarray}
\label{eq:P2-iterationF}
\nonumber F(\boldsymbol{Y},z) &=& {\boldsymbol{\tau}}\boldsymbol{Y}{\boldsymbol f}(z) \\
&=& {\boldsymbol{\tau}}\boldsymbol{Y}A_k(z) {\boldsymbol f}(z^{q^k}) \\
\nonumber &=& F(\boldsymbol{Y}A_k(z),z^{q^k})\, .
\end{eqnarray}$$ The point $\alpha$ being regular with respect to (eq:P2-MahlerSystem), we deduce from (eq:P2-annulationF) that $$\begin{equation}
\label{eq:P2-annulationFitere}
F(A_k(\alpha),\alpha^{q^k})=0 \,, \quad\quad \forall k \geq 0\,.
\end{equation}$$

#### The matrices ${\boldsymbol{\Theta}}_k(z)$

From now on, we fix a relation matrix ${{\boldsymbol{\phi}}}(z)$ and a non-negative integer $k_0$ satisfying the properties of Lemma 10. Set $$\begin{equation}
\label{eq: k0}
\xi := \alpha^{q^{k_0}} \, .
\end{equation}$$ Item (a) in Lemma 10 ensures the existence of a positive real number $r_1<1$ such that $0<\vert \xi \vert<r_1$ and such that all the power series $f_{1}(z),\ldots,f_{m}(z)$ have a radius of convergence larger than $r_1$. Then, by Item (b) in the same lemma, we can choose $r_2>0$ satisfying $0< \vert \xi \vert +r_2< r_1$ and such that the coefficients of the matrix ${\boldsymbol{\phi}}(z)$ are analytic on the disc $\mathcal D(\xi,r_2)$. For every $k\geq k_0$, we set $$\begin{equation}
\label{eq:P2-theta}
{\boldsymbol{\Theta}}_k(z):= A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}{\boldsymbol{\phi}}(z)A_{k-k_0}(z)\,
\end{equation}$$ so that we have ${\boldsymbol{\Theta}}_k(\xi) = A_k(\alpha)$, for every $k\geq k_0$.

*Remark 12*. By Lemma 10, the coefficients of ${\boldsymbol{\Theta}}_{k_0}(z)$ are analytic on the disc $\mathcal D(\xi,r_2)$. On the other hand, one has $${\boldsymbol{\Theta}}_k(z)={\boldsymbol{\Theta}}_{k-1}(z) A(z^{q^{k-1-k_0}})\,, \quad\quad \forall k>k_0\,.$$ This implies that, for every $k\geq k_0$, the coefficients of ${\boldsymbol{\Theta}}_{k}(z)$ are analytic on some neighborhood of $\xi$, that is on some disc $\mathcal D(\xi,r_k)\subset \mathcal D(\xi,r_2)$. In what follows, we will consider the expression $F({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$. Formally, it is a polynomial in $f_1(z^{q^{k-k_0}}),\ldots,f_m(z^{q^{k-k_0}})$ and the coordinates of ${\boldsymbol{\Theta}}_k(z)$. Note that it also defines an analytic function on $\mathcal D(\xi,r_k)\subset \mathcal D(\xi,r_2)$. In addition, $F({\boldsymbol{\Theta}}_{k_0}(z),z)$ is analytic on $\mathcal D(\xi,r_2)$. Indeed, the functions $f_{1}(z),\ldots,f_{m}(z)$ are analytic on $\mathcal D(0,r_1)\supset\mathcal D(\xi,r_2)$, while our choice of $k_0$ ensures that the coordinates of ${\boldsymbol{\Theta}}_{k_0}(z)$ are analytic on $\mathcal D(\xi,r_2)$.

#### The key lemma

The end of the section is devoted to proof of the following result.

**Lemma 13**. *One has $F({\boldsymbol{\Theta}}_{k_0}(z),z)=0$.*

In what follows, we argue by contradiction, assuming that $$\begin{equation}
\label{eq:P2-notzero}
F({\boldsymbol{\Theta}}_{k_0}(z),z)\not=0\,.
\end{equation}$$ We divide the proof of Lemma 13 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an *auxiliary function* by considering some sort of Padé approximant of type I for the first powers of $F(\boldsymbol{Y},z)$. In Step (UB) we compute some *upper bound* for the absolute value of the evaluation of our auxiliary function at $(A_k(\alpha),\alpha^{q^k})$, for large $k$, by means of analytic estimates. In Step (NV) we prove that our auxiliary function is *non-vanishing* at $(A_k(\alpha),\alpha^{q^k})$ for infinitely many $k$. In Step (LB), we provide a *lower bound* for the absolute value of the evaluation of our auxiliary function at $(A_k(\alpha),\alpha^{q^k})$, for infinitely many $k$, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction.

**Step (AF).** Given a formal power series $E:=\sum_{\lambda\geq 0} e_\lambda(\boldsymbol{Y})z^\lambda \in \overline{\mathbb Q}[\boldsymbol{Y}][[z]]$ and an integer $p>0$, we let $$E_p:=\sum_{\lambda=0}^{p-1} e_\lambda(\boldsymbol{Y})z^\lambda \in \overline{\mathbb Q}[\boldsymbol{Y},z]$$ denote the truncation of $E$ at order $p$ with respect to $z$. We recall that $\mathcal I^\perp(\delta_1,\delta_2)$ is a complement to $\mathcal I(\delta_1,\delta_2)$ in $\overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$.

**Lemma 14**. *Let $\delta_1\geq 0$ and $\delta_2\gg \delta_1$ be two integers. Let $p:=\left\lfloor \frac{\delta_1\delta_2}{2^{m^2+2}}\right\rfloor$. Then there exist polynomials $P_i\in \mathcal I^{\perp}(\delta_1,\delta_2)$, $0 \leq i \leq \delta_1$, not all zero, such that the formal power series $$E(\boldsymbol{Y},z) := \displaystyle\sum_{j=0}^{\delta_1} P_j(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^j \in \overline{\mathbb Q}[\boldsymbol{Y}][[z]]$$ satisfies $E_p({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})=0$ for all $k \geq  k_0$.*

*Proof.* Set $$\mathcal J(\delta_1,\delta_2) := 
\{ P \in \overline{\mathbb Q}[z,\boldsymbol{Y}]\ : \ P( A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}\boldsymbol{Y},z )\in \mathcal I(\delta_1,\delta_2)\}\,  .$$ The $\overline{\mathbb Q}$-vector spaces $\mathcal J(\delta_1,\delta_2)$ and $\mathcal I(\delta_1,\delta_2)$ have same dimension. This follows directly from the fact that the map $$\begin{array}{ccc} \overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2} & \rightarrow & \overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}
\\ P(\boldsymbol{Y},z) & \mapsto & P( A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}\boldsymbol{Y},z )\, 
\end{array}$$ is an isomorphism, the matrix $A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}$ being invertible. Furthermore, we have $$\begin{equation}
\label{eq:P2-thetazero}
P({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})=0\,, \quad\quad  \forall P\in \mathcal J(\delta_1,\delta_2),\; \forall k\geq k_0\,.
\end{equation}$$ Indeed, if $P \in \mathcal J(\delta_1,\delta_2)$, then $P( A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}\boldsymbol{Y},z )\in \mathcal I(\delta_1,\delta_2)$, and Lemma 9 implies that $$P( A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}{\boldsymbol{\phi}}(z)A_k(z),z^{q^k} )=0\, , 
\quad\quad \forall k \geq 0\,.$$ For $k \geq  k_0$, replacing $k$ by $k-k_0$ in the previous equality, we obtain that $$P( A_{k_0}(\alpha){\boldsymbol{\phi}}(\alpha^{q^{k_0}})^{-1}{\boldsymbol{\phi}}(z) A_{k-k_0}(z),z^{q^{k-k_0}} )=0\, .$$ By (eq:P2-theta), we thus have $P({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})=0$.

Let $p$ be as in the lemma and let us consider the three $\overline{\mathbb Q}$-linear maps: $$\begin{eqnarray*}
&\left\{\begin{array}{cc}
\left(\mathcal I^{\perp}(\delta_1,\delta_2)\right)^{\delta_1+1}
\\
(P_0(\boldsymbol{Y},z),\ldots,P_{\delta_1}(\boldsymbol{Y},z))
\end{array} \right.&
\\
& \big{\downarrow}&
 \\
& \left\{
\begin{array}{c} \overline{\mathbb Q}[\boldsymbol{Y}]_{2\delta_1}[[z]]
\\ E(\boldsymbol{Y},z) := \sum_{j=0}^{\delta_1} P_j(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^j
\end{array} \right.&
\\
&\big{\downarrow}&
\\
&\left\{\begin{array}{c} \overline{\mathbb Q}[\boldsymbol{Y},z]_{2\delta_1,p-1} 
\\ 
 E_p(\boldsymbol{Y},z)
 \end{array}\right.&
 \\
&\big{\downarrow}&
\\
&\left\{\begin{array}{c}  \overline{\mathbb Q}[\boldsymbol{Y},z]_{2\delta_1,p-1}/\mathcal J(2\delta_1,p-1) 
\\ 
 E_p(\boldsymbol{Y},z) \mod \mathcal J(2\delta_1,p-1)
 \end{array}\right.&
\end{eqnarray*}$$ Note that these maps are well-defined. By Lemma 4, the dimension of the $\overline{\mathbb Q}$-vector space $\mathcal I^\perp(\delta_1,\delta_2)$ is at least equal to $\frac{c_1(\delta_1)}{2}\delta_2$, assuming that $\delta_2$ is large enough. It follows that $$\begin{equation}
\label{eq:P2-dimev}
\dim_{\overline{\mathbb Q}}\left(\left(\mathcal I^{\perp}(\delta_1,\delta_2)\right)^{\delta_1+1}\right)\geq 
 \frac{c_1(\delta_1)}{2}(\delta_1+1)\delta_2 \,.
\end{equation}$$ For every pair of non-negative integers $(u,v)$, set $$\overline{\mathcal J}(u,v):= \overline{\mathbb Q}[\boldsymbol{Y},z]_{u,v}/\mathcal J(u,v)\,.$$ Since $\mathcal J(\delta_1,\delta_2)$ and $\mathcal I(\delta_1,\delta_2)$ have same dimension, Lemma 5 implies that $$\dim_{\overline{\mathbb Q}} \overline{\mathcal J}(2\delta_1,p-1)\leq 
2^{m^2} \dim_{\overline{\mathbb Q}} \overline{\mathcal J}(\delta_1,p-1)\, .$$ Now, if $\delta_2$ is sufficiently large, Lemma 4 ensures that $$\dim_{\overline{\mathbb Q}} \overline{\mathcal J}(\delta_1,p-1) \leq 2c_1(\delta_1)p \,.$$ On the other hand, the choice of $p$ ensures that $$2^{m^2}\left(2c_1(\delta_1)p\right) <  \frac{c_1(\delta_1)}{2}(\delta_1+1)\delta_2$$ and (eq:P2-dimev) implies that $$\dim_{\overline{\mathbb Q}}\left( \left(\mathcal I^{\perp}(\delta_1,\delta_2)\right)^{\delta_1+1}\right) > \dim_{\overline{\mathbb Q}} \left( \overline{\mathbb Q}[\boldsymbol{Y},z]_{2\delta_1,p-1}/\mathcal J(2\delta_1,p-1)\right)\,.$$ Hence the $\overline{\mathbb Q}$-linear map defined by $$(P_0(\boldsymbol{Y},z),\ldots,P_{\delta_1}(\boldsymbol{Y},z))\mapsto E_p(\boldsymbol{Y},z)\mod \mathcal J(2\delta_1,p-1)$$ has a non-trivial kernel. We deduce the existence of polynomials $P_0,\ldots,P_{\delta_1}$ in $\mathcal I^{\perp}(\delta_1,\delta_2)$, not all zero, such that $E_p \in \mathcal J(2\delta_1,p-1)$. By (eq:P2-thetazero), we obtain that $E_p({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})=0$ for all $k \geq  k_0$. This ends the proof. ◻

Let $E\in \overline{\mathbb Q}[\boldsymbol{Y}][[z]]$ be a formal power series satisfying the properties of Lemma 14 and let $v_0$ be the smallest index such that the polynomial $P_{v_0}$ is non-zero. Then the formal power series $$\begin{equation*}
\label{eq:P2-E}
\mathfrak E(\boldsymbol{Y},z) := \sum_{j\geq v_0} P_j(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{j-v_0} \in \overline{\mathbb Q}[\boldsymbol{Y}][[z]]\,
\end{equation*}$$ is the auxiliary function that we were looking for. Note that we have $$\begin{equation}
\label{eq:P2-EE'}
\mathfrak E(\boldsymbol{Y},z)F(\boldsymbol{Y},z)^{v_0} = E(\boldsymbol{Y},z)\,.
\end{equation}$$

**Warning.** The function $\mathfrak E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$ can be though of as a simultaneous Padé approximant of type I for the first $\delta_1$th powers of $F({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$. However, we have to be careful: $F({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$ it is not necessarily a power series in $z$. It is a linear combination of $f_1(z^{q^{k-k_0}}),\ldots,f_m(z^{q^{k-k_0}})$ whose coefficients are only known to be algebraic over $\overline{\mathbb Q}(z)$. We only know that $F({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$ is analytic in some neighborhood of the point $\xi$.

**Step (UB).** The aim of this step is to prove that there exists a real number $c_2>0$ such that $$\begin{equation}
\label{eq:P2-majprinc}
 \vert \mathfrak E(A_k(\alpha),\alpha^{q^k}) \vert \leq e^{-c_2q^k\delta_1\delta_2 }\, ,
 \quad\quad  \forall k \gg \delta_2 \gg \delta_1\,.
\end{equation}$$

According to Remark 12, the functions $\mathfrak E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$, $F({\boldsymbol{\Theta}}_{k_0}(z),z)^{v_0}$, and $E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})$ are all analytic on the disc $\mathcal D(\xi, r_k)$. Hence they respectively have power series expansions of the form $$\begin{eqnarray}
 \label{eq:P2-developpementE}
 \quad \mathfrak E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}}) &=:&\sum_{\lambda =0}^{+\infty} 
 e_{\lambda,k} (z-\xi)^{\lambda}\, , \quad e_{\lambda,k} \in \mathbb{C}\,, \\
 \label{eq:P2-developpementF}
 F({\boldsymbol{\Theta}}_{k_0}(z),z)^{v_0}&=:& \sum_{\lambda =0}^{+\infty} a_{\lambda}(z-\xi)^\lambda\, , \quad a_{\lambda} \in \mathbb{C}\,,\\
 \label{eq:P2-developpement_E'}
 \quad E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})&=:& 
 \sum_{\lambda =0}^{+\infty} \epsilon_{\lambda,k} (z-\xi)^{\lambda}\, , \quad \epsilon_{\lambda,k} \in \mathbb{C}\,.
\end{eqnarray}$$

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (eq:P2-majprinc).

**Lemma 15**. *Let $p$ be defined as in Lemma 14. There exists a real number $\gamma>0$ that does not depend on the integers $\delta_1,\delta_2$, $\lambda$, and $k$, and such that $$\vert \epsilon_{\lambda,k}\vert \leq e^{-\gamma q^k p}\, ,\quad\quad \forall k \gg \delta_2 \gg \delta_1,\lambda\,.$$*

Using (eq:P2-iterationF), we get that $$F({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}}) = F({\boldsymbol{\Theta}}_{k_0}(z),z)\,, \;\; \forall k\geq k_0\,.$$ By (eq:P2-EE'), we thus have $$\begin{equation}
\label{eq:P2-factorisationE'}
 \mathfrak E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})F({\boldsymbol{\Theta}}_{k_0}(z),z)^{v_0}=E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}}) \,,
\end{equation}$$ for all $k \geq  k_0$ and all $z\in\mathcal D(\xi,r_k)$. We use now our assumption that $F({\boldsymbol{\Theta}}_{k_0}(z),z)$ is non-zero (see (eq:P2-notzero)). There thus exists at least one non-zero coefficient $a_{\lambda}$ in (eq:P2-developpementF). Let us consider the least integer $\lambda_0$ such that $a_{\lambda_0}\not= 0$. Identifying the coefficients of $(z - \xi)^{\lambda_0}$ in the power series expansion of both sides of (eq:P2-factorisationE') with the help of (eq:P2-developpementE), (eq:P2-developpementF), and (eq:P2-developpement_E'), we obtain that $$\begin{equation}
\label{eq: eeps}
 e_{0,k}a_{\lambda_0} = \epsilon_{\lambda_0,k}\, , \;\; \forall k\geq k_0\,.
\end{equation}$$ Since ${\boldsymbol{\Theta}}_{k}(\xi)=A_k(\alpha)$ (see (eq:P2-theta)) and $a_{\lambda_0}$ depends only on $\delta_1$ but not on $k$, we infer from Lemma 15, Equality (eq: eeps), and the definition of $p$ (see Lemma 14), the existence of a real number $c_2>0$ that does not depend on $\delta_1$, $\delta_2$, and $k$, such that $$\begin{eqnarray}
\label{eq:P2-majoEb}
 \nonumber  \left\vert \mathfrak E(A_k(\alpha),\alpha^{q^k})\right\vert &=&
 \left\vert \mathfrak E({\boldsymbol{\Theta}}_k(\xi),\xi^{q^{k-k_0}}) \right\vert \\
 \nonumber  &=& \vert e_{0,k} \vert 
 \\ \nonumber &=&\vert \epsilon_{\lambda_0,k}\vert/\vert a_{\lambda_0} \vert 
 \\ \nonumber & \leq & e^{-c_2 q^k\delta_1\delta_2}\, ,\quad\quad \forall k\gg \delta_2 \gg \delta_1\,.
\end{eqnarray}$$ This proves the upper bound (eq:P2-majprinc), as wanted.

Now, it remains to prove Lemma 15.

*Proof of Lemma 15.* Set $$G(\boldsymbol{Y},z):=E(\boldsymbol{Y},z) - E_p(\boldsymbol{Y},z)\in \overline{\mathbb Q}\{z\}[\boldsymbol{Y}] \, ,$$ where $p$ is defined as in Lemma 14. By Lemma 14, we have $$\begin{equation}
\label{eq:P2-GE'}
    G({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}})=E({\boldsymbol{\Theta}}_k(z),z^{q^{k-k_0}}) \,,\quad\quad \forall k\geq k_0\,.
\end{equation}$$ Let ${\boldsymbol{\nu}}_1,\ldots,{\boldsymbol{\nu}}_s$ denote an enumeration of all the $m \times m$ matrices with coefficients in the set $\{0,1,\ldots,2\delta_1\}$. There exists a unique decomposition of the form $$G(\boldsymbol{Y},z) =: \sum_{i=1}^s \sum_{ \lambda = p}^\infty g_{\lambda,i} z^\lambda \boldsymbol{Y}^{{\boldsymbol{\nu}}_i}\, ,$$ where $g_{\lambda,i} \in \overline{\mathbb Q}$. For every $i$, $1\leq i \leq s$, we define the formal power series $$G_i(z):=\sum_{\lambda = p}^\infty g_{\lambda,i} z^\lambda \in \overline{\mathbb Q}[[z]]\, .$$ By definition of $F(\boldsymbol{Y},z)$, these series belong to $\overline{\mathbb Q}[z,{\boldsymbol f}(z)]$. In particular, they are analytic on some disc $\mathcal D( 0,r)$ with $r>r_1$ (where $r_1$ is defined at the beginning of Section 2.3.2). From the Cauchy-Hadamard inequality, there exists a positive real number $\gamma_1(\delta_1,\delta_2)$ such that $$\begin{equation}
\label{eq:P2-majoration_g}
    \vert g_{\lambda,i} \vert \leq \gamma_1(\delta_1,\delta_2)r_1^{-\lambda }\, , \quad\quad \forall \lambda \geq 0\,.
\end{equation}$$ For every $k \geq k_0$, $G_i(z^{q^{k-k_0}})$ can thus be written as $$\begin{equation}
\label{eq:P2-developpement_G_Tk_0}
    G_i(z^{q^{k-k_0}})=: \sum_{ \lambda =  q^{k-k_0} p}^\infty g_{\lambda,i,k} z^\lambda\, ,
\end{equation}$$ with $g_{\lambda,i,k} \in \overline{\mathbb Q}$. Furthermore, this power series is absolutely convergent on the disc $\mathcal D( 0,r_1)$. Since $r_1 \leq 1$, we deduce from (eq:P2-majoration_g) that $$\begin{equation}
    \label{eq:P2-majoration_gk}
    \vert g_{\lambda,i,k} \vert \leq \gamma_1(\delta_1,\delta_2)r_1^{- \lambda  q^{k_0-k}  } \leq \gamma_1(\delta_1,\delta_2)r_1^{- \lambda  }  \, ,
\end{equation}$$ for all $\lambda\geq 0$, $i\in\{1,\ldots,s\}$, and $k \geq k_0$. On the other hand, every function $G_i(z^{q^{k-k_0}})$, $1\leq i \leq s$, $k \geq k_0$, is analytic on the disc $\mathcal D(\xi,r_k)$. Thus, we can write $$\begin{equation}
\label{eq:P2-developpement_G_alpha}
    G_i(z^{q^{k-k_0}})=: \sum_{\lambda =0}^\infty h_{\lambda,i,k} (z - \xi)^\lambda \, ,
\end{equation}$$ where $h_{\lambda,i,k} \in \mathbb{C}$. Since by assumption $\mathcal D(\xi,r_k) \subset \mathcal D( 0,r_1)$, the two power series expansions (eq:P2-developpement_G_Tk_0) and (eq:P2-developpement_G_alpha) match on $\mathcal D(\xi,r_k)$. Using the equality $$\begin{equation}
\label{eq:dev_z_xi}
    z^{\gamma}=((z-\xi)+ \xi)^\gamma = \sum_{\lambda =0}^{\gamma} \binom{\gamma}{\lambda} \xi^{\gamma-\lambda} (z-\xi)^{\lambda}
\end{equation}$$ and identifying, for every $\lambda \geq 0$, the coefficients of $(z - \xi)^{\lambda}$ in (eq:P2-developpement_G_Tk_0) and (eq:P2-developpement_G_alpha), we deduce that $$\begin{equation}
\label{eq:P2-identit_gk}
    h_{\lambda,i,k} = \sum_{\substack{ \gamma  \geq  q^{k-k_0} p 
            \\ \gamma \geq \lambda}} \binom{\gamma}{\lambda} g_{\gamma,i,k} \xi^{\gamma-\lambda}  \, .
\end{equation}$$ For $\gamma \geq \lambda$, one has $$\begin{equation}
\label{eq:P2-majbinom}
    \binom{\gamma}{\lambda} =  \frac{\gamma!}{(\gamma-\lambda)!\lambda!}
    \leq \gamma^{\lambda} \, .
\end{equation}$$ Given $\lambda \geq 0$, we have that $\lambda  < q^{k-k_0}p$ as soon as $k$ is large enough, and since $\vert \xi \vert<r_1$, we infer from (eq:P2-majoration_gk) and (eq:P2-identit_gk) the existence of a real number $\gamma_2>0$ that does not depend on $\delta_1$, $\delta_2$, $\lambda$, and $k$, such that $$\begin{equation}
\label{eq:P2-majoration_g_alpha}
    \vert h_{\lambda,i,k}\vert \leq   e^{-\gamma_2q^k p}\, , \quad\quad  \forall k \gg \delta_1,\delta_2,\lambda\,.
\end{equation}$$

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in $z-\xi$ of ${\boldsymbol{\Theta}}_k(z)^{{\boldsymbol{\nu}}_i}$, $1\leq i \leq s$. Given a power series $Q(z)\in \overline{\mathbb Q}\{z\}$ and $k \geq 0$, we write $$Q(z^{q^{k-k_0}})=: \sum_{\lambda = 0 }^\infty q_{\lambda,k}(z-
    \xi)^\lambda\, .$$ For all $k$ large enough, $\xi^{q^{k-k_0}}$ belongs to the domain of analyticity of $Q(z)$. Using again (eq:dev_z_xi) and (eq:P2-majbinom) we obtain that, for every $\lambda\geq 0$, $\vert q_{\lambda,k} \vert = \mathcal O(1)$ as $k$ tends to infinity, where the underlying constant in the $\mathcal O$ notation depends both on $Q(z)$ and $\lambda$. Fix some $\lambda \geq 0$. Let $v\geq 0$ be an integer such that the coordinates of $z^vA(z)$ have no poles at $0$. The coordinates of $z^{v}A(z)$ are convergent power series at $0$, and the points $\xi^{q^{k-k_0}}$ belong to their domain of analyticity for $k$ large enough. Then, the coefficients of $(z-\xi)^\lambda$ in the power series expansion in $z-\xi$ of each of the coordinates of $z^{vq^{k-k_0}}A(z^{q^{k-k_0}})$ belong to $\mathcal O(1)$ as $k$ tends to infinity. Using (eq:dev_z_xi), we write $$\begin{align*}
    z^{-vq^{k-k_0}} =&\, \xi^{-vq^{k-k_0}} \left(1+ \sum_{\lambda= 1}^{vq^{k-k_0}} \binom{vq^{k-k_0}}{\lambda} \xi^{-\lambda} (z-\xi)^{\lambda}\right)^{-1}
 %  \\& =: \xi^{-vq^{k-k_0}}\left(1+\sum_{\lambda=1}^\infty r_{\lambda,k} (z-\xi)^\lambda\right)\,,
    \\ = &\, \xi^{-vq^{k-k_0}} + \\   &\quad \quad \sum_{\lambda=1}^\infty \left(  \xi^{-vq^{k-k_0}}\sum_{t=1}^\lambda \sum_{ \lambda_1+\cdots+\lambda_t= \lambda}  \prod_{i=1}^t \binom{vq^{k-k_0}}{\lambda_i} \xi^{-\lambda_i} \right) (z-\xi)^\lambda 
        \\ =:&\, \sum_{\lambda=0}^\infty r_{\lambda,k} (z-\xi)^\lambda\,.
\end{align*}$$ Using (eq:P2-majbinom), we deduce the existence of a real number $\gamma_3>0$ which does not depend on $k$ and such that $\vert r_{\lambda,k} \vert = \mathcal O(e^{\gamma_3q^k})$ as $k$ tends to infinity. It follows that the absolute value of the coefficient of $(z-\xi)^\lambda$, in the power series expansion in $z-\xi$ of each of the coordinates of $A(z^{q^{k-k_0}})$, belongs to $\mathcal O(e^{\gamma_3q^k})$ as $k$ tends to infinity, where the underlying constant in the $\mathcal O$ notation depends on $\lambda$ but not on $\delta_1$, $\delta_2$, and $k$.

By Remark 12, the monomial ${\boldsymbol{\Theta}}_k(z)^{{\boldsymbol{\nu}}_i}$ is analytic on $\mathcal D(\xi,r_k)$ for every $i$, $1\leq i \leq s$, and every $k \geq k_0$. Thus, we can write $$\begin{eqnarray}
\label{eq:P2-developpement_thetak}
    {\boldsymbol{\Theta}}_k(z)^{{\boldsymbol{\nu}}_i}   
    & =:&
    \sum_{\lambda=0}^{+\infty} \theta_{\lambda,i,k}(z-\xi)^{\lambda}\, ,
\end{eqnarray}$$ where $\theta_{\lambda,i,k} \in \mathbb{C}$. Using the recurrence relation $${\boldsymbol{\Theta}}_{k+1}(z)={\boldsymbol{\Theta}}_k(z)A(z^{q^{k-k_0}}) \,,$$ we obtain the existence of a real number $\gamma_4(\lambda)>0$ that does not depend on $i$, $\delta_1$, $\delta_2$, and $k$, such that the absolute value of the coefficient of $(z-\xi)^\lambda$ in each of the coordinates of ${\boldsymbol{\Theta}}_k(z)$ is at most $e^{\gamma_4(\lambda)q^k}$. Since $\vert {\boldsymbol{\nu}}_i \vert \leq 2m^2\delta_1$ for each $i$, there exists a real number $\gamma_5(\lambda)>0$ that does not depend on $i$, $\delta_1$, $\delta_2$, and $k$, such that $$\begin{equation}
\label{eq:P2-theta_ik}
    \vert  \theta_{\lambda,i,k} \vert < e^{\gamma_5(\lambda)\delta_1 q^k} \,, \quad\quad \forall i,\, 1\leq i \leq s, \, \forall k \geq k_0\,.
\end{equation}$$ From (eq:P2-developpement_E'), (eq:P2-GE'), (eq:P2-developpement_G_alpha), and (eq:P2-developpement_thetak), we deduce that $$\begin{equation}
\label{eq:P2-hthetae}
    \sum_{i=1}^s \left(\sum_{\lambda =0}^{+\infty} h_{\lambda,i,k} (z-\xi)^\lambda \right)\left(\sum_{\lambda =0}^{+\infty} \theta_{\lambda,i,k} (z-\xi)^\lambda \right)  =\sum_{\lambda = 0}^{+\infty} \epsilon_{\lambda,k} (z-\xi)^{\lambda} \,.
\end{equation}$$ Finally, identifying the coefficents of $(z-\xi)^{\lambda}$ in both sides of (eq:P2-hthetae), we have $$\epsilon_{\lambda,k} = \sum_{i=1}^s \sum_{\gamma=0}^{\lambda} h_{\gamma,i,k}\theta_{\lambda-\gamma,i,k}\, .$$ Note that $p\gg \delta_1$ when $\delta_2 \gg \delta_1$. Inequalities (eq:P2-majoration_g_alpha) and (eq:P2-theta_ik) imply the existence of a real number $\gamma_6>0$ that does not depend on $\delta_1$, $\delta_2$, $\lambda$, and $k$, and such that $$\vert \epsilon_{\lambda,k}\vert \leq 
    e^{-\gamma_6 q^k p}\, ,\quad \quad\forall k\gg \delta_2\gg\delta_1,\lambda\,.$$ Setting $\gamma:=\gamma_6$, this ends the proof. ◻

**Step (NV).** Let us first recall that by (eq:P2-annulationFitere) we have $$F(A_k(\alpha),\alpha^{q^k})=0 \, , \quad\quad \forall k \geq 0\,.$$ By construction of our auxiliary function, we deduce that $$\mathfrak E(A_k(\alpha),\alpha^{q^k})=P_{v_0}(A_k(\alpha),\alpha^{q^k})\,.$$ Furthermore, since this construction ensures that $P_{v_0} \notin \mathcal I$, there exists an infinite set of positive integers $\mathcal E$ such that $$P_{v_0}(A_k(\alpha),\alpha^{q^k}) \not=0 \, , \quad\quad \forall k\in\mathcal E\,.$$ Without any loss of generality, we assume that $k\geq k_0$ for all $k\in\mathcal E$.

**Step (LB).** Given an algebraic number $\beta$, we let $h(\beta)$ denote the absolute logarithmic Weil height of $\beta$ (see [26, Chapter 3] or Section 5.2 for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers $\beta$ and $\gamma$, one has (see [26, Property 3.3]): $$\begin{eqnarray}
\label{eq: height}
\nonumber h(\beta+\gamma) &\leq& h(\beta)+h(\gamma)+\log 2\\
h(\beta\gamma)&\leq& h(\beta) +h(\gamma)\\
\nonumber h(\beta^n)&=& \vert n\vert  h(\beta), \quad \beta\not=0, \;n\in \mathbb Z\,. 
%\nonumber h(1/\beta)&=&h(\beta), \quad \beta\not=0\,.
\end{eqnarray}$$ Let $P:=\sum_{{\boldsymbol{k}}\in K} a_{{\boldsymbol{k}}}\boldsymbol{X}^{\boldsymbol{k}}\in\overline{\mathbb Q}[X_1,\ldots,X_n]$, and $\beta_1,\ldots,\beta_n \in \overline{\mathbb Q}$, we deduce from [26, Lemma 3.7] that $$\begin{equation}
\label{eq: height3}
h(P(\beta_1,\ldots,\beta_n))\leq \sum_{i=1}^n \log(1+\deg_{X_i}(P)) + \sum_{i=1}^n(\deg_{X_i}P)h(\beta_i) + \sum_{{\boldsymbol{k}}\in K}h(a_{\boldsymbol{k}})\, .
\end{equation}$$ Given a number field ${\bf k}$, we have the fundamental *Liouville inequality* (see [26, p. 82]): $$\begin{equation}
\label{eq: liouville}
\log \vert \beta\vert \geq -[{\bf k}:\mathbb Q]h(\beta)\,, \quad\quad \forall \beta\not=0\in {\bf k} \, .
\end{equation}$$

We are going to use (eq: liouville) to find a lower bound for $\vert \mathfrak E(A_k(\alpha),\alpha^{q^k})\vert$. A simple computation by induction on $k$ shows that the height of each coordinate of $A_k(\alpha)$ is at most $\gamma q^k$ for some $\gamma>0$ that does not depend on $k$ (see Section 5.2 for more detail). The polynomial $P_{v_0}(\boldsymbol{Y},z)$ has degree at most $\delta_1$ in each indeterminate $y_{i,j}$ and degree at most $\delta_2$ in $z$. Furthermore, its coefficients are algebraic numbers which only depend on the parameters $\delta_1$ and $\delta_2$. Using (eq: height) and (eq: height3), we obtain that the height of the algebraic number $P_{v_0}(A_k(\alpha),\alpha^{q^k})$ is at most $cq^k\delta_2$ for some constant $c$ that does not depend on $\delta_1$, $\delta_2$, and $k$, assuming that $k\gg \delta_2\geq \delta_1$. Since these algebraic numbers belong to a fixed number field, Liouville’s inequality ensures the existence of $c_{3}>0$ that does not depend on $\delta_1$, $\delta_2$, and $k$, and such that $$\begin{equation}
\label{eq:P2-minorationE}
\vert \mathfrak E(A_k(\alpha),\alpha^{q^k})\vert=|P_{v_0}(A_k(\alpha),\alpha^{q^k})| \geq  
e^{-c_{3}q^k\delta_2}\, , \quad\quad\forall k\in\mathcal E, k\gg \delta_2 \geq \delta_1\,.
\end{equation}$$

We are now ready to end the proof of our key lemma.

*Proof of Lemma 13..* By Inequalities (eq:P2-majprinc) and (eq:P2-minorationE), we obtain that $$e^{-c_{3}q^k \delta_2} \leq \vert \mathfrak E(A_k(\alpha),\alpha^{q^k})\vert  
\leq e^{-c_{2}q^k \delta_1\delta_2 }\, ,\quad\quad \forall k\in \mathcal E, \, k\gg \delta_2\gg \delta_1\,.$$ We deduce that $$c_{3} \geq c_{2}\delta_1\, .$$ Since $c_{2}$ and $c_{3}$ are positive numbers which do not depend on $\delta_1$, this provides a contradiction, as soon as $\delta_1$ is large enough. ◻

### End of the proof of Theorem 3

The coordinates of ${\boldsymbol{\phi}}(z)$ being algebraic over $\overline{\mathbb Q}(z)$, they generate a finite extension of $\overline{\mathbb Q}(z)$. Let $\mathbf k\subset \mathbb A$ denote this extension and let $\gamma\geq 1$ be the degree of $\mathbf k$. We recall that $\mathbb A$ is the algebraic closure of $\overline{\mathbb Q}(z)$ in the field of Puiseux series. Choosing a primitive element $\varphi(z)$ in $\mathbf k$, we obtain a decomposition of the form $$\begin{equation}
\label{eq:P2-decompositionPhi}
{\boldsymbol{\phi}}(z)=: \sum_{j=0}^{\gamma-1}  {\boldsymbol{\phi}}_j(z) \varphi(z)^{j}\, ,
\end{equation}$$ where the matrices ${\boldsymbol{\phi}}_j(z)$, $0 \leq j \leq \gamma-1$, have coefficients in $\overline{\mathbb Q}(z)$. Let $d(z)\in\overline{\mathbb Q}[z]$ denote a common denominator of the coordinates of the matrices ${\boldsymbol{\phi}}_j(z)$. Without any loss of generality, we can assume that in (eq: k0) the integer $k_0$ has been chosen large enough so that $\varphi(z)$ is analytic at $\xi=\alpha^{q^{k_0}}$ and $d(\alpha^{q^{k_0}})\neq 0$. Let $q(z)$ denote the least common multiple of the denominators of the coordinates of the matrix $A_{k_0}^{-1}(z)$. Since $\alpha$ is assumed to be regular with respect to the Mahler system (eq:P2-MahlerSystem), we have that $q(\alpha)\not=0$.

By Lemma 13, we know that $F({\boldsymbol{\Theta}}_{k_0}(z),z)=0$, and substituting $z^{q^{k_0}}$ for $z$, we obtain that $F({\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}}),z^{q^{k_0}})=0$. The function $F(\boldsymbol{Y},z)$ being linear in $\boldsymbol{Y}$, we deduce that $$F \left( \frac{d(z^{q^{k_0}})q(z)}
{d(\alpha^{q^{k_0}})q(\alpha)}{\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}}),z^{q^{k_0}}\right)=0 \, .$$ Writing ${\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}})={\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1} A_{k_0}(z)$ and using (eq:P2-iterationF), we get that $$\begin{equation}
\label{eq:P2-nulliteF}
F \left( \frac{d(z^{q^{k_0}})q(z)}
{d(\alpha^{q^{k_0}})q(\alpha)}{\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}})
A_{k_0}(z)^{-1},z\right)=0 \,.
\end{equation}$$ Now, let us consider the linear form in $X_1,\ldots,X_n$ defined by: $$Q(z,\boldsymbol{X}):={\boldsymbol{\tau}}\left( \frac{d(z^{q^{k_0}})q(z)}
{d(\alpha^{q^{k_0}})q(\alpha)}
{\boldsymbol{\Theta}}_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1}\right)\boldsymbol{X}\, .$$ Thus, the coefficient of each $X_i$ in $Q(z,\boldsymbol{X})$ belongs to $\overline{\mathbb Q}[z,\varphi(z^{q^{k_0}})]$. Since $\varphi(z^{q^{k_0}})$ is analytic at $\alpha$, the coefficients of $Q(z,\boldsymbol{X})$ are analytic at $\alpha$. Moreover, since ${\boldsymbol{\Theta}}_{k_0}(\alpha^{q^{k_0}})={\boldsymbol{\Theta}}_{k_0}(\xi)= A_{k_0}(\alpha)$, we deduce that $$Q(\alpha,\boldsymbol{X})= {\boldsymbol{\tau}}\boldsymbol{X}= L(\boldsymbol{X})\, .$$ Finally, it follows from (eq:P2-nulliteF) that $$Q(z,{\boldsymbol f}(z))= 0\,.$$ There is only one point left to address: we have lifted the linear relation between $f_1(\alpha),\ldots,f_m(\alpha)$ into a linear relation between $f_1(z),\ldots,f_m(z)$, but this relation is over $\overline{\mathbb Q}[z,\varphi(z^{q^{k_0}})]$. Since the field $\overline{\mathbb Q}(z,{\boldsymbol f}(z))$ is a regular extension of $\overline{\mathbb Q}(z)$ (see [1, Lemme 3.2]), we have that $\overline{\mathbb Q}(z)({\boldsymbol f}(z))$ and $\mathbb A$ are linearly disjoint over $\overline{\mathbb Q}(z)$ (see [14, Chapter VIII]). Let $\delta$ denote the degree of $\varphi(z^{q^{k_0}})$ over $\overline{\mathbb Q}(z)$, so that the functions $\varphi(z^{q^{k_0}})^j$, $0\leq j  \leq \delta-1$, are linearly independent over $\overline{\mathbb Q}(z)$. Since $\overline{\mathbb Q}(z)({\boldsymbol f}(z))$ and $\mathbb A$ are linearly disjoint over $\overline{\mathbb Q}(z)$, these functions remain linearly independent over $\overline{\mathbb Q}(z)({\boldsymbol f}(z))$. Thus, splitting the linear form $Q$ as $$Q(z,\boldsymbol{X})= :\sum_{j=0}^{\delta-1} Q_j(z,\boldsymbol{X})\varphi(z^{q^{k_0}})^j\,,$$ where $Q_{j}(z,\boldsymbol{X})\in \overline{\mathbb Q}[z,\boldsymbol{X}]$ are linear forms, we deduce that $$Q_j(z,{\boldsymbol f}(z))=0\,, \quad\quad \forall j, \;0\leq j\leq \delta-1\,.$$ Finally, setting $$\overline{L}(z,\boldsymbol{X}):= \sum_{j=0}^{\delta-1} Q_{j}(z,\boldsymbol{X})\varphi(\alpha^{q^{k_0}})^j\in \overline{\mathbb Q}[z,\boldsymbol{X}]\,,$$ we obtain that $\overline{L}(z,{\boldsymbol f}(z))=0$ and $\overline{L}(\alpha,\boldsymbol{X})=L(\boldsymbol{X})$, as wanted. This ends the proof of Theorem 3.

## From linear to algebraic relations

In this section, we end the proof of Theorem 2. In order to deduce Theorem 2 from Theorem 3, the key observation is that, given $M_q$-functions $f_1(z),\ldots,f_m(z)$ related by a $q$-Mahler system, the $M_q$-functions obtained by considering all monomials of a given degree in $f_1(z),\ldots,f_m(z)$ are also related by a $q$-Mahler system with no additional singularity.

Let us first recall some notation. Let $A=(a_{i,j})$ and $B$ be matrices with entries in a given commutative ring, with dimension, respectively, $(m,n)$ and $(p,q)$. The Kronecker product of $A$ and $B$ is the matrix $A \otimes B$, of size $(mp,nq)$ with block decomposition $$A \otimes B := \left(\begin{array}{ccc} a_{1,1}B & \cdots & a_{1,n}B \\ \vdots & \ddots & \vdots \\ a_{m,1}B & \cdots & a_{m,n}B \end{array}\right) \, .$$ If $d \geq 1$ is an integer, we also let $$A^{\otimes d} := \underbrace{A \otimes \cdots \otimes A}_{d \text{ times }}\, ,$$ denote the $d$th Kronecker power of the matrix $A$.

*Proof of Theorem 2.* Let $d$ denote the total degree of $P$ and ${\boldsymbol{\lambda}}_1,\ldots,{\boldsymbol{\lambda}}_t$ be an enumeration of the set $\{{\boldsymbol{\lambda}}\in (\mathbb{Z}_{\geq 0})^m\, : \, \vert {\boldsymbol{\lambda}}\vert = d\}$. Then, we have $$P =: \sum_{j=1}^t p_j \boldsymbol{X}^{{\boldsymbol{\lambda}}_j}\, ,$$ where $p_j \in \overline{\mathbb Q}$ and $\boldsymbol{X}:=(X_1,\ldots, X_m)$. Set ${\boldsymbol f}(z):=(f_1(z),\ldots,f_m(z))^\top$. The coordinates of the vector ${\boldsymbol f}(z)^{\otimes d}$ are precisely the monomials of degree $d$ in $f_1(z),\ldots,f_m(z)$, with some of them appearing several times (for example, the product $f_1(z)f_2(z)$ appears twice in ${\boldsymbol f}(z)^{\otimes 2}$). Using [12, Lemma 4.2.10] or (i) of Lemma 19 in Section 5.3 and a straightforward induction on $d$, we obtain that $$\begin{equation}
\label{eq: sys-kronecker}
{\boldsymbol f}(z)^{\otimes d} = A(z)^{\otimes d}{\boldsymbol f}(z^q)^{\otimes d}\, .
\end{equation}$$ Since $\alpha$ is a regular point with respect to the system (eq:P2-MahlerSystem) the matrix $A(z)$ is well-defined and invertible at $\alpha^{q^k}$ for all integers $k \geq 0$. The entries of the matrix $A(z)^{\otimes d}$ being products of the entries of $A(z)$, the matrix $A(z)^{\otimes d}$ is well-defined at $\alpha^{q^k}$ for all integers $k \geq 0$. Furthermore, since $\det A(\alpha^{q^k})\neq 0$ we have $\det A(\alpha^{q^k})^{\otimes d}  \neq 0$ (see [12, Corollary 4.2.11] or (ii) of Lemma 19 in Section 5.3), for all integers $k \geq 0$. Hence $\alpha$ is a regular point with respect to the system (eq: sys-kronecker).

For each $j$, $1\leq j \leq t$, let $\mathcal I_j \subset \{1,\ldots,m^d\}$ denote the set of integers $i$ for which the $i$th entry of $\boldsymbol{X}^{\otimes d}$ is $\boldsymbol{X}^{{\boldsymbol{\lambda}}_j}$. For each $j$, we pick an integer $i_j$ in $\mathcal I_j$. Let $Y_1,\ldots,Y_{m^d}$ be a family of indeterminates and let us consider the linear form $L$ defined by $$L(Y_1,\ldots,Y_{m^d}):= \sum_{j=1}^t p_j Y_{i_j}\, .$$ We also let $g_1,\ldots,g_{m^d}$ denote the coordinates of ${\boldsymbol f}(z)^{\otimes d}$. By construction $g_{i}(z)={\boldsymbol f}(z)^{{\boldsymbol{\lambda}}_j}$ when $i \in \mathcal I_j$. Thus, $$L(g_{1}(\alpha),\ldots,g_{m^d}(\alpha))=\sum_{j=1}^t p_jg_{i_j}(\alpha)=P(f_1(\alpha),\ldots,f_m(\alpha))=0\,.$$ By Theorem 3, there exists $\overline{L}\in\overline{\mathbb Q}[z,Y_1,\ldots,Y_{m^d}]$ linear in $Y_1,\ldots,Y_{m^d}$, such that $$\begin{equation*}
\label{eq: Lbar}
\overline{L}(z,g_{1}(z),\ldots,g_{m^d}(z))=0 \quad \text{ and } \quad \overline{L}(\alpha,Y_1,\ldots,Y_{m^d})=L(Y_1,\ldots,Y_{m^d})\, .
\end{equation*}$$ Write $\overline{L}=:\sum_{i=1}^{m^d} l_i(z)Y_i$, where $l_0(z),\ldots,l_{m^d}(z) \in \overline{\mathbb Q}[z]$. We deduce that $$l_i(\alpha)= \left\{\begin{array}{cl}
p_j & \text{ if } i = i_j \text{ for some } j,\, 1\leq j \leq t\,,
\\ 0 & \text{ otherwise}\,.
\end{array}\right.$$ Now, set $$\overline{P}(z,X_1,\ldots,X_m) := \sum_{j=1}^t \left(\sum_{i \in \mathcal I_j} l_i(z) \right)\boldsymbol{X}^{{\boldsymbol{\lambda}}_j}\, .$$ On the one hand, we have $$\begin{eqnarray*}
\overline{P}(z,f_1(z),\ldots,f_m(z)) &=&  \sum_{j=1}^t \left(\sum_{i \in \mathcal I_j} l_i(z) \right){\boldsymbol f}(z)^{{\boldsymbol{\lambda}}_j}
\\ & = & \sum_{i=1}^{m^d} l_i(z)g_i(z)
\\ & = & \overline{L}(z,g_{1}(z),\ldots,g_{m^d}(z))=0 \, ,
\end{eqnarray*}$$ while, on the other hand, we have $$\overline{P}(\alpha,\boldsymbol{X})= \sum_{j=1}^t \left(\sum_{i \in \mathcal I_j} l_i(\alpha) \right)\boldsymbol{X}^{{\boldsymbol{\lambda}}_j}
    = \sum_{j=1}^t p_j \boldsymbol{X}^{{\boldsymbol{\lambda}}_j}
=P(\boldsymbol{X})\, .$$ This ends the proof. ◻

## Deducing Nishioka’s theorem from the lifting theorem

In this section, we show how to deduce Nishioka’s theorem from the lifting theorem.

*Proof of Theorem 1.* We first note that the inequality $${\rm tr.deg}_{\overline{\mathbb Q}}(f_1(\alpha),\ldots,f_m(\alpha)) \leq {\rm
   tr.deg}_{\overline{\mathbb Q}(z)}(f_1(z),\ldots,f_m(z))$$ always holds. Hence we only have to prove that $$\begin{equation}
   \label{ineg:P2-degtrans}
  t_\alpha:= {\rm tr.deg}_{\overline{\mathbb Q}}(f_1(\alpha),\ldots,f_m(\alpha)) \geq {\rm
   tr.deg}_{\overline{\mathbb Q}(z)}(f_1(z),\ldots,f_m(z))=:t_z\, .
\end{equation}$$ Let $d\geq 0$ be an integer. We let $\varphi_\alpha(d)$ denote the dimension of the $\overline{\mathbb Q}$-vector space spanned by the monomials of degree at most $d$ in $f_1(\alpha),\ldots,f_m(\alpha)$. We also let $\varphi_z(d)$ denote the dimension of the $\overline{\mathbb Q}(z)$-vector space spanned by the monomials of degree at most $d$ in $f_1(z),\ldots,f_m(z)$. Note that the functions $1,f_1(z),\ldots,f_m(z)$ are related by the $q$-Mahler system of size $m+1$: $$\begin{equation}
\label{eq: systinho}
\left(\begin{array}{c}1\\ f_1(z) \\ \vdots \\ f_m(z)\end{array}\right)
=
\left(\begin{array}{c|ccc}1&&& \\ \hline &&& \\ &&A(z)&\\&&&  \end{array}\right)
\left(\begin{array}{c}1\\f_1(z^q) \\ \vdots \\ f_m(z^q)\end{array}\right) \,.
\end{equation}$$ Furthermore, the point $\alpha$ remains regular with respect to this new system. Applying Theorem 2 to (eq: systinho), we obtain that $$\begin{equation}
\label{eq:P2-hilbertserre}
   \varphi_\alpha(d) \geq \varphi_z(d),\, \quad \forall d\geq 0\, .
\end{equation}$$ By a result of Hilbert, $\varphi_\alpha(d)$ and $\varphi_z(d)$ are polynomials in $d$ of degree res­pectively equal to $t_\alpha$ and $t_z$ when $d\gg 1$ (see, for instance, the discussion around the Hilbert-Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers $\beta$ and $\gamma$ such that $$\varphi_\alpha(d) \leq \beta d^{t_\alpha} \ \text{ and } \ \varphi_z(d) \geq \gamma d^{t_z}\, ,\quad \quad \forall d \gg 1 \,.$$ Using (eq:P2-hilbertserre), we deduce (ineg:P2-degtrans) as wanted. ◻

*Remark 16*. In the proof of Theorem 1, we do not need the full strength of Hilbert’s result. Suitable estimates for $\varphi_\alpha(d)$ and $\varphi_z(d)$ can be easily achieved by elementary means (see Section 5.4).

*Remark 17*. At the end of our proof of Theorem 2, we used the fact that the field extension $\overline{\mathbb Q}(z,f_1(z),\ldots,f_m(z))$ is a regular extension of $\overline{\mathbb Q}(z)$. We stress that this argument is not needed to deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every $\overline{\mathbb Q}$-linear relation between $f_1(\alpha),\ldots,f_m(\alpha)$ can be lifted into a linear relation over the algebraic closure $\mathbb A$ of $\overline{\mathbb Q}(z)$ between $f_1(z),\ldots,f_m(z)$. Then we could reproduce the previous argument, just replacing $\overline{\mathbb Q}(z)$ by $\mathbb A$. We would derive the main result since $${\rm tr.deg}_{\overline{\mathbb Q}(z)}(f_1(z),\ldots,f_m(z))= {\rm tr.deg}_{\mathbb A}(f_1(z),\ldots,f_m(z)) \,,$$ $\mathbb A$ being by definition algebraic over $\overline{\mathbb Q}(z)$.

## Addendum to the proofs of Theorems 1 and 2 

In Sections 5.1 and 5.2, we provide more details about some auxiliary results used in the proof of Theorem 3. We also give in Sections 5.3 and 5.4 the proof of two elementary auxiliary results that can be used to make the proof of Theorems 1 and 2 as elementary and self-contained as possible.

### Computation of the dimension of $\mathcal I^\perp(\delta_1,\delta_2)$

We provide here a more detailed argument for the proof of Lemma 4.

*Proof of Lemma 4.* Set $h:=(\delta_1+1)^{m^2}$ and let ${\boldsymbol{\nu}}_1,\ldots,{\boldsymbol{\nu}}_h$ denote an enumeration of the set of all matrices in ${\mathcal M}_m(\mathbb{Z}_{\geq 0})$ whose entries are at most $\delta_1$. Any polynomial $P \in \overline{\mathbb Q}(z)[\boldsymbol{Y}]_{\delta_1}$ has a unique decomposition of the form $$P(\boldsymbol{Y},z)=: \sum_{j=1}^h p_{j}(z) \boldsymbol{Y}^{{\boldsymbol{\nu}}_j}\, ,$$ where $p_{j}(z) \in \overline{\mathbb Q}(z)$, $1 \leq j \leq h$. Since, by definition, $\mathcal I(\delta_1)$ does not contain any non-zero elements of $\overline{\mathbb Q}$, it is a strict $\overline{\mathbb Q}(z)$-subspace of $\overline{\mathbb Q}(z)[\boldsymbol{Y}]_{\delta_1}$. Thus, there exist an integer $d\geq 1$ and $d$ vectors of polynomials $(b_{i,1}(z),\ldots,b_{i,h}) \in \overline{\mathbb Q}[z]^h$, $1\leq i \leq d$, which are linearly independent over $\overline{\mathbb Q}(z)$ and such that for all $p_1(z),\ldots,p_h(z) \in \overline{\mathbb Q}(z)$: $$\begin{equation}
\label{eq:App_P2-conditionI}
\sum_{j=1}^h p_j(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_j} \in \mathcal I(\delta_1) \Leftrightarrow \sum_{j=1}^h b_{i,j}(z)p_j(z) = 0 
\;\;\;\; \forall i,\; 1 \leq i \leq d\, .
\end{equation}$$ Since none of the vectors $(b_{i,1}(z),\ldots,b_{i,h}(z))$ is zero, we can choose the polynomials $b_{i,j}(z)$ so that for every $i$, $1\leq i\leq d$, there exists $j_i$, $1\leq j_i\leq h$, such that $$\begin{equation}
\label{eq:App_ bij}
b_{i,j_i}(0)\not=0\,.
\end{equation}$$ Since these polynomials only depend on $\delta_1$ (and $\mathcal I$), there exists a non-negative integer $\delta'_1$, which only depends on $\delta_1$ (and $\mathcal I)$, such that they can be written as $$b_{i,j}(z)=:\sum_{\kappa =0}^{\delta_1'} b_{i,j,\kappa} z^\kappa\, ,$$ where the numbers $b_{i,j,\kappa}$ belong to $\overline{\mathbb Q}$. For every integer $\kappa$ such that $\kappa >\delta'_1$ or $\kappa<0$, we also set $b_{i,j,\kappa}:=0$. Now, let us consider a polynomial $P(\boldsymbol{Y},z) =\sum_{j=1}^h p_j(z)\boldsymbol{Y}^{{\boldsymbol{\nu}}_j} \in \overline{\mathbb Q}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$ and set $$p_j(z) =: \sum_{\lambda =0}^{\delta_2} p_{j,\lambda} z^\lambda \, ,$$ where the numbers $p_{j,\lambda}$ belong to $\overline{\mathbb Q}$. We also set $p_{j,\lambda}:=0$ if $\lambda >\delta_2$ or $\lambda < 0$. By (eq:App_P2-conditionI), $P$ belongs to $\mathcal I(\delta_1,\delta_2)$ if and only if $$\begin{equation}
\label{eq:App_ gammarange}
\sum_{j=1}^h \sum_{ \kappa=0}^{\delta_1'} b_{i,j,\kappa}  p_{j,\gamma-\kappa} = 0 \, , \quad\quad \forall (\gamma,i)\,, \, 0\leq \gamma \leq  \delta_2+\delta'_1\,,\, 1\leq i\leq d\,.
\end{equation}$$ For each $\delta_2\geq\delta'_1$, we let $V(\delta_1,\delta_2)$ denote the $\overline{\mathbb Q}$-vector subspace of the dual of $\overline{\mathbb Q}[\boldsymbol{Y},z]$ spanned by the linear forms $$\begin{equation}
\label{eq:App_ gammarange2}
L_{\gamma,i}:\sum_{j=1}^h\sum_{\lambda}p_{j,\lambda}z^\lambda\boldsymbol{Y}^{{\boldsymbol{\nu}}_j} \mapsto 
\sum_{j=1}^h\sum_{\kappa=0}^{\delta'_1}b_{i,j,\kappa}p_{j,\gamma-\kappa}\, ,\;\; \quad \delta'_1 \leq \gamma\leq \delta_2\,,  1\leq i\leq d\, .
\end{equation}$$ Since in (eq:App\_ gammarange) and (eq:App\_ gammarange2) the parameter $\gamma$ runs over the same interval up to a finite set that does not depend on $\delta_2$, it follows that $$\begin{equation}
\label{eq:App_ comparaisonV}
\dim \mathcal I^\perp(\delta_1,\delta_2)= \dim V(\delta_1,\delta_2) + \mathcal O(1) \,,
\end{equation}$$ as $\delta_2$ tends to infinity. For every $\delta_2 \geq \delta_1'$, we set $$c(\delta_1,\delta_2):=\dim V(\delta_1,\delta_2+1) - \dim V(\delta_1,\delta_2)\,.$$

#### Frist claim.

We have $c(\delta_1,\delta_2)\geq 1$ for all $\delta_2\geq \delta_1$.

*Proof of the first claim.* Let us observe that, for every $(\gamma,\lambda,i,j)$, we have $$\begin{equation}
\label{eq:App_ Lgi}
    L_{\gamma,i}(z^\lambda\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})=b_{i,j,\gamma-\lambda}\,.
\end{equation}$$ Hence $L_{\gamma,i}(z^{\delta_2+1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})=0$ for all $\gamma\leq \delta_2$ and all $(i,j)$, while for every $i$, $1\leq i\leq d$, we infer from (eq:App\_ Lgi) and (eq:App\_ bij) that $L_{\delta_2+1,i}(z^{\delta_2+1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_{j_i}})=b_{i,j_i,0}=b_{i,j_i}(0)\not=0$. We deduce that $L_{\delta_2+1,i}$ does not belong to $V(\delta_1,\delta_2)$ and hence $c(\delta_1,\delta_2)\geq 1$. ◻

#### Second claim.

The sequence $(c(\delta_1,\delta_2))_{\delta_2\geq \delta'_1}$ is non-increasing.

*Proof of the second claim.* Note that, by definition, $c(\delta_1,\delta_2)$ is equal to the number of linear forms in $\{L_{\delta_2+1,i} : 1\leq i\leq d\}$ which are linearly independent over $V(\delta_1,\delta_2)$. Let us assume that some of these linear forms, say $L_{\delta_2+1,i_1},\ldots,L_{\delta_2+1,i_t}$ are linearly dependent over $V(\delta_1,\delta_2)$, that is $$\sum_{k=1}^t\theta_kL_{\delta_2+1,i_k}\in V(\delta_1,\delta_2)\,,$$ where $\theta_1,\ldots,\theta_t$ are algebraic numbers, not all zero. Then we are going to show that we also have $$\begin{equation}
\label{eq:App_ claim2}
    \sum_{k=1}^t\theta_kL_{\delta_2+2,i_k}\in V(\delta_1,\delta_2+1)\,.
\end{equation}$$ The second claim follows directly from (eq:App\_ claim2).

By assumption, we can write $$\sum_{k=1}^t\theta_kL_{\delta_2+1,i_k} = \sum_{\substack{\delta'_1\leq \gamma \leq \delta_2 \\1\leq i\leq d}} 
    \eta_{\gamma,i} L_{\gamma,i} \,,$$ where the $\eta_{\gamma,i}$ are algebraic numbers. In order to prove (eq:App\_ claim2), we show more precisely that $$\sum_{k=1}^t\theta_kL_{\delta_2+2,i_k} = \sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} 
    \eta_{\gamma,i} L_{\gamma+1,i}$$ or, equivalently, that $$\sum_{k=1}^t\theta_kL_{\delta_2+2,i_k}(z^\lambda\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})=\sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} 
    \eta_{\gamma,i} L_{\gamma+1,i}(z^\lambda\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})\,,$$ for all $(\lambda,j)$, $\lambda\geq 0$, $1\leq j\leq h$. If $\lambda>0$, we have $$\begin{eqnarray*}
        \sum_{k=1}^t\theta_kL_{\delta_2+2,i_k}(z^\lambda\boldsymbol{Y}^{{\boldsymbol{\nu}}_j}) &= &\sum_{k=1}^t \theta_k b_{i_k,j,\delta_2+2-\lambda}\\
        &=& \sum_{k=1}^t\theta_kL_{\delta_2+1,i_k}(z^{\lambda-1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_j}) \\
        &=&    \sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} 
        \eta_{\gamma,i} L_{\gamma,i}(z^{\lambda-1}\boldsymbol{Y}^{{\boldsymbol{\nu}}_j}) \\
        &=&   \sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} \eta_{\gamma,i}  b_{i,j,\gamma+1-\lambda}\\
        &=&   \sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} \eta_{\gamma,i}  L_{\gamma + 1,i}(z^{\lambda}\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})\,.
\end{eqnarray*}$$ If $\lambda=0$, we have $$\sum_{k=1}^t\theta_kL_{\delta_2+2,i_k}(\boldsymbol{Y}^{{\boldsymbol{\nu}}_j})= \sum_{k=1}^t \theta_k  b_{i_k,j,\delta_2+2}=0$$ and $$\sum_{\substack{\delta'_1\leq \gamma  \leq  \delta_2\\ 1\leq i\leq d}} 
    \eta_{\gamma,i} L_{\gamma+1,i}(\boldsymbol{Y}^{{\boldsymbol{\nu}}_j}) =  \sum_{\substack{\delta'_1\leq \gamma  \leq \delta_2\\ 1\leq i\leq d}} 
    \eta_{\gamma,i} b_{i,j,\gamma+1}=0 \,.$$ This ends the proof of the second claim. ◻

#### End of the proof of Lemma 4

It follows from the two claims that the sequence $(c(\delta_1,\delta_2))_{\delta_2\geq \delta'_1}$ is eventually constant. Let $c(\delta_1)\geq 1$ denote its limit. Then $c(\delta_1)$ is an integer which does not depend on $\delta_2$ and we have $$\dim V(\delta_1,\delta_2) \sim c(\delta_1)\delta_2  \,, \mbox{ as $\delta_2$ tends to infinity. }$$ By (eq:App\_ comparaisonV), we deduce that $$\dim \mathcal I^{\perp}(\delta_1,\delta_2) \sim c(\delta_1)\delta_2  \,, \mbox{ as $\delta_2$ tends to infinity,}$$ as wanted. ◻

### Height computations

In Section 2.3, we obtained an upper bound for the logarithmic Weil height of the algebraic numbers $P_{v_0}(A_k(\alpha),\alpha^{q^k})$ during Step (LB). To that end, we claimed that the height of the coordinates of $A_k(\alpha)$ belong to $\mathcal O(q^k)$ as $k$ tends to infinity. We provide here a proof of this claim.

We first recall the definition of the (absolute) logarithmic Weil height of an algebraic number. Let $\bf k$ be a number field. The absolute logarithmic height of a projective point $(\alpha_0:\cdots :\alpha_n)\in \mathbb P_n(\bf k)$ is defined by $$h(\alpha_0:\cdots :\alpha_n) := \frac{1}{[\bf k:\mathbb Q]}\sum_{\nu \in M_{\bf k}}d_{\nu}\log \max 
\{\vert \alpha_0\vert_{\nu},\ldots,\vert \alpha_n\vert_{\nu}\} \, ,$$ where $\nu$ runs over a complete set $M_{\bf k}$ of non-equivalent places of $\bf k$, $d_{\nu}=[{\bf k}_{\nu}:\mathbb Q_p]$[^1], and where the absolute values $\vert\cdot\vert_{\nu}$ are normalized so that the product formula holds: $$\prod_{\nu \in M_{\bf k}} \vert x\vert_{\nu}^{d_{\nu}} = 1\,, \quad\quad \forall x\not=0\in {\bf k} \, .$$ We also set $h(\alpha):=h(1:\alpha)$ for all $\alpha\in\bf k$, so that $h(0)=0$. We recall that the height of an algebraic number $\alpha$ does not depend on the choice of the number field ${\bf k}$ containing it. Let $\mathcal S$ be a finite set of places of ${\bf k}$ containing the Archimedean ones – that is the places such that $\nu_{\vert \mathbb Q} = \infty$. An element $\alpha \in {\bf k}$ such that $\vert \alpha \vert_\nu \leq 1$ for every $\nu \in M_{\bf k}\setminus \mathcal S$ is called an *$\mathcal S$-integer*. We recall that $\mathcal S$-integers form a ring and that for every $\mathcal S$-integer $\alpha$ one has $$\begin{equation}
\label{eq: heightS}
h(\alpha)=\frac{1}{[\bf k:\mathbb Q]}\sum_{\nu \in \mathcal S}d_{\nu}\log \max 
\{1,\vert \alpha \vert_{\nu}\} \,.
\end{equation}$$

For every $k\geq 0$, we set $A_k(z)=:(a_{i,j}^{(k)}(z))_{1\leq i,j\leq m}$, so that $A(z)=(a_{i,j}^{(1)}(z))_{1\leq i,j\leq m}$.

**Lemma 18**. *Let $\bf k$ denote the number field generated over $\mathbb Q$ by $\alpha$ and the coefficients of the rational functions that form the coordinates of $A(z)$. Then there exists a positive real number $\gamma$ such that for every integers $k$, $i$, and $j$, $k\geq 0$, $1\leq i,j\leq m$, $a_{i,j}^{(k)}(\alpha)$ belongs to $\bf k$ and $h(a_{i,j}^{(k)}(\alpha))\leq \gamma q^k$.*

*Proof.* A straightforward induction using the relation $$\begin{equation}
\label{eq: recAk}
    A_{k+1}(z)=A_k(z)A(z^{q^k})
\end{equation}$$ shows that all the coefficients $a_{i,j}^{(k)}(\alpha)$ belong to $\bf k$.

We first assume that $A(z)$ has coefficients in $\overline{\mathbb Q}[z]$. There exists a finite set of places $\mathcal S$ of $\bf k$ (containing the Archimedean ones) such that all the coefficients of all the coordinates of $A(z)$ and $\alpha$ are $\mathcal S$-integers. Then, it follows from (eq: recAk) that all the numbers $a_{i,j}^{(k)}(\alpha)$ are also $\mathcal S$-integers (since the latter form a ring). Let $\nu$ be an element of $\mathcal S$. There exists a positive real number $\gamma_1(\nu)\geq 1$ that does not depend on $k$ such that $$\begin{equation*}
    \vert a_{i,j}^{(1)}(\alpha^{q^k})\vert_{\nu} \leq e^{\gamma_1(\nu) q^k} \,, \quad\quad \forall k\geq 0\,, 1\leq i,j\leq m\,.
\end{equation*}$$ Set $\gamma_1:=\max\{\gamma_1(\nu) : \nu \in \mathcal S\}$.

Let us prove by induction on $k$ that for all $\nu\in\mathcal S$: $$\begin{equation}
\label{eq: recak}
    \vert a_{i,j}^{(k)}(\alpha) \vert_\nu \leq e^{\gamma_2q^k} \,, \quad\quad \forall k\geq 0, 1\leq i,j\leq m\,,
\end{equation}$$ where $\gamma_2:= \gamma_1 +\log m$. The result is trivial for $k=0$, since $A_0(z)={\rm I}_m$. Let us assume that the result holds for some $k\geq 0$. We infer from (eq: recAk) that $$a_{i,j}^{(k+1)}(\alpha)= \sum_{\ell=1}^ma_{i,\ell}^{(k)}(\alpha)a_{\ell,j}^{(1)}(\alpha^{q^k}) \,.$$ It follows that $$\begin{eqnarray*}
        \vert a_{i,j}^{(k+1)}(\alpha)\vert_{\nu} &\leq& \sum_{\ell=1}^m\vert a_{i,\ell}^{(k)}(\alpha)\vert_\nu\,\vert a_{\ell,j}^{(1)}(\alpha^{q^k})\vert_{\nu}\\
        &\leq & me^{(\gamma_1+\gamma_2)q^k}\\
        &\leq &e^{\gamma_2q^{k+1}}\,.
\end{eqnarray*}$$ This proves (eq: recak). We deduce from (eq: heightS) that $$\begin{eqnarray*}
        h(a_{i,j}^{(k)}(\alpha))&=& \frac{1}{[\bf k: \mathbb Q]}\sum_{\nu\in\mathcal S}d_\nu\log \max\{1, \vert a_{i,j}^{(k)}(\alpha)\vert_{\nu} \}\\
        &\leq & \gamma_3 q^k \,,
\end{eqnarray*}$$ where $\gamma_3:= \frac{\gamma_2}{[\bf k: \mathbb Q]} \sum_{\nu\in\mathcal S}d_\nu$. Taking $\gamma:=\gamma_3$, this proves the lemma when $A(z)$ has polynomial coefficients.

We prove now the general case where the coordinates of $A(z)$ are rational functions. Let $b(z) \in\overline{\mathbb Q}[z]$ denote the least common multiple of the denominators of the coordinates of $A(z)$. Hence the matrix $b(z)A(z)$ has coefficients in $\overline{\mathbb Q}[z]$. For every $k \geq 0$, we set $$\begin{equation}
\label{eq: bk}
    b_k(z):=b(z)b(z^q)\cdots b(z^{q^{k-1}})\, ,
\end{equation}$$ so that $b_0(z)=1$, $b_1(z)=b(z)$, and the matrix $b_k(z)A_k(z)$ has coefficients in $\overline{\mathbb Q}[z]$. It follows from the first part of the proof that the height of the coordinates of the matrix $b_k(\alpha)A_k(\alpha)$ is at most $\gamma_4 q^k$, for some positive real number $\gamma_4$ which does not depend on $k$. Using (eq: height) and (eq: height3), we obtain that $h(b(\alpha^{q^k})) = \mathcal O(q^k)$ as $k$ tends to infinity. By (eq: height), we deduce that there exists a real number $\gamma_5>0$ such that $$h(b_k(\alpha)) \leq \gamma_5q^k, \quad\quad  \forall k\geq 0\,.$$ Finally, (eq: height) implies that $$h(a_{i,j}^{(k)}(\alpha)) \leq (\gamma_4+\gamma_5)q^k$$ and the lemma holds with $\gamma:=\gamma_4+\gamma_5$. ◻

### Kronecker product

For the sake of completeness, we provide a proof of the basic properties that we used about Kronecker product in Section 3.

**Lemma 19**. *The following properties hold.*

1.  *If $A$,$B$, $C$, and $D$ are matrices such that the products $AB$ and $CD$ are well-defined, then $(AB)\otimes(CD)=(A \otimes C)(B \otimes D)$.*

2.  *If $A$ and $B$ are two square matrices respectively of size $m$ and $n$, then $$\det(A\otimes B)=(\det A)^n(\det B)^m\,.$$ In particular, if $A$ is a square matrix of size $m$ and $d\geq 1$ is an integer, then $$\det A^{\otimes d} = (\det A)^{md}\, .$$*

*Proof.* Let us first prove (i). Set $A:=(a_{i,j})_{i,j}$ and $B:=(b_{j,k})_{j,k}$. Then we have the block matrix decompositions $$A\otimes C = (a_{i,j}C)_{i,j}, \ \text{ and } \ B\otimes D = (b_{j,k}D)_{j,k}\,.$$ According to this block decomposition, the $(i,k)$th block of $(A \otimes C)(B \otimes D)$ is $$\sum_j a_{i,j}b_{j,k}CD\, .$$ In the mean time, $AB=(\sum_j a_{i,j}b_{j,k})_{i,k}$ and thus, the $(i,k)$th block of $(AB)\otimes(CD)$ is precisely $\sum_j a_{i,j}b_{j,k}CD$.

Now, let us prove (ii). Consider the matrix $A \otimes {\rm I}_n$. After a suitable permutation of the rows and the columns, one obtains the matrix ${\rm I}_n \otimes A$, which is a block diagonal matrix. Hence $$\det(A \otimes {\rm I}_n)=\det({\rm I}_n \otimes A) = (\det A)^n\,.$$ Similarly, $\det({\rm I}_m \otimes B)= (\det B)^m$. We infer from (i) that $$A\otimes B= (A{\rm I}_m)\otimes({\rm I}_nB)=(A \otimes {\rm I}_n)({\rm I}_m \otimes B)\, .$$ Hence $$\begin{equation*}
    \det (A\otimes B) = \det({\rm I}_n \otimes A)\det({\rm I}_m \otimes B)=(\det A)^n(\det B)^m
\end{equation*}$$ as wanted. The last property follows now by induction on $d$. ◻

### Hilbert’s theorem about transcendence degree

In Section 3, we use a result of Hilbert to deduce Theorem 1 from Theorem 2. Let $\mathbb K$ be a field, $\mathbb L$ be a field extension of $\mathbb K$, $\xi_1,\ldots,\xi_m \in \mathbb L$, and $\varphi(d)$ denote the dimension of the $\mathbb K$-vector space formed by the polynomials in $\xi_1,\ldots,\xi_m$ of total degree at most $d$. Hilbert’s theorem states that $\varphi(d)$ is a polynomial with degree $t:={\rm tr.deg}_{\mathbb K}(\xi_1,\ldots,\xi_m)$ for all $d$ large enough. As mentionned in Remark 16, we do not need the full strength of Hilbert’s theorem. The following elementary lemma is indeed sufficient to deduce Theorem 1.

**Lemma 20**. *We continue with the notation above. There exist two positive real numbers $\gamma_1$ and $\gamma_2$ that does not depend on $d$ and such that $$\gamma_1 d^{t} \leq \varphi(d) \leq \gamma_2 d^t,\quad \forall d\geq 1 \,.$$*

*Proof.* Suppose first that $t=0$. Then, $\mathbb K(\xi_1,\ldots,\xi_m)$ is a finitely generated extension of $\mathbb K$ which is algebraic over $\mathbb K$. It follows that it has finite degree, say $\delta$, over $\mathbb K$. Then, for any $d$, $$1 \leq \varphi(d) \leq \delta\,.$$ Taking $\gamma_1=1$ and $\gamma_2=\delta$, this proves the lemma when $t=0$. Suppose now that $t \geq 1$. Without any loss of generality, we can assume that $\xi_1,\ldots,\xi_t$ are algebraically independent over $\mathbb K$.

We first prove the lower bound. By assumption, all the monomials in $\xi_1,\ldots,\xi_t$ are linearly independent over $\mathbb K$. Since there are $\binom{d+t}{t}$ distinct monomials in $\xi_1,\ldots,\xi_t$ of degree at most $d$, we obtain that $$\varphi(d) \geq \binom{d+t}{t} \geq \frac{d^t}{t!}\,\cdot$$ Taking $\gamma_1 = (t!)^{-1}$, we obtain the expected lower bound.

Now, let us prove the upper bound by induction on $m\geq t$, the integer $t$ being fixed. Suppose that $m=t$, then $$\varphi(d)=\binom{d+t}{t} \leq (t+1)d^t\, .$$ We assume now that $m>t$ and that the upper bound holds when considering $m-1$ elements in $\mathbb L$. By assumption, $\xi_m$ is algebraic over $\mathbb K(\xi_1,\ldots,\xi_{m-1})$. We first prove the case where $\xi_m$ is integer over $\mathbb K[\xi_1,\ldots,\xi_{m-1}]$. In that case, there exist an integer $\delta \geq 1$ and polynomials $P_{0},\ldots,P_{\delta-1} \in \mathbb K[X_1,\ldots,X_{m-1}]$ such that $$\xi_m^\delta =\sum_{i=0}^{\delta - 1} P_i(\xi_1,\ldots,\xi_{m-1})\xi_m^i\, .$$ Let $d_0$ denote the maximum of the degree of $P_0,\ldots,P_{\delta-1}$. Let $d \geq \delta$, then any polynomial of degree at most $d$ in $\xi_1,\ldots,\xi_m$ can be decomposed as $$Q_0(\xi_1,\ldots,\xi_{m-1})+Q_1(\xi_1,\ldots,\xi_{m-1})\xi_m+\cdots+Q_{\delta-1}(\xi_1,\ldots,\xi_{m-1})\xi_m^{\delta-1}\, ,$$ where $Q_1,\ldots,Q_{\delta-1}$ are polynomials of degree at most $(1+d_0)d$. By induction, there exists a positive number $\gamma$ such that there are at most $$\gamma ((1+d_0)d)^t$$ linearly independent polynomials in $\xi_1,\ldots,\xi_{m-1}$ whose degree is at most $(1+d_0)d$. Setting $\gamma_2:=\delta \gamma (1+d_0)^t$, we obtain the expected upper bound when $\xi_m$ is integer over $\mathbb K[\xi_1,\ldots,\xi_{m-1}]$.

In the general case, there exists a polynomial $p \in \mathbb K[X_1,\ldots,X_{m-1}]$ such that $p(\xi_1,\ldots,\xi_{m-1})\xi_m$ is integer over $\mathbb K[\xi_1,\ldots,\xi_{m-1}]$. Let $d_1$ denote the degree of $p$. Then the multiplication by $p(\xi_1,\ldots,\xi_{m-1})^d$ induces an injection between the vector space of polynomials of degree at most $d$ in $\xi_1,\ldots,\xi_m$ and the vector space of polynomials of degree at most $d(d_1+1)$ in $\xi_1,\ldots,\xi_{m-1},p(\xi_1,\ldots,\xi_{m-1})\xi_m$. The dimension of the latter is at most $$\gamma(d_1+1)^t d^t$$ for some $\gamma>0$, since $p(\xi_1,\ldots,\xi_{m-1})\xi_m$ is integer over $\mathbb K[\xi_1,\ldots,\xi_{m-1}]$. Setting $\gamma_2:= \gamma(d_1+1)^t$, we obtain the expected upper bound. ◻

## References

**[1]** B. Adamczewski et C. Faverjon, *Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques*, Proc. London Math. Soc. **115** (2017), 55–90.

**[2]** B. Adamczewski et C. Faverjon, *Méthode de Mahler, transcendance et relations linéaires: aspects effectifs*, J. Théor. Nombres Bordeaux **30** (2018), 557–573.

**[3]** B. Adamczewski and C. Faverjon, *Mahler’s method in several variables and finite automata*, preprint 2020, arXiv:2012.08283 \[math.NT\], 52 pp.

**[4]** B. Adamczewski et C. Faverjon, *A new proof of Nishioka’s theorem in Mahler’s method*, preprint 2022, arXiv: \[math.NT\], 27 pp.

**[5]** Y. André, *Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité*, Annals of Math. **151** (2000), 705–740.

**[6]** Y. André, *Séries Gevrey de type arithmétique II. Transcendance sans transcendance*, Annals of Math. **151** (2000), 741–756.

**[7]** Y. André, *Solution algebras of differential equations and quasi-homogeneous varieties$:$ a new differential Galois correspondence*, Ann. Sci. Éc. Norm. Supér. **47** (2014), 449–467.

**[8]** F. Beukers, *A refined version of the Siegel–Shidlovskii theorem*, Annals of Math. **163** (2006), 369–379.

**[9]** P. Dumas, Récurrences mahlériennes, suites automatiques, études asymptotiques, Thèse de doctorat, Université de Bordeaux I, Talence, 1993.

**[10]** N. I. Fel’dman and Yu. V. Nesterenko, Transcendental numbers. Number theory IV, *Encyclopaedia Math. Sci.* **44**, Springer, Berlin, 1998.

**[11]** G. Fernandes, *Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka*, Ann. Inst. Fourier (Grenoble) **68** (2018), 2553–2580.

**[12]** R. A. Horn and C. R. Johnson, Topics in matrix analysis, Cambridge University Press, Cambridge, 1994.

**[13]** K. K. Kubota, *On the algebraic independence of holomorphic solutions of certain functional equations and their values*, Math. Ann. **227** (1977), 9–50.

**[14]** S. Lang, Algebra, revised third edition, *Graduate Texts in Mathematics* **211**, Springer-Verlag, New York, 2002.

**[15]** J. H. Loxton and A. J. van der Poorten, *Arithmetic properties of the solutions of a class of functional equations*, J. reine angew. Math. **330** (1982), 159–172.

**[16]** K. Mahler, *Arithmetische Eigenschaften einer Klasse transzendental-transzendente Funktionen*, Math. Z. **32** (1930), 545–585.

**[17]** L. Naguy and T. Szamuely, *A general theory of André’s solution algebras*, Ann. Inst. Fourier (Grenoble) **70** (2020), 2003–2129.

**[18]** Yu. V. Nesterenko, *Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers* (Russian), Izv. Akad. Nauk SSSR Ser. Mat. **41** (1977), 253–284, 477.

**[19]** Ku. Nishioka, *New approach in Mahler’s method*, J. reine angew. Math. **407** (1990), 202–219.

**[20]** Ku. Nishioka, *Algebraic independence by Mahler’s method and S-unit equations*, Compos. Math. **92** (1994), 87–110.

**[21]** Ku. Nishioka, *Algebraic independence of Mahler functions and their values*, Tohoku Math. J. **48** (1996), 51–70.

**[22]** P. Philippon, *Groupes de Galois et nombres automatiques*, J. Lond. Math. Soc. **92** (2015), 596–614.

**[23]** P. Philippon, *Critères pour l’indépendance algébrique*, Publ. Math. Inst. Hautes Études Sci. **64** (1986), 5–52.

**[24]** B. Randé, Équations fonctionnelles de Mahler et applications aux suites $p$-régulières, Thèse de doctorat, Université de Bordeaux I, Talence, 1992.

**[25]** A. B. Shidlovskii, Transcendental numbers, *De Gruyter Studies in Mathematics* **12**, Walter de Gruyter & Co., Berlin, 1989.

**[26]** M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential function in several variables, *Grundlehren der Mathematischen Wissenschaften* **326**, Springer-Verlag, Berlin, 2000.

**[27]** O. Zariski and P. Samuel, Commutative algebra II, *Graduate Texts in Math.* **29** Springer-Verlag, New York-Heidelberg, 1975.

[^1]: Here we let ${\bf k}_{\nu}$ denote the completion of ${\bf k}$ with respect to $\nu$ and $\nu\vert_{\mathbb Q}=p$, with the convention that if $\nu\vert_{\mathbb Q}=\infty$ then $\mathbb Q_p=\mathbb R$ and ${\bf k}_{\nu}$ is either $\mathbb R$ if the place is real or $\mathbb C$ if the place is complex.
