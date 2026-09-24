# Expansion in $SL_{d}({\bf Z}/q{\bf Z})$, $q$ arbitrary

Jean Bourgain  Péter P. Varjú

## Abstract

Let $S$ be a fixed finite symmetric subset of $SL_{d}({\bf Z})$, and assume that it generates a Zariski-dense subgroup $G$. We show that the Cayley graphs of $\pi_{q}(G)$ with respect to the generating set $\pi_{q}(S)$ form a family of expanders, where $\pi_{q}$ is the projection map ${\bf Z}\to{\bf Z}/q{\bf Z}$.

## 1 Introduction

Let $\mathcal{G}$ be a graph, and for a set of vertices $X\subset V(\mathcal{G})$, denote by $\partial X$ the set of edges that connect a vertex in $X$ to one in $V(\mathcal{G})\backslash X$. Define

$$c(\mathcal{G})=\min_{X\subset V(\mathcal{G}),\;\;|X|\leq|V(\mathcal{G})|/2}\frac{|\partial X|}{|X|},$$

where $|X|$ denotes the cardinality of the set $X$. A family of graphs is called a family of expanders, if $c(\mathcal{G})$ is bounded away from zero for graphs $\mathcal{G}$ that belong to the family. Expanders have a wide range of applications in computer science (see e.g. Hoory, Linial and Widgerson [19] for a recent survey on expanders) and recently they found remarkable applications in pure mathematics as well (see Bourgain, Gamburd and Sarnak [7] and Long, Lubotzky and Reid [22]). For further motivation, we refer to these papers.

Let $G$ be a group and let $S\subset G$ be a symmetric (i.e. closed for taking inverses) set of generators. The Cayley graph $\mathcal{G}(G,S)$ of $G$ with respect to the generating set $S$ is defined to be the graph whose vertex set is $G$, and in which two vertices $x,y\in G$ are connected exactly if $y\in Sx$. Let $q$ be a positive integer, and denote by $\pi_{q}:{\bf Z}\to{\bf Z}/q{\bf Z}$ the residue map. $\pi_{q}$ induces maps in a natural way in various contexts, we always denote these maps by $\pi_{q}$. Consider a fixed symmetric $S\subset SL_{d}({\bf Z})$ and assume that it generates a group $G$ which is Zariski-dense in $SL_{d}$. The purpose of this paper is to show that for any such fixed set $S$ and for $q$ running through the integers, the family of Cayley graphs $\mathcal{G}(SL_{d}({\bf Z}/q{\bf Z}),\pi_{q}(S))$ is an expander family. More precisely we prove

**Theorem 1.** Let $S\subset SL_{d}({\bf Z})$ be finite and symmetric. Assume that $S$ generates a subgroup $G<SL_{d}({\bf Z})$ which is Zariski dense in $SL_{d}$.

Then $\mathcal{G}(\pi_{q}(G),\pi_{q}(S))$ form a family of expanders, when $S$ is fixed and $q$ runs through the integers. Moreover, there is an integer $q_{0}$ such that $\pi_{q}(G)=SL_{d}({\bf Z}/q{\bf Z})$ if $q$ is prime to $q_{0}$.

We remark that if $G$ is not Zariski dense, then $\pi_{q}(S)$ does not generate $SL_{d}({\bf Z}/q{\bf Z})$ for any $q$. Several papers are devoted to the study of this problem, see [4]–[7], [28], each obtaining the above statement in some special cases. More precisely, [4] established the case when $d=2$ and $q$ is prime, [5]–[6] deals with moduli $q=p^{m}$ the powers of fixed prime $p$, and [7] settled the case when $d=2$ and $q$ is square-free. In [28] the statement was proved for any $d$ when $q$ restricted to the set of square-free integers under the assumption that there is a $\delta>0$ depending on $d$ such that for any prime $p$ and for any generating set $A\subset SL_{d}({\bf Z}/p{\bf Z})$, we have

$$|A.A.A|\geq\min\{|A|^{1+\delta},SL_{d}({\bf Z}/p{\bf Z})\}. \tag{1}$$

Here, and everywhere in this paper we write $A.B$ for the set of all products $gh$ where $g\in A$ and $h\in B$. Helfgott proved (1) first for $d=2$ [16, Key Proposition] and later for $d=3$ [17, Main Theorem]. Very recently Breuillard, Green and Tao; and Pyber and Szabó obtained this result in great generality, in particular for arbitrary $d$. For further details we refer to the papers [9] and [24]. Therefore combining the result of [9] or [24] with [28], we now have unconditionally the following

**Theorem A (Breuillard-Green-Tao;Pyber-Szabó;Varjú).** Let $S\subset SL_{d}({\bf Z})$ be finite and symmetric. Assume that $S$ generates a subgroup $G<SL_{d}({\bf Z})$ which is Zariski dense in $SL_{d}$.

Then there is an integer $q_{0}$ such that $\mathcal{G}(SL_{d}({\bf Z}/q{\bf Z}),\pi_{q}(S))$ form a family of expanders when $S$ is fixed and $q$ ranges over square-free integers prime to $q_{0}$.

We are going to use the above theorem as a black box in our proof as well as the following result. Consider a group $G<SL_{d}({\bf R})$. We say that it is strongly irreducible, if any subspace of ${\bf R}^{d}$ which is invariant under some finite index subgroup of $G$ is either of dimension $0$ or $d$. We say that $G$ is proximal if there is an element $g\in G$ with a unique eigenvalue of maximal modulus, and this eigenvalue is of multiplicity one. If $G<SL_{d}({\bf Z})$, then we can study its action on the torus ${\bf R}^{d}/{\bf Z}^{d}$. Bourgain, Furman, Lindenstrauss and Moses [3] proved a strong quantitative estimate about the equidistribution of orbits of this action.

**Theorem B (Bourgain, Furman, Lindenstrauss, Moses).** Let $G<SL_{d}({\bf Z})$ be strongly irreducible and proximal, and let $\nu$ be a probability measure supported on a finite set of generators of $G$.

Then for any $0<\lambda<\lambda_{1}(\nu)$ there is a constant $C=C(\nu,\lambda)$ so that if for some $a\in{\bf R}^{d}/{\bf Z}^{d}$ and $b\in{\bf Z}^{d}\backslash\{0\}$, we have

$$\int_{g}e(\langle ga,b\rangle)d\nu^{(l)}(g)>t>0,\quad{\rm with}\quad l>C\log(2\|b\|/t),$$

then $a$ admits a rational approximation

$$\|a-p/q\|<e^{-\lambda l}\quad{\rm with}\quad|q|<(2\|b\|/t)^{C}.$$

Here $\nu^{(l)}$ denotes the $l$-fold convolution of the measure $\nu$, and $e(x)$ is the usual shorthand for the function $e^{2\pi ix}$.

We point out that our argument is independent of the papers [5]–[6], hence we give an alternative proof for the case when the moduli $q=p^{m}$ are the powers of a fixed prime. We also remark that in a subsequent paper of Salehi Golsefidy and the second author [25], Theorem A will be generalized to the case when $G$ is not Zariski dense, but the connected component of its Zariski closure is perfect. The only difficulty which prevents us from relaxing the requirement of Zariski density in Theorem 1 is that the adjoint representation, for which we apply Theorem B, is neither irreducible nor proximal in general. It is an open problem if the Cayley graphs of $SL_{n}({\bf Z}/q{\bf Z})$ form an expander family when the generators are arbitrary, not necessarily the projections of a fixed subset of $SL_{n}({\bf Z})$. A partial result in this direction is given in [8]. Expanding properties of groups of Lie type with respect to random generators are studied in [10]–[11].

## 2 Notation and outline of the proof

We introduce some notation that will be used throughout the paper. We use Vinogradov’s notation $x\ll y$ as a shorthand for $|x|<Cy$ with some constant $C$. Let $G$ be a discrete group. The unit element of any multiplicatively written group is denoted by 1. For given subsets $A$ and $B$, we denote their product-set by

$$A.B=\{gh\;\vrule\;g\in A,h\in B\},$$

while the $k$-fold iterated product-set of $A$ is denoted by $\prod_{k}A$. We write $\widetilde{A}$ for the set of inverses of all elements of $A$. We say that $A$ is symmetric if $A=\widetilde{A}$. The number of elements of a set $A$ is denoted by $|A|$. The index of a subgroup $H$ of $G$ is denoted by $[G:H]$. Occasionally (especially when a ring structure is present) we write groups additively, then we write

$$A+B=\{g+h\;\vrule\;g\in A,h\in B\}$$

for the sum-set of $A$ and $B$, $\sum_{k}A$ for the $k$-fold iterated sum-set of $A$ and 0 for the unit element.

If $\mu$ and $\nu$ are complex valued functions on $G$, we define their convolution by

$$(\mu*\nu)(g)=\sum_{h\in G}\mu(gh^{-1})\nu(h),$$

and we define $\widetilde{\mu}$ by the formula

