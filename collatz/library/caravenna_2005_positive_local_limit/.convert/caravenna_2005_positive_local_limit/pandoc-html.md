A local limit theorem for random walks\
conditioned to stay positive
=======================================

Francesco Caravenna

## Abstract.

We consider a real random walk $S_{n}=X_{1}+\ldots+X_{n}$ attracted (without centering) to the normal law: this means that for a suitable norming sequence $a_{n}$ we have the weak convergence $S_{n}/a_{n}\Rightarrow\varphi(x)\text{\rm d}x$, $\varphi(x)$ being the standard normal density. A local refinement of this convergence is provided by Gnedenko’s and Stone’s Local Limit Theorems, in the lattice and nonlattice case respectively.

Now let ${\mathcal{C}}_{n}$ denote the event $(S_{1}>0,\ldots,S_{n}>0)$ and let $S_{n}^{+}$ denote the random variable $S_{n}$ conditioned on ${\mathcal{C}}_{n}$: it is known that $S_{n}^{+}/a_{n}\Rightarrow\varphi^{+}(x)\text{\rm d}x$, where $\varphi^{+}(x):=x\exp(-x^{2}/2)\boldsymbol{1}_{(x\geq 0)}$. What we establish in this paper is an equivalent of Gnedenko’s and Stone’s Local Limit Theorems for this weak convergence. We also consider the particular case when $X_{1}$ has an absolutely continuous law: in this case the uniform convergence of the density of $S_{n}^{+}/a_{n}$ towards $\varphi^{+}(x)$ holds under a standard additional hypothesis, in analogy to the classical case. We finally discuss an application of our main results to the asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike the classical proofs of the LLT, we make no use of characteristic functions: our techniques are rather taken from the so–called Fluctuation Theory for random walks.

*Key words and phrases:* Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory

*2000 Mathematics Subject Classification* 60G50, 60F05, 60K05

## 1. Introduction and results

### 1.1. The nonlattice case

Let $S_{n}=X_{1}+\ldots+X_{n}$ be a real random walk attracted (without centering) to the normal law. This means that $\{X_{k}\}$ is an IID sequence of real random variables, and for a suitable norming sequence $a_{n}$ we have the weak convergence

$$S_{n}/a_{n}\Rightarrow\varphi(x)\,\text{\rm d}x\,,\qquad\varphi(x):=\frac{1}{\sqrt{2\pi}}\,e^{-x^{2}/2}\,. \tag{1.1}$$

This is the case for example when $\boldsymbol{\mathrm{E}}(X_{1})=0$ and $\boldsymbol{\mathrm{E}}(X_{1}^{2})=:\sigma^{2}\in(0,\infty)$ with $a_{n}:=\sigma\sqrt{n}$, by the Central Limit Theorem.

We recall that, by the standard theory of stability [10, §IX.8 & §XVII.5], for equation (1.1) to hold it is necessary and sufficient that $\boldsymbol{\mathrm{E}}(X_{1})=0$, that the truncated variance $V(t):=\boldsymbol{\mathrm{E}}(X_{1}^{2}\,\boldsymbol{1}_{(|X_{1}|\leq t)})$ be slowly varying at $\infty$ (that is $V(ct)/V(t)\to 1$ as $t\to\infty$ for every $c>0$) and that the sequence $a_{n}$ satisfy the condition $a_{n}^{2}\sim nV(a_{n})$ as $n\to\infty$.

For the moment we assume that the law of $X_{1}$ is nonlattice, that is not supported in $(b+c\mathbb{Z})$ for any $b\in\mathbb{R},c>0$. Then a local refinement of (1.1) is provided by Stone’s Local Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4])

$$a_{n}\,\boldsymbol{\mathrm{P}}\big(S_{n}\in[x,x+h)\,\big)=h\,\varphi(x/a_{n})+o(1)\qquad(n\to\infty)\,, \tag{1.2}$$

uniformly for $x\in\mathbb{R}$ and $h$ in compact sets in $\mathbb{R}^{+}$.

In this paper we consider the asymptotic behavior of the random walk $\{S_{n}\}$ conditioned to stay positive. More precisely, let ${\mathcal{C}}_{n}:=(S_{1}>0,\ldots,S_{n}>0)$ and let $S_{n}^{+}$ denote the random variable $S_{n}$ under the conditional probability $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$: if (1.1) holds then one has an analogous weak convergence result for $S_{n}^{+}/a_{n}$, namely

$$S_{n}^{+}/a_{n}\Rightarrow\varphi^{+}(x)\,\text{\rm d}x\,,\qquad\varphi^{+}(x):=x\,e^{-x^{2}/2}\,\boldsymbol{1}_{(x\geq 0)}\,. \tag{1.3}$$

This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the whole process $\{S_{\lfloor nt\rfloor}/a_{n}\}_{t\in[0,1]}$ under $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$ converges weakly as $n\to\infty$ to the standard Brownian meander process $\{B_{t}^{+}\}_{t\in[0,1]}$, and $\varphi^{+}(x)\,\text{\rm d}x$ is the law of $B_{1}^{+}$, cf. [15].

Our main result is an analogue of Stone’s LLT for the weak convergence (1.3).

**Theorem 1.** If $X_{1}$ is nonlattice and (1.1) holds, then

$$a_{n}\,\boldsymbol{\mathrm{P}}\big(S_{n}\in[x,x+h)\,\big|\,{\mathcal{C}}_{n}\big)=h\,\varphi^{+}(x/a_{n})+o(1)\qquad(n\to\infty)\,, \tag{1.4}$$

uniformly for $x\in\mathbb{R}$ and $h$ in compact sets in $\mathbb{R}^{+}$.

The main difficulty with respect to the classical case is given by the fact that under the conditional probability $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$ the increments of the walk $\{X_{k}\}$ are no longer independent. This is a major point in that the standard proof of Stone’s LLT relies heavily on characteristic functions methods. As a matter of fact, we make no use of characteristic functions: our methods are rather of combinatorial nature, and we make an essential use of the so–called Fluctuation Theory for random walks. The core of our proof consists in expressing the law of $S_{n}$ under $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$ as a suitable mixture of the laws of $\{S_{k}\}_{0\leq k\leq n}$ under the unconditioned measure $\boldsymbol{\mathrm{P}}$, to which Stone’s LLT can be applied. Thus our “Positive LLT” is in a sense directly derived from Stone’s LLT.

We point out that our methods may in principle be applied to the case when the random walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general setting.

### 1.2. The lattice case

Let us consider now the lattice case: we assume that $X_{1}$ is supported in $(b+c\mathbb{Z})$, for the least such $c$. In this case the local version of (1.1) is given by Gnedenko’s Local Limit Theorem [2, §8.4], which says that

$$\frac{a_{n}}{c}\,\boldsymbol{\mathrm{P}}\big(S_{n}=bn+cx\big)=\varphi\big((bn+cx)/a_{n}\big)+o(1)\qquad(n\to\infty)\,, \tag{1.5}$$

uniformly for $x\in\mathbb{Z}$.

We can derive the local version of (1.3) also in this setting.

**Theorem 2.** If $X_{1}$ is lattice with span 1 and (1.1) holds, then

$$\frac{a_{n}}{c}\,\boldsymbol{\mathrm{P}}\big(S_{n}=bn+cx\,\big|\,{\mathcal{C}}_{n}\big)=\varphi^{+}\big((bn+cx)/a_{n}\big)+o(1)\qquad(n\to\infty)\,,$$

uniformly for $x\in\mathbb{Z}$.

The proof is omitted since it can be recovered from the proof of Theorem 1 with only slight modifications (some steps are even simpler).

### 1.3. The density case

When the law of $X_{1}$ is absolutely continuous with respect to Lebesgue measure and (1.1) holds, one may ask whether the density of $S_{n}/a_{n}$ converges to $\varphi(x)$ in some pointwise sense. However, it is easy to build examples [11, §46] satisfying (1.1), such that for every $n$ the density of $S_{n}/a_{n}$ is unbounded in any neighborhood of 0: therefore without some extra–assumption one cannot hope for convergence to hold at each point. Nevertheless, if one looks for the uniform convergence of the density, then there is a simple condition which turns out to be necessary and sufficient.

**Assumption 1.** The law of $X_{1}$ is absolutely continuous, and for some $k\in\mathbb{N}$ the density $f_{k}(x)$ of $S_{k}$ is essentially bounded: $f_{k}(x)\in L^{\infty}(\mathbb{R},\text{\rm d}x)$.

It is easy to see that if this assumption holds, then for large $n$ the density $f_{n}(x)$ admits a bounded and continuous version. A proof that Assumption 1 yields the uniform convergence of the (continuous versions of the) density of $S_{n}/a_{n}$ towards $\varphi(x)$, namely

$$\sup_{x\in\mathbb{R}}\big|a_{n}f_{n}(a_{n}x)-\varphi(x)\big|\to 0\qquad(n\to\infty)\,,$$

can be found in [11, §46]. On the other side, the necessity of Assumption 1 for the above convergence to hold is evident.

We can derive a completely analogous result for $S_{n}^{+}$.

**Theorem 3.** Assume that $X_{1}$ satisfies Assumption 1, and that (1.1) holds. Then:

1.  $S_{n}^{+}$ has an absolutely continuous law, whose density $f_{n}^{+}(x)$ is bounded and continuous (except at $x=0$) for large $n$;

2.  the (continuous version of the) density of $S_{n}^{+}/a_{n}$ converges uniformly to $\varphi^{+}(x)$:

    $$\sup_{x\in\mathbb{R}}\big|a_{n}f_{n}^{+}(a_{n}x)-\varphi^{+}(x)\big|\to 0\qquad(n\to\infty)\,.$$

This Theorem can be proved following very closely the proof of Theorem 1: in fact equation (3.1) in Section 3 provides an explicit expression for $f_{n}^{+}(x)$, that can be shown to converge to $\varphi^{+}(x)$ with the very same arguments given in Section 4.

### 1.4. Asymptotic behavior of the ladder renewal measure

