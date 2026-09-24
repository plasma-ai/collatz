# Almost all orbits of the Collatz map attain almost bounded values

Terence Tao

## Abstract.

Define the *Collatz map* ${\operatorname{Col}}\colon\mathbb{N}+1\to\mathbb{N}+1$ on the positive integers $\mathbb{N}+1=\{1,2,3,\dots\}$ by setting ${\operatorname{Col}}(N)$ equal to $3N+1$ when $N$ is odd and $N/2$ when $N$ is even, and let ${\operatorname{Col}}_{\min}(N)\coloneqq\inf_{n\in\mathbb{N}}{\operatorname{Col}}^{n}(N)$ denote the minimal element of the Collatz orbit $N,{\operatorname{Col}}(N),{\operatorname{Col}}^{2}(N),\dots$. The infamous *Collatz conjecture* asserts that ${\operatorname{Col}}_{\min}(N)=1$ for all $N\in\mathbb{N}+1$. Previously, it was shown by Korec that for any $\theta>\frac{\log 3}{\log 4}\approx 0.7924$, one has ${\operatorname{Col}}_{\min}(N)\leq N^{\theta}$ for almost all $N\in\mathbb{N}+1$ (in the sense of natural density). In this paper we show that for *any* function $f\colon\mathbb{N}+1\to\mathbb{R}$ with $\lim_{N\to\infty}f(N)=+\infty$, one has ${\operatorname{Col}}_{\min}(N)\leq f(N)$ for almost all $N\in\mathbb{N}+1$ (in the sense of logarithmic density). Our proof proceeds by establishing a stabilisation property for a certain first passage random variable associated with the Collatz iteration (or more precisely, the closely related Syracuse iteration), which in turn follows from estimation of the characteristic function of a certain skew random walk on a $3$-adic cyclic group $\mathbb{Z}/3^{n}\mathbb{Z}$ at high frequencies. This estimation is achieved by studying how a certain two-dimensional renewal process interacts with a union of triangles associated to a given frequency.

*2010 Mathematics Subject Classification* 37P99

## 1. Introduction

### 1.1. Statement of main result

Let $\mathbb{N}\coloneqq\{0,1,2,\dots\}$ denote the natural numbers, so that $\mathbb{N}+1=\{1,2,3,\dots\}$ are the positive integers. The *Collatz map* ${\operatorname{Col}}\colon\mathbb{N}+1\to\mathbb{N}+1$ is defined by setting ${\operatorname{Col}}(N)\coloneqq 3N+1$ when $N$ is odd and ${\operatorname{Col}}(N)\coloneqq N/2$ when $N$ is even. For any $N\in\mathbb{N}+1$, let ${\operatorname{Col}}_{\min}(N)\coloneqq\min{\operatorname{Col}}^{\mathbb{N}}(N)=\inf_{n\in\mathbb{N}}{\operatorname{Col}}^{n}(N)$ denote the minimal element of the Collatz orbit ${\operatorname{Col}}^{\mathbb{N}}(N)\coloneqq\{N,{\operatorname{Col}}(N),{\operatorname{Col}}^{2}(N),\dots\}$. We have the infamous *Collatz conjecture* (also known as the $3x+1$ conjecture):

**Conjecture 1.1 (Collatz conjecture).** We have ${\operatorname{Col}}_{\min}(N)=1$ for all $N\in\mathbb{N}+1$.

We refer the reader to [14], [6] for extensive surveys and historical discussion of this conjecture.

While the full resolution of Conjecture 1.1 remains well beyond reach of current methods, some partial results are known. Numerical computation has verified ${\operatorname{Col}}_{\min}(N)=1$ for all $N\leq 5.78\times 10^{18}$ [17], for all $N\leq 10^{20}$ [18], and most recently for all $N\leq 2^{68}\approx 2.95\times 10^{20}$ [3], while Krasikov and Lagarias [13] showed that

$$\#\{N\in\mathbb{N}+1\cap[1,x]:{\operatorname{Col}}_{\min}(N)=1\}\gg x^{0.84}$$

for all sufficiently large $x$, where $\#E$ denotes the cardinality of a finite set $E$, and our conventions for asymptotic notation are set out in Section 2. In this paper we will focus on a different type of partial result, in which one establishes upper bounds on the minimal orbit value ${\operatorname{Col}}_{\min}(N)$ for “almost all” $N\in\mathbb{N}+1$. For technical reasons, the notion of “almost all” that we will use here is based on logarithmic density, which has better approximate multiplicative invariance properties than the more familiar notion of natural density (see [20] for a related phenomenon in a more number-theoretic context). Due to the highly probabilistic nature of the arguments in this paper, we will define logarithmic density using the language of probability theory.

**Definition 1.2 (Almost all).** Given a finite non-empty subset $R$ of $\mathbb{N}+1$, we define[^1] $\mathbf{Log}(R)$ to be a random variable taking values in $R$ with the logarithmically uniform distribution

$$\mathbb{P}(\mathbf{Log}(R)\in A)=\frac{\sum_{N\in A\cap R}\frac{1}{N}}{\sum_{N\in R}\frac{1}{N}}$$

for all $A\subset\mathbb{N}+1$. The *logarithmic density* of a set $A\subset\mathbb{N}+1$ is then defined to be $\lim_{x\to\infty}\mathbb{P}(\mathbf{Log}(\mathbb{N}+1\cap[1,x])\in A)$, provided that the limit exists. We say that a property $P(N)$ holds for *almost all* $N\in\mathbb{N}+1$ if $P(N)$ holds for $N$ in a subset of $\mathbb{N}+1$ of logarithmic density $1$, or equivalently if

$$\lim_{x\to\infty}\mathbb{P}(P(\mathbf{Log}(\mathbb{N}+1\cap[1,x])))=1.$$

In Terras [21] (and independently Everett [8]) it was shown that ${\operatorname{Col}}_{\min}(N)<N$ for almost all $N$. This was improved by Allouche [1] to ${\operatorname{Col}}_{\min}(N)<N^{\theta}$ for almost all $N$, and any fixed constant $\theta>\frac{3}{2}-\frac{\log 3}{\log 2}\approx 0.869$; the range of $\theta$ was later extended to $\theta>\frac{\log 3}{\log 4}\approx 0.7924$ by Korec [9]. (Indeed, in these results one can use natural density instead of logarithmic density to define “almost all”.) It is tempting to try to iterate these results to lower the value of $\theta$ further. However, one runs into the difficulty that the uniform (or logarithmic) measure does not enjoy any invariance properties with respect to the Collatz map: in particular, even if it is true that ${\operatorname{Col}}_{\min}(N)<x^{\theta}$ for almost all $N\in[1,x]$, and ${\operatorname{Col}}_{\min}(N^{\prime})\leq x^{\theta^{2}}$ for almost all $N^{\prime}\in[1,x^{\theta}]$, the two claims cannot be immediately concatenated to imply that ${\operatorname{Col}}_{\min}(N)\leq x^{\theta^{2}}$ for almost all $N\in[1,x]$, since the Collatz iteration may send almost all of $[1,x]$ into a very sparse subset of $[1,x^{\theta}]$, and in particular into the exceptional set of the latter claim ${\operatorname{Col}}_{\min}(N^{\prime})\leq x^{\theta^{2}}$.

Nevertheless, in this paper we show that it is possible to locate an alternate probability measure (or more precisely, a family of probability measures) on the natural numbers with enough invariance properties that an iterative argument does become fruitful. More precisely, the main result of this paper is the following improvement of these “almost all” results.

**Theorem 1.3 (Almost all Collatz orbits attain almost bounded values).** Let $f\colon\mathbb{N}+1\to\mathbb{R}$ be any function with $\lim_{N\to\infty}f(N)=+\infty$. Then one has ${\operatorname{Col}}_{\min}(N)<f(N)$ for almost all $N\in\mathbb{N}+1$ (in the sense of logarithmic density).

Thus for instance one has ${\operatorname{Col}}_{\min}(N)<\log\log\log\log N$ for almost all $N$.

**Remark 1.4.** One could ask whether it is possible to sharpen the conclusion of Theorem 1.3 further, to assert that there is an absolute constant $C_{0}$ such that ${\operatorname{Col}}_{\min}(N)\leq C_{0}$ for almost all $N\in\mathbb{N}+1$. However this question is likely to be almost as hard to settle as the full Collatz conjecture, and out of reach of the methods of this paper. Indeed, suppose for any given $C_{0}$ that there existed an orbit ${\operatorname{Col}}^{\mathbb{N}}(N_{0})=\{N_{0},{\operatorname{Col}}(N_{0}),{\operatorname{Col}}^{2}(N_{0}),\dots\}$ that never dropped below $C_{0}$ (this is the case if there are infinitely many periodic orbits, or if there is at least one unbounded orbit). Then probabilistic heuristics (such as (1.16) below) suggest that for a positive density set of $N\in\mathbb{N}+1$, the orbit ${\operatorname{Col}}^{\mathbb{N}}(N)=\{N,{\operatorname{Col}}(N),{\operatorname{Col}}^{2}(N),\dots\}$ should encounter one of the elements ${\operatorname{Col}}^{n}(N_{0})$ of the orbit of $N_{0}$ before going below $C_{0}$, and then the orbit of $N$ will never dip below $C_{0}$. However, Theorem 1.3 is easily seen[^2] to be equivalent to the assertion that for any $\delta>0$, there exists a constant $C_{\delta}$ such that ${\operatorname{Col}}_{\min}(N)\leq C_{\delta}$ for all $N$ in a subset of $\mathbb{N}+1$ of lower logarithmic density (in which the limit in the definition of logarithmic density is replaced by the limit inferior) at least $1-\delta$; in fact (see Theorem 3.1) our arguments give a constant of the form $C_{\delta}\ll\exp(\delta^{-O(1)})$, and it may be possible to refine the subset so that the logarithmic density (as opposed to merely the lower logarithmic density) exists and is at least $1-\delta$. In particular[^3], it is possible in principle that a sufficiently explicit version of the arguments here, when combined with numerical verification of the Collatz conjecture, can be used to show that the Collatz conjecture holds for a set of $N$ of positive logarithmic density. Also, it is plausible that some refinement of the arguments below will allow one to replace logarithmic density by natural density in the definition of “almost all”.

### 1.2. Syracuse formulation

We now discuss the methods of proof of Theorem 1.3. It is convenient to replace the Collatz map ${\operatorname{Col}}\colon\mathbb{N}+1\to\mathbb{N}+1$ with a slightly more tractable acceleration $N\mapsto{\operatorname{Col}}^{f(N)}(N)$ of that map. One common instance of such an acceleration in the literature is the map ${\operatorname{Col}}_{2}\colon\mathbb{N}+1\to\mathbb{N}+1$, defined by setting ${\operatorname{Col}}_{2}(N)\coloneqq{\operatorname{Col}}^{2}(N)=\frac{3N+1}{2}$ when $N$ is odd and ${\operatorname{Col}}_{2}(N)\coloneqq\frac{N}{2}$ when $N$ is even. Each iterate of the map ${\operatorname{Col}}_{2}$ performs exactly one division by $2$, and for this reason ${\operatorname{Col}}_{2}$ is a particularly convenient choice of map when performing “$2$-adic” analysis of the Collatz iteration. It is easy to see that ${\operatorname{Col}}_{\min}(N)=({\operatorname{Col}}_{2})_{\min}(N)$ for all $N\in\mathbb{N}+1$, so all the results in this paper concerning ${\operatorname{Col}}$ may be equivalently reformulated using ${\operatorname{Col}}_{2}$. The triple iterate ${\operatorname{Col}}^{3}$ was also recently proposed as an acceleration in [5]. However, the methods in this paper will rely instead on “$3$-adic” analysis, and it will be preferable to use an acceleration of the Collatz map (first appearing to the author’s knowledge in [7]) which performs exactly one multiplication by $3$ per iteration. More precisely, let $2\mathbb{N}+1=\{1,3,5,\dots\}$ denote the odd natural numbers, and define the *Syracuse map* ${\operatorname{Syr}}\colon 2\mathbb{N}+1\to 2\mathbb{N}+1$ (OEIS A075677) to be the largest odd number dividing $3N+1$; thus for instance

$${\operatorname{Syr}}(1)=1;\quad{\operatorname{Syr}}(3)=5;\quad{\operatorname{Syr}}(5)=1;\quad{\operatorname{Syr}}(7)=11.$$

Equivalently, one can write

$${\operatorname{Syr}}(N)={\operatorname{Col}}^{\nu_{2}(3N+1)+1}(N)={\operatorname{Aff}}_{\nu_{2}(3N+1)}(N) \tag{1.1}$$

where for each positive integer $a\in\mathbb{N}+1$, ${\operatorname{Aff}}_{a}\colon\mathbb{R}\to\mathbb{R}$ denotes the affine map

$${\operatorname{Aff}}_{a}(x)\coloneqq\frac{3x+1}{2^{a}}$$

and for each integer $M$ and each prime $p$, the *$p$-valuation* $\nu_{p}(M)$ of $M$ is defined as the largest natural number $a$ such that $p^{a}$ divides $M$ (with the convention $\nu_{p}(0)=+\infty$). (Note that $\nu_{2}(3N+1)$ is always a positive integer when $N$ is odd.) For any $N\in 2\mathbb{N}+1$, let ${\operatorname{Syr}}_{\min}(N)\coloneqq\min{\operatorname{Syr}}^{\mathbb{N}}(N)$ be the minimal element of the Syracuse orbit

$${\operatorname{Syr}}^{\mathbb{N}}(N)\coloneqq\{N,{\operatorname{Syr}}(N),{\operatorname{Syr}}^{2}(N),\dots\}.$$

This Syracuse orbit ${\operatorname{Syr}}^{\mathbb{N}}(N)$ is nothing more than the odd elements of the corresponding Collatz orbit ${\operatorname{Col}}^{\mathbb{N}}(N)$, and from this observation it is easy to verify the identity

$${\operatorname{Col}}_{\min}(N)={\operatorname{Syr}}_{\min}(N/2^{\nu_{2}(N)}) \tag{1.2}$$

for any $N\in\mathbb{N}+1$. Thus, the Collatz conjecture can be equivalently rephrased as

**Conjecture 1.5 (Collatz conjecture, Syracuse formulation).** We have ${\operatorname{Syr}}_{\min}(N)=1$ for all $N\in 2\mathbb{N}+1$.

We may similarly reformulate Theorem 1.3 in terms of the Syracuse map. We say that a property $P(N)$ holds for *almost all* $N\in 2\mathbb{N}+1$ if

$$\lim_{x\to\infty}\mathbb{P}(P(\mathbf{Log}(2\mathbb{N}+1\cap[1,x])))=1,$$

or equivalently if $P(N)$ holds for a set of odd natural numbers of logarithmic density $1/2$. Theorem 1.3 is then equivalent to

**Theorem 1.6 (Almost all Syracuse orbits attain almost bounded values).** Let $f\colon 2\mathbb{N}+1\to\mathbb{R}$ be a function with $\lim_{N\to\infty}f(N)=+\infty$. Then one has ${\operatorname{Syr}}_{\min}(N)<f(N)$ for almost all $N\in 2\mathbb{N}+1$.

Indeed, if Theorem 1.6 holds and $f\colon\mathbb{N}+1\to\mathbb{R}$ is such that $\lim_{N\to\infty}f(N)=+\infty$, then from (1.2) we see that for any $a\in\mathbb{N}$, the set of $N\in\mathbb{N}+1$ with $\nu_{2}(N)=a$ and ${\operatorname{Col}}_{\min}(N)={\operatorname{Syr}}_{\min}(N/2^{a})<f(N)$ has logarithmic density $2^{-a}$. Summing over any finite range $0\leq a\leq a_{0}$ we obtain a set of logarithmic density $1-2^{-a_{0}}$ on which the claim ${\operatorname{Col}}_{\min}(N)<f(N)$ holds, and on sending $a_{0}$ to infinity one obtains Theorem 1.3. The converse implication (which we will not need) is also straightforward and left to the reader.

The iterates ${\operatorname{Syr}}^{n}$ of the Syracuse map can be described explicitly as follows. For any finite tuple $\vec{a}=(a_{1},\dots,a_{n})\in(\mathbb{N}+1)^{n}$ of positive integers, we define the composition ${\operatorname{Aff}}_{\vec{a}}={\operatorname{Aff}}_{a_{1},\dots,a_{n}}\colon\mathbb{R}\to\mathbb{R}$ to be the affine map

$${\operatorname{Aff}}_{a_{1},\dots,a_{n}}(x)\coloneqq{\operatorname{Aff}}_{a_{n}}({\operatorname{Aff}}_{a_{n-1}}(\dots({\operatorname{Aff}}_{a_{1}}(x))\dots)).$$

A brief calculation shows that

$${\operatorname{Aff}}_{a_{1},\dots,a_{n}}(x)=3^{n}2^{-|\vec{a}|}x+F_{n}(\vec{a}) \tag{1.3}$$

where the *size* $|\vec{a}|$ of a tuple $\vec{a}$ is defined as

$$|\vec{a}|\coloneqq a_{1}+\dots+a_{n}, \tag{1.4}$$

and we define the *$n$-Syracuse offset map* $F_{n}\colon(\mathbb{N}+1)^{n}\to\mathbb{Z}[\frac{1}{2}]$ to be the function

$$\begin{split}F_{n}(\vec{a})&\coloneqq\sum_{m=1}^{n}3^{n-m}2^{-a_{[m,n]}}\\
&=3^{n-1}2^{-a_{[1,n]}}+3^{n-2}2^{-a_{[2,n]}}+\dots+3^{1}2^{-a_{[n-1,n]}}+2^{-a_{n}},\end{split} \tag{1.5}$$

where we adopt the summation notation

$$a_{[j,k]}\coloneqq\sum_{i=j}^{k}a_{i} \tag{1.6}$$

for any $1\leq j\leq k\leq n$, thus for instance $|\vec{a}|=a_{[1,n]}$. The $n$-Syracuse offset map $F_{n}$ takes values in the ring $\mathbb{Z}[\frac{1}{2}]\coloneqq\{\frac{M}{2^{a}}:M\in\mathbb{Z},a\in\mathbb{N}\}$ formed by adjoining $\frac{1}{2}$ to the integers.

By iterating (1.1) and then using (1.3), we conclude that

$${\operatorname{Syr}}^{n}(N)={\operatorname{Aff}}_{\vec{a}^{(n)}(N)}(N)=3^{n}2^{-|\vec{a}^{(n)}(N)|}N+F_{n}(\vec{a}^{(n)}(N)) \tag{1.7}$$

for any $N\in 2\mathbb{N}+1$ and $n\in\mathbb{N}$, where we define *$n$-Syracuse valuation* $\vec{a}^{(n)}(N)\in(\mathbb{N}+1)^{n}$ of $N$ to be the tuple

$$\vec{a}^{(n)}(N)\coloneqq\left(\nu_{2}(3N+1),\nu_{2}(3{\operatorname{Syr}}(N)+1),\dots,\nu_{2}(3{\operatorname{Syr}}^{n-1}(N)+1)\right). \tag{1.8}$$

This tuple is referred to as the *$n$-path* of $N$ in [12].

The identity (1.7) asserts that ${\operatorname{Syr}}^{n}(N)$ is the image of $N$ under a certain affine map ${\operatorname{Aff}}_{\vec{a}^{(n)}(N)}$ that is determined by the $n$-Syracuse valuation $\vec{a}^{(n)}(N)$ of $N$. This suggests that in order to understand the behaviour of the iterates ${\operatorname{Syr}}^{n}(N)$ of a typical large number $N$, one needs to understand the behaviour of $n$-Syracuse valuation $\vec{a}^{(n)}(N)$, as well as the $n$-Syracuse offset map $F_{n}$. For the former, we can gain heuristic insight by observing that for a positive integer $a$, the set of odd natural numbers $N\in 2\mathbb{N}+1$ with $\nu_{2}(3N+1)=a$ has (logarithmic) relative density $2^{-a}$. To model this probabilistically, we introduce the following probability distribution:

**Definition 1.7 (Geometric random variable).** If $\mu>1$, we use $\mathbf{Geom}(\mu)$ to denote a geometric random variable of mean $\mu$, that is to say $\mathbf{Geom}(\mu)$ takes values in $\mathbb{N}+1$ with

$$\mathbb{P}(\mathbf{Geom}(\mu)=a)=\frac{1}{\mu}\left(\frac{\mu-1}{\mu}\right)^{a-1}$$

for all $a\in\mathbb{N}+1$. We use $\mathbf{Geom}(\mu)^{n}$ to denote a tuple of $n$ independent, identically distributed (or *iid* for short) copies of $\mathbf{Geom}(\mu)$, and use $\mathbf{X}\equiv\mathbf{Y}$ to denote the assertion that two random variables $\mathbf{X},\mathbf{Y}$ have the same distribution. Thus for instance

$$\mathbb{P}(\mathbf{a}=a)=2^{-a}$$

whenever $\mathbf{a}\equiv\mathbf{Geom}(2)$ and $a\in\mathbb{N}+1$, and more generally

$$\mathbb{P}(\vec{\mathbf{a}}=\vec{a})=2^{-|\vec{a}|}$$

whenever $\vec{\mathbf{a}}\equiv\mathbf{Geom}(2)^{n}$ and $\vec{a}\in(\mathbb{N}+1)^{n}$ for some $n\in\mathbb{N}$.

In this paper, the only geometric random variables we will actually use are $\mathbf{Geom}(2)$ and $\mathbf{Geom}(4)$.

We will then be guided by the following heuristic:

**Heuristic 1.8 (Valuation heuristic).** If $N$ is a “typical” large odd natural number, and $n$ is much smaller than $\log N$, then the $n$-Syracuse valuation $\vec{a}^{(n)}(N)$ behaves like $\mathbf{Geom}(2)^{n}$.

We can make this heuristic precise as follows. Given two random variables $\mathbf{X},\mathbf{Y}$ taking values in the same discrete space $R$, we define the *total variation* $d_{\operatorname{TV}}(\mathbf{X},\mathbf{Y})$ between the two variables to be the total variation of the difference in the probability measures, thus

$$d_{\operatorname{TV}}(\mathbf{X},\mathbf{Y})\coloneqq\sum_{r\in R}|\mathbb{P}(\mathbf{X}=r)-\mathbb{P}(\mathbf{Y}=r)|. \tag{1.9}$$

Note that

$$\sup_{E\subset R}|\mathbb{P}(\mathbf{X}\in E)-\mathbb{P}(\mathbf{Y}\in E)|\leq d_{\operatorname{TV}}(\mathbf{X},\mathbf{Y})\leq 2\sup_{E\subset R}|\mathbb{P}(\mathbf{X}\in E)-\mathbb{P}(\mathbf{Y}\in E)|. \tag{1.10}$$

For any finite non-empty set $R$, let $\mathbf{Unif}(R)$ denote a uniformly distributed random variable on $R$. Then we have the following result, proven in Section 4:

**Proposition 1.9 (Distribution of $n$-Syracuse valuation).** Let $n\in\mathbb{N}$, and let $\mathbf{N}$ be a random variable taking values in $2\mathbb{N}+1$. Suppose there exist an absolute constant $c_{0}>0$ and some natural number $n^{\prime}\geq(2+c_{0})n$ such that $\mathbf{N}\bmod 2^{n^{\prime}}$ is approximately uniformly distributed in the odd residue classes $(2\mathbb{Z}+1)/2^{n^{\prime}}\mathbb{Z}$ of $\mathbb{Z}/2^{\ell}\mathbb{Z}$, in the sense that

$$d_{\operatorname{TV}}(\mathbf{N}\bmod 2^{n^{\prime}},\mathbf{Unif}((2\mathbb{Z}+1)/2^{n^{\prime}}\mathbb{Z}))\ll 2^{-n^{\prime}}. \tag{1.11}$$

Then

$$d_{\operatorname{TV}}(\vec{a}^{(n)}(\mathbf{N}),\mathbf{Geom}(2)^{n})\ll 2^{-c_{1}n} \tag{1.12}$$

for some absolute constant $c_{1}>0$ (depending on $c_{0}$). The implied constants in the asymptotic notation are also permitted to depend on $c_{0}$.

Informally, this proposition asserts that Heuristic 1.8 is justified whenever $N$ is expected to be uniformly distributed modulo $2^{n^{\prime}}$ for some $n^{\prime}$ slightly larger than $2n$. The hypothesis (1.11) is somewhat stronger than what is actually needed for the conclusion (1.12) to hold, but this formulation of the implication will suffice for our applications. We will apply this proposition in Section 5, not to the original logarithmic distribution $\mathbf{Log}(2\mathbb{N}+1\cap[1,x])$ (which has too heavy a tail near $1$ for the hypothesis (1.11) to apply), but to the variant $\mathbf{Log}(2\mathbb{N}+1\cap[y,y^{\alpha}])$ for some large $y$ and some $\alpha>1$ close to $1$.

**Remark 1.10.** Another standard way in the literature to justify Heuristic 1.8 is to consider the Syracuse dynamics on the $2$-adic integers $\mathbb{Z}_{2}\coloneqq\varprojlim_{m}\mathbb{Z}/2^{m}\mathbb{Z}$, or more precisely on the odd $2$-adics $2\mathbb{Z}_{2}+1$. As the $2$-valuation $\nu_{2}$ remains well defined on (almost all of) $\mathbb{Z}_{2}$, one can extend the Syracuse map ${\operatorname{Syr}}$ to a map on $2\mathbb{Z}_{2}+1$. As is well known (see e.g., [14]), the Haar probability measure on $2\mathbb{Z}_{2}+1$ is preserved by this map, and if $\mathbf{Haar}(2\mathbb{Z}_{2}+1)$ is a random element of $2\mathbb{Z}_{2}+1$ drawn using this measure, then it is not difficult (basically using the $2$-adic analogue of Lemma 2.1 below) to show that the random variables $\nu_{2}(3{\operatorname{Syr}}^{j}(\mathbf{Haar}(2\mathbb{Z}_{2}+1))+1)$ for $j\in\mathbb{N}$ are iid copies of $\mathbf{Geom}(2)$. However, we will not use this $2$-adic formalism in this paper.

In practice, the offset $F_{n}(\vec{a})$ is fairly small (in an Archimedean sense) when $n$ is not too large; indeed, from (1.5) we have

$$0\leq F_{n}(\vec{a})\leq 3^{n}2^{-a_{n}}\leq 3^{n} \tag{1.13}$$

for any $n\in\mathbb{N}$ and $\vec{a}\in(\mathbb{N}+1)^{n}$. For large $N$, we then conclude from (1.7) that we have the heuristic approximation

$${\operatorname{Syr}}^{n}(N)\approx 3^{n}2^{-|\vec{a}^{(n)}(N)|}N$$

and hence by Heuristic 1.8 we expect ${\operatorname{Syr}}^{n}(N)$ to behave statistically like

$${\operatorname{Syr}}^{n}(N)\approx 3^{n}2^{-|\mathbf{Geom}(2)^{n}|}N=N\exp(n\log 3-|\mathbf{Geom}(2)^{n}|\log 2) \tag{1.14}$$

if $n$ is much smaller than $\log N$. One can view the sequence $n\mapsto n\log 3-|\mathbf{Geom}(2)^{n}|\log 2$ as a simple random walk on $\mathbb{R}$ with negative drift $\log 3-2\log 2=\log\frac{3}{4}$. From the law of large numbers we expect to have

$$|\mathbf{Geom}(2)^{n}|\approx 2n \tag{1.15}$$

most of the time, thus we are led to the heuristic prediction

$${\operatorname{Syr}}^{n}(N)\approx(3/4)^{n}N \tag{1.16}$$