$$\widetilde{\mu}(g)=\mu(g^{-1}).$$

We write $\mu^{(k)}$ for the $k$-fold convolution of $\mu$ with itself. As measures and functions are essentially the same on discrete sets, we use these notions interchangeably, we will also use the notation

$$\mu(A)=\sum_{g\in A}\mu(g).$$

A probability measure is a nonnegative measure with total mass 1. Finally, the normalized counting measure on a finite set $A$ is the probability measure

$$\chi_{A}(B)=\frac{|A\cap B|}{|A|}.$$

We write $\Gamma=SL_{d}({\bf Z})$ and denote by $\Gamma_{q}$ the kernel of $\pi_{q}:SL_{d}({\bf Z})\to SL_{d}({\bf Z}/q{\bf Z})$

The proof of Theorem 1 follows the same lines as in any of the papers [4]–[7], [28]. This approach goes back to Sarnak and Xue [26]; and Bourgain and Gamburd [4]. The new ingredient is the following

**Proposition 2.** Let $S\subset\Gamma$ be symmetric, and assume that it generates a group $G$ which is Zariski-dense in $SL_{d}$. Then for any $\varepsilon>0$ there is a $\delta>0$ such that the following hold. If $A\subset\Gamma$ is symmetric and $Q$ and $l$ are integers satisfying

$$\chi_{S}^{(l)}(A)>Q^{-\delta},\quad l>\delta^{-1}\log Q\quad{\rm and}\quad|\pi_{Q}(A)|<|\Gamma/\Gamma_{Q}|^{1-\varepsilon}, \tag{2}$$

then $|A.A.A|>|A|^{1+\delta}$.

For the reader’s convenience we include an outline how Proposition 2 implies Theorem 1. More details can be found in any of the papers [4]–[7], [28], in particular see sections 3.1 and 5 in [28]. One ingredient is [28, Lemma 15] that we recall now, because it will be also used later. It is based on the non-commutative version of the Balog–Szemerédi–Gowers theorem, and is essentially contained in [4].

**Lemma C (Bourgain, Gamburd).** Let $\mu$ and $\nu$ be two probability measures on an arbitrary group $G$ and let $K>2$ be a number. If

$$\|\mu*\nu\|_{2}>\frac{\|\mu\|_{2}^{1/2}\|\nu\|_{2}^{1/2}}{K}$$

then there is a symmetric set $S\subset G$ with

$$\frac{1}{K^{R}\|\mu\|_{2}^{2}}\ll|S|\ll\frac{K^{R}}{\|\mu\|_{2}^{2}},$$

$$|{\textstyle\prod_{3}S}|\ll K^{R}|S|\quad{\rm and}$$

$$\min_{g\in S}\left(\widetilde{\mu}*\mu\right)(g)\gg\frac{1}{K^{R}|S|},$$

where $R$ and the implied constants are absolute.

*Proof of Theorem 1.* First we note that by the Tits alternative [27, Theorem 3], there is a free subgroup $G^{\prime}<G$ that is Zariski dense in $SL_{d}$. In light of [19, Claim 11.19], it is enough to prove the theorem for any set of generators of $G^{\prime}$, in particular we can assume that $S$ generates a free group.

Denote by $T=T_{q}$ the convolution operator by $\chi_{\pi_{q}(S)}$ in the regular representation of $\Gamma/\Gamma_{q}$. I.e. we write $T(\mu)=\chi_{\pi_{q}(S)}*\mu$ for $\mu\in l^{2}(\Gamma/\Gamma_{q})$. We will show that there are constants $c<1$ and $C\geq 1$ independent of $q$ such that $T$ has at most $C$ eigenvalues larger than $c$. If $\mu\in l^{2}(\Gamma/\Gamma_{q})$ is constant on cosets of $G/(G\cap\Gamma_{q})$, then $T(\mu)=\mu$, hence $[\Gamma/\Gamma_{q}:G/(G\cap\Gamma_{q})]<C$. Consider $\Gamma/\Gamma_{q_{1}\cdots q_{k}}$ for such relatively prime integers $q_{i}$ for which $[\Gamma/\Gamma_{q_{i}}:G/(G\cap\Gamma_{q_{i}})]>1$. Our claim implies $k<C$, so if $q_{0}$ is the product of a maximal family of such $q_{i}$, then $\pi_{q}(S)$ indeed generates $\Gamma/\Gamma_{q}$ when $q$ is prime to $q_{0}$. Moreover, consider the subspace $l^{2}_{0}(G/(G\cap\Gamma_{q}))\subset l^{2}(\Gamma/\Gamma_{q})$, i.e. the space of functions supported on $G/(G\cap\Gamma_{q})$ with integral 0. This space is invariant for $T$ and by a result of Dodziuk [13]; Alon [1]; and Alon and Milman [2] (see also [19, Theorem 2.4]) $\mathcal{G}(G/(G\cap\Gamma_{q}),\pi_{q}(S))$ is a family of expanders if and only if we have $\lambda<c<1$ for all eigenvalues of $T$ on $l^{2}_{0}(G/(G\cap\Gamma_{q}))\subset l^{2}(\Gamma/\Gamma_{q})$ for some constant $c$ independent of $q$. This follow from our claim, since all eigenvalues of $T_{q_{1}}$ is an eigenvalue of $T_{q_{2}}$ when $q_{1}|q_{2}$, and the second eigenvalue of a connected graph is less than 1.

Consider an eigenvalue $\lambda$ of $T$, and let $\mu$ be a corresponding eigenfunction. Consider the irreducible representations of $\Gamma/\Gamma_{q}$; these are subspaces of $l^{2}(\Gamma/\Gamma_{q})$ invariant under $T$. We can assume that the irreducible representation $\rho$ that contains $\mu$ is faithful, otherwise we can consider the quotient by the kernel, and we can replace $q$ by a smaller integer. By [5, Lemma 7.1] any faithful representation of $SL_{2}({\bf Z}/q{\bf Z})$ is of dimension at least $q/3$. Considering the restriction of a faithful representation of $\Gamma/\Gamma_{q}$ to an appropriate subgroup isomorphic to $SL_{2}({\bf Z}/q{\bf Z})$, we can get the same bound. This in turn implies that the multiplicity of $\lambda$ in $T$ is at least $q/3$, since the regular representation $l^{2}(\Gamma/\Gamma_{q})$ contains $\dim(\rho)$ irreducible components isomorphic to $\rho$.

Using this bound for the multiplicity, we can bound $\lambda^{(2l)}$ by computing the trace of $T^{2l}$ in the standard basis:

$$\lambda^{2l}\leq\frac{3}{q}{\rm Tr}(T^{2l})=\frac{3}{q}|\Gamma/\Gamma_{q}|\|\pi_{q}[\chi_{S}^{(l)}]\|_{2}^{2},$$

where $\|\cdot\|_{2}$ denotes the $l^{2}$ norm over the finite set $\Gamma/\Gamma_{q}$. This proves the theorem, if we can show that

$$\|\pi_{q}[\chi_{S}^{(l)}]\|_{2}\ll|\Gamma/\Gamma_{q}|^{-1/2+1/10d^{2}}$$

for some $l\ll\log q$. For this, we first note that there is an integer $l_{0}\geq c_{0}\log q$ (if $q$ is large enough) such that all entries of all elements of $\prod_{2l_{0}}S$ is less then $q$. Then for $g\in\prod_{2l_{0}}S$, $\pi_{q}(g)=1$ implies $g=1$. By Kesten’s bound [20] we get

$$\pi_{q}[\chi_{S}^{(2l_{0})}](1)\leq\left(\frac{4|S|-4}{|S|^{2}}\right)^{l_{0}}. \tag{3}$$

This in turn implies

$$\|\pi_{q}[\chi_{S}^{(2l_{0})}]\|_{2}\ll|\Gamma/\Gamma_{q}|^{\varepsilon}$$

for some $\varepsilon>0$ depending on $c_{0}$ and $|S|$. Next we claim that there is a $\delta=\delta(\varepsilon)>0$ such that if

$$\|\pi_{q}[\chi_{S}^{(2l)}]\|_{2}>|\Gamma/\Gamma_{q}|^{-1/2+1/10d^{2}},$$

with $l>\delta^{-1}\log q$ then

$$\|\pi_{q}[\chi_{S}^{(4l)}]\|_{2}<\|\pi_{q}[\chi_{S}^{(2l)}]\|_{2}^{1+\delta}. \tag{4}$$

Applying this repeatedly we can get the theorem.

Assume to the contrary that $(\ref{eq_flatening})$ does not hold. Then using Lemma C, we get that there is a symmetric set $A\subset\Gamma$ with

$$\chi_{S}^{(4l)}(A)>q^{-\delta_{2}}\quad{\rm and}\quad|\pi_{q}(A)|<|\Gamma/\Gamma_{q}|^{1-1/10d^{2}}$$