As a by–product of the Local Limit Theorems described above, we have a result on the asymptotic behavior of the renewal measure of the ladder variables process. For simplicity we take the arithmetic setting, assuming that $X_{1}$ is supported by $\mathbb{Z}$ and it is aperiodic, but everything works similarly in the general lattice and nonlattice cases. The renewal mass function $u(n,x)$ of the ladder variables process is defined for $n\in\mathbb{N},\ x\in\mathbb{Z}$ by

$$u(n,x):=\sum_{r=0}^{\infty}\boldsymbol{\mathrm{P}}\big(T_{r}=n,H_{r}=x\big)=\boldsymbol{\mathrm{P}}\big(n\text{ is a ladder epoch},S_{n}=x\big)\,, \tag{1.6}$$

where $\{(T_{k},H_{k})\}$ is the (strict, ascending) ladder variables process associated to the random walk (the definitions are given in Section 2). Generalizing some earlier result of [14], in [1] it has been shown that, for $\{x_{n}\}$ such that $x_{n}/a_{n}\to 0$,

$$u(n,x_{n})\sim\frac{1}{\sqrt{2\pi}\,n\,a_{n}}\,U(x_{n}-1)\sim\frac{1}{n}\,\boldsymbol{\mathrm{P}}\big(S_{n}=x_{n}\big)\,U(x_{n}-1)\qquad(n\to\infty)\,, \tag{1.7}$$

where $U(x):=\sum_{r=0}^{\infty}\boldsymbol{\mathrm{P}}(H_{r}\leq x)$ is the distribution function of the renewal measure associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1] is carried out under the assumption that $\boldsymbol{\mathrm{E}}(X_{1}^{2})<\infty$, but it can be easily extended to the general case).

With the methods of the present paper we are able to show that the same relation is valid for $x=O(a_{n})$, with no further restriction on $X_{1}$ other than the validity of (1.1).

**Theorem 4.** Let $X_{1}$ be arithmetic with span 1 and such that equation (1.1) holds. Then for $x\in\mathbb{Z}$

$$u(n,x)=\frac{1}{n}\,\boldsymbol{\mathrm{P}}\big(S_{n}=x\big)\,U(x-1)\,\big(1+o(1)\big)\qquad(n\to\infty)\,, \tag{1.8}$$

uniformly for $x/a_{n}\in[\varepsilon,1/\varepsilon]$, for every fixed $\varepsilon>0$.

The proof of this theorem is a direct consequence of Theorem 2: the details are worked out in Section 2.5.

Notice that in the r.h.s. of (1.8) we could as well write $U(x)$ instead of $U(x-1)$, since $x\to\infty$ as $n\to\infty$. Also observe that putting together equation (1.7) with Theorem 4 one has the stronger result that equation (1.8) holds uniformly for $x/a_{n}\in[0,K]$, for every fixed $K>0$.

We point out that Theorem 4 has been obtained also in [4], where the authors study random walks conditioned to stay positive in a different sense.

### 1.5. Outline of the paper

The exposition is organized as follows: in Section 2 we recall some basic facts on Fluctuation Theory and stable laws, and we set the relative notation; we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of Theorem 1, which has been split in two parts. The first one, in Section 3, contains the core of the proof: using Fluctuation Theory we obtain an alternative expression for the law of $S_{n}^{+}$, see equation (3.1), and we prove a crucial weak convergence result connected to the renewal measure of the ladder variables process. Then in Section 4 we apply these preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor points have been deferred to the appendix.

## 2. Fluctuation Theory and some applications

In this section we are going to recall some basic facts about Fluctuation Theory for random walks, especially in connection with the theory of stable laws, and to derive some preliminary results. Standard references on the subject are [10] and [2].

### 2.1. Regular variation

A positive sequence $d_{n}$ is said to be regularly varying of index $\alpha\in\mathbb{R}$ (we denote this by $d_{n}\in R_{\alpha}$) if $d_{n}\sim L_{n}\,n^{\alpha}$ as $n\to\infty$, where $L_{n}$ is slowly varying at $\infty$ in that $L_{\lfloor tn\rfloor}/L_{n}\to 1$ as $n\to\infty$, for every $t>0$. If $d_{n}\in R_{\alpha}$ with $\alpha\neq 0$, up to asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that $d_{n}=d(n)$, with $d(\cdot)$ a continuous, strictly monotone function, whose inverse will be denoted by $d^{-1}(\cdot)$. Observe that if $d_{n}\in R_{\alpha}$ then $d^{-1}(n)\in R_{1/\alpha}$ and $1/d_{n}\in R_{-\alpha}$.

Let us recall two basic facts on regularly varying sequences that will be used a number of times in the sequel. The first one is a uniform convergence property [2, Th.1.2.1]: if $d_{n}\in R_{\alpha}$, then

$$d_{\lfloor tn\rfloor}=t^{\alpha}\,d_{n}\,\big(1+o(1)\big)\qquad(n\to\infty)\,, \tag{2.1}$$

uniformly for $t\in[\varepsilon,1/\varepsilon]$, for every fixed $\varepsilon>0$. The second basic fact [2, Prop.1.5.8] is that if $d_{n}\in R_{\alpha}$ with $\alpha>-1$, then

$$\sum_{k=1}^{n}d_{k}\sim\frac{nd_{n}}{\alpha+1}\qquad(n\to\infty)\,. \tag{2.2}$$

### 2.2. Ladder variables and stability

The first (strict ascending) ladder epoch $T_{1}$ of a random walk $S_{n}=X_{1}+\ldots+X_{n}$ is the first time the random walk enters the positive half line, and the corresponding ladder height $H_{1}$ is the position of the walk at that time:

$$T_{1}:=\inf\{n>0:S_{n}>0\}\qquad H_{1}:=S_{T_{1}}\,.$$

Iterating these definitions one gets the following ladder variables: more precisely, for $k>1$ one defines inductively

$$T_{k}:=\inf\{n>T_{k-1}:S_{n}>H_{k-1}\}\qquad H_{k}:=S_{T_{k}}\,,$$

and for convenience we put $(T_{0},H_{0}):=(0,0)$. The weak ascending ladder variables are defined in a similar way, just replacing $>$ by $\geq$ in the relations $(S_{n}>0)$ and $(S_{n}>H_{k-1})$ above. In the following we will rather consider the weak descending ladder variables $(\overline{T}_{k},\overline{H}_{k})$, which are by definition the weak ascending ladder variables of the walk $\{-S_{n}\}$. Observe that, by the strong Markov property, both $\{(T_{k},H_{k})\}_{k}$ and $\{(\overline{T}_{k},\overline{H}_{k})\}_{k}$ are bidimensional renewal processes, that is random walks on $\mathbb{R}^{2}$ with step law supported in the first quadrant.

It is known that $X_{1}$ is in the domain of attraction (without centering) of a stable law if and only if $(T_{1},H_{1})$ lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play a fundamental role in our derivation: let us specialize it to our setting. By hypothesis $X_{1}$ is attracted to the normal law, that is $S_{n}/a_{n}\Rightarrow\varphi(x)\,\text{\rm d}x$, so that by the standard theory of stability $a_{n}\in R_{1/2}$. We define two sequences $b_{n},\ c_{n}$ by

$$\log\frac{n}{\sqrt{2}}=\sum_{m=1}^{\infty}\frac{\rho_{m}}{m}\,e^{-\frac{m}{b_{n}}}\qquad c_{n}:=a(b_{n})\,, \tag{2.3}$$

where $\rho_{m}:=\boldsymbol{\mathrm{P}}(S_{m}>0)$: then $b_{n}\in R_{2}$, $c_{n}\in R_{1}$ and we have the weak convergence

$$\bigg(\frac{T_{n}}{b_{n}}\,,\frac{H_{n}}{c_{n}}\bigg)\Rightarrow Z\,,\qquad\boldsymbol{\mathrm{P}}\big(Z\in(\text{\rm d}x,\,\text{\rm d}y)\big)=\frac{e^{-1/2x}}{\sqrt{2\pi}\,x^{3/2}}\boldsymbol{1}_{(x\geq 0)}\,\text{\rm d}x\cdot\,\delta_{1}(\text{\rm d}y)\,, \tag{2.4}$$

where $\delta_{1}(\text{\rm d}y)$ denotes the Dirac measure at $y=1$.

Thus the first ladder epoch $T_{1}$ is attracted to the positive stable law of index $1/2$, as for the simple random walk case:

$$\frac{T_{n}}{b_{n}}\Rightarrow Y,\qquad\boldsymbol{\mathrm{P}}\big(Y\in\text{\rm d}x\big)=\frac{e^{-1/2x}}{\sqrt{2\pi}\,x^{3/2}}\boldsymbol{1}_{(x\geq 0)}\,\text{\rm d}x\,,$$

while for $\{H_{k}\}$ one has a generalized law of large numbers, with norming sequence $c_{n}$: $H_{n}/c_{n}\Rightarrow 1$ (that is $H_{1}$ is relatively stable, cf. [2, §8.8]).

We stress that we choose the sequence $a_{n}$ to be increasing, and by (2.3) $b_{n}$ and $c_{n}$ are increasing too. We also recall that the norming sequence $b_{n}$ is sharply linked to the probability tail of the random variable $T_{1}$, by the relation

$$\boldsymbol{\mathrm{P}}\big(T_{1}>b_{n}\big)\sim\sqrt{\frac{2}{\pi}}\;\frac{1}{n}\,. \tag{2.5}$$

In fact, this condition is necessary and sufficient in order that a sequence $b_{n}$ be such that $T_{n}/b_{n}\Rightarrow Y$, cf. [10, §XIII.6].

**Remark 1.** It has already been noticed that when the step $X_{1}$ has finite (nonzero) variance and zero mean,

$$\boldsymbol{\mathrm{E}}\big(X_{1}\big)=0\qquad\boldsymbol{\mathrm{E}}\big(X_{1}^{2}\big)=:\sigma^{2}\in\,(0,\infty)\,,$$

by the Central Limit Theorem one can take $a_{n}=\sigma\sqrt{n}$ in order that equation (1.1) holds. In other words, $X_{1}$ is in the normal domain of attraction of the normal law. In this case the first ladder height $H_{1}$ is integrable [5] and the behavior of the tail of $T_{1}$ is given by

