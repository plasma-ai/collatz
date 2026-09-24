Ternary Expansions of Powers of $2$\

Jeffrey C. Lagarias[^1]\

Dept. of Mathematics

University of Michigan

Ann Arbor, MI 48109-1109

(To Mel Nathanson on his 60-th birthday)

(July 11, 2008 )

ABSTRACT

P. Erdős asked how frequently does $2^{n}$ have a ternary expansion that omits the digit $2$. He conjectured that this holds only for finitely many values of $n$. We generalize this question to consider iterates of two discrete dynamical systems. The first considers truncated ternary expansions of real sequences $x_{n}(\lambda)=\lfloor\lambda 2^{n}\rfloor$, where $\lambda>0$ is a real number, along with its untruncated version, while the second considers $3$-adic expansions of sequences $y_{n}(\lambda)=\lambda 2^{n}$, where $\lambda$ is a $3$-adic integer. We show in both cases that the set of initial values having infinitely many iterates that omit the digit $2$ is small in a suitable sense. For each nonzero initial value we obtain an asymptotic upper bound as $k\to\infty$ on the the number of the first $k$ iterates that omit the digit $2$. We also study auxiliary problems concerning the Hausdorff dimension of intersections of multiplicative translates of $3$-adic Cantor sets.

## 1 Introduction

P. Erdős [4] asked the question of when the ternary expansion of $2^{n}$ omits the digit $2$. This happens for $2^{0}=(1)_{3},$ $2^{2}=4=(11)_{3}$ and $2^{8}=256=(100111)_{3}$. He conjectured that it does not happen for all $n\geq 9$, and commented that: “As far as I can see, there is no method at our disposal to attack this conjecture.” This question was initially studied by Gupta [12] who found by a sieving procedure that there are no other solutions for $n<4374$. In 1980 Narkiewicz [18] showed that the number

$$N_{1}(X):=\#\{n\leq X:~\mbox{the~ ternary ~expansion}~(2^{n})_{3}~\mbox{omits~the~digit}~2\}.$$

has $N_{1}(X)\leq 1.62X^{\alpha_{0}}$ with $\alpha_{0}=\log_{3}2\approx 0.63092$. The Erdős question remains open and has appeared in several problem lists, e.g. Erdős and Graham [5] and Guy [13, Problem B33]. In this paper we call the ”Conjecture of Erdős” the weaker assertion that there are only finitely many exponents $n$ such that the ternary expansion $(2^{n})_{3}$ of $2^{n}$ omits the digit $2$.

This paper considers analogues of the conjecture of Erdős for iterates of two discrete dynamical systems, one acting on the real numbers and the other acting on the $3$-adic integers, with an additional degree of freedom given by a parameter $\lambda$ specifying the initial condition. In both dynamical systems the parameter value $\lambda=1$ recovers the original sequence $\{2^{n}:n\geq 0\}$ of Erdős as a forward orbit of the dynamics.

The first dynamical system is $y\mapsto 2y$ acting on the real numbers, which is a homeomorphism of ${\mathbb{R}}$ that is an expanding map. It produces a sequence of iterates $y_{n}=2^{n}y_{0}$ starting from $y_{0}=\lambda$. The real dynamical system concerns the iterates $y_{n}$. We also consider an associated dynamical system which gives integers, by applying the floor operator, obtaining the sequence $x_{n}=\lfloor y_{n}\rfloor$; that is,

$$x_{n}=x_{n}(\lambda):=\lfloor\lambda 2^{n}\rfloor,~~~~~\mbox{for}~~n\geq 0. \tag{1.1}$$

We call this the truncated real dynamical system. Strictly speaking the truncated real dynamical system has forward orbits involving two variables $O^{+}(\lambda):=\{(y_{n}(\lambda),x_{n}(\lambda)):n\geq 0\}$, with $\{y_{n}(\lambda)\}$ driving the dynamics. However the expanding nature of the map $y\mapsto 2y$ implies that the integer sequence $\{x_{n}(\lambda):n\geq 0\}$ contains enough information to uniquely determine the initial condition $\lambda$ of the iteration; here we consider the ternary expansions of the $x_{n}(\lambda)$.

The second dynamical system is $y\mapsto 2y$ acting on the $3$-adic integers ${\mathbb{Z}}_{3}$, which is a 3-adic measure-preserving homeomorphism of ${\mathbb{Z}}_{3}$. It produces a sequence of iterates $y_{n}=2^{n}y_{0}$ starting from the initial condition $y_{0}=\lambda$. We write

$$y_{n}=y_{n}(\lambda)=\lambda 2^{n},~~~~~\mbox{for}~~n\geq 0, \tag{1.2}$$

In this case we study membership of values $y_{n}(\lambda)$ in the subset $\Sigma_{3,\bar{2}}$ of all $3$-adic integers whose $3$-adic expansion omits the digit $2$; this is the multiplicative translate $\frac{1}{2}\Sigma_{3,\bar{1}}$ of the $3$-adic analogue $\Sigma_{3,\bar{1}}$ of the classical ”middle-third” Cantor set.

In the real number case dynamical systems of a related nature have been studied by several authors. Flatto, Lagarias and Pollington [8] introduced a parameter $\lambda$ in similar questions concering the fractional parts of the sequences $\{\{\lambda\xi^{n}\}\}$, for fixed $\xi>1$, with the aim of proving results for the parameter value $\lambda=1$ by proving universal results valid for all parameter values $\lambda>0$. Recently Dubickas and Novickas [3] considered the prime or compositeness properties of integers occurring in truncated recurrence sequences, including $\lfloor\lambda 2^{n}\rfloor$ as a particularly simple case. Dubickas [2] further extends both these results to certain $\lambda$ that are real algebraic numbers.

The paper contains both results and conjectures;. We now state them in detail.

### 1.1 Truncated Real Dynamical System: Results

For the truncated real dynamical system $x_{n}=\lfloor\lambda 2^{n}\rfloor$, we show that there is a uniform asymptotic upper bound valid for all nonzero $\lambda$ on the number of $n\leq X$ for which $(\lfloor\lambda 2^{n}\rfloor)_{3}$ omits the digit $2$. Let $(k)_{3}$ denote the ternary digit expansion of the integer $k$.

**Theorem 1.1** For each $\lambda>0$, the upper bound

$$N_{\lambda}(X):=\#\{n:~1\leq n\leq X~\mbox{and}~(\lfloor\lambda 2^{n}\rfloor)_{3}~\mbox{omits~the~digit~2}\}\leq 25X^{0.9725} \tag{1.3}$$

holds for all all sufficiently large $X\geq n_{0}(\lambda).$

In the complementary direction, the function $N_{\lambda}(X)$ is not always bounded. The next result shows there exist uncountably many $\lambda>0$ such that the sequence $x_{n}(\lambda)$ contains infinitely many integers omitting the digit $2$ in their ternary expansion.

**Theorem 1.2** There exists an infinite sequence $S=\{n_{k}:k\geq 1\}$ satisfying $n_{1}=2$ and

$$2^{\frac{1}{14}(n_{k-1}+2k-7)}\leq n_{k}\leq 2^{27(n_{k-1}+2k+6)}, \tag{1.4}$$

having the following property: The set of real numbers $\Sigma(S)$ consisting of all $\lambda>0$ for which all the integers $\{x_{n}(\lambda):=\lfloor\lambda 2^{n}\rfloor:n\in S\}$ have ternary expansions omitting the digit $2$ is an uncountable set.

The set of exponents produced in this theorem forms a very thin infinite set. One can show that (1.4) implies that for $X\geq 2$, its cardinality satisfies

$$\#\{n_{k}:~1\leq n_{k}\leq X\}\geq\log_{\ast}(X)-4. \tag{1.5}$$

in which $\log_{\ast}(X)$ denotes the number of iterations of the logarithm function starting at $X$ necessary to get a value of smaller than $1$. Thus we obtain that for all $\lambda\in\Sigma(S)$,

$$N_{\lambda}(X)\geq\log_{\ast}(X)-4. \tag{1.6}$$

We next consider properties of the set of $\lambda$ that have infinitely such integers. We define the truncated real exceptional set ${\cal E}_{T}({\mathbb{R}}_{+})$ by

$${\cal E}_{T}({\mathbb{R}}_{+}):=\{\lambda>0:~\mbox{infinitely~many~ternary~expansions}~(\lfloor\lambda 2^{n}\rfloor)_{3}~\mbox{omit~the~digit}~2\} \tag{1.7}$$

We prove the following result.

**Theorem 1.3** The truncated real exceptional set has Hausdorff dimension

$$\dim_{H}({\cal E}_{T}({\mathbb{R}}_{+}))=\log_{3}(2)=\frac{\log 2}{\log 3}\approx 0.63092.$$

It has nonzero $\log_{3}(2)$-dimensional Hausdorff measure.

This result gives an indication why it may be a hard problem to tell whether there are infinitely many exceptional powers of $2$ for any particular $\lambda$, such as $\lambda=1$. Namely, it is likely to be a hard problem to decide whether any particular real number belongs to this ”small” exceptional set.\

### 1.2 Real Dynamical System: Conjecture

Consider the real dynamical system $y\mapsto 2y$ on ${\mathbb{R}}_{+}.$ without truncation, having forward orbits $O^{+}(\lambda):=\{y_{n}=\lambda 2^{n}:n\geq 0\}$. We define the real exceptional set ${\cal E}({\mathbb{R}}_{+})$ by

$${\cal E}({\mathbb{R}}_{+}):=\{\lambda>0:~\mbox{infinitely~many~ternary~expansions}~(\lambda 2^{n})_{3}~\mbox{~omit~the~digit}~2\}. \tag{1.8}$$

This set is much more constrained than the truncated exceptional set ${\cal E}_{T}({\mathbb{R}}_{+})$ discussed above. As far as we know it could even be the empty set. The conjecture of Erdős is equivalent to the assertion that $1\not\in{\cal E}({\mathbb{R}}_{+}).$

Concerning this exceptional set we make the following conjecture.

#### Conjecture A.

The real exceptional set

$${\cal E}({\mathbb{R}}):=\{\lambda\in{\mathbb{R}}_{+}:~\mbox{infinitely many ternary
expansions}~(\lambda 2^{n})_{3}~\mbox{omit
the digit 2}\}$$

has Hausdorff dimension zero.\

A stronger form of this conjecture would be that the exceptional set is countable; even stronger would be the assertion that the real exceptional set is empty. Thus, for the moment, there remains the possibility that the conjecture of Erdős might hold for all initial conditions $\lambda>0$, for the full ternary expansions $(\lambda 2^{n})_{3}$ as real numbers.

Note that if the real exceptional set is nonempty, it will necessarily be an infinite set, because it is forward invariant under multiplication by $2$, i.e. $2{\cal E}({\mathbb{R}}_{+})\subset{\cal E}({\mathbb{R}}_{+}).$ It is clearly also forward invariant under multiplication by $3$, i.e. $3{\cal E}({\mathbb{R}}_{+})\subset{\cal E}({\mathbb{R}}_{+})$. Thus it is forward invariant under two commuting semigroup actions. But the real exceptional set is not known to be a (topologically) closed set, so that results on Hausdorff dimension on closed sets invariant under commuting semigroup actions cannot be directly applied.

### 1.3 $3$-Adic Dynamical System: Results

For a $3$-adic integer $\lambda=\sum_{j=0}^{\infty}d_{j}3^{j}$ with each $d_{j}\in\{0,1,2\}$ we write $(\lambda)_{3}=(\cdots d_{2}d_{1}d_{0})_{3}$ for its $3$-adic digital expansion. Our first observation is an upper bound on the number of solutions valid for all nonzero $\lambda\in{\mathbb{Z}}_{3}$, which extends the result of Narkiewicz [18] for $\lambda=1$, using essentially the same proof.

**Theorem 1.4** For each nonzero $\lambda\in{\mathbb{Z}}_{3}$, the $3$-adic integers, and each $X\geq 2$,

$$\tilde{N}_{\lambda}(X):=\#\{n\leq X:~(\lambda 2^{n})_{3}\in{\mathbb{Z}}_{3}~\mbox{omits~the~digit}~2\}\leq 2X^{\alpha_{0}}, \tag{1.9}$$

with $\alpha_{0}=\log_{3}2\approx 0.63092$.

We next study the $3$-adic exceptional set

$${\cal E}({\mathbb{Z}}_{3}):=\{\lambda\in{\mathbb{Z}}_{3}:~\mbox{infinitely~many~ 3-adic~expansions}~\lambda 2^{n}~\mbox{omit~the~digit~2}\}. \tag{1.10}$$

This set seems hard to study directly, so as approximations to the $3$-adic exceptional set, we define for $k\geq 1$ the sequence of sets

$${\cal E}^{(k)}({\mathbb{Z}}_{3}):=\{\lambda\in{\mathbb{Z}}_{3}:~\mbox{at~least~ $k$~ values~ of}~\lambda 2^{n}~\mbox{omit~the~digit~2}\}. \tag{1.11}$$

These sets clearly form a nested family under inclusion,

$${\cal E}^{(1)}({\mathbb{Z}}_{3})\supset{\cal E}^{(2)}({\mathbb{Z}}_{3})\supset{\cal E}^{(3)}({\mathbb{Z}}_{3})\supset\cdots,$$

and their intersection contains the exceptional set ${\cal E}({\mathbb{Z}}_{3}).$ These sets are somewhat easier to study.