and $|A.A.A|<|A|^{1+\delta_{2}}$, where we can make $\delta_{2}$ arbitrarily small if the $\delta$ for which (4) does not hold is small enough. This contradicts to Proposition 2. ∎

The rest of the paper is devoted to the proof of Proposition 2. From now on $S$, $A$, $Q$, $l$, and $\varepsilon$ will be fixed and we assume that they satisfy the hypothesis of the proposition. We also assume that $\delta$ is sufficiently small, and it will depend on $S$ and $\varepsilon$. We aim to prove that

$$|\pi_{Q}(A.A\ldots A)|\geq|\Gamma/\Gamma_{Q}|^{1-\varepsilon/2},$$

where the number of factors in the product set $A.A\ldots A$ is bounded by a constant depending on $S$ and $\varepsilon$. This proves the proposition, since by [16, Lemma 2.2] we have

$$|\textstyle\prod_{l}A|<\left(\frac{|A.A.A|}{|A|}\right)^{l-2}|A|. \tag{5}$$

There are some key properties of the groups $\Gamma/\Gamma_{Q}$ that we will use in several places in the paper. These were also exploited in the papers [4], [5], [12] and [14]. For on integer $q$, denote by $\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$ the $d\times d$ matrices with trace 0 and entries in ${\bf Z}/q{\bf Z}$, and we write $[u,v]=uv-vu$ for the Lie-bracket of $u,v\in\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$. For $g\in\Gamma$ and integers $q_{1}|q_{2}$, write

$$\Psi_{q_{1}}^{q_{2}}(g)=\pi_{q_{2}/q_{1}}\left(\frac{g-1}{q_{1}}\right).$$

It is an easy calculation to check that if $q_{2}|q_{1}^{2}$, then

$$\Psi_{q_{1}}^{q_{2}}:\Gamma_{q_{1}}/\Gamma_{q_{2}}\to\mathfrak{sl}_{d}({\bf Z}/(q_{2}/q_{1}){\bf Z})$$

is a bijection and satisfies the following identities:

$$\begin{align*}\Psi_{q_{1}}^{q_{2}}(xy)=\Psi_{q_{1}}^{q_{2}}(x)+\Psi_{q_{1}}^{q_{2}}(y), \tag{6}\\ \Psi_{q_{1}}^{q_{2}}(gxg^{-1})=\pi_{q_{2}/q_{1}}(g)\Psi_{q_{1}}^{q_{2}}(x)\pi_{q_{2}/q_{1}}(g^{-1}), \tag{7}\end{align*}$$

for integers $q_{1}|q_{2}|q_{1}^{2}$, $x,y\in\Gamma_{q_{1}}$ and $g\in\Gamma$, furthermore

$$\Psi_{q_{1}q_{2}}^{q_{1}q_{2}q_{3}}(xyx^{-1}y^{-1})=[\Psi_{q_{1}}^{q_{1}q_{3}}(x),\Psi_{q_{2}}^{q_{2}q_{3}}(y)], \tag{8}$$

for integers $q_{1},q_{2},q_{3}$ with $q_{3}|q_{1}$ and $q_{3}|q_{2}$ and for $x\in\Gamma_{q_{1}}$ and $y\in\Gamma_{q_{2}}$.

We introduce some further notation that will be used henceforth. Write

$$Q=\prod_{p|Q}p^{m_{p}}$$

for the factorization of $Q$. If $q|Q$ and $p|q$ is a prime, we write

$$E_{p}(q)=\max_{m:p^{m}|q}\frac{m}{m_{p}}\quad{\rm and}\quad w(q)=\sum_{p|q}m_{p}\log p.$$

Intuitively, $w(q)$ measures, ”how large piece” of $Q$ we can recover from $q$ by taking a sufficiently high power of it. Finally if $a$ is an integer, or more generally a vector or matrix with integral entries, then we write $q\|a$ if $q|a$ and $pq\nmid a$ for any prime $p|q$.

## 3 Primes with small exponents

In this section we prove Proposition 2 in the case, when the exponents of the prime factors of $Q$ are bounded. Set

$$Q_{s}=\prod_{p|Q:m_{p}\leq L}p,$$

where $L$ is an integer whose value will be set later depending on $\varepsilon,S$ and $Q$, but it can be bounded by a constant depending on $\varepsilon$ and $S$ only. We prove

**Proposition 3.** Let $S\subset\Gamma$ be symmetric, and assume that it generates a group $G$ which is Zariski-dense in $SL_{d}$. Then for any $\varepsilon_{1}>0$ there is a $\delta_{1}>0$ such that the following hold. If $A\subset\Gamma$ is symmetric and $Q$ and $l$ are sufficiently large integers satisfying

$$\chi_{S}^{(l)}(A)>Q^{-\delta_{1}}\quad{\rm and}\quad l>\delta_{1}^{-1}\log Q$$

then there is an integer $q_{0}<Q^{\varepsilon_{1}}$ such that

$$(\textstyle\prod_{C(d,L)}A).\Gamma_{Q_{s}^{L}}\supset\Gamma_{q_{0}^{L}}$$

holds for any integer $L$.

In this section we assume that any prime divisor of $Q_{s}$ is larger than a sufficiently large constant. The general case follow from this, if we make $q_{0}$ bigger. This proposition can be quite easily deduced from Theorem A, but we also need two Lemmata about the groups $\Gamma/\Gamma_{p^{2}}$.

**Lemma 4.** Let $p$ be a prime, $\psi:\Gamma/\Gamma_{p}\to\Gamma/\Gamma_{p^{2}}$ be any function such that $\pi_{p}\circ\psi=Id$. Choose two elements $x,y\in\Gamma/\Gamma_{p}$ at random independently with uniform distribution. Then the probability of $\psi(xy)=\psi(x)\psi(y)$ is less than $p^{-c}$ for some absolute constant $c>0$.

*Proof.* Assume that the Lemma fails for some $c>0$. We will get a contradiction if $c$ is small enough. Denote by $\nu$ the push-forward of $\chi_{\Gamma/\Gamma_{p}}$ by $\psi$. Then $\nu*\nu({\rm supp}\,\nu)\geq p^{-c}$. Hence

$$\|\nu*\nu\|_{2}>p^{-c}|\Gamma/\Gamma_{p}|^{-1/2}=p^{-c}\|\nu\|_{2}.$$

By Lemma C, there is a symmetric $S\subset\Gamma/\Gamma_{p^{2}}$ such that $|S|<p^{Rc}|\Gamma/\Gamma_{p}|$, $\widetilde{\nu}*\nu(S)>p^{-Rc}$ and $|S.S.S|<p^{Rc}|S|$. Since $\pi_{p}(\widetilde{\nu}*\nu)$ is the normalized counting measure on $\Gamma/\Gamma_{p}$, we get $|\pi_{p}(S)|>p^{-Rc}|\Gamma/\Gamma_{p}|$. Any nontrivial representation of $\Gamma/\Gamma_{p}$ is of dimension at least $p/3$, hence by a theorem of Gowers (see also [23, Corollary 1]) we have $\pi_{p}(S.S.S)=\Gamma/\Gamma_{p}$. Since there is no subgroup of $\Gamma/\Gamma_{p^{2}}$ which is isomorphic to $\Gamma/\Gamma_{p}$, there is an element $x_{0}\in(\prod_{9}S)\cap\Gamma_{p}\backslash\Gamma_{p^{2}}$. The stabilizer of $\Psi_{p}^{p^{2}}(x_{0})$ in $\Gamma/\Gamma_{p}$ acting by conjugation on $\mathfrak{sl}_{d}({\bf Z}/p{\bf Z})$ is a proper subgroup, hence is of index at least $p/3$. This shows using (7) that

$$|(\textstyle\prod_{15}S)\cap\Gamma_{p}|\geq|\{gx_{0}g^{-1}:g\in S.S.S\}|>p/3$$

and $|\prod_{18}S|>p|\Gamma/\Gamma_{p}|/3$. If $c$ is sufficiently small, then in light of (5), this contradicts to $|S.S.S|<p^{Rc}|S|$ and $|S|<p^{Rc}|\Gamma/\Gamma_{p}|$. ∎

Some ideas of the proof of the following lemma is taken from [12].

**Lemma 5.** Let $p$ be a prime which is larger than a constant depending on $d$, and let $x\in\mathfrak{sl}_{d}({\bf Z}/p{\bf Z})$ be nonzero. Then

$$\textstyle\sum_{100d^{2}}\{gxg^{-1},-gxg^{-1}:g\in\Gamma/\Gamma_{p}\}=\mathfrak{sl}_{d}({\bf Z}/p{\bf Z}).$$

*Proof.* In this proof we use some special notation that we do not need elsewhere. We write ${\bf F}_{p}={\bf Z}/p{\bf Z}$. If $x$ is a $d\times d$ matrix, we write $x(i,j)$ for its $(i,j)$’th entry, and we write ${\rm diag}(x)$ for the vector formed from the diagonal elements of $x$. If $\alpha_{1},\ldots\alpha_{d}\in{\bf F}_{p}$, then we write ${\rm diag}(\alpha_{1},\ldots,\alpha_{d})$ for diagonal $d\times d$ matrix containing $\alpha_{1},\ldots,\alpha_{d}$ in the diagonal. We write