for typical $N$; indeed, from the central limit theorem or the Chernoff bound we in fact expect the refinement

$${\operatorname{Syr}}^{n}(N)=\exp(O(n^{1/2}))(3/4)^{n}N \tag{1.17}$$

for “typical” $N$. In particular, we expect the Syracuse orbit $N,{\operatorname{Syr}}(N),{\operatorname{Syr}}^{2}(N),\dots$ to decay geometrically in time for typical $N$, which underlies the usual heuristic argument supporting the truth of Conjecture 1.1; see [16], [10] for further discussion. We remark that the multiplicative inaccuracy of $\exp(O(n^{1/2}))$ in (1.17) is the main reason why we work with logarithmic density instead of natural density in this paper (see also [11], [15] for a closely related “Benford’s law” phenomenon).

### 1.3. Reduction to a stablisation property for first passage locations

Roughly speaking, Proposition 1.9 lets one obtain good control on the Syracuse iterates ${\operatorname{Syr}}^{n}(N)$ for almost all $N$ and for times $n$ up to $c\log N$ for a small absolute constant $c$. This already can be used in conjunction with a rigorous version of (1.16) or (1.17) to recover the previously mentioned result ${\operatorname{Syr}}_{\min}(N)\leq N^{1-c}$ for almost all $N$ and some absolute constant $c>0$; see Section 5 for details. In the language of evolutionary partial differential equations, these type of results can be viewed as analogous to “almost sure local wellposedness” results, in which one has good short-time control on the evolution for almost all choices of initial condition $N$.

In this analogy, Theorem 1.6 then corresponds to an “almost sure almost global wellposedness” result, where one needs to control the solution for times so large that the evolution gets arbitrary close to the bounded state $N=O(1)$. To bootstrap from almost sure local wellposedness to almost sure almost global wellposedness, we were inspired by the work of Bourgain [4], who demonstrated an almost sure global wellposedness result for a certain nonlinear Schrödinger equation by combining local wellposedness theory with a construction of an invariant probability measure for the dynamics. Roughly speaking, the point was that the invariance of the measure would almost surely keep the solution in a “bounded” region of the state space for arbitrarily long times, allowing one to iterate the local wellposedness theory indefinitely.

In our context, we do not expect to have any useful invariant probability measures for the dynamics due to the geometric decay (1.16) (and indeed Conjecture 1.5 would imply that the only invariant probability measure is the Dirac measure on $\{1\}$). Instead, we can construct a *family* of probability measures $\nu_{x}$ which are *approximately* transported to each other by certain iterations of the Syracuse map (by a variable amount of time). More precisely, given a threshold $x\geq 1$ and an odd natural number $N\in 2\mathbb{N}+1$, define the *first passage time*

$$T_{x}(N)\coloneqq\inf\{n\in\mathbb{N}:{\operatorname{Syr}}^{n}(N)\leq x\},$$

with the convention that $T_{x}(N)\coloneqq+\infty$ if ${\operatorname{Syr}}^{n}(N)>x$ for all $n$. (Of course, if Conjecture 1.5 were true, this latter possibility could not occur, but we will not be assuming this conjecture in our arguments.) We then define the *first passage location*

$${\operatorname{Pass}}_{x}(N)\coloneqq{\operatorname{Syr}}^{T_{x}(N)}(N)$$

with the (somewhat arbitrary and artificial) convention that ${\operatorname{Syr}}^{\infty}(N)\coloneqq 1$; thus ${\operatorname{Pass}}_{x}(N)$ is the first location of the Syracuse orbit ${\operatorname{Syr}}^{\mathbb{N}}(N)$ that falls inside $[1,x]$, or $1$ if no such location exists; if we ignore the latter possibility, then ${\operatorname{Pass}}_{x}$ can be viewed as a further acceleration of the Collatz and Syracuse maps. We will also need a constant $\alpha>1$ sufficiently close to one. The precise choice of this parameter is not critical, but for sake of concreteness we will set

$$\alpha\coloneqq 1.001. \tag{1.18}$$

The key proposition is then

**Proposition 1.11 (Stabilisation of first passage).** For any $y$ with $2\mathbb{N}+1\cap[y,y^{\alpha}]$ is non-empty (and in particular, for any sufficiently large $y$), let $\mathbf{N}_{y}$ be a random variable with distribution $\mathbf{N}_{y}\equiv\mathbf{Log}(2\mathbb{N}+1\cap[y,y^{\alpha}])$. Then for sufficiently large $x$, we have the estimates

$$\mathbb{P}(T_{x}(\mathbf{N}_{y})=+\infty)\ll x^{-c} \tag{1.19}$$

for $y=x^{\alpha},x^{\alpha^{2}}$, and also

$$d_{\operatorname{TV}}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha}}),{\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}}))\ll\log^{-c}x \tag{1.20}$$

for some absolute constant $c>0$. (The implied constants here are also absolute.)

Informally, this theorem asserts that the Syracuse orbits of $\mathbf{N}_{x^{\alpha}}$ and $\mathbf{N}_{x^{\alpha^{2}}}$ are almost indistinguishable from each other once they pass $x$, as long as one synchronises the orbits so that they simultaneously pass $x$ for the first time. In Section 3 we shall see how Theorem 1.6 (and hence Theorem 1.3) follows from Proposition 1.11; basically the point is that (1.19), (1.20) imply that the first passage map ${\operatorname{Pass}}_{x}$ approximately maps the distribution $\nu_{x^{\alpha}}$ of ${\operatorname{Pass}}_{x^{\alpha}}(\mathbf{N}_{x^{\alpha^{2}}})$ to the distribution $\nu_{x}$ of ${\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha}})$, and one can then iterate this to map almost all of the probabilistic mass of $\mathbf{N}_{y}$ for large $y$ to be arbitrarily close to the bounded state $N=O(1)$. The implication is very general and does not use any particular properties of the Syracuse map beyond (1.19), (1.20).

The estimate (1.19) is easy to establish; it is (1.20) that is the most important and difficult conclusion of Proposition 1.11. We remark that the bound of $O(\log^{-c}x)$ in (1.20) is stronger than is needed for this argument; any bound of the form $O((\log\log x)^{-1-c})$ would have sufficed. Conversely, it may be possible to improve the bound in (1.20) further, perhaps all the way to $x^{-c}$.

### 1.4. Fine-scale mixing of Syracuse random variables

It remains to establish Proposition 1.11. Since the constant $\alpha$ in (1.18) is close to $1$, this proposition falls under the regime of a (refined) “local wellposedness” result, since from the heuristic (1.16) (or (1.17)) we expect the first passage time $T_{x}(\mathbf{N}_{y})$ to be comparable to a small multiple of $\log\mathbf{N}_{y}$. Inspecting the iteration formula (1.7), the behaviour of the $n$-Syracuse valuation $\vec{a}^{(n)}(\mathbf{N}_{y})$ for such times $n$ is then well understood thanks to Proposition 1.9; the main remaining difficulty is to understand the behaviour of the $n$-Syracuse offset map $F_{n}\colon(\mathbb{N}+1)^{n}\to\mathbb{Z}[\frac{1}{2}]$, and more specifically to analyse the distribution of the random variable $F_{n}(\mathbf{Geom}(2)^{n})\bmod 3^{k}$ for various $n,k$, where by abuse of notation we use $x\mapsto x\bmod 3^{k}$ to denote the unique ring homomorphism from $\mathbb{Z}[\frac{1}{2}]$ to $\mathbb{Z}/3^{k}\mathbb{Z}$ (which in particular maps $\frac{1}{2}$ to the inverse $\frac{3^{k}+1}{2}\bmod 3^{k}$ of $2\bmod 3^{k}$). Indeed, from (1.7) one has

$${\operatorname{Syr}}^{n}(N)=F_{n}(\vec{a}^{(n)}(N))\bmod 3^{k} \tag{1.21}$$

whenever $0\leq k\leq n$ and $N\in 2\mathbb{N}+1$. Thus, if $n,\mathbf{N},n^{\prime},c_{0}$ obey the hypotheses of Proposition 1.9, one has

$$d_{\operatorname{TV}}({\operatorname{Syr}}^{n}(\mathbf{N})\bmod 3^{k},F_{n}(\mathbf{Geom}(2)^{n})\bmod 3^{k})\ll 2^{-c_{1}n}$$

for all $0\leq k\leq n$. If we now define the *Syracuse random variables* $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ for $n\in\mathbb{N}$ to be random variables on the cyclic group $\mathbb{Z}/3^{n}\mathbb{Z}$ with the distribution

$$\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})\equiv F_{n}(\mathbf{Geom}(2)^{n})\bmod 3^{n} \tag{1.22}$$

then from (1.5) we see that

$$\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})\bmod 3^{k}\equiv\mathbf{Syrac}(\mathbb{Z}/3^{k}\mathbb{Z}) \tag{1.23}$$

whenever $k\leq n$, and thus

$$d_{\operatorname{TV}}({\operatorname{Syr}}^{n}(\mathbf{N})\bmod 3^{k},\mathbf{Syrac}(\mathbb{Z}/3^{k}\mathbb{Z}))\ll 2^{-c_{1}n}.$$

We thus see that the $3$-adic distribution of the Syracuse orbit ${\operatorname{Syr}}^{\mathbb{N}}(\mathbf{N})$ is controlled (initially, at least) by the random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$. The distribution of these random variables can be computed explicitly for any given $n$ via the following recursive formula:

**Lemma 1.12 (Recursive formula for Syracuse random variables).** For any $n\in\mathbb{N}$ and $x\in\mathbb{Z}/3^{n+1}\mathbb{Z}$, one has

$$\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n+1}\mathbb{Z})=x)=\frac{\sum_{1\leq a\leq 2\times 3^{n}:2^{a}x=1\bmod 3}2^{-a}\mathbb{P}\left(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=\frac{2^{a}x-1}{3}\right)}{1-2^{-2\times 3^{n}}},$$

where $\frac{2^{a}x-1}{3}$ is viewed as an element of $\mathbb{Z}/3^{n}\mathbb{Z}$.

*Proof.* Let $(\mathbf{a}_{1},\dots,\mathbf{a}_{n+1})\equiv\mathbf{Geom}(2)^{n+1}$ be $n+1$ iid copies of $\mathbf{Geom}(2)$. From (1.5) (after relabeling the variables $(\mathbf{a}_{1},\dots,\mathbf{a}_{n+1})$ in reverse order $(\mathbf{a}_{n+1},\dots,\mathbf{a}_{1})$) we have

$$F_{n+1}(\mathbf{a}_{n+1},\dots,\mathbf{a}_{1})=\frac{3F_{n}(\mathbf{a}_{n+1},\dots,\mathbf{a}_{2})+1}{2^{\mathbf{a}_{1}}} \tag{1.24}$$

and thus we have

$$\mathbf{Syrac}(\mathbb{Z}/3^{n+1}\mathbb{Z})\equiv\frac{3\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})+1}{2^{\mathbf{Geom}(2)}},$$

where $3\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ is viewed as an element of $\mathbb{Z}/3^{n+1}\mathbb{Z}$, and the random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z}),\mathbf{Geom}(2)$ on the right hand side are understood to be independent. We therefore have

$$\begin{aligned}\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n+1}\mathbb{Z})=x)&=\sum_{a\in\mathbb{N}+1}2^{-a}\mathbb{P}\left(\frac{3\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})+1}{2^{a}}=x\right)\\ &=\sum_{a\in\mathbb{N}+1:2^{a}x=1\bmod 3}2^{-a}\mathbb{P}\left(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=\frac{2^{a}x-1}{3}\right).\end{aligned}$$

By Euler’s theorem, the quantity $\frac{2^{a}x-1}{3}\in\mathbb{Z}/3^{n}\mathbb{Z}$ is periodic in $a$ with period $2\times 3^{n}$. Splitting $a$ into residue classes modulo $2\times 3^{n}$ and using the geometric series formula, we obtain the claim. ∎

Thus for instance, we trivially have $\mathbf{Syrac}(\mathbb{Z}/3^{0}\mathbb{Z})$ takes the value $0\bmod 1$ with probability $1$; then by the above lemma, $\mathbf{Syrac}(\mathbb{Z}/3\mathbb{Z})$ takes the values $0,1,2\bmod 3$ with probabilities $0,1/3,2/3$ respectively; another application of the above lemma then reveals that $\mathbf{Syrac}(\mathbb{Z}/3^{2}\mathbb{Z})$ takes the values $0,1,\dots,8\bmod 9$ with probabilities

$$0,\frac{8}{63},\frac{16}{63},0,\frac{11}{63},\frac{4}{63},0,\frac{2}{63},\frac{22}{63}$$

respectively; and so forth. More generally, one can numerically compute the distribution of $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ exactly for small values of $n$, although the time and space required to do so increases exponentially with $n$.

**Remark 1.13.** One could view the Syracuse random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ as projections

$$\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})\equiv\mathbf{Syrac}(\mathbb{Z}_{3})\bmod 3^{n} \tag{1.25}$$

of a single random variable $\mathbf{Syrac}(\mathbb{Z}_{3})$ taking values in the $3$-adics $\mathbb{Z}_{3}\coloneqq\varprojlim_{n}\mathbb{Z}/3^{n}\mathbb{Z}$ (equipped with the usual metric $d(x,y)\coloneqq 3^{-\nu_{3}(x-y)}$), which can for instance be defined as

$$\begin{aligned}\mathbf{Syrac}(\mathbb{Z}_{3})&\equiv\sum_{j=0}^{\infty}3^{j}2^{-\mathbf{a}_{[1,j+1]}}\\ &=2^{-\mathbf{a}_{1}}+3^{1}2^{-\mathbf{a}_{[1,2]}}+3^{2}2^{-\mathbf{a}_{[1,3]}}+\dots\end{aligned}$$

where $\mathbf{a}_{1},\mathbf{a}_{2},\dots$ are iid copies of $\mathbf{Geom}(2)$; note that this series converges in $\mathbb{Z}_{3}$, and the equivalence of distribution (1.25)follows from (1.22), (1.5) after reversing[^4] the order of the tuple $(\mathbf{a}_{1},\dots,\mathbf{a}_{n})$ (cf. (1.24)). One can view the distribution of $\mathbf{Syrac}(\mathbb{Z}_{3})$ as the unique stationary measure for the discrete Markov process[^5] on $\mathbb{Z}_{3}$ that maps each $x\in\mathbb{Z}_{3}$ to $\frac{3x+1}{2^{a}}$ for each $a\in\mathbb{N}+1$ with transition probability $2^{-a}$ (this fact is implicit in the proof of Lemma 1.12). However, we will not explicitly adopt the $3$-adic perspective in this paper, preferring to work instead with the finite projections $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ of $\mathbf{Syrac}(\mathbb{Z}_{3})$.

While the Syracuse random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ fail to be uniformly distributed on $\mathbb{Z}/3^{n}\mathbb{Z}$, we can show that they do approach uniform distribution $n\to\infty$ at fine scales (as measured in a $3$-adic sense), and this turns out to be the key ingredient needed to establish Proposition 1.11. More precisely, we will show

**Proposition 1.14 (Fine scale mixing of $n$-Syracuse offsets).** For all $1\leq m\leq n$ one has

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=Y\bmod 3^{n})\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\ll_{A}m^{-A} \tag{1.26}$$

for any fixed $A>0$, where the oscillation ${\operatorname{Osc}}_{m,n}(c_{Y})_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}$ of a tuple of real numbers $c_{Y}\in\mathbb{R}$ indexed by $\mathbb{Z}/3^{n}\mathbb{Z}$ at $3$-adic scale $3^{-m}$ is defined by

$${\operatorname{Osc}}_{m,n}(c_{Y})_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\coloneqq\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\left|c_{Y}-3^{m-n}\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}:Y^{\prime}=Y\bmod 3^{m}}c_{Y^{\prime}}\right|. \tag{1.27}$$

Informally, the above proposition asserts that the Syracuse random variable $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ is approximately uniformly distributed in “fine-scale” or “high-frequency” cosets $Y+3^{m}\mathbb{Z}/3^{n}\mathbb{Z}$, after conditioning to the event $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=Y\bmod 3^{m}$. Indeed, one could write the left-hand side of (1.26) if desired as

$$d_{{\operatorname{TV}}}(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z}),\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})+\mathbf{Unif}(3^{m}\mathbb{Z}/3^{n}\mathbb{Z}))$$

where the random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z}),\mathbf{Unif}(3^{m}\mathbb{Z}/3^{n}\mathbb{Z})$ are understood to be independent. In Section 5, we show how Proposition 1.11 (and hence Theorem 1.3) follows from Proposition 1.14 and Proposition 1.9.

**Remark 1.15.** One can heuristically justify this mixing property as follows. The geometric random variable $\mathbf{Geom}(2)$ can be computed to have a Shannon entropy of $\log 4$; thus, by asymptotic equipartition, the random variable $\mathbf{Geom}(2)^{n}$ is expected to behave like a uniform distribution on $4^{n+o(n)}$ separate tuples in $(\mathbb{N}+1)^{n}$. On the other hand, the range $\mathbb{Z}/3^{n}\mathbb{Z}$ of the map $\vec{a}\mapsto F_{n}(\vec{a})\bmod 3^{n}$ only has cardinality $3^{n}$. While this map does have substantial irregularities at coarse $3$-adic scales (for instance, it always avoids the multiples of $3$), it is not expected to exhibit any such irregularity at fine scales, and so if one models this map by a random map from $4^{n+o(n)}$ elements to $\mathbb{Z}/3^{n}\mathbb{Z}$ one is led to the estimate (1.26) (in fact this argument predicts a stronger bound of $\exp(-cm)$ for some $c>0$, which we do not attempt to establish here).

**Remark 1.16.** In order to upgrade logarithmic density to natural density in our results, it seems necessary to strengthen Proposition 1.14 by establishing a suitable fine scale mixing property of the entire random affine map ${\operatorname{Aff}}_{\mathbf{Geom}(2)^{n}}$, as opposed to just the offset $F_{n}(\mathbf{Geom}(2)^{n})$. This looks plausibly attainable from the methods in this paper, but we do not pursue this question here.

To prove Proposition 1.14, we use a partial convolution structure present in the $n$-Syracuse offset map, together with Plancherel’s theorem, to reduce matters to establishing a superpolynomial decay bound for the characteristic function (or Fourier coefficients) of a Syracuse random variable $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$. More precisely, in Section 6 we derive Proposition 1.14 from

**Proposition 1.17 (Decay of characteristic function).** Let $n\geq 1$, and let $\xi\in\mathbb{Z}/3^{n}\mathbb{Z}$ be not divisible by $3$. Then

$$\mathbb{E}e^{-2\pi i\xi\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})/3^{n}}\ll_{A}n^{-A} \tag{1.28}$$

for any fixed $A>0$.

A key point here is that the implied constant in (1.28) is uniform in the parameters $n\geq 1$ and $\xi\in\mathbb{Z}/3^{n}\mathbb{Z}$ (assuming of course that $\xi$ is not divisible by $3$), though as indicated we permit this constant to depend on $A$.

**Remark 1.18.** In the converse direction, it is not difficult to use the triangle inequality to establish the inequality

$$|\mathbb{E}e^{-2\pi i\xi\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})/3^{n}}|\leq{\operatorname{Osc}}_{n-1,n}\left(\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=Y\bmod 3^{n})\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}$$

whenever $\xi$ is not a multiple of $3$ (so in particular the function $x\mapsto e^{-2\pi i\xi x/3^{n}}$ has mean zero on cosets of $3^{n-1}\mathbb{Z}/3^{n}\mathbb{Z}$). Thus Proposition 1.17 and Proposition 1.14 are in fact equivalent. One could also equivalently phrase Proposition 1.17 in terms of the decay properties of the characteristic function of $\mathbf{Syrac}(\mathbb{Z}_{3})$ (which would be defined on the Pontryagin dual $\hat{\mathbb{Z}}_{3}=\mathbb{Q}_{3}/\mathbb{Z}_{3}$ of $\mathbb{Z}_{3}$), but we will not do so here.

The remaining task is to establish Proposition 1.17. This turns out to be the most difficult step in the argument, and is carried out in Section 7. From (1.5), (1.22) and reversing the order of the random variables $\mathbf{a}_{1},\dots,\mathbf{a}_{n}$ (cf. (1.24)), we can describe the distribution of the Syracuse random variable by the formula

$$\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})\equiv 2^{-\mathbf{a}_{1}}+3^{1}2^{-\mathbf{a}_{[1,2]}}+\dots+3^{n-1}2^{-\mathbf{a}_{[1,n]}}\bmod 3^{n}, \tag{1.29}$$

with $(\mathbf{a}_{1},\dots,\mathbf{a}_{n})\equiv\mathbf{Geom}(2)^{n}$; this also follows from (1.25). If this random variable $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ was the sum of independent random variables, then the characteristic function of $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ would factor as something like a Riesz product of cosines, and its estimation would be straightforward. Unfortunately, the expression (1.29) does not obviously resolve into such a sum of independent random variables; however, by grouping adjacent terms $3^{2j-2}2^{-\mathbf{a}_{[1,2j-1]}},3^{2j-1}2^{-\mathbf{a}_{[1,2j]}}$ in (1.29) into pairs, one can at least obtain a decomposition into the sum of independent expressions once one conditions on the sums $\mathbf{b}_{j}\coloneqq\mathbf{a}_{2j-1}+\mathbf{a}_{2j}$ (which are iid copies of a Pascal distribution $\mathbf{Pascal}$). This lets one express the characteristic functions as an *average* of products of cosines (times a phase), where the average is over trajectories of a certain random walk $\mathbf{v}_{1},\mathbf{v}_{[1,2]},\mathbf{v}_{[1,3]},\dots$ in $\mathbb{Z}^{2}$ with increments in the first quadrant that we call a *two-dimensional renewal process*. If we color certain elements of $\mathbb{Z}^{2}$ “white” when the associated cosines are small, and “black” otherwise, then the problem boils down to ensuring that this renewal process encounters a reasonably large number of white points (see Figure 3 in Section 7).

From some elementary number theory, we will be able to describe the black regions of $\mathbb{Z}^{2}$ as a union of “triangles” $\Delta$ that are well separated from each other; again, see Figure 3. As a consequence, whenever the renewal process passes through a black triangle, it will very likely also pass through at least one white point after it exits the triangle. This argument is adequate so long as the triangles are not too large in size; however, for very large triangles it does not produce a sufficient number of white points along the renewal process. However, it turns out that large triangles tend to be fairly well separated from each other (at least in the neighbourhood of even larger triangles), and this geometric observation allows one to close the argument.

As with Proposition 1.14, it is possible that the bound in Proposition 1.17 could be improved, perhaps to as far as $O(\exp(-cn))$ for some $c>0$. However, we will not need or pursue such a bound here.

The author is supported by NSF grant DMS-1764034 and by a Simons Investigator Award, and thanks Marek Biskup for useful discussions, and Ben Green, Matthias Hippold, Alex Kontorovich, Lech Mazur, Alexandre Patriota, Sankeerth Rao, Mary Rees, Lior Silberman, and several anonymous commenters on his blog for corrections and other comments. We are especially indebted to the anonymous referee for a careful reading and many useful suggestions.

## 2. Notation and preliminaries

We use the asymptotic notation $X\ll Y$, $Y\gg X$, or $X=O(Y)$ to denote the bound $|X|\leq CY$ for an absolute constant $C$. We also write $X\asymp Y$ for $X\ll Y\ll X$. We also use $c>0$ to denote various small constants that are allowed to vary from line to line, or even within the same line. If we need the implied constants to depend on other parameters, we will indicate this by subscripts unless explicitly stated otherwise, thus for instance $X\ll_{A}Y$ denotes the estimate $|X|\leq C_{A}Y$ for some $C_{A}$ depending on $A$.

If $E$ is a set, we use $1_{E}$ to denote its indicator, thus $1_{E}(n)$ equals $1$ when $n\in E$ and $0$ otherwise. Similarly, if $S$ is a statement, we define the indicator $1_{S}$ to equal $1$ when $S$ is true and $0$ otherwise, thus for instance $1_{E}(n)=1_{n\in E}$. If $E,F$ are two events, we use $E\wedge F$ to denote their conjunction (the event that both $E,F$ hold) and $\overline{E}$ to denote the complement of $E$ (the event that $E$ does not hold).

The following alternate description of the $n$-Syracuse valuation $\vec{a}^{(n)}(N)$ (variants of which have frequently occurred in the literature on the Collatz conjecture, see e.g., [19]) will be useful.

**Lemma 2.1 (Description of $n$-Syracuse valuation).** Let $N\in 2\mathbb{N}+1$ and $n\in\mathbb{N}$. Then $\vec{a}^{(n)}(N)$ is the unique tuple $\vec{a}$ in $(\mathbb{N}+1)^{n}$ for which ${\operatorname{Aff}}_{\vec{a}}(N)\in 2\mathbb{N}+1$.

*Proof.* It is clear from (1.7) that ${\operatorname{Aff}}_{\vec{a}^{(n)}(N)}\in 2\mathbb{N}+1$. It remains to prove uniqueness. The claim is easy for $n=0$, so suppose inductively that $n\geq 1$ and that uniqueness has already been established for $n-1$. Suppose that we have found a tuple $\vec{a}\in(\mathbb{N}+1)^{n}$ for which ${\operatorname{Aff}}_{\vec{a}}(N)$ is an odd integer. Then

$${\operatorname{Aff}}_{\vec{a}}(N)={\operatorname{Aff}}_{a_{n}}({\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N))=\frac{3{\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)+1}{2^{a_{n}}}$$

and thus

$$2^{a_{n}}{\operatorname{Aff}}_{\vec{a}}(N)=3{\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)+1. \tag{2.1}$$

This implies that $3{\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)$ is an odd natural number. But from (1.3), ${\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)$ also lies in $\mathbb{Z}[\frac{1}{2}]$. The only way these claims can both be true is if ${\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)$ is also an odd natural number, and then by induction $(a_{1},\dots,a_{n-1})=\vec{a}^{(n-1)}(N)$, which by (1.7) implies that

$${\operatorname{Aff}}_{a_{1},\dots,a_{n-1}}(N)={\operatorname{Syr}}^{n-1}(N).$$

Inserting this into (2.1) and using the fact that ${\operatorname{Aff}}_{\vec{a}}(N)$ is odd, we obtain

$$a_{n}=\nu_{2}(3{\operatorname{Syr}}^{N-1}(N)+1)$$

and hence by (1.8) we have $\vec{a}=\vec{a}^{(n)}$ as required. ∎

We record the following concentration of measure bound of Chernoff type, which also bears some resemblance to a local limit theorem. We introduce the gaussian-type weights

$$G_{n}(x)\coloneqq\exp(-|x|^{2}/n)+\exp(-|x|) \tag{2.2}$$

for any $n\geq 0$ and $x\in\mathbb{R}^{d}$ for some $d\geq 1$, where we adopt the convention that $\exp(-\infty)=0$ (so that $G_{0}(x)=\exp(-|x|)$). Thus $G_{n}(x)$ is comparable to $1$ for $x=O(n^{1/2})$, decays in a gaussian fashion in the regime $n^{1/2}\leq|x|\leq n$, and decays exponentially for $|x|\geq n$.

**Lemma 2.2 (Chernoff type bound).** Let $d\in\mathbb{N}+1$, and let $\mathbf{v}$ be a random variable taking values in $\mathbb{Z}^{d}$ obeying the exponential tail condition

$$\mathbb{P}(|\mathbf{v}|\geq\lambda)\ll\exp(-c_{0}\lambda) \tag{2.3}$$

