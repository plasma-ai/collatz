Benford’s Law for the $3x+1$ Function

Jeffrey C. Lagarias

K. Soundararajan

Dept. of Mathematics

University of Michigan

Ann Arbor, MI 48109-1109

(August 9, 2006)

ABSTRACT

Benford’s law (to base B) for an infinite sequence $\{x_{k}:k\geq 1\}$ of positive quantities $x_{k}$ is the assertion that $\{\log_{B}x_{k}:k\geq 1\}$ is uniformly distributed $(\bmod~1)$. The $3x+1$ function $T(n)$ is given by $T(n)=\frac{3n+1}{2}$ if $n$ is odd, and $T(n)=\frac{n}{2}$ if $n$ is even. This paper studies the initial iterates $x_{k}=T^{(k)}(x_{0})$ for $1\leq k\leq N$ of the $3x+1$ function, where $N$ is fixed. It shows that for most initial values $x_{0}$, such sequences approximately satisfy Benford’s law, in the sense that the discrepancy of the finite sequence $\{\log_{B}x_{k}:1\leq k\leq N\}$ is small.\

Mathematics Subject Classification (2000) Primary: 11B83, Secondary: 11J71, 37A45, 60G10\

## 1 Introduction

The $3x+1$ problem concerns the behavior under iteration of the map $T:{\mathbb{Z}}\to{\mathbb{Z}}$ given by $T(n)=\frac{n}{2}$ or $T(n)=\frac{3n+1}{2}$ according as $n$ is even or odd. That is, $T(2m)=m$ and $T(2m+1)=3m+2$. The notorious $3x+1$ Conjecture asserts that when started from any positive integer $n$, some iterate $T^{(k)}(n)=1$; it remains unsolved. Surveys of work on this problem appear in Lagarias [14] and Wirsching [26].

It is well known that the initial iterates of this map exhibit a “random” character. This holds in the sense that the initial iterates of a randomly selected integer appear to be even or odd with equal probability. Such a result can be rigorously justified if one takes the interval $1\leq n\leq X=2^{k}$ and considers only the first $k=\log_{2}X$ iterations (see [14, Theorem A]). This leads to the rapid decay of most trajectories of the iteration under $T$, at an exponential rate, with an expected decrease by a multiplicative factor $\sqrt{\frac{3}{4}}\approx 0.86602$ at each step. These facts support the conjecture that all orbits of the $3x+1$ iteration enter a bounded set, and hence fall into a finite number of periodic orbits. Heuristic stochastic models (Lagarias and Weiss [15], Borovkov and Pfeifer [4]) predict that for an integer of size about $X$ the “random” character above persists for about the first $\alpha\log X$ iterates, with $\alpha=\left(\frac{1}{2}\log\frac{3}{4}\right)^{-1}\approx 6.95212$; the model predicts most integers of size near $X$ will arrive at the periodic orbit $\{1,2\}$ near this number of iterations. The stochasic model in [15] also predicts that for large $n$ the number of steps to enter a periodic orbit should never exceed $42\log n$. Experimentally, Roosendaal [23] has found a number $n$ of size $7.2\cdot 10^{21}$ which requires about $36.7\log n$ iterations before entering the periodic orbit $\{1,2\}$.

The present paper concerns the base $B$ expansion of the initial sequence of the first $N$ iterates of the $3x+1$ map on a random starting value $n$, drawn from $1\leq n\leq X$ where $X\geq 2^{N}$. This is in the region of the dynamics where most trajectories are decreasing at an exponential rate, before they enter a periodic orbit. It shows that, in a certain sense, the leading digits of the base $B$ expansion of most such sequences approximately satisfy a strong form of Benford’s law. Here Benford’s law concerns the distribution of the initial digits in the base $B$ expansion of an infinite sequence ${\cal X}=\{x_{1},x_{2},x_{3},...\}$ of positive real numbers. The original version of Benford [1] in 1938 concerned the first few leading digits in the decimal expansion of real numbers in tables; the distribution had already been formulated by Newcomb [20] in 1881. An infinite sequence ${\cal X}$ is said to satisfy the strong Benford’s law (to base $B$) if for each fixed $k\geq 1$, the first $k$ digits in the $B$-ary expansion of $\{x_{1},x_{2},x_{3},...\}$ approach limiting probabilities given by the “$B$-ary Benford distribution”, which we specify below. This is known to be equivalent to the condition that the associated infinite sequence $y_{i}:=\log_{B}x_{i}$ is uniformly distributed modulo one (Diaconis [6, Theorem 1]). In what follows we adopt this criterion as our definition of Benford’s law.

This paper is motivated by work of Kontorovich and Miller [11], who showed that certain statistics drawn from $3x+1$ iterates approximately obey Benford’s law. They treated a version of the $3x+1$ iteration in which the initial starting point $w_{0}$ is an odd integer, and they studied the subset of the successive odd integers $\{w_{1},w_{2},...\}$ appearing in the $3x+1$ iteration of $w_{0}$. Here $w_{i}=T^{(k_{i})}(w_{0})$ where $k=k_{i}$ is the $i$-th value where $T^{(k)}(w_{0})$ is odd. They showed that for a suitable natural initial distribution on the odd integers drawn from $1\leq w_{0}\leq X$, and for a suitable number $k$ of iterates (growing slowly with $X$), as $X\to\infty$ the distribution of the $B$-ary digits of the ratios $w_{k}/w_{0}$ approached the $B$-ary Benford distribution, provided that $B$ was not a power of $2$. More precisely, they obtained the Benford distribution in a double limit, in which $X\to\infty$ with $k$ held fixed, and after this taking $k\to\infty$. They also gave results of numerical simulations indicating that the distribution of the odd $3x+1$ iterates $\{w_{1},w_{2},...,w_{k}\}$ starting from an odd $w_{0}$ themselves should approximately satisfy Benford’s law, for all integer bases $B$ not a power of $2$. In the case where $B$ is a power of $2$, they showed that a double limiting distribution exists, but is not the $B$-ary Benford distribution.

The main result of this paper, Theorem 2.1 in §2, establishes in a quantitative form the assertion that most initial sequences of the first $N$ iterates of the $3x+1$ function approximately satisfy the strong Benford law. It applies to a finite sequences of initial $3x+1$ iterates $\{x_{1},x_{2},...,x_{N}\}$, and obtains an upper bound on the discrepancy $D(\{y_{1},y_{2},...,y_{N}\})$ of the sequence of numbers $y_{j}=\log_{B}x_{j}$ for most such sequences. The discrepancy is a well-known statistic which is a measure of distance to the uniform distribution. It is defined in §2, and relevant properties of discrepancy are treated in §3. We obtain an explicit upper bound on the number of “exceptional” sequences for which the discrepancy is large. We treat $3x+1$ iterates including both even and odd iterates, and our main result implies convergence to a generalized Benford’s law for all bases $B\geq 2$, including $B$ being a power of $2$. The anomalous behavior of powers of $2$ in the results of Kontorovich and Miller [11] is associated to their restriction to the subset of iterates that are odd integers.

The basic approach is as follows. We use the fact that the initial iterates of a large randomly chosen integer $n$ are well approximated by a stochastic process that takes $T(n)=\frac{n}{2}$ or $T(n)=\frac{3n}{2}$ with equal probability. Taking logarithms to the base $B$, we are reduced to studying the stochastic process which sets either

$$y_{n+1}=y_{n}+\theta_{1},$$

or