$$\{\ldots\}=\{gxg^{-1},-gxg^{-1}:g\in\Gamma/\Gamma_{p}\}$$

Note that $\sum_{k}\{\ldots\}$ is closed under conjugation by elements of $\Gamma/\Gamma_{p}$ for any $k$. Finally, we write $E_{i,j}$ for the matrix whose $(i,j)$’th entry is 1 and the rest is 0. Note that

$$\{E_{i,j}:i\neq j\}\cup\{E_{i,i}-E_{i+1,i+1}:1\leq i<d\}$$

is a basis for $\mathfrak{sl}_{d}({\bf F}_{p})$. Replacing $x$ by a conjugate if necessary, we can assume that $x(1,2)\neq 0$.

We show that

$$\textstyle\sum_{100}\{\ldots\}\supset{\bf F}_{p}\cdot E_{1,2}.$$

Let

$$x_{1}=g_{1}xg_{1}^{-1}-g_{1}^{-1}xg_{1}\in\textstyle\sum_{2}\{\ldots\},$$

for $g_{1}={\rm diag}(\lambda^{-d+1},\lambda,\lambda,\ldots,\lambda)$ with any $\lambda^{d}\neq\pm 1$. Then $x_{1}(1,2)\neq 1$ and $x(i,j)=0$ if $i\neq 1$ or $j\neq 1$ or $i=j=1$. Next, take

$$x_{2}=g_{2}x_{1}g_{2}^{-1}+x_{1}\in\textstyle\sum_{4}\{\ldots\},$$

where $g_{2}={\rm diag}(-1,-1,1,1,\ldots,1)$. Then $x_{2}=a_{1}E_{1,2}+a_{2}E_{2,1}$ with $a_{1}\neq 0$. Choose elements $\lambda_{3},\lambda_{4},\lambda_{5}\in{\bf F}_{p}$ such that $\lambda_{3}^{-2}+\lambda_{4}^{-2}+\lambda_{5}^{-2}=0$ but $\lambda_{3}^{2}+\lambda_{4}^{2}+\lambda_{5}^{2}\neq 0$. Define $g_{3},g_{4},g_{5}$ by $g_{i}={\rm diag}(\lambda_{i},\lambda_{i}^{-1},1,1\ldots,1)$ and set

$$x_{3}=g_{3}x_{2}g_{3}^{-1}+g_{4}x_{2}g_{4}^{-1}+g_{5}x_{2}g_{5}^{-1}\in\textstyle\sum_{12}\{\ldots\}.$$

Then $x_{3}=a_{3}E_{1,2}$ for some $a_{3}\in E_{1,2}$. Now consider an arbitrary $a\in{\bf F}_{p}$ and let $\lambda_{6},\lambda_{7},\lambda_{8}\in{\bf F}_{p}$ be such that $\lambda_{6}^{2}+\lambda_{7}^{2}+\lambda_{8}^{2}=a/a_{3}$. Observe that

$$aE_{1,2}=g_{6}x_{3}g_{6}^{-1}+g_{7}x_{3}g_{7}^{-1}+g_{8}x_{3}g_{8}^{-1}\in\textstyle\sum_{36}\{\ldots\},$$

where $g_{i}={\rm diag}(\lambda_{i},\lambda_{i}^{-1},1,1\ldots,1)$, which we wanted to show.

Notice that $E_{i,j}$ are conjugate to one another for $i\neq j$, hence we have also

$$\textstyle\sum_{100}\{\ldots\}\supset{\bf F}_{p}\cdot E_{i,j},$$

for $i\neq j$. Finally note that for any $1\leq i<d$ and $\lambda\in{\bf F}_{p}$, there is $g\in\sum_{100}\{\ldots\}$ such that ${\rm diag}(g)={\rm diag}(\lambda E_{i,i}-\lambda E_{i+1,i+1})$. For example

$${\rm diag}((1-E_{2,1})E_{1,2}(1-E_{2,1})^{-1})={\rm diag}(E_{1,1}-E_{2,2}).$$

This finishes the proof, since

$$\{E_{i,j}:i\neq j\}\cup\{E_{i,i}-E_{i+1,i+1}:1\leq i<d\}$$

is a basis for $\mathfrak{sl}_{d}({\bf F}_{p})$. ∎

*Proof of Proposition 3.* As in the proof of Theorem 1 we consider the convolution operator $T(\mu)=\chi_{\pi_{Q_{s}}(S)}*\mu$ on $l^{2}(\Gamma/\Gamma_{Q_{s}})$. As we mentioned there, the expander property of the graphs $\mathcal{G}(\Gamma/\Gamma_{Q_{s}},\pi_{Q_{s}}(S))$ is equivalent to the existence of a constant $c>0$ such that the second largest eigenvalue of $T$ is less than $c$. Then by Theorem A, if $l$ is a large constant multiple of $\log Q$ (i.e. if $\delta_{1}$ is small enough), we have

$$\|\chi_{\pi_{Q_{s}}(S)}^{(l)}-\chi_{\Gamma/\Gamma_{Q_{s}}}\|_{2}<|\Gamma/\Gamma_{Q_{s}}|^{-1},$$

whence

$$\chi_{S}^{(l)}(g\Gamma_{Q_{s}})<2|\Gamma/\Gamma_{Q_{s}}|^{-1}$$

for any $g\in\Gamma$. This implies $|\pi_{Q_{s}}(A)|>|\Gamma/\Gamma_{Q_{s}}|Q^{-\delta_{1}}/2$.

Write $Q_{s}=p_{1}\cdots p_{n}$ for the factorization of $Q_{s}$. One can show (see [7, Lemma 5.2]) that there is a set $A^{\prime}\subset A$ such that for any $g\in A^{\prime}$ and for any $0\leq i<n$ we have

$$|\{x\in\Gamma/\Gamma_{p_{i+1}}|\;\exists h\in A^{\prime}\;:\;\pi_{p_{1}\cdots p_{i}}(h)=\pi_{p_{1}\cdots p_{i}}(g)\;{\rm and}\;\pi_{p_{i}+1}(h)=x\}|=K_{i+1},$$

where $K_{i}$ is a sequence of integers satisfying

$$|A^{\prime}|=\prod_{i=1}^{n}K_{i}\geq(\prod_{i=1}^{n}(2\log p_{i})^{-1})|A|.$$

This means that

$$q_{0}:=\prod_{i:K_{i}<3|\Gamma/\Gamma_{p_{i}}|/p_{i}^{1/3}}p_{i}<Q^{6\delta_{1}}$$

(if $Q$ is large enough). Since the multiplicity of an irreducible representation of $\Gamma/\Gamma_{p}$ is at least $p/3$ (much better bounds are known in fact, see [18]) we get that

$$A.A.A.\Gamma_{Q_{s}}\supset A^{\prime}.A^{\prime}.A^{\prime}.\Gamma_{Q_{s}}\supset\Gamma_{q_{0}}.$$

This follows from a theorem of Gowers (see also [23, Corollary 1]) which implies that $B_{1}.B_{2}.B_{3}=\Gamma/\Gamma_{p}$ if $B_{1},B_{2},B_{3}\subset\Gamma/\Gamma_{p}$, and $|B_{i}|>3|\Gamma/\Gamma_{p}|/p_{i}^{1/3}$ for each $i$. For more details see the argument on page 26 in [28].

Write $Q^{\prime}_{s}=Q_{s}/q_{0}$. The next step is to show that

$$(\textstyle\prod_{C(d)}A).\Gamma_{{Q^{\prime}_{s}}^{2}}\supset\Gamma_{{q_{0}^{\prime}}^{2}}$$

for a not too large integer $q_{0}^{\prime}$. Let $\psi:\Gamma/\Gamma_{Q^{\prime}_{s}}\to\Gamma$ be a map such that $\pi_{Q^{\prime}_{s}}\circ\psi=Id$ and

$$\psi(\Gamma/\Gamma_{Q^{\prime}_{s}})\subset A.A.A.$$

We choose two elements $x,y\in\Gamma/\Gamma_{Q^{\prime}_{s}}$ independently at random according to the uniform distribution. By Lemma 4, we have

$$\mathbb{E}(\sum_{p|Q^{\prime}_{s}:\pi_{p^{2}}(\psi(x)\psi(y))=\pi_{p^{2}}(\psi(xy))}\log p)<\sum_{p|Q^{\prime}_{s}}p^{-c}\log p<\varepsilon_{1}\log Q/2,$$