for all $\lambda\geq 0$ and some $c_{0}>0$. Assume the non-degeneracy condition that $\mathbf{v}$ is not almost surely concentrated on any coset of any proper subgroup of $\mathbb{Z}^{d}$. Let $\vec{\mu}\coloneqq\mathbb{E}\mathbf{v}\in\mathbb{R}^{d}$ denote the mean of $\mathbf{v}$. In this lemma all implied constants, as well as the constant $c$, can depend on $d$, $c_{0}$, and the distribution of $\mathbf{v}$. Let $n\in\mathbb{N}$, and let $\mathbf{v}_{1},\dots,\mathbf{v}_{n}$ be $n$ iid copies of $\mathbf{v}$. Following (1.6), we write $\mathbf{v}_{[1,n]}\coloneqq\mathbf{v}_{1}+\dots+\mathbf{v}_{n}$.

- For any $\vec{L}\in\mathbb{Z}^{d}$, one has

  $$\mathbb{P}\left(\mathbf{v}_{[1,n]}=\vec{L}\right)\ll\frac{1}{(n+1)^{d/2}}G_{n}\left(c\left(\vec{L}-n\vec{\mu}\right)\right).$$

- For any $\lambda\geq 0$, one has

  $$\mathbb{P}\left(|\mathbf{v}_{[1,n]}-n\vec{\mu}|\geq\lambda\right)\ll G_{n}(c\lambda).$$

Thus, for instance for any $n\in\mathbb{N}$, we have

$$\mathbb{P}\left(|\mathbf{Geom}(2)^{n}|=L\right)\ll\frac{1}{\sqrt{n+1}}G_{n}(c(L-2n))$$

for every $L\in\mathbb{Z}$, and

$$\mathbb{P}\left(\left||\mathbf{Geom}(2)^{n}|-2n\right|\geq\lambda\right)\ll G_{n}(c\lambda).$$

for any $\lambda\geq 0$.

*Proof.* We use the Fourier-analytic (and complex-analytic) method. We may assume that $n$ is positive, since the claim is trivial for $n=0$. We begin with (i). Let $S$ denote the complex strip $S\coloneqq\{z\in\mathbb{C}:|\mathrm{Re}(z)|<c_{0}\}$, then we can define the (complexified) moment generating function $M\colon S^{d}\to\mathbb{C}$ by the formula

$$M(z_{1},\dots,z_{d})\coloneqq\mathbb{E}\exp((z_{1},\dots,z_{d})\cdot\mathbf{v}),$$

where $\cdot$ is the usual bilinear dot product. From (2.3) and Morera’s theorem one verifies that this is a well-defined holomorphic function of $d$ complex variables on $S^{d}$, which is periodic with respect to the lattice $(2\pi i\mathbb{Z})^{d}$. By Fourier inversion, we have

$$\mathbb{P}(\mathbf{v}_{[1,n]}=\vec{L})=\frac{1}{(2\pi)^{d}}\int_{[-\pi,\pi]^{d}}M\left(i\vec{t}\right)^{n}\exp\left(-i\vec{t}\cdot\vec{L}\right)\ d\vec{t}.$$

By contour shifting, we then have

$$\mathbb{P}(\mathbf{v}_{[1,n]}=\vec{L})=\frac{1}{(2\pi)^{d}}\int_{[-\pi,\pi]^{d}}M\left(i\vec{t}+\vec{\lambda}\right)^{n}\exp\left(-(i\vec{t}+\lambda)\cdot\vec{L}\right)\ d\vec{t}$$

whenever $\vec{\lambda}=(\lambda_{1},\dots,\lambda_{d})\in(-c_{0},c_{0})^{d}$. By the triangle inequality, we thus have

$$\mathbb{P}(\mathbf{v}_{[1,n]}=\vec{L})\ll\int_{[-\pi,\pi]^{d}}\left|M\left(i\vec{t}+\vec{\lambda}\right)\right|^{n}\exp\left(-\vec{\lambda}\cdot\vec{L}\right)\ d\vec{t}.$$

From Taylor expansion and the non-degeneracy condition we have

$$M(\vec{z})=\exp\left(\vec{z}\cdot\vec{\mu}+\frac{1}{2}\Sigma(\vec{z})+O(|\vec{z}|^{3})\right)$$

for all $\vec{z}\in S^{d}$ sufficiently close to $0$, where $\Sigma$ is a positive definite quadratic form (the covariance matrix of $\mathbf{v}$). From the non-degeneracy condition we also see that $|M(i\vec{t})|<1$ whenever $\vec{t}\in[-\pi,\pi]^{d}$ is not identically zero, hence by continuity $|M(i\vec{t}+\vec{\lambda})|\leq 1-c$ whenever $\vec{t}\in[-\pi,\pi]^{d}$ is bounded away from zero and $\vec{\lambda}$ is sufficiently small. This implies the estimates

$$|M(i\vec{t}+\vec{\lambda})|\leq\exp\left(\vec{\lambda}\cdot\vec{\mu}-c|\vec{t}|^{2}+O(|\vec{\lambda}|^{2})\right)$$

for all $\vec{t}\in[-\pi,\pi]^{d}$ and all sufficiently small $\vec{\lambda}\in\mathbb{R}^{d}$. Thus we have

$$\begin{aligned}\mathbb{P}(\mathbf{v}_{[1,n]}=\vec{L})&\ll\int_{[-\pi,\pi]^{d}}\exp\left(-\vec{\lambda}\cdot(\vec{L}-n\vec{\mu})-cn|\vec{t}|^{2}+O(n|\vec{\lambda}|^{2})\right)\ d\vec{t}\\ &\ll n^{-1/2}\exp\left(-\vec{\lambda}\cdot(\vec{L}-n\vec{\mu})+O(n|\vec{\lambda}|^{2})\right).\end{aligned}$$

If $|\vec{L}-n\vec{\mu}|\leq n$, we can set $\vec{\lambda}\coloneqq c(\vec{L}-n\vec{\mu})/n$ for a sufficiently small $c$ and obtain the claim; otherwise if $|\vec{L}-n\vec{\mu}|>n$ we set $\vec{\lambda}\coloneqq c(\vec{L}-n\vec{\mu})/|\vec{L}-n\vec{\mu}|$ for a sufficiently small $c$ and again obtain the claim. This gives (i), and the claim (ii) then follows from summing in $\vec{L}$ and applying the integral test. ∎

**Remark 2.3.** Informally, the above lemma asserts that as a crude first approximation we have

$$\mathbf{v}_{[1,n]}\approx n\vec{\mu}+\mathbf{Unif}(\{k\in\mathbb{Z}^{d}:k=O(\sqrt{n})\}), \tag{2.4}$$

and in particular

$$|\mathbf{Geom}(2)^{n}|\approx\mathbf{Unif}(\mathbb{Z}\cap[2n-O(\sqrt{n}),2n+O(\sqrt{n})]), \tag{2.5}$$

thus refining (1.15). The reader may wish to use this heuristic for subsequent arguments (for instance, in heuristically justifying (1.17)).

## 3. Reduction to stabilisation of first passage

In this section we show how Theorem 1.6 follows from Proposition 1.11. In fact we show that Proposition 1.11 implies a stronger claim[^6] :

**Theorem 3.1 (Alternate form of main theorem).** For $N_{0}\geq 2$ and $x\geq 2$, one has

$$\frac{1}{\log x}\sum_{N\in 2\mathbb{N}+1\cap[1,x]:{\operatorname{Syr}}_{\min}(N)>N_{0}}\frac{1}{N}\ll\frac{1}{\log^{c}N_{0}}$$

or equivalently

$$\mathbb{P}({\operatorname{Syr}}_{\min}(\mathbf{Log}(2\mathbb{N}+1\cap[1,x]))\leq N_{0})\geq 1-O\left(\frac{1}{\log^{c}N_{0}}\right).$$

In particular, by (1.2), we have

$$\mathbb{P}({\operatorname{Col}}_{\min}(\mathbf{Log}(\mathbb{N}+1\cap[1,x]))\leq N_{0})\geq 1-O\left(\frac{1}{\log^{c}N_{0}}\right)$$

for all $x\geq 2$.

In other words, for $N_{0}\geq 2$, one has $\mathrm{Syr}_{\min}(N)\leq N_{0}$ for all $N$ in a set of odd natural numbers of (lower) logarithmic density $\frac{1}{2}-O(\log^{-c}N_{0})$, and one also has $\mathrm{Col}_{\min}(N)\leq N_{0}$ for all $N$ in a set of positive natural numbers of (lower) logarithmic density $1-O(\log^{-c}N_{0})$.

*Proof.* We may assume that $N_{0}$ is larger than any given absolute constant, since the claim is trivial for bounded $N_{0}$. Let $E_{N_{0}}\subset 2\mathbb{N}+1$ denote the set

$$E_{N_{0}}\coloneqq\{N\in 2\mathbb{N}+1:{\operatorname{Syr}}_{\min}(N)\leq N_{0}\}$$

of starting positions $N$ of Syracuse orbits that reach $N_{0}$ or below. Let $\alpha$ be defined by (1.18), let $x\geq 2$, and let $\mathbf{N}_{y}$ be the random variables from Proposition 1.11. Let $B_{x}=B_{x,N_{0}}$ denote the event that $T_{x}(\mathbf{N}_{x^{\alpha}})<+\infty$ and ${\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha}})\in E_{N_{0}}$. Informally, this is the event that the Syracuse orbit of $\mathbf{N}_{x^{\alpha}}$ reaches $x$ or below, and then reaches $N_{0}$ or below. (For $x<N_{0}$, the latter condition is automatic, while for $x\geq N_{0}$, it is the former condition which is redundant.)

Observe that if $T_{x}(\mathbf{N}_{x^{\alpha^{2}}})<+\infty$ and ${\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}})\in E_{N_{0}}$, then

$$T_{x^{\alpha}}(\mathbf{N}_{x^{\alpha^{2}}})\leq T_{x}(\mathbf{N}_{x^{\alpha^{2}}})<+\infty$$

and

$${\operatorname{Syr}}^{\mathbb{N}}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}}))\subset{\operatorname{Syr}}^{\mathbb{N}}({\operatorname{Pass}}_{x^{\alpha}}(\mathbf{N}_{x^{\alpha^{2}}}))$$

which implies that

$${\operatorname{Syr}}_{\min}({\operatorname{Pass}}_{x^{\alpha}}(\mathbf{N}_{x^{\alpha^{2}}}))\leq{\operatorname{Syr}}_{\min}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}}))\leq N_{0}.$$

In particular, the event $B_{x^{\alpha}}$ holds in this case. From this, (1.19), and (1.20), (1.10) we have

$$\begin{aligned}\mathbb{P}(B_{x^{\alpha}})&\geq\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}})\in E_{N_{0}}\wedge T_{x}(\mathbf{N}_{x^{\alpha^{2}}})<+\infty)\\ &\geq\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha^{2}}})\in E_{N_{0}})-O(x^{-c})\\ &\geq\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{x^{\alpha}})\in E_{N_{0}})-O(\log^{-c}x)\\ &\geq\mathbb{P}(B_{x})-O(\log^{-c}x)\end{aligned}$$

whenever $x$ is larger than a suitable absolute constant (note that the $O(x^{-c})$ error can be absorbed into the $O(\log^{-c}x)$ term). In fact the bound holds for all $x\geq 2$, since the estimate is trivial for bounded values of $x$.

Let $J=J(x,N_{0})$ be the first natural number such that the quantity $y\coloneqq x^{\alpha^{-J}}$ is less than $N_{0}^{1/\alpha}$. Since $N_{0}$ is assumed to be large, we then have (by replacing $x$ with $y^{\alpha^{j-2}}$ in the preceding estimate) that

$$\mathbb{P}(B_{y^{\alpha^{j-1}}})\geq\mathbb{P}(B_{y^{\alpha^{j-2}}})-O((\alpha^{j}\log y)^{-c})$$

for all $j=1,\dots,J$. The event $B_{y^{\alpha^{-1}}}$ occurs with probability $1-O(y^{-c})$, thanks to (1.19) and the fact that $\mathbf{N}_{y}\leq y^{\alpha}\leq N_{0}$. Summing the telescoping series, we conclude that

$$\mathbb{P}(B_{y^{\alpha^{J-1}}})\geq 1-O(\log^{-c}y)$$

(note that the $O(y^{-c})$ error can be absorbed into the $O(\log^{-c}y)$ term). By construction, $y\geq N_{0}^{1/\alpha^{2}}$ and $y^{\alpha^{J}}=x$, so

$$\mathbb{P}(B_{x^{1/\alpha}})\geq 1-O(\log^{-c}N_{0}).$$

If $B_{x^{1/\alpha}}$ holds, then ${\operatorname{Pass}}_{x^{1/\alpha}}(\mathbf{N}_{x})$ lies in the Syracuse orbit ${\operatorname{Syr}}^{\mathbb{N}}(\mathbf{N}_{x})$, and thus ${\operatorname{Syr}}_{\min}(\mathbf{N}_{x})\leq{\operatorname{Syr}}_{\min}({\operatorname{Pass}}_{x^{1/\alpha}}(\mathbf{N}_{x}))\leq N_{0}$. We conclude that for any $x\geq 2$, one has

$$\mathbb{P}({\operatorname{Syr}}_{\min}(\mathbf{N}_{x})>N_{0})\ll\log^{-c}N_{0}.$$

By definition of $\mathbf{N}_{x}$ (and using the integral test to sum the harmonic series $\sum_{N\in 2\mathbb{N}+1\cap[x,x^{\alpha}]}\frac{1}{N}$), we conclude that

$$\sum_{N\in 2\mathbb{N}+1\cap[x,x^{\alpha}]:{\operatorname{Syr}}_{\min}(N)>N_{0}}\frac{1}{N}\ll\frac{1}{\log^{c}N_{0}}\log x \tag{3.1}$$

for all $x\geq 2$. Covering the interval $2\mathbb{N}+1\cap[1,x]$ by intervals of the form $2\mathbb{N}+1\cap[y,y^{\alpha}]$ for various $y$, we obtain the claim. ∎

Now let $f\colon 2\mathbb{N}+1\to[0,+\infty)$ be such that $\lim_{N\to\infty}f(N)=+\infty$. Set $\tilde{f}(x)\coloneqq\inf_{N\in 2\mathbb{N}+1:N\geq x}f(N)$, then $\tilde{f}(x)\to\infty$ as $x\to\infty$. Applying Theorem 3.1 with $N_{0}\coloneqq\tilde{f}(x)$, we conclude that

$$\sum_{N\in 2\mathbb{N}+1\cap[1,x]:{\operatorname{Syr}}_{\min}(N)>f(N)}\frac{1}{N}\ll\frac{1}{\log^{c}\tilde{f}(x)}\log x$$

for all sufficiently large $x$. Since $\frac{1}{\log^{c}\tilde{f}(x)}$ goes to zero as $x\to\infty$, we conclude from telescoping series that the set $\{N\in 2\mathbb{N}+1:{\operatorname{Syr}}_{\min}(N)>f(N)\}$ has zero logarithmic density, and Theorem 1.6 follows.

## 4. $3$-adic distribution of iterates

In this section we establish Proposition 1.9. Let $n,\mathbf{N},c_{0},n^{\prime}$ be as in that proposition; in particular, $n^{\prime}\geq(2+c_{0})n$. In this section we allow implied constants in the asymptotic notation, as well as the constants $c>0$, to depend on $c_{0}$.

We first need a tail bound on the size of the $n$-Syracuse valuation $\vec{a}^{(n)}(\mathbf{N})$:

**Lemma 4.1 (Tail bound).** We have

$$\mathbb{P}(|\vec{a}^{(n)}(\mathbf{N})|\geq n^{\prime})\ll 2^{-cn}.$$

*Proof.* Write $\vec{a}^{(n)}(\mathbf{N})=(\mathbf{a}_{1},\dots,\mathbf{a}_{n})$, then we may split

$$\mathbb{P}(|\vec{a}^{(n)}(\mathbf{N})|\geq n^{\prime})=\sum_{k=0}^{n-1}\mathbb{P}(\mathbf{a}_{[1,k]}<n^{\prime}\leq\mathbf{a}_{[1,k+1]})$$

(using the summation convention (1.6)) and so it suffices to show that

$$\mathbb{P}(\mathbf{a}_{[1,k]}<n^{\prime}\leq\mathbf{a}_{[1,k+1]})\ll 2^{-cn}$$

for each $0\leq k\leq n-1$.

From Lemma 2.1 and (1.3) we see that

$$3^{k+1}2^{-\mathbf{a}_{[1,k+1]}}\mathbf{N}+\sum_{i=1}^{k+1}3^{k+1-i}2^{-\mathbf{a}_{[i,k+1]}}$$

is an odd integer, and thus

$$3^{k+1}\mathbf{N}+\sum_{i=1}^{k+1}3^{k+1-i}2^{\mathbf{a}_{[1,i-1]}}$$

is a multiple of $2^{\mathbf{a}_{[1,k+1]}}$. In particular, when the event $\mathbf{a}_{[1,k]}<n^{\prime}\leq\mathbf{a}_{[1,k+1]}$ holds, one has

$$3^{k+1}\mathbf{N}+\sum_{i=1}^{k+1}3^{k+1-i}2^{\mathbf{a}_{[1,i-1]}}=0\bmod 2^{n^{\prime}}.$$

Thus, if one conditions to the event $\mathbf{a}_{j}=a_{j},j=1,\dots,k$ for some positive integers $a_{1},\dots,a_{k}$, then $\mathbf{N}$ is constrained to a single residue class $b\bmod 2^{n^{\prime}}$ depending on $a_{1},\dots,a_{k}$ (because $3^{k+1}$ is invertible in the ring $\mathbb{Z}/2^{n^{\prime}}\mathbb{Z}$). From (1.11), (1.9) we have the quite crude estimate

$$\mathbb{P}(\mathbf{N}=b\bmod 2^{n^{\prime}})\ll 2^{-n^{\prime}}$$

and hence

$$\mathbb{P}(\mathbf{a}_{[1,k]}\leq n^{\prime}<\mathbf{a}_{[1,k+1]})\ll\sum_{a_{1},\dots,a_{k}\in\mathbb{N}+1:a_{[1,k]}<n^{\prime}}2^{-n^{\prime}}.$$

The tuples $(a_{1},\dots,a_{k})$ in the above sum are in one-to-one correspondence with the $k$-element subsets $\{a_{1},a_{[1,2]},\dots,a_{[1,k]}\}$ of $\{1,\dots,n^{\prime}-1\}$, and hence have cardinality $\binom{n^{\prime}-1}{k}$, thus

$$\mathbb{P}(\mathbf{a}_{[1,k]}<n^{\prime}\leq\mathbf{a}_{[1,k+1]})\ll 2^{-n^{\prime}}\binom{n^{\prime}-1}{k}.$$

Since $k\leq n-1$ and $n^{\prime}\geq(2+c_{0})n$, the right-hand side is $O(2^{-cn})$ by Stirling’s formula (one can also use the Chernoff inequality for the sum of $n^{\prime}-1$ Bernoulli random variables $\mathbf{Ber}(\frac{1}{2})$, or Lemma 2.2). The claim follows. ∎

From Lemma 2.2 we also have

$$\mathbb{P}(|\mathbf{Geom}(2)^{n}|\geq n^{\prime})\ll 2^{-cn}.$$

From (1.9) and the triangle inequality we therefore have

$$d_{\operatorname{TV}}(\vec{a}^{(n)}(\mathbf{N}),\mathbf{Geom}(2)^{n})=\sum_{\vec{a}\in(\mathbb{N}+1)^{n}:|\vec{a}|<m}|\mathbb{P}(\vec{a}^{(n)}(\mathbf{N})=\vec{a})-\mathbb{P}(\mathbf{Geom}(2)^{n}=\vec{a})|+O(2^{-cn}).$$

From Definition 1.7 we have

$$\mathbb{P}(\mathbf{Geom}(2)^{n}=\vec{a})=2^{-|\vec{a}|}$$

so it remains to show that

$$\sum_{\vec{a}\in(\mathbb{N}+1)^{n}:|\vec{a}|<m}|\mathbb{P}(\vec{a}^{(n)}(\mathbf{N})=\vec{a})-2^{-|\vec{a}|}|\ll 2^{-cn}. \tag{4.1}$$

By Lemma 2.1, the event $\vec{a}^{(n)}(\mathbf{N})=\vec{a}$ occurs precisely when ${\operatorname{Aff}}_{\vec{a}}(\mathbf{N})$ is an odd integer, which by (1.3) we may write (for $\vec{a}=(a_{1},\dots,a_{n})$) as

$$3^{n}2^{-a_{[1,n]}}\mathbf{N}+3^{n-1}2^{-a_{[1,n]}}+3^{n-2}2^{-a_{[2,n]}}+\dots+2^{-a_{n}}\in 2\mathbb{N}+1.$$

Equivalently one has

$$3^{n}\mathbf{N}=-3^{n-1}-3^{n-2}2^{a_{1}}-\dots-2^{a_{[1,n-1]}}+2^{|\vec{a}|}\bmod 2^{|\vec{a}|+1}.$$

This constrains $\mathbf{N}$ to a single odd residue class modulo $2^{|\vec{a}|+1}$. For $|\vec{a}|<n^{\prime}$, the probability of falling in this class can be computed using (1.11), (1.9) as $2^{-|\vec{a}|}+O(2^{-n^{\prime}})$. The left-hand side of (4.1) is then bounded by

$$\ll 2^{-n^{\prime}}\#\{\vec{a}\in(\mathbb{N}+1)^{n}:|\vec{a}|<n^{\prime}\}=2^{-n^{\prime}}\binom{n^{\prime}-1}{n}.$$

The claim now follows from Stirling’s formula (or Chernoff’s inequality), as in the proof of Lemma 4.1. This completes the proof of Proposition 1.9.

## 5. Reduction to fine scale mixing of the $n$-Syracuse offset map

We are now ready to derive Proposition 1.11 (and thus Theorem 1.3) assuming Proposition 1.14. Let $x$ be sufficiently large. We take $y$ to be either $x^{\alpha}$ or $x^{\alpha^{2}}$. From the heuristic (1.16) (or (1.17)) we expect the first passage time ${\operatorname{Pass}}_{x}(\mathbf{N}_{y})$ to be roughly

$${\operatorname{Pass}}_{x}(\mathbf{N}_{y})\approx\frac{\log\mathbf{N}_{y}/x}{\log(4/3)}$$

with high probability. Now introduce the quantities

$$n_{0}\coloneqq\left\lfloor\frac{\log x}{10\log 2}\right\rfloor \tag{5.1}$$

(so that $2^{n_{0}}\asymp x^{0.1}$) and

$$m_{0}\coloneqq\left\lfloor\frac{\alpha-1}{100}\log x\right\rfloor. \tag{5.2}$$

Since the random variable $\mathbf{N}_{y}$ takes values in $[y,y^{\alpha}]$, we see from (1.18) that we would expect the bounds

$$m_{0}\leq T_{x}(\mathbf{N}_{y})\leq n_{0} \tag{5.3}$$

to hold with high probability. We will use these parameters $m_{0},n_{0}$ to help control the distribution of $T_{x}(\mathbf{N}_{y})$ and ${\operatorname{Pass}}_{x}(\mathbf{N}_{y})$ in order to prove (1.19), (1.20).

**Figure 1.** The Syracuse orbit $n\mapsto\mathrm{Syr}^{n}(\mathbf{N}_{y})$, where the vertical axis is drawn in shifted log-scale. The diagonal lines have slope $-\log(4/3)$. For times $n$ up to $n_{0}$, the orbit usually stays close to the dashed line, and hence usually lies between the two dotted diagonal lines; in particular, the first passage time $T_{x}(\mathbf{N}_{y})$ will usually lie in the interval $I_{y}$. Outside of a rare exceptional event, for any given $n\in I_{y}$, ${\operatorname{Syr}}^{n-m}(\mathbf{N}_{y})$ will lie in $E^{\prime}$ if and only if $n=T_{x}(\mathbf{N}_{y})$ and ${\operatorname{Syr}}^{n}(\mathbf{N}_{y})$ lies in $E$; equivalently, outside of a rare exceptional event, ${\operatorname{Pass}}_{x}(\mathbf{N}_{y})$ lies in $E$ if and only if ${\operatorname{Syr}}^{n-m}(\mathbf{N}_{y})$ lies in $E^{\prime}$ for precisely one $n\in I_{y}$.

We begin with the proof of (1.19). Let $n_{0}$ be defined by (5.1). Since $\mathbf{N}_{y}\equiv\mathbf{Log}(2\mathbb{N}+1\cap[y,y^{\alpha}])$, a routine application of the integral test reveals that

$$d_{\operatorname{TV}}(\mathbf{N}_{y}\bmod 2^{3n_{0}},\mathbf{Unif}((2\mathbb{Z}+1)/2^{3n_{0}}\mathbb{Z}))\ll 2^{-3n_{0}}$$

(with plenty of room to spare), hence by Proposition 1.9

$$d_{\operatorname{TV}}(\vec{a}^{(n_{0})}(\mathbf{N}_{y}),\mathbf{Geom}(2)^{n_{0}})\ll 2^{-cn_{0}}. \tag{5.4}$$

In particular, by (1.10) and Lemma 2.2 we have

$$\mathbb{P}(|\vec{a}^{(n_{0})}(\mathbf{N}_{y})|\leq 1.9n_{0})\leq\mathbb{P}(|\mathbf{Geom}(2)^{n_{0}}|\leq 1.9n_{0})+O(2^{-cn_{0}})\ll 2^{-cn_{0}}\ll x^{-c} \tag{5.5}$$

(recall we allow $c$ to vary even within the same line). On the other hand, from (1.7), (1.5) we have

$${\operatorname{Syr}}^{n_{0}}(\mathbf{N}_{y})\leq 3^{n_{0}}2^{-|\vec{a}^{(n_{0})}(\mathbf{N}_{y})|}\mathbf{N}_{y}+O(3^{n_{0}})\leq 3^{n_{0}}2^{-|\vec{a}^{(n_{0})}(\mathbf{N}_{y})|}x^{\alpha^{3}}+O(3^{n_{0}})$$

and hence if $|\vec{a}^{(n_{0})}(\mathbf{N}_{y})|>1.9n$ then

$${\operatorname{Syr}}^{n_{0}}(\mathbf{N}_{y})\ll 3^{n_{0}}2^{-1.9n_{0}}x^{\alpha^{3}}+O(3^{n_{0}}).$$

From (5.1), (1.18) and a brief calculation, the right-hand side is $O(x^{0.99})$ (say). In particular, for $x$ large enough, we have

$${\operatorname{Syr}}^{n_{0}}(\mathbf{N}_{y})\leq x,$$

and hence $T_{x}(\mathbf{N}_{y})\leq n_{0}<+\infty$ whenever $|\vec{a}^{(n_{0})}(\mathbf{N}_{y})|>1.9n_{0}$ (cf., the upper bound in (5.3)). The claim (1.19) now follows from (5.5).

**Remark 5.1.** This argument already establishes that ${\operatorname{Syr}}_{\min}(N)\leq N^{\theta}$ for almost all $N$ for any $\theta>1/\alpha$; by optimising the numerical exponents in this argument one can eventually recover the results of Korec [9] mentioned in the introduction. It also shows that most odd numbers do not lie in a periodic Syracuse orbit, or more precisely that

$$\mathbb{P}({\operatorname{Syr}}^{n}(\mathbf{N}_{y})=\mathbf{N}_{y}\hbox{ for some }n\in\mathbb{N}+1)\ll x^{-c}.$$

