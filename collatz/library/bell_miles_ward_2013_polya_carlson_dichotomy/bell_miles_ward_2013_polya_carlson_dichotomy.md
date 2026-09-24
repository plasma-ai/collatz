Towards a Pólya–Carlson dichotomy\
for algebraic dynamics
==================================

Jason Bell  Richard Miles  Thomas Ward

## Abstract

We present results and background rationale in support of a Pólya–Carlson dichotomy between rationality and a natural boundary for the analytic behaviour of dynamical zeta functions of compact group automorphisms.

## 1 Introduction

Let $\theta:X\to X$ be a continuous map on a compact metric space with the property that

$$\operatorname{\mathsf{F}}_{\theta}(n)=|\{x\in X\mid\theta^{n}x=x\}|$$

is finite for all $n\geqslant 1$. The associated dynamical zeta function

$$\zeta_{\theta}(z)=\exp\sum_{n\geqslant 1}\frac{\operatorname{\mathsf{F}}_{\theta}(n)}{n}z^{n}$$

is an invariant of topological conjugacy for the map $\theta$, and the analytic properties of the zeta function and weighted versions of it may be used to study orbit-growth and other properties of $\theta$. In particular, for situations in which the zeta function has a finite positive radius of convergence and a meromorphic extension beyond the radius of convergence Tauberian methods may be used to relate analytic properties of singularities of the zeta function to orbit-growth properties of the map. For smooth maps with sufficiently uniform hyperbolic behaviour, the zeta function is rational (see Manning [9]), and in particular hyperbolic toral automorphisms have this property. On the other hand, for some natural families of dynamical systems the arithmetic and analytic properties of the zeta function are known to be very different. The third author [24], for a family of isometric extensions of the full shift on $p$ symbols ($p$ a prime) parametrised by a probability space, shows that with the possible exception of two values of $p$ the dynamical zeta function is not an algebraic function almost surely. Everest, Stangoe and the third author [5] studied the specific automorphism of a compact group dual to the automorphism $r\mapsto 2r$ on $\mathbb{Z}[\frac{1}{6}]$, showing it to have a natural boundary on the circle $|z|=\frac{1}{2}$ (we refer to Segal [22, Ch. 6] for a convenient introduction to the theory of complex functions with natural boundary). Buzzi [1] shows that a certain weighted random zeta function has a natural boundary. In a different direction, for dynamical systems with a polynomial growth bound on the number of periodic orbits, a more natural complex function that captures all the periodic point data is given by an orbit Dirichlet series, and many natural examples are known to have infinitely many singularities on the critical line with no lower bound on their separation by work of Everest, Stevens et al. [4], or even to have a natural boundary in calculations of Pakapongpun and the third author [15].

One of the fundamental links between the arithmetic properties of the coefficients of a complex power series and its analytic behaviour is given by the Pólya–Carlson theorem [2], [16].

Pólya–Carlson Theorem. A power series with integer coefficients and radius of convergence $1$ is either rational or has the unit circle as a natural boundary.

Unfortunately, while there are some natural group automorphisms whose zeta function has radius of convergence $1$, many do not – and for most (in cardinality) it is not at all clear how to compute the radius of convergence without refined information about the arithmetic of linear recurrence sequences.

The suggestion we wish to explore here is that there is a Pólya–Carlson dichotomy for group automorphisms in exactly the same sense: the zeta function of a compact group automorphism is either rational or admits a natural boundary at its radius of convergence. We cannot prove this statement, but will show it for a large class of automorphisms of connected finite-dimensional groups (these groups are called solenoids). In addition, the arguments here do we hope make this suggestion plausible, and clarify what sort of issues would arise in attempting to prove the full statement.

In addition to the Pólya–Carlson theorem, we will make essential use of the Hadamard quotient theorem (see van der Poorten [17] and Rumely [20]).

Hadamard Quotient Theorem. Let $\mathbb{K}$ be a field of characteristic zero, and suppose that $\sum_{n\geqslant 0}b_{n}z^{n}$ and $\sum_{n\geqslant 1}c_{n}z^{n}$ in $\mathbb{K}[[z]]$ are expansions of rational functions. If there is a finitely-generated ring $R$ over $\mathbb{Z}$ with $a_{n}=\frac{b_{n}}{c_{n}}\in R$ for all $n\geqslant 1$, then $\sum_{n\geqslant 0}a_{n}z^{n}$ is also the expansion of a rational function.

Given the fact that there are well-known arithmetical constraints on the possible sequences $(\operatorname{\mathsf{F}}_{\theta}(n))$ of periodic point counts for any map (see Puri and the third author [18]), and additional (less well-known) constraints in the case of group automorphisms (see the thesis of Moss [13] for more details, or the survey of Staines et al. [12] for an example of linear recurrent divisibility sequence that counts periodic points for some map but that cannot be the periodic point count for a group automorphism), we should point out that the suggested dichotomy certainly cannot hold for all maps. To see this, notice for example that there is a continuous map $\theta$ with $\operatorname{\mathsf{F}}_{\theta}(n)=\binom{2n}{n}$ for all $n\geqslant 1$ (by work of Puri and the third author [18]) and so

$$\sum_{n\geqslant 1}\operatorname{\mathsf{F}}_{\theta}(n)z^{n}=\frac{1}{\sqrt{1-4z}}-1.$$

In the parameter space of all compact abelian group automorphisms over which we are suggesting the dichotomy holds, the results below are restricted in three different ways. Removing the assumption of connectedness — or at least dealing with the totally disconnected case — is likely to be relatively straightforward because of the additional information available about the arithmetic properties of linear recurrence sequences over finite fields, and it is expected that the most interesting arithmetic questions occur in the connected setting considered here. The bound on the topological dimension of the compact group is needed to avoid Salem numbers, the familiar bane of several investigations in arithmetic and dynamics. Removing this bound on the face of it would involve subtle Diophantine problems involving linear forms in logarithms. The third way in which we restrict the cases we deal with concerns a subset $S$ of a countable collection $P$ of places of a number field. We are able to handle the situations in which $S$ is finite or infinite but extremely thin, and the case in which $P\setminus S$ is finite. Understanding the general case seems to require different techniques.

## 2 One-dimensional solenoids

A one-dimensional solenoid $X$ has a Pontryagin dual group isomorphic to a subgroup of $\mathbb{Q}$. Given an automorphism $\theta:X\rightarrow X$ of a one-dimensional solenoid, the dual group naturally carries the structure of a module over a ring of the form $\mathbb{Z}[r^{\pm 1}]$, where $r\in\mathbb{Q}^{\times}$ and multiplication by $r$ corresponds to application of the dual automorphism $\widehat{\theta}$. To avoid trivial (from a dynamical point of view, non-ergodic) automorphisms, we assume $r\neq\pm 1$ throughout. For a more detailed account of these systems, we refer to the papers of Chothi, Everest and the third author [3] and the recent survey by Staines et al. [12]. Relevant background and references for all the results we will need on linear recurrence sequences may be found in the monograph of Everest, van der Poorten, Shparlinski and the third author [6].

There is a convenient formula for $\operatorname{\mathsf{F}}_{\theta}(n)$, which we shall use as the basis for our discussion. Since there may be uncountably many non-conjugate automorphisms of one-dimensional solenoids that share the same zeta function (we refer to Miles [11, Ex. 1] for an example), this not only avoids complex classification problems for these systems but has the added advantage that no background in algebraic dynamics is needed to access the main results of this section; instead the formula (1) below serves as a starting point.