We consider the problem of estimating the Hausdorff dimension of the sets ${\cal E}^{(k)}({\mathbb{Z}}_{3})$ (with respect to the $3$-adic metric) and show the following result.

**Theorem 1.5** (1) The exceptional set ${\cal E}^{(1)}({\mathbb{Z}}_{3}))$ has Hausdorff dimension

$$\dim_{H}({\cal E}^{(1)}({\mathbb{Z}}_{3}))=\alpha_{0}\approx 0.63092. \tag{1.12}$$

\(2\) The exceptional set ${\cal E}^{(2)}({\mathbb{Z}}_{3})$ has Hausdorff dimension bounded by

$$\frac{1}{2}\log_{3}(2)\leq\dim_{H}({\cal E}^{(2)}({\mathbb{Z}}_{3}))\leq\frac{1}{2}. \tag{1.13}$$

\(3\) The exceptional set ${\cal E}^{(3)}({\mathbb{Z}}_{3})$ has positive Hausdorff dimension bounded by

$$\frac{1}{6}\log_{3}2\leq\dim_{H}({\cal E}^{(3)}({\mathbb{Z}}_{3}))\leq\dim_{H}({\cal E}^{(2)}({\mathbb{Z}}_{3})). \tag{1.14}$$

This result is only a beginning of the study of $dim_{H}({\cal E}^{(k)})$ for general $k$. The (not necessarily closed) set ${\cal E}^{(k)}({\mathbb{Z}}_{3})$ is a countable union of closed sets ${\cal C}(2^{m_{1}},2^{m_{2}},\cdots,2^{m_{k}})$ consisting of those $\lambda$ for which $\{\lambda 2^{m_{j}}:1\leq j\leq k\}$ all have 3-adic expansions that omit the digit $2$. One can use this to obtain upper and lower bounds on Hausdorff dimension of these sets by analyzing the Hausdorff dimension of the individual sets ${\cal C}(2^{m_{1}},2^{m_{2}},\cdots,2^{m_{k}}).$ These sets are intersections of multiplicative translates of the $3$-adic Cantor set, which we discuss in the next subsection. In Theorem 1.5 the upper bound in (2) is deduced using Theorem 1.6 below.

It is not clear whether $\dim_{H}({\cal E}^{(k)}({\mathbb{Z}}_{3}))>0$ for all $k\geq 1$. Proving or disproving this assertion already seems a subtle question.

Since ${\cal E}({\mathbb{Z}}_{3})\subseteq{\cal E}^{(k)}({\mathbb{Z}}_{3})$ for each $k\geq 1$, any upper bound on the Hausdorff dimension of ${\cal E}^{(k)}({\mathbb{Z}}_{3})$ gives an upper bound for the Hausdorff dimension of the $3$-adic exceptional set ${\cal E}({\mathbb{Z}}_{3}).$ Each condition $\lambda 2^{m_{j}}\in\Sigma_{3,\bar{2}}$ imposes more constraints, apparantly lowering the Hausdorff dimension. This motivates the following conjecture concerning the $3$-adic exceptional set ${\cal E}({\mathbb{Z}}_{3}).$

#### Conjecture B.

The $3$-adic exceptional set

$${\cal E}({\mathbb{Z}}_{3}):=\{\lambda\in{\mathbb{Z}}_{3}:\mbox{infinitely many 3-adic
expansions}~\lambda 2^{n}~\mbox{omit the digit 2}\}$$

has Hausdorff dimension zero.\

As in the real dynamical system case, we do not know much about this exceptional set, except that it contains $0$. Again, the conjecture of Erdős is equivalent to the assertion that $1\not\in{\cal E}({\mathbb{Z}}_{3})$. The $3$-adic exceptional set ${\cal E}({\mathbb{Z}}_{3})$ is forward invariant under multiplication by $2$ and multiplication by $3$, but is not known to be a closed set.\

### 1.4 Intersection of Multiplicative Translates of Cantor Sets: Results

The study of the exceptional sets ${\cal E}^{(k)}({\mathbb{Z}}_{3})$ leads to auxiliary questions concerning the Hausdoff dimensions of intersections of multiplicative translates of the standard $3$-adic Cantor set $\Sigma_{3,\bar{2}}$, defined by

$$\Sigma_{3,\bar{2}}:=\{\lambda\in{\mathbb{Z}}_{3}:~\mbox{the ~3-adic~expansion}~(\lambda)_{3}~\mbox{omits~the~digit~2}\}. \tag{1.15}$$

For integers $1\leq M_{1}<M_{2}<\cdots<M_{k}$ we study the multiplicative intersection sets

$$\begin{align*}{\cal C}(M_{1},M_{2},\cdots,M_{k})&:=&\{\lambda\in{\mathbb{Z}}_{3}:~(M_{j}\lambda)_{3}~~\mbox{omits~the~digit}~2\mbox{ for}~1\leq j\leq k\} \tag{1.16}\\ &=&\bigcup_{j=1}^{k}\left(\frac{1}{M_{j}}\Sigma_{3,\bar{2}}\right)\end{align*}$$

These sets are closed sets. The standard ”middle third” Cantor set

$$\Sigma_{3,\bar{1}}:=\{\lambda\in{\mathbb{Z}}_{3}:~\mbox{the~3-adic~digit~expansion}~(\lambda)_{3}~\mbox{omits~the~digit~1}\}. \tag{1.17}$$

has $\Sigma_{3,\bar{1}}=2\Sigma_{3,\bar{2}}$, so that all results given below for $\Sigma_{3\bar{2}}$ convert to equivalent results for multiplicative translates of $\Sigma_{3,\bar{1}}.$

Multiplicative intersection sets arise in studying sets ${\cal E}^{(k)}({\mathbb{Z}}_{3})$, because they are given by countable unions of such sets, namely

$${\cal E}^{(k)}({\mathbb{Z}}_{3})=\bigcup_{0\leq m_{1}<m_{2}<...<m_{k}}{\cal C}(2^{m_{1}},2^{m_{2}},\cdots,2^{m_{k}})$$

What can be said about the Hausdorff dimension of sets ${\cal C}(M_{1},M_{2},...,M_{k})$? This dimension depends in a complicated manner on the $3$-adic expansions of the $M_{i}$, and leads to various problems which seem interesting in their own right.

**Theorem 1.6** Let $M$ be a positive integer which is not a power of $3$. Let $\Sigma_{3,\bar{2}}$ be the ternary Cantor set. Then the Hausdorff dimension of ${\cal C}(1,M)=\Sigma_{3,\bar{2}}\cap\frac{1}{M}\Sigma_{3,\bar{2}}$ satisfies

$$\dim_{H}({\cal C}(1,M))\leq\frac{1}{2}. \tag{1.18}$$

We do not know if this bound is sharp. However it is possible to show that

$$\dim_{H}({\cal C}(1,7))=\log_{3}(\frac{1+\sqrt{5}}{2})\approx 0.438.$$

For lower bounds on the Hausdorff dimension of such sets, we give the following sufficient condition for positivity of the Hausdorff dimension.

**Theorem 1.7** Let $1\leq M_{1}<M_{2}<\cdots<M_{k}$ be positive integers. Suppose there is a positive integer $N$ belonging to the $3$-adic Cantor set $\Sigma_{3,\bar{2}}\cup{\mathbb{Z}}$ such that all the integers $NM_{i}$ satisfy

$$NM_{i}\in\Sigma_{3,\bar{2}}\cap{\mathbb{Z}},~~1\leq j\leq k. \tag{1.19}$$

Then

$$dim_{H}({\cal C}(M_{1},M_{2},...,M_{k}))\geq\frac{\log_{3}(2)}{\lceil\log_{3}(NM_{k})\rceil}. \tag{1.20}$$

This is proved by direct construction of a Cantor set of positive Hausdorff dimension inside ${\cal C}(M_{1},M_{2},...,M_{k})$.

This result gives a possible approach to obtaining a nonzero lower bound for $\dim_{H}({\cal E}^{(k)}({\mathbb{Z}}_{3}))$ for $k=4$ or larger, if suitable $M_{i}=2^{n_{i}}$ can be found that fulfill its hypotheses. However it can be shown that the sufficient condition of Theorem 1.7 is not necessary, e.g. $N=1$ and $M_{1}=1,M_{2}=52$ does not satisfy the hypothesis of this theorem, but ${\cal C}(1,52)$ has positive Hausdorff dimension. Thus further strengthenings of this approach may be possible.

Determining the structure and Hausdorff dimension of the sets ${\cal C}(M_{1},...,M_{k})$ leads to many open problems.\

Problem 1. Let

$${\cal M}_{C}:=\{M\geq 1:~\mbox{there~exist~integers}N_{1},N_{2}\in\Sigma_{3,\bar{2}}~\mbox{with}~N_{1}M=N_{2}\}.$$

Obtain upper and lower bounds for the number of integers $1\leq M\leq X$ in ${\cal M}_{C}$.\

Problem 2. Let