Indeed, the above arguments show that outside of an event of probability $x^{-c}$, one has ${\operatorname{Syr}}^{\mathbf{m}}(\mathbf{N}_{y})\leq x$ for some $\mathbf{m}\leq n_{0}$, which we can assume to be minimal amongst all such $\mathbf{m}$. If ${\operatorname{Syr}}^{n}(\mathbf{N}_{y})=\mathbf{N}_{y}$ for some $n$, we then have

$$\mathbf{N}_{y}={\operatorname{Syr}}^{n(\mathbf{M})-\mathbf{m}}(\mathbf{M}) \tag{5.6}$$

for $\mathbf{M}\coloneqq{\operatorname{Syr}}^{\mathbf{m}}(\mathbf{N}_{y})\in[1,x]$ that generates a periodic Syracuse orbit with period $n(\mathbf{M})$. (This period $n(\mathbf{M})$ could be extremely large, and the periodic orbit could attain values much larger than $x$ or $y$, but we will not need any upper bounds on the period in our arguments, other than that it is finite.) The number of possible pairs $(\mathbf{M},\mathbf{m})$ obtained in this fashion is $O(xn_{0})$. By (5.6), the pair $(\mathbf{M},\mathbf{m})$ uniquely determines $\mathbf{N}_{y}$. Thus, outside of the aforementioned event, a periodic orbit is only possible for at most $O(xn_{0})$ possible values of $\mathbf{N}_{y}$; as this is much smaller than $y$, we thus see that a periodic orbit is only attained with probability $O(x^{-c})$, giving the claim. It is then a routine matter to then deduce that almost all positive integers do not lie in a periodic Collatz orbit; we leave the details to the interested reader.

Now we establish (1.20). By (1.10), it suffices to show that for $E\subset 2\mathbb{N}+1\cap[1,x]$, that

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=\left(1+O(\log^{-c}x)\right)Q+O(\log^{-c}x) \tag{5.7}$$

for some quantity $Q$ that can depend on $x,\alpha,E$ but is independent of whether $y$ is equal to $x^{\alpha}$ or $x^{\alpha^{2}}$ (note that this bound automatically forces $Q=O(1)$ when $x$ is large, so the first error term $O(\log^{-c}x)Q$ on the right-hand side may be absorbed into the second term $O(\log^{-c}x)$). The strategy is to manipulate the left-hand side of (5.7) into an expression that involves the Syracuse random variables $\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$ for various $n$ (in a range $I_{y}$ depending on $y$) plus a small error, and then appeal to Proposition 1.14 to remove the dependence on $n$ and hence on $y$ in the main term. The main difficulty is that the first passage location ${\operatorname{Pass}}_{x}(\mathbf{N}_{y})$ involves a first passage time $n=T_{x}(\mathbf{N}_{y})$ whose value is not known in advance; but by stepping back in time by a fixed number of steps $m_{0}$, we will be able to express the left-hand side of (5.7) (up to negligible errors) without having to explicitly refer to the first passage time.

The first step is to establish the following approximate formula for the left-hand side of (5.7).

**Proposition 5.2 (Approximate formula).** Let $E\subset 2\mathbb{N}+1\cap[1,x]$ and $y=x^{\alpha},x^{\alpha^{2}}$. Then we have

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=\sum_{n\in I_{y}}\sum_{\vec{a}\in{\mathcal{A}}^{(n-m_{0})}}\sum_{M\in E^{\prime}}\mathbb{P}({\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})=M)+O(\log^{-c}x) \tag{5.8}$$

where $I_{y}$ is the interval

$$I_{y}\coloneqq\left[\frac{\log(y/x)}{\log\frac{4}{3}}+\log^{0.8}x,\frac{\log(y^{\alpha}/x)}{\log\frac{4}{3}}-\log^{0.8}x\right], \tag{5.9}$$

$E^{\prime}$ is the set of odd natural numbers $M\in 2\mathbb{N}+1$ such that $T_{x}(M)=m_{0}$ and ${\operatorname{Pass}}_{x}(M)\in E$ with

$$\exp(-\log^{0.7}x)(4/3)^{m_{0}}x\leq M\leq\exp(\log^{0.7}x)(4/3)^{m_{0}}x. \tag{5.10}$$

and for any natural number $n^{\prime}$, ${\mathcal{A}}^{(n^{\prime})}\subset(\mathbb{N}+1)^{n^{\prime}}$ denotes the set of all tuples $(a_{1},\dots,a_{n^{\prime}})\in(\mathbb{N}+1)^{n^{\prime}}$ such that

$$|a_{[1,n]}-2n|<\log^{0.6}x \tag{5.11}$$

for all $0\leq n\leq n^{\prime}$.

A key point in this formula (5.8) is that the right-hand side does not involve the passage time $T_{x}(\mathbf{N}_{y})$ or the first passage location ${\operatorname{Pass}}_{x}(\mathbf{N}_{y})$, and the dependence on whether $y$ is equal to $x^{\alpha}$ or $x^{\alpha^{2}}$ is confined to the range $I_{y}$ of the summation variable $n$, as well as the input $\mathbf{N}_{y}$ of the affine map ${\operatorname{Aff}}_{\vec{a}}$. (In particular, note that the set $E^{\prime}$ does *not* depend on $y$.) We also observe from (5.9), (5.1), (5.2) that $I_{y}\subset[m_{0},n_{0}]$, which is consistent with the heuristic (5.3).

*Proof.* Fix $E$, and write $\vec{a}^{(n_{0})}(\mathbf{N}_{y})=(\mathbf{a}_{1},\dots,\mathbf{a}_{n_{0}})$. From (5.4), (1.10), and Lemma 2.2 we see that for every $0\leq n\leq n_{0}$, one has

$$\mathbb{P}(|\mathbf{a}_{[1,n]}-2n|\geq\log^{0.6}x)\ll\exp(-c\log^{0.2}x).$$

Hence, if ${\mathcal{A}}^{(n_{0})}$ is the set defined in the proposition, we see from the union bound that

$$\mathbb{P}(\vec{a}^{(n_{0})}(\mathbf{N}_{y})\not\in{\mathcal{A}}^{(n_{0})})\ll\log^{-10}x \tag{5.12}$$

(say); this can be viewed as a rigorous analogue of the heuristic (2.5). Hence

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E\wedge\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})})+O(\log^{-c}x).$$

Suppose that $\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}$. For any $0\leq n\leq n_{0}$, we have from (1.7), (1.13) that

$${\operatorname{Syr}}^{n}(\mathbf{N}_{y})=3^{n}2^{-\mathbf{a}_{[1,n]}}\mathbf{N}_{y}+O(3^{n_{0}})$$

and hence by (5.11), (5.1) and some calculation

$${\operatorname{Syr}}^{n}(\mathbf{N}_{y})=(1+O(x^{-0.1}))3^{n}2^{-\mathbf{a}_{[1,n]}}\mathbf{N}_{y}. \tag{5.13}$$

In particular, from (5.11) one has

$${\operatorname{Syr}}^{n}(\mathbf{N}_{y})=\exp(O(\log^{0.6}x))(3/4)^{n}\mathbf{N}_{y} \tag{5.14}$$

for all $0\leq n\leq n_{0}$, which can be viewed as a rigorous version of the heuristic (1.17). With regards to Figure 1, (5.14) asserts that the Syracuse orbit stays close to the dashed line.

As $T_{x}(\mathbf{N}_{y})$ is the first time $n$ for which ${\operatorname{Syr}}^{n}(\mathbf{N}_{y})\leq x$, the estimate (5.14) gives an approximation

$$T_{x}(\mathbf{N}_{y})=\frac{\log(\mathbf{N}_{y}/x)}{\log\frac{4}{3}}+O(\log^{0.6}x); \tag{5.15}$$

note from (5.1), (1.18) and a brief calculation that the right-hand side automatically lies between $0$ and $n_{0}$ if $x$ is large enough. In particular, if $I_{y}$ is the interval (5.9), then (5.14) will imply that $T_{x}(\mathbf{N}_{y})\in I_{y}$ whenever

$$\mathbf{N}_{y}\subset[y+2\log^{0.8}x,y^{\alpha}-2\log^{0.8}x];$$

a straightforward calculation using the integral test (and (5.12)) then shows that

$$\mathbb{P}(T_{x}(\mathbf{N}_{y})\in I_{y})=1-O(\log^{-c}x). \tag{5.16}$$

Again, see Figure 1. Note from (5.1), (5.2) that $I_{y}\subset[m_{0},n_{0}]$; compare with (5.3).

Now suppose that $n$ is an element of $I_{y}$. In particular, $n\geq m_{0}$. We observe the following implications:

- If $T_{x}(\mathbf{N}_{y})=n$, then certainly $T_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))=m_{0}$.

- Conversely, if $T_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))=m_{0}$ and $\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}$, we have ${\operatorname{Syr}}^{n}(\mathbf{N}_{y})\leq x<{\operatorname{Syr}}^{n-1}(\mathbf{N}_{y})$, which by (5.14) forces

  $$n=\frac{\log(\mathbf{N}_{y}/x)}{\log\frac{4}{3}}+O(\log^{0.6}x),$$

  which by (5.15), (5.2) implies that $T_{x}(\mathbf{N}_{y})\geq n-m_{0}$, and hence

  $$T_{x}(\mathbf{N}_{y})=n-m_{0}+T_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))=n.$$

We conclude that for any $n\in I_{y}$, the event

$$\left(T_{x}(\mathbf{N}_{y})=n\right)\wedge\left({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E\right)\wedge\left(\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}\right)$$

holds precisely when the event

$$B_{n,y}\coloneqq\left(T_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))=m_{0}\right)\wedge\left({\operatorname{Pass}}_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))\in E\right)\wedge\left(\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}\right)$$

does. From (5.16) we therefore have the estimate

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=\sum_{n\in I_{y}}\mathbb{P}(B_{n,y})+O(\log^{-c}x).$$

With $E^{\prime}$ the set defined in the proposition, we observe the following implications:

- If $B_{n,y}$ occurs, then from (5.14), (5.15) we have

  $${\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})=\exp(O(\log^{0.6}x))(3/4)^{T_{x}(\mathbf{N}_{y})-m_{0}}\mathbf{N}_{y}=\exp(O(\log^{0.6}x))(4/3)^{m_{0}}x$$

  and hence

  $$\left({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})\in E^{\prime}\right)\wedge\left(\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}\right). \tag{5.17}$$

- Conversely, if (5.17) holds, then from (5.14) we have

  $${\operatorname{Syr}}^{n^{\prime}}(\mathbf{N}_{y})=\exp(O(\log^{0.6}x))(4/3)^{n-m_{0}-n^{\prime}}{\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})\geq\exp(O(\log^{0.6}x)){\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})$$

  for all $0\leq n^{\prime}\leq n-m_{0}$, and hence by (5.10)

  $${\operatorname{Syr}}^{n^{\prime}}(\mathbf{N}_{y})>x$$

  for all $0\leq n^{\prime}\leq n-m_{0}$. We conclude that

  $$T_{x}(\mathbf{N}_{y})=n-m_{0}+T_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))=n$$

  thanks to the definition of $E^{\prime}$, and hence also

  $${\operatorname{Pass}}_{x}(\mathbf{N}_{y})={\operatorname{Pass}}_{x}({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y}))\in E.$$

  In particular, the event $B_{n,y}$ holds.

We conclude that we have the equality of events

$$B_{n,y}=\left({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})\in E^{\prime}\right)\wedge\left(\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}\right)$$

for any $n\in I_{y}$. Since the event $\vec{a}^{(n_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n_{0})}$ is contained in the event $\vec{a}^{(n-m_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n-m_{0})}$, we conclude from (5.12) that

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=\sum_{n\in I_{y}}\mathbb{P}\left(\left({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})\in E^{\prime}\right)\wedge\left(\vec{a}^{(n-m_{0})}(\mathbf{N}_{y})\in{\mathcal{A}}^{(n-m_{0})}\right)\right)+O(\log^{-c}x).$$

Suppose that $\vec{a}=(a_{1},\dots,a_{n-m})$ is a tuple in ${\mathcal{A}}^{(n-m)}$, and $M\in E^{\prime}$. From Lemma 2.1, we see that the event $\left({\operatorname{Syr}}^{n-m_{0}}(\mathbf{N}_{y})=M\right)\wedge\left(\vec{a}^{(n-m_{0})}(\mathbf{N}_{y})=\vec{a}\right)$ holds if and only if ${\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})\in E^{\prime}$, and the claim (5.8) follows. ∎

Now we compute the right-hand side of (5.8). Let $n\in I_{y}$, $\vec{a}\in{\mathcal{A}}^{(n-m_{0})}$, and $M\in E^{\prime}$. Then by (1.3), the event ${\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})=M$ is only non-empty when

$$M=F_{n-m_{0}}(\vec{a})\bmod 3^{n-m_{0}} \tag{5.18}$$

Conversely, if (5.18) holds, then ${\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})=M$ holds precisely when

$$\mathbf{N}_{y}=2^{|\vec{a}|}\frac{M-F_{n-m_{0}}(\vec{a})}{3^{n-m_{0}}}. \tag{5.19}$$

Note from (5.11), (1.13) that the right-hand side of (5.19) is equal to

$$2^{2(n-m_{0})+O(\log^{0.6}x)}\frac{M+O(3^{n-m_{0}})}{3^{n-m_{0}}}$$

which by (5.10), (5.1) simplifies to

$$\exp(O(\log^{0.7}x))(4/3)^{n}x.$$

Since $n\in I_{y}$, we conclude from (5.9) that the right-hand side of (5.19) lies in $[y,y^{\alpha}]$; from (5.18), (1.5) we also see that this right-hand side is a odd integer. Since $\mathbf{N}_{y}\equiv\mathbf{Log}(2\mathbb{N}+1\cap[y,y^{\alpha}])$ and

$$\sum_{N\in 2\mathbb{N}+1\cap[y,y^{\alpha}]}\frac{1}{N}=\left(1+O\left(\frac{1}{x}\right)\right)\frac{\alpha-1}{2}\log y,$$

we thus see that when (5.18) occurs, one has

$$\mathbb{P}({\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})=M)=\frac{1}{\left(1+O(\frac{1}{x})\right)\frac{\alpha-1}{2}\log y}2^{-|\vec{a}|}\frac{3^{n-m_{0}}}{M-F_{n-m_{0}}(\vec{a})}.$$

From (5.10), (5.1), (1.13) we can write

$$M-F_{n-m_{0}}(\vec{a})=M-O(3^{n_{0}})=(1+O(x^{-c}))M$$

and thus

$$\mathbb{P}({\operatorname{Aff}}_{\vec{a}}(\mathbf{N}_{y})=M)=\frac{1+O(x^{-c})}{\frac{\alpha-1}{2}\log y}\frac{2^{-|\vec{a}|}3^{n-m_{0}}}{M}.$$

We conclude that

$$\begin{aligned}\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)&=\frac{1+O(x^{-c})}{\frac{\alpha-1}{2}\log y}\sum_{n\in I_{y}}3^{n-m_{0}}\sum_{\vec{a}\in{\mathcal{A}}^{(n-m_{0})}}2^{-|\vec{a}|}\sum_{M\in E^{\prime}:M=F_{n-m_{0}}(\vec{a})\bmod 3^{n-m_{0}}}\frac{1}{M}\\ &\quad+O(\log^{-c}x).\end{aligned}$$

We will eventually establish the estimate

$$3^{n-m_{0}}\sum_{\vec{a}\in{\mathcal{A}}^{(n-m_{0})}}2^{-|\vec{a}|}\sum_{M\in E^{\prime}:M=F_{n-m_{0}}(\vec{a})\bmod 3^{n-m_{0}}}\frac{1}{M}=Z+O(\log^{-c}x) \tag{5.20}$$

for all $n\in I_{y}$, where $Z$ is the quantity

$$Z\coloneqq\sum_{M\in E^{\prime}}\frac{3^{m_{0}}\mathbb{P}(M=\mathbf{Syrac}(\mathbb{Z}/3^{m_{0}}\mathbb{Z})\bmod 3^{m_{0}})}{M}. \tag{5.21}$$

Since from (5.9) we have

$$\#I_{y}=(1+O(\log^{-c}x))\frac{\alpha-1}{\log\frac{4}{3}}\log y,$$

we see that (5.20) would imply the bound

$$\mathbb{P}({\operatorname{Pass}}_{x}(\mathbf{N}_{y})\in E)=(1+O(\log^{-c}x))\frac{2}{\log\frac{4}{3}}Z+O(\log^{-c}x)$$

which would give the desired estimate (5.7) since $Z$ does not depend on whether $y$ is equal to $x^{\alpha}$ or $x^{\alpha^{2}}$.

It remains to establish (5.20). Fix $n\in I_{y}$. The left-hand side of (5.20) may be written as

$$\mathbb{E}1_{(\mathbf{a}_{1},\dots,\mathbf{a}_{n-m_{0}})\in{\mathcal{A}}^{(n-m_{0})}}c_{n}(F_{n-m_{0}}(\mathbf{a}_{1},\dots,\mathbf{a}_{n-m_{0}})\bmod 3^{n-m_{0}}) \tag{5.22}$$

where $(\mathbf{a}_{1},\dots,\mathbf{a}_{n-m_{0}})\equiv\mathbf{Geom}(2)^{n-m_{0}}$ and $c_{n}\colon\mathbb{Z}/3^{n-m_{0}}\mathbb{Z}\to\mathbb{R}^{+}$ is the function

$$c_{n}(X)\coloneqq 3^{n-m_{0}}\sum_{M\in E^{\prime}:M=X\bmod 3^{n-m_{0}}}\frac{1}{M}. \tag{5.23}$$

We have a basic estimate:

**Lemma 5.3.** We have $c_{n}(X)\ll 1$ for all $n\in I_{y}$ and $X\in\mathbb{Z}/3^{n-m_{0}}\mathbb{Z}$.

*Proof.* We can split

$$c_{n}(X)\leq\sum_{(a_{1},\dots,a_{m_{0}})\in\mathbb{N}^{m_{0}}}c_{n,a_{1},\dots,a_{m_{0}}}(X)$$

where

$$c_{n,a_{1},\dots,a_{m_{0}}}(X)\coloneqq 3^{n-m_{0}}\sum_{M\in E^{\prime}:M=X\bmod 3^{n-m_{0}};(a_{1},\dots,a_{m_{0}})\coloneqq\vec{a}^{(m_{0})}(M)}\frac{1}{M}.$$

We now estimate $c_{n,a_{1},\dots,a_{m_{0}}}(X)$ for a given $(a_{1},\dots,a_{m_{0}})\in\mathbb{N}^{m_{0}}$. If $M\in E^{\prime}$, then on setting $(a_{1},\dots,a_{m_{0}})\coloneqq\vec{a}^{(m_{0})}(M)$ we see from (1.7) that

$$3^{m_{0}}2^{-a_{[1,m_{0}]}}M+F_{m_{0}}(a_{1},\dots,a_{m_{0}})\leq x<3^{m_{0}}2^{-a_{[1,m_{0}-1]}}M+F_{m_{0}-1}(a_{1},\dots,a_{m_{0}-1})$$

which by (5.2) and (1.13) implies that

$$3^{m_{0}}2^{-a_{[1,m_{0}]}}M\leq x\ll 3^{m_{0}}2^{-a_{[1,m_{0}-1]}}M$$

or equivalently

$$3^{-m_{0}}2^{a_{[1,m_{0}-1]}}x\ll M\leq 3^{-m_{0}}2^{a_{[1,m_{0}]}}x. \tag{5.24}$$

Also, from (1.7) we also have that

$$3^{m_{0}}M+2^{a_{[1,m_{0}]}}F_{m_{0}}(a_{1},\dots,a_{m_{0}})=2^{a_{[1,m_{0}]}}\bmod 2^{a_{[1,m_{0}]}+1}$$

and so $M$ is constrained to a single residue class modulo $2^{a_{[1,m_{0}]}+1}$. In (5.23) we are also constraining $M$ to a single residue class modulo $3^{n-m_{0}}$; by the Chinese remainder theorem, these constraints can be combined into a single residue class modulo $2^{a_{[1,m_{0}]}+1}3^{n-m_{0}}$. Note from the integral test that

$$\begin{split}\sum_{M_{0}\leq M\leq M_{1}:M=a\bmod q}\frac{1}{M}&\leq\frac{1}{M_{0}}+\sum_{M_{0}+q\leq M\leq M_{1}:M=a\bmod q}\frac{1}{M}\\
&\leq\frac{1}{M_{0}}+\frac{1}{q}\int_{M_{0}}^{M_{1}}\frac{dt}{t}\\
&=\frac{1}{M_{0}}+\frac{1}{q}\log\frac{M_{1}}{M_{0}}\end{split} \tag{5.25}$$

for any $M_{0}\leq M_{1}$ and any residue class $a\bmod q$. In particular, for $q\leq M_{0}$, we have

$$\sum_{M_{0}\leq M\leq M_{1}:M=a\bmod q}\frac{1}{M}\ll\frac{1}{q}\log O\left(\frac{M_{1}}{M_{0}}\right). \tag{5.26}$$

If $2^{a_{[1,m_{0}]}}\leq x^{0.5}$ (say), then the modulus $2^{a_{[1,m_{0}]}+1}3^{n-m_{0}}$ is much less than the lower bound on $M$ in (5.24), and we can then use the integral test to bound

$$\begin{aligned}c_{n,a_{1},\dots,a_{m_{0}}}(X)&\ll 3^{n-m_{0}}(2^{a_{[1,m_{0}]}+1}3^{n-m_{0}})^{-1}\log O\left(\frac{3^{-m_{0}}2^{a_{[1,m_{0}]}}x}{3^{-m_{0}}2^{a_{[1,m_{0}-1]}}x}\right)\\ &\ll 2^{-a_{[1,m_{0}]}}a_{m_{0}}\\ &\ll 2^{-a_{[1,m_{0}]}/2}.\end{aligned}$$

Now suppose instead that $2^{a_{[1,m_{0}]}}>x^{0.5}$, we recall from (1.7) that

$$a_{m_{0}}=\nu_{2}\left(3(3^{m_{0}}2^{-a_{[1,m_{0}-1]}}M+F_{m_{0}-1}(a_{1},\dots,a_{m_{0}-1}))+1\right)$$

so

$$2^{a_{m_{0}}}\ll 3^{m_{0}}2^{-a_{[1,m_{0}-1]}}M+F_{m_{0}-1}(a_{1},\dots,a_{m_{0}-1})\ll 3^{m_{0}}2^{-a_{[1,m_{0}-1]}}M$$

(using (1.13), (5.24) to handle the lower order term). Hence we we have the additional lower bound

$$M\gg 3^{-m_{0}}2^{a_{[1,m_{0}]}}.$$

Applying (5.25) with $M_{0}$ equal to the larger of the two lower bounds on $M$, we conclude that

$$\begin{aligned}c_{n,a_{1},\dots,a_{m_{0}}}(X)&\ll\frac{3^{n-m_{0}}}{3^{-m_{0}}2^{a_{[1,m_{0}]}}}+3^{n-m_{0}}(2^{a_{[1,m_{0}]}+1}3^{n-m_{0}})^{-1}\log O\left(\frac{3^{-m_{0}}2^{a_{[1,m_{0}]}}x}{3^{-m_{0}}2^{a_{[1,m_{0}-1]}}x}\right)\\ &\ll 3^{n}2^{-a_{[1,m_{0}]}}+2^{-a_{[1,m_{0}]}}a_{m_{0}}\\ &\ll 2^{-a_{[1,m_{0}]}/2}\end{aligned}$$

since $2^{-a_{[1,m_{0}]}}\leq x^{-1/4}2^{-a_{[1,m_{0}]}/2}\leq 3^{-n}2^{-a_{[1,m_{0}]}/2}$ for $n\in I_{y}$. Thus we have

$$c_{n}(X)\ll\sum_{a_{1},\dots,a_{m_{0}}\in\mathbb{N}}2^{-a_{[1,m_{0}]}/2}$$

and the claim follows from summing the geometric series. ∎

From the above lemma and (5.12), we may write (5.22) as

$$\mathbb{E}c_{n}(F_{n-m_{0}}(\mathbf{a}_{1},\dots,\mathbf{a}_{n-m_{0}})\bmod 3^{n-m_{0}})+O(\log^{-c}x)$$

which by (1.22) is equal to

$$\sum_{X\in\mathbb{Z}/3^{n-m_{0}}\mathbb{Z}}c_{n}(X)\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n-m_{0}}\mathbb{Z})=X)+O(\log^{-c}x).$$

From (5.9), (5.2) we have $n-m_{0}\geq m_{0}$. Applying Proposition 1.14, Lemma 5.3 and the triangle inequality, one can thus write the preceding expression as

$$\sum_{X\in\mathbb{Z}/3^{n-m_{0}}\mathbb{Z}}c_{n}(X)3^{2m_{0}-n}\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{m_{0}}\mathbb{Z})=X\bmod 3^{m_{0}})+O(\log^{-c}x)$$

and the claim (5.20) then follows from (5.23).

## 6. Reduction to Fourier decay bound

In this section we derive Proposition 1.14 from Proposition 1.17. We first observe that to prove Proposition 1.14, it suffices to do so in the regime

$$0.9n\leq m\leq n. \tag{6.1}$$

(The main significance of the constant $0.9$ here is that it lies between $\frac{\log 3}{2\log 2}\approx 0.7925$ and $1$.) Indeed, once one has (1.26) in this regime, one also has from (1.23) that

$$\sum_{Y\in\mathbb{Z}/3^{n^{\prime}}\mathbb{Z}}\left|3^{n-n^{\prime}}\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=Y\bmod 3^{n})-3^{m-n^{\prime}}\mathbb{P}(\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})=Y\bmod 3^{m})\right|\ll_{A}m^{-A}$$

whenever $0.9n\leq m\leq n\leq n^{\prime}$, and the claim (1.26) for general $10\leq m\leq n$ then follows from telescoping series, with the remaining cases $1\leq m<10$ following trivially from the triangle inequality.

Henceforth we assume (6.1). We also fix $A>0$, and let $C_{A}$ be a constant that is sufficiently large depending on $A$. We may assume that $n$ (and hence $m$) are sufficiently large depending on $A,C_{A}$, since the claim is trivial otherwise.

Let $(\mathbf{a}_{1},\dots,\mathbf{a}_{n})\equiv\mathbf{Geom}(2)^{n}$, and define the random variable

$$\mathbf{X}_{n}\coloneqq 2^{-\mathbf{a}_{1}}+3^{1}2^{-\mathbf{a}_{[1,2]}}+\dots+3^{n-1}2^{-\mathbf{a}_{[1,n]}}\bmod 3^{n},$$

thus $\mathbf{X}_{n}\equiv\mathbf{Syrac}(\mathbb{Z}/3^{n}\mathbb{Z})$. The strategy will be to split $\mathbf{X}_{n}$ (after some conditioning and removal of exceptional events) as the sum of two independent components, one of which has quite large entropy (or more precisely, Renyi $2$-entropy) in $\mathbb{Z}/3^{n}\mathbb{Z}$ thanks to some elementary number theory, and the other having very small Fourier coefficients at high frequencies thanks to Proposition 1.17. The desired bound will then follow from some $L^{2}$-based Fourier analysis (i.e., Plancherel’s theorem).

We turn to the details. Let $E$ denote the event that the inequalities

$$|\mathbf{a}_{[i,j]}-2(j-i)|\leq C_{A}(\sqrt{(j-i)(\log n)}+\log n) \tag{6.2}$$

hold for every $1\leq i\leq j\leq n$. The event $E$ occurs with nearly full probability; indeed, from Lemma 2.2 and the union bound, we can bound the probability of the complementary event $\overline{E}$ by

