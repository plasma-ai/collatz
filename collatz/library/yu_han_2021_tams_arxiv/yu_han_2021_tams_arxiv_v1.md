# Discrepancies of irrational rotations, binary expansions of powers of 3 and an improvement on Furstenberg’s slicing problem

Han Yu

## Abstract.

In this paper, we study binary expansions of powers of $3$ using discrepancy estimates for irrational rotations. We show that for almost all integers $k\in\mathbb{N},$ the positions of digit $1$ in the binary expansion of $3^{k}$, viewed as a sequence of integers, contains $3$-terms arithmetic progressions. The method we used to prove this result can be generalized to obtain a certain local structural result on intersections of $\times 2,\times 3$-invariant sets. In particular, we show that for $A_{2},A_{3}\in[0,1]$ being two closed sets which are $\times 2,\times 3$ invariant respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$, the intersection $A_{2}\cap A_{3}$ is uniformly sparse in a precise sense which we will also introduce in this paper.

*Key words and phrases:* dynamical system, binary-ternary indepandency, discrepancy

*2010 Mathematics Subject Classification* Primary: 11K55, 28A50, 28A80, 28D05, 37C45.

## 1. Introduction and motivation

Using ergodic theory, one can obtain many deep results in number theory which seem to be rather difficult to deal with directly with other number theoretic tools. Such connections between ergodic theory and number theory have a seen very rapid growth of interest. There are a lot materials in this field, for example [EKL06, Littlewood conjecture], [F67, rigidity of invariant sets], [M89, Oppenheim conjecture], [GT08, arithmetic progressions in primes]. In this paper, we shall make use of some discrepancy estimates for irrational rotations (see Section 5) and obtain some results about digit expansions in different bases (see Section 6). As a by-product, our method can also lead us to an improvement of a result recently proved in [S16], [W16] and drive us a step further towards a stronger form of Furstenberg’s slicing result. We shall discuss these matters in Section 7. In this section, we highlight some results in this paper and give some motivation for them as well. The results we list here will be discussed in detail later and here we state them without using any numerations but we point out where in this paper they will appear.

### 1.1. Number theory

Our motivating problem in this paper is the following conjecture.

**Conjecture 1.1.** For all but finitely many integers $k\geq 0$, the binary expansion of $3^{k}$ contains $3$-term arithmetic progressions of the digit $1$. More precisely, we write the binary expansion of $3^{k}$ as a sequence of digits in $\{0,1\}$ . Then the positions of the digit $1$, viewed as a subset of integers, contains $3$-term arithmetic progressions. For example $3^{23}=1010111101011010111101110100001001011$ can be viewed as the set

$$\{1,2,4,7,12,14,15,16,18,19,20,21,23,25,26,28,30,31,32,33,35,37\}.$$

Notice that we have counted the sequence from right to left.

This conjecture is closely related to Erdős’ ternary problem which asks whether all but only finitely many powers of $2$ contains at least one digit $1$ in ternary expansion, see [L09] and [DW16]. For the above Conjecture 1.1, we can show the following result labelled as Theorem 6.2 in Section 6. See Section 3 for the meaning of the big-oh notation appears in below.

**Theorem.** We consider the following set,

$$W=\{k\in\mathbb{N}:k\text{ fails to satisfy the statement of Conjecture \ref{ER}}\}.$$

Then for all $\epsilon>0$ we have the following estimate,

$$\#(W\cap[1,N])=O_{\epsilon}(N^{\epsilon}).$$

This means that counterexamples of Conjecture 1.1(if they exist) must be very rare. Here we used $\#A$ for the cardinality of a set $A$. Our method for proving Theorem 6.2 is rather straightforward. What lies in the heart of the proof is the unique ergodicity and discrepancy estimates of irrational rotations of $S^{1}.$ With a similar method, we can also show the following result (Theorem 6.5).

**Theorem.** Let $p,q$ be two distinct prime numbers and denote $d_{k,m}$ to be the number of digit ones in the first $m$ digits of $q$-ary expansion of $p^{k}.$ Then we have

$$\lim_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m(k)}}{m(k)}=\frac{1}{q}$$

for a sequence $m(k),k\geq 1$ non-decreasingly tending to $\infty$ and $m(k)\leq k\log p/\log q$ for each $n\geq 1.$

This result is related to Erdős ternary problem, we will give more discussions in Section 6.3. We note here that although we state the above theorem in terms of prime numbers, it is possible to consider general pairs of integers $p,q$ such that $\log p/\log q$ is an irrational number. We can replace digit one with any other digits in the statement of the above theorem. More generally, we can consider a certain block of digits. For example, one can study the appearance of digit block ${}^{\prime}120^{\prime}$ in ternary expansions of $2^{k},k\geq 3.$ Let $a$ be a finite sequence of digits over $\{0,\dots,q-1\}$ with length $l\geq 1$. Let $d_{k,m(k)}(a)$ be the number of appearances of $a$ among the first $m(k)$ digits in the $q$-ary expansion of $p^{k}.$ Then we have the following result

$$\lim_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m(k)}(a)}{m(k)}=\frac{1}{q^{l}}.$$

Intuitively we can say that $q$-ary expansions of $p^{k},k\geq 1$ are normal on average.

### 1.2. Dynamical system

Our method for proving Theorem 6.2 can be generalized to study some $\times 2,\times 3$ problems posed by Furstenberg. In particular, we shall illustrate a proof of the following stronger version of Furstenberg’s slicing result. In the statement, we encounter the notions of the Hausdorff dimension ($\dim_{\mathrm{H}}$), the Assouad dimension ($\dim_{\mathrm{A}}$), densities and sparseness and invariant sets. They are defined and discussed in details in Sections 3.7 and 3.8 (for dimensions and densities), Section 4.2 (for sparseness and the meaning of symbol $W(.)$) and Section 3.5 (for invariant sets). For concreteness, the results we list here are about $\times 2,\times 3\mod 1$ invariant sets. They still hold if we replace $2,3$ by $p,q$ respectively such that $\log p/\log q\notin\mathbb{Q}.$ The bound $O(N^{27s})$ below needs to be changed to $O(N^{C(p,q)s})$ with constants $C(p,q)$ depending on $p,q.$

**Theorem.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s<1/2$. Then let $l=l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be an intersection. The distance set $|l-l|$ is supersparse near $0$. Moreover, we have the following bound which is uniform with respect to $a\in\mathbb{N},$

$$\#(W(|l-l|)\cap[a+1,a+N])=O(N^{27s}).$$

**Theorem.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$. Then let $l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be an intersection. For all $a\in l_{u,v}$, $l_{u,v}$ is super sparse near $a$. Moreover, for each $\gamma>0,$ the following bound is uniform with respect to $|u|\in(\gamma,\gamma^{-1})$, $a\in l_{u,v},k\in\mathbb{N},$

$$\#(W(l_{u,v},a)\cap[k+1,k+N])=o(N).$$

The above results are proved later as Theorem 8.1 and Theorem 10.1. In Section 4.2 we shall prove some relations between sparseness and fractal dimensions. In particular, we show that being sparse implies having zero dimension but the converse is in general not true. The idea of proving the results is closely related to the method we use in proving Theorem 6.2 together with the help of Sinai’s factor theorem. In particular, we have the following weaker results as consequences,

- By Proposition 4.4: If $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s<1/27$ then $\mathcal{H}^{g}(l_{u,v})=0$ for the gauge function $g(x)=\exp(-(-\log x)^{27s}).$

- By Proposition 4.3: If $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$ then $\dim_{\mathrm{A}}l_{u,v}=0.$

In other words, $l_{u,v}$ is actually far away from having positive dimension if $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}$ is small. The above weaker consequences already revisit partially the results (see Section 7) in [S16] and [W16] on Furstenberg’s slicing conjecture. We note here that one can modify Wu’s and Shmerkin’s methods to show that $\dim_{\mathrm{A}}l_{u,v}=0$ as well. We will illustrate Wu’s method in Section 12.7 since it is closely related to what is in this paper. One could obtain the following uniform version of dimension estimate by Theorem 10.1, Proposition 4.3 and the discussions below Proposition 4.3.

**Corollary 1.2 (A uniform estimate for the upper box dimension).** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$. For each pair of real numbers $u,v$ with $u\neq 0,$ let $l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be the intersection. Let $\gamma>0$ be fixed. For each $\epsilon>0$ there is an integer $N_{\epsilon}$ such that whenever $|u|\in(\gamma,\gamma^{-1}),v\in\mathbb{R}$

$$N(l_{u,v},2^{-N})\leq 2^{\epsilon N}$$

for all $N\geq N_{\epsilon}.$

It is probably possible to extend the above results to situations when $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}\geq 1.$ However, in this case one cannot hope to obtain any sparseness result in the sense of Definition 4.2. In fact if $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}>1$, then by Marstrand slicing theorem [M99, Theorem 10.10] we see that there exist slices $l\cap A_{3}\times A_{2}$ with positive Hausdorff dimension. Then we see that there exist $x\in l\cap A_{3}\cap A_{2}$ such that $l\cap A_{3}\cap A_{2}$ is not sparse near $x$. In this case, one can consider a certain decomposition of the slices. If $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s\in[1,2],$ then either $\dim_{\mathrm{H}}A_{2}$ or $\dim_{\mathrm{H}}A_{3}$ is not smaller than $s-1.$ Assume the first case, then for each $\delta\in(0,\dim_{\mathrm{H}}A_{2}-(s-1))$ and $\epsilon>0$, by Lemma 11.1 we can find an integer $m$ and two closed $\times 2^{m}\mod 1$ sets $A^{\prime}_{2},A^{\prime\prime}_{2}$ such that:

- $A_{2}\subset A^{\prime}_{2}+A^{\prime\prime}_{2}\mod 1.$

- $|\dim_{\mathrm{H}}A^{\prime\prime}_{2}-(s-1+\delta)|<\epsilon.$

- $\dim_{\mathrm{H}}A^{\prime}_{2}+\dim_{\mathrm{H}}A_{3}<\dim_{\mathrm{H}}A_{2}-(s-1+\delta)+2\epsilon+\dim_{\mathrm{H}}A_{3}=1+2\epsilon-\delta.$

We choose $\epsilon=\delta/2$ in above and as a result we see that $\dim_{\mathrm{H}}A^{\prime}_{2}+\dim_{\mathrm{H}}A_{3}<1.$ Observe that

$$l_{u,v}=A_{2}\cap(uA_{3}+v)\subset(A^{\prime}_{2}+A^{\prime\prime}_{2})\cap(uA_{3}+v)=\bigcup_{t\in A^{\prime\prime}_{2}}(A^{\prime}_{2}+t)\cap(uA_{3}+v).$$

We see that $A^{\prime}_{2}\cap(uA_{3}+v)$ is super sparse near all $a\in A^{\prime}_{2}\cap(uA_{3}+v).$ In this way $l_{u,v}$ can be decomposed into a nearly $(s-1)$-dimensional family of subsets which are super sparse around every point they contained. This idea will be useful in a forthcoming sequel [BHY18] of this paper. For more details, see Section 11.

## 2. structure of this paper

In Section 3, we briefly recall some basic terminology from dynamical systems, notions of dimensions and densities of integer sequences. In Section 4, we introduce notions of sparseness and their connections with fractal dimensions. We point out the importance of Section 4.3, the dipole direction structure will be useful later. In Section 5, we prove some target hitting estimates using discrepancy theory. Having all basic ingredients ready at hand, we prove our main results in Section 6, 8. We present in Section 9 a version of Sinai’s factor theorem which is closely related to but different than the version which appeared in [W16, Section 6]. Then finally in Section 10, 11, we finish all the other proofs.

## 3. notation

### 3.1. Coordinate system and projections

Throughout this paper, when we are working in $\mathbb{R}^{2}$, it is always assumed that we take a certain Cartesian coordinate system with axis $X,Y$ and we write $\pi_{X}$ for the projection function on $X$-component and similar for $\pi_{Y}$. Conventionally, we write $X$ as the first coordinate. For example we have $\pi_{X}(1,2)=1.$

### 3.2. Filtrations, atoms and entropy

Let $X$ be a set with $\sigma$-algebra $\mathcal{X}.$ A filtration of $\sigma$-algebras is a sequence $\mathcal{F}_{n}\subset\mathcal{X},n\geq 1$ such that

$$\mathcal{F}_{1}\subset\mathcal{F}_{2}\subset\dots\subset\mathcal{X}.$$

Given a measurable map $S:X\to X$ and a finite measurable partition $\mathcal{A}$ of $X$, we denote $S^{-n}\mathcal{A}$ to be the following finite collection of sets (notice that $S$ might not be invertible)

$$\{S^{-n}(A):A\in\mathcal{A}\}.$$

Then we use $\vee_{i=0}^{n-1}S^{-i}\mathcal{A}$ to be the $\sigma$-algebra generated by $S^{-i}\mathcal{A},i\in[0,n-1].$ An atom in $\vee_{i=0}^{n-1}S^{-i}\mathcal{A}$ is a set $A$ that can be written as

$$A=\bigcap_{i}C_{i}$$

where for each $i\in\{0,\dots,n-1\}$, $C_{i}\in S^{-i}\mathcal{A}.$ In other words, an atom in $\vee_{i=0}^{n-1}S^{-i}\mathcal{A}$ can be also described as follows. Given a sequence $\{A_{i}\}_{i=0}^{n}\in\mathcal{A}^{n+1}$, we define the following set (which can be empty)

$$\{x\in X:x\in A_{0},S(x)\in A_{1},\dots,S^{n}(x)\in A_{n}\}.$$

The above set is an atom and all atoms have the above form. In this sense $\vee_{i=0}^{n-1}S^{-i}\mathcal{A}$ is generated by a finite partition $\mathcal{A}_{n-1}$ of $X$ which is finer than $\mathcal{A}.$ Let $\mu$ be a probability measure. Then we define the entropy of $\mu$ with respect to a finite partition $\mathcal{A}$ as follows

$$H(\mu,\mathcal{A})=-\sum_{A\in\mathcal{A}}\mu(A)\log\mu(A).$$

We define the entropy of $S$ as follows

$$h(S,\mu)=\lim_{n\to\infty}\frac{1}{n}H(\mu,\mathcal{A}_{n-1}),$$

where $\mathcal{A}$ is a partition such that $\vee_{i=1}^{\infty}S^{-i}\mathcal{A}=\mathcal{X}.$ Here we implicitly used Sinai’s entropy theorem, see [PY98, Lemma 8.8].

### 3.3. Dynamical systems and factors

A measurable dynamical system is denoted as $(X,\mathcal{X},S,\mu)$ where $X$ is a set with $\sigma$-algebra $\mathcal{X}$ and measure $\mu$ and a measurable map $S:X\to X.$ In case when $\mathcal{X}$ is clear in context (for example Borel $\sigma$-algebra in Borel spaces) then we do not explicitly write it down. Given two dynamical systems $(X,\mathcal{X},S,\mu),(X_{1},\mathcal{X}_{1},S_{1},\mu_{1})$, a measurable map $f:X\to X_{1}$ is called a factorization map and $(X_{1},\mathcal{X}_{1},S_{1},\mu_{1})$ is called a factor of $(X,\mathcal{X},S,\mu)$ if $\mu_{1}=f\mu$ and $f\circ S=S_{1}\circ f.$

### 3.4. Dynamics on product sets and components

Let $(X,S,\mu)$ be a measurable dynamical system with $X=X_{1}\times X_{2}.$ Denote the projection function $\pi_{1}:X\to X_{1}.$ Then the $X_{1}$ component of the measure $\mu$ is the projected measure $\pi_{1}\mu.$ Let $\mathcal{A}$ be a collection of subsets of $X$. The $X_{1}$ component of $\mathcal{A}$ is $\pi_{1}\mathcal{A}.$ In the case when $S$ is a product or skew-product of maps, namely, for $(x_{1},x_{2})\in X$, $S(x_{1},x_{2})=(S_{1}(x_{1}),S_{2}(x_{1},x_{2})),$ then $(X_{1},S_{1},\pi_{1}\mu)$ is a factor of $(X,S,\mu)$ and $\pi_{1}\mu$ is $S_{1}$-invariant if $\mu$ is $S$-invariant. We call $(X_{1},S_{1},\pi_{1}\mu)$ the $X_{1}$ component of $(X,S,\mu).$

### 3.5. $\times p\mod 1$ invariant sets

In this paper, given an integer $p\geq 2$, we use $A_{p}$ to denote an arbitrary closed $\times p\mod 1$ invariant subset of $[0,1]$. This is to say, for all $a\in A_{p}$, $\{pa\}\in A_{p}$, where $\{x\}$ is the fractional part of $x$. We say that $A_{p}$ is strictly invariant if $a\in A_{p}\iff\{pa\}\in A_{p}.$ For each closed $\times p\mod 1$ invariant set $A_{p}$, it is known ([F08, Theorem 5.1]) that $\dim_{\mathrm{H}}A_{p}=\overline{\dim_{\mathrm{B}}}A_{p}$, where $\dim$ with different subscripts are notions of dimensions which will be defined below. In particular for any integers $p,q\geq 2$, $\dim_{\mathrm{H}}A_{p}\times A_{q}=\overline{\dim_{\mathrm{B}}}A_{p}\times A_{q}.$

### 3.6. Equidistribution

Let $X=\{x_{n}\}_{n\geq 1}$ be a sequence in $[0,1].$ We say that $X$ equidistributes in $[0,1]$ if for each interval $[a,b]\subset[0,1]$ we have the following result,

$$\lim_{N\to\infty}\frac{1}{N}\sum_{n=1}^{N}\mathbbm{1}_{[a,b]}(x_{n})=b-a=\lambda([a,b]),$$

where $\lambda$ is the Lebesgue measure on $[0,1].$

### 3.7. Dimensions

We will encounter (and have encountered) in this paper various notions of fractal dimensions. We briefly introduce the definitions. For more details on the Hausdorff and box dimensions, see [F05, Chapters 2,3] and [M99, Chapters 4,5]. For the Assouad dimension, see [F14]. We shall use $N(F,r)$ for the minimal covering number of a set $F$ in $\mathbb{R}^{n}$ with cubes of side length $r>0$.

#### 3.7.1. Hausdorff dimension

Let $g:[0,1)\to[0,\infty)$ be a continuous function such that $g(0)=0$. Then for all $\delta>0$ we define the following quantity

$$\mathcal{H}^{g}_{\delta}(F)=\inf\left\{\sum_{i=1}^{\infty}g(\mathrm{diam}(U_{i})):\bigcup_{i}U_{i}\supset F,\mathrm{diam}(U_{i})<\delta\right\}.$$

The $g$-Hausdorff measure of $F$ is

$$\mathcal{H}^{g}(F)=\lim_{\delta\to 0}\mathcal{H}^{g}_{\delta}(F).$$

When $g(x)=x^{s}$ then $\mathcal{H}^{g}=\mathcal{H}^{s}$ is the $s$-Hausdorff measure and Hausdorff dimension of $F$ is

$$\dim_{\mathrm{H}}F=\inf\{s\geq 0:\mathcal{H}^{s}(F)=0\}=\sup\{s\geq 0:\mathcal{H}^{s}(F)=\infty\}.$$

#### 3.7.2. Box dimensions

The upper box dimension of a bounded set $F$ is

$$\overline{\dim_{\mathrm{B}}}F=\limsup_{r\to 0}\left(-\frac{\log N(F,r)}{\log r}\right).$$

Similarly the lower box dimension of $F$ is

$$\underline{\dim_{\mathrm{B}}}F=\liminf_{r\to 0}\left(-\frac{\log N(F,r)}{\log r}\right).$$

If the limsup and liminf are equal we call this value the box dimension of $F$ and we denote it as $\dim_{\mathrm{B}}F.$

#### 3.7.3. Assouad and modified Assouad dimensions

The Assouad dimension of $F$ is

$$\begin{aligned}\dim_{\mathrm{A}}F=\inf\Bigg\{s\geq 0\,\,\colon\,(\exists\,C>0)\,(\forall&R>0)\,(\forall r\in(0,R))\,(\forall x\in F)\\ &N(B(x,R)\cap F,r)\leq C\left(\frac{R}{r}\right)^{s}\Bigg\},\end{aligned}$$

where $B(x,R)$ denotes the closed ball of centre $x$ and radius $R$.

The modified Assouad dimension of $F$ is

$$\dim_{\mathrm{mA}}F=\inf\left\{\sup_{i\in\mathbb{N}}\{\dim_{\mathrm{A}}F_{i}\}:F\subset\cup_{i}F_{i}\right\}.$$

In particularly any countable set has modified Assouad dimension $0$ and it is easy to see that

$$\dim_{\mathrm{mA}}F\leq\dim_{\mathrm{A}}F.$$

### 3.8. Densities of integer sequences

We also work with various notions of densities of integer sequences. Let $W\subset\mathbb{N}$ be a sequence of integers and we temporally denote

$$\#_{n}W=\#\{i\in[1,n]:i\in W\}.$$

We will not use the above notation anywhere else in this paper. It is only convenient to use here. Now we recall two notions of density for integer sequences.

**Definition 3.1.** The upper natural density of $W$ is defined as