$$\boldsymbol{\mathrm{P}}\big(T_{1}>n\big)\sim\frac{2\,\boldsymbol{\mathrm{E}}(H_{1})}{\sigma\sqrt{2\pi}}\frac{1}{\sqrt{n}}\qquad(n\to\infty)\,,$$

cf. [10, Th.1 in §XII.7 & Th.1 in §XVIII.5]. This means that also $T_{1}$ and $H_{1}$ belong to the normal domain of attraction of their respective limit law, and one can take

$$b_{n}=\frac{\boldsymbol{\mathrm{E}}(H_{1})^{2}}{\sigma^{2}}\,n^{2}\qquad c_{n}=\boldsymbol{\mathrm{E}}(H_{1})\,n$$

in order that (2.4) holds (we have used the law of large numbers for $H_{1}$ and relation (2.5) for $T_{1}$).

### 2.3. An asymptotic result

As an application of the results exposed so far, we derive the asymptotic behavior of $\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})$ as $n\to\infty$, which will be needed in the sequel. The connection with Fluctuation Theory is given by the fact that

$${\mathcal{C}}_{n}:=\big(S_{1}>0,\ldots,S_{n}>0\big)=\big(\overline{T}_{1}>n\big)\,.$$

In analogy to what we have seen for $T_{1}$, the fact that the random walk is attracted to the normal law implies that $\overline{T}_{1}$ lies in the domain of attraction of the positive stable law of index $1/2$. Therefore $\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})\in R_{-1/2}$, and denoting by $\psi(t):=\boldsymbol{\mathrm{E}}(\exp(-t\overline{T}_{1}))$ the Laplace transform of $\overline{T}_{1}$, by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that

$$\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})\sim\frac{1}{\sqrt{\pi}}\,\big(1-\psi(1/n)\big)\qquad(n\to\infty)\,.$$

Now, for $\psi(t)$ we have the following explicit expression [10, Th.1 in §XII.7]:

$$-\log(1-\psi(t))\;=\;\sum_{m=1}^{\infty}\frac{\overline{\rho}_{m}}{m}e^{-mt}\;=\;-\log(1-e^{-t})-\sum_{m=1}^{\infty}\frac{\rho_{m}}{m}e^{-mt}\,,$$

where $\overline{\rho}_{m}:=\boldsymbol{\mathrm{P}}(S_{m}\leq 0)$. A look to (2.3) then yields the desired asymptotic behavior:

$$\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})\sim\frac{1}{\sqrt{2\pi}}\,\frac{b^{-1}(n)}{n}\qquad(n\to\infty)\,. \tag{2.6}$$

### 2.4. Two combinatorial identities

The power of Fluctuation Theory for the study of random walks is linked to some fundamental identities. The most famous one is the so-called Duality Lemma [10, §XII] which can be expressed as

$$\boldsymbol{\mathrm{P}}\big(n\ \text{is a ladder epoch},S_{n}\in\text{\rm d}x\big)=\boldsymbol{\mathrm{P}}\big({\mathcal{C}}_{n},S_{n}\in\text{\rm d}x\big)\,, \tag{2.7}$$

where by $(n\ \text{is a ladder epoch})$ we mean of course the disjoint union $\cup_{k\geq 0}(T_{k}=n)$, and by $\boldsymbol{\mathrm{P}}(A,Z\in\text{\rm d}x)$ we denote the finite measure $B\mapsto\boldsymbol{\mathrm{P}}(A,Z\in B)$. A second important identity, recently discovered by Alili and Doney [1], will play a fundamental role for us:

$$\boldsymbol{\mathrm{P}}\big(T_{k}=n,H_{k}\in\text{\rm d}x\big)=\frac{k}{n}\,\boldsymbol{\mathrm{P}}\big(H_{k-1}<S_{n}\leq H_{k},S_{n}\in\text{\rm d}x\big)\,. \tag{2.8}$$

We point out that both the above identities are of purely combinatorial nature, in the sense that they can be proved by relating the events on the two sides with suitable one to one, measure preserving transformations on the sample paths space.

### 2.5. Proof of Theorem 4

We recall that by hypothesis $\varepsilon$ is a fixed positive number. We start from the definition (1.6) of $u(n,x)$: applying the Duality Lemma (2.7) we get

$$u(n,x)=\boldsymbol{\mathrm{P}}\big(\,{\mathcal{C}}_{n},S_{n}=x\big)=\boldsymbol{\mathrm{P}}\big(\,{\mathcal{C}}_{n}\big)\,\boldsymbol{\mathrm{P}}\big(S_{n}=x\,\big|\,{\mathcal{C}}_{n}\big)\,. \tag{2.9}$$

Observe that

$$\inf_{z\in[\varepsilon,1/\varepsilon]}\varphi^{+}(z)>0\qquad\inf_{z\in[\varepsilon,1/\varepsilon]}\varphi(z)>0\,,$$

which implies that both Theorem 2 and Gnedenko’s LLT (1.5) hold also in a ratio sense, namely

$$\begin{aligned}\boldsymbol{\mathrm{P}}\big(S_{n}=x\,\big|\,{\mathcal{C}}_{n}\big)&=\frac{1}{a_{n}}\,\varphi^{+}(x/a_{n})\,\big(1+o(1)\big)\qquad(n\to\infty)\\ \boldsymbol{\mathrm{P}}\big(S_{n}=x\,\big)&=\frac{1}{a_{n}}\,\varphi\,(x/a_{n})\,\big(1+o(1)\big)\qquad(n\to\infty)\,,\end{aligned}$$

uniformly for $x/a_{n}\in[\varepsilon,1/\varepsilon]$. Since $\varphi^{+}(z)=\sqrt{2\pi}\,z\,\varphi(z)$ for $z>0$, it follows that

$$\boldsymbol{\mathrm{P}}\big(S_{n}=x\,\big|\,{\mathcal{C}}_{n}\big)=\sqrt{2\pi}\,\frac{x}{a_{n}}\,\boldsymbol{\mathrm{P}}\big(S_{n}=x\,\big)\,\big(1+o(1)\big)\qquad(n\to\infty)\,, \tag{2.10}$$

uniformly for $x/a_{n}\in[\varepsilon,1/\varepsilon]$.

The asymptotic behavior of $\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})$ is given by (2.6), and comparing equation (1.8) with (2.10) and (2.9) we are left with proving that

$$U(x)=x\,\frac{b^{-1}(n)}{a(n)}\,\big(1+o(1)\big)\qquad(n\to\infty)\,,$$

uniformly for $x/a_{n}\in[\varepsilon,1/\varepsilon]$. We recall that $U(x)$ is the distribution function of the renewal measure associated to the ladder height process $\{H_{k}\}$, which is relatively stable, since $H_{n}/c_{n}\Rightarrow 1$ as $n\to\infty$. Then Theorem 8.8.1 in [2] gives that $U(x)\sim c^{-1}(x)$ as $x\to\infty$, hence it rests to show that

$$\frac{x}{c^{-1}(x)}\,\frac{b^{-1}(n)}{a(n)}\to 1\qquad(n\to\infty)\,,$$

uniformly for $x/a_{n}\in[\varepsilon,1/\varepsilon]$, or equivalently, setting $x=z\,a_{n}$, that

$$\frac{z\,b^{-1}(n)}{c^{-1}(z\,a(n))}\to 1\qquad(n\to\infty)\,,$$

uniformly for $z\in[\varepsilon,1/\varepsilon]$. However, as $c^{-1}(\cdot)\in R_{1}$, by (2.1) we have that

$$c^{-1}(z\,a(n))\sim z\,c^{-1}(a(n))\qquad(n\to\infty)\,,$$

uniformly for $z\in[\varepsilon,1/\varepsilon]$, and the proof is completed observing that $c^{-1}(a(n))=b^{-1}(n)$, by the definition (2.3) of $c_{n}$.∎

## 3. Proof of Theorem 1: first part

### 3.1. A fundamental expression

We are going to use Fluctuation Theory to express the law of $S_{n}^{+}$ in a more useful way. For $x>0$ and $n>1$ we have

$$\begin{aligned}&n\,\boldsymbol{\mathrm{P}}\big({\mathcal{C}}_{n},\,S_{n}\in\text{\rm d}x\big)\overset{\eqref{eq:comb_id1}}{=}n\,\boldsymbol{\mathrm{P}}\big(n\text{ is a ladder epoch},\,S_{n}\in\text{\rm d}x\big)\\ &\qquad=\sum_{r=1}^{\infty}n\,\boldsymbol{\mathrm{P}}\big(T_{r}=n,\,S_{n}\in\text{\rm d}x\big)\overset{\eqref{eq:comb_id2}}{=}\sum_{r=1}^{\infty}r\,\boldsymbol{\mathrm{P}}\big(H_{r-1}<x\leq H_{r},\,S_{n}\in\text{\rm d}x\big)\,,\end{aligned}$$

where we have used both the combinatorial identities (2.7), (2.8). With a simple manipulation we get

$$\begin{aligned}&\sum_{r=1}^{\infty}r\,\boldsymbol{\mathrm{P}}\big(H_{r-1}<x\leq H_{r},\,S_{n}\in\text{\rm d}x\big)=\sum_{r=1}^{\infty}\sum_{k=0}^{r-1}\boldsymbol{\mathrm{P}}\big(H_{r-1}<x\leq H_{r},\,S_{n}\in\text{\rm d}x\big)\\ &\qquad=\sum_{k=0}^{\infty}\sum_{r=k+1}^{\infty}\boldsymbol{\mathrm{P}}\big(H_{r-1}<x\leq H_{r},\,S_{n}\in\text{\rm d}x\big)=\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(H_{k}<x,\,S_{n}\in\text{\rm d}x\big)\,,\end{aligned}$$

and using the Markov property