$$\begin{split}\mathbb{P}(\overline{E})&\ll\sum_{1\leq i\leq j\leq n}G_{j-i}(cC_{A}(\sqrt{(j-i)(\log n)}+\log n))\\
&\ll\sum_{1\leq i\leq j\leq n}\exp(-cC_{A}\log n)+\exp(-cC_{A}\log n)\\
&\ll n^{2}n^{-cC_{A}}\\
&\ll n^{-A-1}\end{split} \tag{6.3}$$

if $C_{A}$ is large enough. By the triangle inequality, we may then bound the left-hand side of (1.26) by

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E)\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}+O(n^{-A-1}),$$

so it now suffices to show that

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E)\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\ll_{A,C_{A}}n^{-A}.$$

Now suppose that $E$ holds. From (6.2) we have

$$\mathbf{a}_{[1,n]}\geq 2(n-1)-C_{A}(\sqrt{n\log n}+\log n)>n\frac{\log 3}{\log 2}$$

since $\frac{\log 3}{\log 2}<2$ and $n$ is large. Thus, there is a well defined *stopping time* $0\leq\mathbf{k}<n$, defined as the unique natural number $\mathbf{k}$ for which

$$\mathbf{a}_{[1,\mathbf{k}]}\leq n\frac{\log 3}{\log 2}-(C_{A})^{2}\log n<\mathbf{a}_{[1,\mathbf{k}+1]}.$$

From (6.2) we have

$$\mathbf{k}=n\frac{\log 3}{2\log 2}+O(C_{A}\sqrt{n\log n}).$$

It thus suffices by the union bound to show that

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E\wedge B_{k})\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\ll_{A,C_{A}}n^{-A-1} \tag{6.4}$$

for all

$$k=n\frac{\log 3}{2\log 2}+O(C_{A}\sqrt{n\log n}), \tag{6.5}$$

where $B_{k}$ is the event that $\mathbf{k}=k$, or equivalently that

$$\mathbf{a}_{[1,k]}\leq n\frac{\log 3}{\log 2}-(C_{A})^{2}\log n<\mathbf{a}_{[1,k+1]}. \tag{6.6}$$

Fix $k$. In order to decouple the events involved in (6.4) we need to enlarge the event $E$ slightly, so that it only depends on $\mathbf{a}_{1},\dots,\mathbf{a}_{k+1}$ and not on $\mathbf{a}_{k+2},\dots,\mathbf{a}_{n}$. Let $E_{k}$ denote the event that the inequalities (6.2) hold for $1\leq i<j\leq k+1$, thus $E_{k}$ contains $E$. Then the difference between $E$ and $E_{k}$ has probability $O(n^{-A-1})$ by (6.3). Thus by the triangle inequality, the estimate (6.4) is equivalent to

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E_{k}\wedge B_{k})\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\ll_{A,C_{A}}n^{-A-1}.$$

From (6.6) and (6.2) we see that we have

$$n\frac{\log 3}{\log 2}-(C_{A})^{2}\log n\leq\mathbf{a}_{[1,k+1]}\leq n\frac{\log 3}{\log 2}-0.99(C_{A})^{2}\log n. \tag{6.7}$$

whenever one is in the event $E_{k}\wedge B_{k}$. By a further application of the triangle inequality, it suffices to show that

$${\operatorname{Osc}}_{m,n}\left(\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E_{k}\wedge B_{k}\wedge C_{k,l})\right)_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\ll_{A,C_{A}}n^{-A-2}$$

for all $l$ in the range

$$n\frac{\log 3}{\log 2}-(C_{A})^{2}\log n\leq l\leq n\frac{\log 3}{\log 2}-0.99(C_{A})^{2}\log n, \tag{6.8}$$

where $C_{k,l}$ is the event that $\mathbf{a}_{[1,k+1]}=l$.

Fix $l$. If we let $g=g_{n,k,l}\colon\mathbb{Z}/3^{n}\mathbb{Z}\to\mathbb{R}$ denote the function

$$g(Y)=g_{n,k,l}(Y)\coloneqq\mathbb{P}((\mathbf{X}_{n}=Y)\wedge E_{k}\wedge B_{k}\wedge C_{k,l}) \tag{6.9}$$

then our task can be written as

$$\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\left|g(Y)-\frac{1}{3^{n-m}}\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}:Y^{\prime}=Y\bmod 3^{m}}g(Y^{\prime})\right|\ll_{A,C_{A}}n^{-A-2}.$$

By Cauchy-Schwarz, it suffices to show that

$$3^{n}\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}\left|g(Y)-\frac{1}{3^{n-m}}\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}:Y^{\prime}=Y\bmod 3^{m}}g(Y^{\prime})\right|^{2}\ll_{A,C_{A}}n^{-2A-4}. \tag{6.10}$$

By the Fourier inversion formula, we have

$$g(Y)=3^{-n}\sum_{\xi\in\mathbb{Z}/3^{n}\mathbb{Z}}\left(\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}}g(Y^{\prime})e^{-2\pi i\xi Y^{\prime}/3^{n}}\right)e^{2\pi i\xi Y/3^{n}}$$

and

$$\frac{1}{3^{n-m}}\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}:Y^{\prime}=Y\bmod 3^{m}}g(Y^{\prime})=3^{-n}\sum_{\xi\in 3^{n-m}\mathbb{Z}/3^{n}\mathbb{Z}}\left(\sum_{Y^{\prime}\in\mathbb{Z}/3^{n}\mathbb{Z}}g(Y^{\prime})e^{-2\pi i\xi Y^{\prime}/3^{n}}\right)e^{2\pi i\xi Y/3^{n}}$$

for any $Y\in\mathbb{Z}/3^{n}\mathbb{Z}$, so by Plancherel’s theorem, the left-hand side of (6.10) may be written as

$$\sum_{\xi\in\mathbb{Z}/3^{n}\mathbb{Z}:\xi\not\in 3^{n-m}\mathbb{Z}/3^{n}\mathbb{Z}}\left|\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}g(Y)e^{-2\pi i\xi Y/3^{n}}\right|^{2}.$$

By (6.9), we can write

$$\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}g(Y)e^{-2\pi i\xi Y/3^{n}}=\mathbb{E}e^{-2\pi i\xi\mathbf{X}_{n}/3^{n}}1_{E_{k}\wedge B_{k}\wedge C_{k,l}}.$$

On the event $C_{k,l}$, one can use (1.5), (1.29) to write

$$\mathbf{X}_{n}=F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})+3^{k+1}2^{-l}F_{n-k-1}(\mathbf{a}_{n},\dots,\mathbf{a}_{k+2})\bmod 3^{n}.$$

The key point here is that the random variable $3^{k+1}2^{-l}F_{n-k-1}(\mathbf{a}_{n},\dots,\mathbf{a}_{k+2})$ is independent of $\mathbf{a}_{1},\dots,\mathbf{a}_{k+1},E_{k},B_{k},C_{k,l}$. Thus we may factor

$$\begin{aligned}\sum_{Y\in\mathbb{Z}/3^{n}\mathbb{Z}}g(Y)e^{-2\pi i\xi Y/3^{n}}&=\mathbb{E}e^{-2\pi i\xi(F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})\bmod 3^{n})/3^{n}}1_{E_{k}\wedge B_{k}\wedge C_{k,l}}\\ &\quad\times\mathbb{E}e^{-2\pi i\xi(2^{-l}F_{n-k-1}(\mathbf{a}_{n},\dots,\mathbf{a}_{k+2})\bmod 3^{n-k-1})/3^{n-k-1}}.\end{aligned}$$

For $\xi$ in $\mathbb{Z}/3^{n}\mathbb{Z}$ that does not lie in $3^{n-m}\mathbb{Z}/3^{n}\mathbb{Z}$, we can write $\xi=3^{j}2^{l}\xi^{\prime}\bmod 3^{n}$ where $0\leq j<n-m\leq 0.1n$ and $\xi^{\prime}$ is not divisible by $3$. In particular, from (6.5) one has

$$n-k-j-1\geq 0.9n-n\frac{\log 3}{2\log 2}-O(C_{A}\sqrt{n\log n})-1\gg n.$$

Then by (1.23) we have

$$\mathbb{E}e^{-2\pi i\xi(2^{-l}F_{n-k-1}(\mathbf{a}_{n},\dots,\mathbf{a}_{k+2})\bmod 3^{n-k-1})/3^{n-k-1}}=\mathbb{E}e^{-2\pi i\xi^{\prime}\mathbf{Syrac}(\mathbb{Z}/3^{n-k-j-1}\mathbb{Z})/3^{n-k-j-1}}$$

and hence by Proposition 1.17 this quantity is $O_{A^{\prime}}(n^{-A^{\prime}})$ for any $A^{\prime}$. Thus we can bound the left-hand side of (6.10) by

$$\ll_{A^{\prime}}n^{-2A^{\prime}}\sum_{\xi\in\mathbb{Z}/3^{n}\mathbb{Z}}\left|\mathbb{E}e^{-2\pi i\xi(F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})\bmod 3^{n})/3^{n}}1_{E_{k}\wedge B_{k}\wedge C_{k,l}}\right|^{2} \tag{6.11}$$

(where we have now discarded the restriction $\xi\not\in 3^{n-m}\mathbb{Z}/3^{n}\mathbb{Z}$); by Plancherel’s theorem, this expression can be written as

$$\ll_{A^{\prime}}n^{-2A^{\prime}}3^{n}\sum_{Y_{k+1}\in\mathbb{Z}/3^{n}\mathbb{Z}}\mathbb{P}((F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})=Y_{k+1})\wedge E_{k}\wedge B_{k}\wedge C_{k,l})^{2}.$$

**Remark 6.1.** If we ignore the technical restriction to the events $E_{k},B_{k},C_{k,l}$, this quantity is essentially the Renyi $2$-entropy (also known as *collision entropy*) of the random variable $F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})\bmod 3^{n}$.

Now we make a key elementary number theory observation:

**Lemma 6.2 (Injectivity of offsets).** For each natural number $n$, the $n$-Syracuse offset map $F_{n}\colon(\mathbb{N}+1)^{n}\to\mathbb{Z}[\frac{1}{2}]$ is injective.

*Proof.* Suppose that $(a_{1},\dots,a_{n}),(a^{\prime}_{1},\dots,a^{\prime}_{n})\in(\mathbb{N}+1)^{n}$ are such that $F_{n}(a_{1},\dots,a_{n})=F_{n}(a^{\prime}_{1},\dots,a^{\prime}_{n})$. Taking $2$-valuations of both sides using (1.5), we conclude that

$$-a_{[1,n]}=-a^{\prime}_{[1,n]}.$$

On the other hand, from (1.5) we have

$$F_{n}(a_{1},\dots,a_{n})=3^{n}2^{-a_{[1,n]}}+F_{n-1}(a_{2},\dots,a_{n})$$

and similarly for $a^{\prime}_{1},\dots,a^{\prime}_{n}$, hence

$$F_{n-1}(a_{2},\dots,a_{n})=F_{n-1}(a^{\prime}_{2},\dots,a^{\prime}_{n}).$$

The claim now follows from iteration (or an induction on $n$). ∎

We will need a more quantitative $3$-adic version of this injectivity:

**Corollary 6.3 ($3$-adic separation of offsets).** Let $C_{A}$ be sufficiently large, let $n$ be sufficiently large (depending on $C_{A}$), let $k$ be a natural number, and let $l$ be a natural number obeying (6.8). Then the residue classes $F_{k+1}(a_{k+1},\dots,a_{1})\bmod 3^{n}$, as $(a_{1},\dots,a_{k+1})\in(\mathbb{N}+1)^{k+1}$ range over ${k+1}$-tuples of positive integers that obey the conditions

$$|a_{[i+1,j]}-2(j-i)|\leq C_{A}\left(\sqrt{(j-i)(\log n)}+\log n\right) \tag{6.12}$$

for $1\leq i<j\leq k+1$ as well as

$$a_{[1,k+1]}=l, \tag{6.13}$$

are distinct.

*Proof.* Suppose that $(a_{1},\dots,a_{k+1}),(a^{\prime}_{1},\dots,a^{\prime}_{k+1})$ are two tuples of positive integers that both obey (6.12), (6.13), and such that

$$F_{k+1}(a_{k+1},\dots,a_{1})=F_{k+1}(a^{\prime}_{k+1},\dots,a^{\prime}_{1})\bmod 3^{n}.$$

Applying (1.5) and multiplying by $2^{l}$, we conclude that

$$\sum_{j=1}^{k+1}3^{j-1}2^{l-a_{[1,j]}}=\sum_{j=1}^{k+1}3^{j-1}2^{l-a^{\prime}_{[1,j]}}\bmod 3^{n}. \tag{6.14}$$

From (6.13), the expressions on the left and right sides are natural numbers. Using (6.12), (6.8), and Young’s inequality $C_{A}j^{1/2}\log^{1/2}n\leq\frac{\varepsilon}{2}j+\frac{1}{2\varepsilon}C_{A}^{2}\log n$ for a suitable choice of $\varepsilon>0$, the left-hand side may be bounded for $C_{A}$ large enough by

$$\begin{aligned}\sum_{j=1}^{k+1}3^{j-1}2^{l-a_{[1,j]}}&\ll 2^{l}\sum_{j=1}^{k+1}3^{j}2^{-2j+C_{A}(\sqrt{j\log n}+\log n)}\\ &\ll\exp(-0.99\log 2(C_{A})^{2}\log n)3^{n}\sum_{j=1}^{k+1}\exp\left(-j\log\frac{4}{3}+\log 2C_{A}j^{1/2}\log^{1/2}n+O(C_{A}\log n)\right)\\ &\ll\exp\left(-c(C_{A})^{2}\log n\right)3^{n}\sum_{j=1}^{k+1}\exp(-cj)\\ &\ll n^{-c(C_{A})^{2}}3^{n}\end{aligned}$$

(here we use the fact that $\frac{\log^{2}2}{4\log\frac{4}{3}}\approx 0.4175$ is smaller than $0.99\log 2\approx 0.6862$); in particular, for $n$ large enough, this expression is less than $3^{n}$. Similarly for the right-hand side of (6.14). Thus these two sides are equal as natural numbers, not simply as residue classes modulo $3^{n}$:

$$\sum_{j=1}^{k+1}3^{j-1}2^{l-a_{[1,j]}}=\sum_{j=1}^{k+1}3^{j-1}2^{l-a^{\prime}_{[1,j]}}. \tag{6.15}$$

Dividing by $2^{l}$, we conclude $F_{k+1}(a_{k+1},\dots,a_{1})=F_{k+1}(a^{\prime}_{k+1},\dots,a^{\prime}_{1})$. From Lemma 6.2 we conclude that $(a_{1},\dots,a_{k+1})=(a^{\prime}_{1},\dots,a^{\prime}_{k+1})$, and the claim follows. ∎

In view of the above lemma, we see that for a given choice of $Y_{k+1}\in\mathbb{Z}/3^{n}\mathbb{Z}$, the event

$$(F_{k+1}(\mathbf{a}_{k+1},\dots,\mathbf{a}_{1})=Y_{k+1})\wedge E_{k}\wedge B_{k}\wedge C_{k,l}$$

can only be non-empty for at most one value $(a_{1},\dots,a_{m})$ of the tuple $(\mathbf{a}_{1},\dots,\mathbf{a}_{m})$. By Definition 1.7, such a value is attained with probability $2^{-a_{[1,m]}}=2^{-l}$, which by (6.8) is equal to $n^{O((C_{A})^{2})}3^{-n}$. We can thus bound (6.11) (and hence the left-hand side of (6.10)) by

$$\ll_{A^{\prime}}n^{-2A^{\prime}+O((C_{A})^{2})},$$

and the claim now follows by taking $A^{\prime}$ large enough. This concludes the proof of Proposition 1.14 assuming Proposition 1.17.

## 7. Decay of Fourier coefficients

In this section we establish Proposition 1.17, which when combined with all the implications established in preceding sections will yield Theorem 1.3.

Let $n\geq 1$, let $\xi\in\mathbb{Z}/3^{n}\mathbb{Z}$ be not divisible by $3$, and let $A>0$ be fixed. We will not vary $n$ or $\xi$ in this argument, but it is important that all of our estimates are uniform in these parameters. Without loss of generality we may assume $A$ to be larger than any fixed absolute constant. We let $\chi=\chi_{n,\xi}\colon\mathbb{Z}[\frac{1}{2}]\to\mathbb{C}$ denote the character

$$\chi(x)\coloneqq e^{-2\pi i\xi(x\bmod 3^{n})/3^{n}} \tag{7.1}$$

where $x\mapsto x\bmod 3^{n}$ is the ring homomorphism from $\mathbb{Z}[\frac{1}{2}]$ to $\mathbb{Z}/3^{n}\mathbb{Z}$ (mapping $\frac{1}{2}$ to $\frac{1}{2}\bmod 3^{n}=\frac{3^{n}+1}{2}\bmod 3^{n}$). Note that $\chi$ is a group homomorphism from the additive group $\mathbb{Z}[\frac{1}{2}]$ to the multiplicative group $\mathbb{C}$, which is periodic modulo $3^{n}$, so it also descends to a group homomorphism from $\mathbb{Z}/3^{n}\mathbb{Z}$ to $\mathbb{C}$, which is still defined by the same formula (7.1). From (1.29), our task now reduces[^7] to establishing the following claim.

**Proposition 7.1 (Key Fourier decay estimate).** Let $\chi$ be defined by (7.1), and let $(\mathbf{a}_{1},\dots,\mathbf{a}_{n})\equiv\mathbf{Geom}(2)^{n}$ be $n$ iid copies of the geometric distribution $\mathbf{Geom}(2)$ (as defined in Definition 1.7). Then the quantity

$$S_{\chi}(n)\coloneqq\mathbb{E}\chi(2^{-\mathbf{a}_{1}}+3^{1}2^{-\mathbf{a}_{[1,2]}}+\dots+3^{n-1}2^{-\mathbf{a}_{[1,n]}}) \tag{7.2}$$

obeys the estimate

$$S_{\chi}(n)\ll_{A}n^{-A} \tag{7.3}$$

for any $A>0$, where we use the summation convention $\mathbf{a}_{[i,j]}\coloneqq\mathbf{a}_{i}+\dots+\mathbf{a}_{j}$ from (1.6).

### 7.1. Estimation in terms of white points

To extract some usable cancellation in the expression $S_{\chi}(n)$, we will group the sum on the left-hand side into pairs. For any real $x>0$, let $[x]$ denote the discrete interval

$$[x]\coloneqq\{j\in\mathbb{N}+1:j\leq x\}=\{1,\dots,\lfloor x\rfloor\}.$$

For $j\in[n/2]$, set $\mathbf{b}_{j}\coloneqq\mathbf{a}_{2j-1}+\mathbf{a}_{2j}$, so that

$$2^{-\mathbf{a}_{1}}+3^{1}2^{-\mathbf{a}_{[1,2]}}+\dots+3^{n-1}2^{-\mathbf{a}_{[1,n]}}=\sum_{j\in[n/2]}3^{2j-2}2^{-\mathbf{b}_{[1,j]}}(2^{\mathbf{a}_{2j}}+3)+3^{n-1}2^{-\mathbf{b}_{[1,\lfloor n/2\rfloor]}-\mathbf{a}_{n}}$$

when $n$ is odd, where we extend the summation notation (1.6) to the $\mathbf{b}_{j}$. For $n$ even, the formula is the same except that the final term $3^{n-1}2^{-\mathbf{b}_{[1,\lfloor n/2\rfloor]}-\mathbf{a}_{n}}$ is omitted. Note that the $\mathbf{b}_{1},\dots,\mathbf{b}_{\lfloor n/2\rfloor}$ are jointly independent random variables taking values in $\mathbb{N}+2=\{2,3,4,\dots\}$; they are iid copies of a Pascal (or negative binomial) random variable $\mathbf{Pascal}\equiv\mathbf{NB}(2,\frac{1}{2})$ on $\mathbb{N}+2$, defined by

$$\mathbb{P}(\mathbf{Pascal}=b)=\frac{b-1}{2^{b}}$$

for $b\in\mathbb{N}+2$.

For any $j\in[n/2]$, $\mathbf{a}_{2j}$ is independent of all of the $\mathbf{b}_{1},\dots,\mathbf{b}_{\lfloor n/2\rfloor}$ except for $\mathbf{b}_{j}$. For $n$ odd, $\mathbf{a}_{n}$ is independent of all of the $\mathbf{b}_{j}$. Regardless of whether $n$ is even or odd, once one conditions on all of the $\mathbf{b}_{j}$ to be fixed, the random variables $\mathbf{a}_{2j},j\leq[n/2]$ (as well as $\mathbf{a}_{n}$, if $n$ is odd) are all independent of each other. We conclude that

$$S_{\chi}(n)=\mathbb{E}\left(\prod_{j\in[n/2]}f(3^{2j-2}2^{-\mathbf{b}_{[1,j]}},\mathbf{b}_{j})\right)g(3^{n-1}2^{-\mathbf{b}_{[1,\lfloor n/2\rfloor]}})$$

when $n$ is odd, with the factor $g(2^{-\mathbf{b}_{[1,\lfloor n/2\rfloor]}})$ omitted when $n$ is even, where $f(x,b)$ is the conditional expectation

$$f(x,b)\coloneqq\mathbb{E}\left(\chi(x(2^{\mathbf{a}_{2}}+3))|\mathbf{a}_{1}+\mathbf{a}_{2}=b\right) \tag{7.4}$$

(with $(\mathbf{a}_{1},\mathbf{a}_{2})\equiv\mathbf{Geom}(2)^{2}$) and

$$g(x)\coloneqq\mathbb{E}\chi(x2^{-\mathbf{Geom}(2)}).$$

Clearly $|g(x)|\leq 1$, so by the triangle inequality we can bound

$$|S_{\chi}(n)|\leq\mathbb{E}\prod_{j\in[n/2]}|f(3^{2j-2}2^{-\mathbf{b}_{[1,j]}},\mathbf{b}_{j})| \tag{7.5}$$

regardless of whether $n$ is even or odd.

From (7.4) we certainly have

$$|f(x,b)|\leq 1. \tag{7.6}$$

We now perform an explicit computation to improve upon this estimate for many values of $x$ (of the form $x=3^{2j-2}2^{-l}$) in the case $b=3$, which is the least value of $b\in\mathbb{N}+2$ for which the event $\mathbf{a}_{1}+\mathbf{a}_{2}=b$ does not completely determine $\mathbf{a}_{1}$ or $\mathbf{a}_{2}$. For any $(j,l)\in(\mathbb{N}+1)\times\mathbb{Z}$, we can write

$$\chi(3^{2j-2}2^{-l+1})=e^{-2\pi i\theta(j,l)} \tag{7.7}$$

where $\theta(j,l)=\theta_{n,\xi}(j,l)\in(-1/2,1/2]$ denotes the argument

$$\theta(j,l)\coloneqq\left\{\frac{\xi 3^{2j-2}(2^{-l+1}\bmod 3^{n})}{3^{n}}\right\} \tag{7.8}$$

and $\{\}\colon\mathbb{R}/\mathbb{Z}\to(-1/2,1/2]$ is the signed fractional part function, thus $\{x\}$ denotes the unique element of the coset $x+\mathbb{Z}$ that lies in $(-1/2,1/2]$.

Let $0<\varepsilon<\frac{1}{100}$ be a sufficiently small absolute constant to be chosen later; we will take care to ensure that the implied constants in many of our asymptotic estimates do not depend on $\varepsilon$. Call a point $(j,l)\in[n/2]\times\mathbb{Z}$ *black*[^8] if

$$|\theta(j,l)|\leq\varepsilon, \tag{7.9}$$

and *white* otherwise. We let $B=B_{n,\xi},W=W_{n,\xi}$ denote the black and white points of $[n/2]\times\mathbb{Z}$ respectively, thus we have the partition $[n/2]\times\mathbb{Z}=B\uplus W$.

**Lemma 7.2 (Cancellation for white points).** If $(j,l)$ is white, then

$$|f(3^{2j-2}2^{-l},3)|\leq\exp(-\varepsilon^{3}).$$

*Proof.* If $\mathbf{a}_{1},\mathbf{a}_{2}$ are independent copies of $\mathbf{Geom}(2)$, then after conditioning to the event $\mathbf{a}_{1}+\mathbf{a}_{2}=3$, the pair $(\mathbf{a}_{1},\mathbf{a}_{2})$ is equal to either $(1,2)$ or $(2,1)$, with each pair occuring with (conditional) probability $1/2$. From (7.4) we thus have

$$f(x,3)=\frac{1}{2}\chi(5x)+\frac{1}{2}\chi(7x)=\frac{\chi(5x)}{2}(1+\chi(2x))$$

for any $x$, so that

$$|f(x,3)|=\frac{|1+\chi(2x)|}{2}.$$

We specialise to the case $x\coloneqq 3^{2j-2}2^{-l}$. By (7.7) we have

$$\chi(2x)=e^{-2\pi i\theta(j,\mathbf{b}_{[1,j]})}$$

and hence by elementary trigonometry

$$|f(3^{2j-2}2^{-l},3)|=\cos(\pi\theta(j,l)).$$

By hypothesis we have

$$|\theta(j,l)|>\varepsilon$$

and the claim now follows by Taylor expansion (if $\varepsilon$ is small enough); indeed one can even obtain an upper bound of $\exp(-c\varepsilon^{2})$ for some absolute constant $c>0$ independent of $\varepsilon$. ∎

From the above lemma, (7.6), and the law of total probability, we see that