$$\overline{d}(W)=\limsup_{n\to\infty}\frac{\#_{n}W}{n}.$$

Similarly, we define the lower natural density by replacing the above $\limsup$ with $\liminf$ and write it as $\underline{d}(W)$. If these two numbers coincide we call it the natural density of $W$ and write it as $d(W).$

**Definition 3.2.** The upper Banach density of $W$ is defined as

$$d_{B}(W)=\limsup_{k,M\to\infty}\frac{1}{k}(\#_{M+k-1}W-\#_{M}W).$$

### 3.9. The big $O$ and small $o$ notations

Let $f,g:\mathbb{N}\to[0,\infty)$ be two functions. We write

$$f=O(g)$$

if there exists positive number $C>0$ such that

$$f(k)\leq Cg(k)$$

for all $k\in\mathbb{N}.$ Similarly we write

$$f=o(g)$$

if for any $\epsilon>0$ there exists $N\in\mathbb{N}$ such that for all $k\geq N$ we have

$$f(k)\leq\epsilon g(k).$$

In some occasions there is another parameter set $S$ and we have functions $f,g:\mathbb{N}\times S\to[0,\infty).$ For each $c\in S$ and we write $f=O_{c}(g),o_{c}(g)$ to indicate that the above tendencies depend on the choice of $c.$ We say that $f=O(g),o(g)$ uniformly for $c\in S$ if the above tendencies do not depend on the choice of $c.$

### 3.10. Weak convergence of measures and the Portmanteau theorem

In Section 10, we need the notion of weak \* convergence of measures and the Portmanteau theorem. Let $\mu_{k},k\geq 1$ be a sequence of probability measures on a Borel space $X.$ We say that $\mu_{k}\to\mu$ in weak \* sense (or weakly) if for all bounded continuous functions $f:X\to\mathbb{R}$

$$\lim_{k\to\infty}\int_{X}fd\mu_{k}=\int_{X}fd\mu.$$

The following version of the Portmanteau theorem is taken from [K06, Theorem 13.16] and [Su14, Theorem 1.3].

**Theorem 3.3 (Portmanteau theorem).** Let $\mu_{k},k\geq 1$ be a sequence in $\mathcal{P}(X)$ (the space of Borel probability measures supported on $X$) where $X$ is a Borel space. Let $\mu\in\mathcal{P}(X).$ The following statements are equivalent:

- : $\mu_{k}\to\mu$ weakly;

- : $\limsup_{k}\mu_{k}(K)\leq\mu(K)$ for all closed subsets $K$ of $X$;

- : $\lim_{k\to\infty}\int_{X}fd\mu_{k}=\int_{X}fd\mu$ for bounded and $\mu$-almost everywhere continuous real valued functions $f$ on $X.$

There are a lot of other equivalent statements for the Portmanteau theorem, for more details, see [Su14] and the references therein. One particular use of the above result is related to invariant measures of almost continuous dynamical systems. More precisely, let $X$ be a compact metric space. Let $T:X\to X$ be a map (not necessary continuous). For each integer $n\geq 1,$ let $x_{n}\in X$ be arbitrarily chosen and let $\mu_{n}=(n+1)^{-1}\sum_{i=0}^{n}\delta_{T^{i}(x_{n})}$ be a sequence of probability measures on $X.$ Let $\mu$ be a weak \* limit point of this sequence. In the case when $T$ is continuous, we know that $\mu$ is $T$-invariant. This is the content of Kryloff-Bogoliouboff theorem. We can extend this result if $T$ is only assumed to be $\mu$-almost everywhere continuous. In fact, for any $f\in C(X),$ we have the following result for a sequence of integers $\{i_{k}\}_{k\geq 1}$ such that $i_{k}\to\infty$,

$$\int_{X}f(x)d\mu(x)=\lim_{k\to\infty}\int_{X}f(x)d\mu_{i_{k}}(x).$$

Now we want to consider the same for the function $f\circ T.$ It is continuous at where $T$ is continuous. Then we see that $f\circ T$ is $\mu$-almost everywhere continuous. We have the following result (by Theorem 3.3(3)),

$$\int_{X}f(T(x))d\mu(x)=\lim_{k\to\infty}\int_{X}f(T(x))d\mu_{i_{k}}(x)=\lim_{k\to\infty}\frac{1}{i_{k}+1}\sum_{i=0}^{i_{k}}f(T(T^{i}(x_{i_{k}}))).$$

The last term is equal to

$$\lim_{k\to\infty}\frac{1}{i_{k}+1}\left(\sum_{i=0}^{i_{k}}f(T^{i}(x_{i_{k}}))+f(T^{i_{k}+1}(x_{i_{k}}))-f(x_{i_{k}})\right)$$

which is the same as (recall that $f$ is bounded)

$$\lim_{k\to\infty}\frac{1}{i_{k}+1}\sum_{i=0}^{i_{k}}f((T^{i}(x_{i_{k}}))=\int_{X}f(x)d\mu(x).$$

This shows that $\mu$ is $T$-invariant. In general, it is not simple to show that $T$ is $\mu$-almost everywhere continuous. There are some special cases when this is possible to be checked, see for example [W16, Section 5.2].

## 4. preliminaries

### 4.1. Doubling measures

Later we shall use some facts about doubling measures. Here we are interested in doubling measures supported on compact subsets of $\mathbb{R}.$ We have the following result. The proofs can be found in [VK], [L98, Theorem 6.10] and [KRS12].

**Theorem 4.1.** Let $A\subset\mathbb{R}$ be a compact set. Then there is a doubling probability measure supported on $A$. Namely, there is a measure $\mu\in\mathcal{P}(A)$ and there exists an absolute constant (called the doubling constant for $\mathbb{R}$) $D\geq 1$ such that for all $a\in A$ and $r>0$,

$$0<\mu(B(x,2r))\leq D\mu(B(x,r))<\infty.$$

According to [L98, Section 6.13], the constant $D$ for $\mathbb{R}$ can be chosen to be $2\times 3\times 4\times 9^{5}.$

### 4.2. Sparseness

In this section, we introduce a new notion of the size of sets. Let $A\subset\mathbb{R}$ be a compact set, there are a lot of ways to describe the size of $A$, for example, the cardinality, the Lebesgue/Hausdorff measure and the Hausdorff, box, Assouad dimensions. We know that if $\overline{\dim_{\mathrm{B}}}A>0$ then $A$ must be infinite and the converse is in general not true. The point of this section is to introduce a notion of the size which interpolates between cardinality and fractal dimensions.

**Definition 4.2.** Let $l\subset\mathbb{R}$ be a compact set. We see that $l$ is (super) sparse near $0$ if

$$W(l)=\{k\in\mathbb{N}:l\cap([2^{-k-1},2^{-k}]\cup[-2^{-k},-2^{-k-1}])\neq\emptyset\}$$

has upper (Banach) density $0$. We call $W(l)$ the sparse index of $l$ near $0$. More generally given any $a\in l$, we define the sparse index of $l$ near $a$ by $W(l,a)=W(l-a)$ and we say that $l$ is (super) sparse near $a$ if and only if $l-a$ is (super) sparse near $0$. In general when $l\subset\mathbb{R}^{2}$ is contained in a line not parallel with the $Y$-coordinate axis, we define $W(l,a)$ as

$$W(l,a)=W(\pi_{Y}(l),\pi_{Y}(a)).$$

It is easy to see that (super) sparseness is insensitive with respect to scaling. That is to say, if $W(l,a)$ has upper natural density $0$, then for each real number $c\neq 0$, $W(cl,ca)$ also has natural density $0$. A similar result holds for upper Banach density as well.

Given any set $l\subset\mathbb{R}$, we denote $|l-l|$ as its distance set. Intuitively, if $|l-l|$ is sparse near $0$ then $l$ cannot be too large. A less restrictive notion is uniform sparseness. That is to say, for each $\delta>0,$ there is an integer $N_{\delta}$ such that $\#W(l,a)\cap[1,\dots,N]\leq\delta N$ for all $a\in l,N\geq N_{\delta}.$ Similar notion of uniform super sparseness can be formulated as well. In particular, if $|l-l|$ is (super) sparse then $l$ is uniformly sparse.

**Proposition 4.3.** Given any uniformly sparse set $l\subset\mathbb{R},$ we have $\overline{\dim_{\mathrm{B}}}l=0.$ If $l$ is uniformly super sparse then $\dim_{\mathrm{A}}l=0.$ The converse is in general not true. On the other hand, if $l$ is finite then it is uniformly super sparse.

*Proof.* The last conclusion is trivial. We now illustrate the third part. Let $l_{0}$ be the set $\{0\}\cup\{2^{-k}\}_{k\geq 0}\subset[0,1]$. We see that $\overline{\dim_{\mathrm{B}}}l_{0}=0$ but we can see that $l_{0}$ is not sparse near $0$ and therefore it is not uniformly sparse. Now we consider a general uniformly sparse set, for convenience, let $l\in[0,1]$. Then we see that the following set has $0$ upper natural density uniformly across $a\in l$,

$$W(l,a)=\{k\in\mathbb{N}:|l-l|\cap[2^{-k-1},2^{-k}]\neq\emptyset\}.$$

Since $l$ is compact we assume that it is contained in $[0,1]$. To bound the upper box dimension of $l$ we shall use Theorem 4.1 and find a doubling (with doubling constant $D>0$) probability measure supported on $l$. Let $a\in l$ be arbitrarily chosen and for any integer $n\geq 0$ we can find a nested sequence of intervals $a\in B(a,2^{-n})\subset\dots\subset B(a,1).$ Since we assumed that $l\subset[0,1]$ therefore we see that $\mu(B(a,1))=1.$ Now we make use of the uniform sparseness of $|l-l|$. It is clear that if $l\cap\overline{B(a,2^{-j})\setminus B(a,2^{-j-1})}\neq\emptyset$ then $j\in W(l,a)$. This means that $l\cap B(a,2^{-j})=l\cap B(a,2^{-j-1})$ if $j\notin W(l,a).$ Then we write

$$\mu(B(a,2^{-n}))=\mu(B(a,1))\prod_{j=0}^{n-1}\frac{\mu(B(a,2^{-j-1}))}{\mu(B(a,2^{-j}))}.$$

If $j\notin W(l,a)$ then $l\cap\overline{B(a,2^{-j})\setminus B(a,2^{-j-1})}=\emptyset$ therefore we see that,

$$\frac{\mu(B(a,2^{-j-1}))}{\mu(B(a,2^{-j}))}=1,$$

otherwise if $j\in W(l,a)$ we can still write

$$\frac{\mu(B(a,2^{-j-1}))}{\mu(B(a,2^{-j}))}\geq D^{-1}.$$

Since $W(l,a)$ has natural density $0$ uniformly across $a\in l,$ we see that for all $\epsilon>0$ there exist a $N_{\epsilon}$ such that for all $a\in l,N\geq N_{\epsilon}$ we have

$$\#W(l,a)\cap[1,N]\leq\epsilon N.$$

Then we see that for all $N\geq N_{\epsilon}$

$$\mu(B(a,2^{-N}))\geq D^{-\epsilon N}.$$

We can cover $l$ with disjoint intervals of length $2^{-N-1}$ and dentoe the collection of such intervals as $\mathcal{N}_{N+1}$, then for any $I\in\mathcal{N}_{N+1}$ there is a $a\in I\cap l$ such that $I\subset B(a,2^{-N})$ and therefore $\mu(I)\geq D^{-\epsilon(N)}.$ Since $\mu$ is a probability measure we see that

$$\#\mathcal{N}_{N+1}\leq D^{\epsilon N}.$$

This implies that $\overline{\dim_{\mathrm{B}}}l\leq\epsilon\log D/\log 2.$ and because $\epsilon$ can be arbitrarily chosen we see that $\overline{\dim_{\mathrm{B}}}l=0.$ The conclusion for the Asosuad dimension with the assumption of uniform super sparseness follows in a similar way. We will give more details for the Assouad dimension in the proof of Lemma 4.5. ∎

Since the doubling constant $D$ can be chosen independently with respect to $l$ we see that with the uniform sparseness assumption, for each $\epsilon>0$ there is an integer $N_{\epsilon}$ such that

$$N(l,2^{-n})\leq D^{\epsilon n}$$

for all $n\geq N_{\epsilon}.$ Therefore, if we have a collection of compact sets $\{l_{i}\}_{i\in\mathcal{I}}$ of $[0,1]$ and we assume uniform sparseness uniformly across $i\in\mathcal{I}$ then for each $\epsilon>0$ there is an integer $N_{\epsilon}$ and for all $n\geq N_{\epsilon},i\in\mathcal{I}$ we have

$$N(l_{i},2^{-n})\leq D^{\epsilon n}.$$

In general, if we can control $W(l,a)$ individually for all $a\in l$ then it is possible to say something about the Hausdorff measure of $A$ with respect to a certain gauge function.

**Proposition 4.4.** Let $l\subset[0,1]$ be a compact set. Let $f:[0,\infty)\to[0,\infty)$ be such that for all $a\in l$,

$$\#W(l,a)\cap[1,N]=o_{a}(f(N))\text{ as $N\to\infty.$}$$

We write a gauge function as $g(x)=\exp(-f(1-\log x/\log 2))$ for $x\in(0,1).$ Then we have $\mathcal{H}^{g}(A)<\infty.$

*Proof.* Since $l$ is compact we can find a doubling probability measure with doubling constant $D$ on it, see Theorem 4.1. Let $c>0$ be an arbitrarily chosen constant. Then for each $a\in l$, because of the sparseness of $l$ around $a$ with a similar argument as in the proof of Lemma 4.3 we see that there exists an integer $N_{a}$ such that whenever $N\geq N_{a}$ we have

$$\mu(B(a,2^{-N}))\geq D^{-f(N)/c}.$$

Since $l$ is compact we see that there is a finite collection of intervals of form $I_{a}=B(a,N_{a})$ that covers $l$. By Besicovich’s covering lemma([M99, Chapter 2, Section 7]) we see that there exists a absolute constant $C>0$ and for a finite subset $A$ of $l$ such that

$$\sum_{a\in A}D^{-f(N_{a})/c}\leq\sum_{a\in A}\mu(I_{a})\leq C.$$

Now we choose $c=\max\{\log D,1\}.$ Notice that $f(N_{a})=f(-\log 2^{-N_{a}}/\log 2)$ and $2^{-N_{a}+1}$ is the length of $D_{k_{a}}(a)$. Let $r_{a}$ be the length of $I_{a}$, we see that for an absolute constant $C>0$,

$$\sum_{a\in A}\exp(-f(1-\log r_{a}/\log 2))\leq C.$$

It is clear that we can bound $\max_{a\in A}r_{a}$ to be arbitrarily small. This implies that $\mathcal{H}^{g}(l)<\infty.$ ∎

In particular if $f(N)=o(N)$ then we see that $\dim_{\mathrm{H}}l=0$. If $f(N)=o(N^{\sigma})$ for $\sigma\in(0,1)$ then we can choose $g(x)=\exp(-(-\log x)^{\sigma}).$

Now if $l\subset[0,1]$ is super sparse near all $a\in l$ we can say something about its modified Assouad dimension.

**Proposition 4.5.** Let $l\subset[0,1]$ be a compact set such that for all $a\in l$, $l$ is super sparse near $a$ then

$$\dim_{\mathrm{mA}}l=0.$$

The converse is in general not true.

*Proof.* The converse part is seen with the same example $\{0\}\cap\{2^{-k}\}_{k\geq 1}$ as before. To prove the other direction, we first find a doubling measure on $l$ with doubling constant $D>0$. Fix an $\epsilon>0$, for each $a\in l$ there exists $M_{a}>0$ such that whenever $N>M_{a}$ and $k\in\mathbb{N}$ we have

$$\#W(l,a)\cap[k+1,k+N]\leq\epsilon N.$$

Now for each $M\in\mathbb{N}$ we construct the following set

$$l_{M}=\{a\in l:M_{a}=M\}.$$

Then we see that $\bigcup_{M\in\mathbb{N}}l_{M}=l.$ For each $M\in\mathbb{N}$ we want to show that $\dim_{\mathrm{A}}l_{M}=0$ and the result of this lemma will follow.

Now let $M$ be an arbitrarily chosen integer. For each $a\in l_{M}$ and two numbers $k_{1},k_{2}\geq 1$ such that $k_{2}-k_{1}+1\geq M$ we want to estimate $N(B(a,2^{-k_{1}})\cap l_{M},5\times 2^{-k_{2}+1}).$ We cover $B(a,2^{-k_{1}})\cap l_{M}$ with intervals of length $2^{-k_{2}+1}$ as $\bigcup_{b\in B(a,2^{-k_{1}})\cap l_{M}}B(b,2^{-k_{2}})$. Then we can choose a finite subcover and by Vitali’s covering theorem we can choose a finite collection of points $A\subset l_{m}$ such that

$$B(a,2^{-k_{1}})\cap l_{M}\subset\bigcup_{b\in A}B(b,5\times 2^{-k_{2}})$$

and for $b_{1},b_{2}\in A,b_{1}\neq b_{2}$

$$B(b_{1},2^{-k_{2}})\cap B(b_{2},2^{-k_{2}})=\emptyset.$$

Now for each $b\in A\subset l_{M}$ We can write down the following nested sequence of intervals,

$$b\in B(b,2^{-k_{2}})\subset B(b,2^{-k_{2}+1})\subset\dots\subset B(b,2^{-k_{1}})\subset B(b,2^{-k_{1}+1}).$$

Then we see that

$$\begin{aligned}\mu(B(b,2^{-k_{2}}))&=&\mu(B(b,2^{-k_{1}+1}))\frac{\mu(B(b,2^{-k_{1}}))}{\mu(B(b,2^{-k_{1}+1}))}\frac{\mu(B(b,2^{-k_{1}-1}))}{\mu(B(b,2^{-k_{1}}))}\\ \times&\dots&\times\frac{\mu(B(b,2^{-k_{2}+1}))}{\mu(B(b,2^{-k_{2}+2}))}\frac{\mu(B(b,2^{-k_{2}}))}{\mu(B(b,2^{-k_{2}+1}))}.\end{aligned}$$

Since $k_{2}-k_{1}+1\geq M$ and $b\in l_{M}$ we see that

$$\begin{aligned}&&\frac{\mu(B(b,2^{-k_{1}}))}{\mu(B(b,2^{-k_{1}+1}))}\times\dots\times\frac{\mu(B(b,2^{-k_{2}}))}{\mu(B(b,2^{-k_{2}+1}))}\\ &\geq&D^{-\epsilon(k_{2}-k_{1}-1)}.\end{aligned}$$

Then as a result we see that

$$\mu(B(b,2^{-k_{2}}))\geq\mu(B(b,2^{-k_{1}+1}))D^{-\epsilon(k_{2}-k_{1}+1)}.$$

Since for $b\in A$ the intervals $B(b,2^{-k_{2}})$ are disjoint and $B(b,2^{-k_{2}})\subset B(a,2^{-k_{1}+1})$ we see that

$$\mu(B(a,2^{-k_{1}+1}))\geq\sum_{b\in A}\mu(B(b,2^{-k_{2}}))\geq\sum_{b\in A}\mu(B(b,2^{-k_{1}+1}))D^{-\epsilon(k_{2}-k_{1}+1)}.$$

Furthermore we see that $B(a,2^{-k_{1}})\subset B(b,2^{-k_{1}+1})$ and therefore we have the following result

$$\mu(B(a,2^{-k_{1}+1}))\geq\sum_{b\in A}\mu(B(a,2^{-k_{1}}))D^{-\epsilon(k_{2}-k_{1}+1)}.$$

This implies that

$$\#A\leq D^{\epsilon(k_{2}-k_{1}+1)}\frac{\mu(B(a,2^{-k_{1}+1}))}{\mu(B(a,2^{-k_{1}}))}\leq D^{\epsilon(k_{2}-k_{1}+1)+1}.$$

Therefore we see that,

$$N(B(a,2^{-k_{1}})\cap l_{M},5\times 2^{-k_{2}+1})\leq D^{\epsilon(k_{2}-k_{1}+1)+1}.$$

Since the above holds for all $a\in l_{M}$ and all $k_{1},k_{2}$ such that $k_{2}-k_{1}+1\geq M$ we see that

$$\dim_{\mathrm{A}}l_{M}\leq\epsilon\frac{\log D}{\log 2}.$$

This implies that $\dim_{\mathrm{A}}l_{M}=0$ since $\epsilon$ can be arbitrarily small. This concludes the proof. ∎

### 4.3. Dipole set

Let $A\subset\mathbb{R}^{2}$ be a compact subset. Let $E\subset[0,2\pi]$ be a $\delta$-separated set of directions and for each $e\in E$ we can find $x_{e},y_{e}\in A$ such that

$$|y_{e}-x_{e}|\in[1/6,1.5]$$

and $y_{e}-x_{e}$ points towards the direction $e$. Then we see that $N(A,\delta)\geq 0.1\sqrt{\#E}.$ To see this, we only need to cover $A$ with disjoint $\delta$-cubes and if there is a $\delta$-cubes contains $M$ points of form $x_{e}$ then the corresponding $y_{e}$ are all at least $0.01\delta$-separated form each other and therefore $N(A,\delta)\geq 0.01M.$ On the other hand if non of the $\delta$-cubes contains more than $M$ many points of form $x_{e}$ then $N(A,\delta)\geq\#E/M.$ Then we see that for all integer $M$,

$$N(A,\delta)\geq\max\left\{0.01M,\#E/M\right\}\geq 0.1\sqrt{\#E}.$$

**Definition 4.6.** Let $A\subset\mathbb{R}^{2}$ be a compact subset, the dipole direction set of $A$ is defined as follows,

$$DD(A)=\left\{\frac{x-y}{|x-y|}:|x-y|\in[1/6,1.5],x,y\in A\right\}.$$

It is easy to see that when $A$ is compact $DD(A)$ is also compact. We have shown the following lemma.

**Lemma 4.7.** For all compact subset $A\subset\mathbb{R}^{2},$ we have the following result

$$\overline{\dim_{\mathrm{B}}}A\geq 0.5\overline{\dim_{\mathrm{B}}}DD(A).$$

## 5. Irrational rotations, discrepancy and target hitting

Let $\alpha\in(0,1)$ be an irrational number. Consider the rotation system $R_{\alpha}:[0,1]\to[0,1]$ defined as follows,

$$R_{\alpha}(x)=x+\alpha\mod 1.$$

Then for any compact subset $A\subset[0,1]$, by Birkhoff’s ergodic theorem([PY98, Theorem 10.6]) we see that for Lebesgue almost all $x\in[0,1],$

$$\lim_{N\to\infty}\frac{1}{N}\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(x))=\lambda(A),$$

where $\lambda$ is the Lebesgue measure on $[0,1].$ This implies that when $A$ is small we expect that $n\geq 0,R^{n}_{\alpha}(x)\in A$ happens not so often. It is known that the circle rotation system with irrational $\alpha$ is uniquely ergodic therefore it is expected that $R^{n}_{\alpha}(0)\in A$ happens not so often. The following result states this intuition more precisely. Notice that the compactness of $A$ is important because we want to use the unique ergodicity. For example we can take $A=\{\{n\alpha\}\}_{n\geq 1}$ and this is a countable set with Lebesgue measure $0$. By construction, $W$ (see below) is equal to the whole set of integer. In this case we know that $\overline{A}=[0,1].$

**Lemma 5.1.** Let $A\subset[0,1]$ be a compact set and for any irrational number $\alpha\in(0,1)$ we construct the following sequence,

$$W=\{k\in\mathbb{N}:R^{k}_{\alpha}(0)=\{k\alpha\}\in A\}.$$

Then the upper Banach density of $W$ is at most $\lambda(A).$

*Proof.* For any $\epsilon>0,$ we can cover $A$ with intervals $A\subset\bigcup_{i\in\mathcal{I}}I_{i}$ such that $\mathcal{I}$ is a finite set and

$$\sum_{i\in\mathcal{I}}\lambda(I_{i})\leq\lambda(A)+\epsilon.$$

Then we can approximate each $\mathbbm{1}_{I_{i}}$ with a continuous function $f_{i}:[0,1]\to[0,1]$ such that $f_{i}(x)=1$ for $x\in I_{i}$ and $f_{i}(x)=0$ for $x\notin(1+\epsilon)I_{i},$ where $(1+\epsilon)I_{i}$ is the interval with the same centre as $I_{i}$ but its length is equal to $(1+\epsilon)$ times that of $I_{i}.$ Then because of the unique ergodicity we see that for each $i\in\mathcal{I}$ and $x\in[0,1),$

$$\lim_{N\to\infty}\frac{1}{N}\sum_{i=0}^{N-1}f_{i}(R^{i}_{\alpha}(x))=\int f_{i}d\lambda.$$

Furthermore the above limit holds uniformly across $x\in[0,1).$ Therefore for each $i\in\mathcal{I}$ there is a number $N_{i}$ which does not depend on $x$ such that for each $N\geq N_{i}$ and $x\in[0,1),$

$$\frac{1}{N}\sum_{i=0}^{N-1}f_{i}(R^{i}_{\alpha}(x))\leq(1+\epsilon)\int f_{i}d\lambda\leq(1+\epsilon)^{2}\lambda(I_{i}).$$

Now let $N_{\epsilon}=\max_{i\in\mathcal{I}}N_{i}$ (this is where we use the finiteness of $\mathcal{I}$) and we see that for any integers $a,M$ such that $M\geq N_{\epsilon}$ we see that

$$W\cap[a+1,a+M]\subset\{k\in[a+1,a+M]:\{k\alpha\}\in A\}\subset\bigcup_{i\in\mathcal{I}}\{k\in[a+1,a+M]:\{k\alpha\}\in I_{i}\}.$$

Since $M\geq N_{\epsilon}$ for each $i\in\mathcal{I}$ we see that

$$\#\{k\in[a+1,a+M]:\{k\alpha\}\in I_{i}\}\leq\sum_{k=0}^{M-1}f_{i}(R^{i}_{\alpha}(R^{a}_{\alpha}(0)))\leq(1+\epsilon)^{2}\lambda(I_{i})M.$$

This implies that

$$\#W\cap[a+1,a+M]\leq\sum_{i\in\mathcal{I}}(1+\epsilon)^{2}\lambda(I_{i})M\leq(1+\epsilon)^{2}(\lambda(A)+\epsilon)M.$$

Since $\epsilon>0$ and $M>N_{\epsilon}$ can be chosen arbitrarily we see that the upper Banach density of $W$ is at most $\lambda(A).$

∎

It is natural to consider what happens when $A$ is small in dimension. For this purpose it is very natural to consider error terms in ergodic limits. To some extends, this is known as the discrepancy theory for irrational rotations. We write $\alpha$ in the form of continued fractions $[a_{1},a_{2},\dots,]$ and let $p_{n}/q_{n}$ be its partial fractions. Then we have the following inductive relation

$$q_{-1}=0,q_{1}=1,q_{n+1}=a_{n}q_{n}+q_{n-1},n\geq 1$$

It is known [O21] that for any integer $N\geq 1$ there is a unique expansion of the following form

$$N=\sum_{j=0}^{m}b_{j}q_{j},$$

where $m$ is determined by $q_{m}\leq N<q_{m+1}$ with integer coefficients

$$b_{j}\in[0,a_{j+1}]\text{ and }b_{j-1}=0\text{ if }b_{j}=a_{j+1}$$

for all $j\in\{0,\dots,m\}.$ Then for any interval $[0,x]\subset[0,1]$ we have the following estimate by [DT97, Corollary 1.64],

$$\left|\frac{1}{N}\sum_{n=0}^{N-1}\mathbbm{1}_{[0,x]}(R^{n}_{\alpha}(0))-x\right|\leq D_{N}(\alpha).$$

Here the error term (or discrepancy) $D_{N}(\alpha)$ satisfies $|D_{N}(\alpha)|\leq C\sum_{n\leq m}(a_{n}+b_{n})$ for an absolute constant $C>0$ that does not depend on the choices of $\alpha,x$ and $N.$ As a consequence, for any interval $[x,y]\subset[0,1]$ we see that

$$\left|\frac{1}{N}\sum_{n=0}^{N-1}\mathbbm{1}_{[x,y]}(R^{n}_{\alpha}(0))-(y-x)\right|\leq 2D_{N}(\alpha).$$

In general, we have $D_{N}(\alpha)\to 0$ for $N\to\infty.$ For some special cases, it is possible to have a better estimate for $D_{N}(\alpha).$ For example, when $\alpha\in[0,1]$ is a badly approximable number, namely there exists an integer $M>0$ and the continued fraction $[a_{1},a_{2},\dots]$ is such that $a_{i}\leq M$ for all integer $i\in\mathbb{N},$ then we see that

$$D_{N}(\alpha)=O_{\alpha}(N^{-1}\log N).$$

On the other hand, by [DT97, Theorem 1.72], for Lebesgue almost all $\alpha\in[0,1]$ we have

$$D_{N}(\alpha)=O_{\alpha}(N^{-1}\log N(\log\log N)^{2}).$$

In general, for a given $\alpha$, it is hard to determine $D_{N}(\alpha)$ and this is one of the most central topics in discrepancy theory. However, see [B15], for two integers $p,q>0$, in the case when $\alpha(p,q)=\log p/\log q\notin\mathbb{Q}$ there are numbers $C(\alpha),c(\alpha)>0$ such that for all integers $n,m\geq 1$

$$\left|\alpha-\frac{m}{n}\right|\geq c(\alpha)\frac{1}{n^{C(\alpha)}}.$$

The best known example in this kind is when $\alpha=\log 2/\log 3$ and in this case, see [R85, proposition and formula (6)(7) on page 160] the above inequality can be written as

$$\left|\alpha-\frac{m}{n}\right|\geq 0.00000000000001\frac{1}{n^{14.3}}.$$

The key point for the inequality $(1)$ is that for any two different integers $i_{1},i_{2}$ we have

$$|\{i_{1}\alpha\}-\{i_{2}\alpha\}|=|i_{1}\alpha-i_{2}\alpha-M_{1}+M_{2}|,$$

where $M_{1}=\lfloor i_{1}\alpha\rfloor,M_{2}=\lfloor i_{2}\alpha\rfloor$. Then we see that

$$|i_{1}\alpha-i_{2}\alpha-M_{1}+M_{2}|=|i_{1}-i_{2}|\left|\alpha-\frac{M_{1}-M_{2}}{i_{1}-i_{2}}\right|,$$

as we can assume that $i_{1}>i_{2}$, the following inequality holds,

$$|\{i_{1}\alpha\}-\{i_{2}\alpha\}|=|i_{1}-i_{2}|\left|\alpha-\frac{M_{1}-M_{2}}{i_{1}-i_{2}}\right|\geq c(\alpha)\frac{1}{i_{1}^{C(\alpha)-1}}.$$

Another deep result in this direction is the following Roth’s theorem, see [R55].

**Theorem 5.2 (Roth).** If $\alpha$ is an algebraic irrational number in $(0,1)$, then for any $\epsilon>0$ there exist $c_{\epsilon}>0$ such that for all $m,n\geq 1$

$$\left|\alpha-\frac{m}{n}\right|\geq\frac{c_{\epsilon}}{n^{2+\epsilon}}.$$

Now we shall collect the results above and prove the following lemmas.

**Lemma 5.3.** Let $A\subset[0,1]$ be a set with $\overline{\dim_{\mathrm{B}}}A=s<1$, then for any irrational number $\alpha\in[0,1]$ we have the following inequality holds for all $\epsilon\in(0,1-s),$

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))=O_{\alpha,\epsilon}(ND^{1-s-\epsilon}_{N}(\alpha)).$$

In particular if $\alpha$ is a badly approximable number then

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))=O_{\alpha,\epsilon}(N^{s+\epsilon}\log N).$$