$$\boldsymbol{\mathrm{P}}\big(H_{k}<x,\,S_{n}\in\text{\rm d}x\big)=\sum_{m=0}^{n-1}\int_{[0,x)}\boldsymbol{\mathrm{P}}\big(T_{k}=m,\,H_{k}\in\text{\rm d}z\big)\,\boldsymbol{\mathrm{P}}\big(S_{n-m}\in\text{\rm d}x-z\big)\,.$$

In conclusion we obtain the following relation (which is essentially the same as equation (10) in [1]):

$$\begin{align*}&\boldsymbol{\mathrm{P}}\big(S_{n}/a_{n}\in\text{\rm d}x\,\big|\,{\mathcal{C}}_{n}\big)\\ &\qquad=\;\frac{1}{n\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})}\,\sum_{m=0}^{n-1}\int_{[0,a_{n}x)}\Bigg(\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(T_{k}=m,\,H_{k}\in\text{\rm d}z\big)\Bigg)\,\boldsymbol{\mathrm{P}}\big(S_{n-m}\in a_{n}\text{\rm d}x-z\big)\\ &\qquad=\;\frac{b^{-1}(n)}{n\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})}\>\int_{[0,1)\times[0,x)}\text{\rm d}\mu_{n}(\alpha,\beta)\;\boldsymbol{\mathrm{P}}\bigg(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{n}}\in\text{\rm d}x-\beta\bigg)\,, \tag{3.1}\end{align*}$$

where $\mu_{n}$ is the finite measure on $[0,1)\times[0,\infty)$ defined by

$$\mu_{n}(A)\;:=\;\frac{1}{b^{-1}(n)}\,\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\bigg(\bigg(\frac{T_{k}}{n},\frac{H_{k}}{a_{n}}\bigg)\in A\bigg)\,, \tag{3.2}$$

for $n\in\mathbb{N}$ and for any Borel set $A\subseteq[0,1)\times[0,\infty)$. Notice that $\mu_{n}$ is nothing but a suitable rescaling of the renewal measure associated to the ladder variables process. Also observe that the sum defining $\mu_{n}$ can be stopped at $k=n-1$, since by definition $T_{k}\geq k$ for every $k$; hence $\mu_{n}$ is indeed a finite measure.

Before proceeding, we would like to stress the importance of equation (3.1), which is in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on ${\mathcal{C}}_{n}$ has disappeared: we are left with a mixture, governed by the measure $\mu_{n}$, of the laws of $\{S_{\lfloor n(1-\alpha)\rfloor}\}_{\alpha\in[0,1)}$ without conditioning, and the asymptotic behavior of these laws can be controlled with Stone’s Local Limit Theorem (1.2) (if we exclude the values of $\alpha$ close to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures $\{\mu_{n}\}$, and in the next section we put together these preliminary results to conclude the proof of Theorem 1.

### 3.2. A weak convergence result

We are going to show that as $n\to\infty$ the sequence of measure $\{\mu_{n}\}$ converges weakly to the finite measure $\mu$ defined by

$$\mu(A)\;:=\;\int_{A}\text{\rm d}\alpha\,\text{\rm d}\beta\,\frac{\beta}{\sqrt{2\pi}\,\alpha^{3/2}}\,e^{-\beta^{2}/2\alpha}\,, \tag{3.3}$$

for any Borel set $A\subseteq[0,1)\times[0,\infty)$ (it is easy to check that $\mu$ is really a finite measure, see below). Since we are not dealing with probability measures, we must be most precise: we mean weak convergence with respect to the class $C_{b}$ of bounded and continuous functions on $\mathbb{R}^{2}$: $\mu_{n}\Rightarrow\mu$ iff $\int h\,\text{\rm d}\mu_{n}\to\int h\,\text{\rm d}\mu$ for every $h\in C_{b}$. If we introduce the distribution functions $F_{n},\,F$ of the measures $\mu_{n},\,\mu$:

$$F_{n}(a,b):=\mu_{n}\big([0,a]\times[0,b]\big)\qquad F(a,b):=\mu\big([0,a]\times[0,b]\big)\,,$$

then proving that $\mu_{n}\Rightarrow\mu$ as $n\to\infty$ is equivalent to showing that $F_{n}(a,b)\to F(a,b)$ for every $(a,b)\in[0,1]\times[0,\infty]$ (notice that $\infty$ is included, because the total mass of $\mu_{n}$ is not fixed).

**Proposition 5.** The sequence of measures $\{\mu_{n}\}$ converges weakly to the measure $\mu$.

*Proof.* We start checking the convergence of the total mass:

$$F_{n}(1,\infty)=\frac{1}{b^{-1}(n)}\,\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(T_{k}\leq n\big)=:\frac{1}{b^{-1}(n)}\,G(n)\,,$$

where $G(n)$ is the distribution function of the renewal measure associated to the ladder epochs process $\{T_{k}\}$. There is a sharp link between the asymptotic behavior as $n\to\infty$ of $G(n)$ and that of $\boldsymbol{\mathrm{P}}(T_{1}>n)$, given by [10, Lem. in §XIV.3]:

$$G(n)\sim\frac{2}{\pi}\,\frac{1}{\boldsymbol{\mathrm{P}}(T_{1}>n)}\qquad(n\to\infty)\,. \tag{3.4}$$

Since from relation (2.5) we have that

$$\boldsymbol{\mathrm{P}}\big(T_{1}>n\big)\sim\sqrt{\frac{2}{\pi}}\,\frac{1}{b^{-1}(n)}\qquad(n\to\infty)\,,$$

it follows that $F_{n}(1,\infty)\to\sqrt{2/\pi}$ as $n\to\infty$. On the other hand, the check that $F(1,\infty)=\sqrt{2/\pi}$ is immediate:

$$F(1,\infty)=\frac{1}{\sqrt{2\pi}}\int_{0}^{1}\text{\rm d}\alpha\,\frac{1}{\alpha^{3/2}}\int_{0}^{\infty}\text{\rm d}\beta\,\beta\,e^{-\beta^{2}/2\alpha}=\frac{1}{\sqrt{2\pi}}\int_{0}^{1}\text{\rm d}\alpha\,\frac{1}{\sqrt{\alpha}}=\sqrt{\frac{2}{\pi}}\,.$$

Since the total mass converges, we claim that it suffices to show that

$$\liminf_{n\to\infty}\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\;\geq\;\mu\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big) \tag{3.5}$$

for all $0<a_{1}<a_{2}<1$, $0<b_{1}<b_{2}<\infty$, and weak convergence will be proved. The (simple) proof of this claim can be found in Appendix A.

Directly from the definition of $\mu_{n}$ we have

$$\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)=\frac{1}{b^{-1}(n)}\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\bigg(\frac{T_{k}}{n}\in(a_{1},a_{2}],\,\frac{H_{k}}{a_{n}}\in(b_{1},b_{2}]\bigg)\,.$$

We simply restrict the sum to the set of $k$ such that $k/b^{-1}(n)\in(b_{1}+\varepsilon,b_{2}-\varepsilon]$, $\varepsilon$ being a small fixed positive number, getting

$$\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\;\geq\;\frac{1}{b^{-1}(n)}\sum_{s\in\frac{\mathbb{Z}}{b^{-1}(n)}\cap(b_{1}+\varepsilon,b_{2}-\varepsilon]}\xi_{n}(s)\,, \tag{3.6}$$

where

$$\xi_{n}(s):=\boldsymbol{\mathrm{P}}\bigg(\frac{T_{\lfloor sb^{-1}(n)\rfloor}}{n}\in(a_{1},a_{2}],\,\frac{H_{\lfloor sb^{-1}(n)\rfloor}}{a_{n}}\in(b_{1},b_{2}]\bigg)\,.$$

By the definition (2.3) of $c_{n}$, we have that $a_{n}=c(b^{-1}(n))$: then, using the weak convergence (2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not difficult to check that

$$\xi_{n}(s)\to\boldsymbol{\mathrm{P}}\bigg(Y\in\bigg(\frac{a_{1}}{s^{2}},\frac{a_{2}}{s^{2}}\bigg]\bigg)=:\xi(s)\qquad(n\to\infty)\,,$$

uniformly for $s\in(b_{1}+\varepsilon,b_{2}-\varepsilon]$.

Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function $\xi_{n}(s)$ over the bounded interval $(b_{1}+\varepsilon,b_{2}-\varepsilon]$. Since the sequence of functions $\{\xi_{n}(s)\}$ is clearly equibounded and converges uniformly to $\xi(s)$, it is immediate to check that the r.h.s. of (3.6) does converge to the integral of $\xi(s)$ over $(b_{1}+\varepsilon,b_{2}-\varepsilon]$. Therefore

$$\begin{aligned}&\liminf_{n\to\infty}\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\;\geq\;\int_{b_{1}+\varepsilon}^{b_{2}-\varepsilon}\text{\rm d}s\;\boldsymbol{\mathrm{P}}\bigg(Y\in\bigg(\frac{a_{1}}{s^{2}},\frac{a_{2}}{s^{2}}\bigg]\bigg)\\ &\qquad=\;\int_{b_{1}+\varepsilon}^{b_{2}-\varepsilon}\text{\rm d}s\int_{a_{1}/s^{2}}^{a_{2}/s^{2}}\text{\rm d}z\;\frac{e^{-1/2z}}{\sqrt{2\pi}\,z^{3/2}}\;=\;\int_{b_{1}+\varepsilon}^{b_{2}-\varepsilon}\text{\rm d}s\int_{a_{1}}^{a_{2}}\text{\rm d}t\;\frac{s\,e^{-s^{2}/2t}}{\sqrt{2\pi}\,t^{3/2}}\\ &\qquad=\;\mu\big((a_{1},a_{2}]\times(b_{1}+\varepsilon,b_{2}-\varepsilon]\big)\,,\end{aligned}$$

and letting $\varepsilon\to 0$ relation (3.5) follows.∎

## 4. Proof of Theorem 1: second part

### 4.1. General strategy

Now we are ready to put together the results obtained in the last section. We start by rephrasing relation (1.4), which is our final goal, in terms of $S_{n}/a_{n}$, a form that is more convenient for our purposes: we have to prove that

$$\forall K>0\quad\limsup_{n\to\infty}\,a_{n}\bigg[\;\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}\Big|\,\boldsymbol{\mathrm{P}}\big(S_{n}/a_{n}\in x+I_{h}\,\big|\,{\mathcal{C}}_{n}\big)\;-\;h\,\varphi^{+}(x)\,\Big|\;\bigg]=0\,, \tag{4.1}$$