(if $Q$ is large enough) where $\mathbb{E}$ denotes expectation. Then there is an integer $q_{0}^{\prime}<Q^{\varepsilon_{1}/2}$ and there are elements $x,y\in\Gamma/\Gamma_{Q^{\prime}_{s}}$ such that $\pi_{p^{2}}(\psi(x)\psi(y))\neq\pi_{p^{2}}(\psi(xy))$ for $p|Q^{\prime}_{s}/q^{\prime}_{0}$. Write $Q^{\prime\prime}_{s}=Q^{\prime}_{s}/q^{\prime}_{0}$ and let

$$z=\Psi_{Q_{s}^{\prime\prime}}^{(Q_{s}^{\prime\prime})^{2}}(\psi(x)\psi(y)\psi(xy)^{-1}).$$

Then $\pi_{p}(z)\in\mathfrak{sl}_{d}({\bf Z}/p{\bf Z})$ is nonzero for every prime $p|Q^{\prime\prime}_{s}$. Using (6) and (7), Lemma 5 shows that

$$(\textstyle\prod_{C(d)}A).\Gamma_{({Q^{\prime\prime}_{s}})^{2}}\supset(\textstyle\prod_{100d^{2}}\{g(\psi(x)\psi(y)\psi(xy)^{-1})g^{-1}:g\in A\}).\Gamma_{({Q^{\prime\prime}_{s}})^{2}}=\Gamma_{Q^{\prime\prime}_{s}}.$$

It follows from [12, Lemma 3.1 and Lemma 3.2] (see also [14]) that if $A_{1},A_{2}\subset\Gamma$ are sets with $A_{1}.\Gamma_{p^{i+k}}=\Gamma_{p^{i}}$ and $A_{2}.\Gamma_{p^{j+k}}=\Gamma_{p^{j}}$, then we have

$$(\textstyle\prod_{2}\{a_{1}a_{2}a_{1}^{-1}a_{2}^{-1}:a_{1}\in A_{1},a_{2}\in A_{2}\}).\Gamma_{p^{i+j+k}}=\Gamma_{p^{i+j}}.$$

Note that if $a_{1}\in A_{1}$ and $a_{2}\in A_{2}$, then $\pi_{p^{i+j+k}}(a_{1}a_{2}a_{1}^{-1}a_{2}^{-1})$ depends only on $\pi_{p^{i+k}}(a_{1})$ and on $\pi_{p^{j+k}}(a_{2})$. This implies that if $B_{1},B_{2}\subset\Gamma$ are symmetric and $B_{1}.\Gamma_{({Q^{\prime\prime}_{s}})^{2}}=\Gamma_{Q^{\prime\prime}_{s}}$ and $B_{2}.\Gamma_{({Q^{\prime\prime}_{s}})^{j+1}}=\Gamma_{({Q^{\prime\prime}_{s}})^{j}}$ for some $j\geq 1$ then

$$(\textstyle\prod_{4}B_{1}.B_{2}).\Gamma_{({Q^{\prime\prime}_{s}})^{j+2}}\supset\Gamma_{({Q^{\prime\prime}_{s}})^{j+1}}.$$

Iterating this we can get the proposition. ∎

## 4 Primes with large exponents

In this section we prove Proposition 2 in the case, when the exponents of the prime factors of $Q$ are all greater than some fixed constant. Set

$$Q_{l}=\prod_{p|Q:m_{p}>L}p^{m_{p}},$$

where $L$ is an integer whose value will be set later depending on $\varepsilon,S$ and $Q$, but it can be bounded by a constant depending on $\varepsilon$ and $S$ only. We prove

**Proposition 6.** Let $S\subset\Gamma$ be symmetric, and assume that it generates a group $G$ which is Zariski-dense in $SL_{d}$. Then for any $\varepsilon_{2}>0$ and for $1>c_{2}>c_{1}>0$ there is a $\delta_{2}>0$ such that the following hold. Let $A\subset\Gamma$ be symmetric and let $Q$ and $l$ be integers satisfying

$$\chi_{S}^{(l)}(A)>Q^{-\delta_{2}}\quad{\rm and}\quad l>\delta^{-1}_{2}\log Q.$$

Assume that there is an element $x_{0}\in A$ with $x_{0}\in\Gamma_{Q^{\prime}}$ for some $Q^{\prime}|Q$ and there is an integer $q|Q_{l}$ with $q\|(x_{0}-1)$, $c_{1}<E_{p}(q)<c_{2}$ for $p|q$, and $w(q)>w(Q_{l})-c_{2}\log Q$.

Then

$$|\pi_{Q_{l}}[(\textstyle\prod_{C(S,c_{1})}A)\cap\Gamma_{Q^{\prime}}]|>Q^{-\varepsilon_{2}-2c_{2}d^{2}}Q_{l}^{d^{2}-1}.$$

Theorem B, as it is stated, is only useful to estimate Fourier coefficients close to the origin, i.e. those with $\|b\|<Q^{1/C}$. However it implies the following refined version of itself:

**Lemma 7.** Let $S\subset\Gamma$ be symmetric and assume that it generates a group $G<\Gamma$ which acts a proximally and strongly irreducibly on ${\bf R}^{d}$. Assume further that any finite index subgroup of $G$ generates the same ${\bf R}$-subalgebra of $Mat_{d}({\bf R})$ as $G$.

Then there is a constant $c_{0}$ depending only on $S$ such that for any $a,b\in{\bf Z}^{d}$ we have

$$\int e(\langle\frac{ga}{q},b\rangle)d\chi_{S}^{(l)}(g)\ll(q/lcm(q,b))^{-c_{0}},$$

if $a$ is prime to $q$ and $l>C\log q$ for some sufficiently large constant $C$.

*Proof.* We assume without loss of generality that $b$ is prime to $q$. Denote by $R$ the ${\bf R}$-subalgebra of $Mat_{d}({\bf R})$ generated by $S$. Since $R$ is generated by integral matrices, $\Lambda=Mat_{d}({\bf Z})\cap R$ is a lattice in $R$. Denote by $R^{*}$ the dual space of $R$ and by $\Lambda^{*}$ the dual lattice, i.e. the set of functionals that take integral values on $\Lambda$. For $g\in R$ and $\varphi\in R^{*}$, denote by $(g,\varphi)$ the pairing between them.

For an element $g\in R$ write $l_{g}$ and $r_{g}$ for the left and right multiplications by $g$ in $R$. Let

$$S^{\prime}=\{l_{g},r_{g}|g\in S\}\subset SL(\Lambda),$$

where $SL(\Lambda)$ stands for those linear transformations of $R$ with determinant 1 that preserves $\Lambda$. Denote by $G^{\prime}$ the subgroup of $SL(R)$ generated by $S^{\prime}$. If $\gamma=l_{g_{1}}\ldots l_{g_{k}}r_{h_{1}}\ldots r_{h_{m}}$ is a typical element of $G^{\prime}$ and $h\in R$, then we write

$$\gamma.h=g_{1}\cdots g_{k}hh_{m}\cdots h_{1}.$$

We study the action of $G^{\prime}$ on $R$. First we show that the action is irreducible. Assume that $V$ is an invariant subspace, i.e. invariant under left and right multiplications by elements of $G$. By the very definition, this means that $V$ is an ideal of the algebra $R$. Since ${\bf R}^{d}$ is a simple $R$ module, i.e. there is no subspace of ${\bf R}^{d}$ invariant under all elements of $R$, by Wedderburn’s theorem (see Lang [21, Corollary XVII.3.5]), $R$ is isomorphic to the endomorphism ring of a vectorspace over a division algebra. Therefore $R$ is simple (see Lang [21, Theorem XVII.5.5]), and $V$ is either $\{0\}$ or $R$. Hence the action of $G^{\prime}$ is irreducible. Now we show that it is actually strongly irreducible. Note that $G^{\prime}$ is naturally isomorphic to the direct product $G\times G$. Then for any finite index subgroup $H^{\prime}<G^{\prime}$ there is a finite index subgroup $H<G$ such that $H\times H$ is contained in $H^{\prime}$ under the above isomorphism. Since $H$ generates the same ${\bf R}$-algebra $R$ as $G$, the same proof shows that the action of $H^{\prime}$ is irreducible, too.

Next we show that $G^{\prime}$ acts proximally. Let $g\in G$ be an element which is proximal on ${\bf R}^{d}$, and denote by $\lambda$ the top eigenvalue, and by $v$ and $u^{T}$ the corresponding right and left eigenvectors with $gv=\lambda v$ and $u^{T}g=\lambda u^{T}$. Now consider the element $\gamma=l_{g}r_{g}\in G^{\prime}$. It is easy to see that on $Mat_{d}({\bf R})$ it is proximal, and $vu^{T}$ is an eigenvector corresponding to the top eigenvalue $\lambda^{2}$. We still need to show that $vu^{T}$ is in the algebra $R$. For this, note that the rows of $\lambda^{-k}g^{k}$ tend to scalar multiples of $u^{T}$, and the columns tend to scalar multiples of $v$. Hence $\lim_{n\to\infty}\lambda^{-k}g^{k}\in R$ is a scalar multiple of $vu^{T}$ proving the claim.