*Proof.* The in particular part follows easily from the general case by replacing $D_{N}(\alpha)$ with $O_{\alpha}(N^{-1}\log N)$. In general case, let $N$ be an integer. We want to find a scale $r_{N}>0$ and cover $A$ with $k_{N}=N(A,r_{N})$ many disjoint $r_{N}$-intervals. Then we can use inequality $(D)$ for each $r_{N}$-interval and sum them up. Denote $A^{r_{N}}$ to be the union of the $r_{N}$-covering of $A$ then we see that

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A^{r_{N}}}(R^{n}_{\alpha}(0))=Nr_{N}k_{N}+O(ND_{N}(\alpha)k_{N}).$$

Now we choose $r_{N}=D_{N}(\alpha)$, notice that $D_{N}(\alpha)=o_{\alpha}(1)$ for all $\alpha$ so $r_{N}$ will be arbitrarily small if $N$ is sufficiently large. Then we see that

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A^{r_{N}}}(R^{n}_{\alpha}(0))=O(ND_{N}(\alpha)k_{N}).$$

As $\overline{\dim_{\mathrm{B}}}A=s<1$, we see that for any $\epsilon>0$

$$k_{N}=O_{\epsilon}(r^{-s-\epsilon}_{N}).$$

Then the result follows by replacing $r_{N}$ with $D_{N}(\alpha)$ and the fact that

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))\leq\sum_{n=0}^{N-1}\mathbbm{1}_{A^{r_{N}}}(R^{n}_{\alpha}(0)).$$

∎

**Lemma 5.4.** Let $A\subset[0,1]$ be a set with $\overline{\dim_{\mathrm{B}}}A=s<1$, then for any irrational number of form $\alpha=\log p/\log q$ with two integers $p,q>0$, we have the following inequality holds for all $\epsilon\in(0,1-s),$

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))=O_{\alpha,\epsilon}(N^{C(\alpha)(s+\epsilon)}),$$

where $C(\alpha)>0$ is a constant depends only on $\alpha$. When $\alpha$ is an algebraic irrational number the above holds with $C(\alpha)$ being equal to $1.$

**Remark 5.5.** This lemma applies better in the case when $s$ is small. For example if $\alpha=\log 2/\log 3$ then when $s<1/14$ we have the following polynomial bound,

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))=O(N^{0.95}).$$

*Proof.* Let $N$ be a large integer and we consider the following sequence

$$S_{N}(\alpha)=\{\{i\alpha\}\}_{i\in[0,N]}.$$

Then it is clear that elements in $S_{N}(\alpha)$ never coincide because $\alpha$ is an irrational number. Then by inequality $(\mathrm{GAP})$ we see that there exist positive numbers $c(\alpha),C(\alpha)>0$ such that for any $x,y\in S_{N}(\alpha)$ with $x\neq y,$

$$|x-y|\geq c(\alpha)N^{-C(\alpha)+1}.$$

Now we choose $r_{N}=N^{-C(\alpha)+1}$ and cover $A$ with $k_{N}=N(A,r_{N})$ many disjoint $r_{N}$-intervals. We denote again the union of those $r_{N}$-intervals as $A^{r_{N}}$. Then we see that

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A^{r_{N}}}(R^{n}_{\alpha}(0))=O_{\alpha}(k_{N}).$$

This is because each $r_{N}$-interval we use to cover $A$ contains at most $O_{\alpha}(1)$ many points in $S_{N}(\alpha).$ Then because of the dimension requirement of $A$ we see that for any $\epsilon>0$,

$$k_{N}=O_{\epsilon}(r_{N}^{-s-\epsilon}).$$

Therefore we see that for a constant $C^{\prime}(\alpha)$ we have

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A^{r_{N}}}(R^{n}_{\alpha}(0))=O_{\alpha,\epsilon}(N^{C^{\prime}(\alpha)(s+\epsilon)}).$$

This proves the general result and the special case about algebraic numbers follows by using Roth’s Theorem (Theorem 5.2). ∎

## 6. Motivating examples

In this section we talk about some problems in number theory to motivate later development. The results in this section are covered by those that will appear later. We give proofs here because these problems may be interesting on their own and the method can serve as a model of the arguments later on.

### 6.1. Binary expansions for $\beta^{-k},k\geq 0$

Let $k\geq 0$ be an integer and $\beta>1$ be a real number. Consider the number $\beta^{-k}$ and we can expand it with binary digits. More precisely, for any real number $x\in[0,1]$ there is an element $\omega=B(x)\in\{0,1\}^{\mathbb{N}}$ such that

$$x=\sum_{i=1}^{\infty}\frac{\omega_{i}}{2^{i}}.$$

The choice of such $\omega$ is in general not unique. If it happens to be unique then we set $\omega(x)$ to be this uniquely determined sequence. Otherwise, it is known that if multiple choices are possible then there are exactly two and one of them is such that $\omega_{i}=0$ for all but finitely many integers $i.$ In this case we set $\omega(x)$ to be the terminating sequence, namely $\omega(x)_{i}=1$ for only finitely many $i$. What we are interested in now are the following sets for $k\geq 0$

$$A_{k}(\beta)=B(\beta^{-k})=\{i\in\mathbb{N}:\omega(\beta^{-k})_{i}=1\}.$$

A lot of questions can be asked about $A_{k}(\beta)$. For example, does $A_{k}(\beta)$ contains $3$-term arithmetic progressions?

**Theorem 6.1.** For all $\beta>1$ such that $\log\beta/\log 2$ is irrational the following set

$$W=\{k\in\mathbb{N}:A_{k}(\beta)\text{ does not have $3$ term arithmetic progression}.\}$$

has natural density $0.$ If $\log\beta/\log 2$ is badly approximable (for example the golden ratio $(\sqrt{5}-1)/2$) we have the following estimate holds for all $\epsilon>0$,

$$\#W\cap[1,N]=O_{\epsilon}(N^{\epsilon}).$$

*Proof.* Consider now the following set

$$F_{3}=\{x\in[0,1]:B(x)\text{ does not contain $3$ term arithmetic progressions}\}.$$

It can be checked that $F_{3}$ is closed, $\times 2\mod 1$ invariant and we have

$$\overline{\dim_{\mathrm{B}}}F_{3}=0.$$

The above result is proven in [Y18, Theorem 4.1, Theorem 4.4]. In order to increase the readability we briefly explain here the closeness which is crucial to our consideration. The dimension result follows from Szemerédi’s theorem together with a direct counting method. $F_{3}$ is $\times 2\mod 1$ invariant by construction. In order to show that it is closed we choose a $x\in[0,1]\setminus F_{3}.$ If $x$ does not have terminating binary expansion then $x_{i}\in[0,1],x_{i}\to x$ if and only if for any $N\geq 1$ there is a $N^{\prime}\geq 1$ such that for all $i\geq N^{\prime}$ the binary expansions of $x_{i}$ and $x$ share the first $N$ digits. Since the binary expansion of $x$ contains a $3$-term arithmetic progression of positions of digit $1$, we see that if $i$ is large enough the binary expansion of $x_{i}$ contains a $3$-term arithmetic progression for positions of digit $1$ as well therefore $x_{i}\notin F_{3}$ for all large enough $i.$ Now if $x$ has terminating binary expansion then for the convergence $x_{i}\to x$ to hold, it is not necessarily true that $x_{i}$ and $x$ eventually share arbitrarily long initial digital sequence. However if $|x_{i}-x|\leq 2^{-N}$ for a large integer $N$ then either their binary expansions share the same first $N$ digits or else $x_{i}$ has a long sequence of consecutive digits of $1$, for example $0.011111111$ is close to $0.1.$ In any cases, $x_{i}\notin F_{3}.$ The above argument shows that any limit point of $F_{3}$ must belong to $F_{3}$ as well and this shows that $F_{3}$ is closed.

Let $K=\{\beta^{-k}\}_{k\geq 0}$ and consider the product set $K\times F_{3}.$ Denote the line $l=\{y=x\}$ in $\mathbb{R}^{2}$ and we see that $A_{k}(\beta)$ does not contain $3$ term arithmetic progression if and only if $\beta^{-k}\in F_{3}$ and therefore

$$(\beta^{-k},\beta^{-k})\in l\cap(K\times F_{3}).$$

Consider now the following set which is the same as the set $W$ in the statement of this lemma so we use the same symbol,

$$W=\{k\in\mathbb{N}:(\beta^{-k},\beta^{-k})\in l\cap(K\times F_{3})\}.$$

For any $k\in W$, we want to find a suitable dynamical way mapping $(\beta^{-k},\beta^{-k})$ to $(1,y_{k})$ and $y_{k}\in F_{3}.$ Now denote $M=\lceil\log\beta/\log 2\rceil$ and we define the following map

$$T(x,y)=(\beta x,y)\text{ if $\log(y/x)-\log\beta>-M\log 2$}$$

or else

$$T(x,y)=(\beta x,2^{M}y).$$

Then it is easy to check that $T^{k}(\beta^{-k},\beta^{-k})=(1,y_{k})$ for $y_{k}\in F_{3}\cap[2^{-M},1]$. It is also easy to check that

$$\log y_{k}=(-\log 2^{M})R^{k}_{\log\beta/\log 2^{M}}(0).$$

If $\alpha=\log\beta/\log 2^{M}$ is an irrational number we see that the closure of $A=\{-\log y_{k}/\log 2^{M}\}_{k\in W}\subset[0,1]$ is rather large if $W$ is large. However as $\log(.)$ is smooth on interval $[2^{-M},1]$ we see that

$$\overline{\dim_{\mathrm{B}}}A\leq\overline{\dim_{\mathrm{B}}}\log(F_{3}\cap[2^{-M},1])=0.$$

By Lemma 5.3 we have the following result with $s=0$,

$$\sum_{n=0}^{N-1}\mathbbm{1}_{\overline{A}}(R^{n}_{\alpha}(0))=O_{\alpha,\epsilon}(ND^{1-s-\epsilon}_{N}(\alpha)).$$

Then for all irrational number $\alpha$ we see that

$$\sum_{n=0}^{N-1}\mathbbm{1}_{\overline{A}}(R^{n}_{\alpha}(0))=o_{\alpha}(N).$$

Now if $k\in W$ then $R^{k}_{\alpha}(0)\in\overline{A}$ by construction and we see that

$$\#W\cap[0,N]=o_{\alpha}(N).$$

The other part of the conclusion follows similarly by using better estimates for $D_{N}(\alpha),$ see Lemma 5.3. ∎

### 6.2. Binary expansions for powers of three