$$y_{n+1}=y_{n}+\theta_{2}$$

with equal probability, where

$$\theta_{1}=\log_{B}\frac{3}{2}~~\mbox{and}~~\theta_{2}=\log_{B}\frac{1}{2}.$$

In §4 we consider this process in its own right, for arbitrary $(\theta_{1},\theta_{2})$. We first show that the realizations

$$\omega=\{y_{n}:n=1,2,3,...\}$$

of such a stochastic process for general $(\theta_{1},\theta_{2})$ are uniformly distributed modulo one with probability one, if and only if at least one of $\theta_{1}$ or $\theta_{2}$ is irrational. The main result of §4 shows that if the numbers $\theta_{1}$ and $\theta_{2}$ are not simultaneously well approximable by rational numbers, as specified by a two-dimensional “Diophantine property”, then for any fixed $N$ most initial segments of length $N$ are close to the uniform distribution, quantitatively given by an upper bound on their discrepancy.

In §5 we apply the results of §4 to the $3x+1$ iteration. We show using a result of Rhin [22] that $\theta_{1}=\log_{B}\frac{3}{2}$ and $\theta_{2}=\log_{B}\frac{1}{2}$ have suitable two-dimensional Diophantine properties for the results in §4 to apply. Then we establish that the $3x+1$ iterates are sufficiently close to realizations of the stochastic process to obtain upper bounds on the discrepancy of sequences for most initial inputs, provided we average over $1\leq n\leq X$, and for $N$ iterates we require $X\geq 2^{N}$. Putting all these results together yields the main result, Theorem 2.1.

The main result is established here for the $3X+1$ function, but the methods used apply equally well to number-theoretic maps of a similar nature, such as the $Qx+1$ function, for odd $Q$, with $T_{Q}(n)=\frac{n}{2}$ or $T_{Q}(n)=\frac{Qn+1}{2}$ according as $n$ is even or odd. Results analogous to Theorem 2.1 should hold for the distribution of the first $N$ iterates of such functions. For $Q\geq 5$ it is expected that most initial values of the $Qx+1$ iteration never enter a periodic orbit, but diverge to $+\infty$. It seems possible that the infinite sequence $\{x_{n}:n\geq 0\}$ of a divergent orbit might actually satisfy a strong Benford’s law. However at present there seems no approach to address this question; even the existence of a divergent orbit for the $Qx+1$ function, for any $Q\geq 5$, remains an open problem.

There has been other work showing that the iterates of certain dynamical systems satisfy Benford’s law, see Berger, Bunimovich and Hill [3] and Berger [2]. For various properties of Benford’s law, see Hill  [9], [10]. Finally we observe that the approach of Kontorovich and Miller [11] to Benford’s law for $3x+1$ iterates introduced several ideas to this problem, including approximation to a stochastic process (not the one studied here), as well as a relation to Diophantine properties of certain constants. Their approach starts from a structure formula for odd iterates of the $3x+1$ function given by Sinai [25] and extended in Kontorovich and Sinai [12] to a wider class of maps. Their main result ([11, Theorem 5.3]) for the $3x+1$ function establishes the uniform distribution in a double limit of $y_{i}:=\log_{B}(\frac{w_{i}}{w_{0}})$ for any real base $B$ such that $\log_{B}2$ satisfies a one-dimensional Diophantine property, as defined in §4 below.

### Notation.

We let $\lfloor x\rfloor$ denote the largest integer that does not exceed $x$, and we let $\{\{x\}\}:=x-\lfloor x\rfloor$ denote the fractional part of $x$, with $0\leq\{\{x\}\}<1$. Finally $\|x\|=\min_{n\in{\mathbb{Z}}}|n-x|$ denotes the distance of $x$ from its nearest integer.

## 2 Main Result

Benford’s law concerns the distribution of the initial digits in the base $B$ expansion of an infinite sequence ${\cal X}=\{x_{1},x_{2},x_{3},...\}$ of positive real numbers. An infinite sequence is said to satisfy the strong Benford’s law (to base B) if the associated infinite sequence ${\cal Y}=\{y_{1},y_{2},y_{3},...\}$ given by the base $B$ logarithms $y_{i}:=\log_{B}x_{i}$ is uniformly distributed modulo one. Suppose that the numbers $x_{n}$ have $B$-ary expansion

$$x_{n}=B^{M_{n}}\left(\sum_{k=0}^{\infty}d_{k}^{(n)}B^{-k}\right)$$

with $1\leq d_{0}^{(n)}\leq B-1$ and $0\leq d_{k}^{(n)}\leq B-1$ for $k\geq 1$. Benford’s law is the statement that

$${\rm{Prob}}\left[d_{0}^{(n)}=d\right]=\log_{B}(d+1)-\log_{B}d$$

for $1\leq d\leq B-1$, in which the “probability” is interpreted as a limiting frequency in the first $N$ values of $x_{n}$ as $N\to\infty$. More generally the strong Benford probability of observing a given block of $K$ digits $[d_{0}d_{1}...d_{K-1}]$, with $d_{0}\neq 0$, is given by

$${\rm{Prob}}\left[d_{0}^{(n)}d_{1}^{(n)}\cdots d_{K-1}^{(n)}:=d_{0}d_{1}\cdots d_{K-1}\right]=\log_{B}(r+B^{-K+1})-\log_{B}r,$$

where

$$r=\sum_{j=0}^{K-1}d_{j}B^{-j}. \tag{2.1}$$

The departure from uniform distribution modulo one of a finite set ${\cal Y}$ can be measured using the discrepancy.

**Definition 2.1** The discrepancy $D({\cal Y})$ of a finite set ${\cal Y}=\{y_{1},y_{2},...,y_{N}\}$ of real numbers is defined as follows. For $0\leq\alpha\leq\beta\leq 1$ set

$$Z({\cal Y};\alpha,\beta):=\frac{1}{N}\#\{i:\alpha\leq\{\{y_{i}\}\}\leq\beta\}. \tag{2.2}$$

in which $\{\{y\}\}=y-\lfloor y\rfloor$ is the fractional part of $y$, and then let

$$D({\cal Y};\alpha,\beta):=Z({\cal Y};\alpha,\beta)-\left(\beta-\alpha\right). \tag{2.3}$$

The (normalized) discrepancy $D({\cal Y})$ is then

$$D({\cal Y}):=\sup_{0\leq\alpha\leq\beta\leq 1}|D({\cal Y};\alpha,\beta)|. \tag{2.4}$$

It is also given by

$$D({\cal Y})=\sup_{0\leq\alpha\leq 1}D({\cal Y};0,\alpha)-\inf_{0\leq\alpha\leq 1}D({\cal Y};0,\alpha). \tag{2.5}$$

One has $0\leq D({\cal Y})\leq 1$; smaller values of $D({\cal Y})$ correspond to more uniformly spaced sets ${\cal Y}$ modulo one. No finite distribution can be perfectly uniform, so there is a nonzero lower bound on the discrepancy of all sequences of length $N$. This minimal value of the discrepancy is attained by equally spaced elements $y_{i}=\frac{i}{N}$ for $0\leq i\leq N-1$, with $D({\cal Y})=\frac{1}{N}.$ This notion of discrepancy is translation-invariant; that is, for any real $y_{0}$, one has

$$D({\cal Y}+y_{0})=D({\cal Y}). \tag{2.6}$$

Some authors treat instead a (normalized) non-translation invariant discrepancy