$$|S_{\chi}(n)|\leq\mathbb{E}\exp(-\varepsilon^{3}\#\{j\in[n/2]:\mathbf{b}_{j}=3,(j,\mathbf{b}_{[1,j]})\in W\}).$$

As we shall see later, we can interpret the $(j,\mathbf{b}_{[1,j]})$ with $\mathbf{b}_{j}=3$ as a two-dimensional renewal process. To establish Proposition 7.1 (and thus Proposition 1.17 and Theorem 1.3), it thus suffices to show the following estimate.

**Proposition 7.3 (Renewal process encounters many white points).**

$$\mathbb{E}\exp(-\varepsilon^{3}\#\{j\in[n/2]:\mathbf{b}_{j}=3,(j,\mathbf{b}_{[1,j]})\in W\})\ll_{A}n^{-A}. \tag{7.10}$$

We remark that this proposition is of a simpler nature to establish than Proposition 7.1 as it is entirely “non-negative”; it does not require the need to capture any cancellation in an oscillating sum, as was the case in Proposition 7.1.

### 7.2. Deterministic structural analysis of black points

The proof of Proposition 7.3 consists of a “deterministic” part, in which we understand the structure of the white set $W$ (or the black set $B$), and a “probabilistic” part, in which we control the random walk $\mathbf{b}_{[1,j]}$ and the events $\mathbf{b}_{j}=3$. We begin with the former task. Define a *triangle* to be a subset $\Delta$ of $(\mathbb{N}+1)\times\mathbb{Z}$ of the form

$$\Delta=\{(j,l):j\geq j_{\Delta};l\leq l_{\Delta};(j-j_{\Delta})\log 9+(l_{\Delta}-l)\log 2\leq s_{\Delta}\} \tag{7.11}$$

for some $(j_{\Delta},l_{\Delta})\in(\mathbb{N}+1)\times\mathbb{Z}$ (which we call the *top left corner* of $\Delta$) and some $s_{\Delta}\geq 0$ (which we call the *size* of $\Delta$); see Figure 2.

**Figure 2.** A triangle $\Delta$, which we have drawn as a solid region rather than as a subset of the discrete lattice $\mathbb{Z}^{2}$.

**Lemma 7.4 (Structure of black set).** The black set $B\subset[n/2]\times\mathbb{Z}$ of points $(j,l)$ with $|\theta(j,l)|\leq\varepsilon$ can be expressed as a disjoint union

$$B=\biguplus_{\Delta\in{\mathcal{T}}}\Delta$$

of triangles $\Delta$, each of which is contained in $[\frac{n}{2}-\frac{1}{10}\log\frac{1}{\varepsilon}]\times\mathbb{Z}$. Furthermore, any two triangles $\Delta,\Delta^{\prime}$ in ${\mathcal{T}}$ are separated by a distance $\geq\frac{1}{10}\log\frac{1}{\varepsilon}$ (using the Euclidean metric on $[n/2]\times\mathbb{Z}\subset\mathbb{R}^{2}$). (See Figure 3.)

**Figure 3.** The black set is a union of triangles, in the strip $[\frac{n}{2}-\frac{1}{10}\log\frac{1}{\varepsilon}]\times\mathbb{Z}$, that are separated from each other by $\gg\log\frac{1}{\varepsilon}$. The red dots depict (a portion of) a renewal process $\mathbf{v}_{1},\mathbf{v}_{[1,2]},\mathbf{v}_{[1,3]}$ that we will encounter later in this section; our main objective will be to establish that this process usually contains a fair number of white points. We remark that the average slope $\frac{16}{4}=4$ of this renewal process will exceed the slope $\frac{\log 9}{\log 2}\approx 3.17$ of the triangle diagonals, so that the process tends to exit a given triangle through its horizontal side. The coordinate $j$ increases in the rightward direction, while the coordinate $l$ increases in the upward direction.

*Proof.* We first observe some simple relations between adjacent values of $\theta$. From (7.8) (or (7.7)) we observe the identity

$$3^{2(j_{*}-j)}2^{(l-l_{*})}\theta(j,l)=\theta(j_{*},l_{*})\bmod\mathbb{Z} \tag{7.12}$$

whenever $j\leq j_{*}$ and $l\geq l_{*}$. Thus for instance

$$\theta(j+1,l)=9\theta(j,l)\bmod\mathbb{Z} \tag{7.13}$$

and

$$\theta(j,l-1)=2\theta(j,l)\bmod\mathbb{Z}. \tag{7.14}$$

Among other things, this implies that

$$\theta(j,l)=\theta(j+1,l)-4\theta(j,l-1)\bmod\mathbb{Z}$$

and hence by the triangle inequality

$$|\theta(j,l)|\leq|\theta(j+1,l)|+4|\theta(j,l-1)|. \tag{7.15}$$

These identities have the following consequences. Call a point $(j,l)\in[n/2]\times\mathbb{Z}$ *weakly black* if

$$|\theta(j,l)|\leq\frac{1}{100}.$$

Clearly any black point is weakly black. We have the following further claims.

- If $(j,l)$ is weakly black, and either $(j+1,l)$ or $(j,l-1)$ is black, then $(j,l)$ is black. (This follows from (7.13) or (7.14) respectively.)

- If $(j+1,l),(j,l-1)$ are weakly black, then $(j,l)$ is also weakly black. (Indeed, from (7.15) we have $|\theta(j,l)|\leq\frac{5}{100}$, and the claim now follows from (7.13) or (7.14).)

- If $(j-1,l)$ and $(j,l-1)$ are weakly black, then $(j,l)$ is also weakly black. (Indeed, from (7.13) we have $|\theta(j,l)|\leq\frac{9}{100}$, and the claim now follows from (7.14).)

Now we begin the proof of the lemma. Suppose $(j,l)\in[n/2]\times\mathbb{Z}$ is black, then by (7.9), (7.8) we have

$$\frac{\xi 3^{2j-2}(2^{-l+1}\bmod 3^{n})}{3^{n}}\in[-\varepsilon,\varepsilon]\bmod\mathbb{Z}$$

and hence

$$\frac{\xi 3^{n-1}(2^{-l+1}\bmod 3^{n})}{3^{n}}\in[-3^{n+1-2j}\varepsilon,3^{n+1-2j}\varepsilon]\bmod\mathbb{Z}.$$

On the other hand, since $\xi$ is not a multiple of $3$, the expression $\frac{\xi 3^{n-1}(2^{-l+1}\bmod 3^{n})}{3^{n}}$ is either equal to $1/3$ or $2/3$ mod $\mathbb{Z}$. We conclude that

$$3^{n+1-2j}\varepsilon\geq\frac{1}{3}, \tag{7.16}$$

so the black points in $[n/2]\times\mathbb{Z}$ actually lie in $[\frac{n}{2}-\frac{1}{10}\log\frac{1}{\varepsilon}]\times\mathbb{Z}$.

Suppose that $(j,l)\in[n/2]\times\mathbb{Z}$ is such that $(j,l^{\prime})$ is black for all $l^{\prime}\geq l$, thus

$$|\theta(j,l^{\prime})|\leq\varepsilon$$

for all $l^{\prime}\geq l$. From (7.14) this implies that

$$\theta(j,l^{\prime})=2\theta(j,l^{\prime}+1)$$

for all $l^{\prime}\geq l$, hence

$$\theta(j,l^{\prime})\leq 2^{l-l^{\prime}}\varepsilon$$

for all $l^{\prime}\geq l$. Repeating the proof of (7.16), one concludes that

$$3^{n+1-2j}2^{l-l^{\prime}}\varepsilon\geq\frac{1}{3},$$

which is absurd for $l^{\prime}$ large enough. Thus it is not possible for $(j,l^{\prime})$ to be black for all $l^{\prime}\geq l$.

Now let $(j,l)\in[n/2]\times\mathbb{Z}$ be black. By the preceding discussion, there exists a unique $l_{*}=l_{*}(j,l)\geq l$ such that $(j,l^{\prime})$ is black for all $l\leq l^{\prime}\leq l_{*}$, but such that $(j,l_{*}+1)$ is white. Now let $j_{*}=j_{*}(j,l)\leq j$ be the unique positive integer such that $(j^{\prime},l_{*})$ is black for all $j_{*}\leq j^{\prime}\leq j$, but such that either $j_{*}=1$ or $(j_{*}-1,l_{*})$ is white. Informally, $(j_{*},l_{*})$ is obtained from $(j,l)$ by first moving upwards as far as one can go in $B$, then moving leftwards as far as one can go in $B$; see Figure 4. As one should expect from glancing at this figure (or Figure 3), $(j_{*},l_{*})$ should be the top left corner of the triangle containing $(j,l)$, and the arguments below are intended to support this claim.

By construction, $(j_{*},l_{*})$ is black, thus by (7.9) we have

$$|\theta(j_{*},l_{*})|=\varepsilon\exp(-s_{*}) \tag{7.17}$$

for some $s_{*}\geq 0$. From (7.12) this implies in particular that

$$|\theta(j^{\prime},l^{\prime})|\leq\varepsilon\exp(-s_{*}+(j^{\prime}-j_{*})\log 9+(l_{*}-l^{\prime})\log 2) \tag{7.18}$$

whenever $j^{\prime}\geq j_{*},l^{\prime}\geq l_{*}$, with equality whenever the right-hand side is strictly less than $1/2$.

Let $\Delta_{*}$ denote the triangle with top left corner $(j_{*},l_{*})$ and size $s_{*}$. If $(j^{\prime},l^{\prime})\in\Delta_{*}$, then by (7.18) we have

$$|\theta(j^{\prime},l^{\prime})|\leq 3^{2(j^{\prime}-j_{*})}2^{(l_{*}-l^{\prime})}\varepsilon\exp(-s_{*})\leq\varepsilon$$

and hence every element of $\Delta_{*}$ is black (and thus lies in $[\frac{n}{2}-c\log\frac{1}{\varepsilon}]\times\mathbb{Z}$).

Next, we make the following claim:

- Every point $(j^{\prime},l^{\prime})\in[n/2]\times\mathbb{Z}$ that lies outside of $\Delta_{*}$, but is at a distance of at most $\frac{1}{10}\log\frac{1}{\varepsilon}$ to $\Delta_{*}$, is white.

To verify Claim (\*), we divide into three cases (see Figure 4):

**Figure 4.** The proof of Lemma 7.4. The points connecting $(j,l)$ to $(j,l_{*})$, and from $(j,l_{*})$ to $(j_{*},l_{*})$, are known to be black, while the points $(j,l_{*}+1),(j_{*}-1,l_{*})$ are known to be white. The point $(j^{\prime},l^{\prime})$ can be in various locations, as illustrated by the red dots here. From (7.18) one can obtain that every point in the dashed triangle $\Delta_{*}$ is black (and every point in the Case 1 region is weakly black), which can treat the Case 1 locations of $(j^{\prime},l^{\prime})$ (and also forces $(j,l)$ to lie inside $\Delta_{*}$). In Case 2, $(j^{\prime},l^{\prime})$ can be to the right or left of $(j,l_{*}+1)$, but in either case one can show that if $(j^{\prime},l^{\prime})$ is black, then $(j^{\prime},l_{*}+1)$ (displayed here in blue) is weakly black and hence $(j,l_{*}+1)$ is weakly black and in fact black, a contradiction. Similarly, in Case 3, $(j^{\prime},l^{\prime})$ can be above or below $(j_{*}-1,l_{*})$, but in either case one can show that if $(j^{\prime},l^{\prime})$ is black, then so $(j_{*}-1,l^{\prime})$ (displayed here in green) is weakly black and hence $(j_{*}-1,l_{*})$ is weakly black and in fact black, again giving a contradiction.

Case 1: $j^{\prime}\geq j_{*},l^{\prime}\leq l_{*}$. In this case we have from (7.11) that

$$s_{*}<(j^{\prime}-j_{*})\log 9+(l_{*}-l^{\prime})\log 2\leq s_{*}+\frac{\log 9+\log 2}{10}\log\frac{1}{\varepsilon}$$

and hence

$$\varepsilon\exp(-s_{*}+(j^{\prime}-j_{*})\log 9+(l_{*}-l^{\prime})\log 2)\varepsilon^{1-\frac{\log 9+\log 2}{10}}<\frac{1}{2}.$$

Applying the equality case of (7.18), we conclude that

$$\theta=\varepsilon\exp(-s_{*}+(j^{\prime}-j_{*})\log 9+(l_{*}-l^{\prime})\log 2)\varepsilon^{1-\frac{\log 9+\log 2}{10}}>\varepsilon$$

and thus $(j^{\prime},l^{\prime})$ is white as claimed.

Case 2: $j^{\prime}\geq j_{*},l^{\prime}>l_{*}$. In this case we have from (7.11) that

$$0<(l^{\prime}-l_{*})\log 2\leq\frac{\log 2}{10}\log\frac{1}{\varepsilon} \tag{7.19}$$

and

$$(j^{\prime}-j_{*})\log 9\leq s_{*}+\frac{\log 9}{10}\log\frac{1}{\varepsilon} \tag{7.20}$$

(say). Suppose for contradiction that $(j^{\prime},l^{\prime})$ was black, thus

$$|\theta(j^{\prime},l^{\prime})|\leq\varepsilon.$$

From (7.19) and (7.12) (or (7.14)) this implies that

$$|\theta(j^{\prime},l_{*}+1)|\leq\varepsilon^{1-\frac{\log 2}{10}},$$

so in particular $(j^{\prime},l_{*}+1)$ is weakly black.

If $j^{\prime}\geq j$, then from (7.18), (7.20) we also have

$$|\theta(j^{\prime}-1,l_{*})|\leq\varepsilon^{1-\frac{\log 9}{10}}, \tag{7.21}$$

thus $(j^{\prime}-1,l_{*})$ is weakly black. Applying claim (ii) and the fact that $(j^{\prime},l_{*}+1)$ is weakly black, we conclude that $(j^{\prime}-1,l_{*}+1)$ is weakly black. Iterating this argument, we conclude that $(j^{\prime\prime},l_{*}+1)$ is weakly black for all $j_{*}\leq j^{\prime\prime}\leq j^{\prime}$. In particular, $(j,l_{*}+1)$ is weakly black; since $(j,l_{*})$ is black by construction of $l_{*}$, we conclude from Claim (i) that $(j,l_{*}+1)$ is black. But this contradicts the construction of $l_{*}$.

Now suppose that $j^{\prime}<j$. From construction of $l_{*},j_{*}$ we see that $(j^{\prime}+1,l_{*})$ is black, hence weakly black; since $(j^{\prime},l_{*}+1)$ is weakly black, we conclude from Claim (iii) that $(j^{\prime}+1,l_{*}+1)$ is weakly black. Iterating this argument we conclude that $(j^{\prime\prime},l_{*}+1)$ is weakly black for all $j^{\prime}\leq j^{\prime\prime}\leq j$, thus in particular $(j,l_{*}+1)$ is weakly black, and we obtain a contradiction as before.

Case 3: $j^{\prime}<j_{*}$. Clearly this implies $j_{*}>1$; also, from (7.11) we have

$$-\frac{\log 2}{10}\log\frac{1}{\varepsilon}\leq(l_{*}-l^{\prime})\log 2\leq s_{*}+\frac{\log 2}{10}\log\frac{1}{\varepsilon} \tag{7.22}$$

and

$$0<(j_{*}-j^{\prime})\log 9\leq\frac{\log 9}{10}\log\frac{1}{\varepsilon}. \tag{7.23}$$

Suppose for contradiction that $(j^{\prime},l^{\prime})$ was black, thus

$$|\theta(j^{\prime},l^{\prime})|\leq\varepsilon.$$

From (7.23) and (7.12) (or (7.13)) we thus have

$$|\theta(j_{*}-1,l^{\prime})|\leq\varepsilon^{1-\frac{\log 9}{10}}. \tag{7.24}$$

If $l^{\prime}\geq l_{*}$, then from (7.22), (7.12) we then have

$$|\theta(j_{*}-1,l_{*})|\leq\varepsilon^{1-\frac{\log 9+\log 2}{10}},$$

so $(j_{*}-1,l_{*})$ is weakly black. By construction of $j_{*}$, $(j_{*},l_{*})$ is black, hence by Claim (i) $(j_{*}-1,l_{*})$ is black, contradicting the construction of $j_{*}$.

Now suppose that $l^{\prime}<l_{*}$. From (7.24), $(j_{*}-1,l^{\prime})$ is weakly black. On the other hand, from (7.22), (7.18) that

$$|\theta(j_{*},l^{\prime}+1)|\leq\varepsilon^{1-\frac{\log 2}{10}}$$

so $(j_{*},l^{\prime}+1)$ is also weakly black. By Claim (ii), this implies that $(j_{*}-1,l^{\prime}+1)$ is weakly black. Iterating this argument we see that $(j_{*}-1,l^{\prime\prime})$ is weakly black for all $l^{\prime}\leq l^{\prime\prime}\leq l_{*}$, hence $(j_{*}-1,l_{*})$ is weakly black and we can obtain a contradiction as before. This concludes the treatment of Case 3 of Claim (\*).

We have now verified Claim (\*) in all cases. From this claim and the construction $(j_{*},l_{*})$ from $(j,l)$, we now see that $(j,l)$ must lie in $\Delta_{*}$; indeed, if $(j,l_{*})$ was outside of $\Delta_{*}$ then one of the (necessarily black) points between $(j_{*},l_{*})$ and $(j,l_{*})$ would violate Case 1 of Claim (\*), and similarly if $(j,l_{*})$ was in $\Delta_{*}$ but $(j,l)$ was outside $\Delta_{*}$ then one of the (necessarily black points) between $(j,l_{*})$ and $(j,l)$ would again violate Case 1 of Claim (\*); see Figure 4. Furthermore, for any $(j^{\prime},l^{\prime})\in\Delta_{*}$, that $l_{*}(j^{\prime},l^{\prime})=l_{*}$ and $j_{*}(j^{\prime},l^{\prime})=j_{*}$. In other words, we have

$$\Delta_{*}=\{(j^{\prime},l^{\prime})\in B:l_{*}(j^{\prime},l^{\prime})=l_{*};j_{*}(j^{\prime},l^{\prime})=j_{*}\},$$

and so the triangles $\Delta_{*}$ form a partition of $B$. By the preceding arguments we see that these triangles lie in $[\frac{n}{2}-\frac{1}{10}\log\frac{1}{\varepsilon}]\times\mathbb{Z}$ and are separated from each other by at least $\frac{1}{10}\log\frac{1}{\varepsilon}$. This proves the lemma. ∎

**Remark 7.5.** One can say a little bit more about the structure of the black set $B$; for instance, from Euler’s theorem we see that $B$ is periodic with respect to the vertical shift $(0,2\times 3^{n-1})$ (cf. Lemma 1.12), and one could use Baker’s theorem [2] that (among other things) establishes a Diophantine property of $\frac{\log 3}{\log 2}$ in order to obtain some further control on $B$. However, we will not exploit any further structure of the black set in our arguments beyond what is provided by Lemma 7.4.

### 7.3. Formulation in terms of holding time

We now return to the probabilistic portion of the proof of Proposition 7.3. Currently we have a finite sequence $\mathbf{b}_{1},\dots,\mathbf{b}_{\lfloor n/2\rfloor}$ of random variables that are iid copies of the sum $\mathbf{a}_{1}+\mathbf{a}_{2}$ of two independent copies $\mathbf{a}_{1},\mathbf{a}_{2}$ of $\mathbf{Geom}(2)$. We may extend this sequence to an infinite sequence $\mathbf{b}_{1},\mathbf{b}_{2},\mathbf{b}_{3},\dots$ of iid copies of $\mathbf{a}_{1}+\mathbf{a}_{2}$. Recalling from definition that $W$ is a subset of $[n/2]\times\mathbb{Z}$, the point $(j,\mathbf{b}_{[1,j]})$ can only lie in $W$ when $j\in[n/2]$. Thus the left-hand side of (7.10) can then be written as

$$\mathbb{E}\exp(-\varepsilon^{3}\#\{j\in\mathbb{N}+1:\mathbf{b}_{j}=3,(j,\mathbf{b}_{[1,j]})\in W\}).$$

We now describe the random set $\{(j,\mathbf{b}_{[1,j]}):j\in\mathbb{N}+1,\mathbf{b}_{j}=3\}$ as[^9] a two-dimensional renewal process (a special case of a *renewal-reward process*). Since the events $\mathbf{b}_{j}=3$ are independent and each occur with probability

$$\mathbb{P}(\mathbf{b}_{j}=3)=\mathbb{P}(\mathbf{Pascal}=3)=\frac{1}{4}>0, \tag{7.25}$$

we see that almost surely one has $\mathbf{b}_{j}=3$ for at least one $j\in\mathbb{N}$. Define the *two-dimensional holding time* $\mathbf{Hold}\in(\mathbb{N}+1)\times(\mathbb{N}+2)$ to be the random shift $(\mathbf{j},\mathbf{b}_{[1,\mathbf{j}]})$, where $\mathbf{j}$ is the least positive integer for which $\mathbf{b}_{\mathbf{j}}=3$; this random variable is almost surely well defined. Note from (7.25) that the first component $\mathbf{j}$ of $\mathbf{Hold}$ has the distribution $\mathbf{j}\equiv\mathbf{Geom}(4)$. A little thought then reveals that the random set

$$\{(j,\mathbf{b}_{[1,j]}):j\in\mathbb{N}+1,\mathbf{b}_{j}=3\} \tag{7.26}$$

has the same distribution as the random set

$$\{\mathbf{v}_{1},\mathbf{v}_{[1,2]},\mathbf{v}_{[1,3]},\dots\}, \tag{7.27}$$

where $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ are iid copies of $\mathbf{Hold}$, and we extend the summation notation (1.6) to the $\mathbf{v}_{j}$, thus for instance $\mathbf{v}_{[1,k]}\coloneqq\mathbf{v}_{1}+\dots+\mathbf{v}_{k}$. In particular, we have

$$\#\{j\in\mathbb{N}+1:\mathbf{b}_{j}=3,(j,\mathbf{b}_{[1,j]})\in W\}\equiv\#\{k\in\mathbb{N}+1:\mathbf{v}_{[1,k]}\in W\},$$

and so we can write the left-hand side of (7.10) as

$$\mathbb{E}\prod_{k\in\mathbb{N}+1}\exp(-\varepsilon^{3}1_{W}(\mathbf{v}_{[1,k]})); \tag{7.28}$$

note that all but finitely many of the terms in this product are equal to $1$.

We now pause our analysis of (7.10), (7.28) to record some basic properties about the distribution of $\mathbf{Hold}$.

**Lemma 7.6 (Basic properties of holding time).** The random variable $\mathbf{Hold}$ has exponential tail (in the sense of (2.3)), is not supported in any coset of any proper subgroup of $\mathbb{Z}^{2}$, and has mean $(4,16)$. In particular, the conclusion of Lemma 2.2 holds for $\mathbf{Hold}$ with $\vec{\mu}=(4,16)$.

*Proof.* From the definition of $\mathbf{Hold}$ and (7.25), we see that $\mathbf{Hold}$ is equal to $(1,3)$ with probability $1/4$, and on the remaining event of probability $3/4$, it has the distribution of $(1,\mathbf{Pascal}^{\prime})+\mathbf{Hold}^{\prime}$, where $\mathbf{Pascal}^{\prime}$ is a copy of $\mathbf{Pascal}$ that is conditioned to the event $\mathbf{Pascal}\neq 3$, so that

$$\mathbb{P}(\mathbf{Pascal}^{\prime}=b)=\frac{4}{3}\frac{b-1}{2^{b}} \tag{7.29}$$

for $b\in\mathbb{N}+2\backslash\{3\}$, and $\mathbf{Hold}^{\prime}$ is a copy of $\mathbf{Hold}$ that is independent of $\mathbf{Pascal}^{\prime}$. Thus $\mathbf{Hold}$ has the distribution of $(1,3)+(1,\mathbf{b}^{\prime}_{1})+\dots+(1,\mathbf{b}^{\prime}_{\mathbf{j}-1})$, where $\mathbf{b}^{\prime}_{1},\mathbf{b}^{\prime}_{2},\dots$ are iid copies of $\mathbf{Pascal}^{\prime}$ and $\mathbf{j}\equiv\mathbf{Geom}(4)$ is independent of the $\mathbf{b}^{\prime}_{j}$. In particular, for any $k=(k_{1},k_{2})\in\mathbb{R}^{2}$, one has from monotone convergence that

$$\mathbb{E}\exp(\mathbf{Hold}\cdot k)=\sum_{j\in\mathbb{N}}\frac{1}{4}\left(\frac{3}{4}\right)^{j-1}\exp\left((1,3)\cdot k\right)\left(\mathbb{E}\exp((1,\mathbf{Pascal}^{\prime})\cdot k)\right)^{j}. \tag{7.30}$$

From (7.29) and dominated convergence, we have $\mathbb{E}\exp((1,\mathbf{Pascal}^{\prime})\cdot k)<\frac{4}{3}$ for $k$ sufficiently close to $0$, which by (7.30) implies that $\mathbb{E}\exp(\mathbf{Hold}\cdot k)<\infty$ for $k$ sufficiently close to zero. This gives the exponential tail property by Markov’s inequality.

Since $\mathbf{Hold}$ attains the value $(1,3)+(1,b)$ for any $b\in\mathbb{N}+2\backslash\{3\}$ with positive probability, as well as attaining $(1,3)$ with positive probability, we see that the support of $\mathbf{Hold}$ is not supported in any coset of any proper subgroup of $\mathbb{Z}^{2}$. Finally, from the description of $\mathbf{Hold}$ at the start of this proof we have

$$\mathbb{E}\mathbf{Hold}=\frac{1}{4}(1,3)+\frac{3}{4}\left((1,\mathbb{E}\mathbf{Pascal}^{\prime})+\mathbb{E}\mathbf{Hold}\right);$$

also, from the definition of $\mathbf{Pascal}^{\prime}$ we have

$$\mathbb{E}\mathbf{Pascal}=\frac{1}{4}3+\frac{3}{4}\mathbb{E}\mathbf{Pascal}^{\prime}.$$

We conclude that

$$\mathbb{E}\mathbf{Hold}=(1,\mathbb{E}\mathbf{Pascal})+\frac{3}{4}\mathbb{E}\mathbf{Hold};$$

since $\mathbb{E}\mathbf{Pascal}=2\mathbb{E}\mathbf{Geom}(2)=4$, we thus have $\mathbb{E}\mathbf{Hold}=(4,16)$ as required. ∎

The following lemma allows us to control the distribution of first passage locations of renewal processes with holding times $\equiv\mathbf{Hold}$, which will be important for us as it lets us understand how such renewal processes exit a given triangle $\Delta$:

**Lemma 7.7 (Distribution of first passage location).** Let $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ be iid copies of $\mathbf{Hold}$, and write $\mathbf{v}_{k}=(\mathbf{j}_{k},\mathbf{l}_{k})$. Let $s\in\mathbb{N}$, and define the first passage time $\mathbf{k}$ to be the least positive integer such that $\mathbf{l}_{[1,k]}>s$. Then for any $j,l\in\mathbb{N}$ with $l>s$, one has

$$\mathbb{P}(\mathbf{v}_{[1,\mathbf{k}]}=(j,l))\ll\frac{e^{-c(l-s)}}{(1+s)^{1/2}}G_{1+s}\left(c\left(j-\frac{s}{4}\right)\right),$$

where $G_{1+s}(x)=\exp(-\frac{|x|^{2}}{1+s})+\exp(-|x|)$ was the function defined in (2.2).

Informally, this lemma asserts that as a rough first approximation one has

$$\mathbf{v}_{[1,\mathbf{k}]}\approx\mathbf{Unif}\left(\left\{(j,l):j=\frac{s}{4}+O((1+s)^{1/2});s<l\leq s+O(1)\right\}\right). \tag{7.31}$$

*Proof.* Note that by construction of $\mathbf{k}$ one has $\mathbf{l}_{[1,\mathbf{k}]}-\mathbf{l}_{\mathbf{k}}\leq s$, so that $\mathbf{l}_{\mathbf{k}}\geq\mathbf{l}_{[1,\mathbf{k}]}-s$. From the union bound, we therefore have

$$\mathbb{P}(\mathbf{v}_{[1,\mathbf{k}]}=(j,l))\leq\sum_{k\in\mathbb{N}+1}\mathbb{P}((\mathbf{v}_{[1,k]}=(j,l))\wedge(\mathbf{l}_{k}\geq l-s));$$

since $\mathbf{v}_{k}$ has the exponential tail and is independent of $\mathbf{v}_{1},\dots,\mathbf{v}_{k-1}$, we thus have

$$\mathbb{P}(\mathbf{v}_{[1,\mathbf{k}]}=(j,l))\ll\sum_{k\in\mathbb{N}+1}\sum_{l_{k}\geq l-s}\sum_{j_{k}\in\mathbb{N}+1}e^{-c(j_{k}+l_{k})}\mathbb{P}(\mathbf{v}_{[1,k-1]}=(j-j_{k},l-l_{k})).$$

Writing $l_{k}=l-s+l^{\prime}_{k}$, we then have

$$\begin{aligned}\mathbb{P}(\mathbf{v}_{[1,\mathbf{k}]}=(j,l))&\ll e^{-c(l-s)}\sum_{k\in\mathbb{N}+1}\sum_{l^{\prime}_{k}\in\mathbb{N}}\sum_{j_{k}\in\mathbb{N}+1}\\ &\quad\quad\quad e^{-c(j_{k}+l^{\prime}_{k})}\mathbb{P}(\mathbf{v}_{[1,k-1]}=(j-j_{k},s-l^{\prime}_{k})).\end{aligned}$$

We can restrict to the region $l^{\prime}_{k}\leq s$, since the summand vanishes otherwise. It now suffices to show that

$$\begin{split}&\sum_{k\in\mathbb{N}+1}\sum_{0\leq l_{k}^{\prime}\leq s}\sum_{j_{k}\in\mathbb{N}+1}e^{-c(j_{k}+l^{\prime}_{k})}\mathbb{P}\left(\mathbf{v}_{[1,k-1]}=(j-j_{k},s-l^{\prime}_{k})\right)\\
&\quad\ll(1+s)^{-1/2}G_{1+s}\left(c(j-\frac{s}{4})\right).\end{split} \tag{7.32}$$

This is in turn implied by

$$\begin{split}&\sum_{k\in\mathbb{N}+1}\sum_{0\leq l_{k}^{\prime}\leq s}e^{-cl^{\prime}_{k}}\mathbb{P}(\mathbf{v}_{[1,k-1]}=(j^{\prime},s-l^{\prime}_{k}))\\
&\quad\ll(1+s)^{-1/2}G_{1+s}\left(c(j^{\prime}-\frac{s}{4})\right)\end{split} \tag{7.33}$$

for all $j^{\prime}\in\mathbb{Z}$, since (7.32) then follows by replacing $j^{\prime}$ by $j-j_{k}$, multiplying by $\exp(-cj_{k})$, and summing in $j_{k}$ (and adjusting the constants $c$ appropriately). In a similar vein, it suffices to show that

$$\sum_{k\in\mathbb{N}+1}\mathbb{P}(\mathbf{v}_{[1,k-1]}=(j^{\prime},s^{\prime}))\ll(1+s^{\prime})^{-1/2}G_{1+s^{\prime}}\left(c(j^{\prime}-\frac{s^{\prime}}{4})\right)$$

for all $s^{\prime}\in\mathbb{N}$, since (7.33) follows after setting $s^{\prime}=s-l^{\prime}_{k}$, multiplying by $\exp(-cl^{\prime}_{k})$, and summing in $l^{\prime}_{k}$ (splitting into the regions $l^{\prime}_{k}\leq s/2$ and $l^{\prime}_{k}>s/2$ if desired to simplify the calculations).

From Lemma 7.6 and Lemma 2.2 one has

$$\mathbb{P}(\mathbf{v}_{[1,k-1]}=(j^{\prime},s^{\prime}))\ll k^{-1}G_{k-1}\left(c((j^{\prime},s^{\prime})-(k-1)(4,16))\right),$$

and the claim now follows from summing in $k$ and a routine calculation (splitting for instance into the regions $16(k-1)\in[s^{\prime}/2,2s^{\prime}]$, $16(k-1)<s^{\prime}/2$, and $16(k-1)>2s^{\prime}$). ∎

### 7.4. Recursively controlling a maximal expression

We return to the study of the left-hand side of (7.10), which we have expressed as (7.28). For any $(j,l)\in\mathbb{N}+1\times\mathbb{Z}$, let $Q(j,l)$ denote the quantity

$$Q(j,l)\coloneqq\mathbb{E}\prod_{k\in\mathbb{N}}\exp(-\varepsilon^{3}1_{W}((j,l)+\mathbf{v}_{[1,k]})) \tag{7.34}$$

then we have the recursive formula

$$Q(j,l)=\exp(-\varepsilon^{3}1_{W}(j,l))\mathbb{E}Q((j,l)+\mathbf{Hold}). \tag{7.35}$$

Observe that for each $(j,l)\in\mathbb{N}+1\times\mathbb{Z}$, we have the conditional expectation

$$\mathbb{E}\left(\prod_{k\in\mathbb{N}+1}\exp(-\varepsilon^{3}1_{W}(\mathbf{v}_{[1,k]}))|\mathbf{v}_{1}=(j,l)\right)=Q(j,l)$$

since after conditioning on $\mathbf{v}_{1}=(j,l)$ then the $\mathbf{v}_{[1,k]}$ have the same distribution as $(j,l)+\mathbf{v}^{\prime}_{[1,k-1]}$ where $\mathbf{v}^{\prime}_{1},\mathbf{v}^{\prime}_{2},\dots$ is another sequence of iid copies of $\mathbf{Hold}$. Since $\mathbf{v}_{1}$ has the distribution of $\mathbf{Hold}$, we conclude from the law of total probability that

$$\mathbb{E}\prod_{k\in\mathbb{N}+1}\exp(-\varepsilon^{3}1_{W}(\mathbf{v}_{[1,k]}))=\mathbb{E}Q(\mathbf{Hold}).$$

From (7.28) we thus see that we can rewrite the desired estimate (7.10) as

$$\mathbb{E}Q(\mathbf{Hold})\ll_{A}n^{-A}. \tag{7.36}$$

One can think of $Q(j,l)$ as a quantity controlling how often one encounters white points when one walks along a two-dimensional renewal process $(j,l),(j,l)+\mathbf{v}_{1},(j,l)+\mathbf{v}_{[1,2]},\dots$ starting at $(j,l)$ with holding times given by iid copies of $\mathbf{Hold}$. The smaller this quantity is, the more white points one is likely to encounter. The main difficulty is thus to ensure that this renewal process is usually not trapped within the black triangles $\Delta$ from Lemma 7.4; as it turns out (and as may be evident from an inspection of Figure 3), the large triangles will be the most troublesome to handle (as they are so large compared to the narrow band of white points surrounding them that are provided by Lemma 7.4).

Suppose that we can prove a bound of the form

$$Q(j,l)\ll_{A}\max(\lfloor n/2\rfloor-j,1)^{-A} \tag{7.37}$$

for all $(j,l)\in(\mathbb{N}+1)\times\mathbb{Z}$; this is trivial for $j\geq n/2$ but becomes increasingly non-trivial for smaller values of $j$. Then

$$Q(\mathbf{Hold})\ll_{A}\max(\lfloor n/2\rfloor-\mathbf{j},1)^{-A}\ll_{A}n^{-A}\mathbf{j}^{A}$$

where $\mathbf{j}\equiv\mathbf{Geom}(4)$ is the first component of $\mathbf{Hold}$. As $\mathbf{Geom}(4)$ has exponential tail, we conclude (7.36) and hence Proposition 7.3, which then implies Propositions 7.1, 1.17 and Theorem 1.3.

It remains to prove (7.37). Roughly speaking, we will accomplish this by a downwards induction on $j$, or more precisely, by an upwards induction on a quantity $m$, which is morally equivalent to $\lfloor n/2\rfloor-j$. To make this more precise, it is convenient to introduce the quantities $Q_{m}$ for any $m\in[n/2]$ by the formula

$$Q_{m}\coloneqq\sup_{(j,l)\in(\mathbb{N}+1)\times\mathbb{Z}:j\geq\lfloor n/2\rfloor-m}\max(\lfloor n/2\rfloor-j,1)^{A}Q(j,l). \tag{7.38}$$

Clearly we have

$$Q_{m}\leq m^{A}, \tag{7.39}$$

since $Q(j,l)\leq 1$ for all $j,l$; this bound can be thought of as supplying the “base case” for our induction). We trivially have $Q_{m}\geq Q_{m-1}$ for any $1\leq m\leq n/2$. We will shortly establish the opposite inequality:

**Proposition 7.8 (Monotonicity).** We have

$$Q_{m}\leq Q_{m-1} \tag{7.40}$$

whenever $C_{A,\varepsilon}\leq m\leq n/2$ for some sufficiently large $C_{A,\varepsilon}$ depending on $A,\varepsilon$.

Assuming Proposition 7.8, we conclude from (7.39) and a (forwards) induction on $m$ that $Q_{m}\leq C_{A,\varepsilon}^{A}\ll_{A}1$ for all $1\leq m\leq n/2$, which gives (7.37). This in turn implies Proposition 7.3, and hence Proposition 7.1, Proposition 1.17, and Theorem 1.3.

It remains to establish Proposition (7.8). Let $C_{A,\varepsilon}\leq m\leq n/2$ for some sufficiently large $C_{A,\varepsilon}$. It suffices to show that

$$Q(j,l)\leq m^{-A}Q_{m-1} \tag{7.41}$$

whenever $j=\lfloor n/2\rfloor-m$ and $l\in\mathbb{Z}$. Note from (7.38) that we immediately obtain $Q(j,l)\leq m^{-A}Q_{m}$, but to be able to use $Q_{m-1}$ instead of $Q_{m}$ we will apply (7.35) at least once, in order to estimate $Q(j,l)$ in terms of other values $Q(j^{\prime},l^{\prime})$ of $Q$ with $j^{\prime}>j$. This causes a degradation in the $m^{-A}$ term, even when $m$ is large; to overcome this loss we need to ensure that (with high probability) the two-dimensional renewal process visits a sufficient number of white points before we use $Q_{m-1}$ to bound the resulting expression. This is of course consistent with the interpretation of (7.10) as an assertion that the renewal process encounters plenty of white points.

We divide the proof of (7.41) into three cases. Let ${\mathcal{T}}$ be the family of triangles from Lemma 7.4.

Case 1: $(j,l)\in W$. This is the easiest case, as one can immediately get a gain from the white point $(j,l)$. From (7.35) we have

$$Q(j,l)=\exp(-\varepsilon^{3})\mathbb{E}Q((j,l)+\mathbf{Hold}).$$

For any $(j^{\prime},l^{\prime})\in(\mathbb{N}+1)\times\mathbb{Z}$, we have from (7.38) (applied with $m$ replaced by $m-1$) that

$$Q((j,l)+(j^{\prime},l^{\prime}))\leq\max(\lfloor n/2\rfloor-j-j^{\prime},1)^{-A}Q_{m-1}=\max(m-j^{\prime},1)^{-A}Q_{m-1}$$

since $j+j^{\prime}\geq j+1=\lfloor n/2\rfloor-(m-1)$. Replacing $(j^{\prime},l^{\prime})$ by $\mathbf{Hold}$ (so that $j^{\prime}$ has the distribution of $\mathbf{Geom}(4)$) and taking expectations, we conclude that

$$Q(j,l)\leq\exp(-\varepsilon^{3})Q_{m-1}\mathbb{E}\max(m-\mathbf{Geom}(4),1)^{-A}.$$

We can bound

$$\max(m-r,1)^{-1}\leq m^{-1}\exp\left(O\left(\frac{r\log m}{m}\right)\right) \tag{7.42}$$

for any $r\in\mathbb{N}+1$; indeed this bound is trivial for $r\geq m$, and for $r<m$ one can use the concave nature of $x\mapsto\log(1-x)$ for $0<x<1$ to conclude that

$$\frac{\log\left(1-\frac{r}{m}\right)}{r/m}\geq\frac{\log\left(1-\frac{m-1}{m}\right)}{(m-1)/m}$$

which rearranges to give the stated bound. Replacing $r$ by $\mathbf{Geom}(4)$ and raising to the $A^{\mathrm{th}}$ power, we obtain

$$Q(j,l)\leq\exp(-\varepsilon^{3})m^{-A}Q_{m-1}\mathbb{E}\exp\left(O\left(\frac{A\log m}{m}\mathbf{Geom}(4)\right)\right).$$

For $m$ large enough depending on $A,\varepsilon$, we then have

$$Q(j,l)\leq\exp(-\varepsilon^{3}/2)m^{-A}Q_{m-1} \tag{7.43}$$

which gives (7.41) in this case (with some room to spare).

Case 2: $(j,l)\in\Delta$ for some triangle $\Delta\in{\mathcal{T}}$, and $l\geq l_{\Delta}-\frac{m}{\log^{2}m}$. This case is slightly harder than the preceding one, as one has to walk randomly through the triangle $\Delta$ before one has a good chance to encounter a white point, but because this portion of the walk is relatively short, the degradation of the weight $m^{-A}$ during this portion will be negligible.

We turn to the details. Set $s\coloneqq l_{\Delta}-l$, thus $0\leq s\leq\frac{m}{\log^{2}m}$. Let $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ be iid copies of $\mathbf{Hold}$, write $\mathbf{v}_{k}=(\mathbf{j}_{k},\mathbf{l}_{k})$ for each $k$ with the usual summation notations (1.6), and define the first passage time $\mathbf{k}\in\mathbb{N}+1$ to be the least positive integer such that

$$\mathbf{l}_{[1,\mathbf{k}]}>s. \tag{7.44}$$

This is a finite random variable since the $\mathbf{l}_{k}$ are all positive integers. Heuristially, $\mathbf{k}$ represents the time in which the sequence first exits the triangle $\Delta$, assuming that this exit occurs on the top edge of the triangle. It is in principle possible for the sequence to instead exit $\Delta$ through the hypotenuse of the triangle, in which case $\mathbf{k}$ will be somewhat larger than the first exit time; however, as we shall see below, the Chernoff bound in Lemma 7.7 can be used to show that the former scenario will occur with probability $\gg 1$, which will be sufficient for the purposes of establishing (7.41) in this case.

By iterating (7.35) appropriately (or using (7.34)), we have the identity

$$Q(j,l)=\mathbb{E}\left[\exp\left(-\varepsilon^{3}\sum_{i=0}^{\mathbf{k}-1}1_{W}((j,l)+\mathbf{v}_{[1,i]})\right)Q((j,l)+\mathbf{v}_{[1,\mathbf{k}]})\right] \tag{7.45}$$

and hence by (7.38)

$$Q(j,l)\leq Q_{m-1}\mathbb{E}\left[\exp\left(-\frac{\varepsilon^{3}}{2}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}]})\right)\max(m-\mathbf{j}_{[1,\mathbf{k}]},1)^{-A}\right]$$