Similarly we can consider binary expansions of $3^{k},k\geq 0$. In this case for each integer $k\geq 0$ the binary expansion of $3^{k}$ can be seen as a finite $0,1$ sequence $\omega(k)$ of length $\approx k\log 3/\log 2.$ That is to say

$$3^{k}=\sum_{i=0}^{\infty}\omega_{i}(k)2^{i}.$$

Again consider the following set

$$A_{k}=B(3^{k})=\{i\in\mathbb{N}:\omega_{i}(k)=1\}.$$

Now for each $k\geq 0$, $A_{k}$ is a finite set and we can ask whether $A_{k}$ contains a $3$-term arithmetic progression.

**Theorem 6.2.** Let $A_{k}$ be as above, we consider the following set,

$$W=\{k\in\mathbb{N}:A_{k}\text{ does not have $3$ term arithmetic progression.}\}.$$

Then for all $\epsilon>0$ we have the following estimate,

$$\#W\cap[1,N]=O_{\epsilon}(N^{\epsilon}).$$

*Proof.* The proof is very similar to that of Theorem 6.1. Now instead of pulling points outwards we push point inwards. Consider now the following set

$$F^{\prime}_{3}=\{t\in\mathbb{N}:B(t)\text{ does not contain $3$ term arithmetic progressions}\}.$$

It can be checked that for any integer $k\geq 0$, $F^{\prime}_{3}/2^{k}\cap[0,1]\subset F_{3}$ where $F_{3}$ is constructed in the proof of Theorem 6.1. Then let $K=\{3^{k}\}_{k\geq 0}$ and we consider the product set $K\times F^{\prime}_{3}.$ Denote the line $l=\{y=x\}$ in $\mathbb{R}^{2}$ and we see that $A_{k}$ does not contain $3$ term arithmetic progression if and only if $3^{k}\in F^{\prime}_{3}$ and therefore

$$(3^{k},3^{k})\in l\cap(K\times F^{\prime}_{3}).$$

Now we rewrite the set $W$ as follows,

$$W=\{k\in\mathbb{N}:(3^{k},3^{k})\in l\cap(K\times F^{\prime}_{3})\}.$$

For any $k\in W$, we want to find a suitable dynamical way mapping $(3^{k},3^{k})$ to $(1,y_{k})$ and $y_{k}/4\in F_{3}.$ Now we define the following map

$$T(x,y)=(x/3,y)\text{ if $\log(y/x)+\log 3<\log 4$}$$

or else

$$T(x,y)=(x/3,y/4).$$

Then it is easy to check that $T^{k}(3^{k},3^{k})=(1,y_{k})$ with $y_{k}/4\in F_{3}\cap[0.25,1].$ It is also easy to check that

$$\log y_{k}=(\log 4)R^{k}_{\log 3/\log 4}(0).$$

Let $\alpha=\log 3/\log 4$ we see as before that the closure of $A=\{-\log y_{k}/\log 4\}_{k\in W}\subset[0,1]$ is rather large if $W$ is large. This time we use Lemma 5.4 and obtain following result,

$$\sum_{n=0}^{N-1}\mathbbm{1}_{A}(R^{n}_{\alpha}(0))=O_{\epsilon}(N^{\epsilon}).$$

Then we see that

$$\#W\cap[0,N]=O_{\epsilon}(N^{\epsilon}).$$

∎

### 6.3. Erdős ternary problem

We can also estimate how many digit ones are there in the binary expansion of $3^{k}.$ In [DW16] the following conjecture was posed.

**Conjecture 6.3.** Let $p,q$ be two distinct prime numbers and denote $d_{k}$ to be the number of digit ones in the $q$-ary expansion of $p^{k}.$ Then we have

$$\lim_{n\to\infty}\frac{d_{k}}{k}=\frac{1}{q}\frac{\log p}{\log q}.$$

This conjecture is stronger than Erdős ternary problem which can be seen by setting $p=2,q=3.$ Let $m\leq k\log p/\log q$ be an integer, we write $d_{k,m}$ for the number of digit ones in the first $m$ digits of the $q$-ary expansion of $p^{k}.$ By [DW16, Theorem 3], we see that

$$\lim_{m\to\infty}\lim_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m}}{m}=\frac{1}{q}.$$

This is an averaged version of Conjecture 6.3. The proof in [DW16] uses $p$-adic analysis and it is purely arithmetic. We note here that it can be reproved with discrepancy estimate as well. It is interesting to see whether the following slightly weaker result (compared with Conjecture 6.3) holds.

**Conjecture 6.4.** Let $p,q$ be two distinct prime numbers and denote $d_{k,m}$ to be the number of digit ones in the first $m$ digits of $q$-ary expansion of $p^{k}.$ Then we have

$$\lim_{k\to\infty}\frac{d_{k,m(k)}}{m(k)}=\frac{1}{q},$$

where $m(k),k\geq 1$ is a suitable integer sequence non-decreasingly tending to $\infty$ and $m(k)\leq k\log p/\log q$ for each $n\geq 1.$

The above conjecture again answers Erdős ternary problem. Ideally, one may hope to prove the above conjecture with $m(k)=[k\log p/\log q]$ or at least the following averaged result (by switching the order of limits in $(DW)$)

$$\lim_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k}}{k}=\frac{1}{q}\frac{\log p}{\log q}$$

as this would be more directly related with Conjecture 6.3. Towards this direction, we shall prove the following averaged version which is linked to Conjecture 6.4

**Theorem 6.5.** Let $p,q$ be two distinct prime numbers and denote $d_{k,m}$ to be the number of digit ones in the first $m$ digits of $q$-ary expansion of $p^{k}.$ Then we have

$$\lim_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m(k)}}{m(k)}=\frac{1}{q}$$

for a sequence $m(k),k\geq 1$ non-decreasingly tending to $\infty$ and $m(k)\leq k\log p/\log q$ for each $n\geq 1.$

*Proof.* For concreteness we choose $q=2$ and $p=3$. The proofs for other cases are the same. Let $\epsilon>0$ be a small number which can be chosen arbitrarily. Consider the following set

$$F=\{k\in\mathbb{N}:|d_{k,m(k)}/m(k)-1/3|\geq\epsilon\}.$$

We will choose $m(k),k\geq 1$ later. Let $K=\{2^{k}\}_{k\geq 0}$ and we consider the product set $K\times F.$ We will be interested in $l\cap K\times F$ for $l=\{x=y\},$ the diagonal line. For each $(2^{k},2^{k})\in l\cap K\times F$ we can map it to $\{1\}\times\mathbb{R}$ just as in the proof of Theorem 6.2. As a result we obtain a point $(1,3^{\{k\log 2/\log 3\}}).$ We can decompose $[1,3)$ into disjoint intervals (closed on the left and open on the right) of length $3^{-m(k)+1}.$ Each interval is determined by the first $m(k)$ digits of ternary expansions. More precisely, in each interval, all the numbers have the same first $m(k)$ in their ternary expansion. Notice that since we are working in $[1,3),$ all the numbers are of form $1.\dots$ or $2.\dots$ in terms of ternary expansion. We have in total $3^{m(k)}$ many different combinations of $m(k)$ digits. We are interested in the number of digit ones. If $m(k)$ is large, we know that most of sequences over $\{0,1,2\}$ of length $m(k)$ would have roughly $m(k)/3$ many digit ones. More precisely, the number of sequences over $\{0,1,2\}$ of length $m(k)$ with more than $m(k)(\epsilon+1/3)$ or less than $m(k)(\epsilon-1/3)$ many digit ones can be bounded from above by

$$C3^{(1-\delta(\epsilon))m(k)},$$

where $C$ is an absolute constant and $\delta(\epsilon)$ is a constant that depends on $\epsilon.$ In fact we can choose $\delta(\epsilon)=0.001\epsilon^{2}.$ This follows from a Chernoff-type estimate, see [TV, Theorem 1.8]. We denote this collection of intervals determined by above choices of sequence as $\mathcal{I}.$ We apply the function $\log_{3}(.)$ on $[1,3)$ and as a result those intervals of length $3^{-m(k)}$ are mapped to intervals in $[0,1].$ Since $\log_{3}(.)$ is smooth in $[1,3]$ we see that the length of the images of the intervals are between $0.001\times 3^{-m(k)}$ to $1000\times 3^{-m(k)}.$ We see that $3^{k\log 2/\log 3}$ belongs to one of the intervals in $\mathcal{I}$ therefore $\{k\log 2/\log 3\}$ belongs to one of the intervals in $\log_{3}(\mathcal{I}).$ Now we can apply the discrepancy estimate. For each interval $J\in\log_{3}(\mathcal{I}),$ we see that

$$\left|\sum_{i=0}^{N}\mathbbm{1}_{J}(\{i\log 2/\log 3\})-N\lambda(J)|\right|\leq ND_{N}$$

where $D_{N}\to 0$ as $N\to\infty$ and $\lambda$ is the Lebesgue measure. We replace $N$ by $k$ and denote $I=\cup_{J\in\log_{3}\mathcal{(I)}}J$ (finite union) as a result we see that

$$\sum_{i=0}^{k}\mathbbm{1}_{I}(\{i\log 2/\log 3\})=k\lambda(I)+O(kD_{k}\#\mathcal{I}).$$

As we discussed above, $\#\mathcal{I}\leq C3^{m(k)(1-\delta(\epsilon))}$ and $\lambda(I)\leq 1000C3^{-m(k)\delta(\epsilon)}$ therefore we see that

$$\sum_{i=0}^{k}\mathbbm{1}_{I}(\{i\log 2/\log 3\})\leq 1000C3^{-m(k)\delta(\epsilon)}k+O(kD_{k}3^{m(k)(1-\delta(\epsilon))}).$$

Now we choose $m(k)$ such that

$$1/D_{k}\leq 3^{m(k)}\leq 3/D_{k}.$$

This is possible because $D_{k}\to 0$ as $k\to\infty.$ As a result $m(k)\to\infty$ as $k\to\infty.$ It is easy to check that $m(k)\leq k\log 3/\log 2$ for all large enough $k.$ We see that

$$\sum_{i=0}^{k}\mathbbm{1}_{I}(\{i\log 2/\log 3\})=O(kD^{\delta(\epsilon)}_{k}).$$

As $\delta(\epsilon)>0$ we see that $D^{\delta(\epsilon)}_{k}\to 0$ as $k\to\infty.$ As a result we see that

$$\{i\in\{1,\dots,k\}:|d_{i,m(k)}/m(k)-1/3|\geq\epsilon\}=O(kD^{\delta(\epsilon)}_{k}).$$

Let $\rho>0$ be a small number then we see that

$$\{i\in\{(1-\rho)k,\dots,k\}:|d_{i,m(k)}/m(k)-1/3|\geq\epsilon\}=O(kD^{\delta(\epsilon)}_{k}).$$

Notice that we can choose the discrepancy estimate $D_{k}$ such that $D_{k}$ varies slowly in the sense that for each $c>1$ and $k_{1}\geq 1$, $|D_{k_{1}}/D_{[ck_{1}]}-1|=c^{\prime},$ where $c^{\prime}$ depends on $c$ and $c^{\prime}\to 0$ as $c\to 1.$ Therefore we see that for $i\in\{(1-\rho)k\dots,k\}$ we have

$$\frac{m(k)}{m(i)}\frac{d_{i,m(k)}-(m(k)-m(i))}{m(k)}\leq\frac{d_{i,m(i)}}{m(i)}\leq\frac{d_{i,m(k)}}{m(k)}\frac{m(k)}{m(i)}.$$

For each $\gamma>0$, by choosing $\rho$ to be small enough ($\epsilon$ also need to be small) we can achieve that

$$(1-\gamma)\frac{d_{i,m(k)}}{m(k)}\leq\frac{d_{i,m(i)}}{m(i)}\leq(1+\gamma)\frac{d_{i,m(k)}}{m(k)}.$$

Then we see that for each $k$

$$\{i\in\{(1-\rho)k,\dots,k\}:|d_{i,m(i)}/m(i)-1/3|\geq\epsilon+\gamma\}=O(kD^{\delta(\epsilon)}_{k}).$$

Therefore we see that

$$BAD=\{k\in\mathbb{N}:|d_{k,m(k)}/m(k)-1/3|\geq\epsilon+\gamma\}$$

has upper natural density $0.$ Denote $GOOD=\mathbb{N}\setminus BAD$ we see that

$$\sum_{k=1}^{N}\frac{d_{k,m(k)}}{m(k)}=\sum_{GOOD\cap\{1,\dots,N\}}+\sum_{BAD\cap\{1,\dots,N\}}.$$

By construction we see that

$$\left(\frac{1}{3}-\epsilon-\gamma\right)\#GOOD\cap\{1,\dots,N\}\leq\sum_{GOOD\cap\{1,\dots,N\}}\leq\left(\frac{1}{3}+\epsilon+\gamma\right)\#GOOD\cap\{1,\dots,N\}$$

and

$$\sum_{BAD\cap\{1,\dots,N\}}\leq\#BAD\cap\{1,\dots,N\}.$$

Since $GOOD$ has full lower natural density, by dividing $N$ we see that

$$\frac{1}{3}-\epsilon-\gamma\leq\liminf_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m(k)}}{m(k)}\leq\limsup_{N\to\infty}\frac{1}{N}\sum_{k=1}^{N}\frac{d_{k,m(k)}}{m(k)}\leq\frac{1}{3}+\epsilon+\gamma.$$

Since $\epsilon,\gamma$ can be arbitrarily small, this concludes the proof. ∎

## 7. Furstenberg’s slicing problem

Furstenberg ([F70]) asked a series of questions about disjointness of dynamical systems. In particular, we list some special cases of the results and problems of this kind. The following result appeared in [HS12].

**Theorem 7.1 (Hochman-Shmerkin).** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively. For all real numbers $u,v$ such that $uv\neq 0$ we have the following result

$$\dim_{\mathrm{H}}(uA_{2}+vA_{3})=\max\{1,\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}\}.$$

Recently the above result was strengthened in [S16] and [W16] independently.

**Theorem 7.2 (Shmerkin, Wu).** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively. For all real numbers $u,v$ such that $u\neq 0$ we have the following result

$$\overline{\dim_{\mathrm{B}}}(A_{2}\cap(uA_{3}+v))\leq\min\{0,\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}-1\}.$$

**Conjecture 7.3 (Furstenberg intersection problem of Cantor sets).** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and such that $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$. Then the intersection $A_{2}\cap A_{3}$ contains only rational numbers.

Here we want to illustrate a possible consequence of the above conjecture. We consider real numbers in $[0,1].$ We are interested in the binary and ternary expansions of $x\in[0,1].$ If $x$ has a terminating binary expansion then it is a rational number, therefore, it either has terminating or eventually periodic ternary expansion similar result holds when we switch the roles of binary and ternary expansions. When $x$ has non-terminating binary and ternary expansions we denote the digit sequences as $B(x),T(x)$ (for binary and ternary respectively) respectively.

**Theorem 7.4.** Assuming Conjecture 7.3, for each $x\in[0,1]\setminus\mathbb{Q}$, if $B(x)$ does not have arbitrarily long arithmetic progressions of positions of digit $1$, then $T(x)$ has arbitrarily long arithmetic progressions of positions of digit $1$.

*Proof.* The first observation we shall make is that the orbit $Or_{2}(x)$ of $x$ under the $\times 2\mod 1$ action consists of numbers whose binary expansions does not contain longer arithmetic progressions of positions of digit $1$ than $x$ does. Then we can see that $\overline{Or_{2}(x)}$ has upper box dimension $0$. This is a consequence of Szemeredi’s theorem, for example see [Y18, Theorem 4.4]. Then a similar argument shows that $\overline{Or_{3}(x)}$ has upper box dimension at most $\log 2/\log 3,$ where $Or_{3}(x)$ is the orbit of $x$ under the $\times 3\mod 1$ action. Since $\log 2/\log 3<1$ we see that $x\in\overline{Or_{3}(x)}\cap\overline{Or_{2}(x)}\subset\mathbb{Q}.$ This contradicts the assumption and the result follows. ∎

## 8. Small sets, dipole configurations

In this section we study $A_{2}\cap(uA_{3}+v)$ when $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}$ is small.

**Theorem 8.1.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s<1/2$. Then let $l=l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be the intersection. We have the following result

$$|l-l|\text{ is super sparse near $0$.}$$

Moreover, we have the following bound which is uniform with respect to $a\in\mathbb{N},$

$$\#W(|l-l|)\cap[a+1,a+N]=O(N^{27s}).$$

*Proof.* We consider the product set $K=A_{3}\times A_{2}.$ Then $l$ is, up to rescaling, the same as $l_{K}=l^{\prime}\cap K$ with $l^{\prime}=\{y=ux+v\}.$ For convenience we require that $u>1$ but we note that the cases for other $u\neq 0$ are similar. Now we want to show that $|l_{K}-l_{K}|$ is super sparse near $0$. We denote $W_{K}=W(|l_{K}-l_{K}|)$ and we want to show that $W_{K}$ has zero upper Banach density. Now for each $k\in W_{K}$ we can find $x_{k},y_{k}\in l_{K}$ such that

$$|y_{k}-x_{k}|\in[2^{-k-1},2^{-k}].$$

Without loss of generality we shall assume that the vector $y_{k}-x_{k}$ has positive $Y$-component. Now let $\alpha=\log 2/\log 3$ and we can construct the map $T=\mathbb{R}^{2}\times[0,1]\to\mathbb{R}^{2}\times[0,1],$

$$T((t_{1},t_{2}),t)=\begin{cases}((t_{1},2t_{2}),R_{\alpha}(t)),\text{ if $t+\alpha\leq 1$}\\
((3t_{1},2t_{2}),R_{\alpha}(t)),\text{ if $t+\alpha>1$}\end{cases}$$

Now let $x,y\in\mathbb{R}^{2}$ be two different points such that the line segment $xy$ is not parallel to the coordinate axis. Then we can find the following sequence of pairs of points in $\mathbb{R}^{2}$,

$$((x_{n},t_{n})=T^{n}(x,0),(y_{n},t_{n})=T^{n}(y,0))_{n\geq 0}.$$

Now construct the following sequences,

$$(\theta_{1,n},\theta_{2,n})=\frac{y_{n}-x_{n}}{|x_{n}-y_{n}|}\in S^{1},\theta_{n}(x,y)=\log\left(\frac{\theta_{2,n}}{\theta_{1,n}}\right).$$

Then we see that $\theta_{0}(x,y)=\log\left(\frac{\theta_{2,0}}{\theta_{1,0}}\right)$ and in general for each integer $n\geq 1,$

$$\theta_{n}(x,y)=\log 3\{n\log 2/\log 3\}+\theta_{0}.$$

Now we apply the above map $T$ for $k$ times with initial pair $x_{k},y_{k}$ and end up with the pair

$$((x,t_{k})=T^{k}(x_{k},0),(y,t_{k})=T^{k}(y_{k},0)).$$

Then we see that $\theta_{k}(x_{k},y_{k})=\log 3\{k\log 2/\log 3\}+\theta_{0}(x_{k},y_{k})\in(\log u,\log u+\log 3).$ We want to estimate the distance $|x-y|$, the $Y$-component of $y_{k}-x_{k}$ lies in $[2^{-k-1}/\sqrt{2},2^{-k}].$ Therefore we see that the $Y$-component of $y-x$ lies in $[0.5/\sqrt{2},1]$ thus we see that

$$|y-x|\in[1/6,1.5].$$

We still have to perform the $\mod 1$ operation on each coordinate component of $x$ and $y$. Denote the following doubled set of $K$

$$\tilde{K}=K\cup(K+(0,1))\cup(K+(1,0))\cup(K+(1,1)),$$

then because $|y-x|\in[1/6,1.5]$, we can find $\tilde{y},\tilde{x}\in\tilde{K}$ such that

$$\tilde{y}-\tilde{x}=y-x.$$

For each $k\in W_{K}$ we have seen that there is a pair of points $x,y\in\tilde{K}$ with $|x-y|\in[1/6,1.5]$ such that the direction vector $y-x$ has slope

$$u3^{\{k\log 2/\log 3\}}.$$

We denote the map $e:[0,1]\to S^{1}$ such that $e(t)$ is the direction vector in $S^{1}\subset\mathbb{R}^{2}$ with slope $u3^{t}.$ It is easy to see that this map is smooth therefore it is bi-Lipschitz. Then we see that

$$e\left(\{k\log 2/\log 3\}_{k\in W_{K}}\right)\subset DD(K).$$

However the dipole direction set $DD(K)$ has upper box dimension at most $2s<1$ and therefore its Lebesgue measure is $0$. By Lemma 5.1 $W_{K}$ must have upper Banach density $0$. For the second conclusion, let $N$ be a large integer and $a$ be an arbitrarily chosen integer. We notice that $\{k\log 2/\log 3\}_{k\in[a,a+N]\cap W_{K}}$ consists $r_{N}$-separated points for $r_{N}=N^{-13.3}$, see Lemma 5.4. Let $\epsilon>0$ be a small number then for all large enough $N$ we see that

$$\#W_{K}\cap[a,a+N]\leq\left(\frac{1}{r_{N}}\right)^{2s+\epsilon}.$$

If we choose $\epsilon$ to be small enough we see that