$$D^{\ast}({\cal Y}):=\sup_{0\leq\alpha\leq 1}\Big|Z({\cal Y};0,\alpha)-\alpha\Big|.$$

This is related to $D({\cal Y})$ by the inequlities $D^{\ast}({\cal Y})\leq D({\cal Y})\leq 2D^{\ast}({\cal Y})$.

Our definition of discrepancy follows Kuipers and Niederreiter [13] and Drmota and Tichy [7]). A few authors (Montgomery [19]) study an unnormalized discrepancy that does not divide by $N$; this version of the discrepancy takes values between $0$ and $N$.

The main result of this paper is an upper bound on discrepancy of the base $B$ logarithms of most initial $3x+1$ sequences.

**Theorem 2.1** Let $B\geq 2$ be a fixed integer base. For each $N\geq 1$ and each $X\geq 2^{N}$, most initial seeds $x_{0}$ in $1\leq x_{0}\leq X$ have first $N$ initial $3x+1$ iterates $\{x_{k}:1\leq k\leq N\}$ that satisfy the discrepancy bound

$$~D(\{\log_{B}x_{k}:1\leq k\leq N\})\leq 2N^{-\frac{1}{36}}. \tag{2.7}$$

The set ${\cal E}(X,B)$ of exceptional initial seeds $x_{0}$ in $1\leq x_{0}\leq X$ that do not satisfy this bound has cardinality

$$|{\cal E}(X,B)|\leq c(B){N^{-\frac{1}{36}}}X, \tag{2.8}$$

where $c(B)$ is a positive constant depending only on $B$.

This result implies approximation to base $B$ Benford’s law, as follows. Let ${\cal X}=\{x_{1},...,x_{N}\}$ be a set of positive real numbers, and set $y_{i}=\log_{B}x_{i}$ and ${\cal Y}=\{y_{1},...,y_{N}\}$. Let $1\leq r<B$ be a $B$-ary rational as in (2.1) with $1\leq r<B$. Requiring that the first $K$ digits of $x_{n}$ match the digits of $r$ is clearly equivalent to having $\{\{y_{n}\}\}$ lie in the interval $[\log_{B}r,\log_{B}(r+B^{-K+1}))$. Fron the definition of discrepancy, we have that

$$\Big|~\frac{1}{N}\#\left\{1\leq i\leq N:~\log_{B}r\leq\{\{\log_{B}x_{i}\}\}<\log_{B}(r+B^{-K+1})\right\}-\log_{B}\Big(\frac{r+B^{-K+1}}{r}\Big)\Big|$$

is bounded above by $D(\{y_{1},y_{2},...,y_{N}\})$, independent of $K$. Theorem 2.1 upper bounds this discrepancy for the intial iterates of most $3x+1$ sequences.

## 3 Discrepancy and Exponential Sums

We will use standard criteria for uniform distribution of an infinite sequence ${\cal Y}=\{y_{1},y_{2},...\}$ in terms of exponential sums and of the discrepancy of its initial segments ([19, Chap. 1]).

For an infinite sequence ${\cal Y}=\{y_{1},y_{2},...\}$ we let ${\cal Y}_{N}$ denote the first $N$ elements of ${\cal Y}$. For integers $k$, we associate to ${\cal Y}_{N}$ the ‘Fourier coefficients’

$$\hat{U}_{N}(k,{\cal Y})=\hat{U}(k,{\cal Y}_{N}):=\sum_{j=1}^{N}e^{2\pi iky_{j}}. \tag{3.9}$$

**Proposition 3.1** For an infinite sequence ${\cal Y}=\{y_{1},y_{2},...\}$ of real numbers, the following conditions on ${\cal Y}$ are equivalent.

\(1\) The sequence ${\cal Y}$ is uniformly distributed modulo one.

\(2\) (Weyl’s criterion) For each nonzero integer $k$ we have

$$\lim_{N\to\infty}\frac{1}{N}|\hat{U}_{N}(k,{\cal Y})|=0. \tag{3.10}$$

\(3\) For any properly Riemann integrable function $F$ on $[0,1]$,

$$\lim_{N\to\infty}\frac{1}{N}\sum_{j=1}^{N}F(y_{j})=\int_{0}^{1}F(t)dt. \tag{3.11}$$

\(4\) The discrepancy $D({\cal Y}_{N})$ satisfies

$$\lim_{N\to\infty}D\left(\{y_{1},y_{2},...,y_{N}\}\right)=0. \tag{3.12}$$

### Proof.

Here (1)-(3) are Weyl’s criterion in [19, page 1], and the equivalence of (1) and (4) appears in [19, page 2].     \

We will need a quantitative relation between exponential sums $\hat{U}_{N}(k,{\cal Y})$ and discrepancy, given by the Erdős-Turan inequality.

**Proposition 3.2** (Erdős-Turan Inequality) For any positive integer $K\geq 1$,

$$D\left(\{y_{1},y_{2},...,y_{N}\}\right)\leq\frac{1}{K+1}+3\sum_{k=1}^{K}\frac{1}{k}\Big|\frac{1}{N}\sum_{n=1}^{N}e^{2\pi iky_{n}}\Big| \tag{3.13}$$

### Proof.

This is a weak form of the Erdős-Turan inequality. A short proof of it is given in Montgomery [19, page 8] (after normalizing the discrepancy). For a stronger form see Kuipers and Neiderreiter [13, Ch. 2, Theorem 2.5].     \

We will also need the following simple bound on the change in discrepancy under perturbation.

**Proposition 3.3** If $|y_{i}-\tilde{y}_{i}|\leq\epsilon$ for $1\leq i\leq N$ then

$$|D\left(\{y_{1},y_{2},...,y_{N}\}\right)-D\left(\{\tilde{y}_{1},\tilde{y}_{2},...,\tilde{y}_{N}\}\right)|\leq 2\epsilon. \tag{3.14}$$

### Proof.

Let ${\cal Y}$ and ${\cal Y}^{\prime}$ denote the sets in the Proposition. Suppose first the discrepancy $D({\cal Y})$ is attained on an interval $J=[\alpha,\beta]$ with $Z({\cal Y};J)-|J|>0$. If $\alpha>\epsilon$ and $\beta<1-\epsilon$, then with $J^{\prime}=[\alpha-\epsilon,\beta+\epsilon]$ we see that $Z({\cal Y}^{\prime};J^{\prime})\geq Z({\cal Y};J)$ and it follows that

$$D({\cal Y}^{\prime})\geq Z({\cal Y}^{\prime};J^{\prime})-|J^{\prime}|\geq Z({\cal Y};J)-|J|-2\epsilon=D({\cal Y})-2\epsilon.$$

If $\alpha<\epsilon$ or $\beta>1-\epsilon$ we would still like to consider $J^{\prime}\subset[0,1]$ which is the image $\pmod{1}$ of the interval $[\alpha-\epsilon,\beta+\epsilon]$. The only issue is that $J^{\prime}$ now consists of two intervals, one near $0$ and the other near $1$. However, the complement $J^{\prime c}$ is a genuine interval and we have $|J^{\prime c}|-Z({\cal Y}^{\prime};J^{\prime c})=Z({\cal Y}^{\prime};J^{\prime})-|J^{\prime}|\geq D({\cal Y})-2\epsilon$. Thus we have again that $D({\cal Y}^{\prime})\geq D({\cal Y})-2\epsilon$.