which by (7.42) gives

$$Q(j,l)\leq m^{-A}Q_{m-1}\mathbb{E}\exp\left(-\frac{\varepsilon^{3}}{2}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}]})\right)\exp\left(O\left(\frac{A\log m}{m}\mathbf{j}_{[1,\mathbf{k}]}\right)\right).$$

To prove (7.41) in this case, it thus suffices to show that

$$\mathbb{E}\exp\left(-\frac{\varepsilon^{3}}{2}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}]})\right)\exp\left(O\left(\frac{A\log m}{m}\mathbf{j}_{[1,\mathbf{k}]}\right)\right)\leq 1. \tag{7.46}$$

Since $\exp(-\varepsilon^{3}/2)\leq 1-\varepsilon^{3}/4$, we can upper bound the left-hand side by

$$\mathbb{E}\exp\left(O\left(\frac{A\log m}{m}\mathbf{j}_{[1,\mathbf{k}]}\right)\right)-\frac{\varepsilon^{3}}{4}\mathbb{P}((j,l)+\mathbf{v}_{[1,\mathbf{k}]}\in W). \tag{7.47}$$

We begin by controlling the first term on the right-hand side of (7.47). By definition, the first passage location $(j,l)+\mathbf{v}_{[1,\mathbf{k}]}$ takes values in the region $\{(j^{\prime},l^{\prime})\in\mathbb{Z}^{2}:j^{\prime}>j,l^{\prime}>l_{\Delta}\}$. From Lemma 7.7 we have

$$\mathbb{P}((j,l)+\mathbf{v}_{[1,\mathbf{k}]}=(j^{\prime},l^{\prime}))\ll\frac{e^{-c(l^{\prime}-l_{\Delta})}}{(1+s)^{1/2}}G_{1+s}\left(c(j^{\prime}-j-\frac{s}{4})\right). \tag{7.48}$$

Summing in $l^{\prime}$, we conclude that

$$\mathbb{P}(\mathbf{j}_{[1,\mathbf{k}]}=j^{\prime}-j)\ll(1+s)^{-1/2}G_{1+s}\left(c(j^{\prime}-j-\frac{s}{4})\right)$$

for any $j^{\prime}$; informally, $\mathbf{j}_{[1,\mathbf{k}]}$ is behaving like a Gaussian random variable centred at $s/4$ with standard deviation $\asymp(1+s)^{1/2}$. In particular, because of the hypothesis $s\leq\frac{m}{\log^{2}m}$, we have

$$\mathbb{P}(\mathbf{j}_{[1,\mathbf{k}]}=r)\ll\exp(-|r|)$$

when $r>\frac{m}{\log^{2}m}$ (say). With our hypotheses $s\leq\frac{m}{\log^{2}m}$ and $m\geq C_{A,\varepsilon}$, the quantity $\frac{A\log m}{m}$ is much smaller than $1$, and by using the above bound to control the contribution when $\mathbf{j}_{[1,\mathbf{k}]}>\frac{m}{\log^{2}m}$ we have

$$\begin{split}\mathbb{E}\exp\left(O\left(\frac{A\log m}{m}\mathbf{j}_{[1,\mathbf{k}]}\right)\right)&\leq\mathbb{E}\exp\left(O\left(\frac{A\log m}{m}\frac{m}{\log^{2}m}\right)\right)+O\left(\exp\left(-c\frac{m}{\log^{2}m}\right)\right)\\
=1+O\left(\frac{A}{\log m}\right).\end{split} \tag{7.49}$$

Now we turn attention to the second term on the right-hand side of (7.47). Using (7.48) to handle all points $(j^{\prime},l^{\prime})$ outside the region $l^{\prime}=l_{\Delta}+O(1)$ and $j^{\prime}=j+\frac{s}{4}+O((1+s)^{1/2})$, we have

$$\mathbb{P}\left((j,l)+\mathbf{v}_{[1,\mathbf{k}]}=\left(j+\frac{s}{4}+O((1+s)^{1/2}),l_{\Delta}+O(1)\right)\right)\gg 1 \tag{7.50}$$

for a suitable choice of implied constants in the $O$-notation that is independent of $\varepsilon$ (cf. (7.31)). On the other hand, since $(j,l)\in\Delta$ and $s=l_{\Delta}-l$, we have from (7.11) that

$$0\leq(j-j_{\Delta})\log 9\leq s_{\Delta}-s\log 2$$

and thus (since $0<\frac{1}{4}\log 9<\log 2$) one has

$$-O(1)\leq(j^{\prime}-j_{\Delta})\log 9\leq s_{\Delta}+O(1)$$

whenever $j^{\prime}=j+\frac{s}{4}+O((1+s)^{1/2})$, with the implied constants independent of $\varepsilon$. We conclude that with probability $\gg 1$, the first passage location $(j,l)+\mathbf{v}_{[1,\mathbf{k}]}$ lies outside of $\Delta$, but at a distance $O(1)$ from $\Delta$, hence is white by Lemma 7.4. We conclude that

$$\mathbb{P}((j,l)+\mathbf{v}_{[1,\mathbf{k}]}\in W)\gg 1 \tag{7.51}$$

and (7.41) (and hence (7.46)) now follows from (7.47), (7.49), (7.51) since $m\geq C_{A,\varepsilon}$.

Case 3: $(j,l)\in\Delta$ for some triangle $\Delta\in{\mathcal{T}}$, and $l<l_{\Delta}-\frac{m}{\log^{2}m}$. This is the most difficult case, as one has to walk so far before exiting $\Delta$ that one needs to encounter multiple white points, not just a single white point, in order to counteract the degradation of the weight $m^{-A}$. Fortunately, the number of white points one needs to encounter is $O_{A,\varepsilon}(1)$, and we will be able to locate such a number of white points on average for $m$ large enough.

We will need a large constant $P$ (much larger than $A$ or $1/\varepsilon$, but much smaller than $m$) depending on $A,\varepsilon$ to be chosen later; the implied constants in the asymptotic notation below will not depend on $P$ unless otherwise specified. As before, we set $s\coloneqq l_{\Delta}-l$, so now $s>\frac{m}{\log^{2}m}$. From (7.11) we have

$$(j-j_{\Delta})\log 9+s\log 2\leq s_{\Delta}$$

while from Lemma 7.4 one has $j_{\Delta}+\frac{s_{\Delta}}{\log 9}\leq\lfloor\frac{n}{2}\rfloor\leq j+m$, hence

$$s\leq\frac{\log 9}{\log 2}m. \tag{7.52}$$

We again let $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ be iid copies of $\mathbf{Hold}$, write $\mathbf{v}_{k}=(\mathbf{j}_{k},\mathbf{l}_{k})$ for each $k$, and define the first passage time $\mathbf{k}\in\mathbb{N}+1$ to be the least positive integer such that (7.44) holds. From (7.45) we have

$$Q(j,l)\leq\mathbb{E}Q((j,l)+\mathbf{v}_{[1,\mathbf{k}]}).$$

Applying (7.35) we then have

$$Q(j,l)\leq\mathbb{E}\exp\left(-\varepsilon^{3}\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\right)Q((j,l)+\mathbf{v}_{[1,\mathbf{k}+P]}). \tag{7.53}$$

Applying (7.38) to $Q((j,l)+\mathbf{v}_{[1,\mathbf{k}+P]})=Q(j+\mathbf{j}_{[1,\mathbf{k}+P]},l+\mathbf{l}_{[1,\mathbf{k}+P]})$, we have

$$\max(\lfloor n/2\rfloor-j-\mathbf{j}_{[1,\mathbf{k}+P]},1)^{A}Q((j,l)+\mathbf{v}_{[1,\mathbf{k}+P]})\leq Q_{m-1}$$

(since $j+\mathbf{j}_{[1,\mathbf{k}+P]}\geq j+1\geq\lfloor n/2\rfloor-(m-1)$). We can rearrange this inequality as

$$Q((j,l)+\mathbf{v}_{[1,\mathbf{k}+P]})\leq m^{-A}Q_{m-1}\max\left(1-\frac{\mathbf{j}_{[1,\mathbf{k}+P]}}{m},\frac{1}{m}\right)^{-A};$$

inserting this back into (7.53), we conclude that

$$Q(j,l)\leq m^{-A}Q_{m-1}\mathbb{E}\exp\left(-\varepsilon^{3}\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\right)\max\left(1-\frac{\mathbf{j}_{[1,\mathbf{k}+P]}}{m},\frac{1}{m}\right)^{-A}.$$

Thus, to establish (7.41) in this case, it suffices to show that

$$\mathbb{E}\exp\left(-\varepsilon^{3}\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\right)\max\left(1-\frac{\mathbf{j}_{[1,\mathbf{k}+P]}}{m},\frac{1}{m}\right)^{-A}\leq 1. \tag{7.54}$$

Let us first consider the event that $\mathbf{j}_{[1,\mathbf{k}+P]}\geq 0.9m$. From Lemma 7.7 and the bound (7.52), we have

$$\mathbb{P}(\mathbf{j}_{[1,\mathbf{k}]}\geq 0.8m)\ll\exp(-cm)$$

(noting that $0.8>\frac{1}{4}\frac{\log 9}{\log 2}$) while from Lemma 2.2 (recalling that the $\mathbf{j}_{k}$ are iid copies of $\mathbf{Geom}(4)$) we have

$$\mathbb{P}(\mathbf{j}_{[\mathbf{k}+1,\mathbf{k}+P]}\geq 0.1m)\ll_{P}\exp(-cm)$$

and thus by the triangle inequality

$$\mathbb{P}(\mathbf{j}_{[1,\mathbf{k}+P]}\geq 0.9m)\ll_{P}\exp(-cm).$$

Thus the contribution of this case to (7.54) is $O_{P,A}(m^{A}\exp(-cm))=O_{P,A}(\exp(-cm/2))$. If instead we have $\mathbf{j}_{[1,\mathbf{k}+P]}<0.9m$, then

$$\max\left(1-\frac{\mathbf{j}_{[1,\mathbf{k}+P]}}{m},\frac{1}{m}\right)^{-A}\leq 10^{A}.$$

Since $m$ is large compared to $A,P$, to show (7.54) it thus suffices to show that

$$\mathbb{E}\exp\left(-\varepsilon^{3}\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\right)\leq 10^{-A-1}. \tag{7.55}$$

Since the left-hand side of (7.55) is at most

$$\mathbb{P}\left(\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\leq\frac{10A}{\varepsilon^{3}}\right)+\exp(-10A),$$

it will suffice to establish the bound

$$\mathbb{P}\left(\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\leq\frac{10A}{\varepsilon^{3}}\right)\leq 10^{-A-2} \tag{7.56}$$

(say).

Roughly speaking, the estimate (7.56) asserts that once one exits the large triangle $\Delta$ then one should almost always encounter at least $10A/\varepsilon^{3}$ white points by a certain time $P=O_{A,\varepsilon}(1)$.

To prove (7.56), we introduce another random statistic that measures the number of triangles that one encounters on an infinite two-dimensional renewal process $(j^{\prime},l^{\prime}),(j^{\prime},l^{\prime})+\mathbf{v}_{1},(j^{\prime},l^{\prime})+\mathbf{v}_{[1,2]},\dots$, where $(j^{\prime},l^{\prime})\in(\mathbb{N}+1)\times\mathbb{Z}$ and $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ are iid copies of $\mathbf{Hold}$. (We will eventually set $(j^{\prime},l^{\prime})\coloneqq(j,l)+\mathbf{v}_{[1,\mathbf{k}]}$, so that the above renewal process is identical in distribution to $(j,l)+\mathbf{v}_{[1,\mathbf{k}]}$, $(j,l)+\mathbf{v}_{[1,\mathbf{k}+1]}$, $(j,l)+\mathbf{v}_{[1,\mathbf{k}+2]},\dots$.)

Given an initial point $(j^{\prime},l^{\prime})\in(\mathbb{N}+1)\times\mathbb{Z}$, we recursively introduce the *stopping times* $\mathbf{t}_{1}=\mathbf{t}_{1}(j^{\prime},l^{\prime}),\dots,\mathbf{t}_{\mathbf{r}}=\mathbf{t}_{\mathbf{r}(j^{\prime},l^{\prime})}(j,l)$ by defining $\mathbf{t}_{1}$ to be the first natural number (if it exists) for which $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{t}_{1}]}$ lies in a triangle $\mathbf{\Delta}_{1}\in{\mathcal{T}}$, then for each $i>1$, defining $\mathbf{t}_{i}$ to be the first natural number (if it exists) with $l^{\prime}+\mathbf{l}_{[1,\mathbf{t}_{i}]}>l_{\mathbf{\Delta}_{i-1}}$ and $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{t}_{i}]}$ lies in a triangle $\mathbf{\Delta}_{i}\in{\mathcal{T}}$. We set $\mathbf{r}=\mathbf{r}(j^{\prime},l^{\prime})$ to be the number of stopping times that can be constructed in this fashion (thus, there are no natural numbers $k$ with $l+\mathbf{l}_{[1,k]}>l_{\mathbf{\Delta}_{\mathbf{r}}}$ and $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,k]}$ black). Note that $\mathbf{r}$ is finite since the process $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,k]}$ eventually exits the strip $[n/2]\times\mathbb{Z}$ when $k$ is large enough, at which point it no longer encounters any black triangles.

The key estimate relating $\mathbf{r}$ with the expression in (7.56) is then

**Lemma 7.9 (Many triangles usually implies many white points).** Let $\mathbf{v}_{1},\mathbf{v}_{2},\dots$ be iid copies of $\mathbf{Hold}$. Then for any $(j^{\prime},l^{\prime})\in(\mathbb{N}+1)\times\mathbb{Z}$ and any positive integer $R$, we have

$$\mathbb{E}1_{R\leq\mathbf{r}}\exp\left(-\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,p]})+\varepsilon R\right)\leq\exp(\varepsilon), \tag{7.57}$$

where $0<\varepsilon<1/100$ is the sufficiently small absolute constant that has been in use throughout this section.