$$\#W_{K}\cap[a,a+N]=O(N^{27s}).$$

∎

The method for proving the above theorem can also be applied to show the following result. Conjecture 7.3 states that $A_{2}\cap A_{3}$ contains only rational numbers if $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$. The following theorem reveals some structural results of $A_{2}\cap A_{3}$ near rational numbers. The following result will be covered later by Theorem 10.1 but we record here a direct and simple proof for this specific case.

**Theorem 8.2.** Let $K=A_{3}\times A_{2}\subset[0,1]$ be such that $\dim_{\mathrm{H}}K<1$. Then for $u,v\in\mathbb{Q}$ with $u\neq 0$, if $a\in l=\{y=ux+v\}$ is a rational point then $l\cap A_{3}\times A_{2}$ is super sparse near $a$.

*Proof.* If $a$ is a rational point then its $(\times 3\mod 1,\times 2\mod 1)$ orbit contains only finitely many points. Now we assume that $l\cap K$ is not super sparse near $a$. Then we can apply a similar argument as in the proof of Theorem 8.1. As a result we can find a point $x^{*}\in[0,1]$(not necessarily in $K$) and a set of directions $E\in[0,2\pi]$ such that $E$ has upper box dimension $1$ and for each $e\in E$ we can find a $y_{e}\in\tilde{K}$ such that

$$|y_{e}-x^{*}|\in[1/6,1.5].$$

This implies that $\overline{\dim_{\mathrm{B}}}K\geq 1$ and contradicts the assumption. ∎

## 9. Sinai’s factor theorem: Casino with clocks

In this section we introduce Sinai’s factor theorem. For more details see [W16, Section 6]. For a concrete example, consider a sequence of i.i.d random variables $\{X_{n}\}_{n\geq 1}$ with values in $\{0,1\}$ For any irrational number $\alpha$ we consider the sequence $\{X_{n}R^{n}_{\alpha}(0)\}_{n\geq 1}.$ Intuitively, imagine a casino with a clock (which is unrealistic) with only one finger rotating with irrational angular speed ( $+\alpha\mod 1$ system). Whenever a gambler throws a coin with head up then he will check the clock. Then a sample path of the above random sequence would be a series of time a gambler observed. The results in this section can be intuitively stated as follows. For each gambler, almost surely, the time series he observed equidistributes in $[0,1]$, that is, the time series he observed does not depend on whether he is winning or losing. We shall discuss various different aspects towards the above intuition. Not all the results in this section will be used later in this paper. In fact we will only need Lemma 9.4, Theorem 9.6 and Theorem 9.10.

### 9.1. Bernoulli system

Let $\Lambda$ be a finite set of symbols and let $\Omega=\Lambda^{\mathbb{N}}$ be the space of one sided infinite sequences over $\Lambda.$ We define $S$ to be the shift operator, namely, for $\omega=\omega_{1}\omega_{2}\dots\in\Omega,$

$$S(\omega)=\omega_{2}\omega_{3}\dots.$$

Then we take a $\sigma$-algebra on $\Omega$ generated by cylinder subsets. A cylinder subset $Z\subset\Omega$ is such that $Z=\prod_{i\in\mathbb{N}}Z_{i}$ and $Z_{i}=\Lambda$ for all but finitely many integers $i\in\mathbb{N}.$ We construct a probability measure $\mu$ on $\Omega$ by giving a probability measure $\mu_{\Lambda}=\{p_{\lambda}\}_{\lambda\in\Lambda}$ on $\Lambda$ and set $\mu=\mu^{\mathbb{N}}_{\Lambda}.$ We require here that $p_{\lambda}\neq 0$ for all $\lambda\in\Lambda$. Then this system is weak-mixing and has entropy $h(S,\mu)=\sum_{\lambda\in\Lambda}-p_{\lambda}\log p_{\lambda}.$ We call this system a Bernoulli system. We can also introduce a metric topology on $\Omega$ by defining $d(\omega,\omega^{\prime})=\#\Lambda^{-\min\{i\in\mathbb{N}:\omega_{i}\neq\omega^{\prime}_{i}\}}.$ This turns $\Omega$ into a compact and totally disconnected space. For $\omega\in\Omega$ and $r\in(0,1)$, we use $B(\omega,r)$ to denote the $r$-ball around $\omega$ with radius $r$ with respect to the metric $d$ constructed above.

### 9.2. Sinai’s factor theorem

**Theorem 9.1 (Sinai’s factor theorem).** Let $(X,S,\mu)$ be an ergodic dynamical system. Then any Bernoulli system $(\Omega,S_{B},\nu)$ with $h(S_{B},\nu)\leq h(S,\mu)$ is a factor of $(X,S,\mu).$

Let $Ber=(\Omega,S,\mu)$ be a Bernoulli system on $\Omega=\Lambda^{\mathbb{N}}$. Let $\alpha\in(0,1)$ be an irrational number. Heuristically, the dynamical system $T$ looks like a stochastic process with a sequence of i.i.d random variables. For any $B\subset\Omega$ with $\mu(B)>0$ and $\omega\in\Omega$ the following set

$$K(\omega,B)=\{k\in\mathbb{N}:S^{k}(\omega)\in B\}$$

can be realized as randomly constructed by choosing each $k\in\mathbb{N}$ independently with probability $\mu(B)$. Then for any subset $K^{\prime}\subset\mathbb{N}$ the chance that $K(\omega,B)\cap K^{\prime}=\emptyset$ is $(1-\mu(B))^{\#K^{\prime}}$ and it is small when $\#K^{\prime}$ is large unless $\mu(B)=0$ which we assumed not to be the case.

**Definition 9.2.** Let $(X,S,\mu)$ be a dynamical system and let $B\subset X$ be a subset. Then we can construct the following sequence

$$K(x,B)=\{k\in\mathbb{N}:S^{k}(x)\in B\},$$

and the following set for $\alpha\in[0,1),$

$$A_{K(x,B)}(\alpha)=\overline{\{R^{k}_{\alpha}(0)\}}_{k\in K(x,B)}.$$

**Lemma 9.3.** Let $K\subset\mathbb{N}$ be a set with positive upper natural density $\rho>0$. Let $\alpha\in(0,1)$ be an irrational number. Then $A_{K}$ has Lebesgue measure at least $\rho.$ Furthermore for any Bernoulli system $Ber=(\Omega,S,\mu)$ and any ball $B\subset\Omega$ with $\mu(B)>0$, for $\mu$ almost all $\omega\in\Omega$

$$A_{K\cap K(\omega,B)}(\alpha)$$

has Lebesgue measure at least $\rho.$

*Proof.* The first conclusion follows from the unique ergodicity of $([0,1],R_{\alpha},\lambda),$ where $\lambda$ is the Lebesgue measure on $[0,1].$ Since $A_{K}(\alpha)$ is compact we see that if $A_{K}(\alpha)$ has Lebesgue measure smaller than $\rho$, then its hitting time as a sequence has upper natural density smaller than $\rho$, see Lemma 5.1. Now we prove the second conclusion. First we see that $B=B(\omega,r)$ for a $\omega\in\Omega$ and $r>0$. We shall assume that $r=\#\Lambda^{-n}$ for an integer $n$. Consider the following decomposition of the set of non-negative integers

$$\mathbb{N}(j)=\{an+j:a\geq 0\},j\in\{0,\dots,n-1\}.$$

Then we see that there exists a number $j$ such that $K\cap N(j)$ has upper natural density at least $\rho/n.$ We consider the following set

$$A_{K\cap N(j)}(\alpha/n).$$

It is easy to see that the above set has Lebesgue measure at least $\rho.$ Then we see that we can actually assume that $n=1.$ Let $p=\mu(B)$ and we see that

$$K(\omega,B)=\{k\in\mathbb{N}:S^{k}(\omega)\in B\},$$

viewed as a function $\Lambda^{\mathbb{N}}\to\mathcal{P}(\mathbb{N})$, can be identified as an i.i.d $\{0,1\}$-valued random sequence $\{X_{k}\}_{k\geq 1}$ with $X_{k}=1$ of probability $p$ and $X_{k}=0$ of probability $1-p$.

In what follows we write $A_{K}(\alpha)$ simply as $A_{K}$. Let $\delta>0$ be a small number and let $I_{\delta}$ be a $\delta$-interval such that $I_{\delta}\cap A_{K}$ has positive Lebesgue measure. In particular $R^{k}_{\alpha}(0)\in I_{\delta}$ for infinitely many $k\in K.$ Denote this infinite set as $K(I_{\delta})$. We see that

$$\#K(\omega,B)\cap K(I_{\delta})\geq 3$$

for $\mu$ almost all $\omega\in\Omega.$ Now we can cover $A_{K}$ with finitely many disjoint $\delta$-intervals. As a result we see that with probability $1$, every $\delta$-interval appeared above intersecting $A_{K}$ with positive Lebesgue measure intersects $A_{K(\omega,B)\cap K}$ with at least $3$ different points.

Now assume that $A_{K(\omega,B)\cap K}$ has Lebesgue measure strictly smaller than $\rho.$ Then in particular $A_{K(\omega,B)\cap K}$ is a proper subset of $A_{K}$. Since they are closed subsets of $[0,1]$ we see that $A_{K}\setminus A_{K(\omega,B)\cap K}$ has positive Lebesgue measure and can be written as

$$\bigcup_{i\geq 1}\left(A_{K}\setminus A^{2^{-i}}_{K(\omega,B)\cap K}\right)$$

where $A^{\delta}$ is the open $\delta$-neighbourhood of $A$. Then we can find an $i$ such that

$$A_{K}\setminus A^{2^{-i}}_{K(\omega,B)\cap K}$$

has positive Lebesgue measure. Now consider the open set $[0,1]\setminus A^{2^{-i}}_{K(\omega,B)\cap K}.$ Apart from a subset with zero Lebesgue measure, it can be covered by a countable union of intervals $\{J_{l}\}_{l\geq 1}$, see [SS05, Theorem 1.3]. Since $A_{K}\setminus A^{2^{-i}}_{K(\omega,B)\cap K}$ has positive Lebesgue measure and $A_{K(\omega,B)\cap K}\setminus\bigcup_{i\geq 1}J_{i}$ has zero Lebesgue measure, there exist an interval in $\{J_{l}\}_{l\geq 1}$ which we write as $I$ such that $I\cap A_{K}$ has positive Lebesgue measure. We claim that $R^{k}_{\alpha}(0)\in I$ at most for two $k\in K(\omega,B)\cap K$ and would conclude the proof because we saw that this is only possible on a set of zero $\mu$ measure. Now we prove the claim by contradiction. Assuming the contrary we see that there is an interior point $x\in I$ such that $x=R^{k}_{\alpha}(0)$ for a $k\in K(\omega,B)\cap K.$ Therefore we see that $x\in A_{K\cap K(\omega,B)}.$ Since $x\in[0,1]\setminus A^{2^{-i}}_{K(\omega,B)\cap K}$ we obtained a contradiction. This shows that, for $\mu$ almost all $\omega\in\Omega$, $A_{K(\omega,B)\cap K}$ has Lebesgue measure at least $\rho.$ This is precisely what we wanted to show. ∎

**Lemma 9.4.** Consider the Bernoulli system $(\Omega,S,\mu)$. Let $\{B_{i}\}_{i\in\mathcal{I}}$ be a finite pairwise disjoint family of measurable subsets of $\Omega.$ Suppose that $\sum_{i\in\mathcal{I}}\mu(B_{i})\geq 1-\delta$ for a $\delta\in(0,1).$ Then there exists a set $\Omega^{\prime}\subset\Omega$ with full $\mu$-measure such that for each $\omega\in\Omega$ and any integer sequence $K$ of lower natural density $\rho$ larger than $\delta$, there exists an $i=i(\omega,K)\in\mathcal{I}$ such that

$$A_{K(\omega,B_{i})\cap K}$$

has Lebesgue measure at least $\rho-\delta.$

*Proof.* For each $i\in\mathcal{I}$, $K(\omega,B_{i})$ can be essentially viewed as a random sequence of integers obtained by deciding to choose each integer independently with probability $\mu(B_{i}).$ It is helpful to have this intuition in mind for what follows. We see that for almost all $\omega\in\Omega$, by the ergodicity of Bernoulli systems,

$$d(K(\omega,B_{i}))=\mu(B_{i}),$$

and the sequence of real numbers $\{R^{k}_{\alpha}(0)\}_{k\in K(\omega,B_{i})}$ equidistributes in $[0,1]$ (we re-enumerate $K(\omega,B_{i})$ with $\mathbb{N}$). This can be seen by considering the dynamical system $(\Omega\times[0,1],S\times R_{\alpha},\mu\times\lambda)$ ($\lambda$ is the Lebesgue measure) which is ergodic because it is the product of a weakly mixing and a uniquely ergodic system, see also [W16, Lemma 6.5]. Since $\mathcal{I}$ is a finite family, we see that for almost all $\omega\in\Omega$, for each $i\in\mathcal{I}$ the above results hold. We denote this full measure set as $\Omega^{\prime}.$ We see that for each $\omega\in\Omega^{\prime}$

$$d(\cup_{i\in\mathcal{I}}K(\omega,B_{i}))\geq 1-\delta.$$

Now let $K$ be an arbitrarily chosen sequence with lower natural density $\rho>\delta,$ then we see that $K\cap(\cup_{i\in\mathcal{I}}K(\omega,B_{i}))$ has lower natural density at least $\rho-\delta>0.$ We denote for each $i\in\mathcal{I}$, $K_{i}=K\cap K(\omega,B_{i})$ and $\rho_{i}=\overline{d}(K_{i}).$ Then we see that

$$\sum_{i\in\mathcal{I}}\rho_{i}\geq\rho-\delta.$$

Now if $\rho_{i}<(\rho-\delta)\mu(B_{i})$ for all $i\in\mathcal{I}$ we see that

$$(\rho-\delta)\sum_{i\in\mathcal{I}}\mu(B_{i})>\sum_{i\in\mathcal{I}}\rho_{i}\geq\rho-\delta.$$

This implies that $\sum_{i\in\mathcal{I}}\mu(B_{i})>1$ and it is impossible. So we see that there exists an $i\in\mathcal{I}$ such that $\rho_{i}\geq(\rho-\delta)\mu(B_{i}).$ Now we denote $\epsilon=\rho-\delta.$ For this $i$ we see that $K(\omega,B_{i})\setminus K_{i}$ has lower natural density at most

$$\mu(B_{i})-\rho_{i}\leq(1-\epsilon)\mu(B_{i}).$$

Now by the equidistribution property we see that for any interval $I\subset[0,1]$,

$$K^{\prime\prime}=\{k\in K(\omega,B_{i}):R^{k}_{\alpha}(0)\in I\}$$

has natural density $\mu(B_{i})|I|$ and therefore if $|I|\mu(B_{i})>(1-\epsilon)\mu(B_{i})$ then $K^{\prime\prime}$ has natural density strictly larger than $(1-\epsilon)\mu(B_{i}).$ Therefore $K_{i}\cap K^{\prime\prime}$ cannot be empty and thus we have $I\cap A_{K(\omega,B_{i})\cap K}\neq\emptyset.$ This argument works for finite unions of intervals as well. For any finite collection of intervals with disjoint interiors $I_{j},j\in\mathcal{J}$ with total length $\sum_{j\in\mathcal{J}}|I_{j}|>1-\epsilon$ we see that

$$\left(\bigcup_{j\in\mathcal{J}}I_{j}\right)\cap A_{K(\omega,B_{i})\cap K}\neq\emptyset.$$

Then we see that $A^{c}_{K(\omega,B_{i})\cap K}$ is open and has Lebesgue measure at most $1-\epsilon.$ This is because for any open set $O\subset[0,1]$, there exist a countable family $L_{m},m\geq 1$ of intervals with disjoint interior such that $\sum_{m}|L_{m}|=\lambda(O),$ where $\lambda$ is the Lebesgue measure, see [SS05, Theorem 1.3]. Then for any $\eta>0$ we can find a finite collection of those intervals with total length at least $\lambda(O)-\eta.$ We can apply this argument for $A^{c}_{K(\omega,B_{i})\cap K}$ and for arbitrary small $\eta>0.$ As a result we see that $\lambda(A_{K\cap K(\omega,B_{i})})\geq\epsilon$ as required. ∎

**Theorem 9.5.** Let $K\subset\mathbb{N}$ be a set with positive upper natural density $\rho>0$. Let $\alpha\in(0,1)$ be an irrational number. Let $(X,S,\mu)$ be an ergodic dynamical system with $h(S,\mu)>0$. We can find a Bernoulli factor $Ber=(\Omega,S_{B},\nu)$ of $(X,S,\mu)$ with $h(S_{B},\nu)=h(T,\mu)>0.$ We write $f:X\to\Omega$ to denote the factorization map. Let $B\subset\Omega$ be a ball such that $\nu(B)>0$. Then for $\mu.a.e$ $x\in X$ we construct the following sequence

$$H(x)=\{k\in\mathbb{N}:S^{k}(f(x))\in B\}$$

and the following set

$$A_{K\cap H(x)}(\alpha)$$

has Lebesgue measure at least $\rho.$

*Proof.* We can find a Bernoulli factor $Ber=(\Omega,S_{B},\nu)$ of $(X,S,\mu)$ with $h(S_{B},\nu)=h(S,\mu)>0$. Let $f:X\to\Omega$ be the factorization map. Suppose we are given an irrational number $\alpha>0$ and a sequence $K\subset\mathbb{N}$ with upper natural density $\rho>0$. Then for any ball $B\subset\Omega$ with positive $\nu$ measure we have seen that

$$A_{K(\omega)\cap K}(\alpha)$$

has Lebesgue measure at least $\rho$ for almost all $\omega\in\Omega.$ Recall that we constructed $K(\omega,B)$ as follows,

$$K(\omega,B)=\{k\in\mathbb{N}:S_{B}^{k}(\omega)\in B\}.$$

Now let $x\in X$ and we consider the following set

$$H(x)=\{k\in\mathbb{N}:S^{k}(x)\in f^{-1}(B)\}.$$

Then we see that for $\mu$.a.e $x\in X$, $H(x)=K(f(x))$. Therefore for $\mu$-a.e $x\in X$ we see that

$$A_{K\cap H(x)}(\alpha)$$

has Lebesgue measure at least $\rho.$ This is what we wanted to show. ∎

**Theorem 9.6.** Let $(X,S,\mu)$ be an ergodic dynamical system with $h(S,\mu)>0.$ We can find a Bernoulli factor $Ber=(\Omega,S_{B},\nu)$ of $(X,S,\mu)$ with $h(S_{B},\nu)=h(T,\mu)>0.$ Denote $f:X\to\Omega$ to be the factorization map. For a $\delta>0,$ let $B_{i},i\in\mathcal{I}$ be a finite disjoint collection of measurable subsets in $\Omega$ with $\sum_{i\in\mathcal{I}}\nu(B_{i})\geq 1-\delta.$ Then for $\mu$ almost all $x\in X,$ for any integer sequence $K$ with lower natural density $\rho>\delta$ there exist an $i\in\mathcal{I}$ such that

$$A_{K\cap H_{i}(x)}(\alpha)\text{ has Lebesgue measure at least $\rho-\delta$,}$$

where $H_{i}(x)=\{k\in\mathbb{N}:S^{k}(x)\in f^{-1}(B_{i})\}.$

*Proof.* The proof is similar to that of Theorem 9.5 but we apply Lemma 9.4 instead of Lemma 9.3. We omit the full detail. ∎

When $Ber$ is a factor of $(X,S,\mu)$ with the same entropy, then intuitively all the complicities are carried by $Ber$ and therefore the fibres of $f$ should not be too complicated with respect to the map $S$. The following result expresses this intuition in a clear way. The following result is known as Rohlin’s disintegration theorem, and we adopt the version in [S12].

**Definition 9.7.** Let $f:X\to Y$ be a measurable map between two measurable spaces and let $\mu$ be a measure on $X$ with projection $\mu_{Y}=f\mu$ on $Y$. We call a collection of measures $\{\mu_{y}\}_{y\in Y}$ a system of conditional measures if the following properties hold,

- : For all $y\in Y$, $\mu_{y}$ is a measure supported on $f^{-1}(y)$ and for $\mu_{Y}$ almost all $y\in Y$, $\mu_{y}$ is a probability measure.

- : We have the law of measure disintegration. For all Borel set $B\subset X$, we have

  $$\mu(B)=\int\mu_{y}(B)d\mu_{Y}(y).$$

If $X,Y$ are also metric spaces ($f$ need not to be continuous) we require further that the following holds for $\mu_{Y}$ almost all $y\in Y$.

- : $\mu_{y}=\lim_{r\to 0}\mu_{f^{-1}(B(y,r))},$ where the limit is in the weak\* sense and $\mu_{f^{-1}(B(y,r))}$ is the conditional measure of $\mu$ on $f^{-1}(B(y,r))$, namely, for any Borel set $B\subset X$ with positive $\mu$ measure,

  $$\mu_{f^{-1}(B(y,r))}(B)=\frac{\mu(B\cap f^{-1}(B(y,r)))}{\mu(B)}.$$

**Theorem 9.8.** Let $f:X\to Y$ be a measurable map between two metric spaces with corresponding Borel $\sigma$-algebra. Then there exists a system of conditional measures.

Then we have the following result due to [W16, Lemma 6.4] which is a direct consequence of the conditional Shannon-McMillan-Breiman theorem, Egorov’s theorem and the Portmanteau theorem.

**Theorem 9.9 (Wu).** Let $(X,S,\mu)$ be an ergodic dynamical system with $X$ being a Borel space. Let $\mathcal{A}$ be a finite partition of $X$ such that $\vee_{i=0}^{\infty}S^{-i}\mathcal{A}$ generates the sigma-algebra of $X.$ For each $x\in X$ not on the boundaries of sets in $\vee_{i=1}^{n}S^{-i}\mathcal{A}$, for each $n\in\mathbb{N}$ we denote $A_{n}(x)$ the unique atom $A$ of $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ such that $x\in A.$

If $\mu$ does not give positive measures to boundaries of $S^{-i}\mathcal{A}$ for all $i\in\mathbb{N}$ and $h(S,\mu)>0$ then there exist a Bernoulli factor $(\Omega,S_{B},\nu)$ with measurable factorization map $f:X\to\Omega$ and for each $\delta>0$ there exist a $X_{\delta}\subset X$ and a constant $C_{\delta}$ with the following properties,

- :$\mu(X_{\delta})>1-\delta.$

- :For all $x\in X_{\delta}$ and $n\geq 1$, $\mu_{f(x)}(A_{n}(x))\geq C_{\delta}2^{-n\delta}$ and $\mu_{f(x)}$ is a probability measure.

- :For all integers $n\geq 1$, there exists a measurable set $B^{n}_{\delta}\subset\Omega$ with $\nu(B^{n}_{\delta})\geq 1-\delta$ and a $r=r(\delta,n)>0$ such that for all $\omega\in B^{n}_{\delta}$ and all atoms $A_{n}$ we have

  $$\frac{\mu(f^{-1}(B(\omega,r))\cap A_{n})}{\mu(f^{-1}(B(\omega,r)))}\geq(1-\delta)\mu_{\omega}(A_{n}).$$

The following result is a variant of [W16, Theorem 6.1].

**Theorem 9.10.** We adopt the conditions in Theorem 9.9. In addition we let $\epsilon>0$ be arbitrarily chosen in $(0,1)$ and $\alpha$ be an arbitrary irrational number in $(0,1).$ For each $\delta\in(0,1)$, there is a constant $c_{\delta}>0$ and $X^{\prime}_{\delta}$ with full $\mu$ measure such that the following statement holds:

- For all $n\geq 1,$ all $x\in X^{\prime}_{\delta}$ and all $K\subset\mathbb{N}$ with lower natural density at least $\rho>2\delta+\epsilon,$ there is a collection $\mathcal{M}_{n}=\mathcal{M}_{n}(x,K)$ of at most $c_{\delta}2^{n\delta}$ atoms of $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ with the following properties. Denote the union of elements in $\mathcal{M}_{n}$ as $M_{n}$. We construct the following sequence

  $$K^{\prime}(x)=\{k\in\mathbb{N}:S^{k}(x)\in M_{n}\}.$$

  Then the following set has Lebesgue measure at least $\epsilon$

  $$A_{K\cap K^{\prime}(x)}(\alpha)=\overline{\{R^{k}_{\alpha}(0):k\in K\cap K^{\prime}(x)\}}.$$

*Proof.* We use Theorem 9.9 to find a set $X_{\delta}$ with $\mu(X_{\delta})>1-\delta$. Then for each integer $n\geq 1$ we can find $B^{n}_{\delta}$ with $\nu(B^{n}_{\delta})\geq 1-\delta$ and $r=r(\delta,n)>0.$ Without loss of generality we shall assume that $r=d^{-k}$ where $d$ is the number of digits of the Bernoulli system and $k$ is an integer. For each $\omega\in B^{n}_{\delta}$ we have

$$\frac{\mu(f^{-1}(B(\omega,r))\cap A_{n})}{\mu(f^{-1}(B(\omega,r)))}\geq(1-\delta)\mu_{\omega}(A_{n}).$$

Now because of the topology we chose for $\Omega$, we see that $B(\omega,r)$ consists of all sequences in $\Omega$ with the same first $k$ digits as $\omega.$ In particular if $\omega^{\prime}\in B(\omega,r)$ then $B(\omega^{\prime},r)=B(\omega,r).$ This property reflects the fact that $\Omega$ is an ultrametric space. Notice that for any Bernoulli system $(\Omega,S_{B},\nu)$, any ball of positive radius has positive $\nu$ measure. In particular $\mu(f^{-1}(B(\omega,r)))>0$ and by properties $(2)$ and $(3)$ in Theorem 9.9, for each $\omega^{\prime}\in B^{n}_{\delta}\cap B(\omega,r)$ we have

$$\frac{\mu(f^{-1}(B(\omega,r))\cap A_{n})}{\mu(f^{-1}(B(\omega,r)))}=\frac{\mu(f^{-1}(B(\omega^{\prime},r))\cap A_{n})}{\mu(f^{-1}(B(\omega^{\prime},r)))}\geq(1-\delta)\mu_{\omega^{\prime}}(A_{n})\geq(1-\delta)C_{\delta}2^{-n\delta}$$

whenever $A_{n}=A_{n}(x)$ for some $x\in X_{\delta}\cap f^{-1}(\omega^{\prime})$. Now it is possible to see that for all $x$ in the set $X_{\delta}\cap f^{-1}(B(\omega,r)\cap B^{n}_{\delta})$ we have

$$\frac{\mu(f^{-1}(B(\omega,r))\cap A_{n}(x))}{\mu(f^{-1}(B(\omega,r)))}\geq(1-\delta)C_{\delta}2^{-n\delta}.$$

On the other hand we clearly have

$$\sum_{\text{atoms }A_{n}}\frac{\mu(f^{-1}(B(\omega,r))\cap A_{n})}{\mu(f^{-1}(B(\omega,r)))}=1.$$

Since $\mu$ is not supported on boundaries of any atom we see that $X_{\delta}\cap f^{-1}(B(\omega,r)\cap B^{n}_{\delta})$ can intersect at most

$$\frac{2^{n\delta}}{(1-\delta)C_{\delta}}$$

many atoms of $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ since different atoms can intersect only on boundaries. Now let $Y(\omega)=X_{\delta}\cap f^{-1}(B(\omega,r)\cap B^{n}_{\delta})$. Since there are only finitely many $r$ balls in $\Omega$ we see that as $\omega$ varies in $B^{n}_{\delta}$ there are finitely many different sets of form $Y(\omega).$ Denote the collection of these sets as $\{Y_{1},\dots,Y_{N(n)}\}$ where $N(n)$ is an integer. For each $i\in\mathcal{I}=\{1,\dots,N(n)\}$, let $\Omega(i)\subset B^{n}_{\delta}$ be the set of form $B(\omega,r)\cap B^{n}_{\delta}$ such that $Y_{i}=X_{\delta}\cap f^{-1}(\Omega(i)).$ We notice here that the union of all $Y_{i}$ is a rather large subset of $X$, more precisely we have the following result,

$$\mu\left(\bigcup_{i\in\mathcal{I}}Y_{i}\right)=\mu\left(X_{\delta}\cap f^{-1}(B^{n}_{\delta})\right)\geq 1-2\delta.$$

For each $i\in\mathcal{I}$ we write the collection of atoms intersecting $Y_{i}$ as $\mathcal{M}_{n}(i)$ and write their union as $M_{n}(i).$ Then we saw that

$$\#\mathcal{M}_{n}(i)\leq\frac{2^{n\delta}}{(1-\delta)C_{\delta}}.$$

Now we consider the following sequence for $x\in X,$

$$K(x)=\{k\in\mathbb{N}:S^{k}(x)\in X_{\delta}\}$$

by the ergodic theorem we see that for $\mu$ almost all $x\in X,$ $K(x)$ has natural density at least $1-\delta.$ For each $i\in\mathcal{I}$ and $x\in X$ we construct the following set

$$K^{\prime}_{i}(x)=\{k\in\mathbb{N}:S^{k}(x)\in M_{n}(i)\}$$

and we see that

$$\begin{aligned}K(x)\cap K^{\prime}_{i}(x)&=&\{k\in\mathbb{N}:S^{k}(x)\in M_{n}(i)\cap X_{\delta}\}\\ &\supset&\{k\in\mathbb{N}:S^{k}(x)\in Y_{i}\}\\ &=&\{k\in\mathbb{N}:S^{k}(x)\in f^{-1}(\Omega(i))\cap X_{\delta}\}\\ &=&K(x)\cap K(f(x),\Omega(i)).\end{aligned}$$

By Lemma 9.4 and Theorem 9.6 we see that for $\mu$ almost all $x\in X$ and any sequence $K$ with lower natural density at least $2\delta+\epsilon$ there exists an $i\in\mathcal{I}$ such that

$$A_{K\cap K(x)\cap K(f(x),\Omega(i))}$$

has Lebesgue measure at least $\epsilon.$ This is because $K\cap K(x)$ has lower natural density at least $\delta+\epsilon$ for $\mu$ almost all $x\in X$ and $\sum_{i\in\mathcal{I}}\nu(\Omega(i))=\mu(B^{n}_{\delta})\geq 1-\delta$. This theorem follows since the above argument holds for all $n\geq 1$ and we can find a full measure set $X^{\prime}_{\delta}\subset X$ which satisfies all our requirements. ∎

## 10. Large sets, Bernoulli factors

**Theorem 10.1.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<1$. Then let $l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be an intersection. Then for all $a\in l_{u,v}$, $l_{u,v}$ is super sparse near $a$. Moreover, for each $\gamma>0,$ the following bound is uniform with respect to $|u|\in(\gamma,\gamma^{-1})$, $a\in l_{u,v},k\in\mathbb{N},$

$$\#(W(l_{u,v},a)\cap[k+1,k+N])=o(N).$$

*Proof.* For the moment let $A\subset\mathbb{R}^{2}$ be an arbitrary compact set. We define the following function $g_{A}:\mathbb{R}^{2}\times[0,1]\to\{0,1\}.$ For $(a,t)\in\mathbb{R}^{2}\times[0,1],$ we assign the value

$$g_{A}(a,t)=1\text{ if and only if }([a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}])\cap A\neq\emptyset,$$