$${\cal M}_{H}:=\{M\geq 1:~\dim_{H}({\cal C}(1,M)>0.\}$$

Obtain upper and lower bounds for the number of integers $1\leq M\leq X$ in ${\cal M}_{H}$.\

These are different problems, because it can be shown that the inclusion ${\cal M}_{C}\subset{\cal M}_{H}$ is strict.

### 1.5 Generalization of the Erdős Conjecture

We formulate the following strengthening of Erdős’s original question, by analogy with a conjecture of Furtstenberg [10, Conjecture 2’], which is reviewed in §5.

#### Conjecture E.

Let $p$ and $q$ be multiplicatively independent positive integers, i.e. all $\{p^{i}q^{j}:i\geq 0,j\geq 0\}$ are distinct. Then the base $q$ expansions of the powers $\{(p^{n})_{q}:n\geq 1\}$ have the property that any given finite pattern $P=a_{1}a_{2}\cdots a_{k}$ of consecutive $q$-ary digits occurs in $(p^{n})_{q}$, for all sufficiently large $n\geq n_{0}(P)$.\

Conjecture E generalizes Erdős’s original problem, which is the special case $p=2$, $q=3$ with the single pattern $P=2$. We note that Furstenberg’s original conjecture concerns $d$-ary expansions of $\{(p^{n})_{d}:n\geq 1\}$ with $d=pq$ in which $p$ and $q$ are multiplicatively independent, i.e. his conjecture would apply to the $6$-adic expansion $\{(2^{n})_{6}:n\geq 0\}$, rather than the $3$-adic expansion above.

This conjecture might more properly be formulated as a question, since we present no significant new evidence in its favor. However we think that any mechanism that forces a single pattern to appear from some point on should apply to all patterns.

### 1.6 Summary

First, this paper places the original Erdős problem in a more general dynamical context.

The two dynamical generalizations seem to give restrictions on the original Erdős question of roughly equal strength, as formulated in Theorems 1.1 and 1.4. That is, they each reduce the number of candidate $1\leq n\leq X$ to at most $X^{c}$ for some $0<c<1.$ What is interesting is that these arguments use ”independent” information about the ternary expansions of $2^{n}$. The method used for the real dynamical system estimates the omission of $2$ in the $\log_{3}X$ most significant ternary digits of $2^{n}$, while for the $3$-adic dynamical system the method estimates the omission of $2$ in the $\log_{3}X$ least significant ternary digits of $2^{n}$. Heuristically, the most significant digits and least significant digits seem uncorrelated; this is the ”independence” referred to above. Furthermore, since the ternary expansion $(2^{n})_{3}$ has about $\alpha_{0}n$ ternary digits, the vast number of digits in the middle of the expansion are not exploited in either method; only a logarithmically small proportion of the available digits in the ternary expansion $(2^{n})_{3}$ are considered in the two methods.

It seems a challenging problem to find a method that effectively combines the two approaches to find better upper bounds on $N_{1}(X)$ than that given by Narkiewicz. Can one obtain an upper bound of $O(X^{\beta})$ for some $\beta<\log_{3}2$ in this way? Can one show that the high order digits and the low order digits in the ternary expansion $(2^{n})_{3}$ are ”uncorrelated” in some quantifiable way?

Second, we formulate Conjecture A and Conjecture B , asserting Hausdorff dimension zero of exceptional sets, which seem more approachable questions than the original question of Erdős. A much harder question seems to be to resolve whether the exceptional sets ${\cal E}({\mathbb{R}}_{+})$ and ${\cal E}({\mathbb{Z}}_{3})$ are countable or finite.

Third, our analysis leads to a variety of interesting auxiliary problems in combinatorial number theory. These concern the Hausdorff dimension of intersections of multiplicative translates of $3$-adic Cantor sets. These Hausdorff dimensions depend in an complicated arithmetic way on the values of the integer multipliers. These sets seem worthy of further study.

Finally, we observe analogies with work of Furstenberg [9], [10] on actions of multiplicative semigroups and intersections of Cantor sets. This resulted in formulating Conjecture E.

### 1.7 Contents and Notation

The contents of the rest of the paper are as follows. In §2 we prove results for the truncated real dynamical system. In §3 we prove results for the $3$-adic dynamical system. In §4 we establish auxiliary results on the Hausdorff dimensions of intersections of a finite number of multiplicative translates (by positive integers) of the $3$-adic Cantor set, and include several examples. These results are used to complete the proofs of one result in §3. In §5 we discuss work of Furstenberg. This includes a conjecure which motivates Conjecture E, and his formuation of a notion transversality of semigroup actions on a compact space and implications for intersections of Cantor sets. In the concluding section §6 we describe history associated to Erdős’s original question.

#### Notation.

Let

$$\{\{x\}\}:=x-\lfloor x\rfloor=x~(\bmod~1)$$

denote the fractional part of a real number $x$. Let

$$\langle\langle x\rangle\rangle:=\{\{x+1/2\}\}-1/2$$

denote the (signed) distance of $x$ to the nearest integer.

#### Acknowledgments.

I am grateful to A. Pollington, K. Soundararajan and H. Furstenberg for helpful comments and references. I thank the reviewer for helpful comments and suggestions. The author was supported by NSF grant DMS-0500555.

## 2 Real Dynamical System: Proofs

We consider the sequence of real numbers $x_{n}^{\ast}:=\lambda 2^{n}$, and consider the associated integers

$$x_{n}(\lambda)=\lfloor x_{n}^{\ast}\rfloor.$$

On taking logarithms to base $3$ we have

$$\log_{3}x_{n}^{\ast}=\log_{3}\lambda+n\log_{3}2=m_{n}+w_{n},$$

in which $m_{n}=\lfloor\log_{3}x_{n}^{\ast}\rfloor$ is the integer part and $w_{n}:=\log_{3}x_{n}^{\ast}~(\bmod~1)$ is the fractional part, with $0\leq w_{n}<1$. Now the digits in the ternary expansion of $x_{n}(\lambda)$ are completely determined by knowledge of the real number $w_{n}$, since $x_{n}(\lambda)=3^{m_{n}}3^{w_{n}}$, so they are the first $m_{n}$ ternary digits in the ternary expansion of $3^{w_{n}}$, since multiplication by $3^{m_{n}}$ simply shifts ternary digits to the left without changing them.

On the other hand, the sequence of $w_{n}$ form an orbit under iteration of the map $T:[0,1]\mapsto[0,1]$ given by

$$T(w)=w+\log_{3}2~(\bmod~1). \tag{2.21}$$

on taking initial condition $w_{0}=\log_{3}\lambda$, with $w_{n+1}=T(w_{n})$. Since $\alpha_{0}=\log_{3}2$ is irrational, the map $T$ is an irrational rotation on the torus ${\mathbb{R}}/{\mathbb{Z}}$, which is known to be uniquely ergodic. In particular, every forward orbit of iteration of $T$ is uniformly distributed $(\bmod~1)$, with the convergence rate to uniform distribution determined by properties of the continued fraction expansion of $\alpha_{0}$. We now examine the consequences of this property for the ternary expansions of $x_{n}^{\ast}$.

First, the leading ternary digits of $3^{w_{n}}$ specify the position of $w_{n}$ in the interval $[0,1]$ to a small subinterval. The property of omitting the digit $2$ in a leading digit of a ternary expansion of $x_{n}$ will prohibit $w_{n}$ from certain subintervals in $[0,1];$ the allowed subintervals will have small measure. Using the fact that the distribution of $w_{n}(\bmod~1)$ approaches the uniform distribution fairly rapidly, one can show that most $w_{n}$ have some leading digit that is a $2$; Theorem 1.1 is deduced using this idea, where the number $k$ of leading digits used will depend on the interval $[1,X]$ considered.

Second, one use a construction selecting a rapidly growing set of values of $n=n_{k}$, chosen using the continued fraction expansion of $\alpha_{0}$, in such a way as to permit each $w_{n_{k}}$ to fall in a ”good” interval where the initial ternary digits for a large set of short intervals have $x_{n_{k}}(\lambda)$’s with ternary expansions avoiding any $2$’s. A recursive intervals construction, which modifies $\lambda$ slightly at each stage while not disturbing the initial ternary digits already selected, produces the sets in Theorem 1.2. Finally, we use a quantitative version of such an intervals construction producing the set of Hausdorff dimension $\alpha_{0}$ in Theorem 1.3.

We begin with two preliminary lemmas, the first on the spacings of multiples of an irrational number (modulo one) and the second on Diophantine approximation properties of $\alpha_{0}=\log_{3}2$.

**Lemma 2.1** Let $\theta$ be irrational and consider the $N+1$ numbers

$$\{x+j\theta~(\bmod~1):0\leq j\leq N\},$$

viewed as subdividing the torus ${\mathbb{R}}/{\mathbb{Z}}$ (the interval $[0,1]$ with endpoints identified) into $N+1$ subintervals (”steps”).

\(1\) These subintervals take at most three distinct lengths. If three different lengths occur, say $L_{1},L_{2},L_{3}$, then one of them is the sum of the other two, say $L_{1}+L_{2}=L_{3}$.

\(2\) Let the continued fraction expansion of $\theta=[a_{0},a_{1},a_{2},\cdots]$, have partial quotients $a_{i}$ and convergents $\frac{p_{n}}{q_{n}}$ with denominators satisfying $q_{n+1}=a_{n+1}q_{n}+q_{n-1}.$ Write uniquely

$$N=(j+1)q_{n}+q_{n-1}+k,~~~0\leq k\leq q_{n}-1 \tag{2.22}$$

with $0\leq j\leq a_{n+1}-1.$ Then the subintervals have lengths

$$\begin{aligned}L_{1}&=&|\langle\langle q_{n}\theta\rangle\rangle|\\ L_{2}&=&|\langle\langle q_{n-1}\theta\rangle\rangle+(j+1)\langle\langle q_{n}\theta\rangle\rangle|\\ L_{3}&=&|\langle\langle q_{n-1}\theta\rangle\rangle+j\langle\langle q_{n}\theta\rangle\rangle|\end{aligned}$$

and occur with multiplicities $jq_{n}+q_{n-1}+k+1,~k+1,$ and $~q_{n}-(k+1),$ respectively. Here $L_{3}=L_{1}+L_{2}$, and $L_{1}<L_{2}$ if $0\leq j\leq a_{n+1}-2$, while $L_{2}<L_{1}$ if $j=a_{n+1}-1$. The intervals of size $L_{3}$ do not occur if and only if $k=q_{n}-1$.

\(3\) For $N=q_{n+1}-1$, there occur intervals of exactly two lengths $L_{1},L_{2}$ as above, and these lengths satisfy

$$L_{2}<L_{1}<2L_{2}. \tag{2.23}$$

#### Proof.

(1), (2) These results have a long history, which is detailed in Slater [23]. In particular, (2) implies (1) and the formulas in (2) appear in Slater [23, eqn. (33), p. 1120]. The ordering of $L_{1}$ and $L_{2}$ follows from the fact that the $\langle\langle q_{n}\theta\rangle\rangle$ alternate in sign with successive $n$.

\(3\) Let $N=q_{n+1}-1$. If $a_{n}\geq 2$ then the decomposition (2.22) is

$$N=(a_{n+1}-1)q_{n}+q_{n-1}+(q_{n}-1)$$

with $k=q_{n}-1$ and $j=a_{n+1}-1$, Now (2) says there are steps of exactly two lengths $L_{1}$ and $L_{2}$ given by

$$\begin{aligned}L_{1}&=&|\langle\langle q_{n}\theta\rangle\rangle|\\ L_{2}&=&|\langle\langle q_{n-1}\theta\rangle\rangle+(a_{n+1}-1)\langle\langle q_{n}\theta\rangle\rangle|\end{aligned}$$

and $L_{2}<L_{1}$. Next we have

$$\langle\langle q_{n+1}\theta\rangle\rangle=\langle\langle q_{n-1}\theta\rangle\rangle+a_{n+1}\langle\langle q_{n}\theta\rangle\rangle=(\langle\langle q_{n-1}\theta\rangle\rangle+(a_{n+1}-1)\langle\langle q_{n}\theta\rangle\rangle)+(\langle\langle q_{n}\theta\rangle\rangle).$$

Since $\langle\langle q_{n+1}\theta\rangle\rangle$ and $\langle\langle q_{n}\theta\rangle\rangle$ have opposite signs, and

$$|\langle\langle q_{n+1}\theta\rangle\rangle|\leq L_{2}$$

we must have

$$L_{2}<L_{1}=L_{2}+|\langle\langle q_{n+1}\theta\rangle\rangle|<2L_{2}.$$

(The fact that $\theta$ is irrational gives the strict inequality at the last step.)

There remains the case $a_{n+1}=1$. Now we find that the decompostion (2.22) is

$$N=q_{n}+q_{n-1}-1=a_{n}q_{n-1}+q_{n-2}+(q_{n-1}-1),$$

with $k=q_{n-1}-1$ and $j=a_{n-1}-1$. As before, there are intervals of exactly two lengths

$$\begin{aligned}L_{1}&=&|\langle\langle q_{n-1}\theta\rangle\rangle|\\ L_{2}&=&|\langle\langle q_{n-2}\theta\rangle\rangle+(a_{n}-1)\langle\langle q_{n-1}\theta\rangle\rangle|,\end{aligned}$$

with $L_{2}<L_{1}$. We deduce as in the case $a_{n+1}\geq 2$ that

$$L_{2}<L_{1}=L_{2}+|\langle\langle q_{n}\theta\rangle\rangle|<2L_{2},$$

as required.     \

The point of Lemma 2.1 is that for the choice $N=q_{n}-1$ the points $\{x+j\theta~(\bmod~1):0\leq j\leq N\}$ are very close to uniformly spaced on the interval $[0,1]$. The next result obtains information on the convergent denominators $q_{n}$ for the irrational number $\alpha_{0}$.

**Lemma 2.2** For the irrational number $\alpha_{0}=\log_{3}2$ the following hold.

\(1\) For all $q\geq 1$, and all integer $p$ there holds the Diophantine inequality

$$|\alpha_{0}-\frac{p}{q}|\geq\frac{1}{1200}\frac{1}{q^{c_{0}+1}}. \tag{2.24}$$

with $c_{0}=13.3$.

\(2\) The denominators $q_{n}$ of the continued fraction convergents $\frac{p_{n}}{q_{n}}$ of $\alpha_{0}$ satisfy

$$q_{n}\leq 1200(q_{n-1})^{c_{0}}. \tag{2.25}$$

#### Proof.

\(i\) The existence of a bound of this general form, aside from the precise constants, follows from A. Baker’s results on linear forms in logarithms [1, Theorem 3.1], applied to the linear form $\Lambda=k+q\log 2-p\log 3$, taking $k=0$, noting that its height $B:=\max\{|p|,q\}\leq 2q$.

The particular bound (2.24) is obtained from a result of Simons and de Weger [22, Lemma 12], who show that for $k\geq 1$ and all integers $l$,

$$|(k+l)\log 2-k\log 3|>\exp(-13.3(0.46057))k^{-13.3}>\frac{1}{484}k^{-13.3}.$$

Their result is proved using a transcendence result of G. Rhin [19, Proposition, p. 160] for linear forms in two logarithms. We may suppose $k<k+l<1.6k$, and obtain

$$|\log_{3}2-\frac{k}{k+l}|>\frac{1}{\log 3}\exp(-13.3(0.46057))(k+l)^{-1}k^{-13.3}\geq\frac{1}{1200}(k+l)^{-14.3},$$

which on taking $p=k,q=k+l$ gives the needed bound.\

\(2\) Since $\alpha_{0}$ lies in the interval between two successive continued fraction convergents $\frac{p_{n-1}}{q_{n-1}}$ and $\frac{p_{n}}{q_{n}}$, we obtain using (2.24) that

$$\frac{1}{q_{n}q_{n-1}}=|\frac{p_{n}}{q_{n}}-\frac{p_{n-1}}{q_{n-1}}|=|\alpha_{0}-\frac{p_{n-1}}{q_{n-1}}|+|{\alpha_{0}}-\frac{p_{n}}{q_{n}}|\geq\frac{1}{1200}\frac{1}{(q_{n-1})^{c_{0}+1}}$$

Multiplying by $1200q_{n}q_{n-1}^{c_{0}}$ gives (2.25).     

#### Proof of Theorem 1.1.

Let $\lambda>0$. We study for $1\leq n\leq X$ the ternary expansion of

$$x_{n}=x_{n}(\lambda)=\lfloor\lambda 2^{n}\rfloor.$$

We will study the first $k$ leading ternary digits of the $\{x_{n}:1\leq n\leq X\}$ where we choose $k$ as follows. If $\frac{p_{j}}{q_{j}}$ are the convergents of the continued fraction expansion of $\alpha_{0}=\log_{3}2$, pick that $l$ such that $q_{l-1}<X\leq q_{l}$, and then choose $k$ to be the number of ternary digits in $q_{l-1}$, so that $3^{k-1}<q_{l-1}\leq 3^{k}$. Note that $k=\lceil\log_{3}q_{l-1}\rceil\leq\lceil\log_{3}X\rceil.$

We now set $w_{n}:=\log_{3}(\lambda 2^{n})(mod~1),$ with $0\leq w_{n}<1,$ so that

$$w_{n}=n\alpha_{0}+\log_{3}\lambda~(\bmod~1). \tag{2.26}$$

We now observe that where $w_{n}$ falls in the interval $[0,1)$ specifies the first $k$ ternary digits in the ternary expansion of $e^{w_{n}}$, with $1\leq e^{w_{n}}<3$, we can partition the interval $[0,1)$ into half-open intervals corresponding to each such ternary expansion. Consider a ternary expansion

$${\bf b}=[b_{0}b_{1}\cdots b_{k-1}]_{3},~~~b_{i}\in\{0,1,2\},~b_{0}\neq 0,$$

of length $k$, noting there are $2\cdot 3^{k-1}$ such expansions. Set

$$\beta({\bf b})=\sum_{j=0}^{k-1}\frac{b_{j}}{3^{j}}, \tag{2.27}$$

which has $1\leq\beta({\bf b})<3$ and associate the subinterval of $[0,1)$,

$$J({{\bf b}}):=[\log_{3}\beta({\bf b}),\log_{3}(\beta({\bf b})+\frac{1}{3^{k-1}})). \tag{2.28}$$

These $2\cdot 3^{k-1}$ subintervals partition $[0,1)$, from $J([10\cdots 0]_{3})=[\log_{3}(1),\log_{3}(1+\frac{1}{3^{k-1}}))$ to $J([22\cdots 2]_{3})=[\log_{3}(3-\frac{1}{3^{k-1}}),\log_{3}3).$

We claim that the following conditions (C1) and (C2) are equivalent for $x_{n}$ with $3^{m}\leq x_{n}\leq 3^{m+1}$, with $m\geq k$.

(C1) $x_{n}$ has ternary expansion having the $k$ leading digits ${\bf b}=[b_{0}b_{1}\cdots b_{k-1}]_{3}$, i.e $x_{n}=\sum_{j=0}^{m}b_{j}3^{m-j}$, for some $(b_{k+1},...,b_{m})$.

(C2) $w_{n}=\log_{3}x_{n}~(\bmod~1)$ has $w_{n}\in J({\bf b})$.

The claim follows because the definition of $J({\bf b})$ specifies the k leading ternary digits of $3^{w_{n}}$, while $x_{n}=3^{m}3^{w_{n}}$ and the effect of multiplying by $3^{m}$ simply shifts all ternary digits $m$ places to the left without changing the leading digits.

Next we note that the intervals $J({\bf b})$ all have the same length to within a factor of $3$, namely

$$\frac{1}{3^{k}}\leq|J({\bf b})|\leq\frac{1}{3^{k-1}}. \tag{2.29}$$

This holds using

$$|J({\bf b})|=\log(\beta({\bf b})+\frac{1}{3^{k-1}})-\log(\beta({\bf b}))=\int_{\beta({\bf b})}^{\beta({\bf b})+\frac{1}{3^{k-1}}}\frac{dx}{x},$$

and the bounds (2.29) follow since $\frac{1}{3}\leq\frac{1}{x}\leq 1$.

Next we examine the $w_{n}$ in consecutive blocks of length $N=q_{l-1}-1$, i.e the set $\{w_{n}:j(q_{l-1}-1)\leq n<(j+1)(q_{l-1}-1)\}.$ By (2.26) we may apply Lemma 2.1(3) to this sequence of numbers, to infer that the spacings between them are of two lengths $L_{1}$ and $L_{2}$ which satisfy $L_{2}<L_{1}<2L_{2}$. In particular since $3^{k-1}\leq q_{l-1}\leq 3^{k}$ these block sizes satisfy

$$\frac{1}{2\cdot 3^{k}}\leq\frac{1}{2(q_{l-1}-1)}\leq L_{1}<L_{2}\leq\frac{2}{q_{l-1}-1}\leq\frac{2}{3^{k-1}}.$$

We conclude using (2.29) that at each subinterval $J({\bf b})$ contains at most six points $w_{n}$ from this block. Thus at most six values of $n$ in $j(q_{l-1}-1)\leq n<(j+1)(q_{l-1}-1)$ give an $x_{n}$ having given intial $k$-digit ternary expansion ${\bf b}=[b_{0}b_{1}\cdots b_{k_{1}}]_{3}$.

We know there are exactly $2^{k-1}$ values of ${\bf b}=[b_{0}b_{1}\cdots b_{k_{1}}]_{3}$ that omit the ternary digit $2$, so the above shows there are at most $6\cdot 2^{k-1}$ values of $n$ in each such block giving an $x_{n}$ whose initial $k$ ternary digits avoid $2$. There are $\lfloor\frac{X}{q_{l-1}-1}\rfloor+1$ such blocks covering all $1\leq n\leq X$ hence we conclude there are at most

$$\begin{aligned}M:=6\cdot 2^{k-1}\left(\frac{X}{q_{l-1}-1}+1\right)&\leq&6\cdot 2^{k-1}\left(\frac{X}{3^{k-1}}+1\right)\\ &\leq&6\left((\frac{2}{3})^{k-1}X+2^{k-1}\right)\leq 12(\frac{2}{3})^{k-1}X,\end{aligned}$$

values of $x_{n}$ whose initial $k$ ternary digits omit the digit $2$. (In the last inequality we used $X\geq q_{l-1}>3^{k-1}.$

It remains to upper bound $M$ as a function of $X$. Using Lemma 2.2(2) we have

$$X\leq q_{l}\leq 1200(q_{l-1})^{c_{0}}\leq 1200(3^{k})^{c_{0}}$$

with $c_{0}=13.3$. We apply this bound to obtain

$$(\frac{3}{2})^{k}=\left(3^{c_{0}k}\right)^{\log_{3}(3/2)c_{0}^{-1}}\geq\left(\frac{1}{1200}X\right)^{(\frac{1-\alpha_{0}}{c_{0}})},$$

Here $\frac{1}{37}<(\log_{3}(3/2))c_{0}^{-1}=\frac{1-\alpha_{0}}{c_{0}}\leq\frac{1}{36}$, so we obtain

$$(\frac{2}{3})^{k}\leq(1200)^{\frac{1-\alpha_{0}}{c_{0}}}X^{-(\frac{1-\alpha_{0}}{c_{0}})}$$

Substituting this into the definition of $M$ we obtain,

$$M\leq 18(\frac{2}{3})^{k}X\leq 18\cdot(1200)^{\frac{1}{36}}X^{1-\frac{1-\alpha_{0}}{c_{0}}}\leq 25X^{\frac{36}{37}}\leq 25X^{0.9725}.$$

and the result follows.     .\

#### Proof of Theorem 1.2.

We will construct a rapidly increasing sequence of integers $S_{0}=\{m_{k}:k\geq 1\}$ having the form

$$m_{k}=l_{0}+l_{1}+...+l_{k}, \tag{2.30}$$

such that there is an uncountable set of real numbers $\tilde{\Sigma}$ such that all the numbers $\lambda\in\Sigma$ have the property: for each $k\geq 1$, the integer $M_{k}:=\lfloor\lambda 2^{m_{k}}\rfloor$ has a ternary expansion that omits the digit $1$. We now claim that all the integers $N_{k}:=\lfloor\lambda 2^{m_{k}-1}\rfloor$ have ternary expansions $(N_{k})_{3}$ that omit the digit $2$. This holds because for each $N_{k}$ either $M_{k}=2N_{k}$ or $M_{k}=2N_{k}+1$, but $M_{k}$ is necessarily an even integer since all its ternary digits are $0$ or $2$, so we must have $M_{k}=2N_{k}$. Thus $N_{k}$ has only digits $0$ and $1$ in its ternary expansion, so we have for $S=\{m_{k}-1:k\geq 1\}$ that

$$\tilde{\Sigma}\subset\Sigma(S):=\{\lambda:~(\lfloor\lambda 2^{n_{k}}\rfloor)_{3}~\mbox{omits~the~digit}~~2\},$$

hence $\Sigma(S)$ is an uncountable set.

We choose the $l_{k}$ recursively, taking $l_{0}=m_{0}=0$ and $l_{k}$ to be the smallest integer satisfying $l_{k}\geq 2k$ and

$$0<\{\{\log_{3}2^{l_{k}}\}\}=\{\{l_{k}\alpha_{0}\}\}<2^{-m_{k-1}-2k-4}. \tag{2.31}$$

Here $m_{k}=l_{0}+l_{1}+\cdots+l_{k}$. We set

$$r_{k}:=\lfloor l_{k}\alpha_{0}\rfloor,~~~~~~\alpha_{0}=\log_{3}2.$$

The condition $l_{k}\geq 2k$ ensures that $r_{k}\geq k$. Then we have

$$2^{l_{k}}=3^{l_{k}\alpha_{0}}=3^{r_{k}+\{\{l_{k}\alpha_{0}\}\}}=3^{r_{k}}3^{\{\{l_{k}\alpha_{0}\}\}}.$$

Using $e^{x}\leq 1+2x$ for $0\leq x\leq 1$ we have

$$3^{\{\{l_{k}\alpha_{0}\}\}}=e^{\{\{l_{k}\alpha_{0}\}\}\log 3}\leq 1+2\log 3\{\{l_{k}\alpha_{0}\}\}\leq 1+\frac{2\log 3}{2^{m_{k-1}+2k+4}}.$$

Thus we obtain

$$3^{r_{k}}<2^{l_{k}}<3^{r_{k}}\left(1+\frac{2\ln 3}{2^{m_{k-1}+2k+4}}\right)\leq 3^{r_{k}}\left(1+\frac{1}{3^{(m_{k-1}+2k+2)\alpha_{0}}}\right) \tag{2.32}$$

This says that the ternary expansion of $2^{l_{k}}$ has leading digit $1$ followed by a string of at least $(m_{k-1}+2k+2)\alpha_{0}$ zeros.

Given this choice of $\{l_{k}:k\geq 1\}$, we define the set $\Sigma$ to consist of all real numbers

$$\tilde{\Sigma}:=\{\lambda:=\sum_{k=0}^{\infty}\frac{d_{k}}{2^{m_{k}}}:\lambda~\mbox{is~ admissible}\} \tag{2.33}$$

where $\lambda$ is called admissible if, for all $k\geq 1$ it has the two properties

(P1) The digit $d_{k}$ satisfies

$$0\leq d_{k}\leq 3^{r_{k}}-3^{r_{k}-k}. \tag{2.34}$$

(P2) Let $\lambda_{k}:=\sum_{j=0}^{k}\frac{d_{j}}{2^{m_{j}}}$. Then the integer

$$M_{k}:=\lambda_{k}2^{m_{k}} \tag{2.35}$$

has a ternary expansion $(M_{k})_{3}$ which omits the digit $1$.\

Claim 1. Any $\lambda=\sum_{j=0}^{\infty}\frac{d_{j}}{2^{m_{j}}}$ with all $d_{k}$ satisfying (P1) satisfies

$$1\leq\lambda<2 \tag{2.36}$$

and

$$M_{k}=\lambda_{k}2^{m_{k}}=\lfloor\lambda 2^{m_{k}}\rfloor,~\mbox{for~all}~~k\geq 1. \tag{2.37}$$

To prove the claim , we observe that (P1) gives

$$\begin{align*}~1\leq\lambda&\leq&1+\sum_{k=1}^{\infty}\frac{1}{2^{m_{k-1}}}\left(\frac{3^{r_{k}}-3^{r_{k}-k}}{2^{l_{k}}}\right) \tag{2.38}\\ &\leq&1+\sum_{k=1}^{\infty}\frac{1}{2^{m_{k-1}}}(1-3^{-k})<2.\end{align*}$$

Next, (P1) gives

$$\begin{aligned}0\leq\lambda-\lambda_{k}&=&\sum_{j=k+1}^{\infty}\frac{d_{j}}{2^{m_{j}}}=\frac{1}{2^{m_{k}}}\left(\sum_{j=k+1}^{\infty}\frac{d_{j}}{2^{m_{j}-m_{k}}}\right)\\ &\leq&\frac{1}{2^{m_{k}}}\left(\sum_{j=k+1}^{\infty}(1-\frac{1}{3^{j}})\frac{1}{2^{m_{j-1}-m_{k}}}\right)\\ &\leq&\frac{1}{2^{m_{k}}}\left(\sum_{j=k+1}^{\infty}(1-\frac{1}{3^{j}})\frac{1}{2^{(j-k-1)(2j)}}\right)<\frac{1}{2^{m_{k}}},\end{aligned}$$

proving Claim 1.\

Claim 2. For any choice of $\{d_{j}:1\leq j\leq k-1\}$ that satisfy both (P1) and (P2), there are at least $2^{r_{k}}-2^{r_{k}-k}$ choices of $d_{k}$ that satisfy (P1) and (P2).\

To prove this, first note that

$$\lambda_{k-1}2^{m_{k}}=M_{k-1}2^{m_{k}-m_{k-1}}=M_{k-1}2^{l_{k}}=M_{k-1}3^{r_{k}}+M_{k-1}(2^{l_{k}}-3^{r_{k}}). \tag{2.39}$$

We assert that

$$0\leq M_{k-1}(2^{l_{k}}-3^{r_{k}})\leq 3^{r_{k}-k}. \tag{2.40}$$

The left inequality is immediate, and using (2.38) we have $M_{k-1}\leq\lambda 2^{m_{k-1}}\leq 2^{m_{k-1}+1}$, while (2.32) gives

$$\begin{aligned}M_{k-1}(2^{l_{k}}-3^{r_{k}})&\leq&2^{m_{k-1}+1}\left(3^{r_{k}}\frac{\ln 3}{2^{m_{k-1}+2k+4}}\right)\\ &\leq&3^{r_{k}}\frac{1}{2^{2k+3}}\leq 3^{r_{k}-k},\end{aligned}$$

proving (2.40).

From (2.39) and (2.40) we see that the ternary expansion of $\lambda_{k-1}2^{m_{k}}$ repeats that of $M_{k-1}$ shifted $r_{k}$ positions to the left, then has a block of at least $k$ zeros, and following this has the ternary expansion of the integer $M_{k-1}(2^{l_{k}}-3^{r_{k}})$. It follows that choosing from the range of values $0\leq d_{k}\leq 3^{r_{k}}-3^{r_{k}-k}$, and setting $\lambda_{k}:=\sum_{j-0}^{k}\frac{d_{j}}{2^{m_{j}}}$, the integers

$$M_{k}:=\lambda_{k}2^{m_{k}}=\lambda_{k-1}2^{m_{k}}+d_{k} \tag{2.41}$$

can be selected to give all ternary integers which

\(i\) have the ternary expansion matching $M_{k-1}$ to the left of the $r_{k}$-th position,

\(ii\) omit the digit $1$, and

\(iii\) have at least one $2$ and at least one $0$ in positions between $r_{k}$ and $r_{k}-k$;

call these allowable values. In these $k+1$ positions the largest allowed value is $222\cdots 20$ and the smallest is $000\cdots 02$. These produce exactly $2^{r_{k}}-2^{r_{k}-k}$ such ternary integers $M_{k}$, constructed by choice of the same number of allowable values $d_{k}$. This proves Claim 2.\

Claim 3. The set $\tilde{\Sigma}$ contains uncountably many admissible $\lambda$, and each of them has the property that every

$$M_{k}=\lfloor\lambda 2^{m_{k}}\rfloor,~~~k\geq 1, \tag{2.42}$$

has a ternary expansion $(M_{k})_{3}$ that omits the digit $1$.\

Indeed Claim 2 implies there are uncountably many such $\lambda$, since the construction has a Cantor set form which gives an infinite tree of values with branching at least two at every node at every level $k\geq 2$. The relation (2.42) holds by Claim 1, and these $M_{k}$ have ternary expansions omitting 2 by (P2). Thus Claim 3 follows.

It remains to verify the upper and lower bounds (1.4) on the growth rate of the sequence $m_{k}$. The size of $m_{k}$ is determined by the Diophantine condition on $l_{k}$ given by equation (2.31). (The numbers $l_{k}$ grow so rapidly that the side condition $l_{k}\geq 2k$ is automatically satisfied for $k\geq 2$.) Note that we cannot directly use Dirichlet’s box principle to get an upper bound for the size of the minimal $l_{k}$ satisfying (2.31) because this is a one-sided approximation condition. Instead we have that the minimal $l_{k}$ will be no larger than that even-numbered convergent $q_{2l}$ of the continued fraction expansion of $\alpha_{0}$ satisfying

$$q_{2l-2}\leq 2^{m_{k-1}+2k+4}<q_{2l}.$$

Lemma 2.2 (2) gives the bound

$$q_{2l}\leq\frac{1}{C_{0}^{2}}(q_{2l-2})^{2c_{1}}=(1200)^{2}(q_{2l-2})^{26.6}\leq 2^{27m_{k-1}+54k+132}. \tag{2.43}$$

Since $n_{k}=m_{k}-1$ we obtain

$$n_{k}\leq m_{k}\leq m_{k-1}+q_{2l}\leq m_{k-1}+2^{27m_{k-1}+54k+132}\leq 2^{27(n_{k-1}+2k+6)},$$

which is the upper bound in (1.4).

Lemma 2.2 implies a lower bound on how small $l_{k+1}$ can be to make (2.31) hold, namely we must have

$$(l_{k+1})^{c_{0}}\geq 2^{m_{k}+2j-7}, \tag{2.44}$$

with $c_{0}=13.3,$ to avoid contradicting 2.2(1). This yields the lower bound in (1.4), which holds for $n_{k}=m_{k}-1$ produced in this construction.     

#### Proof of Theorem 1.3.

We consider the truncated exceptional set ${\cal E}_{T}({\mathbb{R}}_{+})$ . We first establish the upper bound $dim_{H}({\cal E}_{T}({\mathbb{R}}_{+}))\leq\alpha_{0}$. We have

$${\cal E}_{T}({\mathbb{R}}_{+})=\bigcup_{M=2}^{\infty}\left({\cal E}_{T}({\mathbb{R}}_{+})\cap[\frac{1}{M},M]\right).$$

Since the Hausdorff dimension of a countable union of sets is the supremum of the Hausdorff dimensions of the separate sets, it suffices to show that

$$dim_{H}({\cal E}_{T}({\mathbb{R}}_{+})\cap[\frac{1}{M},M])\leq\alpha_{0}=\log_{3}2. \tag{2.45}$$

To show this we find suitable coverings of these sets. For each $n\geq 1$ we have

$${\cal E}_{T}({\mathbb{R}}_{+})\cap[\frac{1}{M},M])\subset S_{n}(M):=\bigcup_{j=N}^{\infty}\Sigma_{j}([\frac{1}{M},M]) \tag{2.46}$$

with

$$\Sigma_{j}([\frac{1}{M},M]):=\{\lambda:-\frac{1}{M}\leq\lambda\leq M~~\mbox{and}~(\lfloor\lambda 2^{j}\rfloor)_{3}~\mbox{omits~the~digit}~2\}.$$

The set $S_{n}(M)$ thus encodes a ”tail event” that there are arbitrarily large $j$ for which $(\lfloor\lambda 2^{j}\rfloor)_{3}$ that omit the digit $2$. We will eventually let $n\to\infty$ so we suppose that $n\geq\log_{3}M+2$, so that $\lambda 2^{j}\geq 1$, for any $j\geq n$. Now consider such $j$ as fixed, and note that $\lfloor\lambda 2^{j}\rfloor$ takes a fixed integer value on an interval of length $\frac{1}{2^{j}}$. Letting ${\bf b}=(\lfloor\lambda 2^{j}\rfloor)_{3}$, we see that allowable values of ${\bf b}$ satisfy $1\leq{\bf b}\leq M2^{j}$. As $\lambda$ varies over $[\frac{1}{M},M]$ these integers vary over a subset of $[1,M2^{j}]$ and of these, the number of such ternary expansions ${\bf b}$ that omit the digit $2$ is at most (counting integers over successive blocks $[3^{k-1},3^{k})$),

$$\begin{aligned}1+2+\cdots+2^{\lceil\log_{3}(2^{j}M)\rceil}&\leq&2^{\log_{2}(2^{j}M)+2}\\ &\leq&2^{j\alpha_{0}+\log_{3}M+2}\leq 4M2^{j\alpha_{0}}.\end{aligned}$$

Thus we obtain a collection

$${\cal I}_{j}(M):=\{I_{j}({\bf b}):~{\bf b}~~\mbox{gives~an~admissible~interval~for}~\lfloor\lambda 2^{j}\rfloor,~\frac{1}{M}\leq\lambda\leq M\}.$$

of at most $4M2^{j\alpha_{0}}$ intervals of length $\frac{1}{3^{j}}$, and these intervals cover the set $\Sigma_{j}([\frac{1}{M},M]).$ Summing over all $j\geq n$ we obtain an infinite collection of intervals

$${\cal I}(n,M):=\bigcup_{j=n}^{\infty}{\cal I}_{j}(M),$$

which cover the set ${\cal E}_{T}({\mathbb{R}}_{+})\cap[\frac{1}{M},M])$ by (2.46), and every interval included has length at most $\frac{1}{2^{n}}.$ Now fix $\epsilon>0$ and observe that