In the remaining case that the discrepancy $D({\cal Y})$ is attained on an interval $J=[\alpha,\beta]$ with $|J|-Z({\cal Y};J)>0$, we consider $J^{\prime}=[\alpha+\epsilon,\beta-\epsilon]$ if $\beta-\alpha>2\epsilon$, and $J^{\prime}$ to be the empty interval otherwise. We deduce in this case also that $D({\cal Y}^{\prime})\geq D({\cal Y})-2\epsilon$.

Since ${\cal Y}$ and ${\cal Y}^{\prime}$ are interchangeable in the argument, we obtain $D({\cal Y})\geq D({\cal Y}^{\prime})-2\epsilon$, completing the proof.     \

In the sequel we will obtain bounds on exponential sums and from this derive bounds on the discrepancy using the Erdős-Turan inequality. We will approximate the values $y_{i}=\log_{B}x_{i}$ of the $3x+1$ iterates of a randomly drawn initial value $x_{0}$ by the values of a stochastic process, of a type which we analyze in the next section.

## 4 Stochastic Process

We study the following family of stochastic processes. We suppose that we are given two real numbers $(\theta_{1},\theta_{2})$, and an initial value $y_{0}$. The discrete stochastic process ${\cal P}(\theta_{1},\theta_{2},y_{0})$ has realizations of the form

$$\omega=(y_{1},y_{2},y_{3},...) \tag{4.15}$$

in which the $y_{i}$ are generated from the initial value $y_{0}$ by choosing

$$y_{n+1}=y_{n}+\theta_{1}{\rm{\ with\ probability\ }}\frac{1}{2},\ \ {\rm and\ \ }y_{n+1}=y_{n}+\theta_{2}{\rm{\ with\ probability\ }}\frac{1}{2}, \tag{4.16}$$

where each step is an independent Bernoulli trial. We think of the $y_{i}$ as given modulo one, in which case this process is a Bernoulli mixture of two rotations of the circle.

**Theorem 4.1** If at least one of $\theta_{1}$ or $\theta_{2}$ is irrational, then for any fixed initial value $y_{0}$ the process ${\cal P}(\theta_{1},\theta_{2},y_{0})$ has a probability one subset of realizations $\omega=(y_{1},y_{2},...)$ that are uniformly distributed modulo one. Equivalently, with probability one,

$$\lim_{N\to\infty}D\left(\{y_{1},...,y_{N}\}\right)=0. \tag{4.17}$$

Note that if $\theta_{1}$ and $\theta_{2}$ are both rational numbers, then the values $y_{i}$ can only take a finite number of distinct values modulo one and no realization $\omega$ is uniformly distributed modulo one. We also remark that Theorem 4.1 may be easily generalized to cover Bernoulli mixtures of $K$ rotations of the circle.

Theorem 4.1 will be derived using exponential sums. We first study finite initial segments of length $N$ of such a stochastic process ${\cal P}(\theta_{1},\theta_{2},y_{0})$. We let

$$\omega_{N}:=(y_{1},y_{2},...,y_{N}).$$

denote such an initial segment, and write ${\mathbb{E}}_{{\omega_{N}}}[f(\omega_{N})]$ for the expected value of a random variable over the process restricted to these initial segments. We begin by calculating the second moment of the individual Fourier coefficients $\hat{U}_{N}(k,\omega)$ of $\omega_{N}$.

**Lemma 4.1** For each $N\geq 1$ and each $k\in{\mathbb{Z}}$

$${\mathbb{E}}_{\omega_{N}}\Big[|\hat{U}_{N}(k,\omega)|^{2}\Big]=N+2{\rm Re\ }\Big(\sum_{r=1}^{N}(N-r)\Big(\frac{e^{2\pi ik\theta_{1}}+e^{2\pi ik\theta_{2}}}{2}\Big)^{r}\Big). \tag{4.18}$$

If at least one of $\theta_{1}$ or $\theta_{2}$ is irrational, then for each non-zero integer $k$ and each $N\geq 1$

$${\mathbb{E}}_{{\omega_{N}}}\Big[|\hat{U}_{N}(k,\omega)|^{2}\Big]\leq\Big(1+\frac{8}{|2-e^{2\pi ik\theta_{1}}-e^{2\pi ik\theta_{2}}|}\Big)N\leq\Big(1+\frac{1}{\|k\theta_{1}\|^{2}+\|k\theta_{2}\|^{2}}\Big)N, \tag{4.19}$$

where $\|\xi\|=\min_{n\in{\mathbb{Z}}}|\xi-n|$ denotes the distance between $\xi$ and its nearest integer.

### Proof.

Observe that

$$|{\hat{U}}_{N}(k,\omega)|^{2}=\Big|\sum_{j=1}^{N}e^{2\pi iky_{j}}\Big|^{2}=N+2\ {\rm Re\ }\Big(\sum_{1\leq j<\ell\leq N}e^{2\pi ik(y_{\ell}-y_{j})}\Big).$$

If we write $r=\ell-j$ then $y_{\ell}-y_{j}$ is a sum of $r$ random variables each taking the values $\theta_{1}$ or $\theta_{2}$ with equal probability. Thus

$${\mathbb{E}}_{\omega_{N}}\Big[e^{2\pi ik(y_{\ell}-y_{j})}\Big]=\Big(\frac{e^{2\pi ik\theta_{1}}+e^{2\pi ik\theta_{2}}}{2}\Big)^{\ell-j}.$$

Since for $1\leq r\leq N$ there are $N-r$ pairs $1\leq j<\ell\leq N$ with $\ell-j=r$, we conclude that

$${\mathbb{E}}_{\omega_{N}}\Big[|{\hat{U}}_{N}(k,\omega)|^{2}\Big]=N+2\ {\rm Re\ }\Big(\sum_{r=1}^{N}(N-r)\Big(\frac{e^{2\pi ik\theta_{1}}+e^{2\pi ik\theta_{2}}}{2}\Big)^{r}\Big).$$

This proves (4.18).

For any $z\neq 1$ we note that

$$\sum_{r=1}^{N}(N-r)z^{r}=\frac{(N-1)z-Nz^{2}+z^{N+1}}{(1-z)^{2}},$$

and so, if $|z|\leq 1$ and $z\neq 1$ we get that

$$\Big|\sum_{r=1}^{N}(N-r)z^{r}\Big|\leq\frac{N|z-z^{2}|+|z-z^{N+1}|}{|1-z|^{2}}\leq\frac{2N}{|1-z|}. \tag{4.20}$$

If at least one of $\theta_{1}$ or $\theta_{2}$ is irrational, then for non-zero $k$ we have that $e^{2\pi ik\theta_{1}}+e^{2\pi ik\theta_{2}}\neq 2$, and of course $|e^{2\pi i\theta_{1}}+e^{2\pi i\theta_{2}}|\leq 2$. Combining (4.18), and (4.20) with $z=(e^{2\pi ik\theta_{1}}+e^{2\pi ik\theta_{2}})/2$, we obtain that

$${\mathbb{E}}_{\omega_{N}}\Big[|{\hat{U}}_{N}(k,\omega)|^{2}\Big]\leq\Big(1+\frac{8}{|2-e^{2\pi ik\theta_{1}}-e^{2\pi ik\theta_{2}}|}\Big)N.$$

For $|\xi|\leq 1/2$ note that $\sin^{2}(\pi\xi)\geq 4\xi^{2}$ and so