This shows that we can apply Theorem B for the action of $G^{\prime}$ on $R$ and for the measure $\nu=\chi_{S^{\prime}}$. We actually use it for $G^{\prime}$ acting on $R^{*}$. Denote by $g^{*}$ the adjoint of an element $g\in G^{\prime}$ acting on $R^{*}$. We have

$$\int e((\gamma.1,\frac{\varphi}{q}))d\chi_{S^{\prime}}^{(m)}(\gamma)=\int e((1,\gamma^{*}.\frac{\varphi}{q}))d\chi_{S^{\prime}}^{(m)}(\gamma)\ll q^{-c_{0}},$$

where 1 is the unit element of $R$, and $\varphi\in\Lambda^{*}$ is any functional prime to $q$, i.e. $\varphi/p\notin\Lambda^{*}$ for any prime $p|q$. By Theorem B, the failure of this inequality would imply a good rational approximation of $\varphi/q$ with denominator less than $q$, a contradiction. By induction it is easy to show that the push-forward of the measure $\chi_{S^{\prime}}^{(m)}$ under the map $\gamma\mapsto\gamma.1$ is $\chi_{S}^{(m)}$. We define the functional $\varphi\in\Lambda^{*}$ by $(g,\varphi)=\langle ga,b\rangle$, where $a$ and $b$ are the same as in the statement of the lemma. Since $a$ ad $b$ are prime to $q$, so is $\varphi$. Then we get

$$\int e((\gamma.1,\frac{\varphi}{q}))d\chi_{S^{\prime}}^{(m)}(\gamma)=\int e(\langle\frac{ga}{q},b\rangle)d\chi_{S}^{(m)}(g)$$

proving the lemma. ∎

**Corollary 8.** Let $S\subset\Gamma$ be symmetric, and assume that it generates a group $G$ which is Zariski-dense in $SL_{d}$. Then for any $\varepsilon>0$ there is a $\delta>0$ such that the following hold. Let $A\subset\Gamma$ be symmetric and let $Q$ and $l$ be integers satisfying

$$\chi_{S}^{(l)}(A)>Q^{-\delta}\quad{\rm and}\quad l>\delta^{-1}\log Q.$$

Then for any integer $q|Q$ and for any $v_{0}\in\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$ such that $p\nmid v_{0}$ for any prime $p|q$, we have

$$|\pi_{q}[\textstyle\sum_{C(S)}\{gv_{0}g^{-1}:g\in A\}]|>Q^{-\varepsilon}q^{d^{2}-1}.$$

*Proof.* We apply Lemma 7 for the adjoint action of $G$ on the Lie-algebra $\mathfrak{sl}_{d}({\bf R})$, i.e. $g\in G$ acts by $x\mapsto gxg^{-1}$. Denote by $\nu$ the push-forward of $\chi_{S}^{(l)}$ via the map $g\mapsto\pi_{q}(gv_{0}g^{-1})$. Then Lemma 7 gives the following bound for the Fourier coefficients of $\nu$:

$$\widehat{\nu}(b)\ll(q/lcm(q,b))^{-c_{0}}.$$

Denote by $\nu^{[C]}$ the $C$-fold additive convolution of $\nu$ with itself. Then there is a constant $C=C(S)$ such that

$$(\nu^{[C]}){\widehat{\phantom{a}}}(b)\ll(q/lcm(q,b))^{-d^{2}}.$$

By Parseval

$$\|\nu^{[C]}\|_{2}^{2}\ll q^{-d^{2}+1}\sum_{q_{0}|q}q_{0}^{d^{2}-1}\cdot q_{0}^{-2d^{2}}\ll q^{-d^{2}+1}.$$

Let now $\mu$ be the push-forward of $\chi_{S}^{(l)}|_{A}$ (the normalized restriction of $\chi_{S}^{(l)}$ to $A$) via the map $g\mapsto\pi_{q}(gv_{0}g^{-1})$. Then $\mu(x)<Q^{\delta}\nu(x)$ and hence $\mu^{[C]}(x)<Q^{C\delta}\nu^{[C]}$ for any $x\in\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$. The above bound for $\nu$ gives

$$\|\mu^{[C]}\|_{2}^{2}\ll Q^{C\delta}q^{-d^{2}+1}.$$

Since

$$\pi_{q}[\textstyle\sum_{C(S)}\{gv_{0}g^{-1}:g\in A\}]$$

is the support of $\mu^{[C]}$, the claim follows by Cauchy-Schwartz. ∎

**Lemma 9.** Let $X\subset\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$ be a set, and assume that $|X|>q^{d^{2}-1}/K$ for some $K>2$.

Then

$$|\textstyle\sum_{d(d-1)/2}[X-X,X-X]|\gg q^{d^{2}-1}/K^{3d(d-1)}.$$

*Proof.* Throughout the proof we assume that $2\nmid q$, the general case requires trivial modifications only. Let $p>2$ be a prime and for $v\in\mathfrak{sl}_{2}({\bf Z})$ write

$$A_{m}(v)=\{(u_{1},u_{2})\in[\mathfrak{sl}_{2}({\bf Z}/p^{m}{\bf Z})]^{2}|\pi_{p^{m}}(v)=[u_{1},u_{2}]\}.$$

First we show that if $p^{k}\|v$, then

$$\begin{aligned}|A_{m}(v)|&=&p^{3m+k}+p^{3m+k-1}-p^{3m-1}-p^{3m-2}\quad{\rm if}\;k<m,\;{\rm and}\\ |A_{m}(0)|&=&p^{4m}+p^{4m-1}+p^{4m-2}-p^{3m-1}-p^{3m-2}.\end{aligned}$$

This immediately implies the lemma for $d=2$ even in a stronger form. We will deduce the general case from this in the second half of the proof.

Assume that we have

$$\pi_{p^{m}}([u_{1},u_{2}])=\pi_{p^{m}}(v) \tag{9}$$

for some $u_{1},u_{2},v\in\mathfrak{sl}_{2}({\bf Z})$. If $p^{l}\|u_{1}$, then we must have $p^{l}|v$ and

$$\pi_{p^{m-l}}([u_{1}/p^{l},u_{2}])=\pi_{p^{m-l}}(v/p^{l}). \tag{10}$$

Moreover (10) is in fact equivalent to (9), hence we have

$$\begin{aligned}|A_{m}(v)\cap\{(u_{1},u_{2})\in[\mathfrak{sl}_{2}({\bf Z}/p^{m}{\bf Z})]^{2}:p^{l}\|u_{1}\}|\\ =p^{3l}|A_{m-l}(v/p^{l})\cap\{(u_{1},u_{2})\in[\mathfrak{sl}_{2}({\bf Z}/p^{m-l}{\bf Z})]^{2}:p\nmid u_{1}\}|.\end{aligned}$$

For this reason we first concentrate on

$$|A_{m}(v)\cap\{(u_{1},u_{2})\in[\mathfrak{sl}_{2}({\bf Z}/p^{m}{\bf Z})]^{2}:p\nmid u_{1}\}|.$$

With the notation in the proof of Lemma 5, we write

$$\begin{aligned}v&=&a_{1}E_{1,1}-a_{1}E_{2,2}+a_{2}E_{1,2}+a_{3}E_{2,1},\\ u_{1}&=&x_{1}E_{1,1}-x_{1}E_{2,2}+x_{2}E_{1,2}+x_{3}E_{2,1}\quad{\rm and}\\ u_{2}&=&y_{1}E_{1,1}-y_{1}E_{2,2}+y_{2}E_{1,2}+y_{3}E_{2,1}.\end{aligned}$$

Then we are looking for the number of solutions of the system of equations

$$\begin{align*}x_{2}y_{3}-x_{3}y_{2}&=&a_{1} \tag{11}\\ 2x_{1}y_{2}-2x_{2}y_{1}&=&a_{2} \tag{12}\\ 2x_{3}y_{1}-2x_{1}y_{3}&=&a_{3} \tag{13}\end{align*}$$

in $x_{1},x_{2},x_{3},y_{1},y_{2},y_{3}\in{\bf Z}/p^{m}{\bf Z}$ with $p\nmid(x_{1},x_{2},x_{3})$. Adding $2x_{1}$ times (11) and $x_{3}$ times (12) to $x_{2}$ times (13), we get

$$2x_{1}a_{1}+x_{3}a_{2}+x_{2}a_{3}=0. \tag{14}$$

On the other hand if (14) holds for some fixed $p\nmid(x_{1},x_{2},x_{3})$, then we always have $p^{m}$ solutions in $(y_{1},y_{2},y_{3})$. Say if $p\nmid x_{1}$, the solutions are $y_{1}=t$, $y_{2}=(a_{2}+2x_{2}t)/2x_{1}$ and $y_{3}=(2x_{3}t-a_{3})/2x_{1}$ for $t\in{\bf Z}/p^{m}{\bf Z}$. A similar direct calculation shows that (14) has $p^{2m+k}$ solutions in $x_{1},x_{2},x_{3}$, recall that $p^{k}\|(a_{1},a_{2},a_{3})$. Out of these solutions, $(p^{2}-1)p^{2m-2+k}$ satisfies $p\nmid(x_{1},x_{2},x_{3})$ when $k<m$, and $(p^{3}-1)p^{3m-3}$ when $m=k$. Therefore when $l\leq k<m$, we have