$$\begin{aligned}\sum_{I\in{\cal I}(n,M)}|I|^{\alpha_{0}+\epsilon}&=&\sum_{j=n}^{\infty}\left(\sum_{I\in{\cal I}_{j}(M)}(\frac{1}{2^{j}})^{\alpha_{0}+\epsilon}\right)\\ &\leq&\sum_{j=n}^{\infty}4M2^{j\alpha_{0}}(\frac{1}{2^{j}})^{\alpha_{0}+\epsilon}\\ &=&4M\left(\sum_{j=n}^{\infty}2^{-j\epsilon}\right)=(\frac{4M}{1-2^{-\epsilon}})2^{-n\epsilon}.\end{aligned}$$

Letting $n\to\infty$, the diameter of the covering ${\cal I}(n,M)$ goes to zero, and the scaled length goes to zero as well, which establishes

$$dim_{H}\left({\cal E}_{T}({\mathbb{R}}_{+})\cap[\frac{1}{M},M]\right)\leq\alpha_{0}+\epsilon.$$

Now we can let $\epsilon\to 0$ to obtain (2.45), and the upper bound $dim_{H}({\cal E}_{T}({\mathbb{R}}_{+}))\leq\alpha_{0}$ follows.

To establish the lower bound $dim_{H}({\cal E}_{T}({\mathbb{R}}))\geq\alpha_{0}$ is more difficult, as it requires controlling all coverings of the set. We will actually establish the stronger result that