$$\begin{aligned}|2-e^{2\pi ik\theta_{1}}-e^{2\pi ik\theta_{2}}|&\geq&2-\cos(2\pi k\theta_{1})-\cos(2\pi k\theta_{2})\\ &=&2\left(\sin^{2}(\pi k\theta_{1})+\sin^{2}(\pi k\theta_{2})\right)\geq 8\left(\|k\theta_{1}\|^{2}+\|k\theta_{2}\|^{2}\right),\end{aligned}$$

which completes the proof of (4.19).     

### Proof of Theorem 4.1

We suppose that at least one of $\theta_{1}$ or $\theta_{2}$ is irrational. We claim that for each nonzero $k$ there holds

$${\rm Prob}_{\omega}\Big[\lim_{N\to\infty}\frac{1}{N}|\hat{U}_{N}(k,\omega)|=0\Big]=1. \tag{4.21}$$

Thus, for each fixed non-zero integer $k$, there is a probability one set of $\omega$ such that

$\lim_{N\to\infty}\frac{1}{N}|{\hat{U}}_{N}(k,\omega)|=0$. Since the set of non-zero integers $k$ is countable, it follows that the set of all $\omega$ for which $\lim_{N\to\infty}\frac{1}{N}|{\hat{U}}_{N}(k,\omega)|=0$ holds simultaneously for all non-zero integers $k$ still has probability one. (Its complement is a countable union of sets of measure zero.) Now by Weyl’s criterion (Proposition  3.1(2)) all such $\omega$ are uniformly distributed modulo one. Proposition  3.1(4) then yields (4.17) with probability one.

To prove (4.21) it suffices to show that for each $1\geq\delta>0$

$$P_{\delta}:={\rm Prob}_{{\omega}}\Big[\limsup_{N\to\infty}\frac{1}{N}|\hat{U}_{N}(k,\omega)|\geq\delta\Big]=0. \tag{4.22}$$

For $j\geq 1$ set $N_{j}:=\left\lfloor\frac{1}{(1-\frac{\delta}{2})^{j}}\right\rfloor$. If $N_{j}\leq N<N_{j+1}$ is such that $|{\hat{U}}_{N}(k,\omega)|\geq\delta N$, then we see that

$$|{\hat{U}}_{N_{j}}(k,\omega)|\geq|{\hat{U}}_{N}(k,\omega)|-\Big|\sum_{\ell=N_{j}+1}^{N}e^{2\pi iky_{\ell}}\Big|\geq\delta N-(N-N_{j})\geq N_{j}-\Big(\frac{1-\delta}{1-\frac{\delta}{2}}\Big)N_{j}\geq\frac{\delta}{2}N_{j}.$$

Therefore, for any $B\geq 1$,

$$P_{\delta}\leq{\rm Prob}_{\omega}\Big[\limsup_{j\to\infty}\frac{1}{N_{j}}|{\hat{U}}_{N_{j}}(k,\omega)|\geq\frac{\delta}{2}\Big]\leq\sum_{j=B}^{\infty}{\rm Prob}_{\omega}\Big[|{\hat{U}}_{N_{j}}(k,\omega)|\geq\frac{\delta N_{j}}{2}\Big]. \tag{4.23}$$

Now

$${\rm Prob}_{\omega}\Big[|{\hat{U}}_{N_{j}}(k,\omega)|\geq\frac{\delta N_{j}}{2}\Big]\leq\Big(\frac{\delta N_{j}}{2}\Big)^{-2}E_{\omega}\Big[|{\hat{U}}_{N_{j}}(k,\omega)|^{2}\Big],$$

and by Lemma 4.1 this is

$$\leq\frac{4}{\delta^{2}}\Big(1+\frac{1}{\|k\theta_{1}\|^{2}+\|k\theta_{2}\|^{2}}\Big)\frac{1}{N_{j}}.$$

We use this in (4.23), and obtain that for any $B\geq 1$,

$$P_{\delta}\leq\frac{4}{\delta^{2}}\Big(1+\frac{1}{\|k\theta_{1}\|^{2}+\|k\theta_{2}\|^{2}}\Big)\sum_{j=B}^{\infty}\frac{1}{N_{j}}.$$

Since the $N_{j}$ grow exponentially, letting $B\to\infty$ we may conclude that $P_{\delta}=0$. This establishes (4.22), and (4.21) and the Theorem follows.     \

For general non-rational pairs $(\theta_{1},\theta_{2})$ the convergence rate to zero in (4.17), or equivalently (4.21), can be arbitrarily slow. To obtain explicit bounds on the convergence rate in (4.17) one must impose restrictions on the Diophantine approximation properties of the numbers $\theta_{1}$ and $\theta_{2}$. The following definition has been much used in connection with “small divisors” problems in dynamical systems, cf. Herman [8], Yoccoz [27], [28], and in number theoretical dynamics cf. Marklof [16].

**Definition 4.1** A real number $\theta$ is said to be Diophantine with exponent $\alpha$ if there is a positive constant $C(\theta)$ such that for all integers $k\geq 1$

$$\|k\theta\|\geq C(\theta)|k|^{-\alpha}. \tag{4.24}$$

Any real number that is Diophantine with some positive exponent $\alpha$ is irrational; necessarily $\alpha\geq 1$. For any $\alpha>1$, the set of real numbers that are Diophantine with exponent $\alpha$ has full Lebesgue measure. In fact the exceptional set of real numbers that are not Diophantine with a given exponent $\alpha>1$ has Hausdorff dimension $f(\alpha)$ with $f(\alpha)<1$. Liouville numbers are those real numbers that are not Diophantine for any finite exponent, and they form an uncountable set of Hausdorff dimension zero. The set of real numbers that are Diophantine with exponent $\alpha=1$ comprise the badly approximable numbers, and these form a set of Hausdorff dimension one but Lebesgue measure zero.

In this paper we use the following generalization of this notion to simultaneous approximation, which is the complement of the notion of $d$-dimensional very well approximable vectors appearing in Schmidt [24].

**Definition 4.2** The vector $(\theta_{1},\theta_{2},..,\theta_{d})$ of real numbers is said to be $d$-dimensional Diophantine with exponent $\alpha$ if there is a positive constant $C(\theta_{1},\theta_{2},...,\theta_{d})$ such that for all integers $k\geq 1$

$$\max(\|k\theta_{1}\|,\|k\theta_{2}\|,...,\|k\theta_{d}\|)\geq C(\theta_{1},\theta_{2},...,\theta_{d})k^{-\alpha}. \tag{4.25}$$

This notion has been used in the dynamical system context by Marklof [17], [18]. Here we use the case $d=2$. The multidimensional notion is less restrictive than the case $d=1$ in the sense that if any $\theta_{i}$ is one-dimensional Diophantine with exponent $\alpha$, then the vector $(\theta_{1},...,\theta_{d})$ will be $d$-dimensional Diophantine with the same or smaller exponent.

The next result gives bounds on the expected size of the discrepancy of a finite initial segment of this stochastic process, under suitable Diophantine conditions on $(\theta_{1},\theta_{2})$.

**Theorem 4.2** Suppose that the pair $(\theta_{1},\theta_{2})$ is two-dimensional Diophantine with exponent $\alpha$. Then there is a constant $C_{2}(\theta_{1},\theta_{2})$ such that for all $N\geq 1$,

$${\mathbb{E}}_{\omega_{N}}[D(\{y_{1},y_{2},...,y_{N}\})]\leq C_{2}(\theta_{1},\theta_{2})N^{-\frac{1}{2(1+\alpha)}}. \tag{4.26}$$

### Proof.

The Erdős-Turan inequality (Proposition  3.2) gives that for any $K$,