Informally the estimate (7.57) asserts that when $\mathbf{r}$ is large (so that the renewal process $(j^{\prime},l^{\prime}),(j^{\prime},l^{\prime})+\mathbf{v}_{1},(j^{\prime},l^{\prime})+\mathbf{v}_{[1,2]},\dots$ passes through many different triangles), then the quantity $\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,p]})$ is usually also large, implying that the same renewal process also visits many white points. This is basically due to the separation between triangles that is given by Lemma 7.4.

*Proof.* Denote the quantity on the left-hand side of (7.57) by $Z((j^{\prime},l^{\prime}),R)$. We induct on $R$. The case $R=1$ is trivial, so suppose $R\geq 2$ and that we have already established that

$$Z((j^{\prime\prime},l^{\prime\prime}),R-1)\leq\exp(\varepsilon) \tag{7.58}$$

for all $(j^{\prime\prime},l^{\prime\prime})\in(\mathbb{N}+1)\times\mathbb{Z}$. If $\mathbf{r}=0$, the expression vanishes. Suppose instead that $\mathbf{r}\neq 0$, so that the first stopping time $\mathbf{t}_{1}$ and triangle $\mathbf{\Delta}_{1}$ exists. Let $\mathbf{k}_{1}$ be the first natural number for which $l^{\prime}+\mathbf{l}_{[1,\mathbf{k}_{1}]}>l_{\Delta_{1}}$; then $\mathbf{k}_{1}$ is well-defined (since we have an infinite number of $\mathbf{l}_{k}$, all of which are at least $2$) and $\mathbf{k}_{1}>\mathbf{t}_{1}$. The conditional expectation of $\exp(-\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,p]})+\varepsilon\min(\mathbf{r},R))$ relative to the random variables $\mathbf{v}_{1},\dots,\mathbf{v}_{\mathbf{k}_{1}}$ is equal to

$$\exp\left(-\sum_{p=1}^{\mathbf{k}_{1}}1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,p]})+\varepsilon\right)Z(1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]},R-1)$$

which we can upper bound using the inductive hypothesis (7.58) as

$$\exp\left(-1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]})+2\varepsilon\right).$$

We thus obtain the inequality

$$Z((j^{\prime},l^{\prime}),R)\leq\exp(2\varepsilon)\mathbb{E}1_{\mathbf{r}\neq 0}\exp(-1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}))$$

so to close the induction it suffices to show that

$$\mathbb{E}1_{\mathbf{r}\neq 0}\exp(-1_{W}((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}))\leq\exp(-\varepsilon)\mathbb{P}(\mathbf{r}\neq 0).$$

Since the left-hand side is equal to

$$\mathbb{P}(\mathbf{r}\neq 0)-(1-1/e)\mathbb{P}((\mathbf{r}\neq 0)\wedge((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}\in W))$$

and $\varepsilon>0$ is a sufficiently small absolute constant, it will thus suffice to establish the bound

$$\mathbb{P}((\mathbf{r}\neq 0)\wedge((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}\in W))\gg\mathbb{P}(\mathbf{r}\neq 0).$$

For each $p\in\mathbb{N}+1$, triangle $\Delta_{1}\in{\mathcal{T}}$, and $(j^{\prime\prime},l^{\prime\prime})\in\Delta_{1}$, let $E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})}$ denote the event that $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,p]}=(j^{\prime\prime},l^{\prime\prime})$, and $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,p^{\prime}]}\in W$ for all $1\leq p^{\prime}<p$. Observe that the event $\mathbf{r}\neq 0$ is the disjoint union of the events $E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})}$. It therefore suffices to show that

$$\mathbb{P}\left(E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})}\wedge((j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}\in W)\right)\gg\mathbb{P}(E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})}). \tag{7.59}$$

We may of course assume that the event $E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})}$ occurs with non-zero probability. Conditioning to this event, we see that $(j^{\prime},l^{\prime})+\mathbf{v}_{[1,\mathbf{k}_{1}]}$ has the same distribution as (the unconditioned random variable) $(j^{\prime\prime},l^{\prime\prime})+\mathbf{v}_{[1,\mathbf{k}^{\prime\prime}]}$, where the first passage time $\mathbf{k}^{\prime\prime}$ is the first natural number for which $l^{\prime\prime}+\mathbf{l}_{[1,\mathbf{k}^{\prime\prime}]}>l_{\Delta_{1}}$. By repeating the proof of (7.51), one has

$$\mathbb{P}((j^{\prime\prime},l^{\prime\prime})+\mathbf{v}_{[1,\mathbf{k}^{\prime\prime}]}\in W|E_{p,\Delta_{1},(j^{\prime\prime},l^{\prime\prime})})\gg 1$$

giving (7.59). This establishes the lemma. ∎

To use this bound we need to show that the renewal process $(j,l)+\mathbf{v}_{[}1,\mathbf{k}],(j,l)+\mathbf{v}_{[}1,\mathbf{k}+1],(j,l)+\mathbf{v}_{[1,\mathbf{k}+2]},\dots$ either passes through many white points, or through many triangles. This will be established via a probabilistic upper bound on the size $s_{\Delta}$ of the triangles encountered. The key lemma in this regard is

**Lemma 7.10 (Large triangles are rarely encountered shortly after a lengthy crossing).** Let $(j,l)$ be an element of a black triangle $\Delta$ with $s\coloneqq l_{\Delta}-l$ obeying $s>\frac{m}{\log^{2}m}$ (where we recall $m=\lfloor n/2\rfloor-j$), and let $\mathbf{k}$ be the first passage time associated to $s$ defined in Lemma 7.7. Let $p\in\mathbb{N}$ and $1\leq s^{\prime}\leq m^{0.4}$. Let $E_{p,s^{\prime}}$ denote the event that $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ lies in a triangle $\Delta^{\prime}\in{\mathcal{T}}$ of size $s_{\Delta^{\prime}}\geq s^{\prime}$. Then

$$\mathbb{P}(E_{p,s^{\prime}})\ll A^{2}\frac{1+p}{s^{\prime}}+\exp(-cA^{2}(1+p)).$$

As in the rest of this section, we stress that the implied constants in our asymptotic notation are uniform in $n$ and $\xi$.

*Proof.* We can assume that

$$s^{\prime}\geq CA^{2}(1+p) \tag{7.60}$$

for a large constant $C$, since the claim is trivial otherwise.

From Lemma 7.7 we have (7.48) as before, so on summing in $j^{\prime}$ we have

$$\mathbb{P}(l+\mathbf{l}_{[1,k]}=l^{\prime})\ll\exp(-c(l^{\prime}-l_{\Delta}))$$

and thus

$$\mathbb{P}(l+\mathbf{l}_{[1,k]}\geq l_{\Delta}+A^{2}(1+p))\ll\exp(-cA^{2}(1+p)).$$

Similarly, from Lemma 2.2 one has

$$\mathbb{P}(\mathbf{l}_{[\mathbf{k}+1,\mathbf{k}+p]}\geq A^{2}(1+p))\ll\exp(-cA^{2}(1+p))$$

and thus

$$\mathbb{P}(l+\mathbf{l}_{[1,\mathbf{k}+p]}\geq l_{\Delta}+2A^{2}(1+p))\ll\exp(-cA^{2}(1+p)).$$

In a similar spirit, from (7.48) and summing in $l^{\prime}$ one has

$$\mathbb{P}(j+\mathbf{j}_{[1,\mathbf{k}]}=j^{\prime})\ll s^{-1/2}G_{1+s}\left(c(j^{\prime}-j-\frac{s}{4})\right)$$

so in particular

$$\mathbb{P}\left(\left|\mathbf{j}_{[1,\mathbf{k}]}-\frac{s}{4}\right|\geq s^{0.6}\right)\ll\exp(-cs^{0.2})\ll A^{2}\frac{1+p}{s^{\prime}}$$

from the upper bound on $s^{\prime}$. From Lemma 2.2 we also have

$$\mathbb{P}(|\mathbf{j}_{[\mathbf{k}+1,\mathbf{k}+p]}|\geq s^{0.6})\ll\exp(-cs^{0.6})\ll A^{2}\frac{1+p}{s^{\prime}}$$

and hence

$$\mathbb{P}\left(\left|\mathbf{j}_{[1,\mathbf{k}+p]}-\frac{s}{4}\right|\geq 2s^{0.6}\right)\ll A^{2}\frac{1+p}{s^{\prime}}$$

Thus, if $E^{\prime}$ denotes the event that $l+\mathbf{l}_{[1,\mathbf{k}+p]}\geq l_{\Delta}+2A^{2}(1+p)$ or $|\mathbf{j}_{[1,\mathbf{k}+p]}-\frac{s}{4}|\geq 2s^{0.6}$, then

$$\mathbb{P}(E^{\prime})\ll A^{2}\frac{1+p}{s^{\prime}}+\exp(-cA^{2}(1+p)). \tag{7.61}$$

We will devote the rest of the proof to establishing the complementary estimate

$$\mathbb{P}(E_{p,s^{\prime}}\wedge\bar{E^{\prime}})\ll A^{2}\frac{1+p}{s^{\prime}} \tag{7.62}$$

which together with (7.61) implies the lemma.

Suppose now that we are outside the event $E^{\prime}$, and that $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ lies in a triangle $\Delta^{\prime}$, thus

$$l+\mathbf{l}_{[1,\mathbf{k}+p]}=l_{\Delta}+O(A^{2}(1+p)) \tag{7.63}$$

and

$$\mathbf{j}_{[1,\mathbf{k}+p]}=\frac{s}{4}+O(s^{0.6})=\frac{s}{4}+O(m^{0.6}) \tag{7.64}$$

thanks to (7.52). From (7.11) we then have

$$0\leq j+\mathbf{j}_{[1,\mathbf{k}+p]}-j_{\Delta^{\prime}}\leq\frac{1}{\log 9}s_{\Delta^{\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime}}-l-\mathbf{l}_{[1,\mathbf{k}+p]}). \tag{7.65}$$

Suppose that the lower tip of $\Delta^{\prime}$ lies well below the upper edge of $\Delta$ in the sense that

$$l_{\Delta^{\prime}}-\frac{s_{\Delta^{\prime}}}{\log 2}\leq l_{\Delta}-10.$$

Then by (7.63) we can find an integer $j^{\prime}=j+\mathbf{j}_{[1,\mathbf{k}+p]}+O(A^{2}(1+p))$ such that $j^{\prime}\geq j_{\Delta^{\prime}}$ and

$$0\leq j^{\prime}-j_{\Delta^{\prime}}\leq\frac{1}{\log 9}s_{\Delta^{\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime}}-l_{\Delta}).$$

In other words, $(j^{\prime},l_{\Delta})\in\Delta^{\prime}$. But by (7.64) we have

$$j^{\prime}=j+\frac{s}{4}+O(m^{0.6})+O(A^{2}(1+p))=j+\frac{s}{4}+O(m^{0.6}).$$

From (7.11) we have

$$0\leq(j-j_{\Delta})\log 9\leq s_{\Delta}-s\log 2$$

and hence (since $s\geq\frac{m}{\log^{2}m}$ and $\frac{1}{4}\log 9<\log 2$)

$$0\leq(j^{\prime}-j_{\Delta})\log 9\leq s_{\Delta}$$

Thus $(j^{\prime},l_{\Delta})\in\Delta$. Thus $\Delta$ and $\Delta^{\prime}$ intersect, which by Lemma 7.4 forces $\Delta=\Delta^{\prime}$, which is absurd since $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ lies in $\Delta^{\prime}$ but not $\Delta$ (the $l$ coordinate is larger than $l_{\Delta}$). We conclude that

$$l_{\Delta^{\prime}}-\frac{s_{\Delta^{\prime}}}{\log 2}>l_{\Delta}-10.$$

On the other hand, from (7.11) we have

$$l_{\Delta^{\prime}}-\frac{s_{\Delta^{\prime}}}{\log 2}\leq l+\mathbf{l}_{[1,\mathbf{k}+p]}$$

hence by (7.63) we have

$$l_{\Delta^{\prime}}-\frac{s_{\Delta^{\prime}}}{\log 2}=l_{\Delta}+O(A^{2}(1+p)). \tag{7.66}$$

From (7.65), (7.66), (7.63) we then have

$$\begin{aligned}0\leq j+\mathbf{j}_{[1,\mathbf{k}+p]}-j_{\Delta^{\prime}}&\leq\frac{1}{\log 9}s_{\Delta^{\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime}}-l-\mathbf{l}_{[1,\mathbf{k}+p]})\\ &=-\frac{\log 2}{\log 9}(l_{\Delta}-l-\mathbf{l}_{[1,\mathbf{k}+p]}+O(A^{2}(1+p)))\\ &=O(A^{2}(1+p)).\end{aligned}$$

so that

$$j+\mathbf{j}_{[1,\mathbf{k}+p]}=j_{\Delta^{\prime}}+O(A^{2}(1+p)).$$

Thus, outside the event $E^{\prime}$, the event that $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ lies in a triangle $\Delta^{\prime}$ can only occur if $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ lies within a distance $O(A^{2}(1+p))$ of the point $(j_{\Delta^{\prime}},l_{\Delta})$.

Now suppose we have two distinct triangles $\Delta^{\prime},\Delta^{\prime\prime}$ in ${\mathcal{T}}$ obeying (7.66), with $s_{\Delta^{\prime}},s_{\Delta^{\prime\prime}}\geq s^{\prime}$ with $j_{\Delta^{\prime}}\leq j_{\Delta^{\prime\prime}}$. Set $l_{*}\coloneqq l_{\Delta}+\lfloor s^{\prime}/2\rfloor$, and observe from (7.11) that $(j_{*},l_{*})\in\Delta^{\prime}$ whenever $j_{*}$ lies in the interval

$$j_{\Delta^{\prime}}\leq j_{*}\leq j_{\Delta^{\prime}}+\frac{1}{\log 9}s_{\Delta^{\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime}}-l_{*})$$

and similarly $(j_{*},l_{*})\in\Delta^{\prime\prime}$ whenever

$$j_{\Delta^{\prime\prime}}\leq j_{*}\leq j_{\Delta^{\prime\prime}}+\frac{1}{\log 9}s_{\Delta^{\prime\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime\prime}}-l_{*}).$$

By Lemma 7.4, these two intervals cannot have any integer point in common, thus

$$j_{\Delta^{\prime}}+\frac{1}{\log 9}s_{\Delta^{\prime}}-\frac{\log 2}{\log 9}(l_{\Delta^{\prime}}-l_{*})\leq j_{\Delta^{\prime\prime}}.$$

Applying (7.66) and the definition of $l_{*}$, we conclude that

$$j_{\Delta^{\prime}}+\frac{1}{2}\frac{\log 2}{\log 9}s^{\prime}+O(A^{2}(1+p))\leq j_{\Delta^{\prime\prime}}$$

and hence by (7.60)

$$j_{\Delta^{\prime\prime}}-j_{\Delta^{\prime}}\gg s^{\prime}.$$

We conclude that for the triangles $\Delta^{\prime}$ in ${\mathcal{T}}$ obeying (7.66) with $s_{\Delta^{\prime}}\geq s^{\prime}$, the points $(j_{\Delta^{\prime}},l_{\Delta})$ are $\gg s^{\prime}$-separated. Let $\Sigma$ denote the collection of such points, thus $\Sigma$ is a $\gg s^{\prime}$-separated set of points, and outside of the event $E^{\prime}$, $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ can only occur in a triangle $\Delta^{\prime}$ with $s_{\Delta^{\prime}}\geq s^{\prime}$ if

$${\operatorname{dist}}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]},\Sigma)\ll A^{2}(1+p).$$

We conclude that

$$\mathbb{P}(E_{p,s^{\prime}}\wedge\bar{E^{\prime}})\ll\mathbb{P}\left({\operatorname{dist}}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]},\Sigma)\ll A^{2}(1+p)\right).$$

From (7.48) we see that

$$\begin{aligned}&\mathbb{P}\left((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}=(j_{\Delta^{\prime}},l_{\Delta})+O(A^{2}(1+p))\right)\\ &\quad\quad\ll\frac{A^{2}(1+p)}{s^{1/2}}G_{1+s}\left(c(j_{\Delta^{\prime}}-j-\frac{s}{4})\right)\\ &\quad\quad\ll\frac{A^{2}(1+p)}{s^{\prime}}\sum_{j^{\prime}=j_{\Delta^{\prime}}+O(s^{\prime})}\frac{1}{s^{1/2}}G_{1+s}\left(c(j^{\prime}-j-\frac{s}{4})\right).\end{aligned}$$

Summing and using the $\gg s^{\prime}$-separated nature of $\Sigma$, we conclude that

$$\begin{aligned}\mathbb{P}\left({\operatorname{dist}}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]},\Sigma)\ll A^{2}(1+p)\right)&\ll\frac{A^{2}(1+p)}{s^{\prime}}\sum_{j^{\prime}\in\mathbb{Z}}\frac{1}{s^{1/2}}G_{1+s}\left(c(j^{\prime}-j-\frac{s}{4})\right)\\ &\ll\frac{A^{2}(1+p)}{s^{\prime}}\end{aligned}$$

and the claim (7.62) follows. ∎

From Lemma 7.10 we have

$$\mathbb{P}(E_{p,4^{A}(1+p)^{3}})\ll A^{2}\frac{1}{4^{A}(1+p)^{2}}+\exp(-cA^{2}(1+p))$$

whenever $0\leq p\leq m^{0.1}$. Thus by the union bound, if $E_{*}$ denotes the union of the $E_{p,4^{A}(1+p)^{3}}$ for $0\leq p\leq m^{0.1}$, then

$$\mathbb{P}(E_{*})\ll A^{2}4^{-A}.$$

Next, we apply Lemma 7.9 with $(j^{\prime},l^{\prime})\coloneqq(j,l)+\mathbf{v}_{[1,\mathbf{k}]}$ to conclude that

$$\mathbb{E}1_{R\leq\mathbf{r}}\exp\left(-\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}+\varepsilon R\right)\leq\exp(\varepsilon),$$

where now $\mathbf{r}=\mathbf{r}((j,l)+\mathbf{v}_{[1,\mathbf{k}]})$ and $\mathbf{t}_{i}=\mathbf{t}_{i}((j,l)+\mathbf{v}_{[1,\mathbf{k}]})$. If we then let $F_{*}$ to be the event that

$$\exp\left(-\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}+\varepsilon\min(\mathbf{r},R)\right)>10^{A+2}\exp(\varepsilon)$$

then by Markov’s inequality we have

$$\mathbb{P}(F_{*})\leq 10^{-A-2}.$$

Outside of the event $F_{*}$, but assuming $\mathbf{r}\geq R$, we have

$$\exp\left(-\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}+\varepsilon R\right)\ll 10^{A}$$

which implies under these hypotheses that

$$\sum_{p=1}^{\mathbf{t}_{\min(\mathbf{r},R)}}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\gg\varepsilon R-O(A).$$

In particular, if we set $R\coloneqq\lfloor A^{2}/\varepsilon^{4}\rfloor$, we have

$$\sum_{p=1}^{\mathbf{t}_{R}}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\gg\frac{A^{2}}{\varepsilon^{3}} \tag{7.67}$$

whenever we lie outside of $F_{*}$ and $\mathbf{r}\geq R$.

Now suppose we lie outside of both $E_{*}$ and $F_{*}$. To prove (7.56), it will now suffice to show the deterministic claim

$$\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})>\frac{10A}{\varepsilon^{3}}. \tag{7.68}$$

We argue by contradiction. Suppose that (7.68) fails, thus

$$\sum_{p=0}^{P-1}1_{W}((j,l)+\mathbf{v}_{[1,\mathbf{k}+p]})\leq\frac{10A}{\varepsilon^{3}}.$$

Then the point $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ is white for at most $10A/\varepsilon^{3}$ values of $0\leq p\leq P-1$, so in particular for $P$ large enough there is $0\leq p\leq 10A/\varepsilon^{3}+1=O_{A,\varepsilon}(1)$ such that $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ is black. By Lemma 7.4, this point lies in a triangle $\Delta^{\prime}\in{\mathcal{T}}$. As we are outside $E_{*}$, the event $E_{p,4^{A}(1+p^{3})}$ fails, so we have

$$s_{\Delta^{\prime}}<4^{A}(1+p)^{3}.$$

Thus by (7.11), for $p^{\prime}$ in the range

$$p+10\times 4^{A}(1+p)^{3}<p^{\prime}\leq P-1,$$

we must have $l+\mathbf{l}_{[1,\mathbf{k}+p^{\prime}]}>l_{\Delta^{\prime}}$, hence we exit $\Delta^{\prime}$ (and increment the random variable $\mathbf{r}$). In particular, if

$$p+10\times 4^{A}(1+p)^{3}+10A/\varepsilon^{3}+1\leq P-1,$$

then we can find

$$p^{\prime}\leq p+10\times 4^{A}(1+p)^{3}+10A/\varepsilon^{3}+1=O_{p,A,\varepsilon}(1)$$

such that $l+\mathbf{l}_{[1,\mathbf{k}+p^{\prime}]}>l_{\Delta^{\prime}}$ and $(j,l)+\mathbf{v}_{[1,\mathbf{k}+p]}$ is black (and therefore lies in a new triangle $\Delta^{\prime\prime}$). Iterating this $R$ times, we conclude (if $P$ is sufficiently large depending on $A,\varepsilon$) that $\mathbf{r}\geq R$ and that $\mathbf{t}_{R}\leq P$. Choosing $P$ large enough so that all the previous arguments are justified, the claim (7.68) now follows from (7.67), giving the required contradiction. This (finally!) concludes the proof of (7.41), and hence Proposition 7.8. As discussed previously, this implies Propositions 7.3, 7.1, 1.17 and Theorem 1.3.

## References

- [1] J.-P. Allouche, *Sur la conjecture de “Syracuse-Kakutani-Collatz”*, Séminaire de Théorie des Nombres, 1978–1979, Exp. No. 9, 15 pp., CNRS, Talence, 1979.
- [2]  A. Baker, *Linear forms in the logarithms of algebraic numbers. I*, Mathematika. A Journal of Pure and Applied Mathematics, 13 (1966), 204–216.
- [3]  D. Barina, *Convergence verification of the Collatz problem*, The Journal of Supercomputing, 2020.
- [4]  J. Bourgain, *Periodic nonlinear Schrödinger equation and invariant measures*, Comm. Math. Phys. 166 (1994), 1–26.
- [5]  T. Carletti, D. Fanelli, *Quantifying the degree of average contraction of Collatz orbits*, Boll. Unione Mat. Ital. 11 (2018), 445–468.
- [6]  M. Chamberland, *A $3x+1$ survey: number theory and dynamical systems*, The ultimate challenge: the $3x+1$ problem, 57–78, Amer. Math. Soc., Providence, RI, 2010.
- [7]  R. E. Crandall, *On the ‘$3x+1$’ problem*, Math. Comp. 32 (1978), 1281–1292.
- [8]  C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*, Adv. Math. 25 (1977), no. 1, 42–45.
- [9]  I. Korec, *A density estimate for the $3x+1$ problem*, Math. Slovaca 44 (1994), no. 1, 85–89.
- [10]  A. Kontorovich, J. Lagarias, *Stochastic models for the $3x+1$ and $5x+1$ problems and related problems*, The ultimate challenge: the $3x+1$ problem, 131–188, Amer. Math. Soc., Providence, RI, 2010.
- [11]  A. Kontorovich, S. J. Miller, *Benford’s law, values of $L$-functions and the $3x+1$ problem*, Acta Arith. 120 (2005), no. 3, 269–297.
- [12]  A. V. Kontorovich, Ya. G. Sinai, *Structure theorem for $(d,g,h)$-maps*, Bull. Braz. Math. Soc. (N.S.) 33 (2002), no. 2, 213–224.
- [13]  I. Krasikov, J. Lagarias, *Bounds for the $3x+1$ problem using difference inequalities*, Acta Arith. 109 (2003), 237–258.
- [14]  J. Lagarias, *The 3x+1 problem and its generalizations*, Amer. Math. Monthly 92 (1985), no. 1, 3–23.
- [15]  J. Lagarias, K. Soundararajan, *Benford’s law for the $3x+1$ function*, J. London Math. Soc. (2) 74 (2006), no. 2, 289–303.
- [16]  J. Lagarias, A. Weiss, *The $3x+1$ problem: two stochastic models*, Ann. Appl. Probab. 2 (1992), no. 1, 229–261.
- [17]  T. Oliveira e Silva, *Empirical verification of the 3x+1 and related conjectures*, The ultimate challenge: the $3x+1$ problem, 189–207, Amer. Math. Soc., Providence, RI, 2010.
- [18]  E. Roosendaal, www.ericr.nl/wondrous
- [19] Ya. G. Sinai, *Statistical $(3x+1)$ problem*, Dedicated to the memory of Jürgen K. Moser. Comm. Pure Appl. Math. 56 (2003), no. 7, 1016–1028.
- [20]  T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016), e8, 36 pp.
- [21]  R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), 241–252.
- [22]  R. Terras, *On the existence of a density*, Acta Arith. 35 (1979), 101–102.
- [23]  A. Thomas, *A non-uniform distribution property of most orbits, in case the $3x+1$ conjecture is true*, Acta Arith. 178 (2017), no. 2, 125–134.
- [24]  G. Wirsching, The Dynamical System Generated by the $3n+1$ Function, Lecture Notes in Math. No. 1681, Springer-Verlag: Berlin 1998.

[^1]: In this paper all random variables will be denoted by boldface symbols, to distinguish them from purely deterministic quantities that will be denoted by non-boldface symbols. When it is only the distribution of the random variable that is important, we will use multi-character boldface symbols such as $\mathbf{Log}$, $\mathbf{Unif}$, or $\mathbf{Geom}$ to denote the random variable, but when the dependence or independence properties of the random variable are also relevant, we shall usually use single-character boldface symbols such as $\mathbf{a}$ or $\mathbf{j}$ instead.

[^2]: Indeed, if the latter assertion failed, then there exists a $\delta$ such that the set $\{N\in\mathbb{N}+1:{\operatorname{Col}}_{\min}(N)\leq C\}$ has lower logarithmic density less than $1-\delta$ for every $C$. A routine diagonalisation argument then shows that there exists a function $f$ growing to infinity such that $\{N\in\mathbb{N}+1:{\operatorname{Col}}_{\min}(N)\leq f(N)\}$ has lower logarithmic density at most $1-\delta$, contradicting Theorem 1.3.

[^3]: We thank Ben Green for this observation.

[^4]: As an alternative to reversing the order of the tuple $(\mathbf{a}_{1},\dots,\mathbf{a}_{n})$, one could instead index time by the negative integers $-1,-2,-3,\dots$ rather than the positive integers $1,2,3,\dots$, viewing $\mathbf{Syrac}(\mathbb{Z}_{3})$ as the outcome of an “ancient” Syracuse iteration that extends to arbitrarily large negative times (and whose initial condition is irrelevant). This perspective towards the Syracuse variables is arguably more natural, and could be adopted elsewhere in the paper; however, we have chosen (mostly for aesthetic reasons) to index time by positive integers rather than negative ones, which necessitates some reversal of the labeling at some junctures.

[^5]: This Markov process may possibly be related to the $3$-adic Markov process for the *inverse* Collatz map studied in [24]. See also a recent investigation of $3$-adic irregularities of the Collatz iteration in [23].

[^6]: We thank the anonymous referee for suggesting this formulation of the main theorem.

[^7]: Note that we have reversed the order of variables $\mathbf{a}_{1},\dots,\mathbf{a}_{n}$ from that in (1.5), as this will be a slightly more convenient normalization for the arguments in this section.

[^8]: This choice of notation was chosen purely in order to be consistent with the color choices in Figures 2, 3, 4.

[^9]: We are indebted to Marek Biskup for this suggestion.