where we use $[x,y]$ with $x,y\in\mathbb{R}^{2}$ for the line segment from $x$ to $y$ and $v_{t}$ is the vector with slope $3^{t}$ whose $Y$-projection has length $1$. To see that $g_{A}$ is measurable it is enough to see that $\{g(a,t)=0\}$ is Borel measurable. Let $(a,t)\in\mathbb{R}^{2}\times[0,1]$ be such that $([a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}])\cap A=\emptyset.$ Since $A$ is compact, for each $\eta\in[0,5,1]\cup[-1,-0.5]$ we see that $a+\eta v_{t}\notin A$ and therefore there exists positive number $r(\eta)>0$ such that $B(a+\eta v_{t},r(\eta))\cap A=\emptyset.$ We know that the segment $([a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}])$ is compact, therefore there exist positive number $r>0$ such that $([a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}])^{r}\cap A=\emptyset,$ where $([a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}])^{r}$ is the $r$-neighbourhood of $[a+0.5v_{t},a+v_{t}]\cup[a-0.5v_{t},a-v_{t}].$ Then it is easy to see that there exist two positive numbers $r(a),r(t)$ such that for each $(a^{\prime},t^{\prime})\in\mathbb{R}^{2}\times[0,1]$ with $|a^{\prime}-a|<r(a)$ and $|t^{\prime}-t|<r(t)$ we have

$$([a+0.5v_{t^{\prime}},a+v_{t^{\prime}}]\cup[a-0.5v_{t^{\prime}},a-v_{t^{\prime}}])\cap A=\emptyset.$$

This shows that $\{g_{A}(a,t)=0\}$ is in fact an open set and therefore $g_{A}$ is measurable.

Now let $A=(A_{3}\times A_{2})\cup(A_{3}\times A_{2}+(0,\pm 1))\cup(A_{3}\times A_{2}+(\pm 1,0))\cup(A_{3}\times A_{2}+(\pm 1,\pm 1))$ (there are in total $9$ translated copies of $A_{3}\times A_{2}$) and $\alpha=\log 2/\log 3$. In what follows we omit the subscript $A$ in $g_{A}.$

Suppose the uniform sparseness condition does not hold. We shall restrict to the special case when $u\in[1,3)$ and the general case follows similarly. We see that there is a positive number $\rho$, a sequence $\{l_{k}\}_{k\geq 1}$ of lines with slope $\{u_{k}\}_{k\geq 1}\subset[1,3)$, a sequence $\{a_{k}\}_{k\geq 1}\subset A_{3}\times A_{2}$ of points with $a_{k}\in l_{k},k\geq 1$ and sequences of integers $N_{k},n_{k}$ with $N_{k}\to\infty$ such that

$$\frac{1}{N_{k}}\#W(l_{k},a_{k})\cap[n_{k}+1,n_{k}+N_{k}]\geq\rho>0.$$

For convenience, we have written $W(l_{k},a_{k})$ for $W(l_{k}\cap A,a_{k}).$ Since we are always considering the intersection, it is possible to drop the $\cap A$ without causing confusions. Denote $t_{k}=\log u_{k}/\log 3\in[0,1).$ Now we define a dynamical system $(U,S,\mu)$ according to this initial choice of $a_{k},l_{k}$. First we set $U=[0,1]^{2}\times[0,1].$ Let $a=(x,y)\in A_{3}\times A_{2}$ and $\theta\in[0,1)$

$$S(a,\theta)=(T((x,y),\theta),R_{\alpha}(\theta)),$$

$$T((x,y),\theta)=\begin{cases}(x,2y\mod 1),\text{ if $\theta+\alpha\leq 1$}\\
(3x\mod 1,2y\mod 1),\text{ if $\theta+\alpha>1$}.\end{cases}$$

We notice that for any $a\in A$ and any $t\in[0,1]$ the orbit of $(a,t)$ always lies in $(A_{3}\times A_{2})\times[0,1].$ Having defined the dynamics we now construct a measure. Denote $x_{k}=(a_{k},t_{k}).$ For each $k$ we construct the following measure in $\mathcal{P}(U).$

$$\mu_{k}=\frac{1}{N_{k}}\sum_{i=n_{k}+1}^{n_{k}+N_{k}}\delta_{S^{i}(x_{k})}.$$

Then by taking a sub-sequence if necessary we assume that

$$\mu_{k}\to\mu$$

weakly in $\mathcal{P}(U).$ This measure $\mu$ is not necessarily $S$-invariant because it might give positive measure on the discontinuities of $S$. If we identify $[0,1]^{2}$ with $\mathbb{R}^{2}/\mathbb{Z}^{2}=\mathbb{T}^{2}$ then $S$ is discontinuous precisely at points $(a^{\prime},t^{\prime})$ with $t^{\prime}=1-\alpha.$ This is where we are about to choose a different multiplication map for the $[0,1]^{2}$ component. However it is easy to see that the projection of $\mu$ onto the $[0,1]$ component is precisely the Lebesgue measure because $\alpha\notin\mathbb{Q}$ and $R_{\alpha}$ is uniquely ergodic. Thus $S$ is $\mu$-a.e. continuous and therefore $\mu$ is $S$-invariant (see Theorem 3.3, statement 3). Now we take a $\mu$-typical $x\in U$. Suppose that $x=(a^{\prime},t^{\prime})$, we want to estimate the following average,

$$\lim_{N\to\infty}\frac{1}{N}\sum_{i=0}^{N-1}g(S^{i}(a^{\prime},t^{\prime})).$$

Thus for $\mu$.a.e $(a^{\prime},t^{\prime})$ we denote $\mu_{a^{\prime},t^{\prime}}$ to be the ergodic component of $(a^{\prime},t^{\prime})$ and we see that,

$$\lim_{N\to\infty}\frac{1}{N}\sum_{i=0}^{N-1}g(S^{i}(a^{\prime},t^{\prime}))=\int g(a,t)\mu_{a^{\prime},t^{\prime}}(a,t).$$

Suppose $\sigma(a^{\prime},t^{\prime})$ is the ergodic disintegration measure of $\mu$ against the $S$-invariant $\sigma$-algebra we see that

$$\begin{aligned}\int\int g(a,t)\mu_{a^{\prime},t^{\prime}}(a,t)\sigma(a^{\prime},t^{\prime})&=&\int g(a,t)\mu(a,t)\\ &\geq&\limsup_{k\to\infty}\frac{1}{N_{k}}\sum_{i=n_{k}+1}^{n_{k}+N_{k}}g(S^{i}(x_{k}))\\ &\geq&\limsup_{k\to\infty}\frac{1}{N_{k}}\#W(l_{k},a_{k})\cap[n_{k}+1,n_{k}+N_{k}]\geq\rho>0.\end{aligned}$$

In the second step, we have used the fact that $\{g(a,t)=1\}$ is a closed set and we also used the Portmanteau theorem ( Theorem 3.3, statement 2). For the third step we used the fact that $A_{3}$ is $\times 3\mod 1$ invariant and $A_{2}$ is $\times 2\mod 1$ invariant. We would get an equality in the third step if the sets $A_{2},A_{3}$ would be strictly invariant under the maps $\times 2,\times 3$ respectively. Intuitively we transferred the upper Banach density in our initial data to the upper natural density almost surely along the orbit average. For this reason, for each $(a,t)\in U$ we denote $W^{\prime}(a,t)$ to be the following sequence,

$$W^{\prime}(a,t)=\{k\in\mathbb{N}:g(S^{k}(a,t))=1\}.$$

We see that there is an ergodic component $\mu_{a^{\prime},t^{\prime}}$ such that

$$\int g(a,t)\mu_{a^{\prime},t^{\prime}}(a,t)\geq\rho.$$

Consider now the dynamical system $(U,S,\mu_{a^{\prime},t^{\prime}})$, it is ergodic by construction with the property that for $\mu_{a^{\prime},t^{\prime}}$ almost all $(a^{\prime\prime},t^{\prime\prime})\in U$

$$\lim_{N\to\infty}\frac{1}{N}\sum_{i=0}^{N-1}g(S^{i}(a^{\prime\prime},t^{\prime\prime}))\geq\rho.$$

In order to apply Theorem 9.10 we need to address some issues. We divide the rest of proof into three subsections.

### 10.1. Partitions and boundaries

First we take an initial partition $\mathcal{A}$ of $[0,1]^{2}\times[0,1]$ by taking

$$A_{i,j}\times C_{k},$$

where we define for $(i,j)\in\{0,1,2\}\times\{0,1\}$ the following partition $\mathcal{B}$ of $[0,1]^{2}$

$$A_{i,j}=\left[\frac{i}{3},\frac{i+1}{3}\right]\times\left[\frac{j}{2},\frac{j+1}{2}\right],$$

and a partition $\mathcal{C}$ of $[0,1]$ as $C_{1}=[1-\alpha,1],C_{2}=[0,1-\alpha).$ We see that $\vee_{i=0}^{\infty}S^{-i}\mathcal{A}$ generates the Borel $\sigma$-algebra of $[0,1]^{2}\times S^{1}$ and therefore $h(S,\mu_{a^{\prime},t^{\prime}})=h(S,\mu_{a^{\prime},t^{\prime}},\mathcal{A}).$ Our first issue is that $\mu_{a^{\prime},t^{\prime}}$ could give positive measure on boundaries of $\{S^{-i}\mathcal{A}\}_{i\geq 0}$. We see that the $[0,1]$ component of $\mu_{a^{\prime},t^{\prime}}$ is $+\alpha\mod 1$ invariant and thus it is the Lebesgue measure. If $\mu_{a^{\prime},t^{\prime}}$ does give positive measure on boundaries of $\{S^{-i}\mathcal{A}\}_{i\geq 0}$ then its $[0,1]^{2}$ component gives positive measure on boundaries of the $[0,1]^{2}$ component of $\{S^{-i}\mathcal{A}\}_{i\geq 0}$, which are rectangles with edges that project to either dyadic rational numbers on $Y$-axis or triadic rational numbers on $X$-axis. In this case the $Y$-component of $\mu_{a^{\prime},t^{\prime}}$ is then supported on finitely many rational numbers since it is $\times 2\mod 1$ invariant and we can focus on the $X$-component. For the other case, the projection on $X$-axis does not define a dynamical system. In this case it can be seen that the $[0,1]^{2}$ component of $\mu_{a^{\prime},t^{\prime}}$ supports on finitely many horizontal lines with rational $X$-coordinates. Suppose the former case and the later case can be treated in a similar way. We consider the following dynamical system

$$(A_{3}\times[0,1],S_{X},\mu^{X}_{a^{\prime},t^{\prime}}).$$

Here $S_{X}$ is defined as follows,

$$S_{X}(x,\theta)=(T_{X}(x,\theta),R_{\alpha}(\theta)),$$

$$T_{X}(x,\theta)=\begin{cases}x,\text{ if $\theta+\alpha\leq 1$}\\
3x\mod 1,\text{ if $\theta+\alpha>1$},\end{cases}$$