$${\mathbb{E}}_{\omega_{N}}[D(\{y_{1},...,y_{N}\})]\leq\frac{1}{K+1}+3\sum_{k=1}^{K}\frac{1}{kN}{\mathbb{E}}_{\omega_{N}}[|\hat{U}_{N}(k,\omega)|]. \tag{4.27}$$

By the Cauchy-Schwarz inequality, (4.19), and the definition of the two-dimensional Diophantine property we have that

$${\mathbb{E}}_{\omega_{N}}[|\hat{U}_{N}(k,\omega)|]\leq\Big({\mathbb{E}}_{\omega_{N}}\Big[|\hat{U}_{N}(k,\omega)|^{2}\Big]\Big)^{\frac{1}{2}}\leq(1+C(\theta_{1},\theta_{2})^{-2}k^{2\alpha})^{\frac{1}{2}}\sqrt{N}. \tag{4.28}$$

Using this in (4.27) we obtain that for an appropriate constant $C_{1}(\theta_{1},\theta_{2})$,

$$E_{\omega_{N}}[D(\{y_{1},...,y_{N}\})]\leq\frac{1}{K+1}+C_{1}(\theta_{1},\theta_{2})\frac{K^{\alpha}}{\sqrt{N}}.$$

Choosing $K=N^{\frac{1}{2(1+\alpha)}}$ we obtain the Theorem.     \

### Remark.

The stochastic process studied in this section can be reformulated in terms of the iterates of a skew-product dynamical system, as defined in Cornfeld, Fomin and Sinai [5, Chap. 10] and Petersen [21]. Let $\Sigma=\{0,1\}^{{{\mathbb{N}}}}$ denote the set of all zero-one sequences ${\bf s}=(s_{0},s_{1},s_{2},...)$, with the product topology, which is a compact space with natural invariant measure, and let $S:\Sigma\to\Sigma$ be the shift operator $S(s_{0},s_{{1}},s_{2},...)=(s_{1},s_{2},s_{3},...)$. The skew-product dynamical system $T:\Sigma\times{\mathbb{T}}\to\Sigma\times{\mathbb{T}}$ over the base $\Sigma$, with fibers ${\mathbb{T}}={\mathbb{R}}/{\mathbb{Z}}$, is defined by

$$T({\bf s},x):=(S({\bf s}),x+f(s_{0})(\bmod 1)),$$

with $f(0)=\theta_{1},f(1)=\theta_{2}$, respectively. Here the initial condition is $({\bf s}^{(0)},x_{0})$, with ${\bf s}^{(0)}\in\Sigma$ being a random starting point. The invariant measure on $\Sigma\times{\mathbb{T}}$ is the product measure, using Lebesgue measure on ${\mathbb{T}}$, and $T$ is ergodic with respect to this measure if at least one of $\theta_{1}$ and $\theta_{2}$ is irrational. The initial result of this section (Theorem  4.1) shows weak convergence of almost all orbits to Lebesgue measure on ${\mathbb{T}}$ for the dynamical system. This result is true in great generality for ergodic skew products. However the detailed result on rate of convergence to Lebesgue measure (Theorem  4.2) relies on specific properties of this dynamical system.

## 5 Application to the $3x+1$ map

We can describe the $3x+1$ iteration applied to an integer $m$ in terms of the parity of its iterates. We set $T^{(0)}(m)=m$ and define the parity sequence $\{b_{k}(m):k\geq 0\}$ with each $b_{k}(m)\in\{0,1\}$ by

$$b_{k}(m)\equiv T^{(k)}(m)~(\bmod~2). \tag{5.29}$$

**Proposition 5.1** (1) The $k$-th iterate $T^{{(k)}}(m)$ for $k\geq 1$ has the form

$$T^{(k)}(m)=\frac{3^{b_{0}(m)+...+b_{k-1}(m)}}{2^{k}}m+R_{k}(m) \tag{5.30}$$

in which the remainder term

$$R_{k}(m):=\sum_{j=0}^{k-1}b_{j}(m)\frac{3^{b_{j+1}(m)+...+b_{k-1}(m)}}{2^{k-j}} \tag{5.31}$$

depends only on $m\pmod{2^{k}}$.

\(2\) Each $b_{k}(m)$ depends only on $m\pmod{2^{k+1}}$. For each vector $(b_{0},b_{1},...,b_{{N-1}})\in\{0,1\}^{N}$ there is a unique residue class $m~(\bmod~2^{N})$ such that

$$b_{k}(m)=b_{k}~~\mbox{for}~~0\leq k\leq N-1. \tag{5.32}$$

### Proof.

\(1\) This is easily proved by induction on $k$, see Lagarias [14, (2.6)].

\(2\) This is also proved by induction on $k$, see Lagarias [14, Theorem B].     \

We define $x_{k}(m)=T^{(k)}(m)$ and view

$$\tilde{x}_{k}(m):=\frac{3^{b_{0}(m)+...+b_{k-1}(m)}}{2^{k}}m \tag{5.33}$$

as an approximation to $x_{k}(m)$. Viewing the base $B\geq 2$ as fixed, we set $y_{k}(m):=\log_{B}x_{k}(m)$ and the main result will concern the discrepancy of most sets ${\cal Y}_{N}(m):=\{y_{1}(m),...,y_{N}(m)\}$. We approximate the $y_{k}(m)$ by

$$\tilde{y}_{k}(m) := \log_{B}\tilde{x}_{k}(m)=\log_{B}m+\Big(\sum_{j=0}^{k-1}b_{j}(m)\Big)\log_{B}3-k\log_{B}2. \tag{5.34}$$

and we will study the sets $\tilde{{\cal Y}}_{N}(m):=\{\tilde{y}_{1}(m),...,\tilde{y}_{N}(m)\})$ for variable $m$ as realizations of a stochastic process of the kind treated in §4.

The following lemma shows that the error of approximation of ${\cal Y}_{N}(m)$ by $\tilde{{\cal Y}}_{N}(m)$ is exponentially small in $N$ for most $m$.

**Lemma 5.1** Let the integer $B\geq 2$ be fixed. There exists an exceptional subset $E_{B}(N)$ of integers $1\leq m\leq 2^{N}$ such that

$$|E_{B}(N)|\leq 2^{1+\frac{99}{100}N},$$

and such that if $1\leq m\leq 2^{N}$ is not in $E_{B}(N)$ then

$$|y_{k}(n)-\tilde{y}_{k}(n)|\leq 2^{1-\frac{1}{100}N}~~\mbox{for}~~1\leq k\leq N, \tag{5.35}$$

for every $n\equiv m\pmod{2^{N}}$.

### Proof.

We will prove more, and show that the set $E_{B}(N)$ may be taken to be the set of integers $1\leq m\leq 2^{N}$ such that either $m\leq 2^{\frac{99}{100}N}$, or $b_{0}(m)+\ldots+b_{N-1}(m)\leq\frac{2}{5}N$. Since all $2^{N}$ possible choices for the parities $b_{0}(m)$, $\ldots$, $b_{N-1}(m)$ occur exactly once, we see that the number of $m$ satisfying the second criterion above is $\leq\sum_{j\leq\frac{2}{5}N}{{N}\choose{j}}\leq 2^{H(\frac{2}{5})N}\leq 2^{\frac{99}{100}N}$, where $H(x)=-x\log_{2}x-(1-x)\log_{2}(1-x)$ is the binary entropy function. Thus $|E_{B}(N)|\leq 2^{1+\frac{99}{100}N}$, as desired. It remains now to show (5.35) holds for $m\notin E_{B}(N)$.