Let $\mathcal{P}(\mathbb{Q})$ denote the set of rational primes. For any $x\in\mathbb{Q}$ and $S\subset\mathcal{P}(\mathbb{Q})$, write $|x|_{S}=\prod_{p\in S}|x|_{p}$. Miles [11, Th. 3.1] shows that there is a distinguished set of primes $T\subset\mathcal{P}(\mathbb{Q})$ such that $\operatorname{\mathsf{F}}_{\theta}(n)=|r^{n}-1|_{T}^{-1}$, for all $n\geqslant 1$, and that $|r|_{p}=1$ for all $p\in T$ (see Miles [11, Rmk. 1]). Therefore, by the Artin product formula (see Weil [25, Sec. IV.4] for a complete treatment of the valuation theory of number fields used here) we have

$$\operatorname{\mathsf{F}}_{\theta}(n)=|r^{n}-1|\cdot|r^{n}-1|_{S}, \tag{1}$$

where $S=\mathcal{P}(\mathbb{Q})\setminus T$. Furthermore, $|r|_{p}\neq 1$ necessarily implies that $p\in S$.

If $T=\varnothing$, then we obtain the trivial sequence $(1,1,\dots)$, so we assume that $T\neq\varnothing$ throughout. In this section, we do not discuss further the problem of determining which dynamical systems give rise to the same formula (1), it is sufficient to note that for any $r\neq\pm 1$ and any $S\subset\mathcal{P}(\mathbb{Q})$ with $|r|_{p}=1$ for all $p\in\mathcal{P}(\mathbb{Q})\setminus S$, the automorphism $x\mapsto rx$ on the ring $R=\mathbb{Z}[\frac{1}{p}:p\in S]$ dualizes to an automorphism $\theta$ of the solenoid $X=\widehat{R}$, and its sequence of periodic point counts is given by (1). We refer to [3] for further details of this construction.

From now on, we assume that $r\in\mathbb{Q}\setminus\{\pm 1\}$ is fixed and consider the sequences $(f_{S})$ defined by $f_{S}(n)=|r^{n}-1|\cdot|r^{n}-1|_{S}$ for $n\geqslant 1$ that arise by varying the set $S$. We also write $F_{S}(z)=\sum_{n\geqslant 1}f_{S}(n)z^{n}$ for the associated ordinary generating function. We are able to concentrate on the ordinary generating function rather than the zeta function (and hence have more ready access to the theory of linear recurrence sequences) because of the following fundamental relationship.

**Lemma 1** Let $F(z)=\sum_{n\geqslant 1}\operatorname{\mathsf{F}}_{\theta}(n)z^{n}$. If $\zeta_{\theta}$ is rational then $F$ is rational. If $\zeta_{\theta}$ has analytic continuation beyond its circle of convergence, then so too does $F$. In particular, the existence of a natural boundary at the circle of convergence for $F$ implies the existence of a natural boundary for $\zeta_{\theta}$.

**Proof 1** This follows from the fact that $F(z)=z\zeta_{\theta}^{\prime}(z)/\zeta_{\theta}(z)$. ∎

In order to handle the sequence $f_{S}=(f_{S}(n))$ more easily, we need a way to evaluate expressions of the form $|r^{n}-1|_{p}$ when $|r|_{p}=1$. To this end, the following lemma is useful, and we state this in the more general setting of number fields, since this will be needed in the next section. Moreover, it will be necessary to deal with number fields of unknown degree for the putative linear recurrence sequences that arise inside arguments by contradiction. Let $\mathbb{K}$ be an algebraic number field, and let $\mathcal{P}(\mathbb{K})$ denote the set of places of $\mathbb{K}$. For a place $v\in\mathcal{P}(\mathbb{K})$ with $|\xi|_{v}=1$, let $\mathfrak{K}_{v}$ denote the residue class field, let $m_{v}$ denote the multiplicative order of the image of $\xi$ in $\mathfrak{K}_{v}^{\times}$, and let $\varrho_{v}$ denote the residue degree. We assume that $|\cdot|_{v}$ is normalized so that the Artin product formula holds (we refer to Ramakrishnan and Valenza [19] or Weil [25, Sec. IV.4] for the details).

**Lemma 2** Let $p$ be the characteristic of $\mathfrak{K}_{v}$. There exists a non-negative integer constant $D_{v}\geqslant 0$ and a rational constant $C_{v}>0$, such that for any $n\in\mathbb{N}$,