and $\mu^{X}_{a^{\prime},t^{\prime}}$ is the corresponding projected measure. If $\mu^{X}_{a^{\prime},t^{\prime}}$ still supports on boundaries we see that the $[0,1]^{2}$ component of $\mu_{a^{\prime},t^{\prime}}$ supports on finitely many rational points and this case was already studied in Theorem 8.2. Therefore we can assume that at least one of the $X$ or $Y$ coordinate projections of $\mu_{a^{\prime},t^{\prime}}$ does not support on boundaries and we then perform the following entropy arguments for either $(U,S,\mu_{a^{\prime},t^{\prime}})$ or one of its projections. We only illustrate the argument for $(U,S,\mu_{a^{\prime},t^{\prime}})$ and the arguments for its projections are similar.

### 10.2. Zero entropy

We now consider the case when $h(S,\mu_{a^{\prime},t^{\prime}})=0$. In this case for each integer $n\geq 1$, the atoms of $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ are of form $B\times C$ where $B\subset[0,1]^{2}$ is a rectangle with dimension $3^{-n^{\prime}}\times 2^{n}$ where $n^{\prime}$ satisfies $2^{-n}\leq 3^{-n^{\prime}}\leq 3\times 2^{-n}$ (so the rectangle is almost a square) and $C$ is one of the atoms of $\vee_{i=0}^{n}R^{-i}_{\alpha}\mathcal{C}.$ The number of atoms in $\vee_{i=0}^{n}R^{-i}_{\alpha}\mathcal{C}$ is at most $2n$ and for each $C$ the number of different atoms $B\times C$ is between $2^{2n}/3$ and $3\times 2^{2n}.$ Now if the entropy $\frac{1}{n}H(\mu_{a^{\prime},t^{\prime}},\vee_{i=0}^{n}S^{-i}\mathcal{A})$ is smaller than a given small number $\epsilon$ for all large enough $n$ then there exist $\delta(\epsilon)=O(\epsilon)$ such that $O(2^{\delta n})$ many atoms in $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ support at least $1-\delta$ portion of $\mu_{a^{\prime},t^{\prime}}$ measure.

To see this, let $V$ be a finite set of points of cardinality greater than $2^{n}$ and for each $v\in V$ we give a probability $p_{v}\in(0,1)$ such that $\sum_{v\in V}p_{v}=1.$ If the entropy, namely $-\sum_{v\in V}p_{v}\log p_{v}<n\epsilon^{\prime}$ for a number $\epsilon^{\prime}>0$, then for another number $\delta^{\prime}>0$ we define the following subset

$$V_{\delta^{\prime}}=\{v\in V:p_{v}\geq 2^{-n\delta^{\prime}}\}.$$

Then it is easy to see that

$$\sum_{v\in V}p_{v}(-\log p_{v})=\sum_{v\in V_{\delta^{\prime}}}p_{v}(-\log p_{v})+\sum_{v\notin V_{\delta^{\prime}}}p_{v}(-\log p_{v})<n\epsilon^{\prime}.$$

If $v\notin V_{\delta^{\prime}}$ then $-\log p_{v}>n\delta^{\prime}\log 2$ and therefore

$$n\epsilon^{\prime}>\sum_{v\notin V_{\delta^{\prime}}}p_{v}(-\log p_{v})>\sum_{v\notin V_{\delta^{\prime}}}n\delta^{\prime}p_{v}\log 2.$$

Then we see that

$$\sum_{v\in V_{\delta^{\prime}}}p_{v}=1-\sum_{v\notin V_{\delta^{\prime}}}p_{v}>1-\frac{1}{\log 2}\frac{\epsilon^{\prime}}{\delta^{\prime}}.$$

On the other hand because $\sum_{v\in V}p_{v}=1$ we see that

$$\#V_{\delta^{\prime}}\leq 2^{n\delta^{\prime}}.$$

Then we choose $\delta^{\prime}=\sqrt{\epsilon^{\prime}}$ and we see that at least $1-\delta^{\prime}/\log 2$ portion of the measure $p_{v},v\in V$ is supported in a collection of less than $2^{n\delta^{\prime}}$ many points in $V$.

Now we apply the above result to our dynamical system $(U,S,\mu_{a^{\prime},t^{\prime}})$ and denote the collection of those $O(2^{\delta n})$ atoms in $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ as $\mathcal{M}_{n}$ and their union as $M_{n}$. We can choose an $\epsilon>0$ such that $\delta=\delta(\epsilon)<\rho.$ Now because $\mu_{a^{\prime},t^{\prime}}$ is an ergodic component of $a^{\prime},t^{\prime}$ we see that by the ergodic theorem, for $\mu_{a^{\prime},t^{\prime}}$.a.e $(a^{\prime\prime},t^{\prime\prime})\in U,$

$$\{k\in\mathbb{N}:S^{k}(a^{\prime\prime},t^{\prime\prime})\in M_{n}\}$$

has natural density at least $1-\delta$. Since $1-\delta+\rho>1$ we see that

$$K=\{k\in\mathbb{N}:S^{k}(a^{\prime\prime},t^{\prime\prime})\in M_{n}\}\cap W^{\prime}(a^{\prime\prime},t^{\prime\prime})$$

has natural density at least $\rho-\delta.$ For each $k\in K$ we see that $S^{k}(a^{\prime\prime},t^{\prime\prime})\in M_{n}$ and $g(S^{k}(a^{\prime\prime},t^{\prime\prime}))=1.$ Denote $a^{\prime\prime}_{k},t^{\prime\prime}_{k}$ to be the $[0,1]^{2}$ and $[0,1]$ components of $S^{k}(a^{\prime\prime},t^{\prime\prime})$ respectively. Then we can find a point $b^{\prime\prime}_{k}\in A$ such that $|\pi_{Y}(a^{\prime\prime}_{k}-b^{\prime\prime}_{k})|\in[0.5,1]$ and the line segment $[a^{\prime\prime}_{k},b^{\prime\prime}_{k}]$ has slope $3^{t^{\prime\prime}_{k}}.$ This implies that $|a^{\prime\prime}_{k}-b^{\prime\prime}_{k}|\in[0.5,\sqrt{2}]\subset[1/6,1.5].$

As $\mathcal{M}_{n}$ is a collection of at most $O(2^{\delta n})$ many atoms in $\vee_{i=0}^{n}S^{-i}\mathcal{A},$ the $[0,1]^{2}$ component of $\mathcal{M}_{n}$ consist at most $O(2^{\delta n})$ many almost squares, notices that they are not necessary disjoint. We denote the $[0,1]^{2}$ component of $\mathcal{M}_{n}$ as $\mathcal{Q}_{n}$ and we see that for each $k\in K$, there exist a $Q\in\mathcal{Q}_{n}$ such that $a^{\prime\prime}_{k}\in Q.$ It is also easy to see that $t^{\prime\prime}_{k}=R^{k}_{\alpha}(t^{\prime\prime}).$ Let $t^{*}$ be a limit point of $\{t^{\prime\prime}_{k}\}_{k\in K}.$ Since $\mathcal{Q}_{n}$ is a finite collection of closed sets we see that $\bigcup_{Q\in\mathcal{Q}_{n}}Q$ s a closed set. Assume that $\lim_{j\to\infty}t^{\prime\prime}_{k_{j}}=t^{*}$ for a subsequence $\{k_{j}\}_{j\in\mathbb{N}}$ of $K.$ Then $\{a^{\prime\prime}_{k_{j}}\}_{j\in\mathbb{N}}$ has a limit point $a^{*}$ in $\bigcup_{Q\in\mathcal{Q}_{n}}Q.$ Since $A_{3},A_{2}$ are compact we see that this limit point is contained in $A_{3}\times A_{2}$ as well. Moreover since $A$ is also compact we see that we can assume the sequence $\{b_{k_{j}}\}_{j\in\mathbb{N}}$ converges to a limit point $b^{*}$ in $A$ and $|b^{*}-a^{*}|\in[1/6,1.5]$ and the line segment $[a^{*},b^{*}]$ has slope $3^{t^{*}}.$ We have seen that $A_{K}=\overline{\{R^{k}_{\alpha}(t^{\prime\prime}):k\in K}\}$ has Lebesgue measure at least $\rho-\delta,$ see Lemma 5.1 and Lemma 9.3. Recall the smooth map $e:[0,1]\to S^{1}$ constructed in the proof of Theorem 8.1. Then it is easy to see that there exists constant $c>0$ such that we can find a set $E$ of directions with Lebesgue measure at least $c(\rho-\delta)$ such that for each $e^{\prime}\in E$ there is a point $x_{e^{\prime}}\in A_{3}\times A_{2}$ and $Q\in\mathcal{Q}_{n}$ such that $x_{e^{\prime}}\in Q.$ Moreover there exists $y_{e^{\prime}}\in A$ with distance $|x_{e^{\prime}}-y_{e^{\prime}}|\in[1/6,1.5]$ and

$$\frac{y_{e^{\prime}}-x_{e^{\prime}}}{|y_{e^{\prime}}-x_{e^{\prime}}|}=e^{\prime}.$$

We notice that $A$ and $A_{3}\times A_{2}$ have the same Hausdorff dimension. For all large enough integers $n$, we can find at least $0.5c(\rho-\delta)2^{n}$ many $2^{-n}$-separated directions in $E$ and we denote this collection of direction as $\mathcal{E}_{n}.$ By the pigeonhole principle we see that there exists $Q\in\mathcal{Q}_{n}$ such that it contains $O(2^{-\delta n}(0.5c(\rho-\delta)2^{n}))$ many points of form $\{x_{e^{\prime}}\}_{e^{\prime}\in\mathcal{E}_{n}}.$ Then the corresponding points $y_{e^{\prime}}$ are all at least $0.5/2^{n}$-separated. As this holds for all large enough $n$ we see that this implies that $\overline{\dim_{\mathrm{B}}}A\geq 1-\delta$ but we constructed $\delta=O(\epsilon)$ therefore by letting $\epsilon$ be small enough we obtain a contradiction because we assumed that $\dim_{\mathrm{H}}A_{3}\times A_{2}=\overline{\dim_{\mathrm{B}}}A_{3}\times A_{2}<1$.

### 10.3. Positive entropy

Now finally we can assume that $(U,S,\mu_{a^{\prime},t^{\prime}})$ has positive entropy, that is, $h(S,\mu_{a^{\prime},t^{\prime}})>0.$ We saw that for $\mu_{a^{\prime},t^{\prime}}$ almost all $x=(a^{\prime\prime},t^{\prime\prime})\in U$, $W^{\prime}(a^{\prime\prime},t^{\prime\prime})$ has lower natural density at least $\rho.$ Now we want to apply Theorem 9.10. Let $\delta>0$ be such that $\rho>2\delta.$ Then exists a constant $c_{\delta}>0$ and for each $n\geq 1$ there exist a set $U_{\delta}\subset U$ with full $\mu_{a^{\prime},t^{\prime}}$ measure such that for each $x\in U_{\delta}$, there is a collection $\mathcal{M}_{n}$ of at most $c_{\delta}2^{\delta n}$ atoms in $\vee_{i=0}^{n}S^{-i}\mathcal{A}$ with union $M_{n}$ such that

$$A_{W^{\prime}(a^{\prime\prime},t^{\prime\prime})\cap\{k\in\mathbb{N}:S^{k}(x)\in M_{n}\}}$$

has Lebesgue measure at least $\rho-2\delta.$ Then the rest of the argument is the same as that of the zero entropy case. ∎

## 11. Larger set, dimension decompositions

**Figure 1.** An illustration

**(a)** $l_{u,v}\cap(A_{3}\times A_{2})$

**(b)** $\bigcup_{t\in A^{\prime\prime}_{2}}(l_{u,v}+(0,-t))\cap(A_{3}\times A^{\prime}_{2})$

We have discussed in Section 1.2 that for the case when $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}>1$, one cannot expect sparseness in the sense of Definition 4.2 to hold for $A_{2}\cap A_{3}.$ Here we shall discuss a certain way to decompose $A_{2}\cap A_{3}$ into subsets which are super sparse in the sense of Definition 4.2. We notice that it is always possible to decompose any set into a union singletons. So what makes the decomposition discussed at the end of Section 1.2 special is that we can index the components of the decomposition in a certain uniform way which can be realized as a Cantor set with a certain dimension.

First, let $A_{2},A_{3}$ be as stated in Section 3.5 and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s\in[1,2].$ Moreover suppose that there exist two closed $\times 2\mod 1$ invariant sets $A^{\prime}_{2},A^{\prime\prime}_{2}$ such that $A_{2}=A^{\prime}_{2}+A^{\prime\prime}_{2}\mod 1.$ Suppose that $\dim_{\mathrm{H}}A^{\prime}_{2}+\dim_{\mathrm{H}}A_{3}<1.$ Then we can decompose $A_{2}\cap A_{3}$ into everywhere super sparse components indexed by $A^{\prime\prime}_{2}.$ Now we show the details. Let $l_{u,v}$ be the line segment $\{y=ux+v\}\cap[0,1]^{2}.$ For now we ignore the $\mod 1$ actions and consider $A_{2},A_{3}$ as perodic subsets in $\mathbb{R}^{2}.$ Then we see that

$$\begin{aligned}l_{u,v}\cap(A_{3}\times A_{2})&=&l_{u,v}\cap(A_{3}\times(A^{\prime}_{2}+A^{\prime\prime}_{2}))\\ &=&\bigcup_{t\in A^{\prime\prime}_{2}}l_{u,v}\cap(A_{3}\times(A^{\prime}_{2}+t))\\ &=&\bigcup_{t\in A^{\prime\prime}_{2}}(l_{u,v}+(0,-t))\cap(A_{3}\times A^{\prime}_{2})+(0,t)\end{aligned}$$

Notice that in $\mathbb{R}^{2}/\mathbb{Z}^{2}$, $l_{u,v}+(0,-t)$ might not be a line segment but a finite union of line segments. Since $\dim_{\mathrm{H}}A_{3}+\dim_{\mathrm{H}}A^{\prime}_{2}<1$ we see that for each $t\in A^{\prime\prime}_{2}$, $(l_{u,v}+(0,-t))\cap(A_{3}\times A^{\prime}_{2})$ is everywhere super sparse. Since sparseness does not change under translations we see that

$$l_{u,v,t}=l_{u,v}\cap(A_{3}\times(A^{\prime}_{2}+t))$$

is everywhere super sparse. Thus $\bigcup_{t\in A^{\prime\prime}_{2}}l_{u,v,t}$ is the required decomposition. There is a more geometric way of viewing this decomposition which is already suggested in the above argument. We see that for each $t\in A^{\prime\prime}_{2}$, $l_{u,v,t}$ is a translated copy of $(l_{u,v}+(0,-t))\cap(A_{3}\times A^{\prime}_{2}).$ In this way, we can consider $A_{3}\times A^{\prime}_{2}$ as a fixed set and in order to obtain $l_{u,v}\cap(A_{3}\times A_{2})$ it is enough to construct the intersections $l_{u,v}+(0,-t))\cap(A_{3}\times A^{\prime}_{2})$ for each $t\in A^{\prime\prime}_{2}.$ See Figure 1 for an illustration.

The above discussion holds only in the case when $A_{2}$ can be written as a sum set of two closed $\mod 1$ invariant sets. This seems to be rather restrictive. We shall see that the discussion above enjoys a great amount of generality.

**Lemma 11.1.** Let $A_{2}\subset[0,1]$ be a closed $\times 2\mod 1$ invariant set with $\dim_{\mathrm{H}}A_{2}=s\in(0,1].$ Let $s^{\prime}<s$ be a fixed number. Then for each $\epsilon>0,$ there exists $m\in\mathbb{N}$, two closed $\times 2^{m}\mod 1$ invariant sets $A^{\prime}_{2},A^{\prime\prime}_{2}$ such that

$$A\subset A^{\prime}_{2}+A^{\prime\prime}_{2}\mod 1$$

and

$$|\dim_{\mathrm{H}}A^{\prime}_{2}-s^{\prime}|\leq\epsilon,\dim_{\mathrm{H}}A\geq\dim_{\mathrm{H}}A^{\prime}_{2}+\dim_{\mathrm{H}}A^{\prime\prime}_{2}-\epsilon.$$

*Proof.* Since $A_{2}$ is $\times 2\mod 1$ invariant we see that

$$A_{2}\subset\frac{1}{2}A_{2}\cup\left(\frac{1}{2}A_{2}+\frac{1}{2}\right).$$

Then $A_{2}$ is a sub-self-similar set with respect to the following IFS,

$$f_{1}:x\in[0,1]\to\frac{1}{2}x,f_{2}:x\in[0,1]\to\frac{1}{2}x+\frac{1}{2}.$$

Now we construct a binary tree $T$ associated with $A_{2}.$ We take the root to be $[0,1]$, the vertices of $T$ are precisely the dyadic intervals intersecting $A_{2}$ and the tree is constructed according to the ancestry of dyadic intervals. Precisely, for each $k\in\mathbb{N}$ we consider the following collection of intervals

$$\mathcal{D}_{k}=\{[l2^{-k},(l+1)2^{-k}]:l\in\{0,\dots,2^{k}-1\}\}.$$

Then for each $D_{k}\in\mathcal{D}_{k}$ such that $D_{k}\cap A_{2}\neq\emptyset$ we add it to the (level $k$) vertex set of $T$. For each pair of intervals $D_{k+1}\subset D_{k}$ such that $D_{k+1}\cap A_{2}\neq\emptyset$ we draw a edge between $D_{k+1}$ and $D_{k}$ inside $T.$ This tree $T$ is sub-self-similar in the sense that if we take any vertex $v$ of $T$ and consider the binary subtree $T_{v}$ of $T$ rooted at $v$, then for any infinite path in $T_{v}$ started with $v$, which can be written as sequence in $\{l,r\}^{\mathbb{N}}$ according to the left or right branch we choose for constructing the path, the same path exists also in $T$ started with the root of $T.$ We call the tree $T$ to be the associated tree of $A_{2}$, and we easily see that this procedure can be reversed in the sense that given any sub-self-similar tree $T^{\prime}$ we can find uniquely a sub-self-similar set $F$ whose associated tree is precisely $T^{\prime}.$ We then call $F$ to be the limit set of $T^{\prime}.$

Now let $M$ be large enough such that the number $N_{M}$ of intervals in $\mathcal{D}_{M}$ intersecting $A_{2}$ satisfies

$$2^{(s-\epsilon/2)M}\leq N_{M}\leq 2^{(s+\epsilon/2)M}.$$

Then we take this collection of $N_{M}$ intervals and construct a self-similar set with scaling ratio $2^{-M}$. This can be seen as first take the subtree $T_{M}$ up to vertices of level $M$, then for each vertex $v$ of $T_{M}$ with level $M$ (leaves) we put a copy of $T_{M}$ rooted at $v.$ We can do this iteratively and as a result we obtained a self-similar tree $\tilde{T}$ whose limit set is a self-similar set $\tilde{A}_{2}$ such that $A_{2}\subset\tilde{A}_{2}$ and

$$s\leq\dim_{\mathrm{H}}\tilde{A}_{2}\leq s+\frac{\epsilon}{2}.$$

It is also possible to see that $\tilde{A}_{2}$ can be represented in the following way with a digit set $D\subset\{0,\dots,2^{M}-1\},$

$$\tilde{A}_{2}=\left\{\sum_{i\geq 1}a_{i}/2^{Mi}:a_{i}\in D\subset\{0,\dots,2^{M}-1\}\right\}.$$

For each integer $N$ denote

$$D(N)=D+2^{M}D+\dots+2^{NM-M}D,$$

then we see that

$$\tilde{A}_{2}=\left\{\sum_{i\geq 1}a_{i}/2^{NMi}:a_{i}\in D(N)\right\}.$$

For each $n\in\{0,\dots,N-1\}$ We write $D_{I}=D+\dots+2^{nM}D,D_{II}=2^{(n+1)M}D+\dots+2^{NM-M}D$ then we see that

$$\tilde{A}_{2}=\left\{\sum_{i\geq 1}a_{i}/2^{NMi}:a_{i}\in D_{I}\right\}+\left\{\sum_{i\geq 1}a_{i}/2^{NMi}:a_{i}\in D_{II}\right\}\mod 1.$$

Now we write $A_{I}$ for the first term on the right hand size in the sum and $A_{II}$ for the second term. It is easy to see that $A_{I},A_{II}$ are closed $\times 2^{NM}\mod 1$ invariant sets. A straightforward counting shows that

$$\#D_{I}=\#D^{n+1},\#D_{II}=\#D^{N-n-1},$$

thus in particular we see that

$$\#D_{I}\#D_{II}=\#D(N).$$

We see that $\dim_{\mathrm{H}}A_{I}+\dim_{\mathrm{H}}A_{II}=\dim_{\mathrm{H}}\tilde{A}_{2}.$ Therefore we see that

$$\dim_{\mathrm{H}}A_{I}+\dim_{\mathrm{H}}A_{II}\leq s+\frac{\epsilon}{2}.$$

Moreover we have

$$\dim_{\mathrm{H}}A_{I}=\frac{n}{N}\dim_{\mathrm{H}}\tilde{A}_{2}.$$

Then we can choose a suitable pair $n,N$ such that