Suppose now that $m\notin E_{B}(N)$ and that $n\equiv m\pmod{2^{N}}$. Proposition  5.1 gives that $b_{k-1}(n)=b_{k-1}(m)$ and $R_{k}(n)=R_{k}(m)$ for $1\leq k\leq N$. Observe that

$$\frac{x_{k}(n)}{\tilde{x}_{k}(n)}=1+\frac{R_{k}(n)}{\tilde{x}_{k}(n)}=1+\frac{R_{k}(m)}{\tilde{x}_{k}(n)}\leq 1+\frac{R_{k}(m)}{\tilde{x}_{k}(m)}=\frac{x_{k}(m)}{\tilde{x}_{k}(m)},$$

from which it follows that $y_{k}(n)-\tilde{y}_{k}(n)\leq y_{k}(m)-\tilde{y}_{k}(m)$. Thus it suffices to verify (5.35) for $n=m$.

From (5.31) we see that

$$R_{k}(m)\leq\sum_{j=0}^{k-1}\frac{3^{k-j-1}}{2^{k-j}}\leq\Big(\frac{3}{2}\Big)^{k}.$$

Applying this bound together with $\log(1+\xi)\leq\xi$, we obtain that

$$y_{k}(m)-\tilde{y}_{k}(m)=\log_{B}\Big(1+\frac{R_{k}(m)}{\tilde{x}_{k}(m)}\Big)\leq\frac{1}{\log B}\frac{R_{k}(m)}{\tilde{x}_{k}(m)}\leq\frac{1}{\log B}\frac{1}{m}3^{k-b_{0}(m)-\ldots-b_{k-1}(m)}. \tag{5.36}$$

Since $m\notin E_{B}(N)$ we have that $m>2^{\frac{99}{100}N}$, and in addition that

$$k-\sum_{j=0}^{k-1}b_{j}(m)=\sum_{j=0}^{k-1}(1-b_{j}(m))\leq\sum_{j=0}^{N-1}(1-b_{j}(m))\leq N-\frac{2}{5}N=\frac{3}{5}N.$$

Thus from (5.36) we deduce for $m\notin E_{B}(N)$ that

$$y_{k}(m)-\tilde{y}_{k}(m)\leq\frac{1}{\log B}2^{-\frac{99}{100}N}3^{\frac{3}{5}N}\leq 2^{1-\frac{1}{100}N},$$

(since $3^{\frac{3}{5}}<2^{\frac{98}{100}}$) which proves the Lemma.     \

We wish to bound the discrepancy of most sets $\tilde{{\cal Y}}_{N}(m)$, viewed over a range $1\leq m\leq X$, with $X\geq 2^{N}$. We will study the translated sets

$$\tilde{{\cal Y}}_{N}^{\ast}(m):=\tilde{{\cal Y}}_{N}(m)-\log_{B}m, \tag{5.37}$$

so that the initial element $\tilde{y}_{0}^{\ast}(m)$ is zero. Since the discrepancy function is translation invariant we have that

$$D(\tilde{{\cal Y}}_{N}^{\ast}(m))=D(\tilde{{\cal Y}}_{N}(m)) \tag{5.38}$$

Note also that $\tilde{{\cal Y}}_{N}^{\ast}(m)=\tilde{{\cal Y}}_{N}^{\ast}(m+2^{N})$ and so it will suffice to consider the range $1\leq m\leq 2^{N}$.

**Lemma 5.2** Let $B\geq 2$ and $N\geq 1$ be fixed. Then the ensemble $\{\tilde{{\cal Y}}_{N}^{\ast}(m):~1\leq m\leq 2^{N}\}$ of $2^{N}$ sequences of length $N$ is identical in distribution with the distribution $\omega_{N}$ of the first $N$ elements of the stochastic process ${\cal P}(\theta_{1},\theta_{2},y_{0}=0)$, with parameters $\theta_{1}=\log_{B}\frac{3}{2}$ and $\theta_{2}=\log_{B}\frac{1}{2}$.

### Proof.

From the definitions we see easily that $\tilde{y}_{k}^{\ast}(m)=\tilde{y}_{k-1}^{\ast}(m)+\theta_{1}$ if $b_{k-1}(m)=1$, and that $\tilde{y}_{k}^{\ast}(m)=\tilde{y}_{k-1}^{\ast}(m)+\theta_{2}$ if $b_{k-1}(m)=0$. Proposition  5.1(2) shows that for $1\leq m\leq 2^{N}$ all possible patterns $(b_{0},b_{1},...,b_{N-1})$ occur exactly once. This corresponds exactly to independent draws in the stochastic process ${\cal P}(\theta_{1},\theta_{2},y_{0}=0)$; the $2^{N}$ possible sequences $\omega_{N}$ of length $N$ of ${\cal P}(\theta_{1},\theta_{2},y_{0}=0)$ have equal probabilities and match the sequences above.     \

**Lemma 5.3** For each real $B>1$ the pair $(\theta_{1},\theta_{2})=(\log_{B}\frac{3}{2},\log_{B}\frac{1}{2})$ is two-dimensional Diophantine with exponent $7.616$.

### Proof.

We invoke a result of Rhin [22] (see inequality (8) there) obtained using Padé approximation methods: There exists a positive constant $C$ such that for integers $u_{0}$, $u_{1}$ and $u_{2}$ with $\max(|u_{1}|,|u_{2}|)\geq 1$ we have

$$|u_{0}+u_{1}\log 2+u_{2}\log 3|\geq C\Big(\max(|u_{1}|,|u_{2}|)\Big)^{-7.616}. \tag{5.39}$$

Let $k$ be a large positive integer and suppose that $\ell_{1}$ is the nearest integer to $k\theta_{1}$ and that $-\ell_{2}$ is the nearest integer to $k\theta_{2}$. Thus $|k\theta_{1}-\ell_{1}|=\|k\theta_{1}\|$ and $|k\log_{B}2-\ell_{2}|=|k\theta_{2}+\ell_{2}|=\|k\theta_{2}\|$. Note that both $\ell_{1}$ and $\ell_{2}$ are positive and roughly of size $k$. On the one hand we see that

$$\Big|\frac{\log(3/2)}{\log 2}-\frac{\ell_{1}}{\ell_{2}}\Big|=\Big|\frac{\ell_{2}k\log_{B}(3/2)-\ell_{1}k\log_{B}2}{k\ell_{2}\log_{B}2}\Big|\leq\frac{\ell_{2}\|k\theta_{1}\|+\ell_{1}\|k\theta_{2}\|}{k\ell_{2}\log_{B}2}.$$

On the other hand we see that by (5.39)

$$\Big|\frac{\log(3/2)}{\log 2}-\frac{\ell_{1}}{\ell_{2}}\Big|=\Big|\frac{\ell_{2}\log 3-(\ell_{1}+\ell_{2})\log 2}{\ell_{2}\log 2}\Big|\geq C\frac{(\ell_{1}+\ell_{2})^{-7.616}}{\ell_{2}\log 2}.$$

Since $\ell_{1}$ and $\ell_{2}$ are roughly of size $k$, combining the above two statements immediately gives the Lemma.     

### Proof of Theorem 2.1.