$$meas_{\alpha_{0}}(\tilde{\Sigma})>\frac{1}{16}, \tag{2.47}$$

where $\tilde{\Sigma}\subset[1,2]$ is the set constructed in Theorem  1.2 in (2.33). The set $\tilde{\Sigma}$ had a construction resembling a Cantor set, with two differences. The first difference is that the dissection at each layer $k$ depended on the previous layers, and the second difference is that the layer at level $k$ involved denominators $2^{m_{k}}$ with

$$m_{k}=l_{0}+l_{1}+...+l_{k},$$

with the $l_{k}$ growing extremely rapidly. We can however adapt an argument given in Falconer [7, Example 2.7, p. 31] for the Cantor set to show (2.47).

We claim that $\tilde{\Sigma}$ has a representation as

$$\tilde{\Sigma}=\bigcap_{s=1}^{\infty}X_{s}, \tag{2.48}$$

in which $X_{s}$ consists of a union of a collection ${\cal J}_{s}$ of disjoint intervals of size proportional to $3^{-s}$, and the sets are nested:

$$\cdots X_{3}\subset X_{2}\subset X_{1}.$$

Here the intervals in ${\cal J}_{s}$ will play the role of the Cantor set dissection into intervals at level $s$, for each power of $3^{s}$.

We first define the collection ${\cal J}_{s}$ for those levels $s=s_{k}$ with

$$s_{j}:=\lfloor m_{j}\alpha_{0}\rfloor, \tag{2.49}$$

which are directly given in the construction of Theorem 1.2. Then we show one can fill in all the intermediate layers $s_{k}\leq s<s_{k+1}$.

We have $3^{s_{k}}<2^{m_{k}}<3^{s_{k}+1}$, and the set ${\cal J}_{s_{k}}$ is the union of all closed intervals

$${\cal J}_{s_{k}}:=\{\left[\frac{M}{2^{m_{k}}},\frac{M+1}{2^{m_{k}}}\right]:~M=\lambda_{k}2^{m_{k}}~\mbox{with}~\lambda_{k}=\sum_{j=0}^{k}\frac{d_{j}}{2^{m_{j}}}~\mbox{admissible}.\}$$

with admissibility in the construction in Theorem 1.2. Here we have

$$2^{m_{k}}=2^{l_{1}+...+l_{k}}=3^{l_{1}\alpha_{0}+...+l_{k}\alpha_{0}}=3^{r_{1}+r_{2}+...+r_{k}}\cdot 3^{\{\{l_{1}\alpha_{0}\}\}+...+\{\{l_{k}\alpha_{0}\}\}}\leq 2\cdot 3^{r+1+...+r_{k}},$$

using the fact that

$$\sum_{k=1}^{\infty}\{\{l_{k}\alpha_{0}\}\}\leq\sum_{k=1}^{\infty}2^{-m_{k-1}-2k-2}\leq\frac{1}{2},$$

using (2.31). This also establishes that

$$s_{k}=r_{1}+r_{2}+...+r_{k}. \tag{2.50}$$

Inside each interval at level $s=s_{k-1}$ there fit exactly $2^{r_{k}}-2^{r_{k}-k}$ subintervals at ternary level $s=s_{k}$, each of length $2^{-m_{k}}$, and we now know that $\frac{1}{2}3^{-s_{k}}\leq 2^{-m_{k}}\leq 3^{-s_{k}}.$ This dissection of an interval at ternary level $s_{k-1}$ into subintervals at ternary level $s_{k}$ is exactly that of the Cantor set, except that the two ends of the interval are trimmed off a small amount, to a relative distance $3^{-k}$ from each end of the interval.

We now fill in the intermediate levels $X_{s}$ for $s_{k-1}<s<s_{k}$ by gluing together all intervals in ${\cal J}_{s_{k}}$ that have matching initial ternary expansions $[M]_{3}$ of $M=\lambda_{k}2^{m_{k}}$, disregarding the last $s_{k}-s$ ternary digits of $[M]_{3}$, and filling in the space between them. The resulting intervals of ${\cal J}_{s}$ all have size exactly $3^{s_{k}-s}2^{-m_{k}}$ (except possibly for two subintervals adjacent to the truncated ends); their size lies between $\frac{1}{2}3^{-s}$ and $3^{-s}$. Also, the gaps between any two adjacent intervals at ternary level $s$ are of size at least as large as

$$G_{s}=3^{s_{k}-s}2^{-m_{k}}\geq\frac{1}{2}3^{-s}. \tag{2.51}$$

This fact holds because this construction uses ternary integers omitting the digit $1$; the set of ternary integers omitting the digit $2$ has some intervals of this kind that are adjacent, so the gap size would be zero in that case.

The above construction defines the intervals in ${\cal J}_{s}$ at level $s$ for all $s$. This dissection imitates the Cantor set in that each interval at level $s$, contains at most $2^{s^{\prime}-s}$ subintervals at any deeper ternary level $s^{\prime}\geq s$. It may contain fewer subintervals, due to the trimming at ends of the subinterval, but it always contains at least $2^{s^{\prime}-s-1}$ such subintervals.