where $I_{h}:=[0,h)$, and $x+I_{h}:=[x,x+h)$.

Altough the idea behind the proof is quite simple, our arguments depend on an approximation parameter $\varepsilon$ and there are a number of somewhat technical points. In order to keep the exposition as transparent as possible, it is convenient to introduce the following notation: given two real functions $f(n,x,h,\varepsilon)$ and $g(n,x,h,\varepsilon)$ of the variables $n\in\mathbb{N}$, $x\in\mathbb{R}^{+}$, $h\in\mathbb{R}^{+}$ and $\varepsilon\in(0,1)$, we say that $f\overset{\star}{\sim}g$ if and only if

$$\forall K>0\quad\limsup_{\varepsilon\to 0}\,\limsup_{n\to\infty}\,a_{n}\bigg[\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}\big|f(n,x,h,\varepsilon)-g(n,x,h,\varepsilon)\big|\bigg]=0\,.$$

With this terminology we can reformulate (4.1) as

$$\boldsymbol{\mathrm{P}}\big(S_{n}/a_{n}\in x+I_{h}\,\big|\,{\mathcal{C}}_{n}\big)\;\overset{\star}{\sim}\;h\>\varphi^{+}(x)\,. \tag{4.2}$$

To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1): with an easy integration we get

$$\boldsymbol{\mathrm{P}}\big(S_{n}/a_{n}\in x+I_{h}\,\big|\,{\mathcal{C}}_{n}\big)\;=\;\frac{b^{-1}(n)}{n\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})}\>\int_{D_{1}^{x+h}}\text{\rm d}\mu_{n}(\alpha,\beta)\;\widehat{G}^{x,h}_{n}(\alpha,\beta)\,, \tag{4.3}$$

where we have introduced the notation $D_{a}^{b}:=[0,a)\times[0,b)$, and

$$\widehat{G}^{x,h}_{n}(\alpha,\beta)\;:=\;\boldsymbol{\mathrm{P}}\bigg(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{n}}\in\big\{(x-\beta)+I_{h}\big\}\cap[0,\infty)\bigg)\,. \tag{4.4}$$

In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

- from (2.6) we have

  $$\frac{b^{-1}(n)}{n\boldsymbol{\mathrm{P}}({\mathcal{C}}_{n})}\to\sqrt{2\pi}\,;$$

- from Proposition 5 we have that $\mu_{n}\Rightarrow\mu$;

- from Stone’s LLT (1.2) it follows that, for large $n$, $\widehat{G}^{x,h}_{n}(\alpha,\beta)$ is close to

  $${\mathcal{G}}^{x,h}(\alpha,\beta)\;:=\;h\,\frac{1}{\sqrt{1-\alpha}}\;\varphi\bigg(\frac{x-\beta}{\sqrt{1-\alpha}}\bigg)\,, \tag{4.5}$$

  where we have used that $a_{n(1-\alpha)}\sim\sqrt{1-\alpha}\;a_{n}$ as $n\to\infty$, by (2.1).

In fact, the rest of this section is devoted to showing that

$$\boldsymbol{\mathrm{P}}\big(S_{n}/a_{n}\in x+I_{h}\,\big|\,{\mathcal{C}}_{n}\big)\;\overset{\star}{\sim}\;\sqrt{2\pi}\int_{D_{1}^{x}}\text{\rm d}\mu(\alpha,\beta)\;{\mathcal{G}}^{x,h}(\alpha,\beta)\,. \tag{4.6}$$

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether

$$\varphi^{+}(x)\;=\;\sqrt{2\pi}\int_{D_{1}^{x}}\text{\rm d}\mu(\alpha,\beta)\;\frac{1}{\sqrt{1-\alpha}}\;\varphi\bigg(\frac{x-\beta}{\sqrt{1-\alpha}}\bigg)\,. \tag{4.7}$$

Indeed this relation holds true: in fact (4.6) implies the weak convergence of $S_{n}/a_{n}$ under $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$ towards a limiting law with the r.h.s. of (4.7) as density, and we already know from (1.3) that $S_{n}/a_{n}$ under $\boldsymbol{\mathrm{P}}(\,\cdot\,|\,{\mathcal{C}}_{n})$ converges weakly to $\varphi^{+}(x)\,\text{\rm d}x$. Anyway, a more direct verification of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently

$$\int_{D_{1}^{x+h}}\text{\rm d}\mu_{n}(\alpha,\beta)\;\widehat{G}^{x,h}_{n}(\alpha,\beta)\;\overset{\star}{\sim}\;\int_{D_{1}^{x}}\text{\rm d}\mu(\alpha,\beta)\;{\mathcal{G}}^{x,h}(\alpha,\beta)\,.$$

Since $\overset{\star}{\sim}$ is an equivalence relation, this will be done through a sequence of intermediate equivalences:

$$\int_{D_{1}^{x+h}}\text{\rm d}\mu_{n}\;\widehat{G}^{x,h}_{n}\;\overset{\star}{\sim}\;\ldots\;\overset{\star}{\sim}\;\ldots\;\overset{\star}{\sim}\;\ldots\;\overset{\star}{\sim}\;\int_{D_{1}^{x}}\text{\rm d}\mu\;{\mathcal{G}}^{x,h}\,,$$

and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we first restrict the domain from $D_{1}^{x+h}$ to $D_{1-\varepsilon}^{x}$ (steps 1–2), then we will be able to apply Stone’s LLT and Proposition 5 to pass from $(\widehat{G}_{n}^{x,h},\mu_{n})$ to $({\mathcal{G}}^{x,h},\mu)$ (step 3), and finally we come back to the domain $D_{1}^{x}$ (step 4).

Before proceeding, we define a slight variant $G_{n}^{x,h}$ of $\widehat{G}_{n}^{x,h}$:

$$G^{x,h}_{n}(\alpha,\beta)\;:=\;\boldsymbol{\mathrm{P}}\bigg(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{n}}\in(x-\beta)+I_{h}\bigg) \tag{4.8}$$

(notice that we have simply removed the set $[0,\infty)$, see (4.4)) and we establish a preliminary lemma.

**Lemma 6.** For every $K>0$ there exists a positive constant $\mathtt{C}=\mathtt{C}(K)$ such that

$$G^{x,h}_{n}(\alpha,\beta)\leq\frac{\mathtt{C}}{a_{\lfloor(1-\alpha)n\rfloor}}\qquad\forall n\in\mathbb{N},\ \forall x,\beta\in\mathbb{R},\ \forall\alpha\in[0,1),\ \forall h\leq K/a_{n}\,,$$

and the same relation holds also for $\widehat{G}_{n}^{x,h}(\alpha,\beta)$.

*Proof.* Since by definition $\widehat{G}_{n}^{x,h}(\alpha,\beta)\leq G_{n}^{x,h}(\alpha,\beta)$, it suffices to prove the relation for $G_{n}^{x,h}$. However, this is a simple consequence of Stone’s LLT (1.2), that we can rewrite in terms of $S_{n}/a_{n}$ as

$$\forall K>0\quad\limsup_{l\to\infty}\,a_{l}\bigg[\;\sup_{y\in\mathbb{R},\,h^{\prime}\leq K/a_{l}}\Big|\,\boldsymbol{\mathrm{P}}\big(S_{l}/a_{l}\in y+I_{h^{\prime}}\,\big)\;-\;h^{\prime}\,\varphi(y)\,\Big|\;\bigg]=0\,. \tag{4.9}$$

In fact from this relation, using the triangle inequality and the fact that $\sup_{x\in\mathbb{R}}|\varphi(x)|<\infty$, it follows easily that for every $K>0$

$$a_{l}\,\boldsymbol{\mathrm{P}}\big(S_{l}/a_{l}\in y+I_{h^{\prime}}\,\big)\leq\mathtt{C}\qquad\forall l\in\mathbb{N},\ \forall y\in\mathbb{R},\ \forall h^{\prime}\leq K/a_{l}\,, \tag{4.10}$$

for some positive constant $\mathtt{C}=\mathtt{C}(K)$. Now it suffices to observe that $G_{n}^{x,h}$ can be written as

$$G^{x,h}_{n}(\alpha,\beta)\;=\;\boldsymbol{\mathrm{P}}\bigg(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{\lfloor n(1-\alpha)\rfloor}}\in\frac{a_{n}}{a_{\lfloor n(1-\alpha)\rfloor}}(x-\beta)+I_{\frac{h\,a_{n}}{a_{\lfloor n(1-\alpha)\rfloor}}}\bigg)\,, \tag{4.11}$$

so that we can apply (4.10) with $l=\lfloor n(1-\alpha)\rfloor$ and analogous substitutions.∎

### 4.2. First step

In the first intermediate equivalence we pass from the domain $D_{1}^{x+h}$ to $D_{1-\varepsilon}^{x+h}$, that is we are going to show that

$$\int_{D_{1}^{x+h}}\text{\rm d}\mu_{n}\;\widehat{G}^{x,h}_{n}\;\overset{\star}{\sim}\;\int_{D_{1-\varepsilon}^{x+h}}\text{\rm d}\mu_{n}\;\widehat{G}^{x,h}_{n}\,.$$

This means by definition that for every $K>0$

$$\limsup_{\varepsilon\to 0}\limsup_{n\to\infty}\,R_{n}^{\varepsilon}=0\,, \tag{4.12}$$

where $R_{n}^{\varepsilon}:=\sup_{\{x\in\mathbb{R}^{+},\;h\leq K/a_{n}\}}r_{n}^{\varepsilon}(x,h)$ and

$$r_{n}^{\varepsilon}(x,h):=a_{n}\int_{[1-\varepsilon,1)\times[0,x+h)}\text{\rm d}\mu_{n}(\alpha,\beta)\;\widehat{G}^{x,h}_{n}(\alpha,\beta)\,.$$