$$|A_{m}(v)\cap\{(u_{1},u_{2})\in[\mathfrak{sl}_{2}({\bf Z}/p^{m}{\bf Z})]^{2}:p^{l}\|u_{1}\}|=p^{3m+k-l}-p^{3m-2+k-l},$$

and the claim follows by summing over $0\leq l\leq k$.

Now we show how to deduce the Lemma from the claim. For $1\leq i<j\leq d$, denote by $\mathfrak{h}_{i,j}\subset\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})$ the Lie-subalgebra spanned by $E_{i,i}-E_{j,j},E_{i,j}$ and $E_{j,i}$. By the pigeon hole principle, for each $i,j$ there is a coset $a+\mathfrak{h}_{i,j}$ such that $|X\cap(a+\mathfrak{h}_{i,j})|>q^{3}/K$, hence $|(X-X)\cap(a+\mathfrak{h}_{i,j})|>q^{3}/K$. Write $Y=(X-X)\cap\mathfrak{h}_{i,j}$, and for $q_{0}|q$ let

$$Y_{q_{0}}=\{v\in[Y,Y]:q_{0}|v\;{\rm but}\;q_{0}p\nmid v\;{\rm for}\;p|q\;{\rm prime}\}.$$

Since

$$\prod_{p|q_{0}\>{\rm prime}}\frac{p+1}{p}\ll\log q_{0},$$

we have

$$q^{6}/K^{2}<|Y|^{2}<C\sum_{q_{0}}\log(q_{0})q^{3}q_{0}|Y_{q_{0}}|$$

for some constant $C$ by the above claim and the Chinese Remainder Theorem. Clearly $|Y_{q_{0}}|<(q/q_{0})^{3}$, hence

$$C\sum_{q_{0}>C^{\prime}K^{2}\log K}\log(q_{0})q^{3}q_{0}|Y_{q_{0}}|<q^{6}/2K^{2}$$

for some constant $C^{\prime}$. This gives

$$q^{6}/2K^{2}<C\sum_{q_{0}<C^{\prime}K^{2}\log K}\log(q_{0})q^{3}q_{0}|Y_{q_{0}}|$$

from where we get

$$[Y,Y]\gg\frac{q^{3}}{K^{4}\log^{2}K}.$$

Since $\mathfrak{sl}_{d}({\bf Z}/q{\bf Z})=\mathfrak{h}_{1,2}+\ldots+\mathfrak{h}_{d-1,d}$, the lemma follows. ∎

*Proof of Proposition 6.* Recall the identities (6)–(8). Apply Corollary 8 for $v_{0}:=\Psi_{q}^{q^{2}}(x_{0})$, and write

$$B_{0}:=\textstyle\prod_{C}\{gx_{0}g^{-1}:g\in A\},$$

where $C$ is the constant from the corollary. Then $B_{0}\subset(\prod_{3C}A)\cap\Gamma_{qQ^{\prime}}$ and $|\pi_{q^{2}}(B_{0})|>Q^{-\varepsilon}q^{d^{2}-1}$. Define recursively

$$B_{i}=\textstyle\prod_{d(d-1)/2}\{xyx^{-1}y^{-1}:x\in B_{0}.\widetilde{B}_{0},y\in B_{i-1}.\widetilde{B}_{i-1}\}.$$

Then $B_{i}\subset\Gamma_{q^{i+1}Q^{\prime}}$ and we get

$$|\pi_{q^{i+2}}(B_{i})|>Q^{-(3d(d-1))^{i}\varepsilon}q^{d^{2}-1},$$

if we use Lemma 9 inductively. Note that

$$B_{0}.B_{1}\ldots B_{\lceil 1/c_{1}\rceil}\subset(\textstyle\prod_{C(S,c_{1})}A)\cap\Gamma_{Q^{\prime}}$$

and

$$|\pi_{q^{\lceil 1/c_{1}\rceil}}(B_{0}.B_{1}\ldots B_{\lceil 1/c_{1}\rceil})|>(\prod_{i}Q^{-(2d(d-1))^{i}\varepsilon})|\Gamma_{q}/\Gamma_{q^{\lceil 1/c_{1}\rceil}}|.$$

The assumptions on $q$ imply

$$\begin{aligned}|\pi_{Q_{l}}(B_{0}.B_{1}\ldots B_{\lceil 1/c_{1}\rceil})|&>&(\prod_{i}Q^{-(2d(d-1))^{i}\varepsilon})|(\Gamma_{Q_{l}}\Gamma_{q^{\lceil 1/c_{1}\rceil}})/\Gamma_{Q_{l}}|^{-1}|\Gamma_{q}/\Gamma_{Q_{l}}|\\ &>&(\prod_{i}Q^{-(2d(d-1))^{i}\varepsilon})Q^{-2c_{2}d^{2}}Q_{l}^{d^{2}-1}\end{aligned}$$

and this proves the proposition if we made the choice $\varepsilon=\varepsilon_{2}/\sum_{i\leq\lceil 1/c_{1}\rceil}(2d(d-1))^{i}$. ∎

## 5 Proof of Proposition 2

Let $\varepsilon,Q,l,$ and $A$ be as in the proposition. Similarly to the proof of Theorem 1 (see (3)) we can show that there is a positive constant $c_{3}>0$ depending on $S$, such that $\chi_{S}^{(l)}(\Gamma_{q})<q^{-c_{3}}$ for every $q|Q$. In the course of the proof we will use several parameters $\varepsilon_{1},\varepsilon_{2},c_{1},c_{2},L,$ and $L^{\prime}$ that depend on each other and on $S,\varepsilon$ and $Q$ in a complicated way. We emphasize the crucial property that although the parameters depend on $Q$, they can be bounded by constants depending only on $S$ and $\varepsilon$. We give now the definition of the parameters, but the reader may want to skip to the next paragraph and refer to the definitions when the parameters are used. First we define a sequence for each parameter recursively. Set $L^{(0)}=1$, and once $L^{(i)}$ is defined for some $i\geq 0$, we proceed as follows: Let $\varepsilon_{1}^{(i+1)}=\varepsilon/4L^{(i)}d^{2}$ and pick $c_{2}^{(i+1)}<\varepsilon/8d^{2}$ in such a way that Proposition 3 holds with $\delta_{1}=2c_{2}^{(i+1)}d^{2}$ and $\varepsilon_{1}^{(i+1)}$. Now set $c_{1}^{(i+1)}=(c_{2}^{(i+1)})^{2}c_{3}/d^{2}$, $L^{(i+1)}=\lceil 1/c_{1}^{(i+1)}\rceil$. Now if

$$\prod_{p|Q:L^{(i+1)}>m_{p}>L^{(i)}}p^{m_{p}}<Q^{\varepsilon/4d^{2}}$$

then we stop and set $\varepsilon_{1}=\varepsilon_{1}^{(i+1)}$, $c_{1}=c_{1}^{(i+1)}$, $\varepsilon_{2}=\varepsilon/4$, $c_{2}=c_{2}^{(i+1)}$, $L=L^{(i+1)}$, and $L^{\prime}=L^{(i)}$. Otherwise we continue with computing the next iterate of all parameters. Note that this process always ends in at most $4d^{2}/\varepsilon$ steps, so the constants are bounded independently of $Q$. We also assume that $\delta$ is sufficiently small and $Q$ is sufficiently large depending on all these parameters. Recall that

$$Q_{s}=\prod_{p|Q:m_{p}\leq L}p\quad{\rm and}\quad Q_{l}=\prod_{p|Q:m_{p}>L}p^{m_{p}},$$

First choose an integer $q_{1}|Q_{l}$ such that $c_{1}<E_{p}(q_{1})<2c_{1}$, which is possible, since $L>c_{1}^{-1}$, and set $A_{1}=(A.A)\cap\Gamma_{q_{1}}$. If $\delta$ is sufficiently small, we have

$$\chi_{S}^{(l)}(A_{1})>q_{1}^{-d^{2}}>Q^{-2c_{1}d^{2}}.$$

Next, we take an element $g_{1}\in A_{1}$ such that $g_{1}\notin\Gamma_{q}$ for any $q>Q^{c_{2}^{2}}$. This is possible, since $\chi_{S}^{(l)}(\Gamma_{q})<q^{-c_{3}}$ and the number of $q$’s we need to consider is at most $Q^{c_{2}^{2}c_{3}}$ (if $Q$ is large enough) and we chose our parameters in such a way that $2c_{1}d^{2}=2c_{2}^{2}c_{3}$. This shows that there is an integer $q|Q_{l}$ with $w(q)>w(Q_{l})-c_{2}\log Q$ and $c_{1}<E_{p}(q)<c_{2}$ for $p|q$, and $q\|(g_{1}-1)$. This element $g_{1}$ will be used in the construction of $x_{0}$ to be used when we apply Proposition 6 below.