The set $\tilde{\Sigma}$ is a compact set contained in the interval $[1,2]$. To bound its $\alpha_{0}$-dimensional Hausdorff measure from below, we must show that in every covering $\{U_{i}\}$ by closed intervals there holds

$$\sum_{i}|U_{i}|^{\alpha_{0}}\geq\frac{1}{16}. \tag{2.52}$$

By enlarging the intervals slightly (by $1+\epsilon$) and observing that their interiors give an open cover of $\tilde{\Sigma}$, we can extract a finite subcover. Since we can extract a finite subcover for any $\epsilon>0$, it suffices to verify (2.52) holds for every finite cover $\{U_{i}\}$ of $\tilde{\Sigma}$ by intervals.

Given an interval $U_{i}$ in a covering, define $s$ by

$$3^{-s}\leq|U_{i}|<3^{-s+1}. \tag{2.53}$$

Then $U_{i}$ can touch at most two subintervals at level $s$ because all subintervals in ${\cal J}_{s}$ are sepated by gaps of size at least $\frac{1}{2}3^{-s}.$ If $s^{\prime}\geq s$ then $U_{i}$ intersects at most $2\cdot 2^{s^{\prime}-s}$ subintervals at level $s^{\prime}-s$; by (2.53) this number is bounded above by

$$2\cdot 2^{s^{\prime}-s}\leq 2^{s^{\prime}}3^{-\alpha_{0}s}\leq 2\cdot 2^{s^{\prime}}(3^{\alpha_{0}}|U_{i}|^{\alpha_{0}})=4\cdot 2^{s^{\prime}}|U_{i}|^{\alpha_{0}}). \tag{2.54}$$

Given a finite cover, choose $s^{\prime}=s_{k}$ large enough so that $|U_{i}|\geq 3^{-s^{\prime}}$ for all $i$. Then the collection $\{U_{i}\}$ necessarily covers all subintervals at level $s^{\prime}=s_{k}$. By construction ${\cal I}_{s_{k}}$ contains at least

$$\prod_{i=1}^{k}(2^{r_{i}}-2^{r_{i}-i})=2^{r_{1}+...+r_{k}}\prod_{i=1}^{n}(1-2^{-i})\geq\frac{1}{4}2^{s_{k}} \tag{2.55}$$

intervals, since where $\prod_{i=1}^{k}(1-2^{-i})\geq\prod_{i=1}^{\infty}(1-2^{-i})\geq\frac{1}{4}$. Now we count how many intervals at level $s_{k}$ are covered. Since $U_{i}$ intersects at most $4\cdot 2^{s_{k}}|U_{i}|^{\alpha_{0}}$ such intervals we must have

$$\sum_{i}4\cdot 2^{s_{k}}|U_{i}|^{\alpha_{0}}\geq|{\cal J}_{s_{k}}|\geq\frac{1}{4}2^{-s_{k}}.$$

This yields

$$\sum_{i}|U_{i}|^{\alpha_{0}}\geq\frac{1}{16},$$

which establishes (2.47).     

#### Remark.

More generally we may consider the real dynamical system $y\to\beta y$, where $\beta>1$, and consider the truncated ternary expansions $\{(\lfloor\lambda\beta^{n}\rfloor)_{3}:n\geq 0\}$. The methods above should extend to those $\beta$ such that $\alpha:=\log_{3}\beta$ satisfies a Diophantine condition

$$|\alpha-\frac{p}{q}|\geq c_{2}\frac{1}{q^{c_{1}+1}},~~\mbox{for~all}~p,q~\mbox{with}~q\geq 1, \tag{2.56}$$

for constants $c_{1}>1$ and $c_{2}>0$. The conclusions of the results require appropriate modification, with constants depending on the Diophantine condition.

## 3 $3$-adic Integer Dynamical System: Proofs

We consider the $3$-adic integers ${\mathbb{Z}}_{3}$ and write the $3$-adic expansion of $\lambda\in{\mathbb{Z}}_{3}$ as

$$\lambda=\sum_{j=0}^{\infty}d_{j}3^{j}~~~\mbox{with~each}~d_{j}\in\{0,1,2\}. \tag{3.57}$$

We write the $3$-adic digit expansion as  $(\lambda)_{3}=(\cdots d_{2}d_{1}d_{0})_{3}.$

This dynamical system consider the sequence of $3$-adic integers, $y_{n}=\lambda 2^{n},$ where $\lambda$ is a given nonzero $3$-adic integer. Here $y_{n}$ form the forward orbit of the first order linear recurrence $y_{n}=2y_{n-1}$, with initial condition $y_{0}=\lambda$. The map $T:x\to 2x$ is an automorphism of the $3$-adic integers ${\mathbb{Z}}_{3}$, which leaves each of the sets $\Sigma_{j}:=3^{j}{\mathbb{Z}}_{3}^{\ast}$ for $j\geq 0$ invariant. (Here ${\mathbb{Z}}_{3}^{\ast}$ are the $3$-adic units.) These sets partition ${\mathbb{Z}}_{3}$ and this map acts ergodically on each component $\Sigma_{j}$.

We are interested in the possible ways that the orbit $\{y_{n}:n\geq 0\}$ can intersect the set $\Sigma_{3,\bar{2}}:=\{w:w=\sum_{j=0}^{\infty}a_{j}3^{j}\in{\mathbb{Z}}_{3},~\mbox{with~each}~a_{j}=0~\mbox{or}~1\}.$ We now upper bound the number of $n\leq X$ that can fall in the set $\Sigma_{3,\bar{2}}$.

#### Proof of Theorem 1.4.

Let $\lambda\in{\mathbb{Z}}_{3}$ with $\lambda\neq 0$. We study the set

$$\tilde{N}_{\lambda}(X):=\#\{1\leq n\leq X:~(\lambda 2^{n})_{3}~~\mbox{omits~the~digit}~2\}. \tag{3.58}$$

Write $\lambda=3^{j}\lambda^{\ast}$ with $\lambda^{\ast}\in{\mathbb{Z}}_{3}^{\times}:=\{\lambda\in{\mathbb{Z}}_{3}:~\lambda\not\equiv 0~(\bmod~3)\}.$ Then we have $\tilde{N}_{\lambda}(X)=\tilde{N}_{\lambda^{\ast}}(X)$, since multiplication by $3^{j}$ simply shifts $3$-adic digits to the left. Thus to prove the desired inequality there is no loss of generality to require $\lambda\neq 0~(\bmod~3)$, by replacing $\lambda$ with $\lambda^{\ast}$.

The proof is based on the fact that $2$ is a primitive root $(\bmod~3^{k})$ for each $k\geq 1$. Thus, for each $k\geq 1$

$$\{\lambda 2^{n}~(\bmod~3):1\leq n\leq\phi(3^{k})=2\cdot 3^{k-1}\} \tag{3.59}$$

runs over all $2\cdot 3^{k-1}$ invertible residue classes $(\bmod~3^{k})$. Of these, exactly $2^{k-1}$ residue classes have a $3$-adic expansion that omits the digit $2$. Now, given $X$, pick that $k$ such that

$$2\cdot 3^{k-2}<X\leq 2\cdot 3^{k-1}.$$

Then applying (3.59) over $1\leq n\leq 2\cdot 3^{k-1}$ we have exactly $2^{k-1}$ values of $n$ with $(\lambda 2^{n})_{3}$ omitting the digit $2$ in its first $k$ $3$-adic digits $(d_{k-1}\cdots d_{1}d_{0})_{3}.$ Thus

$$\begin{aligned}\tilde{N}_{\lambda}(X)&\leq&2^{k-1}=2\cdot 2^{k-2}=2\cdot 3^{\alpha_{0}(k-2)}\\ &=&2^{1-\alpha_{0}}\left(2\cdot 3^{k-2}\right)^{\alpha_{0}}\leq 2X^{\alpha_{0}},\end{aligned}$$

which is the desired upper bound.     \

The object of Theorem 1.5 is to establish upper bounds on the Hausdorff dimension of the 3-adic exceptional set ${\cal E}({\mathbb{Z}}_{3})$ through upper bounds on various ${\cal E}^{(j)}({\mathbb{Z}}_{3})$ which contain it.

We note that Hausdorff dimension is a metric notion (cf. Rogers [20]), and its version for $3$-adic integers uses the $3$-adic metric is quite similar to Hausdorff dimension for real numbers on the interval $[0,1]$. In fact we have a continuous (and almost one-to-one) mapping $\iota:{\mathbb{Z}}_{3}\to[0,1]$ which sends a $3$-adic number $\lambda=(\cdots d_{2}d_{1}d_{0})_{3}$ to the real number with ternary expansion $.d_{0}d_{1}d_{2}\cdots$. One can show that this mapping preserves Hausdorff dimension of sets, i.e a $3$-adic set $X$ and its image $\iota(X)$ have the same Hausdorff dimension. This holds because one can expand each set in a $3$-adic covering of a set $X$ to a closed-open disk\
$B(m,3^{j})=\{x\in{\mathbb{Z}}_{3}:~x\equiv m~(\bmod~3^{j})\}$, with at most a factor of $3$ increase in diameter, and similarly one can inflate any real covering to a covering with ternary intervals $[\frac{m}{3^{j}},\frac{m+1}{3^{j}}]$ with at most a factor of 3 increase in diameter. But these special intervals are assigned the same diameter under their respective metrics, and this can be used to show the Hausdorff dimensions of $X$ and $\iota(X)$ coincide. In particular the standard $3$-adic Cantor set $\Sigma_{3,\bar{1}}$ maps under $\iota$ to the usual Cantor set in $[0,1]$ hence it has Hausdorff dimension $d_{H}(\Sigma_{3,\bar{1}})=\log_{3}(2)\approx 0.63092$. Now $\Sigma_{3,\bar{1}}=2\Sigma_{3,\bar{2}})$ hence $\dim_{H}(\Sigma_{3,\bar{2}})=\log_{3}(2)$ as well.

#### Proof of Theorem 1.5.

This proof assumes that Theorem 1.6 is proved in order to deduce the upper bound in (2).\

\(1\) We have

$${\cal E}^{(1)}({\mathbb{Z}}_{3})=\bigcup_{m=0}^{\infty}{\cal C}(2^{m}),$$

with ${\cal C}(2^{m}):=\{\lambda:~(\lambda 2^{n})_{3}~\mbox{omits~the~digit}~~2\}.$ Then

$${\cal C}(2^{m})=\frac{1}{2^{m}}{\cal C}(1)=\frac{1}{2^{m}}(\Sigma_{3,\bar{2}})=\frac{1}{2^{m+1}}(\Sigma_{3,\bar{1}}).$$

Each ${\cal C}(2^{m})$ is a linearly rescaled version of the Cantor set $\Sigma_{3,\bar{1}}$ so has Hausdorff dimension $\log_{3}2$. Thus

$$\log_{3}2=\dim_{H}({\cal C}(1))\leq\dim_{H}({\cal E}^{(1)}({\mathbb{Z}}_{3}))\leq\sup_{m\geq 0}\dim_{H}({\cal C}(2^{m}))=\log_{3}2,$$

as required.

\(2\) We have

$${\cal E}^{(2)}({\mathbb{Z}}_{3})=\bigcup_{0\leq m_{1}<m_{2}}{\cal C}(2^{m_{1}},2^{m_{2}}).$$

with ${\cal C}(2^{m_{1}},2^{m_{2}}):=\{\lambda:~(\lambda 2^{m_{i}})_{3}~\mbox{omits~the~digit}~~2\}.$ Now

$${\cal C}(2^{m_{1}},2^{m_{2}})=\frac{1}{2^{m_{1}}}{\cal C}(1,2^{m_{2}-m_{1}}),$$

which gives $\dim_{H}({\cal C}(2^{m_{1}},2^{m_{2}}))=\dim_{H}({\cal C}(1,2^{m_{2}-m_{1}})).$ Since $m_{2}-m_{1}\geq 1$, Theorem 1.6 applies to give

$$\dim_{H}({\cal C}(1,2^{m_{2}-m_{1}}))\leq\frac{1}{2},~~\mbox{for~all}~m_{2}>m_{1}\geq 0.$$

This yields the upper bound

$$\dim_{H}({\cal E}^{(2)}({\mathbb{Z}}_{3}))=\sup_{0\leq m_{1}<m_{2}}\dim_{H}({\cal C}(2^{m_{1}},2^{m_{2}}))\leq\frac{1}{2}.$$

To establish the lower bound, we use the fact that $4=(11)_{3}$. Then the set

$$\Sigma_{A}:=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all~blocks}~d_{2n+1}d_{2n}\in\{00,01\}~\}\subset\Sigma_{3,\bar{2}},$$

satisfies

$$4\Sigma_{A}=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all~blocks}~d_{2n+1}d_{2n}\in\{00,11\}~\}\subset\Sigma_{3,\bar{2}},$$

which shows that $\Sigma_{A}\subset{\cal C}(1,4).$ Now $\Sigma_{A}$ is given by a Cantor set construction, which permits its Hausdorff dimension to be computed in a standard way. We obtain

$$\dim_{H}({\cal E}^{(2)}({\mathbb{Z}}_{3}))\geq\dim_{H}({\cal C}(1,2^{2}))\geq\dim_{H}(\Sigma_{A})=\frac{\log_{3}(2)}{\log_{3}(9)}=\frac{1}{2}\log_{3}(2)\approx 0.31596.$$