$$|\xi^{n}-1|_{v}=\left\{\begin{array}[]{ll}1&\textrm{ if }m_{v}\nmid n,\\
C_{v}|n|_{p}^{\varrho_{v}}&\textrm{ if }m_{v}\mid n\mbox{ and }\operatorname{ord}_{p}(n)>D_{v},\end{array}\right.$$

and $|\xi^{n}-1|_{v}$ assumes at most finitely many values otherwise.

**Proof 2** See [10, Lem. 4.9], for example. ∎

**Remark 3** The proof of [10, Lem. 4.9] shows in fact that $D_{v}$ is the least positive integer $D$ such that

$$|\xi^{m_{p}p^{D+1}}-1|_{v}=|p|_{v}|\xi^{m_{p}p^{D}}-1|_{v},$$

and also that

$$C_{v}=|p|_{v}^{-D_{v}}|\xi^{m_{p}p^{D_{v}}}-1|_{v}.$$

Furthermore, in the particular case $\mathbb{K}=\mathbb{Q}$, $D_{p}=0$ when $p>2$, and $D_{p}\in\{0,1\}$ when $p=2$.

We begin by establishing precisely when $F_{S}$ is rational.

**Theorem 4** The function $F_{S}$ is rational if and only if $|r|_{p}\neq 1$ for all $p\in S$.

**Proof 3** Let $S^{\prime}=\{p\in S:|r|_{p}=1\}$ and $S^{\prime\prime}=\{p\in S:|r|_{p}>1\}$. Then

$$f_{S}(n)=|r^{n}-1||r|_{S^{\prime\prime}}^{n}f(n),$$

where $f(n)=|r^{n}-1|_{S^{\prime}}$. If $r=a/b$, then without loss of generality we can assume that $a>|b|$ because $\zeta_{\theta}=\zeta_{\theta^{-1}}$. Then

$$|r^{n}-1||r|_{S^{\prime\prime}}^{n}=a^{n}-b^{n}\Rightarrow f_{S}(n)=(a^{n}-b^{n})f(n), \tag{2}$$

and this shows immediately that $F_{S}$ is rational if $S^{\prime}=\varnothing$.

To prove the converse, we assume that $S^{\prime}\neq\varnothing$ and aim to show that the sequence $f_{S}$ does not satisfy a linear recurrence over $\mathbb{Q}$, which will in turn imply that $F_{S}$ is irrational.

To begin with, assume that $S$ is finite, so the sequence $f=(f(n))$ lies in a finitely generated extension of $\mathbb{Z}$. For a contradiction, assume that $f_{S}$ is given by a linear recurrence relation. Then, using (2) and the Hadamard quotient theorem, it follows that $f$ also satisfies a linear recurrence relation. Let $q$ be a rational prime not in $S$, and define

$$n(e)=q^{e}\prod_{p\in S^{\prime}}m_{p}p^{D_{p}},$$

where $D_{p}$ is as in Lemma 2 and $e\geqslant 1$. Applying Lemma 2, we see that

$$f(kn(e))=f(n(e))$$

whenever $k$ is coprime to $n(e)$. Hence the sequence $f$ assumes infinitely many values infinitely often, and so it cannot satisfy a linear recurrence by a result of Myerson and van der Poorten [14, Prop. 2], giving a contradiction.

Now assume that $S$ is infinite and recall that $S\neq\mathcal{P}(\mathbb{Q})$. Using the Artin product formula and (2), if $T=\mathcal{P}(\mathbb{Q})\setminus S^{\prime}$, then

$$f_{S}(n)f_{T}(n)=|r^{n}-1||r^{n}-1|_{S^{\prime\prime}}=|r^{n}-1||r|^{n}_{S^{\prime\prime}}=a^{n}-b^{n}.$$

Note that both $f_{S}$ and $f_{T}$ are positive integer sequences and the product sequence $f_{S}f_{T}$ satisfies a linear recurrence over $\mathbb{Q}$. Moreover, by the Hadamard quotient theorem, $f_{S}$ satisfies a linear recurrence over $\mathbb{Q}$ if and only if $f_{T}$ satisfies a linear recurrence over $\mathbb{Q}$.

Hence, if either $f_{S}$ or $f_{T}$ satisfies a linear recurrence, it follows that for $n$ sufficiently large we have

$$f_{S}(n)\ =\ \sum_{i=1}^{d}P_{i}(n)\alpha_{i}^{n} \tag{3}$$

and

$$f_{T}(n)\ =\ \sum_{j=1}^{e}Q_{j}(n)\beta_{j}^{n}, \tag{4}$$

for some natural numbers $d$ and $e$ and rational polynomials

$$P_{1},\ldots,P_{d},Q_{1},\ldots,Q_{e},$$

and algebraic numbers $\alpha_{1},\ldots,\alpha_{d},\beta_{1},\ldots,\beta_{e}$. Let $N$ be a nonzero natural number with the property that $NP_{i}$ and $NQ_{j}$ are integer polynomials and $N\alpha_{i}$ and $N\beta_{j}$ are algebraic integers for $i,j\in\{1,\ldots,d\}\times\{1,\ldots,e\}$. We let $N^{\prime}$ denote the product of the norms of $\alpha_{1},\ldots,\alpha_{d}$ and $\beta_{1},\ldots,\beta_{e}$.

Let $p$ be a prime number that does not divide $abNN^{\prime}$. We may then regard $\alpha_{1},\ldots,\alpha_{d},\beta_{1},\ldots,\beta_{e}$ as elements of the algebraic closure $\overline{\mathbb{Q}}_{p}$, and since $p$ does not divide $N$, we have that

$$|\alpha_{i}|_{p},|\beta_{j}|\leqslant 1$$

for $(i,j)\in\{1,\ldots,d\}\times\{1,\ldots,e\}$. Moreover, since $p$ does not divide $N^{\prime}$, we have

$$|\alpha_{i}|_{p}=|\beta_{j}|_{p}=1$$

for $(i,j)\in\{1,\ldots,d\}\times\{1,\ldots,e\}$. Let $G\in\mathbb{Q}[x]$ be the monic polynomial of smallest degree that has $\alpha_{1},\ldots,\alpha_{d},\beta_{1},\ldots,\beta_{e}$ as zeros. Then, by construction, $G$ has no coefficients with denominators divisible by $p$ when written in lowest terms. We note that $G$ modulo $p$ splits in some extension $\mathbb{F}_{q}$ of $\mathbb{F}_{p}$, so there is some $k\geqslant 0$ such that

$$|\alpha_{i}^{p^{k}}-\alpha_{i}|_{p}<1$$

and

$$|\beta_{j}^{p^{k}}-\beta_{j}|_{p}<1$$

for $(i,j)\in\{1,\ldots,d\}\times\{1,\ldots,e\}$. In particular, we have $|\alpha_{i}^{p^{k}-1}-1|_{p}<1$ for $i\in\{1,\ldots,d\}$ and $|\beta_{j}^{p^{k}-1}-1|_{p}<1$ for $j\in\{1,\ldots,e\}$. We also have

$$|P_{i}(p^{k}-1)-P_{i}(-1)|_{p}<1$$

and

$$|Q_{j}(p^{k}-1)-Q_{j}(-1)|_{p}<1$$

for $(i,j)\in\{1,\ldots,d\}\times\{1,\ldots,e\}$ (simply because $P_{i}$ and $Q_{j}$ are integral polynomials). It follows from (3) and (4) that $p$ divides $f_{S}(p^{k}-1)$ if and only if $p$ divides $\sum_{i=1}^{d}P_{i}(-1)$ and $p$ divides $f_{T}(n)$ if and only if $p$ divides $\sum_{j=1}^{e}Q_{i}(-1)$. Since $f_{S}(p^{k}-1)f_{T}(p^{k}-1)=a^{p^{k}-1}-b^{p^{k}-1}\equiv 0~(\bmod\,p)$, we see that

$$\left(\sum_{i=1}^{d}P_{i}(-1)\right)\left(\sum_{j=1}^{e}Q_{i}(-1)\right)\equiv 0~(\bmod\,p)$$

for all sufficiently large primes $p$. Hence one of $\sum_{i=1}^{d}P_{i}(-1)$ and $\sum_{j=1}^{e}Q_{j}(-1)$ must be zero. Without loss of generality, assume that $\sum_{i=1}^{d}P_{i}(-1)=0$. This means that $p$ divides $f_{S}(p^{k}-1)$ for every prime $p$ that does not divide $abNN^{\prime}$. In particular, $p\not\in S$ for any such prime $p$.

Thus we may assume that $S$ is finite and non-empty, and this case has been handled already. ∎

We record two curious consequences for the special case of one-dimensional solenoids.

**Corollary 5** The function $F_{S}$ is rational if and only if the associated zeta function is rational.

**Proof 4** The proof above shows that if $F_{S}$ is rational then $f_{S}(n)=a^{n}-b^{n}$ with $a>|b|\geqslant 1$, in which case $\zeta_{\theta}(z)=\frac{1-bz}{1-az}$. The other implication is covered by Lemma 1. ∎

**Corollary 6** If $F_{S}$ has radius of convergence $1$, then $F_{S}$ has the unit circle as a natural boundary.

**Proof 5** The theorem above shows that if $F_{S}$ is rational, then $f_{S}(n)=a^{n}-b^{n}$, where $a>|b|\geqslant 1$, so $F_{S}$ has radius of convergence $\frac{1}{a}<1$. Thus, $F_{S}$ having radius of convergence $1$ implies that $F_{S}$ is irrational, and the result follows from the Pólya–Carlson Theorem itself. ∎

As an example of Corollary 6, consider the case where $\mathcal{P}(\mathbb{Q})\setminus S$ is finite and non-empty, so $f_{S}(n)$ grows polynomially in $n$ (as $f_{S}$ corresponds to a sequence of periodic point counts for a system of finite combinatorial rank [4]), and $F_{S}$ has radius of convergence $1$. Then the corollary shows that $F_{S}$ has a natural boundary. Corollary 6 also applies to many of the cases where $S$ is infinite, but it is not straightforward to exibit examples.

We now turn our attention to finite $S$, for which the radius of convergence of $F_{S}$ is always strictly less than $1$. It will be useful to consider certain rational functions that arise from congruence conditions, especially for our subsequent work involving Lambert series. The following (a generating function analogue of the Euler product construction for certain Dirichlet series) is readily established using a simple application of the inclusion-exclusion principle.

**Lemma 7** For a finite set of rational primes $S$, the function $H_{S}(z)=\sum_{n\geqslant 1}z^{n}$, where $n$ runs over all positive integers with $p\nmid n$ for all $p\in S$, is a rational function of the form

$$\sum_{I\in\mathcal{I}}\frac{d_{I}z^{k_{I}}}{1-z^{k_{I}}},$$

where $\mathcal{I}=\mathcal{I}(S)$ is a finite indexing set, $d_{I}\in\{-1,1\}$, and each $k_{I}\in\mathbb{N}$ is divisible only by primes appearing in $S$.

For a singleton set, we write more briefly $H_{\{p\}}=H_{p}$. Thus, for example,

$$H_{3}(z)=\displaystyle\frac{z}{1-z}-\frac{z^{3}}{1-z^{3}}.$$

The next example is a simplified account of the case considered by Everest, Stangoe and the third author [5]. It gives a simple illustration of the irrational case in Theorem 4, and the functional equation found may be used to show the existence of a natural boundary in this case.

**Example 8** For $r=2$, consider $F_{\{2,3\}}$, which is the ordinary generating function for the periodic point sequence for the map dual to $x\mapsto 2x$ on $\mathbb{Z}[\frac{1}{6}]$. For this simple example, we can establish a functional equation to show that $F_{\{2,3\}}$ has a natural boundary. Let

$$F(z)=\sum_{n\geqslant 1}|2^{n}-1|_{3}z^{n},$$

so that $F_{\{2,3\}}(z)=F(2z)-F(z)$. Since $F$ has radius of convergence $1$, showing that the unit circle is a natural boundary for $F$ is enough to prove that the circle $|z|=\frac{1}{2}$ is a natural boundary for $F_{\{2,3\}}$. Since

$$F(z)=\frac{1}{3}\sum_{2\mid n}|n|_{3}z^{n}+\sum_{2\nmid n}z^{n},$$

we have $F(z)=\frac{1}{3}G(z^{2})+H_{2}(z)$, where $G(z)=\sum_{n\geqslant 1}|n|_{3}z^{n}$. Furthermore, since $H_{2}$ is rational, it is enough to show that $G$ has the natural boundary $|z|=1$ to establish this for $F$. Writing $n=3^{e}k$, where $e\geqslant 0$ and $3\nmid k$, gives

$$G(z)=\sum_{e\geqslant 0}\frac{1}{3^{e}}\sum_{3\nmid k}z^{3^{e}k}=\sum_{e\geqslant 0}\frac{1}{3^{e}}H_{3}(z^{3^{e}})=H_{3}(z)+\frac{1}{3}\sum_{e\geqslant 0}\frac{1}{3^{e}}H_{3}(z^{3^{e+1}}).$$

It follows that $G(z)=H_{3}(z)+\frac{1}{3}G(z^{3})$. Using this functional equation inductively, we deduce that there are dense singularites of $G$ on the unit circle, occuring at $3^{e}$-th roots of unity, $e\in\mathbb{N}$.

In general, it is difficult to establish functional equations of the same sort to demonstrate a natural boundary. However, for finite sets $S$, we are nonetheless able to identify distinguished singularites on the circle of convergence for $F_{S}$ that lead to a natural boundary, by means of the following calculation.

**Theorem 9** Let $S$ be a finite set of rational primes such that $|r|_{p}=1$ for all $p\in S$, and let $F(z)=\sum_{n\geqslant 1}|r^{n}-1|_{S}z^{n}$. Then there is a constant $E(S)>0$ such that for any $q\in S$ and any $\delta\in\mathbb{Z}[1/q]$, with the possible exception of finitely many values of $\delta$,

$$\left|F(\lambda\exp(2\pi\delta i))\right|\rightarrow\infty$$

as $\lambda\rightarrow 1^{-}$ whenever $|\delta|_{q}>q^{E(S)}$.

**Proof 6** Let $m_{p}$ denote the multiplicative order of $r$ modulo $p$ for any prime $p$ in $S$, and note that $|r^{n}-1|_{p}\neq 1$ if and only if $m_{p}\mid n$ by Lemma 2. Let $T$ comprise the set of primes in $S$ together with all those that divide $m_{p}$ for some $p\in S$. Choose $\delta\in\mathbb{Z}[1/q]$ with

$$-\operatorname{ord}_{q}(\delta)>E(S)=1+\max\{\operatorname{ord}_{t}(m_{p}):t\in T,p\in S\}$$

and set $E=-\operatorname{ord}_{q}(\delta)-1$. We wish to consider the behaviour of $F(z)$ when

$$z=\lambda\exp(2\pi\delta i)$$

and $\lambda\rightarrow 1^{-}$. To do this, we will split up the sum defining $F$ as follows.

Let

$$J=\left\{\textstyle\prod_{p\in T}p^{e_{p}}:0\leqslant e_{p}<E\mbox{ for all }p\in T\right\}$$

and for any $j\in J$, let $N(j)$ denote the set of positive integers $n$ such that

$$\operatorname{ord}_{p}(n)=\operatorname{ord}_{p}(j)$$

for all $p\mid j$ and $\operatorname{ord}_{p}(n)\geqslant E$ for all $p\in T$ with $p\nmid j$, so that $\{N(j)\}_{j\in J}$ forms a partition of $\mathbb{N}$. Notice that

$$m_{p}\mid n\mbox{ for some }n\in N(j)\Longleftrightarrow m_{p}\mid n\mbox{ for all }n\in N(j)$$

for any $p\in S$. Furthermore, if we define

$$S(j)=\{p\in S:p\nmid j\mbox{ and }m_{p}\mid n\mbox{ for some }n\in N(j)\},$$

then by Lemma 2, for all $n\in N(j)$,

$$|r^{n}-1|_{S}=c_{j}|n|_{S(j)}$$

for some non-negative rational constant $c_{j}$. Hence, we can write

$$\begin{aligned}F(z)&=&\sum_{j\in J}\sum_{n\in N(j)}c_{j}|n|_{S(j)}z^{n}\\ &=&\underbrace{\sum_{j:S(j)\neq\varnothing}c_{j}\sum_{n\in N(j)}|n|_{S(j)}z^{n}}_{G(z)}+\sum_{j:S(j)=\varnothing}c_{j}\sum_{n\in N(j)}z^{n}.\end{aligned}$$

The second series on the right-hand side (given by summands for which $S(j)$ is empty) is a rational function with radius of convergence $1$ by Lemma 7, so has only finitely many singularities on the circle of convergence $|z|=1$. Therefore, for all but finitely many choices of $\delta\in\mathbb{Z}[1/q]$, this second series is bounded as $\lambda\rightarrow 1^{-}$. From now on assume that $\delta$ has been chosen so as to avoid these singularities. To demonstrate the required conclusion of the theorem, it is sufficient to show that $|G(z)|\rightarrow\infty$ as $\lambda\rightarrow 1^{-}$. For ease of notation, we now omit the clause $S(j)\neq\varnothing$ when writing $G(z)$.

For any $j\in J$, let

$$U(j)=\left\{\textstyle\prod_{p\in S(j)}p^{e_{p}}:e_{p}\geqslant E\mbox{ for all }p\in S(j)\right\},$$

and

$$j^{\prime}=j\prod_{p\in T\setminus S(j):p\nmid j}p^{E}.$$

Note that any $n\in N(j)$ can be written uniquely in the form $n=uj^{\prime}k$ with $u$ in $U(j)$ and $p\nmid k$ for all $p\in S^{\prime}(j)=S(j)\cup\{p:p\mid j\}$. Hence,

$$G(z)=\sum_{j}\sum_{u\in U(j)}\frac{c_{j}}{u}\sum_{k}z^{uj^{\prime}k}, \tag{5}$$

where $k$ runs through all positive integers with $p\nmid k$ for all $p\in S^{\prime}(j)$. Consider first the terms in the series for which $\operatorname{ord}_{q}(uj)>E$. In this case, $z^{uj^{\prime}k}=\lambda^{uj^{\prime}k}$ and the inner sum comprises strictly positive real terms, and diverges as $\lambda\rightarrow 1^{-}$. To complete the proof, we will show that the sum of the remaining terms in the series for $G(z)$ is bounded. For these terms, we have $\operatorname{ord}_{q}(uj)\leqslant E$.

First suppose $q\nmid uj$, so $q\not\in S(j)$ and $q\nmid j$, which implies that $q\not\in S^{\prime}(j)$. Using Lemma 7 for the corresponding terms of $G(z)$, the inner sum in (5) may be written as $H_{S^{\prime}(j)}(z^{uj^{\prime}})$. Moreover, the rational expression given in Lemma 7 shows that

$$|H_{S^{\prime}(j)}(z^{uj^{\prime}})|\leqslant\sum_{I\in\mathcal{I}(S^{\prime}(j))}\frac{1}{|1-z^{uj^{\prime}k_{I}}|}, \tag{6}$$

and since $q\not\in S^{\prime}(j)$, $\operatorname{ord}_{q}(uj^{\prime}k_{I})=\operatorname{ord}_{q}(uj^{\prime})=E$. Thus there is a constant $M(\delta,j)>0$ such that

$$|1-z^{uj^{\prime}k_{I}}|>M(\delta,j).$$

Therefore, using (5) and (6), the sum of terms of $G(z)$ for which $q\nmid uj$ is bounded in absolute value by

$$\sum_{j}\sum_{u\in U(j)}\frac{c_{j}|\mathcal{I}(S^{\prime}(j))|}{M(\delta,j)u}=\sum_{j}\frac{c_{j}|\mathcal{I}(S^{\prime}(j))|}{M(\delta,j)}\prod_{p\in S(j)}\frac{1}{p^{E}(1-1/p)}.$$

It remains to consider the terms of $G(z)$ for which $0<\operatorname{ord}_{q}(uj)<E$. In this case, $\operatorname{ord}_{q}(uj)=\operatorname{ord}_{q}(j)>0$, so $q\in S^{\prime}(j)$. Let $S^{\prime\prime}(j)=S^{\prime}(j)\setminus\{q\}$, and notice that we may write

$$\begin{align*}H_{S^{\prime}(j)}(w)&=&H_{S^{\prime\prime}(j)}(w)-H_{S^{\prime\prime}(j)}(w^{q}) \tag{7}\\ &=&\sum_{I\in\mathcal{I}(S^{\prime\prime}(j))}d_{I}\left(\frac{w^{k_{I}}}{1-w^{k_{I}}}-\frac{w^{qk_{I}}}{1-w^{qk_{I}}}\right)\\ &=&\sum_{I\in\mathcal{I}(S^{\prime\prime}(j))}d_{I}\left(\frac{w^{k_{I}}+w^{2k_{I}}+\dots+w^{(q-1)k_{I}}}{1-w^{qk_{I}}}\right),\end{align*}$$

where, $q\nmid k_{I}$ for all $I\in\mathcal{I}(S^{\prime\prime}(j))$.

Once again, for the terms of $G(z)$ with $0<\operatorname{ord}_{q}(uj)<E$, the inner sum in (5) is $H_{S^{\prime}(j)}(z^{uj^{\prime}})$, and using (7) we obtain the bound

$$|H_{S^{\prime}(j)}(z^{uj^{\prime}})|\leqslant\sum_{I\in\mathcal{I}(S^{\prime\prime}(j))}\frac{q-1}{|1-z^{uj^{\prime}qk_{I}}|}. \tag{8}$$

Furthermore, since

$$\operatorname{ord}_{q}(uj^{\prime}qk_{I})=1+\operatorname{ord}_{q}(uj)\leqslant E,$$

there is a constant $M(\delta,j)>0$ such that $|1-z^{uj^{\prime}qk_{I}}|>M(\delta,j)$. Just as before we can use (5) and (8), to obtain a bound for the remaining terms of $G(z)$. ∎

**Corollary 10** If $S$ is finite and $F_{S}$ is irrational, then the circle of convergence of $F_{S}$ is a natural boundary for the function.

**Proof 7** Exactly as in the proof of Theorem 4, and without loss of generality, we can assume that $f_{S}(n)$ is given by (2). Then, as in Example 8, write

$$F_{S}(z)=F(az)-F(bz),$$

where $F$ is given by Theorem 9. Since $a>|b|$ and since $F$ has the unit circle as a natural boundary, this shows that $F_{S}$ has the circle $|z|=\frac{1}{a}$ as a natural boundary. ∎

In the next section we will give an alternative proof of Corollary 10 for higher-dimensional solenoids based on the Pólya–Carlson Theorem. However, this method does not explicitly reveal why the natural boundary occurs in the way that Theorem 9 does.

To conclude this section, we consider the occurrence of natural boundaries for certain infinite sets of primes $S$. We begin with the following application of Fabry’s gap Theorem (see Segal [7, Sec. 6.4]).

**Lemma 11** Let $a>1$ and let $g(n)$ be an integer-valued sequence satisfying $g(n)\leqslant a^{n}$ for all $n\geqslant 1$. Suppose that $g(n)$ does not satisfy a linear recurrence and suppose that for every real number $s>1$ there is a sequence of natural numbers $n_{1}<n_{2}<\cdots~$ with $n_{j}/j\to\infty$ such that $g(n)<s^{n}$ for $n\not\in\{n_{1},n_{2},\ldots\}$. Then there is some $R\in[\frac{1}{a},1]$ such that $\sum_{n\geqslant 1}g(n)z^{n}$ admits the circle $|z|=R$ as its natural boundary.

**Proof 8** Let

$$R^{-1}=\limsup_{n\rightarrow\infty}g(n)^{1/n}$$

and notice that $\frac{1}{a}\leqslant R\leqslant 1$. If $R=1$, then the Pólya–Carlson theorem immediately gives us the result. Let $s\in(1,\frac{1}{R})$, let $N$ denote the set of natural numbers $n$ such that $g(n)<s^{n}$, and write $\{n_{1},n_{2},\ldots\}$ for the complement of $N$ in the natural numbers. By assumption $n_{j}/j\to\infty$. Let

$$G(z)=\sum_{n\geqslant 1}g(n)z^{n}$$

and

$$G_{N}(z)=\sum_{n\in N}g(n)z^{n}.$$

Then $G_{N}$ has radius of convergence at least $\frac{1}{s}$, which is strictly greater than $R$. Hence the set of singularities of $G(z)-G_{N}(z)$ that lie on the circle of radius $R$ is identical to the set of singularities of $G(z)$ on the circle of radius $R$. However

$$G(z)-G_{N}(z)=\sum_{j}g(n_{j})z^{n_{j}}$$

has the circle of radius $R$ as its natural boundary by Fabry’s gap Theorem. ∎

**Lemma 12** Let $p$ be a rational prime such that $|r|_{p}=1$. Then there is an integer constant $A$ depending only on $r$ such that

$$|r^{n}-1|_{p}^{-1}<\left(\frac{\log(n)}{n}+\frac{\ell_{p}\log(A)}{n}\right)^{n},$$

where $\ell_{p}$ denotes the smallest natural number $n$ for which $|r^{n}-1|_{p}<\frac{1}{2}$.

**Proof 9** First note that if $p>2$, $|r^{n}-1|_{p}<1/2\Longleftrightarrow|r^{n}-1|_{p}<1$, so $\ell_{p}=m_{p}$, where $m_{p}$ is as in Lemma 2, but this is not the case if $p=2$. If $n$ is not a multiple of $\ell_{p}$, then $|r^{n}-1|_{p}^{-1}\leqslant 2$, by Lemma 2 and Remark 3, so the result is immediate. For $n$ a multiple of $\ell_{p}$, write $n=\ell_{p}p^{e}k$ where $p\nmid k$ and $e\geqslant 0$. Then, by Lemma 2 and Remark 3,

$$|r^{n}-1|_{p}^{-1}=|r^{\ell_{p}p^{e}k}-1|_{p}^{-1}\leqslant\ell_{p}|r^{\ell_{p}}-1|_{p}^{-1}p^{e}\leqslant A^{\ell_{p}}p^{e},$$

where $A$ is the height of $r$ (so $A$ is an integer constant depending only on $r$ and is independent of $p$). Furthermore,

$$A^{\ell_{p}}p^{e}=\left(\frac{e\log(p)+\ell_{p}\log(A)}{n}\right)^{n},$$

giving the desired result since $e\log(p)\leqslant\log(n)$. ∎

**Theorem 13** Let $S$ be a set of primes such that $\mathcal{P}(\mathbb{Q})\setminus S=\{p_{1}<p_{2}<\cdots\}$ is infinite and satisfies

$$\frac{\log(p_{n+1})}{p_{n}}\longrightarrow\infty$$

as $n\to\infty$. Then $F_{S}$ admits some circle of radius $R\leqslant 1$ as its natural boundary.

**Proof 10** Let $T=\mathcal{P}(\mathbb{Q})\setminus S=\{p_{1}<p_{2}<\dots\}$. By our earlier assumptions on $S$, $|r|_{p}=1$ for all $p\in T$. Furthermore $f_{S}(n)=|r^{n}-1|_{T}^{-1}$ by the Artin product formula.

Let $s>1$ and let $C$ be a natural number with $2\log(A)/C<\log(s)/2$, where $A$ is the constant appearing in Lemma 12. For each $k$, we let $\ell_{k}$ denote the smallest natural number such that $|r^{\ell_{k}}-1|_{p_{j}}<1/2$. Note that $A^{\ell_{k}}>p_{k}$ and so $\ell_{k}>\log(p_{k})$. On the other hand, $\ell_{k}\leqslant p_{k}-1$, when $p_{k}\neq 2$. Since

$$p_{k}={\rm o}(\log(p_{k+1}))$$

and $\ell_{k+1}>\log(p_{k+1})$, we see that $\ell_{k+1}/\ell_{k}\to\infty$.

Assume that $k$ is large enough to ensure that $\ell_{i}>C\ell_{i-1}$ for $i\geqslant k$ and

$$\ell_{k-1}>\max\{C\ell_{1},\ldots,C\ell_{k-2}\}.$$

Let $n$ be a natural number in $\{\ell_{k-1},\ldots,\ell_{k}-1\}$ that is not in $\{\ell_{k-1}j:j\leqslant C\}$. Then we have $f_{S}(n)=\prod_{i<k}|r^{n}-1|_{p_{i}}^{-1}$, since $p_{i}$ cannot divide $f_{S}(n)$ for $i\geqslant k$. Note that if $n$ is not a multiple of $\ell_{i}$ then $|r^{n}-1|_{p_{i}}^{-1}\geqslant 1/2$; if $n$ is a multiple of $\ell_{i}$ then $|r^{n}-1|_{p_{i}}^{-1}\leqslant s_{i}^{n}$, where $s_{i}\leqslant\log(n)/n+\ell_{i}\log(A)/n$, by Lemma 12. Hence

$$\frac{\log(f_{S}(n))}{n}\leqslant\sum_{i<k}\left(\frac{\log(n)}{n}+\frac{\ell_{i}\log(A)}{n}\right)\leqslant\frac{k\log(n)}{n}+\sum_{i<k}\frac{\ell_{i}\log(A)}{n}.$$

Since $\ell_{i}/\ell_{i-1}\to\infty$, we see that for $n$ sufficiently large we must have

$$\frac{\log(f_{S}(n))}{n}<\left\{\begin{array}[]{ll}k\log(n)/n+2\ell_{k-1}\log(a)/n&\mbox{ if }\ell_{k-1}\mid n,\\
k\log(n)/n+{\rm o}(1)&\mbox{ if }\ell_{k-1}\nmid n.\end{array}\right.$$

If $n$ is a multiple of $\ell_{k-1}$ then we must have $n>C\ell_{k-1}$ by construction, and hence in either case we have

$$\frac{\log(f_{S}(n))}{n}<\frac{k\log(n)}{n}+\frac{\log(s)}{2}$$

for $k$ sufficiently large. We claim that $k={\rm o}(n/\log(n))$. To see this, it is sufficient to show that $n={\rm o}(k\log(k))$. But $n\geqslant\ell_{k-1}$ and $\ell_{k-1}>\log(p_{k-1})$; moreover, by assumption, $\log(\log(p_{k-1})))>p_{k-3}$ for $k$ sufficiently large and since $p_{k-3}$ is necessarily greater than $k$ for $k$ large, we have

$$n\geqslant\ell_{k-1}\geqslant\log(p_{k-1})>\exp(k)$$

for $k$ large, giving the claim. It follows that for $k$ sufficiently large there are at most $C$ values of $n\in\{\ell_{k-1},\ldots,\ell_{k}-1\}$ for which we have $f_{S}(n)>s^{n}$. Hence there is some constant $B$ such that

$$|\{n<\ell_{k+1}:f_{S}(n)>s^{n}\}|\leqslant Ck+B.$$

Let $n_{1}<n_{2}<\cdots~$ be those natural numbers with the property that $f_{S}(n)>s^{n}$; that is, $f_{S}(n)>s^{n}$ if and only if $n=n_{i}$ for some $i$. Then, given a natural number $i$, there is some $k$ such that $Ck+B<i\leqslant C(k+1)+B$. By the remarks above we have $n_{i}>\ell_{k+1}$. Thus

$$\frac{n_{i}}{i}>\frac{\ell_{k+1}}{Ck+B+C}\to\infty$$

as $k\to\infty$, since we have shown that $\ell_{k}\geqslant\exp(k)$ for $k$ sufficiently large. The result now follows from Lemma 11, taking $g(n)=f_{S}(n)$ and noting that $g(n)$ does not satisfy a non-trivial linear recurrence by Theorem 4. ∎

## 3 Higher-dimensional groups

A compact connected abelian group $X$ of dimension $d\geqslant 1$ has a Pontryagin dual group $\widehat{X}$ that is a subgroup of $\mathbb{Q}^{d}$. For an automorphism $\theta:X\rightarrow X$, we use the following periodic point counting formula, taken from [11, Th. 1.1]. As before, $\operatorname{\mathsf{F}}_{\theta}(n)$ denotes the number of points fixed by the automorphism $\theta^{n}$, $\mathcal{P}(\mathbb{K})$ denotes the set of places of the number field $\mathbb{K}$, and for any set of places $S$ in $\mathcal{P}(\mathbb{K})$, we write $|x|_{S}=\prod_{v\in S}|x|_{v}$.

**Proposition 14** If $\theta:X\to X$ is an ergodic automorphism of a finite dimensional compact connected abelian group, then there exist algebraic number fields $\mathbb{K}_{1},\dots,\mathbb{K}_{k}$, sets of finite places $T_{j}\subset\mathcal{P}(\mathbb{K}_{j})$ and elements $\xi_{j}\in\mathbb{K}_{j}$, no one of which is a root of unity for $j=1,\dots,k$, such that

$$\operatorname{\mathsf{F}}_{\theta}(n)=\prod_{j=1}^{k}|\xi_{j}^{n}-1|_{T_{j}}^{-1}. \tag{9}$$

The fields $\mathbb{K}_{j}$ and sets of places $T_{j}$ appearing above depend only on $X$ and $\theta$, and are obtained by considering $\widehat{X}$ as a module over the Laurent polynomial ring $\mathbb{Z}[t^{\pm 1}]$, where the module structure is given by identifying multiplication by $t$ with the application of the dual map $\widehat{\theta}$ (a standard procedure for the study of automorphisms of compact abelian groups, see Schmidt [21] for an overview). The precise method for obtaining the formula is constructive and is described in [11, Sec. 4]; it is useful to note from this that $\mathbb{K}_{j}=\mathbb{Q}(\xi_{j})$, $j=1,\dots,k$. As in the one-dimensional case, applying the Artin product formula to (9) gives

$$\operatorname{\mathsf{F}}_{\theta}(n)=\prod_{j=1}^{k}|\xi_{j}^{n}-1|_{P_{j}^{\infty}\cup S_{j}}, \tag{10}$$

where $P_{j}^{\infty}$ denotes the set of infinite places of $\mathbb{K}_{j}$ and $S_{j}=\mathcal{P}(\mathbb{K}_{j})\setminus T_{j}$. It is also worth noting that [11, Rmk. 1] implies that $|\xi_{j}|_{v}=1$ for all $v\in T_{j}$, $j=1,\dots,k$, as $\theta$ is an automorphism. The main result of this section is the following.

**Theorem 15** Under the assumptions of Proposition 14, suppose that the product in (10) only involves finitely many places and that $|\xi_{j}|_{v}\neq 1$ for all $v$ in $P_{j}^{\infty}$ and $j=1,\dots,k$. Then $\zeta_{\theta}$ is either rational or has a natural boundary at its circle of convergence, and the latter occurs if and only if $|\xi_{j}|_{v}=1$ for some $v\in S_{j}$, $1\leqslant j\leqslant k$.

The condition that $|\xi_{j}|_{v}\neq 1$ for all $v\in P_{j}^{\infty}$, $j=1,\dots,k$, is equivalent to the statement that none of the $\xi_{j}$ have algebraic conjugates on the unit circle. Hence, for example, the theorem applies if each $\xi_{j}$ is a Pisot number. We remark that we do not believe the avoidance of conjugates on the unit circle is necessary for the dichotomy stated in the theorem, but it is essential in the proof we provide. Nonetheless, we obtain the following generalization of Corollary 10.

**Corollary 16** If the dimension of $X$ is at most $3$ and the product in (10) comprises finitely many places, then $\zeta_{\theta}$ is rational or has a natural boundary at the circle of convergence.

**Proof 11** If the dimension of $X$ is at most 3 then each of the field extensions $\mathbb{K}_{j}|\mathbb{Q}$ has degree at most 3. Therefore, if any algebraic conjugate of any $\xi_{j}$ lies on the unit circle then $\xi_{j}$ must be a root of unity. However, this is precluded by the hypothesis of Proposition 14. ∎

For the proof of Theorem 15 we use the following.

**Lemma 17** Let $S$ be a finite list of places of algebraic number fields and, for each $v\in S$, let $\xi_{v}$ be a non-unit root in the appropriate number field such that $|\xi_{v}|_{v}=1$. Then the function

$$F(z)=\sum_{n\geqslant 1}f(n)z^{n},$$

where $f(n)=\prod_{v\in S}|\xi_{v}^{n}-1|_{v}$ for $n\geqslant 1$, has the unit circle as a natural boundary.

**Proof 12** We will use the notation of Lemma 2. First note that $F$ has radius of convergence $1$. For any function $G$ that is analytic inside the unit circle and which can be analytically continued beyond it, both $G^{\prime}$ and $z\longmapsto zG^{\prime}(z)$ can also be analytically continued beyond it.

Assume, for the purposes of a contradiction, that $F$ has analytic continuation beyond the unit circle. Let $\varrho=\sum_{v\in S}\varrho_{v}$ be the sum of all the residue degrees, and repeat the process of differentiating then multiplying by $z$ precisely $\varrho$ times, beginning with the function $F$ and finally obtaining the function $\sum_{n\geqslant 1}n^{\varrho}f(n)z^{n}$, which by construction is analytic in a region strictly containing the open unit disc (by our initial observation). So too then is the function $G$ defined by

$$G(z)=C\sum_{n\geqslant 1}n^{\varrho}f(n)z^{n},$$

where $C=\prod_{v\in S}C_{v}^{-1}$, the constant $C_{v}$ being given by Remark 3. Note that

$$\limsup_{n\rightarrow\infty}(n^{\varrho}f(n))^{1/n}=1,$$

so $G$ also has radius of convergence $1$.

We claim that $Cn^{\varrho}f(n)$ is a positive integer for all $n\geqslant 1$. To see this, it is enough to notice that $C_{v}^{-1}n^{\varrho_{v}}|\xi^{n}-1|_{v}$ is a positive integer for all $n\geqslant 1$, which is shown by Lemma 2. Since $G$ has integer coefficients, radius of convergence $1$ and analytic continuation beyond the unit circle, it is a rational function by the Pólya–Carlson Theorem. Furthermore, $H(z)=C\sum_{n\geqslant 1}n^{\varrho}z^{n}$ defines a rational function, and $F$ is the Hadamard quotient of $G$ by $H$. Since the sequence of coefficients $f=(f(n))$ is drawn from a finitely generated ring over $\mathbb{Z}$, the Hadamard quotient theorem implies that $F$ is also a rational function. Therefore, $f$ is given by a linear recurrence sequence.

Let $p_{v}$ denote the characteristic of the residue field $\mathfrak{K}_{v}$ and let $q$ be a rational prime coprime to all $p_{v}$ for each $v\in S$. Proceeding as in the proof of Theorem 4, define $n(e)=q^{e}\prod_{v\in S}m_{v}p_{v}^{D_{v}}$, where $D_{v}$ is given by Lemma 2 and $e\in\mathbb{N}$. Then $f(kn(e))=f(n(e))$ whenever $k$ is coprime to $n(e)$. Hence, the sequence $f$ takes on infinitely many values infinitely often, which is not possible for a linear recurrence sequence by the result of Myerson and van der Poorten [14]. This contradiction means that the assumption that $F$ has analytic continuation beyond the unit circle is untenable.∎

**Proof 13 (of Theorem 15)** Let $S_{j}^{\prime}=\{v\in S_{j}:|\xi_{j}|_{v}\neq 1\}$, let

$$f(n)=\prod_{j=1}^{k}|\xi_{j}^{n}-1|_{S_{j}\setminus S_{j}^{\prime}},$$

and let

$$g(n)=\prod_{j=1}^{k}|\xi_{j}^{n}-1|_{P_{j}^{\infty}\cup S_{j}^{\prime}}.$$

So, $\operatorname{\mathsf{F}}_{\theta}(n)=f(n)g(n)$ by (10). By the ultrametric property

$$g(n)=\prod_{j=1}^{k}|\xi_{j}|^{n}_{S_{j}^{\prime\prime}}|\xi_{j}^{n}-1|_{P_{j}^{\infty}},$$

where $S_{j}^{\prime\prime}=\{v\in S_{j}:|\xi_{j}|_{v}>1\}$. Extending the method of Smale [23] for toral automorphisms, we can expand the product over infinite places using an appropriate symmetric polynomial (see for example [10, Lem. 4.1]) to obtain an expression of the form

$$g(n)=\sum_{I\in\mathcal{I}}d_{I}w_{I}^{n}, \tag{11}$$

where $\mathcal{I}$ is a finite indexing set, $d_{I}\in\{-1,1\}$ and $w_{I}\in\mathbb{C}$.

Moreover, since $|\xi_{j}|_{v}\neq 1$ for all $v\in P_{j}^{\infty}$, $j=1,\dots,k$, there is a dominant term $w_{J}$ in the expansion (11), for which

$$|w_{J}|=\prod_{j=1}^{k}|\xi_{j}|_{S_{j}^{\prime\prime}}\prod_{v\in P_{j}^{\infty}}\max\{|\xi_{j}|_{v},1\}=\prod_{j=1}^{k}\prod_{v\in P_{j}^{\infty}\cup\mathcal{P}(\mathbb{K}_{j})}\max\{|\xi_{j}|_{v},1\},$$

and $|w_{J}|>|w_{I}|$ for all $I\neq J$ (note that $\log|w_{J}|$ is the topological entropy, as given by [8]). Furthermore, by (11),

$$\zeta_{\theta}(z)=\exp\left(\sum_{I\in\mathcal{I}}d_{I}\sum_{n\geqslant 1}\frac{f(n)(w_{I}z)^{n}}{n}\right).$$

If $S_{j}\setminus S_{j}^{\prime}=\varnothing$ for all $j=1,\dots,k$, then $f(n)\equiv 1$, and it follows immediately that $\zeta_{\theta}$ is rational.

Now suppose that $S_{j}\setminus S_{j}^{\prime}\neq\varnothing$ for some $j$. As noted in Lemma 1, we need only exhibit a natural boundary at the circle of convergence for

$$\sum_{I\in\mathcal{I}}d_{I}\sum_{n\geqslant 1}f(n)(w_{I}z)^{n}$$

to exibit one for $\zeta_{\theta}(z)$. Moreover, $\limsup_{n\rightarrow\infty}f(n)^{1/n}=1$, so for each $I\in\mathcal{I}$, the series

$$\sum_{n\geqslant 1}f(n)(w_{I}z)^{n}$$

has radius of convergence $|w_{I}|^{-1}$, and since $|w_{J}|^{-1}<|w_{I}|^{-1}$ for all $I\neq J$, this means that it suffices to show that the circle of convergence $|z|=|w_{J}|^{-1}$ is a natural boundary for $\sum_{n\geqslant 1}f(n)(w_{I}z)^{n}$. But this is the case precisely when $\sum_{n\geqslant 1}f(n)z^{n}$ has the unit circle as a natural boundary, and this has already been dealt with by Lemma 17. ∎

We conclude with the following example.

**Example 18** Suppose $X$ is a two dimensional solenoid, so $\widehat{X}\hookrightarrow\mathbb{Q}^{2}$. Consider an automorphism $\theta:X\rightarrow X$ dual to multiplication by the matrix $A=\left(\begin{smallmatrix}2&1\\
1&1\end{smallmatrix}\right)$ on $\widehat{X}$. In the case $X=\mathbb{T}^{2}$, $\theta$ is the well-known cat map which has dynamical zeta function

$$\zeta_{\theta}(z)=\frac{(1-z)^{2}}{(1-\xi z)(1-\eta z)}, \tag{12}$$

where $\xi=(3+\sqrt{5})/2$ and $\eta=\xi^{-1}=(3-\sqrt{5})/2$. More generally, the method of [11, Sec. 4] shows that there are natural $\mathbb{Z}[\xi^{\pm 1}]$-module embeddings $\mathbb{Z}[\xi^{\pm 1}~]\hookrightarrow\widehat{X}\hookrightarrow\mathbb{Q}(\xi)$, where $\widehat{X}$ is considered as a $\mathbb{Z}[\xi^{\pm 1}]$-module by identifying multiplication by $A$ with multiplication by $\xi$. Dynamically, this means that the cat map on $\mathbb{T}^{2}$ is always an algebraic factor of $(X,\theta)$. Furthermore, the places appearing in (10) are a subset of $\mathcal{P}^{\infty}(\mathbb{Q}(\xi))\cup\mathcal{P}(\mathbb{Q}(\xi))$ and, by expanding the product over infinite places, this formula simplifies to

$$\operatorname{\mathsf{F}}_{\theta}(n)=(\xi^{n}+\eta^{n}-2)|\xi^{n}-1|_{S},$$

where $S$ is the set of places $v\in\mathcal{P}(\mathbb{Q}(\xi))$ for which $|\cdot|_{v}$ is unbounded on $\widehat{X}$ under the natural embedding $\widehat{X}\hookrightarrow\mathbb{Q}(\xi)$. In the case $S=\varnothing$, $\zeta_{\theta}$ is given by (12). In any other case when $S$ is finite, $\zeta_{\theta}$ is shown to have a natural boundary on the circle $|z|=\eta$ by Theorem 15.

## References

- [1] J. Buzzi, ‘Some remarks on random zeta functions’, *Ergodic Theory Dynam. Systems* 22 (2002), no. 4, 1031–1040.
- [2] F. Carlson, ‘Über ganzwertige Funktionen’, *Math. Z.* 11 (1921), no. 1-2, 1–23.
- [3] V. Chothi, G. Everest, and T. Ward, ‘$S$-integer dynamical systems: periodic points’, *J. Reine Angew. Math.* 489 (1997), 99–132.
- [4] G. Everest, R. Miles, S. Stevens, and T. Ward, ‘Dirichlet series for finite combinatorial rank dynamics’, *Trans. Amer. Math. Soc.* 362 (2010), no. 1, 199–227.
- [5] G. Everest, V. Stangoe, and T. Ward, ‘Orbit counting with an isometric direction’, in *Algebraic and topological dynamics*, in *Contemp. Math.* 385, pp. 293–302 (Amer. Math. Soc., Providence, RI, 2005).
- [6] G. Everest, A. van der Poorten, I. Shparlinski, and T. Ward, *Recurrence sequences*, in *Mathematical Surveys and Monographs* 104 (American Mathematical Society, Providence, RI, 2003).
- [7] F. Grunewald and D. Segal, ‘Decision problems concerning $S$-arithmetic groups’, *J. Symbolic Logic* 50 (1985), no. 3, 743–772.
- [8] D. A. Lind and T. Ward, ‘Automorphisms of solenoids and $p$-adic entropy’, *Ergodic Theory Dynam. Systems* 8 (1988), no. 3, 411–419.
- [9] A. Manning, ‘Axiom ${\rm A}$ diffeomorphisms have rational zeta functions’, *Bull. London Math. Soc.* 3 (1971), 215–220.
- [10] R. Miles, ‘Zeta functions for elements of entropy rank-one actions’, *Ergodic Theory Dynam. Systems* 27 (2007), no. 2, 567–582.
- [11] R. Miles, ‘Periodic points of endomorphisms on solenoids and related groups’, *Bull. Lond. Math. Soc.* 40 (2008), no. 4, 696–704.
- [12] R. Miles, M. Staines, and T. Ward, *Dynamical invariants for group automorphisms*. `http://arxiv.org/abs/1306.6030`.
- [13] P. Moss, *The arithmetic of realizable sequences* (Ph.D. thesis, Univ. of East Anglia, 2003).
- [14] G. Myerson and A. J. van der Poorten, ‘Some problems concerning recurrence sequences’, *Amer. Math. Monthly* 102 (1995), no. 8, 698–705.
- [15] A. Pakapongpun and T. Ward, ‘Orbits for products of maps’, *Thai J. Math.* (2013). To appear.
- [16] G. Pólya, ‘Über gewisse notwendige Determinantenkriterien für die Fortsetzbarkeit einer Potenzreihe’, *Math. Ann.* 99 (1928), no. 1, 687–706.
- [17] A. J. v. d. Poorten, ‘Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions rationnelles’, *C. R. Acad. Sci. Paris Sér. I Math.* 306 (1988), no. 3, 97–102.
- [18] Y. Puri and T. Ward, ‘Arithmetic and growth of periodic orbits’, *J. Integer Seq.* 4 (2001), no. 2, Article 01.2.1, 18 pp.
- [19] D. Ramakrishnan and R. J. Valenza, *Fourier analysis on number fields*, in *Graduate Texts in Mathematics* 186 (Springer-Verlag, New York, 1999).
- [20] R. Rumely, ‘Notes on van der Poorten’s proof of the Hadamard quotient theorem. I, II’, in *Séminaire de Théorie des Nombres, Paris 1986–87*, in *Progr. Math.* 75, pp. 349–382, 383–409 (Birkhäuser Boston, Boston, MA, 1988).
- [21] K. Schmidt, *Dynamical systems of algebraic origin*, in *Progress in Mathematics* 128 (Birkhäuser Verlag, Basel, 1995).
- [22] S. L. Segal, *Nine introductions in complex analysis*, in *North-Holland Mathematics Studies* 208 (Elsevier Science B.V., Amsterdam, revised ed., 2008).
- [23] S. Smale, ‘Differentiable dynamical systems’, *Bull. Amer. Math. Soc.* 73 (1967), 747–817.
- [24] T. Ward, ‘Dynamical zeta functions for typical extensions of full shifts’, *Finite Fields Appl.* 5 (1999), no. 3, 232–239.
- [25] A. Weil, *Basic number theory*, in *Die Grundlehren der mathematischen Wissenschaften, Band 144* (Springer-Verlag New York, Inc., New York, 1967).