We view the integer $B\geq 2$ and $N\geq 1$ as fixed. Consider the realizations $\omega_{N}$ of the stochastic process ${\cal P}(\theta_{1},\theta_{2},y_{0}=0)$ with $\theta_{1}=\log_{B}\frac{3}{2}$ and $\theta_{2}=\log_{B}\frac{1}{2}$. By Lemma 5.3 and Theorem 4.2 we obtain that (with $\alpha=7.616$)

$${\mathbb{E}}_{\omega_{N}}[D(\{y_{1},\ldots,y_{N}\})]\leq CN^{-\frac{1}{2(1+\alpha)}}\leq CN^{-\frac{1}{18}},$$

for an appropriate positive constant $C$. Using Markov’s inequality that ${\rm Prob}[Y\geq a]\leq\frac{{\mathbb{E}}[Y]}{a}$ for a nonnegative random variable $Y$, we deduce that

$${\rm Prob}\Big[D(\{y_{1},\ldots,y_{n}\})\geq N^{-\frac{1}{36}}\Big]\leq CN^{-\frac{1}{36}}.$$

Invoking Lemma 5.2 we conclude that the exceptional set of $m$ with $1\leq m\leq 2^{N}$ such that $D(\tilde{{\cal Y}}_{N}(m))\geq N^{-\frac{1}{36}}$ has cardinality at most $CN^{-\frac{1}{36}}2^{N}$. By Lemma 5.1 we know that for most $1\leq m\leq 2^{N}$ the sets ${\cal Y}_{N}(m)$ and $\tilde{{\cal Y}}_{N}(m)$ are very close term by term, and by Proposition 3.3 for such $m$ the discrepancies $D({\cal Y}_{N}(m))$ and $D(\tilde{{\cal Y}}_{N}(m))$ are very nearly equal. Thus we may deduce that the exceptional set of $m$ with $1\leq m\leq 2^{N}$ such that

$$D({\cal Y}_{N}(m))\geq N^{-\frac{1}{36}}+2^{2-\frac{1}{100}N}$$

has cardinality at most

$$CN^{-\frac{1}{36}}2^{N}+2^{1+\frac{99}{100}N}.$$

This easily gives the conclusion of the theorem for $X=2^{N}$.

It remains to treat the case $X>2^{N}$. Suppose $\ell 2^{N}<X\leq(\ell+1)2^{N}$, for some $\ell\geq 1$. Since the discrepancies $D(\tilde{{\cal Y}}_{N}(m))$ are periodic $\pmod{2^{N}}$ we see that the exceptional set of $m\leq X$ with large discrepancy contains no more than $\ell+1$ times the number of exceptional $m\leq 2^{N}$. This completes the proof.     \

Acknowledgements. We thank Jens Marklof for interesting discussions on this problem, and the reviewer for helpful comments and references. Both authors are partially supported by NSF grants.

## References

- [1]  F. Benford, The law of anomalous numbers, Proc. Amer. Phil. Soc. 78 (1938), 551–572.
- [2]  A. Berger, Multi-dimensional dynamical systems and Benford’s law, Discrete Contin. Dyn. Sys. 13 (2005), 219–237.
- [3]  A. Berger, L. Bunimovich and T. Hill, One-dimensional dynamical systems and Benford’s law, Trans. Amer. Math. Soc. 357 (2005), 197–219.
- [4]  K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model, Theory of Probability and its Applications 45, No. 2 (2000), 300–310.
- [5]  I. P. Cornfeld, S. V. Fomin and Ya. G. Sinai, Ergodic Theory, Springer-Verlag, New York 1982.
- [6]  P. Diaconis, The distribution of leading digits and uniform distribution mod 1, Ann. Prob. 5 (1977), 72–81.
- [7]  M. Drmota and R. F. Tichy, Sequences, Discrepancies and Applications, Lecture Notes in Math. 1651, Springer-Verlag: New York 1997.
- [8] M-R. Herman, Sur la conjugaison différentiable des difféomorphismses du cercle à des rotations, Publ. Math. IHES, No. 49 (1979), 5–233.
- [9]  T. Hill, Base-invariance implies Benford’s law, Proc. Amer. Math. Soc. 123 (1995), 187–195.
- [10]  T. Hill, A statistical derivation of the significant digit law, Statistical Science 86 (1996), 358–363.
- [11]  A. V. Kontorovich and S. J. Miller, Benford’s law, values of $L$-functions and the $3X+1$ problem, Acta Arithmetica 120 (2005), 269–297.
- [12]  A. V. Kontorovich and Ya. G. Sinai, Structure theorem for $(d,g,h)$-maps, Bull. Braz. Math. Soc. 33 (2002), 213–224.
- [13]  L. Kuipers and H. Niederreiter, Uniform Distribution of Sequences, John Wiley & Sons: New York 1974.
- [14]  J. C. Lagarias, The $3x+1$ problem and its generalizations, Amer. Math. Monthly 92 (1985), 3–23.
- [15]  J. C. Lagarias and A. Weiss, The $3X+1$ problem: two stochastic models, Ann. Applied Prob. 2 (1992), 329–361.
- [16]  J. Marklof, Pair correlation densities of inhomogeneous quadratic forms, Ann. Math. 158 (2003), 419–471.
- [17]  J. Marklof, Pair correlation densities of inhomogeneous quadratic forms II, Duke Math. J. 115 (2002) 409–434. (Correction, ibid 120 (2003), 227–228).
- [18]  J. Marklof, Mean square value of exponential sums related to the representation of integers as sums of squares, Acta Arith. 117 (2005), no. 4, 353–370.
- [19]  H. L. Montgomery, Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis, CBMS Regional Conference Series No. 84, Amer. Math. Soc.: Providence, RI 1994.
- [20] Simon Newcomb, Note on the frequency of use of the different digits in natural numbers, Amer. J. Math. 4 (1881) 39–40.
- [21]  K. R. Petersen, Ergodic Theory, Corrected reprint, Cambridge Univ. Press: Cambridge 1989.
- [22]  G. Rhin, Approximants de Padé et mesures effectives d’irrationalité, in: Séminaire de Théorie des Nombres, Paris 1985-1986, pp. 155–164, Progress in Mathematics, Vol. 71, Birkhäuser, Boston 1987.
- [23]  E. Roosendaal, private communication ($n=72,19136,41637,72362,71195\approx 7.2\cdot 10^{21}$).
- [24]  W. Schmidt, Approximation by algebraic numbers, Enseignement Math. 17 (1971), 187–253.
- [25] Ya. G. Sinai, Statistical $(3x+1)$ problem. Dedicated to the memory of Jürgen K. Moser, Comm. Pure Appl. Math. 56 (2003), 1016–1028.
- [26]  G. J. Wirsching, The Dynamical System Generated by the $3n+1$ Function, Lecture Notes in Math. 1681, Springer-Verlag: New York 1998.
- [27] J.-C. Yoccoz, Conjugaison différentiable des difféomorphismes du cercle dont le nombre de rotation vérifie une condition diophantienne, Ann. Sci. École Norm. Sup. (4) 17 (1984), 333–359.
- [28] J.-C. Yoccoz, Analytic linearization of circle diffeomorphisms, in: Dynamical systems and small divisors (Certraro, 1998)), Lecture Notes in Math. 1784, Springer-Verlag: New York 2002, pp. 125–173.

Jeffrey C. Lagarias\
Dept. of Mathematics\
The University of Michigan\
Ann Arbor, MI 48109-1043\
email: lagarias@umich.edu\

K. Soundararajan\
Dept. of Mathematics\
The University of Michigan\
Ann Arbor, MI 48109-1043\
email: ksound@umich.edu