\(3\) We have

$${\cal E}^{(2)}({\mathbb{Z}}_{3})=\bigcup_{0\leq m_{1}<m_{2}<m_{3}}{\cal C}(2^{m_{1}},2^{m_{2}},2^{m_{3}}).$$

The upper bound $\dim_{H}({\cal E}^{(3)}({\mathbb{Z}}_{3})\leq\dim_{H}({\cal E}^{(2)}({\mathbb{Z}}_{3})$ is immediate. To establish the lower bound, we use the facts that $4=(11)_{3}$ and $256=(100111)_{3}$. Then

$$\Sigma_{B}:=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all}~d_{6n+5}d_{6n+4}d_{6n+3}d_{6n+2}d_{6n+1}d_{6n}\in\{000000,000001\}~\}\subset\Sigma_{3,\bar{2}}.$$

has

$$4\Sigma_{B}=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all}~d_{6n+5}d_{6n+4}d_{6n+3}d_{6n+2}d_{6n+1}d_{6n}\in\{000000,~000011\}~\}\subset\Sigma_{3,\bar{2}}.$$

$$256\Sigma_{B}=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:\mbox{all}~d_{6n+5}d_{6n+4}d_{6n+3}d_{6n+2}d_{6n+1}d_{6n}\in\{000000,100111\}~\}\subset\Sigma_{3,\bar{2}}.$$

Thus $\Sigma_{B}\subset{\cal C}(1,4,256)\subset{\cal E}^{(3)}({\mathbb{Z}}_{3})$. Now $\Sigma_{B}$ has a Cantor set construction showing that

$$\dim_{H}(\Sigma_{B})=\frac{\log_{3}(2)}{\log_{3}(3^{6})}=\frac{1}{6}\log_{3}(2)\approx 0.10515,$$

which gives the asserted lower bound.     

#### Remark.

The proof of Theorem 1.5 exploited the known solutions to Erdős’s problem. Consequently this approach does not extend to give a nonzero lower bound for $\dim_{H}({\cal E}^{(k)}({\mathbb{Z}}_{3}))$, for any $k\geq 4$. Theorem 1.7 offers more flexibility in finding ternary expansion identities for integers that could potentially yield nonzero lower bounds in these cases.

## 4 Intersections of Multiplicative Translates of the $3$-Adic Cantor Set: Proofs

We study the $3$-adic Cantor set $\Sigma_{3,\bar{1}}$, defined by

$$\Sigma_{3,\bar{2}}:=\{\lambda\in{\mathbb{Z}}_{3}:~\mbox{the~3-adic~digit~expansion}~(\lambda)_{3}~\mbox{omits~the~digit~2}\}. \tag{4.60}$$

For integers $1\leq M_{1}<M_{2}<\cdots<M_{k}$ we define the intersection set

$$\begin{align*}{\cal C}(M_{1},M_{2},\cdots,M_{k})&:=&\{\lambda\in{\mathbb{Z}}_{3}:~(M_{i}\lambda)_{3}~\mbox{omits~the~digit}~~2\} \tag{4.61}\\ &=&\bigcap_{i=1}^{k}\frac{1}{M_{i}}\Sigma_{3,\bar{1}} \tag{4.62}\end{align*}$$

In §3 we used integers $M_{i}=2^{m_{i}}$ but here we allow arbitrary positive integers $M_{i}$. We study ${\cal C}(1,M)$ for general $M$ and note first that ${\cal C}(1,3^{j}M)={\cal C}(1,M).$. Thus without loss of generality we may reduce to the case $gcd(M,3)=1$. Another simple fact is the following.

**Lemma 4.1** Let $M$ be a positive integer.\

\(1\) If $M\equiv 2(\bmod~3)$ then ${\cal C}(1,M)=\{0\}$.\

\(2\) If $M\equiv 1(\bmod~3)$ then ${\cal C}(1,M)$ is an infinite set.

#### Proof.

\(1\) Suppose $M\equiv 2(\bmod~3)$. If ${\cal C}(1,M)\neq\{0\}$, then it necessarily contains some $\lambda$ with $\lambda\neq 0(\bmod~3)$, since we may divide out any powers of $3$, and multiplication by $3^{j}$ simply shifts digits to the left. Then $\lambda\in\Sigma_{3,\bar{2}}$ implies $\lambda\equiv 1~(\bmod~3)$. Then $M\lambda\equiv 2(\bmod~3)$ so $M\lambda\not\in\Sigma_{3,\bar{2}}$, a contradicting membership in $\sc(1,M)$. Hence no such $\lambda$ exist, and ${\cal C}(1,M)=\{0\}$.

\(2\) Suppose $M\equiv 1(\bmod~3).$ To show ${\cal C}(1,M)$ is an infinite set it suffices to exhibit one nonzero element $\lambda\in{\cal C}^{\ast}(1,M)$, because $3^{j}\lambda\in{\cal C}^{\ast}(1,M)$ for all $j\geq 0$. We may construct such an element $\lambda=(\cdots d_{2}d_{1}d_{0})_{3}$ recursively, starting with the choice $d_{0}=1$. Write $M=\sum_{j=0}^{n}a_{j}3^{j}$, with $a_{0}=1$. Let $M\lambda=\sum_{j=0}^{\infty}c_{j}3^{j}$. Then the $k$-th digit satisfies

$$c_{k}\equiv d_{k}+\left(\sum_{j=1}^{n}a_{j}d_{n-j}\right)+e_{k-1}~(\bmod~3)$$

(with the convention $d_{-1}=d_{-2}=\cdots=d_{-n}=0$), and with $e_{k-1}$ encoding the ”carry digit” information, from the previous terms, which is completely determined by $(d_{0},d_{1},...,d_{k-1}.)$ Since we have two choices $0$, $1$ for $d_{k}$, at least one of them will foce $c_{k}\neq 2~(\bmod~3).$ Thus we can recursively construct an admissible $\lambda$ by induction on $k$.     .\

It is possible to make a detailed analysis of the structure of ${\cal C}(1,M)$ with $M\equiv 1~(\bmod~3)$, and determine their Hausdorff dimensions, which we consider elsewhere. One can show that infinite set ${\cal C}(1,M)$ can be either countable or uncountable, e.g. ${\cal C}(1,49)$ is countably infinite, while ${\cal C}(1,7)$ is uncountable.

Now we upper bound the Hausdorff dimension of ${\cal C}(1,M)$. For $M=3^{j},~(j\geq 0)$ we have ${\cal C}(1,3^{j})=\Sigma_{3,\bar{2}}$, whence $\dim_{H}({\cal C}(1,3^{j}))=\log_{3}(2)\approx 0.63$. The following result treats all other $M\geq 1$.

#### Proof of Theorem 1.6.

We suppose that $M>1$ is an integer that is not a power of $3$, i.e. its ternary expansion $(M)_{3}$ contains at least two nonzero ternary digits. Our object is to upper bound the Hausdorff dimension of

$${\cal C}(1,M):=\Sigma_{3,\bar{2}}\cap M\Sigma_{3,\bar{2}},$$

by $\frac{1}{2}$. By the discussion above we may reduce to the case that $gcd(M,3)=1$, and by Lemma 4.1 we may suppose $M\equiv 1~(\bmod~3),$ since the Hausdorff dimension is $0$ if $M\equiv 2(\bmod~3).$ Thus we can write

$$(M)_{3}=b_{0}+b_{m}3^{m}+\sum_{j=m+1}^{n}b_{j}3^{j},~~~b_{j}\in\{0,1,2\},~\mbox{with}~~b_{0}b_{m}\neq 0. \tag{4.63}$$

and $b_{0}=1$, where the $m$-th digit is the first nonzero ternary digit after the $0$-th digit.

We will study the minimal covers of ${\cal C}(1,M)$ with $3$-adic open sets of measure $3^{-r-1}$ that specify the first $r+1$ digits of the $3$-adic expansion of a number $\lambda\in{\cal C}(1,M)$. These sets are congruence classes $(\bmod~3^{r+1})$ and they have diameter $3^{-(r+1)}.$ We call a congruence class $\lambda~(\bmod~3^{r+1})$ admissible if ${\cal C}^{\ast}(1,M)$ contains at least one element in this congruence class. Our object is to bound above the number of admissible congruence classes $\lambda~(\bmod~3^{r+1})$

Set $\lambda=\sum_{j=0}^{\infty}d_{j}3^{j}\in\Sigma_{3,\bar{2}}$, so that each $d_{j}=0$ or $1$. Now define the digits $a_{j}$ by

$$M\lambda=\sum_{j=0}^{\infty}a_{j}3^{j},~~~a_{j}\in\{0,1,2\}.$$

The condition that $M\lambda\in\Sigma_{3,\bar{2}}$ means each $a_{j}=0$ or $1$ which imposes extra constraints on the $d_{j}$’s.\

Claim 1. Suppose that $(d_{0},d_{1},...,d_{2lm+k-1})$ with $0\leq k<m$ of $\lambda\in{\cal C}(1,M)$ are fixed. Then at least one of the following conditions holds:\

\(i\) There is at most one admissible value for $d_{2lm+k}$ in $\lambda~(\bmod~3^{2lm+k+1})$.\

\(ii\) There are two admissible values for $d_{2lm+k}$ for $\lambda~(\bmod~3^{2lm+k+1})$ and for any fixed choices of $(d_{2lm+k+1},d_{2lm+k+2},...,d_{(2l+1)m+k-1})$ at most three of the four possible values of $(d_{2lm+k},d_{(2l+1)m+k})$ give admissible sequences for $\lambda~(\bmod~3^{(2l+1)m+k}).$\

To prove the claim, suppose that condition (i) doesn’t hold. We then examine the digit $a_{(2l+1)m+k}$ using

$$\begin{align*}M\lambda&\equiv&b_{0}d_{(2l+1)m+k}3^{(2l+1)m+k}+b_{m}d_{(2l+m)+k}3^{(2l+1)m+k} \tag{4.64}\\ &&~~~~~+M(\sum_{j=0}^{2lm+k-1}d_{j}3^{j})+b_{0}d_{2lm+k}3^{2lm+k}~(\bmod~3^{(2l+1)m+k+1}).\end{align*}$$

Define the digits $r_{j}$ by

$$M(\sum_{j=0}^{2lm+k-1}d_{j}3^{j})=\sum_{j=0}^{\infty}r_{j}3^{j},~~~r_{j}\in\{0,1,2\}.$$

We assert that (4.64) then gives the congruence

$$a_{(2l+1)m+k}\equiv b_{0}d_{(2l+1)m+k}+b_{m}d_{2lm+k}+r_{(2l+l)m+k}~(\bmod~3). \tag{4.65}$$

That is, we assert there cannot be any extra ”carry digit” from lower order terms that affects the $(2l+1)m+k$-th $3$-adic digit, coming from the addition of $b_{0}d_{2lm+k}3^{2m+k}$ in (4.64). Namely, the extra term $b_{0}d_{2lm+k}3^{k}$, where $d_{2lm+k}=0$ or $1$ contributes nothing if $d_{2lm+k}=0$, while if $d_{2lm+k}=1$ By our assumption that (i) doesn’t hold, both values $d_{2lm+k}=0,1$ occur for admissible $\lambda(\bmod~3^{2lm+k})$ for these digits. Since $b_{0}=1$ and the $3$-adic digit of $M\lambda$ in the $(2lm+k+1)$-st place is $0$ or $1$, this digit must have been $0$ when $d_{2lm+k}=0$, and $1$ when $d_{2lm+k}=1$, so there can be no ”carry digit” in the addition of $b_{0}d_{2lm+k}3^{k}$, as asserted.

Now consider the pairs $(d_{2lm+k},d_{(2l+1)m+k})$. Of the four values $(00),(01),(10),(11)$ that these may take, the quantities $b_{0}d_{(2l+1)m+k}+b_{m}d_{2lm+k}$ with $b_{0}=1$ and $b_{m}=1$ or $2$ will cover all residue classes $(\bmod~3).$ In particular, at least one choice will result in $a_{(2l+1)m+k}\equiv 2~(\bmod~3)$ in (4.65), and so give a non-admissible set of digits $(\bmod~3^{(2l+1)m+k})$. This proves (ii), and the claim.\

Claim 2. For $M$ having the ternary expansion (4.63) and a given $r\geq 2m$ there are are at most $3^{\frac{1}{2}r+2m}$ admissible congruence classes in ${\cal C}(1,M)$ $(\bmod~3^{r})$.\

To prove the claim, we group the $3$-adic digits in pairs $(d_{2jm+k},d_{(2j+1)m+k)})$, $0\leq k<m$, for all pairs with $(2j+1)m+k\leq r$. There are at most $2m-1$ unpaired digits. Claim $1$ establishes that, conditional on the choice of all other allowed digits, there are at most three permitted choices for the set of paired digits. For each unpaired digit there are at most two choices for its value. Since the number of paired digits is at most $\frac{1}{2}(r+1)$ the total number of admissible sequences $(\bmod~3^{r+1})$ is at most $3^{\frac{1}{2}(r+1)}2^{2m-1}$, which implies Claim 2.\