Applying Lemma 6 and enlarging the domain of integration, we get

$$\begin{split}R_{n}^{\varepsilon}&\leq\mathtt{C}\,a_{n}\int_{[1-\varepsilon,1)\times[0,\infty)}\text{\rm d}\mu_{n}(\alpha,\beta)\;\frac{1}{a_{\lfloor(1-\alpha)n\rfloor}}\\
&=\mathtt{C}\,a_{n}\sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1}\Bigg[\frac{1}{b^{-1}(n)}\,\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(T_{k}=m\big)\Bigg]\frac{1}{a_{n-m}}\\
&=\mathtt{C}\,\frac{a_{n}}{b^{-1}(n)}\sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1}\frac{u(m)}{a_{n-m}}\,,\end{split} \tag{4.13}$$

where in the second line we have applied the definition (3.2) of $\mu_{n}$, and in the third line we have introduced $u(m):=\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}(T_{k}=m)$, which is the mass function of the renewal measure associated to the ladder epochs process $\{T_{k}\}$. In the proof of Proposition 5 we have encountered the asymptotic behavior of the distribution function $G(n):=\sum_{m=1}^{n}u(m)$, see (3.4). The corresponding local asymptotic behavior for $u(m)$ follows since the sequence $u(m)$ is decreasing in $m$ (this is a simple consequence of the Duality Lemma (2.7), see also [9, Th.4]): hence

$$u(m)\sim\frac{1}{\pi}\,\frac{1}{m\boldsymbol{\mathrm{P}}(T_{1}>m)}\sim\frac{1}{\sqrt{2\pi}}\,\frac{b^{-1}(m)}{m}\qquad(m\to\infty)\,,$$

having used (2.5). It follows that $u(m)\leq C_{1}\,b^{-1}(m)/m$ for every $m$, for some positive constant $C_{1}$. Recalling that $b^{-1}(\cdot)$ is increasing, from (4.13) we get

$$\begin{aligned}R_{n}^{\varepsilon}&\;\leq\;\mathtt{C}\,C_{1}\frac{a_{n}}{b^{-1}(n)}\sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1}\frac{b^{-1}(m)}{m\,a_{n-m}}\\ &\;\leq\;\mathtt{C}C_{1}\,\frac{a_{n}}{\lfloor(1-\varepsilon)n\rfloor}\sum_{k=1}^{\lfloor\varepsilon n\rfloor}\frac{1}{a_{k}}\;\leq\;\mathtt{C}C_{1}C_{2}\,\frac{\varepsilon}{1-\varepsilon}\,\frac{a_{n}}{a_{\lfloor\varepsilon n\rfloor}}\,,\end{aligned}$$

for some positive constant $C_{2}$: in the last inequality we have used (2.2), since $a_{n}\in R_{1/2}$. Now from (2.1) we have that $a_{n}/a_{\lfloor\varepsilon n\rfloor}\to 1/\sqrt{\varepsilon}$ as $n\to\infty$, hence

$$\limsup_{n\to\infty}\,R_{n}^{\varepsilon}\leq C\,\frac{\sqrt{\varepsilon}}{1-\varepsilon}\,,$$

with $C:=\mathtt{C}C_{1}C_{2}$, and (4.12) follows.

### 4.3. Second step

Now we show that we can restrict the domain from $D_{1-\varepsilon}^{x+h}$ to $D_{1-\varepsilon}^{x}$:

$$\int_{D_{1-\varepsilon}^{x+h}}\text{\rm d}\mu_{n}\;\widehat{G}^{x,h}_{n}\;\overset{\star}{\sim}\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\;\widehat{G}^{x,h}_{n}\;=\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\;G^{x,h}_{n}\,,$$

where the equality simply follows from the fact that by definition (see (4.4) and (4.8))

$$\widehat{G}^{x,h}_{n}(\alpha,\beta)=G^{x,h}_{n}(\alpha,\beta)\qquad\text{for }\beta\leq x\,.$$

We have to show that for every $K>0$

$$\limsup_{\varepsilon\to 0}\,\limsup_{n\to\infty}\,Q_{n}^{\varepsilon}=0\,, \tag{4.14}$$

where $Q_{n}^{\varepsilon}:=\sup_{\{x\in\mathbb{R}^{+},\;h\leq K/a_{n}\}}q_{n}^{\varepsilon}(x,h)$ and

$$q_{n}^{\varepsilon}(x,h):=a_{n}\int_{[0,1-\varepsilon)\times[x,x+h)}\text{\rm d}\mu_{n}(\alpha,\beta)\;\widehat{G}^{x,h}_{n}(\alpha,\beta)\,.$$

From Lemma 6 and from the fact that $a_{n}$ is increasing we easily get

$$q_{n}^{\varepsilon}(x,h)\leq\mathtt{C}\;\frac{a_{n}}{a_{\lfloor\varepsilon n\rfloor}}\;\mu_{n}\big([0,1-\varepsilon)\times[x,x+h)\big)\,.$$

As $a_{n}\in R_{1/2}$, we have $a_{n}/a_{\lfloor\varepsilon n\rfloor}\to 1/\sqrt{\varepsilon}$ as $n\to\infty$ by (2.1), hence for fixed $\varepsilon>0$ we can find a positive constant $C_{1}=C_{1}(\varepsilon)$ such that for all $n\in\mathbb{N}$

$$q_{n}^{\varepsilon}(x,h)\leq\mathtt{C}\,C_{1}\;\mu_{n}\big([0,1-\varepsilon)\times[x,x+h)\big)\,.$$

However the term in the r.h.s. can be easily estimated: using the definition (3.2) of $\mu_{n}$, for $h\leq K/a_{n}$ we get

$$\begin{aligned}&\mu_{n}\big([0,1-\varepsilon)\times[x,x+h)\big)\;=\;\frac{1}{b^{-1}(n)}\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(T_{k}<(1-\varepsilon)n,\,H_{k}\in[a_{n}x,a_{n}x+a_{n}h)\big)\\ &\qquad\;\leq\;\frac{1}{b^{-1}(n)}\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}\big(H_{k}\in[a_{n}x,a_{n}x+K)\big)\;\leq\;\frac{1}{b^{-1}(n)}\;\sup_{z\in\mathbb{R}^{+}}U\big([z,z+K)\big)\,,\end{aligned}$$

where $U(\text{\rm d}x):=\sum_{k=0}^{\infty}\boldsymbol{\mathrm{P}}(H_{k}\in\text{\rm d}x)$ is the renewal measure associated to the ladder heights process $\{H_{k}\}$, that we have already encountered in the proof of Theorem 4. Notice that

$$\forall K>0\qquad\sup_{z\in\mathbb{R}^{+}}U\big([z,z+K)\big)=:C_{2}<\infty\,,$$

which holds whenever $\{H_{k}\}$ is a transient random walk, cf. [10, Th.1 in §VI.10]. Thus for every fixed $\varepsilon>0$

$$Q_{n}^{\varepsilon}=\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}q_{n}^{\varepsilon}(x,h)\;\leq\;\mathtt{C}C_{1}C_{2}\,\frac{1}{b^{-1}(n)}\;\to\;0\qquad(n\to\infty)\,,$$

and (4.14) follows.

### 4.4. Third step

This is the central step: we prove that

$$\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\;G^{x,h}_{n}\;\overset{\star}{\sim}\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\;{\mathcal{G}}^{x,h}\,,$$

that is for every $K>0$

$$\limsup_{\varepsilon\to 0}\,\limsup_{n\to\infty}\,\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}a_{n}\,\Bigg|\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,G^{x,h}_{n}\;-\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\,{\mathcal{G}}^{x,h}\Bigg|=0\,. \tag{4.15}$$

By the triangle inequality

$$\begin{split}&a_{n}\,\Bigg|\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,G^{x,h}_{n}\;-\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\,{\mathcal{G}}^{x,h}\Bigg|\\
&\qquad\leq\;a_{n}\,\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,\big|G^{x,h}_{n}-{\mathcal{G}}^{x,h}\big|\;+\;a_{n}\,\Bigg|\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,{\mathcal{G}}^{x,h}\;-\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\,{\mathcal{G}}^{x,h}\Bigg|\,,\end{split} \tag{4.16}$$

and we study separately the two terms in the r.h.s. above.

#### First term

With a rough estimate we have

$$\begin{split}&a_{n}\,\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,\big|G^{x,h}_{n}-{\mathcal{G}}^{x,h}\big|\\
&\qquad\leq\;\bigg[\sup_{n\in\mathbb{N}}\mu_{n}\big(D_{1}^{\infty}\big)\bigg]\,\Bigg(\sup_{(\alpha,\beta)\in D_{1-\varepsilon}^{\infty}}a_{n}\,\Big|G^{x,h}_{n}(\alpha,\beta)-{\mathcal{G}}^{x,h}(\alpha,\beta)\Big|\Bigg)\,,\end{split} \tag{4.17}$$

and notice the prefactor in the r.h.s. is bounded since $\mu_{n}(D_{1}^{\infty})\to\mu(D_{1}^{\infty})$. For the remaining term, we use the triangle inequality and the definition (4.5) of ${\mathcal{G}}^{x,h}$, getting