Before that, similarly as above, we choose an integer $q_{2}|Q_{l}$ such that $c_{2}<E_{p}(q_{2})<2c_{2}$ and set $A_{2}=(A.A)\cap\Gamma_{q_{2}}$. Note that $\chi_{S}^{(l)}(A_{2})>Q^{-2c_{2}d^{2}}$. We apply Proposition 3 for the set $A_{2}$, and we get that

$$(\textstyle\prod_{C(d,L)}A_{2}).\Gamma_{Q_{s}^{L}}\supset\Gamma_{q_{0}^{L}}$$

for some $q_{0}<Q^{\varepsilon_{1}}$. This implies

$$\begin{align*}|\pi_{Q/Q_{l}}(\textstyle\prod_{C(d,L)}A_{2})|&>&(\prod_{p|q_{0}}p^{m_{p}})^{-d^{2}}|\Gamma/\Gamma_{Q/Q_{l}}| \tag{15}\\ &>&Q^{-\varepsilon/4}Q^{-L^{\prime}\varepsilon_{1}d^{2}}|\Gamma/\Gamma_{Q/Q_{l}}|\\ &=&Q^{-\varepsilon/2}|\Gamma/\Gamma_{Q/Q_{l}}|\end{align*}$$

since our choice $\varepsilon_{1}=\varepsilon/4L^{\prime}d^{2}$ and

$$\prod_{p|Q:L>m_{p}>L^{\prime}}p^{m_{p}}<Q^{\varepsilon/4d^{2}}.$$

Choose

$$g_{2}\in(\textstyle\prod_{2C(d,L)}A_{2})\cap\Gamma_{q_{2}}$$

with $\pi_{Q_{s}^{L}/q_{0}^{L}}(g_{2})=\pi_{Q_{s}^{L}/q_{0}^{L}}(g_{1})$, and take $x_{0}=g_{1}g_{2}^{-1}$. Recall that $q\|(g_{1}-1)$ with $c_{1}<E_{p}(q)<c_{2}$ for $p|q$ and $g_{2}\in\Gamma_{q_{2}}$ with $E_{p}(q_{2})>c_{2}$ for $p|Q_{l}$, hence $q\|(x_{0}-1)$. We also have $x_{0}\in\Gamma_{Q^{\prime}}$ with $Q^{\prime}=Q_{s}^{L}/q_{0}^{L}$. Now we can apply Proposition 6 for $A\cup\{x_{0},x_{0}^{-1}\}$. Set

$$B=(\textstyle\prod_{C(S,c_{1},L)}A)\cap\Gamma_{Q_{s}^{L}/q_{0}^{L}}.$$

Proposition 6 implies that $|\pi_{Q_{l}}(B)|>Q^{-\varepsilon_{2}-2c_{2}d^{2}}Q_{l}^{d^{2}-1}$, if $\delta$ is small enough. Combine this with (15) and we finally get

$$|\pi_{Q}[\textstyle\prod_{C(S,\varepsilon)}A]|>|\pi_{Q_{l}}(B)|\cdot|\pi_{Q/Q_{l}}[\textstyle\prod_{C(d,L)}A]|>Q^{-\varepsilon/2-\varepsilon_{2}-2c_{2}d^{2}}|\Gamma/\Gamma_{Q}|.$$

By (5) this implies the proposition, since $\varepsilon_{2}<\varepsilon/4$ and $c_{2}<\varepsilon/8d^{2}$ and $|\pi_{Q}(A)|<|\Gamma/\Gamma_{Q}|^{1-\varepsilon}$.

## References

- [1]  N. Alon, Eigenvalues and expanders, Combinatorica 6 No. 2. (1986), 83–96.
- [2]  N. Alon and V. D. Milman, $\lambda_{1}$, isoperimetric inequalities for graphs, and superconcentrators, J. Combin. Theory Ser. B, 38 No. 1. (1985), 73–88.
- [3]  J. Bourgain, A. Furman, E. Lindenstrauss, S. Moses, Stationary measures and equidistribution for orbits of non-abelian semigroups on the torus, preprint available online: http://www.math.princeton.edu/$\sim$elonl/Publications/BFLM1.PDF
- [4]  J. Bourgain and A. Gamburd, Uniform expansion bounds for Cayley graphs of $SL_{2}(\mathbb{F}_{p})$, Ann. of Math. 167 (2008), 625–642.
- [5]  J. Bourgain and A. Gamburd, Expansion and random walks in $SL_{d}(\mathbb{Z}/p^{n}\mathbb{Z})$:I, J. Eur. Math. Soc. 10 (2008), 987–1011.
- [6]  J. Bourgain and A. Gamburd, Expansion and random walks in $SL_{d}(\mathbb{Z}/p^{n}\mathbb{Z})$:II. With an appendix by J. Bourgain, J. Eur. Math. Soc. 11 No. 5. (2009), 1057–1103.
- [7]  J. Bourgain, A. Gamburd and P. Sarnak, Affine linear sieve, expanders, and sum-product, Invent. Math. 179 No. 3. (2010), 559–644.
- [8]  E. Breuillard, A. Gamburd, Strong uniform expansion in $\mathrm{SL}(2,p)$, preprint available online: http://arxiv.org/abs/0911.3022
- [9]  E. Breuillard, B. Green and T. Tao, Approximate subgroups of linear groups, preprint available online: http://arxiv.org/abs/1005.1881
- [10]  E. Breuillard, B. Green and T. Tao, Suzuki groups as expanders, preprint available online: http://arxiv.org/abs/1005.0782
- [11]  E. Breuillard, B. Green and T. Tao, Expansion in simple groups of Lie type, in preparation
- [12]  O. Dinai, Poly-log diameter bounds for some families of finite groups. Proc. Amer. Math. Soc. 134 No. 11. (2006), 3137–3142.
- [13]  J. Dodziuk, Difference equations, isoperimetric inequality and transience of certain random walks, Trans. Amer. Math. Soc. 284 No. 2. (1984), 787–794.
- [14]  A. Gamburd, M. Shahshahani, Uniform diameter bounds for some families of Cayley graphs. Int. Math. Res. Not. No. 71. (2004), 3813–3824.
- [15]  W. T. Gowers, Quasirandom Groups, Combin. Probab. Comput. 17 (2008), 363–387.
- [16]  H. A. Helfgott, Growth and generation in $SL_{2}(\mathbb{Z}/p\mathbb{Z})$, Ann. of Math. 167 (2008), 601–623.
- [17]  H. A. Helfgott, Growth in $SL_{3}(\mathbb{Z}/p\mathbb{Z})$, preprint, available at http://arxiv.org/abs/0807.2027
- [18]  M. E. Harris and C. Hering, On the smallest degrees of projective representations of the groups $PSL(n,q)$, Canad. J. Math. 23 (1971) 90–102.
- [19]  S. Hoory, N. Linial and A. Widgerson, Expander graphs and their applications, Bull. Amer. Math. Soc., 43 No. 4 (2006), 439–561.
- [20]  H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc., 92 (1959), 336–354.
- [21]  S. Lang, Algebra, Graduate texts in mathematics, 211 Springer-Verlag, New York, 2002.
- [22]  D. D. Long, A. Lubotzky and A. W. Reid, Heegaard genus and property $\tau$ for hyperbolic 3-manifolds, J. Topol., 1 (2008), 152–158.
- [23]  N. Nikolov and L. Pyber, Product decompositions of quasirandom groups and a Jordan type theorem, preprint, available at http://arxiv.org/abs/math/0703343
- [24]  L. Pyber, E. Szabó, Growth in finite simple groups of Lie type of bounded rank, preprint available online: http://arxiv.org/abs/1005.1858
- [25]  A. Salehi Golsefidy and P. P. Varjú, Expansion in perfect groups, in preparation
- [26]  P. Sarnak and X. X. Xue, Bounds for multiplicities of automorphic representations, Duke Math. J., 64 no. 1, (1991), 207–227.
- [27]  J. Tits, Free subgroups in linear groups, J. Algebra, 20 (1972), 250–270.
- [28]  P. P. Varjú, Expansion in $SL_{d}(O_{K}/I)$, $I$ square-free, preprint available online: http://arxiv.org/abs/1001.3664

J. Bourgain

School of Mathematics, Institute for Advanced Study, Princeton, NJ 08540, USA

e-mail address: bourgain@math.ias.edu

P. P. Varjú

Department of Mathematics, Princeton University, Princeton, NJ 08544, USA and

Analysis and Stochastics Research Group of the Hungarian Academy of Sciences, University of Szeged, Szeged, Hungary

e-mail address: pvarju@princeton.edu