To conclude the proof, Claim 2 implies that we have a covering ${\cal I}_{r}$ of ${\cal C}(1,M)$ with a set of at most $3^{(\frac{1}{2}r+2m}$ sets, each of diameter $3^{-(r+1)}.$ For each $\epsilon>0$ this covering satisfies

$$\sum_{I\in{\cal I}_{r}}|I|^{\frac{1}{2}+\epsilon}\leq 3^{(\frac{1}{2}r+2m}(3^{-(r+1)})^{\frac{1}{2}+\epsilon}\leq 3^{-(r+1)\epsilon}.$$

Letting $r\to\infty$, this bound implies $\dim_{H}({\cal C}(1,M))\leq\frac{1}{2}+\epsilon.$ Letting $\epsilon\to 0$ gives the result.     \

We do not know whether the bound in Theorem 1.5 is sharp. However it is possible to show that ${\cal C}(1,7)$ has $\dim_{H}{\cal C}(1,7)=\log_{3}(\frac{1+\sqrt{5}}{2})\approx 0.43$.

#### Proof of Theorem 1.7.

We suppose are given $N$ a positive integer with $N\in\Sigma_{3,\bar{2}}\int{\mathbb{Z}}$ and $1\leq M_{1}<M_{2}<\cdots<M_{k}$ with all $NM_{i}\in\Sigma_{3,\bar{2}}.$ Our object is to obtain an explicit nonzero lower bound on the Hausdorff dimension $\dim_{H}({\cal C}(M_{1},M_{2},\cdots,M_{k}))$. We set $n$ equal to the number of ternary digits in $NM_{k}$, so that $n=\lceil\log_{3}NM_{k}\rceil.$ Now we consider the set

$$\Sigma_{C}:=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all~blocks}~~d_{(k+1)n-1}\cdots d_{kn+1}d_{kn}\in\{0^{n},~(N)_{3}\}~\}\subset\Sigma_{3,\overline{2}}.$$

Since each $NM_{j}\in\Sigma_{3,\bar{2}}$ is an integer with at most $n$ ternary digits, we have

$$M_{j}\Sigma_{C}:=\{\lambda=(\cdots d_{2}d_{1}d_{0})_{3}:~\mbox{all~blocks}~d_{(k+1)n-1}\cdots d_{kn+1}d_{kn}\in\{0^{n},~(NM_{j})_{3}\}~\}\subset\Sigma_{3,\bar{2}}.$$

Thus $\Sigma_{C}\subset{\cal C}(M_{1},M_{2},\cdots,M_{k})$. By inspection $\Sigma_{C}$ is a Cantor set which has Hausdorff dimension

$$\dim_{H}\Sigma_{C}=\frac{\log_{3}(2)}{\log_{3}(3^{n})}=\frac{\log_{3}(2)}{\lceil\log_{3}(NM_{k})\rceil},$$

and the result follows.     .\

## 5 Furstenberg Conjecture and Transversality of Semigroup Actions

In 1970 Furstenberg [10, p. 43] formulated the following conjecture which is in the same direction as Erdős’s question.

#### Conjecture ${\bf 2}^{{}^{\prime}}$.

(Furstenberg) Suppose $p$ and $q$ are not powers of the same integer. Then the expansions to the base $B=pq$ of the powers $\{(p^{n})_{pq}:n\geq 1\}$ have the property that any given finite pattern of consecutive base $B$ digits occurs in $(p^{n})_{pq}$ for all sufficiently large $n$.\

For example, for $p=2$ and $q=3$, this conjecture asserts that any given pattern of base $B=6$ digits will occur as consecutive digits in the base $6$ expansion of $(2^{n})_{6}$, for all sufficiently large $n$. The restriction to products $B=pq$ of two (or more) multiplicatively independent elements was motivated by results in Furstenberg’s seminal work [9]. There he showed that for any irrational number $\theta$ the set $\{p^{m}q_{n}\theta(mod~1):m,n\geq 0\}$ is dense on the torus ${\mathbb{R}}/{\mathbb{Z}}$. However it is well known that there is an uncountable set of irrational numbers $\theta$ for which $\{p^{m}\theta:m\geq 0\}$ is not dense on the torus.

Conjecture E in the introduction proposes nevertheless that Furstenberg’s conjecture continues to hold when the base $B=q$ is a prime (in the special case $p=2$, $q=3$). More generally one can ask whether Furstenberg’s conjecture might be valid more generally for base $B$ expansions for arbitrary $B$ with $gcd(B,p)=1$.

A main object of Furstenberg [10] was to introduce a notion of transversality of two semigroups of transformations ${\cal S}_{1}$ and ${\cal S}_{2}$ acting on a compact metric space $X$ with respect to a (suitable) dimension function $dim(A)$ defined on all closed sets $A$.

**Definition 5.1** Two closed sets $A$ and $B$ in a compact metric space $X$ are transverse (for a given dimension function) if

$$dim(A\cap B)\leq\max(dim(A)+dim(B)-dim(X),0).$$

**Definition 5.2** Two semigroups ${\cal S}_{1}$ and ${\cal S}_{2}$ acting on a compact metric space $X$ are transverse (for a given dimension function) if any closed ${\cal S}_{1}$-invariant set $A$ and any closed ${\cal S}_{2}$-invariant set $B$ are themselves transverse, for that dimension function.

He obtained as an immediate consequence of this definition the following result concerning simultaneous invariant sets ([10, p. 42]), which draws on earlier work ([9]).

**Proposition 5.1** (Furstenberg) Suppose that ${\cal S}_{1}$ and ${\cal S}_{2}$ are transverse semigroups acting on a compact metric space $X$, and that ${\cal S}_{1}$ has the additional property:\

(\*) If $A$ is a closed ${\cal S}_{1}$-invariant set with $dim(A)=dim(X)$, then $A=X$.\

Then any proper closed subset of $X$ invariant under both ${\cal S}_{1}$ and ${\cal S}_{2}$ has $dim(A)=0$.

Furstenberg does not construct any transverse semigroups, but as evidence for their existence shows for the following pair of tranformation semigroups that their (nontrivial) simultaneously invariant closed sets satisfy this property ([10, Theorem 3]).

**Proposition 5.2** (Furstenberg) Let ${\mathbb{Z}}_{r}$ be the ring of $r$-adic integers, and suppose that $r=pq$ with $p>1$ and $q>1$ not both powers of the same integer. Define transformations $D_{s}(x)=\lfloor\frac{x}{s}\rfloor$, for $s=p,q,$ and $pq$, and note that $D_{pq}=D_{p}D_{q}=D_{q}D_{p}$. Let ${\cal S}_{p}$ and ${\cal S}_{q}$ denote the semigroups generated by $D_{p}$ and $D_{q}$, respectively. If $A$ is a simultaneously ${\cal S}_{p}$ and ${\cal S}_{q}$ invariant proper closed subset of ${\mathbb{Z}}_{r}$, then $A$ has Hausdorff dimension zero.

The proof of this result draws on his earlier work ([9]). Furstenberg [10, p. 45] goes on to conjecture that ${\cal S}_{p}$ and ${\cal S}_{q}$ are transverse semigroups acting on ${\mathbb{Z}}_{r}$.

Conjectures A and B in the introduction are partially motivated by Furstenberg’s framework but fall outside it. One could approach Conjecture A by considering only the ternary expansions of fractional parts $\{\{\lambda 2^{n}\}\}$, and thus iterating $x\to 2x$ on the compact space $X={\mathbb{R}}/{\mathbb{Z}}$. This defines a larger exceptional set ${\cal E}({\mathbb{R}}/{\mathbb{Z}})$, which contains ${\cal E}({\mathbb{R}})$. Does ${\cal E}({\mathbb{R}}/{\mathbb{Z}})$ have Hausdorff dimension zero? This set includes all dyadic rationals (thus $\lambda=1$), which is a dense set in ${\mathbb{R}}/{\mathbb{Z}}$, so its closure is the whole space $X$, and is not covered by Furstenberg’s results.

Furstenberg’s formulation does not apply to semigroups of transformations on the real numbers because ${\mathbb{R}}$ is not compact. One may ask: Can Furstenberg’s framework be generalized to apply to semigroups of operators acting on the real numbers, or the integers?

## 6 Concluding Remarks

We conclude by reviewing some history related to Erdős’s question. Erdős [4] raised his question on ternary expansions of $2^{n}$ in connection with his conjecture that the binomial coefficient ${{2n}\choose{n}}$ is not squarefree for all $n\geq 5$. This binomial coefficient is divisible by $4$ except for $n=2^{k}$, so it is natural to examine when larger primes divide ${{2^{k+1}}\choose{2^{k}}}$. Here one has

$$3~\mbox{does~not~divide}~{{2^{k+1}}\choose{2^{k}}}\Longleftrightarrow\mbox{The~ternary~ expansion ~of}~2^{n}~\mbox{omits the digit}~2,$$

as follows from Lucas’s theorem (Lucas[16], see Graham et al. [14, Exercise 5.61]). This led Erdős to raise his ternary expansion question, since a positive answer to it would establish his binomial coefficient conjecture.

As it turned out, Erdős’s binomial coefficient conjecture was later resolved affirmatively, without answering the ternary expansion question. In 1985 Sarkozy [21] proved that ${{2n}\choose{n}}$ is not squarefree for all sufficiently large $n$. About 1995, Granville and Ramaré [11] and, independently, Velammal [24] proved it for all $n\geq 5$.

The theme of this paper is that Erdős’s unconventional question retains interest for its own sake, even though the problem that originally motivated its study has been solved.

## References

- [1]  A. Baker, Transcendental Number Theory, Cambridge University Press: Cambridge 1975
- [2]  A. Dubickas, Arithmetical properties of powers of algebraic integers, Bull. Lond. Math. Soc. 38 (2006), 70–80.
- [3]  A. Dubickas and A. Novikas, Integer parts of powers of rational numbers, Math. Z. 251 (2005), 635–648.
- [4]  P. Erdős, Some unconventional problems in number theory, Math. Mag. 52, No. 2 (1979), 67–70.
- [5]  P. Erdős and R. L. Graham, Old and New Problems and Results in Combinatorial Number Theory, Monograph No. 28 de L’Enseign. Math., Univ. of Geneva 1980.
- [6]  K. Falconer, The geometry of fractal sets, Cambridge Tracts in Mathematics No. 85, Cambridge Univ. Press: Cambridge 1985.
- [7]  K. Falconer, Fractal Geometry: Mathematical Foundations and Applications, John Wiley & Sons: Chichester 1990.
- [8]  L. Flatto, J. C. Lagarias and A. Pollington, On the range of fractional parts $\{\xi(\frac{p}{q})^{n}\}$, Acta Arith. 70 (1995), 125–147.
- [9]  H. Furstenberg, Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation, Math. Systems Theory 1 (1967) 1–49.
- [10]  H. Furstenberg, Intersections of Cantor sets and transversality of semigroups, in: Problems in Analysis: (Symposium Salomon Bochner, Princeton Univ. 1969), pp. 41–59, Princeton Univ. Press; Princeton 1970.
- [11]  A. Granville and O. Ramaré, Explicit bounds on exponential sums and the scarcity of sqarefree binomial coefficients, Mathematika 43 (1996), 73–107.
- [12]  H. Gupta, Powers of $2$ and sums of distinct powers of $3$, Univ. Beograd Publ. Elecktrotehn. Fak. Ser. Mat. Fiz. No. 602–633 (1978), 151–158. (MR 0580438)
- [13]  R. K. Guy, Unsolved Problems in Number Theory, Second Edition, Springer-Verlag: New York 1994.
- [14]  R. L. Graham, D. Knuth and O. Patashnik, Concrete Mathematics, Second Edition. Addison-Wesley: Reading, Mass. 1994.
- [15]  D. Lind and B. Marcus, An Introduction to Symbolic Dynamics and Coding, Cambridge Univ. Press: Cambridge 1995.
- [16]  E. Lucas, Sur les congruences des nombres eulériens et des coefficients différentials des fonctions trigonométriques, suivant un module premier, Bull. Soc. Math. France 6 (1878), 49–54.
- [17]  R. D. Mauldin and S. C. Williams, Hausdorff dimension in graph directed constructions, Trans. Amer. Math. Soc. 309 (1988), 811–829.
- [18]  W. Narkiewicz, A note on a paper of H. Gupta concerning powers of $2$ and $3$, Univ. Beograd Publ. Elecktrotehn. Fak. Ser. Mat. Fiz. No. 678–715 (1980), 173–174. (MR 0623247)
- [19]  G. Rhin, Approximants de Padé et mesures effectives d’irrationalité, Progress in Mathematics, 71 (1987), 155–164.
- [20]  C. A. Rogers, Hausdorff Measures, Cambridge University Press: Cambridge 1970. (Reprint: 1998).
- [21]  A. Sárközy, On divisors of binomial coefficients I, J. Number Theory 20 (1985) , 70–80.
- [22]  J. Simons and B. M. M. de Weger, Theoretical and computational bounds for $m$-cycles of the $3n+1$ problem, Acta Arith. 117 (2005), 51–70.
- [23]  N. E. Slater, Gaps and steps for the sequence $n\theta~(\bmod~1)$, Math. Proc. Camb. Phil. Soc. 63 (1967), 1115–1123.
- [24]  G. Velammal, Is the binomial coefficient ${{2n}\choose{n}}$ squarefree?, Hardy-Ramanujan J. 18 (1995), 23–45.

Jeffrey C. Lagarias\
Dept. of Mathematics\
The University of Michigan\
Ann Arbor, MI 48109-1043\
email: lagarias@umich.edu

[^1]: MSC Classification (2000): 11A63 (Primary), 11K16, 11K41, 26A18, 37A45 (Secondary)