$$s^{\prime}-\epsilon\leq\frac{n}{N}\dim_{\mathrm{H}}\tilde{A}_{2}\leq s^{\prime}+\epsilon.$$

The result follows by taking $m=NM$ and $A^{\prime}_{2}=A_{I},A^{\prime\prime}_{2}=A_{II}$. ∎

## 12. Further remarks and problems

### 12.1. Casinos with multidimensional clocks

In this paper we only considered problems related with intersections between two invariant sets. One reason is that in Theorem 9.10 we coupled a Bernoulli system with an irrational rotation on the unit circle. There is no problem if we replace the irrational rotation with an irrational torus rotation. Let $\mathbb{T}^{k}$ be the unit torus. We view it as $[0,1]^{k}.$ Suppose that $\alpha_{1},\dots,\alpha_{k}$ are irrational numbers which are linearly independent over the field of rational numbers. Then the action

$$(x_{1},\dots,x_{k})\to(x_{1}+\alpha_{1}\mod 1,\dots,x_{k}+\alpha_{k}\mod 1)$$

is an irrational torus rotation. Like its one dimensional brother, irrational torus rotations are uniquely ergodic with the Lebesgue measure. One can also study discrepancy estimates, see [DT97]. All results in Section 9 can be generalized in this way. Let $p_{1},\dots,p_{k}$ be $k\geq 2$ integers such that $1,\log p_{2}/\log p_{1},\dots,\log p_{k}/\log p_{1}$ are linearly independent over the field of rational numbers. In the proof of Theorem 10.1, we used the fact that $1,\log 2/\log 3$ are linearly independent over rationals to construct the circle rotation $+\log 2/\log 3\mod 1.$ Arguing with the same manner, we can consider $l\cap A_{p_{1}}\times\dots\times A_{p_{k}}$ with a line $l$ in $\mathbb{R}^{k}$ which is not parallel with the coordinate axis. We also assume that $l$ is not contained in any subspaces generated by coordinate axis, otherwise we can drop some of $A_{p_{1}},\dots,A_{p_{k}}$. To see how to obtain a torus rotation, let $(x_{1},\dots,x_{k},\theta_{2},\dots,\theta_{k})\in[0,1]^{2k-1},$ we define the following map (which can be viewed as a higher dimensional version of the map $T$ defined in the proof of Theorem 10.1)

$$T(x_{1},\dots,x_{k},\theta_{2},\dots,\theta_{k})=(y_{1},\dots,y_{k},\{\theta_{2}+\log p_{2}/\log p_{1}\},\dots,\{\theta_{k}+\log p_{k}/\log p_{1}\})$$

where $y_{1},\dots,y_{k}$ are determined as follows

$$y_{1}=\{p_{1}x_{1}\}$$

and for each $i\in\{2,\dots,k\},$

$$y_{i}=\begin{cases}x_{i}&\text{ if $\theta_{i}-\log p_{1}>0$}\\
\{p_{i}x_{i}\}&\text{ else}.\end{cases}$$

Now we allow the direction vector of $l$ range inside $S^{k-1}$ whose coordinate components are contained in $(\delta,1-\delta)$ where $\delta>0$ can be arbitrarily chosen. Then if $l\cap A_{p_{1}}\times\dots\times A_{p_{k}}$ is large (in terms of sparseness which can be defined similarly for lines in $\mathbb{R}^{k}$), by using the torus rotation with vector $(\log p_{2}/\log p_{1},\dots,\log p_{k}/\log p_{1})$ we see that $A_{p_{1}}\times\dots\times A_{p_{k}}$ would have dimension at least $k-1$, the dimension of $S^{k-1}.$ Therefore we can upgrade Theorem 10.1 for intersections among more than two sets. As the main technical steps are the same for all $k\geq 2,$ we only illustrated the proof for $k=2$ in which case we have a better visualization. To be precise, we state the following higher dimensional version of Corollary 1.2.

**Corollary 12.1.** Let $k\geq 2$ be an integer. Let $A_{p_{1}},\dots,A_{p_{k}}$ be $k$ closed invariant subsets of $[0,1]$ with respect to $\times p_{1}\mod 1,\times p_{2}\mod 1\dots$ respectively. Assume that $\log p_{i}/\log p_{1}$ for $i\in\{2,\dots,k\}$ are irrational numbers which are linearly independent over the field of rational numbers. Suppose that $\sum_{i=1}^{k}\dim_{\mathrm{H}}A_{p_{i}}<k-1$ then for each $2k$-tuple $u_{1},\dots,u_{k},v_{1},\dots,v_{k}$ of non-zero real numbers we have

$$\overline{\dim_{\mathrm{B}}}\cap_{i=1}^{k}(u_{i}A_{p_{i}}+v_{i})=0.$$

Moreover, let $\delta>0$ be an arbitrarily chosen positive number and suppose that $\delta<|u_{i}|<\delta^{-1}$ for each $i\in\{1,\dots,k\}.$ Then for each $\epsilon>0,$ there is an integer $N_{\epsilon}>0$ such that

$$N(\cap_{i=1}^{k}(u_{i}A_{p_{i}}+v_{i}),2^{-N})\leq N^{\epsilon}$$

for all $N\geq N_{\epsilon}.$ The choice of $N_{\epsilon}$ does not depend on $u_{i},v_{i}.$

### 12.2. Beyond dimension zero: sparseness

In Section 4.2 we discussed various properties of Sparseness. In particular, we showed that being sparse is a strictly stronger property than having dimension $0.$ There are still questions to be asked. The first question concerns pointwise sparseness and the upper box dimension.

**Question 12.2.** Let $l\subset[0,1]$ be compact and (super) sparse near all $a\in l.$ Does such a $l$ necessarily have (Assouad) upper box dimension $0$?

The main obstruction is that although $l$ is sparse near all $a\in l$, $\#W(l,a)\cap[1,N]=O_{a}(N)$ is not uniform across $a\in l$. We can also ask the following question which is in some sense stronger than the above one.

**Question 12.3.** Let $l\subset[0,1]$ be compact and $l-l$ is not sparse near $0$. Is it necessarily true that $l$ is not sparse near some $a\in l?$

### 12.3. Target hitting estimates

The discussions in Section 5 can be generalized. However, in general cases we have not defined a good notion of discrepancy. Let $X$ be a compact metric space with finite upper box dimension. Denote $Iso(X)$ to be the space of isometric maps from $X$ to itself. We put the $C^{\infty}$-topology on $Iso(X).$ Let $G\subset Iso(X)$ be a compact subgroup with Haar measure $\mu_{G}.$ In this case one of the question to ask is the following conjecture.

**Conjecture 12.4.** Let $X,G,\mu_{G}$ be as above. There is a subset $G^{\prime}\subset G$ with full $\mu_{G}$ measure such that for each $g\in G^{\prime}$ and $A\subset X$ with $\overline{\dim_{\mathrm{B}}}A\in[0,\overline{\dim_{\mathrm{B}}}X)$ we have the following target hitting estimate for all $x\in X$ and $\epsilon>0$,

$$\#\{k\in\mathbb{N}:g^{k}(x)\in A\}\cap[1,N]=O_{x,\epsilon}(N^{s/\overline{\dim_{\mathrm{B}}}X+\epsilon}).$$

### 12.4. Some number theory problems

Notice that Theorem 6.1 still holds when we consider $4$ instead of $3$ terms progressions. More generally for any integer $n\geq 3$ we can consider $n$ terms arithmetic progressions in $A_{k}(\beta)$. It is interesting to ask whether Theorem 6.1 holds when we consider arbitrarily long arithmetic progressions. We therefore formulate the following conjecture.

**Conjecture 12.5.** For all $\beta>1$ such that $\log\beta/\log 2$ is irrational, the following set

$$W=\{k\in\mathbb{N}:A_{k}(\beta)\text{ does not have arbitrarily long arithmetic progressions}\}$$

has natural density $0.$

Notice that the above conjecture holds when $\beta$ is an integer such that $GCD(\beta,2)=1$, because in this case for all $k\geq 1$, $\beta^{-k}$ has an eventually periodic binary expansion and $W=\{0\}.$ We also note that given a set $A\subset[0,1]$ with Lebesgue measure $0$, then for Lebesgue almost all $\alpha\in(0,1)$, $\{R^{k}_{\alpha}(0)\}_{k\geq 1}\cap A=\emptyset.$ If $A$ has Hausdorff dimension $s<1$ then for all $\alpha\in(0,1)$ apart from a set of Hausdorff dimension at most $s$, $\{R^{k}_{\alpha}(0)\}_{k\geq 1}\cap A=\emptyset.$

Similarly, we can consider Theorem 6.2, the ideal result of this kind would be $\#W<\infty$ which is the statement of Conjecture 1.1, that is, all but only finitely many powers of $3$ contain $3$-term arithmetic progressions of digit $1$ in their binary expansions. This problem is perhaps as hard as the Erdős ternary conjecture which says that all but only finitely many powers of $2$ contain digit $1$ in their ternary expansions. We ask here a seemingly simpler problem which is natural to ask since we have shown the bound $O_{\epsilon}(N^{\epsilon})$ for each $\epsilon>0.$

**Conjecture 12.6.** Under the conditions in Theorem 6.2,

$$\#W\cap[1,N]=O(\log N).$$

### 12.5. Bernoulli factors, finer structures

The discussions in Section 9 apply to general dynamical systems. The idea is that a general dynamical system with positive entropy has a certain sense of randomness which is driven by a Bernoulli factor. Towards this direction, there is a recent result which confirms this idea more strongly.

**Theorem (Theorem A in [A18]).** Let $(X,T,\mu)$ be an ergodic invertible dynamical system. For each $\epsilon>0$ one can find a measurable isomorphism $f:(X,T,\mu)\to(B\times Y,T_{B}\times T_{Y},\mu_{B}\times\mu_{Y})$ ($f,f^{-1}$ are both factorization maps) such that $(B,T_{B},\mu_{B})$ is a (two sided) Bernoulli system and $(Y,T_{Y},\mu_{Y})$ has entropy at most $\epsilon.$

We cannot say more about the system $(Y,T_{Y},\mu_{Y})$ other that its entropy for general ergodic dynamical system $(X,T,\mu).$ In Section 10 we constructed a special dynamical system $(U,S,\mu_{a^{\prime},t^{\prime}})$, this system is not invertible therefore we cannot apply the above result directly but it does indicate some other approaches to the Furstenberg’s slicing problem.

### 12.6. Dimension results of Furstenberg’s slicing problem

Here in this subsection, by using ’statement’ we mean a mathematical sentence that has not been fully proven but we think it is perhaps not hard to find a proof. In Sections 8, 10 and 11 we discussed the sparseness of $A_{2}\cap A_{3}$ depending on the value of $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}.$ In Section 4.2 we showed that sparseness implies smallness of fractal dimensions. Combining these two parts we can obtain dimension results about $A_{2}\cap A_{3}$ as discussed in Section 1.2. However, we want to point out that it is probably possible to extend a method in [W16] to show the following statement. We call it a statement because we will not provide a detailed proof, instead, we will only provide a sketch of the main idea.

**Statement 12.7.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}<2$. Then let $l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be the intersection. Then

$$\dim_{\mathrm{A}}l_{u,v}\leq\min\{0,\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}-1\}.$$

*Sketch of the idea.* Here we adopt all definitions and notations in [W16, Section 4.2] and we write our argument in such a way that once we replace the CP-chain construction in [W16, Section 4.2] with ours then Statement 12.7 probably follows. We start with the $11^{\text{th}}$ line of [W16, Section 4.2]. Now instead of having $\overline{\dim_{\mathrm{B}}}E=\gamma>0$ we shall require that $\dim_{\mathrm{A}}E=\gamma>0.$ Now there are sequences of integers $m_{k},n_{k}$ and points $e_{k}\in E$ such that $n_{k}\to\infty$ and

$$\lim_{k\to\infty}\frac{\log N_{\alpha^{n_{k}+m_{k}}}(B(e_{k},\alpha^{m_{k}}))}{-n_{k}\log\alpha}=\gamma.$$

Now define the following measure on $B(e_{k},\alpha^{m_{k}}),$

$$\mu_{k}=\frac{1}{N_{\alpha^{n_{k}+m_{k}}}(B(e_{k},\alpha^{m_{k}}))}\sum_{u\in\Lambda^{n_{k}+m_{k}}:[u]\cap B(e_{k},\alpha^{m_{k}}\neq\emptyset)}\delta_{x_{u}},$$

where $x_{u}$ is some point on $[u]\cap B(e_{k},\alpha^{m_{k}}).$ Then we define

$$P_{k}=\frac{1}{N_{\alpha^{n_{k}+m_{k}}}(B(e_{k},\alpha^{m_{k}}))}\sum_{u\in\Lambda^{n_{k}+m_{k}}:[u]\cap B(e_{k},\alpha^{m_{k}}\neq\emptyset)}\delta_{\mu_{k},x_{u},t_{0}}$$

and (this is the modification part)

$$Q_{k}=\frac{1}{n_{k}}\sum_{i=m_{k}}^{n_{k}+m_{k}-1}\hat{M}^{i}P_{k}.$$

What remains to show is that $Q_{k},k\geq 1$ has a weak \*-limit $Q$ which is $\hat{M}$ invariant and $Q$-a.e $\mu$ does not support on boundaries and has positive entropy. We skip this part and leave the result as a unproven statement since it is not short and will create us a large detour from the main content of this paper. ∎

As a final remark in this subsection, we want to mention that it is likely that via Wu’s method, one can also prove the uniform estimate of box counting dimension (Corollary 1.2). We do not give further details. For preciseness, we pose the following statement.

**Statement 12.8.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively and $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s\in[1,2)$. For each pair of real numbers $u,v$ with $u\neq 0,$ let $l_{u,v}=A_{2}\cap(uA_{3}+v),u\neq 0$ be the intersection. Let $\gamma>0$ be fixed. For each $\epsilon>0$ there is an integer $N_{\epsilon}$ such that whenever $|u|\in(\gamma,\gamma^{-1}),$

$$N(l_{u,v},2^{-N})\leq 2^{(s-1+\epsilon)N}$$

for all $N\geq N_{\epsilon}.$

### 12.7. Intersections between sub-self-similar sets, slices of planar sub-self-similar sets

We note here that with the method introduced in this paper it is probably possible to study the sparseness of intersections between two sub-self-similar sets in $\mathbb{R}$ with strong separation conditions as well as line slices of planar sub-self-similar sets with dense rotations. For more backgrounds and details see [FHR14], [S16, Section 7.3] and [W16, Section 9].

### 12.8. Hausdorff measures

We have shown that if $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s<1/27$ then $\mathcal{H}^{g}(A_{2}\cap A_{3})=0$ for $g(x)=\exp(-(-\log x)^{27s}).$ We ask here whether the following conjecture is true.

**Conjecture 12.9.** Let $A_{2},A_{3}$ be closed $\times 2,\times 3$ invariant sets respectively with $\dim_{\mathrm{H}}A_{2}+\dim_{\mathrm{H}}A_{3}=s\in(0,1],$ then for $g(x)=\exp(-(-\log x)^{s})$ we have the following result,

$$\mathcal{H}^{g}(A_{2}\cap A_{3})=0.$$

If $A_{2}\cap A_{3}$ is countable then then its Hausdorff measure with respect to $g(x)=\exp(-(-\log x)^{\epsilon})$ is zero for all $\epsilon>0.$ Therefore we see that Conjecture 7.3 implies Conjecture 12.9 in a strong sense.

## 13. Acknowledgement

HY was financially supported by the University of St Andrews.

## References

- [A18] T. Austin, *Measure concentration and the weak Pinsker property*, Publications mathématiques de l’IHÉS, (2018), 1-119.
- [B15] Y. Bugeaud, *Effective irrationality measures for quotients of logarithms of rational numbers*, Hardy-Ramanujan Journal, 38, (2015), 45-48.
- [BHY18] S. Burrell, D. Howroyd and H. Yu, *Digit expansions of numbers*, under preparation, (2018).
- [DT97]  M. Drmota and R. Tichy, *Sequences, Discrepancies and Applications*, Lecture Notes in Mathematics, Springer-Verlag Berlin Heidelberg,(1997).
- [DW16]  T. Dupuy and D. Weirich, *Bits of $3^{n}$ in binary, Wieferich primes and a conjecture of Erdős*, Journal of Number theory, 158, (2016), 268-280.
- [EW11]  M. Einsiedler and T. Ward. *Ergodic theory: with a view towards number theory*, Graduate Texts in Mathematics, Springer-Verlag London, (2011).
- [EKL06] M. Einsiedler, A. Katok and E. Lindenstrauss, *Invariant measures and the set of exceptions to Littlewood conjecture*, Annals of Mathematics, 164(2),(2006),513-560.
- [F05] K. Falconer, *Fractal geometry: Mathematical foundations and applications, second edition*, John Wiley and Sons, Ltd, (2005).
- [FHR14] D-J. Feng, W. Huang and H. Rao, *Affine embeddings and intersections of Cantor sets*, Journal de Mathématiques Pures et Appliquées, 102(6),(2014),1062Ð1079.
- [F14] J. Fraser, *Assouad type dimensions and homogeneity of fractals*, Transactions of the American Mathematical Society, 366,(2014), 6687–6733.
- [F67]  H. Furstenberg, *Disjointness in Ergodic Theory, Minimal Sets, and a Problem in Diophantine Approximation*, Mathematical systems theory, 1(1),(1967), 1-49.
- [F70] H. Furstenberg, *Intersections of Cantor sets and transversality of semigroups*, Problems in Analysis, Princeton University Press,(1970), 41-59.
- [F08]  H. Furstenberg, *Ergodic fractal measures and dimension conservation*, Ergodic Theory Dynamical Systems, 28,(2008), 405–422.
- [GT08] B. Green and T. Tao, *The primes contain arbitrarily long arithmetic progressions*, Annals of Mathematics, 167(2),(2008), 481-547.
- [HS12] M. Hochman and P. Shmerkin, *Local entropy averages and projections of fractal measures*, Annals of Mathematics, 175,(2012), 1001-1059.
- [K06] A. Klenke, *Probability Theory: A Comprehesive Course*,Springer-Verlag London, (2006).
- [KRS12]  A. Käenmäki, T. Rajala, and V. Suomala, *Existence of doubling measures via generalised nested cubes*, Proceedings of the American Mathematical Society 140(9),(2012), 3275-281.
- [L09] J. Lagarias, *Ternary expansions of powers of $2$*, Journal of the London Mathematical Society, 79,(2009), 562-588.
- [L98] J. Luukkainen, *Assouad dimension:antifractal metrization, porous sets, and homogeneous measures*, Journal of the Korean Mathematical Society, 35,(1998), 23-76.
- [MT10]  J. Mackay and J. Tyson. *Conformal dimension. Theory and application*, University Lecture Series, 54, American Mathematical Society, Providence, RI, (2010).
- [M99]  P. Mattila, *Geometry of sets and measures in Euclidean spaces: Fractals and rectifiability*, Cambridge Studies in Advanced Mathematics, Cambridge University Press, (1999).
- [M89] G. Margulis, *Discrete subgroups and ergodic theory*, *Number theory, Trace formulas and discrete groups*(Oslo, 1987), Academic Press, Boston,(1989),377-398.
- [O21] A. Ostrowski, *Bemerkungen zur Theorie der diophantischen Approximationen*, Hamb. Abh.1(in German),(1921),77-98.
- [PY98]  M. Pollicott and M. Yuri, *Dynamical systems and ergodic theory*, London Mathematical Society Student Texts, Cambridge University Press, (1998).
- [R85] G. Rhin, *Approximants de Padé et mesures effectives dÕirrationalité*, Séminaire de Théorie des Nombres, Paris (1985Ð86), 155-164.
- [R55] K. Roth, *Rational approximations to algebraic numbers*, Mathematika 2(1),(1955), 1-20.
- [S16] P. Shmerkin, *On Furstenberg’s intersection conjecture, self-similar measures, and the $L^{q}$ norms of convolutions*, preprint, arxiv:1609.07802, (2016).
- [S12] D. Simmons, *Conditional measures and conditional expectation; Rohlin’s disintegration theorem*, Discrete and continuous dynamical systems, 32(7), (2012), 2565-2582.
- [SS05] E. Stein and R. Shakarchi, *Real analysis: Measure theory, integration and Hilbert spaces*,Princeton University Press, (2005).
- [Su14] R-F. Sun, URL: http://www.math.nus.edu.sg/~matsr/ProbI/Lecture5.pdf, (2014).
- [TV] T. Tao and Van H. Vu, *Additive combinatorics*, Cambridge University Press, (2006).
- [VK]  A. Vol’berg and S. Konyagin, *On measures with the doubling condition*, Izv.Akad.Nauk SSSR Ser. Mat., 51(3),(1987),666-675.
- [W16] M. Wu, *A proof of Furstenberg’s conjecture on the intersections of $\times p$ and $\times q$-invariant sets*, preprint,arxiv:1609.08053, (2016).
- [Y18] H. Yu, *Erdős semi-groups, arithmetic progressions and Szemerédi’s theorem* , preprint, to appear in Real Anal. Exchange, arxiv:1802.04137, (2018).