$$\begin{split}&a_{n}\,\Big|G^{x,h}_{n}(\alpha,\beta)-{\mathcal{G}}^{x,h}(\alpha,\beta)\Big|\\
&\qquad\quad\;\leq\;\bigg(\frac{a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)\,a_{\lfloor(1-\alpha)n\rfloor}\,\bigg|G^{x,h}_{n}(\alpha,\beta)-\frac{h\,a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}\,\varphi\bigg(\frac{a_{n}\,(x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)\bigg|\\
&\qquad\qquad\ \ +\;(h\,a_{n})\,\bigg|\frac{a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}\,\varphi\bigg(\frac{a_{n}\,(x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)-\frac{1}{\sqrt{1-\alpha}}\,\varphi\bigg(\frac{x-\beta}{\sqrt{1-\alpha}}\bigg)\bigg|\,.\end{split} \tag{4.18}$$

Let us look at the first term in the r.h.s. above: by the by the uniform convergence property of regularly varying sequences (2.1) we have

$$\sup_{\alpha\in(0,1-\varepsilon)}\bigg|\frac{a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}-\frac{1}{\sqrt{1-\alpha}}\,\bigg|\to 0\qquad(n\to\infty)\,, \tag{4.19}$$

hence the prefactor is uniformly bounded. For the remaining part, from the expression (4.11) for $G^{x,h}_{n}$ it is clear that one can apply Stone’s LLT, see (4.9), yielding

$$\sup_{(\alpha,\beta)\in D_{1-\varepsilon}^{\infty},\,x\in\mathbb{R}^{+},\,h\leq K/a_{n}}\;a_{\lfloor(1-\alpha)n\rfloor}\,\bigg|G^{x,h}_{n}(\alpha,\beta)-\frac{h\,a_{n}}{a_{\lfloor(1-\alpha)n\rfloor}}\,\varphi\bigg(\frac{a_{n}\,(x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)\bigg|\;\to\;0$$

as $n\to\infty$.

For the second term in the r.h.s. of (4.18), notice that the prefactor $(h\,a_{n})$ gives no problem since $h\leq K/a_{n}$ in our limit. On the other hand, it is easily seen that the absolute value is vanishing as $n\to\infty$, uniformly for $(\alpha,\beta)\in D_{1-\varepsilon}^{\infty}$ and for $x\in\mathbb{R}^{+}$: this is thanks to relation (4.19) and to the fact that the function $\varphi(x)$ is uniformly continuous. Coming back to equation (4.17), we have shown that

$$\limsup_{n\to\infty}\,\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}a_{n}\,\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,\big|G^{x,h}_{n}-{\mathcal{G}}^{x,h}\big|\;=\;0\,. \tag{4.20}$$

#### Second term

Using the definition (4.5) of ${\mathcal{G}}^{x,h}$, the second term in the r.h.s. of equation (4.16) can be written as

$$\begin{split}&a_{n}\,\Bigg|\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,{\mathcal{G}}^{x,h}\;-\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\,{\mathcal{G}}^{x,h}\Bigg|\\
&\qquad=\;(h\,a_{n})\,\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi(\alpha,x-\beta)\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi(\alpha,x-\beta)\;\Bigg|\end{split} \tag{4.21}$$

where we have introduced the shorthand

$$\Psi(s,t):=\frac{1}{\sqrt{1-s}}\,\varphi\bigg(\frac{t}{\sqrt{1-s}}\bigg)\,\boldsymbol{1}_{(t\geq 0)}\,.$$

As usual, for us $(h\,a_{n})\leq K$ and we can thus concentrate on the absolute value in the r.h.s. of (4.21). Observe that, for fixed $x\geq 0$, the function $(\alpha,\beta)\mapsto\Psi(\alpha,x-\beta)$ on the domain $D_{1-\varepsilon}^{\infty}$ is bounded, and continuous except on the line $\beta=x$: since $\mu_{n}\Rightarrow\mu$, it follows that for fixed $x$ the r.h.s. of (4.21) is vanishing as $n\to\infty$. However, we would like the convergence to be uniform in $x\in\mathbb{R}^{+}$: this stronger result holds true too, as one can verify by approximating $\Psi$ with a sequence of uniformly continuous functions (the details are carried out in Appendix C). The net result is

$$\limsup_{n\to\infty}\,\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}\,a_{n}\,\Bigg|\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu_{n}\,{\mathcal{G}}^{x,h}\;-\;\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\,{\mathcal{G}}^{x,h}\Bigg|\;=\;0\,. \tag{4.22}$$

Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds (even without taking the limit in $\varepsilon$), and the step is completed.

### 4.5. Fourth step

We finally show that

$$\int_{D_{1-\varepsilon}^{x}}\text{\rm d}\mu\;{\mathcal{G}}^{x,h}\;\overset{\star}{\sim}\;\int_{D_{1}^{x}}\text{\rm d}\mu\;{\mathcal{G}}^{x,h}\,,$$

that is, for every $K>0$

$$\limsup_{\varepsilon\to 0}\,\limsup_{n\to\infty}\,\sup_{x\in\mathbb{R}^{+},\,h\leq K/a_{n}}a_{n}\int_{[1-\varepsilon,1)\times[0,x)}\text{\rm d}\mu(\alpha,\beta)\,{\mathcal{G}}^{x,h}(\alpha,\beta)=0\,. \tag{4.23}$$

This is very easy: observe that

$${\mathcal{G}}^{x,h}(\alpha,\beta)\leq\frac{h}{\sqrt{2\pi}\,\sqrt{1-\alpha}}\,,$$

as one can check from the explicit expressions for ${\mathcal{G}}^{x,h}$ (4.5) and $\varphi(x)$ (1.1). Hence

$$a_{n}\int_{[1-\varepsilon,1)\times[0,x)}\text{\rm d}\mu(\alpha,\beta)\,{\mathcal{G}}^{x,h}(\alpha,\beta)\;\leq\;\frac{(ha_{n})}{\sqrt{2\pi}}\int_{[1-\varepsilon,1)\times[0,\infty)}\text{\rm d}\mu(\alpha,\beta)\frac{1}{\sqrt{1-\alpha}}\,,$$

and (4.23) follows, because the function

$$\big\{(\alpha,\beta)\mapsto(1-\alpha)^{-1/2}\big\}\in{\mathbb{L}}^{1}\big(D_{1}^{\infty},\,\text{\rm d}\mu\big)\,,$$

as on can easily verify. This completes the proof of Theorem 1.

## Appendix A An elementary fact

We prove the claim stated in the proof of Proposition 5, in a slightly more general context. Namely, let $\mu_{n},\,\mu$ be finite measures on the domain $D:=[0,1)\times[0,\infty)$, with $\mu(\partial D)=0$. Assume that $\mu_{n}(D)\to\mu(D)$ as $n\to\infty$, and that

$$\liminf_{n\to\infty}\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\;\geq\;\mu\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\,, \tag{A.1}$$

for all $0<a_{1}<a_{2}<1$, $0<b_{1}<b_{2}<\infty$. What we are going to show is that

$$\exists\ \lim_{n\to\infty}\mu_{n}\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\;=\;\mu\big((a_{1},a_{2}]\times(b_{1},b_{2}]\big)\,, \tag{A.2}$$

for all $0<a_{1}<a_{2}<1$, $0<b_{1}<b_{2}<\infty$, and this implies that $\mu_{n}\Rightarrow\mu$.

Suppose that (A.2) does not hold: then for some rectangle $Q:=(x_{1},x_{2}]\times(y_{1},y_{2}]$ contained in the interior of $D$ and for some $\varepsilon>0$ one has

$$\limsup_{n\to\infty}\mu_{n}(Q)\;\geq\;\mu(Q)+\varepsilon\,. \tag{A.3}$$

We introduce for $\eta\in(0,1/2)$ the rectangle $W:=(\eta,1-\eta]\times(\eta,1/\eta]$: by choosing $\eta$ sufficiently small we can assume that $W\supseteq Q$ and that

$$\mu(W)\geq\mu(D)-\varepsilon/2 \tag{A.4}$$

(we recall that by hypothesis $\mu(\partial D)=0$). The rectangle $W$ can be easily written as a disjoint union

$$W=Q\cup\union_{i=1}^{4}Q_{i}\,,$$

where the rectangles $Q_{i}$ (whose exact definition however is immaterial) are defined by

$$\begin{aligned}&Q_{1}:=(\eta,1-\eta]\times(\eta,y_{1}]\qquad&Q_{2}:=(\eta,x_{1}]\times(y_{1},y_{2}]\\ &Q_{3}:=(x_{2},1-\eta]\times(y_{1},y_{2}]\qquad&Q_{4}:=(\eta,1-\eta]\times(y_{2},1/\eta]\,.\end{aligned}$$

Now, on the one hand we have

$$\limsup_{n\to\infty}\mu_{n}(W)\;\leq\;\limsup_{n\to\infty}\mu_{n}(D)\;=\;\mu(D)\,,$$

but on the other hand

$$\begin{aligned}&\limsup_{n\to\infty}\mu_{n}(W)\;=\;\limsup_{n\to\infty}\mu_{n}\bigg(Q\cup\union_{i=1}^{4}Q_{i}\bigg)\;\geq\;\limsup_{n\to\infty}\mu_{n}(Q)+\liminf_{n\to\infty}\mu_{n}\bigg(\union_{i=1}^{4}Q_{i}\bigg)\\ &\qquad\overset{\eqref{eq:absurd}}{\geq}\mu(Q)+\varepsilon+\sum_{i=1}^{4}\liminf_{n\to\infty}\mu_{n}(Q_{i})\;\overset{\eqref{eq:claim1}}{\geq}\mu(Q)+\varepsilon+\sum_{i=1}^{4}\mu(Q_{i})\;=\;\varepsilon+\mu(W)\\ &\qquad\overset{\eqref{eq:app_step1}}{\geq}\mu(D)+\varepsilon/2\,,\end{aligned}$$

which evidently is absurd, hence (A.2) holds true.

## Appendix B An integral

We are going to give a more direct proof of relation (4.7): substituting the explicit expressions for $\varphi(x)$, $\varphi^{+}(x)$, $\mu$ given in equations (1.1), (1.3), (3.3) and performing an elementary change of variable, we can rewrite it as

$$x\,e^{-x^{2}/2}\;=\;\frac{x^{2}}{\sqrt{2\pi}}\int_{0}^{1}\text{\rm d}w\int_{0}^{1}\text{\rm d}z\;\frac{w}{z^{3/2}(1-z)^{1/2}}\,e^{-\frac{x^{2}}{2}\big[\frac{w^{2}}{z}+\frac{(1-w)^{2}}{(1-z)}\big]}\,. \tag{B.1}$$

Altough it is possible to perform explicitly the integration in the r.h.s. above, it is easier to proceed in a different way. Let $\{B_{t}\}$ be a standard Brownian motion and let $T_{a}:=\inf\{t:B_{t}=a\}$ be its first passage time: then the law of $T_{a}$ is given by

$${\mathbb{P}}\big(T_{a}\in\text{\rm d}t\big)=g(a,t)\,\text{\rm d}t\,,\qquad g(a,t):=\frac{a}{\sqrt{2\pi}\,t^{3/2}}e^{-a^{2}/2t}\,.$$

By the strong Markov property, for $x>0$ and $w\in(0,1)$ we have the equality in law $T_{x}\sim T_{wx}+T_{(1-w)x}$ , where we mean that $T_{wx}$ and $T_{(1-w)x}$ are independent. Therefore

$$g(x,1)=\int_{0}^{1}\text{\rm d}z\,g\big(wx,z\big)\,g\big((1-w)x,1-z\big)\,,$$

and integrating over $w\in(0,1)$ we get

$$g(x,1)=\int_{0}^{1}\text{\rm d}w\int_{0}^{1}\text{\rm d}z\,g\big(wx,z\big)\,g\big((1-w)x,1-z\big)\,. \tag{B.2}$$

Now observe that relation (B.1) can be written as

$$\begin{aligned}g(x,1)&=\int_{0}^{1}\text{\rm d}w\int_{0}^{1}\text{\rm d}z\,\frac{1-z}{1-w}\,g\big(wx,z\big)\,g\big((1-w)x,1-z\big)\\ &=\int_{0}^{1}\text{\rm d}w\int_{0}^{1}\text{\rm d}z\,\frac{z}{w}\,g\big(wx,z\big)\,g\big((1-w)x,1-z\big)\,,\end{aligned}$$

and comparing with (B.2) we are left with showing that

$$\int_{0}^{1}\text{\rm d}w\int_{0}^{1}\text{\rm d}z\,\bigg(1-\frac{z}{w}\bigg)\,g\big(wx,z\big)\,g\big((1-w)x,1-z\big)\;=\;0\\
$$

However, the l.h.s. above can be decomposed in

$$\int_{0}^{1}\text{\rm d}w\int_{w}^{1}\text{\rm d}z\;\big(\ldots\big)\;+\;\int_{0}^{1}\text{\rm d}w\int_{0}^{w}\text{\rm d}z\;\big(\ldots\big)\;=:\;I_{1}\;+\;I_{2}\,,$$

and with a change of variable one easily verifies that $I_{1}=-I_{2}$.

## Appendix C A uniformity result

We are going to show that

$$\limsup_{n\to\infty}\,\sup_{x\in\mathbb{R}^{+}}\,\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi(\alpha,x-\beta)\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi(\alpha,x-\beta)\;\Bigg|\;=\;0\,, \tag{C.1}$$

where we recall that $D_{a}^{b}:=[0,a)\times[0,b)$ and the function $\Psi$ is defined by

$$\Psi(s,t):=\frac{1}{\sqrt{1-s}}\,\varphi\bigg(\frac{t}{\sqrt{1-s}}\bigg)\,\boldsymbol{1}_{(t\geq 0)}\,.$$

Let us consider the fixed domain $T:=[0,1-\varepsilon]\times\mathbb{R}$. Here the function $\Psi$ is bounded, $\|\Psi\|_{\infty,T}=1/\sqrt{2\pi\varepsilon}$, and continuous except on the line $t=0$. We can easily build a family of approximations $\{\Psi_{\delta}\}$ of $\Psi$ that are bounded and uniformly continuous on the whole $T$, setting for $\delta>0$

$$\Psi_{\delta}(s,t):=\begin{cases}\Psi(s,t)&t\geq 0\\
\Psi(s,0)\cdot(1+t/\delta)&t\in[-\delta,0]\\
0&t\leq-\delta\end{cases}\,.$$

Notice that $\|\Psi_{\delta}\|_{\infty,T}=\|\Psi\|_{\infty,T}$, and that for $(s,t)\in T$

$$\big|\Psi(s,t)-\Psi_{\delta}(s,t)\big|\leq\|\Psi\|_{\infty,T}\,\boldsymbol{1}_{[-\delta,0]}(t)\,. \tag{C.2}$$

Let us introduce for short the notation $\Psi^{x}(\alpha,\beta):=\Psi(\alpha,x-\beta)$, and analogously for $\Psi_{\delta}$. From the triangle inequality we get

$$\begin{split}\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi^{x}&\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi^{x}\;\Bigg|\;\leq\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\big|\Psi^{x}-\Psi^{x}_{\delta}\big|\\
&\;+\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\big|\Psi^{x}-\Psi^{x}_{\delta}\big|\;+\;\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi^{x}_{\delta}\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi^{x}_{\delta}\;\Bigg|\,.\end{split} \tag{C.3}$$

Using relation (C.2), the first two terms in the r.h.s. above can be estimated by

$$\|\Psi\|_{\infty,T}\,\Big(\mu_{n}\big([0,1-\varepsilon]\times[x,x+\delta]\big)+\mu\big([0,1-\varepsilon]\times[x,x+\delta]\big)\Big)\,.$$

Since $\mu$ is an absolutely continuous and finite measure, its distribution function is uniformly continuous: therefore for every $\eta>0$ we can take $\delta_{0}$ sufficiently small so that

$$\sup_{x\in\mathbb{R}^{+}}\,\mu\big([0,1-\varepsilon]\times[x,x+\delta_{0}]\big)\leq\frac{\eta}{4\|\Psi\|_{\infty,T}}\,.$$

On the other hand, we know that for every $x\geq 0$

$$\mu_{n}\big([0,1-\varepsilon]\times[x,x+\delta_{0}]\big)\to\mu\big([0,1-\varepsilon]\times[x,x+\delta_{0}]\big)\qquad(n\to\infty)\,,$$

and this convergence is uniform for $x\in\mathbb{R}^{+}$, as it can be easily checked. Hence by the triangle inequality we can choose $n_{0}$ so large that

$$\sup_{n\geq n_{0}}\,\sup_{x\in\mathbb{R}^{+}}\,\mu_{n}\big([0,1-\varepsilon]\times[x,x+\delta_{0}]\big)\leq\frac{\eta}{2\|\Psi\|_{\infty,T}}\,.$$

Finally, observe that for fixed $\delta_{0}$ the family of functions $\{\Psi^{x}_{\delta_{0}}\}_{x\in\mathbb{R}^{+}}$ is equibounded and equicontinuous: since $\mu_{n}\Rightarrow\mu$, from a classical result [10, Cor. in §VIII.1] we have that the third term in the r.h.s. of (C.3) with $\delta=\delta_{0}$ is vanishing as $n\to\infty$ uniformly for $x\in\mathbb{R}^{+}$. Therefore we can assume that $n_{0}$ has been chosen so large that

$$\sup_{n\geq n_{0}}\,\sup_{x\in\mathbb{R}^{+}}\,\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi^{x}_{\delta_{0}}\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi^{x}_{\delta_{0}}\;\Bigg|\;\leq\;\frac{\eta}{4}\,.$$

Applying the preceding bounds to equation (C.3) with $\delta=\delta_{0}$, we have shown that for every $\eta>0$ we can find $n_{0}$ such that for every $n\geq n_{0}$

$$\sup_{x\in\mathbb{R}^{+}}\,\Bigg|\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu_{n}\,\Psi^{x}\;-\;\int_{D_{1-\varepsilon}^{\infty}}\text{\rm d}\mu\,\Psi^{x}\;\Bigg|\;\leq\;\eta\,,$$

and equation (C.1) is proved.

## Acknowledgments

I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After the submission of this paper I received reference [4] from Ron A. Doney and I would like to thank him for that. I also want to express all my gratitude to the referee for a number of important remarks that led to the improvement of several results.

## References

- [1]  L. Alili and R. A. Doney (1999), *Wiener-Hopf factorization revisited and some applications*, Stoc. Stoc. Rep. 66, 87–102.
- [2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), *Regular variation*, Cambridge University Press.
- [3]  E. Bolthausen (1976), *On a functional central limit theorem for random walks conditioned to stay positive*, Ann. Prob. 4, No. 3, 480–485.
- [4] A. Bryn–Jones and R. A. Doney (2004), *A functional central limit theorem for random walks conditional to stay non-negative*, M.C.S.S. report.
- [5]  R. A. Doney (1980), *Moments of ladder heights in random walks*, J. Appl. Prob. 17, 248–252.
- [6] R. A. Doney (1985), *Conditional Limit Theorems for Asymptotically Stable Random Walks*, Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.
- [7]  R. A. Doney and P. E. Greenwood (1993), *On the joint distribution of ladder variables of random walks*, Prob. Theory Rel. Fields 94, 457–472.
- [8]  R. A. Doney (1995), *Spitzer’s condition and ladder variables in random walks*, Prob. Theory Rel. Fields 101, 577–580.
- [9] R. A. Doney (1997), *One–sided local large deviation and renewal theorems in the case of infinite mean*, Prob. Theory Rel. Fields 107, 451–465.
- [10]  W. Feller (1971), *An Introduction to Probability Theory and Its Applications*, vol. 2, 2nd ed., John Wiley and Sons, New York.
- [11] B. V. Gnedenko and A. N. Kolmogorov (1954), *Limit distributions for sums of independent random variables* (Transl. by K. L. Chung), Addison-Wesley.
- [12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), *Harmonic renewal measures and bivariate domains of attraction in fluctuation theory*, J. Aust. Math. Soc., Ser. A 32, 412–422.
- [13]  D. L. Iglehart (1974), *Functional central limit theorems for random walks conditioned to stay positive*, Ann. Prob. 2, 608–619.
- [14] R. W. Keener (1992), *Limit theorems for random walks conditioned to stay positive*, Ann. Probab. 20, 801–824.
- [15]  D. Revuz and M. Yor (1994), *Continuous martingales and Brownian motion*, 3rd ed., Springer-Verlag, Berlin.
- [16]  C. Stone (1965), *A local limit theorem for nonlattice multi-dimensional distribution functions*, Ann. Math. Stat. $\boldsymbol{36}$, 546–551.
- [17]  C. Stone (1967), *On local and ratio limit theorems*, in *Proc. Fifth Berkeley Symposium Math. Stat. Prob.* (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.
