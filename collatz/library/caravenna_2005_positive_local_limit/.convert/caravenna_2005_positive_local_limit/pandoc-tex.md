# A local limit theorem for random walks conditioned to stay positive

Francesco Caravenna

## Abstract

We consider a real random walk $S_n=X_1+\ldots +X_n$ attracted (without centering) to the normal law: this means that for a suitable norming sequence $a_n$ we have the weak convergence $S_n/a_n \Rightarrow \varphi(x)\text{\rm d}x$, $\varphi(x)$ being the standard normal density. A local refinement of this convergence is provided by Gnedenko’s and Stone’s Local Limit Theorems, in the lattice and nonlattice case respectively.

Now let ${\ensuremath{\mathcal C}} _n$ denote the event $(S_1 > 0, \ldots, S_n > 0 )$ and let $S_n^+$ denote the random variable $S_n$ conditioned on ${\ensuremath{\mathcal C}} _n$: it is known that $S_n^+/a_n \Rightarrow \varphi^+(x) \text{\rm d}x$, where $\varphi^+(x):=x \exp(-x^2/2)\boldsymbol{1}_{(x\geq 0)}$. What we establish in this paper is an equivalent of Gnedenko’s and Stone’s Local Limit Theorems for this weak convergence. We also consider the particular case when $X_1$ has an absolutely continuous law: in this case the uniform convergence of the density of $S_n^+/a_n$ towards $\varphi^+(x)$ holds under a standard additional hypothesis, in analogy to the classical case. We finally discuss an application of our main results to the asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike the classical proofs of the LLT, we make no use of characteristic functions: our techniques are rather taken from the so–called Fluctuation Theory for random walks.

## Introduction and results

### The nonlattice case

Let $S_n=X_1+\ldots +X_n$ be a real random walk attracted (without centering) to the normal law. This means that $\{X_k\}$ is an IID sequence of real random variables, and for a suitable norming sequence $a_n$ we have the weak convergence $$\begin{equation}
 \label{eq:clt}
    S_n/a_n \Rightarrow \varphi(x)\,\text{\rm d}x\,, \qquad \varphi(x) := \frac{1}{\sqrt{2\pi}}\, e^{-x^2/2}\,.
\end{equation}$$ This is the case for example when $\ensuremath{\boldsymbol{\mathrm{E}}}(X_1)=0$ and $\ensuremath{\boldsymbol{\mathrm{E}}}(X_1^2) =: \sigma^2 \in (0,\infty)$ with $a_n:= \sigma\sqrt{n}$, by the Central Limit Theorem.

We recall that, by the standard theory of stability [10, §IX.8 & §XVII.5], for equation (eq:clt) to hold it is necessary and sufficient that $\ensuremath{\boldsymbol{\mathrm{E}}}(X_1)=0$, that the truncated variance $V(t):=\ensuremath{\boldsymbol{\mathrm{E}}}(X_1^2 \, \boldsymbol{1}_{(|X_1|\leq t)})$ be *slowly varying* at $\infty$ (that is $V(ct)/V(t) \to 1$ as $t\to\infty$ for every $c>0$) and that the sequence $a_n$ satisfy the condition $a_n^2 \sim n V(a_n)$ as $n\to\infty$.

For the moment we assume that the law of $X_1$ is *nonlattice*, that is not supported in $(b+c\mathbb{Z})$ for any $b\in\mathbb{R}, c>0$. Then a local refinement of (eq:clt) is provided by Stone’s Local Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4]) $$\begin{equation}
 \label{eq:llt}
    a_n\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n \in [x,x+h)\, \big) = h\, \varphi(x/a_n) + o(1) \qquad (n\to\infty)\,,
\end{equation}$$ *uniformly* for $x\in\mathbb{R}$ and $h$ in compact sets in $\mathbb{R}^+$.

In this paper we consider the asymptotic behavior of the random walk $\{S_n\}$ conditioned to stay positive. More precisely, let ${\ensuremath{\mathcal C}} _n:=(S_1 > 0, \ldots, S_n > 0)$ and let $S_n^+$ denote the random variable $S_n$ under the conditional probability $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\,{\ensuremath{\mathcal C}} _n)$: if (eq:clt) holds then one has an analogous weak convergence result for $S_n^+/a_n$, namely $$\begin{equation}
 \label{eq:pos_clt}
    S_n^+/a_n \Rightarrow \varphi^+(x)\,\text{\rm d}x\,, \qquad \varphi^+(x) := x\, e^{-x^2/2} \,\boldsymbol{1}_{(x\geq 0)}\,.
\end{equation}$$ This is an immediate consequence of the fact [13, 3, 6] that, whenever (eq:clt) holds, the whole process $\{S_{\lfloor nt \rfloor} / a_n\}_{t\in[0,1]}$ under $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\,{\ensuremath{\mathcal C}} _n)$ converges weakly as $n\to\infty$ to the standard Brownian meander process $\{B_t^+\}_{t\in[0,1]}$, and $\varphi^+(x)\,\text{\rm d}x$ is the law of $B_1^+$, cf. [15].

Our main result is an analogue of Stone’s LLT for the weak convergence (eq:pos_clt).

**Theorem 1**. *If $X_1$ is nonlattice and (eq:clt) holds, then $$\begin{equation}
\label{eq:pos_llt}
a_n\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n \in [x,x+h)\, \big| \,{\ensuremath{\mathcal C}} _n \big) = h\, \varphi^+(x/a_n) + o(1) \qquad (n\to\infty)\,,
\end{equation}$$ uniformly for $x\in\mathbb{R}$ and $h$ in compact sets in $\mathbb{R}^+$.*

The main difficulty with respect to the classical case is given by the fact that under the conditional probability $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\,{\ensuremath{\mathcal C}} _n)$ the increments of the walk $\{X_k\}$ are no longer independent. This is a major point in that the standard proof of Stone’s LLT relies heavily on characteristic functions methods. As a matter of fact, we make no use of characteristic functions: our methods are rather of combinatorial nature, and we make an essential use of the so–called Fluctuation Theory for random walks. The core of our proof consists in expressing the law of $S_n$ under $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\,{\ensuremath{\mathcal C}} _n)$ as a suitable mixture of the laws of $\{S_k\}_{0\leq k \leq n}$ *under the unconditioned measure* $\ensuremath{\boldsymbol{\mathrm{P}}}$, to which Stone’s LLT can be applied. Thus our “Positive LLT” is in a sense directly derived from Stone’s LLT.

We point out that our methods may in principle be applied to the case when the random walk is attracted to a generic stable law (the analogue of (eq:pos_clt) in this case is also provided by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general setting.

### The lattice case

Let us consider now the lattice case: we assume that $X_1$ is supported in $(b+c\mathbb{Z})$, for the least such $c$. In this case the local version of (eq:clt) is given by Gnedenko’s Local Limit Theorem [2, §8.4], which says that $$\begin{equation}
 \label{eq:lat_llt}
    \frac{a_n}{c}\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=bn+cx \big) = \varphi\big((bn+cx)/a_n\big) + o(1) \qquad (n\to\infty)\,,
\end{equation}$$ uniformly for $x\in\mathbb{Z}$.

We can derive the local version of (eq:pos_clt) also in this setting.

**Theorem 2**. *If $X_1$ is lattice with span 1 and (eq:clt) holds, then $$\begin{equation*}
\frac{a_n}{c}\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=bn+cx \,\big|\, {\ensuremath{\mathcal C}} _n \big) = \varphi^+\big((bn+cx)/a_n\big) + o(1) \qquad (n\to\infty)\,,
\end{equation*}$$ uniformly for $x\in\mathbb{Z}$.*

The proof is omitted since it can be recovered from the proof of Theorem 1 with only slight modifications (some steps are even simpler).

### The density case

When the law of $X_1$ is absolutely continuous with respect to Lebesgue measure and (eq:clt) holds, one may ask whether the density of $S_n/a_n$ converges to $\varphi(x)$ in some pointwise sense. However, it is easy to build examples [11, §46] satisfying (eq:clt), such that for every $n$ the density of $S_n/a_n$ is unbounded in any neighborhood of 0: therefore without some extra–assumption one cannot hope for convergence to hold at each point. Nevertheless, if one looks for the *uniform convergence* of the density, then there is a simple condition which turns out to be necessary and sufficient.

**Assumption 1**. *The law of $X_1$ is absolutely continuous, and for some $k\in\mathbb{N}$ the density $f_k(x)$ of $S_k$ is essentially bounded: $f_k(x) \in L^\infty(\mathbb{R},\text{\rm d}x)$.*

It is easy to see that if this assumption holds, then for large $n$ the density $f_n(x)$ admits a bounded and continuous version. A proof that Assumption 1 yields the uniform convergence of the (continuous versions of the) density of $S_n/a_n$ towards $\varphi(x)$, namely $$\begin{equation*}
    \sup_{x\in\mathbb{R}} \big| a_n f_n(a_n x) - \varphi(x) \big| \to 0 \qquad (n\to\infty)\,,
\end{equation*}$$ can be found in [11, §46]. On the other side, the necessity of Assumption 1 for the above convergence to hold is evident.

We can derive a completely analogous result for $S_n^+$.

**Theorem 3**. *Assume that $X_1$ satisfies Assumption 1, and that (eq:clt) holds. Then:*

1.  *$S_n^+$ has an absolutely continuous law, whose density $f_n^+(x)$ is bounded and continuous (except at $x=0$) for large $n$;*

2.  *the (continuous version of the) density of $S_n^+/a_n$ converges uniformly to $\varphi^+(x)$: $$\begin{equation*}
        \sup_{x\in\mathbb{R}} \big| a_n f_n^+(a_n x) - \varphi^+(x) \big| \to 0 \qquad (n\to\infty)\,.
    \end{equation*}$$*

This Theorem can be proved following very closely the proof of Theorem 1: in fact equation (eq:main) in Section 3 provides an explicit expression for $f_n^+(x)$, that can be shown to converge to $\varphi^+(x)$ with the very same arguments given in Section 4.

### Asymptotic behavior of the ladder renewal measure

As a by–product of the Local Limit Theorems described above, we have a result on the asymptotic behavior of the renewal measure of the ladder variables process. For simplicity we take the arithmetic setting, assuming that $X_1$ is supported by $\mathbb{Z}$ and it is aperiodic, but everything works similarly in the general lattice and nonlattice cases. The renewal mass function $u(n,x)$ of the ladder variables process is defined for $n\in\mathbb{N},\ x\in\mathbb{Z}$ by $$\begin{equation}
 \label{eq:def_u}
    u(n,x) := \sum_{r=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_r=n, H_r=x \big) = \ensuremath{\boldsymbol{\mathrm{P}}}\big( n \text{ is a ladder epoch}, S_n = x \big)\,,
\end{equation}$$ where $\{(T_k,H_k)\}$ is the (strict, ascending) ladder variables process associated to the random walk (the definitions are given in Section 2). Generalizing some earlier result of [14], in [1] it has been shown that, for $\{x_n\}$ such that $x_n/a_n\to 0$, $$\begin{equation}
 \label{eq:as_ren}
    u(n,x_n) \sim \frac{1}{\sqrt{2\pi}\, n\, a_n}\, U(x_n-1) \sim \frac 1n\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x_n \big) \, U(x_n-1) \qquad (n\to\infty)\,,
\end{equation}$$ where $U(x) := \sum_{r=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}(H_r \leq x)$ is the distribution function of the renewal measure associated to the ladder heights process (as a matter of fact, the proof of (eq:as_ren) given in [1] is carried out under the assumption that $\ensuremath{\boldsymbol{\mathrm{E}}}(X_1^2)<\infty$, but it can be easily extended to the general case).

With the methods of the present paper we are able to show that the same relation is valid for $x = O(a_n)$, with no further restriction on $X_1$ other than the validity of (eq:clt).

**Theorem 4**. *Let $X_1$ be arithmetic with span 1 and such that equation (eq:clt) holds. Then for $x\in\mathbb{Z}$ $$\begin{equation}
 \label{eq:ext_as_ren}
    u(n,x) = \frac 1n\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x \big) \, U(x-1) \, \big( 1+o(1) \big) \qquad (n\to\infty)\,,
\end{equation}$$ uniformly for $x/a_n \in [\varepsilon, 1/\varepsilon]$, for every fixed $\varepsilon>0$.*

The proof of this theorem is a direct consequence of Theorem 2: the details are worked out in Section 2.5.

Notice that in the r.h.s. of (eq:ext_as_ren) we could as well write $U(x)$ instead of $U(x-1)$, since $x\to\infty$ as $n\to\infty$. Also observe that putting together equation (eq:as_ren) with Theorem 4 one has the stronger result that equation (eq:ext_as_ren) holds uniformly for $x/a_n \in [0,K]$, for every fixed $K>0$.

We point out that Theorem 4 has been obtained also in [4], where the authors study random walks conditioned to stay positive in a different sense.

### Outline of the paper

The exposition is organized as follows: in Section 2 we recall some basic facts on Fluctuation Theory and stable laws, and we set the relative notation; we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of Theorem 1, which has been split in two parts. The first one, in Section 3, contains the core of the proof: using Fluctuation Theory we obtain an alternative expression for the law of $S_n^+$, see equation (eq:main), and we prove a crucial weak convergence result connected to the renewal measure of the ladder variables process. Then in Section 4 we apply these preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor points have been deferred to the appendix.

## Fluctuation Theory and some applications

In this section we are going to recall some basic facts about Fluctuation Theory for random walks, especially in connection with the theory of stable laws, and to derive some preliminary results. Standard references on the subject are [10] and [2].

### Regular variation

A positive sequence $d_n$ is said to be *regularly varying* of index $\alpha\in\mathbb{R}$ (we denote this by $d_n \in R_{\alpha}$) if $d_n \sim L_n\, n^\alpha$ as $n\to \infty$, where $L_n$ is *slowly varying* at $\infty$ in that $L_{\lfloor tn\rfloor}/L_n\to 1$ as $n\to\infty$, for every $t>0$. If $d_n \in R_\alpha$ with $\alpha\neq 0$, up to asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that $d_n = d(n)$, with $d(\cdot)$ a continuous, strictly monotone function, whose inverse will be denoted by $d^{-1}(\cdot)$. Observe that if $d_n \in R_\alpha$ then $d^{-1}(n) \in R_{1/\alpha}$ and $1/d_n \in R_{-\alpha}$.

Let us recall two basic facts on regularly varying sequences that will be used a number of times in the sequel. The first one is a uniform convergence property [2, Th.1.2.1]: if $d_n \in R_\alpha$, then $$\begin{equation}
\label{eq:RV_unif_conv}
    d_{\lfloor tn \rfloor} = t^\alpha\,d_n \,\big(1+o(1)\big) \qquad (n\to\infty)\,,
\end{equation}$$ uniformly for $t\in[\varepsilon, 1/\varepsilon]$, for every fixed $\varepsilon>0$. The second basic fact [2, Prop.1.5.8] is that if $d_n\in R_\alpha$ with $\alpha>-1$, then $$\begin{equation}
\label{eq:RV_asymp}
    \sum_{k=1}^n d_k \sim \frac{n d_n}{\alpha+1} \qquad (n\to\infty)\,.
\end{equation}$$

### Ladder variables and stability

The first (strict ascending) *ladder epoch* $T_1$ of a random walk $S_n = X_1 + \ldots + X_n$ is the first time the random walk enters the positive half line, and the corresponding *ladder height* $H_1$ is the position of the walk at that time: $$T_1:=\inf \{n> 0: S_n >0\} \qquad H_1:=S_{T_1}\,.$$ Iterating these definitions one gets the following ladder variables: more precisely, for $k>1$ one defines inductively $$T_{k}:=\inf \{n>T_{k-1}: S_n >H_{k-1}\} \qquad H_k:=S_{T_k}\,,$$ and for convenience we put $(T_0,H_0):=(0,0)$. The *weak* ascending ladder variables are defined in a similar way, just replacing $>$ by $\geq$ in the relations $(S_n > 0)$ and $(S_n > H_{k-1})$ above. In the following we will rather consider the weak *descending* ladder variables $(\overline{T}_k, \overline{H}_k)$, which are by definition the weak ascending ladder variables of the walk $\{-S_n\}$. Observe that, by the strong Markov property, both $\{(T_k, H_k)\}_k$ and $\{(\overline{T}_k, \overline{H}_k)\}_k$ are bidimensional renewal processes, that is random walks on $\mathbb{R}^2$ with step law supported in the first quadrant.

It is known that $X_1$ is in the domain of attraction (without centering) of a stable law if and only if $(T_1,H_1)$ lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play a fundamental role in our derivation: let us specialize it to our setting. By hypothesis $X_1$ is attracted to the normal law, that is $S_n/a_n \Rightarrow \varphi(x) \,\text{\rm d}x$, so that by the standard theory of stability $a_n \in R_{1/2}$. We define two sequences $b_n,\ c_n$ by $$\begin{equation}
 \label{eq:def_b_c}
    \log \frac{n}{\sqrt 2} = \sum_{m=1}^\infty \frac{\rho_m}{m}\, e^{-\frac{m}{b_n}} \qquad c_n := a(b_n)\,,
\end{equation}$$ where $\rho_m := \ensuremath{\boldsymbol{\mathrm{P}}}(S_m > 0)$: then $b_n \in R_2$, $c_n \in R_1$ and we have the weak convergence $$\begin{equation}
 \label{eq:weak_conv}
    \bigg( \frac{T_n}{b_n}\,, \frac{H_n}{c_n} \bigg) \Rightarrow Z\,, \qquad \ensuremath{\boldsymbol{\mathrm{P}}}\big(Z \in (\text{\rm d}x,\,\text{\rm d}y)\big) = \frac{e^{-1/2x}}{\sqrt{2\pi}\, x^{3/2}} \boldsymbol{1}_{(x\geq 0)} \,\text{\rm d}x\cdot \, \delta_1(\text{\rm d}y)\,,
\end{equation}$$ where $\delta_1(\text{\rm d}y)$ denotes the Dirac measure at $y=1$.

Thus the first ladder epoch $T_1$ is attracted to the positive stable law of index $1/2$, as for the simple random walk case: $$\begin{equation*}
    \frac{T_n}{b_n} \Rightarrow Y, \qquad \ensuremath{\boldsymbol{\mathrm{P}}}\big( Y \in \text{\rm d}x \big) =  \frac{e^{-1/2x}}{\sqrt{2\pi}\, x^{3/2}} \boldsymbol{1}_{(x\geq 0)} \,\text{\rm d}x\,,
\end{equation*}$$ while for $\{H_k\}$ one has a generalized law of large numbers, with norming sequence $c_n$: $H_n/c_n \Rightarrow 1$ (that is $H_1$ is *relatively stable*, cf. [2, §8.8]).

We stress that we choose the sequence $a_n$ to be increasing, and by (eq:def_b_c) $b_n$ and $c_n$ are increasing too. We also recall that the norming sequence $b_n$ is sharply linked to the probability tail of the random variable $T_1$, by the relation $$\begin{equation}
\label{eq:rel_stable}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big(T_1 > b_n\big)\sim\sqrt{\frac{2}{\pi}}\; \frac{1}{n}\,.
\end{equation}$$ In fact, this condition is necessary and sufficient in order that a sequence $b_n$ be such that $T_n/b_n \Rightarrow Y$, cf. [10, §XIII.6].

**Remark 1**. *It has already been noticed that when the step $X_1$ has finite (nonzero) variance and zero mean, $$\begin{equation*}
     \ensuremath{\boldsymbol{\mathrm{E}}}\big(X_1\big)=0 \qquad \ensuremath{\boldsymbol{\mathrm{E}}}\big(X_1^2\big)=:\sigma^2 \in\, (0,\infty)\,,
\end{equation*}$$ by the Central Limit Theorem one can take $a_n = \sigma\sqrt{n}$ in order that equation (eq:clt) holds. In other words, $X_1$ is in the *normal domain of attraction* of the normal law. In this case the first ladder height $H_1$ is integrable [5] and the behavior of the tail of $T_1$ is given by $$\begin{equation*}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big(T_1 > n\big) \sim \frac{2\, \ensuremath{\boldsymbol{\mathrm{E}}}(H_1)}{\sigma\sqrt{2\pi}} \frac{1}{\sqrt{n}} \qquad (n\to\infty)\,,
\end{equation*}$$ cf. [10, Th.1 in §XII.7 & Th.1 in §XVIII.5]. This means that also $T_1$ and $H_1$ belong to the normal domain of attraction of their respective limit law, and one can take $$\begin{equation*}
    b_n = \frac{\ensuremath{\boldsymbol{\mathrm{E}}}(H_1)^2}{\sigma^2}\,n^2 \qquad c_n = \ensuremath{\boldsymbol{\mathrm{E}}}(H_1)\, n
\end{equation*}$$ in order that (eq:weak_conv) holds (we have used the law of large numbers for $H_1$ and relation (eq:rel_stable) for $T_1$).*

### An asymptotic result

As an application of the results exposed so far, we derive the asymptotic behavior of $\ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)$ as $n\to\infty$, which will be needed in the sequel. The connection with Fluctuation Theory is given by the fact that $$\begin{equation*}
    {\ensuremath{\mathcal C}} _n := \big(S_1>0, \ldots, S_n>0\big) = \big(\overline{T}_1 > n\big)\,.
\end{equation*}$$ In analogy to what we have seen for $T_1$, the fact that the random walk is attracted to the normal law implies that $\overline{T}_1$ lies in the domain of attraction of the positive stable law of index $1/2$. Therefore $\ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n) \in R_{-1/2}$, and denoting by $\psi(t):=\ensuremath{\boldsymbol{\mathrm{E}}}(\exp (-t\overline{T}_1))$ the Laplace transform of $\overline{T}_1$, by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that $$\begin{equation*}
    \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n) \sim \frac{1}{\sqrt{\pi}}\, \big(1-\psi(1/n)\big) \qquad (n\to\infty)\,.
\end{equation*}$$ Now, for $\psi(t)$ we have the following explicit expression [10, Th.1 in §XII.7]: $$\begin{equation*}
    -\log (1-\psi(t)) \;=\; \sum_{m=1}^\infty \frac{\overline{\rho}_m}{m} e^{-mt} \;=\; -\log(1-e^{-t}) - \sum_{m=1}^\infty \frac{\rho_m}{m} e^{-mt}\,,
\end{equation*}$$ where $\overline{\rho}_m := \ensuremath{\boldsymbol{\mathrm{P}}}(S_m \leq 0)$. A look to (eq:def_b_c) then yields the desired asymptotic behavior: $$\begin{equation}
\label{eq:as_cn}
    \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n) \sim \frac{1}{\sqrt{2\pi}}\, \frac{b^{-1}(n)}{n} \qquad (n\to\infty)\,.
\end{equation}$$

### Two combinatorial identities

The power of Fluctuation Theory for the study of random walks is linked to some fundamental identities. The most famous one is the so-called Duality Lemma [10, §XII] which can be expressed as $$\begin{equation}
 \label{eq:comb_id1}
\ensuremath{\boldsymbol{\mathrm{P}}}\big(n\ \text{is a ladder epoch}, S_n \in \text{\rm d}x\big) = \ensuremath{\boldsymbol{\mathrm{P}}}\big({\ensuremath{\mathcal C}} _n, S_n \in \text{\rm d}x\big) \,,
\end{equation}$$ where by $(n\ \text{is a ladder epoch})$ we mean of course the disjoint union $\cup_{k\geq 0}(T_k=n)$, and by $\ensuremath{\boldsymbol{\mathrm{P}}}(A,Z\in \text{\rm d}x)$ we denote the finite measure $B\mapsto \ensuremath{\boldsymbol{\mathrm{P}}}(A,Z\in B)$. A second important identity, recently discovered by Alili and Doney [1], will play a fundamental role for us: $$\begin{equation}
 \label{eq:comb_id2}
\ensuremath{\boldsymbol{\mathrm{P}}}\big(T_k=n, H_k \in \text{\rm d}x\big) = \frac{k}{n}\, \ensuremath{\boldsymbol{\mathrm{P}}}\big(H_{k-1} < S_n \leq H_k, S_n \in \text{\rm d}x\big) \,.
\end{equation}$$

We point out that both the above identities are of purely combinatorial nature, in the sense that they can be proved by relating the events on the two sides with suitable one to one, measure preserving transformations on the sample paths space.

### Proof of Theorem 4

We recall that by hypothesis $\varepsilon$ is a fixed positive number. We start from the definition (eq:def_u) of $u(n,x)$: applying the Duality Lemma (eq:comb_id1) we get $$\begin{equation}
 \label{eq:u_1}
    u(n,x) = \ensuremath{\boldsymbol{\mathrm{P}}}\big(\,{\ensuremath{\mathcal C}} _n, S_n = x\big) = \ensuremath{\boldsymbol{\mathrm{P}}}\big(\,{\ensuremath{\mathcal C}} _n\big) \,  \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n = x \,\big|\, {\ensuremath{\mathcal C}} _n \big)\,.
\end{equation}$$ Observe that $$\begin{equation*}
    \inf_{z\in[\varepsilon,1/\varepsilon]} \varphi^+(z) > 0 \qquad \inf_{z\in[\varepsilon,1/\varepsilon]} \varphi(z) > 0\,,
\end{equation*}$$ which implies that both Theorem 2 and Gnedenko’s LLT (eq:lat_llt) hold also in a ratio sense, namely $$\begin{align*}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x \,\big|\, {\ensuremath{\mathcal C}} _n \big) &= \frac{1}{a_n}\, \varphi^+(x/a_n) \, \big( 1+o(1) \big) \qquad (n\to\infty)\\
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x  \,\big) &= \frac{1}{a_n}\, \varphi\,(x/a_n) \, \big( 1+o(1) \big) \qquad (n\to\infty)\,,
\end{align*}$$ uniformly for $x/a_n\in[\varepsilon, 1/\varepsilon]$. Since $\varphi^+(z) =\sqrt{2\pi}\, z\, \varphi(z)$ for $z>0$, it follows that $$\begin{equation}
 \label{eq:u_2}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x \,\big|\, {\ensuremath{\mathcal C}} _n \big) = \sqrt{2\pi}\, \frac{x}{a_n}\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n=x  \,\big) \, \big( 1+o(1) \big)  \qquad (n\to\infty)\,,
\end{equation}$$ uniformly for $x/a_n\in[\varepsilon, 1/\varepsilon]$.

The asymptotic behavior of $\ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)$ is given by (eq:as_cn), and comparing equation (eq:ext_as_ren) with (eq:u_2) and (eq:u_1) we are left with proving that $$\begin{equation*}
    U(x) = x\, \frac{b^{-1}(n)}{a(n)} \, \big( 1+o(1) \big) \qquad (n\to\infty)\,,
\end{equation*}$$ uniformly for $x/a_n\in[\varepsilon, 1/\varepsilon]$. We recall that $U(x)$ is the distribution function of the renewal measure associated to the ladder height process $\{H_k\}$, which is relatively stable, since $H_n/c_n \Rightarrow 1$ as $n\to\infty$. Then Theorem 8.8.1 in [2] gives that $U(x) \sim c^{-1}(x)$ as $x\to\infty$, hence it rests to show that $$\begin{equation*}
    \frac{x}{c^{-1}(x)} \, \frac{b^{-1}(n)}{a(n)} \to 1 \qquad (n\to\infty)\,,
\end{equation*}$$ uniformly for $x/a_n\in[\varepsilon, 1/\varepsilon]$, or equivalently, setting $x=z\,a_n$, that $$\begin{equation*}
    \frac{z\,b^{-1}(n)}{c^{-1}(z\,a(n))} \to 1 \qquad (n\to\infty)\,,
\end{equation*}$$ uniformly for $z\in[\varepsilon,1/\varepsilon]$. However, as $c^{-1}(\cdot)\in R_1$, by (eq:RV_unif_conv) we have that $$\begin{equation*}
    c^{-1}(z\,a(n)) \sim z\,c^{-1}(a(n)) \qquad (n\to\infty)\,,
\end{equation*}$$ uniformly for $z\in[\varepsilon,1/\varepsilon]$, and the proof is completed observing that $c^{-1}(a(n)) = b^{-1}(n)$, by the definition (eq:def_b_c) of $c_n$.

## Proof of Theorem 1: first part

### A fundamental expression

We are going to use Fluctuation Theory to express the law of $S_n^+$ in a more useful way. For $x>0$ and $n>1$ we have $$\begin{align*}
    &n \,\ensuremath{\boldsymbol{\mathrm{P}}}\big( {\ensuremath{\mathcal C}} _n,\, S_n \in \text{\rm d}x \big) \overset{\eqref{eq:comb_id1}}{=} n \,\ensuremath{\boldsymbol{\mathrm{P}}}\big( n \text{ is a ladder epoch},\, S_n \in \text{\rm d}x \big)\\
     &\qquad = \sum_{r=1}^\infty n\,\ensuremath{\boldsymbol{\mathrm{P}}}\big( T_r=n,\, S_n \in \text{\rm d}x \big) \overset{\eqref{eq:comb_id2}}{=} \sum_{r=1}^\infty r\,\ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{r-1} < x \leq H_r,\, S_n \in \text{\rm d}x \big)\,,
\end{align*}$$ where we have used both the combinatorial identities (eq:comb_id1), (eq:comb_id2). With a simple manipulation we get $$\begin{align*}
    & \sum_{r=1}^\infty r\,\ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{r-1} < x \leq H_r,\, S_n \in \text{\rm d}x \big) = \sum_{r=1}^\infty \sum_{k=0}^{r-1} \ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{r-1} < x \leq H_r,\, S_n \in \text{\rm d}x \big) \\
    &\qquad = \sum_{k=0}^\infty \sum_{r=k+1}^{\infty} \ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{r-1} < x \leq H_r,\, S_n \in \text{\rm d}x \big) = \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{k} < x,\, S_n \in \text{\rm d}x \big)\,,
\end{align*}$$ and using the Markov property $$\begin{align*}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( H_{k} < x,\, S_n \in \text{\rm d}x \big) = \sum_{m=0}^{n-1} \int_{[0,x)} \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_k=m,\, H_{k} \in \text{\rm d}z\big) \, \ensuremath{\boldsymbol{\mathrm{P}}}\big(S_{n-m} \in \text{\rm d}x - z \big)\,.
\end{align*}$$ In conclusion we obtain the following relation (which is essentially the same as equation (10) in [1]): $$\begin{align}
    & \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n/a_n \in \text{\rm d}x\,\big|\, {\ensuremath{\mathcal C}} _n \big) \nonumber\\
    &\qquad =\; \frac{1}{n \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)} \, \sum_{m=0}^{n-1} \int_{[0,a_n x)} \Bigg( \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_k=m,\, H_{k} \in \text{\rm d}z\big) \Bigg) \, \ensuremath{\boldsymbol{\mathrm{P}}}\big(S_{n-m} \in a_n\text{\rm d}x - z \big) \nonumber\\
    &\qquad =\; \frac{b^{-1}(n)}{n \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)} \: \int_{[0,1)\times[0,x)} \text{\rm d}\mu_n(\alpha,\beta)\; \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{S_{\lfloor n(1-\alpha) \rfloor}}{a_n} \in \text{\rm d}x - \beta\bigg) \label{eq:main} \,,
\end{align}$$ where $\mu_n$ is the finite measure on $[0,1)\times [0,\infty)$ defined by $$\begin{equation}
\label{eq:def_mun}
    \mu_n (A) \;:=\; \frac{1}{b^{-1}(n)} \, \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \bigg( \frac{T_k}{n}, \frac{H_k}{a_n} \bigg) \in A \bigg)\,,
\end{equation}$$ for $n\in\mathbb{N}$ and for any Borel set $A\subseteq [0,1) \times [0,\infty)$. Notice that $\mu_n$ is nothing but a suitable rescaling of the renewal measure associated to the ladder variables process. Also observe that the sum defining $\mu_n$ can be stopped at $k=n-1$, since by definition $T_k \geq k$ for every $k$; hence $\mu_n$ is indeed a finite measure.

Before proceeding, we would like to stress the importance of equation (eq:main), which is in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on ${\ensuremath{\mathcal C}} _n$ has disappeared: we are left with a mixture, governed by the measure $\mu_n$, of the laws of $\{S_{\lfloor n(1- \alpha) \rfloor}\}_{\alpha\in[0,1)}$ *without conditioning*, and the asymptotic behavior of these laws can be controlled with Stone’s Local Limit Theorem (eq:llt) (if we exclude the values of $\alpha$ close to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures $\{\mu_n\}$, and in the next section we put together these preliminary results to conclude the proof of Theorem 1.

### A weak convergence result

We are going to show that as $n\to\infty$ the sequence of measure $\{\mu_n\}$ converges weakly to the finite measure $\mu$ defined by $$\begin{equation}
\label{eq:def_mu}
    \mu(A) \;:=\; \int_A \text{\rm d}\alpha\,\text{\rm d}\beta\, \frac{\beta}{\sqrt{2\pi}\,\alpha^{3/2}} \, e^{-\beta^2/2\alpha}\,,
\end{equation}$$ for any Borel set $A\subseteq [0,1)\times[0,\infty)$ (it is easy to check that $\mu$ is really a finite measure, see below). Since we are not dealing with probability measures, we must be most precise: we mean weak convergence with respect to the class $C_b$ of bounded and continuous functions on $\mathbb{R}^2$: $\mu_n \Rightarrow \mu$ iff $\int h \,\text{\rm d}\mu_n \to \int h \,\text{\rm d}\mu$ for every $h\in C_b$. If we introduce the distribution functions $F_n,\, F$ of the measures $\mu_n,\, \mu$: $$\begin{equation*}
    F_n(a,b) := \mu_n \big( [0,a] \times [0,b] \big) \qquad F(a,b) := \mu \big( [0,a] \times [0,b] \big)\,,
\end{equation*}$$ then proving that $\mu_n \Rightarrow \mu$ as $n\to\infty$ is equivalent to showing that $F_n(a,b) \to F(a,b)$ for every $(a,b)\in[0,1]\times[0,\infty]$ (notice that $\infty$ is included, because the total mass of $\mu_n$ is not fixed).

**Proposition 5**. *The sequence of measures $\{\mu_n\}$ converges weakly to the measure $\mu$.*

We start checking the convergence of the total mass: $$\begin{equation*}
    F_n(1,\infty) = \frac{1}{b^{-1}(n)} \, \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_k \leq n \big) =: \frac{1}{b^{-1}(n)} \, G(n)\,,
\end{equation*}$$ where $G(n)$ is the distribution function of the renewal measure associated to the ladder epochs process $\{T_k\}$. There is a sharp link between the asymptotic behavior as $n\to\infty$ of $G(n)$ and that of $\ensuremath{\boldsymbol{\mathrm{P}}}(T_1>n)$, given by [10, Lem. in §XIV.3]: $$\begin{equation}
 \label{eq:ren_meas}
    G(n) \sim \frac{2}{\pi} \, \frac{1}{\ensuremath{\boldsymbol{\mathrm{P}}}(T_1 > n)} \qquad (n\to\infty)\,.
\end{equation}$$ Since from relation (eq:rel_stable) we have that $$\begin{equation*}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big(T_1 > n\big) \sim \sqrt{\frac{2}{\pi}} \, \frac{1}{b^{-1}(n)} \qquad (n\to\infty)\,,
\end{equation*}$$ it follows that $F_n(1,\infty) \to \sqrt{2/\pi}$ as $n\to\infty$. On the other hand, the check that $F(1,\infty) = \sqrt{2/\pi}$ is immediate: $$\begin{equation*}
    F(1,\infty) = \frac{1}{\sqrt{2\pi}} \int_0^1 \text{\rm d}\alpha\, \frac{1}{\alpha^{3/2}} \int_0^\infty \text{\rm d}\beta\,\beta\,e^{-\beta^2/2\alpha}  = \frac{1}{\sqrt{2\pi}} \int_0^1 \text{\rm d}\alpha\, \frac{1}{\sqrt{\alpha}} = \sqrt{\frac{2}{\pi}}\,.
\end{equation*}$$

Since the total mass converges, we claim that it suffices to show that $$\begin{equation}
 \label{eq:claim}
    \liminf_{n\to\infty} \mu_n \big( (a_1,a_2] \times (b_1,b_2] \big) \;\geq\; \mu \big( (a_1,a_2] \times (b_1,b_2] \big)
\end{equation}$$ for all $0<a_1<a_2<1$, $0<b_1<b_2<\infty$, and weak convergence will be proved. The (simple) proof of this claim can be found in Appendix 5.

Directly from the definition of $\mu_n$ we have $$\begin{align*}
    \mu_n\big( (a_1,a_2] \times (b_1,b_2] \big) = \frac{1}{b^{-1}(n)} \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{T_k}{n} \in (a_1, a_2],\, \frac{H_k}{a_n} \in (b_1,b_2]  \bigg)\,.
\end{align*}$$ We simply restrict the sum to the set of $k$ such that $k/b^{-1}(n)\in (b_1+\varepsilon, b_2-\varepsilon]$, $\varepsilon$ being a small fixed positive number, getting $$\begin{equation}
 \label{eq:riemann}
    \mu_n\big( (a_1,a_2] \times (b_1,b_2] \big) \;\geq\; \frac{1}{b^{-1}(n)} \sum_{s\in\frac{\mathbb{Z}}{b^{-1}(n)} \cap (b_1+\varepsilon, b_2-\varepsilon]} \xi_n(s)\,,
\end{equation}$$ where $$\begin{equation*}
    \xi_n(s) := \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{T_{\lfloor s b^{-1}(n)\rfloor}}{n} \in (a_1, a_2],\, \frac{H_{\lfloor s b^{-1}(n)\rfloor}}{a_n} \in (b_1,b_2]  \bigg) \,.
\end{equation*}$$ By the definition (eq:def_b_c) of $c_n$, we have that $a_n = c(b^{-1}(n))$: then, using the weak convergence (eq:weak_conv) and the uniform convergence property of regularly varying sequences (eq:RV_unif_conv), it is not difficult to check that $$\begin{equation*}
    \xi_n(s) \to \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( Y \in \bigg( \frac{a_1}{s^2}, \frac{a_2}{s^2}\bigg] \bigg) =: \xi(s) \qquad (n\to\infty)\,,
\end{equation*}$$ *uniformly* for $s\in (b_1+\varepsilon, b_2-\varepsilon]$.

Observe that the term in the r.h.s. of (eq:riemann) is a Riemann sum of the function $\xi_n(s)$ over the bounded interval $(b_1+\varepsilon, b_2-\varepsilon]$. Since the sequence of functions $\{\xi_n(s)\}$ is clearly equibounded and converges uniformly to $\xi(s)$, it is immediate to check that the r.h.s. of (eq:riemann) does converge to the integral of $\xi(s)$ over $(b_1+\varepsilon, b_2-\varepsilon]$. Therefore $$\begin{align*}
    &\liminf_{n\to\infty} \mu_n\big( (a_1,a_2] \times (b_1,b_2] \big) \;\geq\; \int_{b_1+\varepsilon}^{b_2-\varepsilon} \text{\rm d}s \; \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( Y \in \bigg( \frac{a_1}{s^2}, \frac{a_2}{s^2}\bigg] \bigg)\\
    &\qquad =\; \int_{b_1+\varepsilon}^{b_2-\varepsilon} \text{\rm d}s \int_{a_1/s^2}^{a_2/s^2} \text{\rm d}z\; \frac{e^{-1/2z}}{\sqrt{2\pi}\,z^{3/2}} \;=\; \int_{b_1+\varepsilon}^{b_2-\varepsilon} \text{\rm d}s \int_{a_1}^{a_2} \text{\rm d}t\; \frac{s\,e^{-s^2/2t}}{\sqrt{2\pi}\,t^{3/2}}\\
    &\qquad =\; \mu \big( (a_1,a_2] \times (b_1+\varepsilon, b_2-\varepsilon] \big)\,,
\end{align*}$$ and letting $\varepsilon\to 0$ relation (eq:claim) follows.

## Proof of Theorem 1: second part

### General strategy

Now we are ready to put together the results obtained in the last section. We start by rephrasing relation (eq:pos_llt), which is our final goal, in terms of $S_n/a_n$, a form that is more convenient for our purposes: we have to prove that $$\begin{equation}
\label{eq:goal}
    \forall K>0\quad \limsup_{n\to\infty}\, a_n \bigg[\; \sup_{x\in\mathbb{R}^+,\, h \leq K/a_n} \Big|\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n/a_n \in x+I_h\, \big| \,{\ensuremath{\mathcal C}} _n \big) \;-\; h\, \varphi^+(x) \,\Big| \; \bigg] = 0\,,
\end{equation}$$ where $I_h:=[0,h)$, and $x+I_h := [x,x+h)$.

Altough the idea behind the proof is quite simple, our arguments depend on an approximation parameter $\varepsilon$ and there are a number of somewhat technical points. In order to keep the exposition as transparent as possible, it is convenient to introduce the following notation: given two real functions $f(n,x,h,\varepsilon)$ and $g(n,x,h,\varepsilon)$ of the variables $n\in\mathbb{N}$, $x\in\mathbb{R}^+$, $h\in\mathbb{R}^+$ and $\varepsilon\in(0,1)$, we say that $f \overset{\star}{\sim}g$ if and only if $$\begin{equation*}
     \forall K>0\quad \limsup_{\varepsilon\to 0}\, \limsup_{n\to\infty}\, a_n \bigg[ \sup_{x\in\mathbb{R}^+,\,h\leq K/a_n} \big| f(n,x,h,\varepsilon) - g(n,x,h,\varepsilon) \big| \bigg] = 0\,.
\end{equation*}$$ With this terminology we can reformulate (eq:goal) as $$\begin{equation}
 \label{eq:goal1}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n/a_n \in x+I_h\, \big| \,{\ensuremath{\mathcal C}} _n \big) \;\overset{\star}{\sim}\; h\:\varphi^+(x)\,.
\end{equation}$$

To obtain a more explicit expression of the l.h.s. of (eq:goal1), we resort to equation (eq:main): with an easy integration we get $$\begin{equation}
 \label{eq:start}
\ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n/a_n \in x+I_h\, \big| \,{\ensuremath{\mathcal C}} _n \big) \;=\; \frac{b^{-1}(n)}{n \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)} \: \int_{D_1^{x+h}} \text{\rm d}\mu_n(\alpha,\beta)\; \widehat{G}^{x,h}_n(\alpha,\beta) \,,
\end{equation}$$ where we have introduced the notation $D_a^b := [0,a)\times[0,b)$, and $$\begin{equation}
 \label{eq:def_Ghat}
    \widehat{G}^{x,h}_n(\alpha,\beta) \;:=\; \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_n} \in \big\{ (x - \beta)+ I_h \big\} \cap [0,\infty) \bigg) \,.
\end{equation}$$ In order to determine the asymptotic behavior of the r.h.s. of (eq:start), we recall that:

- from (eq:as_cn) we have $$\begin{equation*}
      \frac{b^{-1}(n)}{n \ensuremath{\boldsymbol{\mathrm{P}}}({\ensuremath{\mathcal C}} _n)} \to \sqrt{2\pi}\,;
  \end{equation*}$$

- from Proposition 5 we have that $\mu_n \Rightarrow \mu$;

- from Stone’s LLT (eq:llt) it follows that, for large $n$, $\widehat{G}^{x,h}_n(\alpha,\beta)$ is close to $$\begin{equation}
   \label{eq:def_G}
      {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \;:=\; h \, \frac{1}{\sqrt{1-\alpha}}\; \varphi\bigg( \frac{x-\beta}{\sqrt{1-\alpha}} \bigg)\,,
  \end{equation}$$ where we have used that $a_{n(1-\alpha)} \sim \sqrt{1-\alpha}\; a_n$ as $n\to\infty$, by (eq:RV_unif_conv).

In fact, the rest of this section is devoted to showing that $$\begin{equation}
 \label{eq:diff_goal}
    \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_n/a_n \in x+I_h\, \big| \,{\ensuremath{\mathcal C}} _n \big) \;\overset{\star}{\sim}\; \sqrt{2\pi} \int_{D_1^{x}} \text{\rm d}\mu(\alpha,\beta)\; {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \,.
\end{equation}$$ It may not be a priori obvious whether this coincides with our goal (eq:goal1), that is whether $$\begin{equation}
\label{eq:conj}
    \varphi^+(x) \;=\; \sqrt{2\pi} \int_{D_1^x} \text{\rm d}\mu(\alpha,\beta)\; \frac{1}{\sqrt{1-\alpha}}\; \varphi\bigg( \frac{x-\beta}{\sqrt{1-\alpha}} \bigg)\,.
\end{equation}$$ Indeed this relation holds true: in fact (eq:diff_goal) implies the weak convergence of $S_n/a_n$ under $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\, {\ensuremath{\mathcal C}} _n)$ towards a limiting law with the r.h.s. of (eq:conj) as density, and we already know from (eq:pos_clt) that $S_n/a_n$ under $\ensuremath{\boldsymbol{\mathrm{P}}}(\,\cdot\, |\, {\ensuremath{\mathcal C}} _n)$ converges weakly to $\varphi^+(x) \,\text{\rm d}x$. Anyway, a more direct verification of (eq:conj) is also given in Appendix 6.

Thus we are left with proving (eq:diff_goal), or equivalently $$\begin{equation*}
    \int_{D_1^{x+h}} \text{\rm d}\mu_n(\alpha,\beta)\; \widehat{G}^{x,h}_n(\alpha,\beta) \;\overset{\star}{\sim}\; \int_{D_1^x} \text{\rm d}\mu(\alpha,\beta)\; {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta)\,.
\end{equation*}$$ Since $\overset{\star}{\sim}$ is an equivalence relation, this will be done through a sequence of intermediate equivalences: $$\begin{equation*}
    \int_{D_1^{x+h}} \text{\rm d}\mu_n\; \widehat{G}^{x,h}_n  \;\overset{\star}{\sim}\; \ldots \;\overset{\star}{\sim}\; \ldots \;\overset{\star}{\sim}\; \ldots \;\overset{\star}{\sim}\; \int_{D_1^{x}} \text{\rm d}\mu\; {\ensuremath{\mathcal G}} ^{x,h}\,,
\end{equation*}$$ and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we first restrict the domain from $D_1^{x+h}$ to $D_{1-\varepsilon}^x$ (steps 1–2), then we will be able to apply Stone’s LLT and Proposition 5 to pass from $(\widehat{G}_n^{x,h}, \mu_n)$ to $({\ensuremath{\mathcal G}} ^{x,h},\mu)$ (step 3), and finally we come back to the domain $D_1^x$ (step 4).

Before proceeding, we define a slight variant $G_n^{x,h}$ of $\widehat{G}_n^{x,h}$: $$\begin{equation}
\label{eq:def_Gn}
    G^{x,h}_n(\alpha,\beta) \;:=\; \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_n} \in (x - \beta)+ I_h \bigg)
\end{equation}$$ (notice that we have simply removed the set $[0,\infty)$, see (eq:def_Ghat)) and we establish a preliminary lemma.

**Lemma 6**. *For every $K>0$ there exists a positive constant $\mathtt{C}= \mathtt{C}(K)$ such that $$\begin{equation*}
    G^{x,h}_n (\alpha,\beta) \leq \frac{\mathtt{C}}{a_{\lfloor(1-\alpha)n\rfloor}} \qquad \forall n\in\mathbb{N},\ \forall x,\beta\in\mathbb{R},\ \forall \alpha\in[0,1),\ \forall h \leq K/a_n\,,
\end{equation*}$$ and the same relation holds also for $\widehat{G}_n^{x,h}(\alpha,\beta)$.*

Since by definition $\widehat{G}_n^{x,h}(\alpha,\beta) \leq G_n^{x,h}(\alpha,\beta)$, it suffices to prove the relation for $G_n^{x,h}$. However, this is a simple consequence of Stone’s LLT (eq:llt), that we can rewrite in terms of $S_n/a_n$ as $$\begin{equation}
 \label{eq:llt_alt}
    \forall K>0\quad \limsup_{l\to\infty}\, a_l \bigg[\; \sup_{y\in\mathbb{R},\, h' \leq K/a_l} \Big|\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_l/a_l \in y+I_{h'}\, \big) \;-\; h'\, \varphi(y) \,\Big| \; \bigg] = 0\,.
\end{equation}$$ In fact from this relation, using the triangle inequality and the fact that $\sup_{x\in\mathbb{R}} |\varphi(x)| < \infty$, it follows easily that for every $K>0$ $$\begin{equation}
 \label{eq:lem_step}
    a_l\, \ensuremath{\boldsymbol{\mathrm{P}}}\big( S_l/a_l \in y+I_{h'}\, \big) \leq \mathtt{C}\qquad \forall l\in\mathbb{N},\ \forall y\in\mathbb{R},\ \forall h' \leq K/a_l\,,
\end{equation}$$ for some positive constant $\mathtt{C}=\mathtt{C}(K)$. Now it suffices to observe that $G_n^{x,h}$ can be written as $$\begin{equation}
 \label{eq:def_G_alt}
    G^{x,h}_n(\alpha,\beta) \;=\; \ensuremath{\boldsymbol{\mathrm{P}}}\bigg( \frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_{\lfloor n(1-\alpha)\rfloor}} \in \frac{a_n}{a_{\lfloor n(1-\alpha)\rfloor}} (x - \beta)+ I_{\frac{h\,a_n}{a_{\lfloor n(1-\alpha)\rfloor}}} \bigg)\,,
\end{equation}$$ so that we can apply (eq:lem_step) with $l=\lfloor n(1-\alpha) \rfloor$ and analogous substitutions.

### First step

In the first intermediate equivalence we pass from the domain $D_1^{x+h}$ to $D_{1-\varepsilon}^{x+h}$, that is we are going to show that $$\begin{equation*}
    \int_{D_1^{x+h}} \text{\rm d}\mu_n\; \widehat{G}^{x,h}_n  \;\overset{\star}{\sim}\; \int_{D_{1-\varepsilon}^{x+h}} \text{\rm d}\mu_n\; \widehat{G}^{x,h}_n \,.
\end{equation*}$$ This means by definition that for every $K>0$ $$\begin{equation}
\label{eq:step1_alt}
    \limsup_{\varepsilon\to 0} \limsup_{n\to\infty}\, R_n^\varepsilon= 0 \,,
\end{equation}$$ where $R_n^\varepsilon:= \sup_{\{x\in\mathbb{R}^+, \; h\leq K/a_n\}} r_n^\varepsilon(x,h)$ and $$\begin{equation*}
    r_n^\varepsilon(x,h) := a_n \int_{[1-\varepsilon,1)\times[0,x+h)} \text{\rm d}\mu_n(\alpha,\beta)\; \widehat{G}^{x,h}_n (\alpha,\beta)\,.
\end{equation*}$$

Applying Lemma 6 and enlarging the domain of integration, we get $$\begin{equation}
 \label{eq:intermed}
\begin{split}
    R_n^\varepsilon&\leq \mathtt{C}\,a_n \int_{[1-\varepsilon,1)\times[0,\infty)} \text{\rm d}\mu_n(\alpha,\beta)\; \frac{1}{a_{\lfloor(1-\alpha)n\rfloor}} \\
    &= \mathtt{C}\,a_n \sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1} \Bigg[ \frac{1}{b^{-1}(n)} \, \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_k = m \big) \Bigg] \frac{1}{a_{n-m}} \\
    &= \mathtt{C}\, \frac{a_n}{b^{-1}(n)} \sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1} \frac{u(m)}{a_{n-m}}\,,
\end{split}
\end{equation}$$ where in the second line we have applied the definition (eq:def_mun) of $\mu_n$, and in the third line we have introduced $u(m) := \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}(T_k=m)$, which is the mass function of the renewal measure associated to the ladder epochs process $\{T_k\}$. In the proof of Proposition 5 we have encountered the asymptotic behavior of the distribution function $G(n):=\sum_{m=1}^n u(m)$, see (eq:ren_meas). The corresponding local asymptotic behavior for $u(m)$ follows since the sequence $u(m)$ is decreasing in $m$ (this is a simple consequence of the Duality Lemma (eq:comb_id1), see also [9, Th.4]): hence $$\begin{equation*}
    u(m) \sim \frac{1}{\pi} \, \frac{1}{m\ensuremath{\boldsymbol{\mathrm{P}}}(T_1 > m)} \sim \frac{1}{\sqrt{2\pi}} \,\frac{b^{-1}(m)}{m} \qquad (m\to\infty)\,,
\end{equation*}$$ having used (eq:rel_stable). It follows that $u(m) \leq C_1\, b^{-1}(m) /m$ for every $m$, for some positive constant $C_1$. Recalling that $b^{-1}(\cdot)$ is increasing, from (eq:intermed) we get $$\begin{align*}
    R_n^\varepsilon& \;\leq\;  \mathtt{C}\,C_1 \frac{a_n}{b^{-1}(n)} \sum_{m=\lfloor(1-\varepsilon)n\rfloor}^{n-1} \frac{b^{-1}(m)}{m\,a_{n-m}}\\
    &\;\leq\; \mathtt{C}C_1\, \frac{a_n}{\lfloor(1-\varepsilon)n\rfloor} \sum_{k=1}^{\lfloor\varepsilon n\rfloor} \frac{1}{a_k} \;\leq\; \mathtt{C}C_1C_2 \,\frac{\varepsilon}{1-\varepsilon}\,\frac{a_n}{a_{\lfloor\varepsilon n\rfloor}}  \,,
\end{align*}$$ for some positive constant $C_2$: in the last inequality we have used (eq:RV_asymp), since $a_n \in R_{1/2}$. Now from (eq:RV_unif_conv) we have that $a_n/a_{\lfloor\varepsilon n\rfloor} \to 1/\sqrt{\varepsilon}$ as $n\to\infty$, hence $$\begin{equation*}
    \limsup_{n\to\infty}\, R_n^\varepsilon\leq C\, \frac{\sqrt{\varepsilon}}{1-\varepsilon}\,,
\end{equation*}$$ with $C:=\mathtt{C}C_1 C_2$, and (eq:step1_alt) follows.

### Second step

Now we show that we can restrict the domain from $D_{1-\varepsilon}^{x+h}$ to $D_{1-\varepsilon}^{x}$: $$\begin{equation*}
    \int_{D_{1-\varepsilon}^{x+h}} \text{\rm d}\mu_n\; \widehat{G}^{x,h}_n  \;\overset{\star}{\sim}\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\; \widehat{G}^{x,h}_n \;=\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\; G^{x,h}_n \,,
\end{equation*}$$ where the equality simply follows from the fact that by definition (see (eq:def_Ghat) and (eq:def_Gn)) $$\begin{equation*}
    \widehat{G}^{x,h}_n(\alpha,\beta) = G^{x,h}_n(\alpha,\beta) \qquad \text{for } \beta\leq x\,.
\end{equation*}$$ We have to show that for every $K>0$ $$\begin{equation}
\label{eq:step2_alt}
    \limsup_{\varepsilon\to 0} \,\limsup_{n\to\infty}\, Q_n^\varepsilon= 0\,,
\end{equation}$$ where $Q_n^\varepsilon:= \sup_{\{x\in\mathbb{R}^+, \; h\leq K/a_n\}} q_n^\varepsilon(x,h)$ and $$\begin{equation*}
    q_n^\varepsilon(x,h) := a_n \int_{[0,1-\varepsilon)\times[x,x+h)} \text{\rm d}\mu_n(\alpha,\beta)\; \widehat{G}^{x,h}_n (\alpha,\beta)\,.
\end{equation*}$$

From Lemma 6 and from the fact that $a_n$ is increasing we easily get $$\begin{equation*}
    q_n^\varepsilon(x,h) \leq \mathtt{C}\; \frac{a_n}{a_{\lfloor\varepsilon n\rfloor}} \; \mu_n \big( [0,1-\varepsilon)\times[x,x+h) \big)\,.
\end{equation*}$$ As $a_n\in R_{1/2}$, we have $a_n/a_{\lfloor\varepsilon n\rfloor}\to 1/\sqrt{\varepsilon}$ as $n\to\infty$ by (eq:RV_unif_conv), hence for fixed $\varepsilon>0$ we can find a positive constant $C_1=C_1(\varepsilon)$ such that for all $n\in\mathbb{N}$ $$\begin{equation*}
    q_n^\varepsilon(x,h) \leq \mathtt{C}\, C_1 \; \mu_n \big( [0,1-\varepsilon)\times[x,x+h) \big)\,.
\end{equation*}$$ However the term in the r.h.s. can be easily estimated: using the definition (eq:def_mun) of $\mu_n$, for $h\leq K/a_n$ we get $$\begin{align*}
    &\mu_n \big( [0,1-\varepsilon)\times[x,x+h) \big) \;=\; \frac{1}{b^{-1}(n)} \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( T_k < (1-\varepsilon)n,\, H_k \in [a_n x, a_n x + a_n h) \big) \\
    &\qquad \;\leq\; \frac{1}{b^{-1}(n)} \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}\big( H_k \in [a_n x, a_n x + K) \big) \;\leq\; \frac{1}{b^{-1}(n)}\; \sup_{z\in\mathbb{R}^+} U\big( [z,z+K) \big)\,,
\end{align*}$$ where $U(\text{\rm d}x) := \sum_{k=0}^\infty \ensuremath{\boldsymbol{\mathrm{P}}}(H_k \in \text{\rm d}x)$ is the renewal measure associated to the ladder heights process $\{H_k\}$, that we have already encountered in the proof of Theorem 4. Notice that $$\begin{equation*}
    \forall K>0 \qquad \sup_{z\in\mathbb{R}^+} U \big( [z,z+K)\big) =: C_2 < \infty \,,
\end{equation*}$$ which holds whenever $\{H_k\}$ is a transient random walk, cf. [10, Th.1 in §VI.10]. Thus for every fixed $\varepsilon> 0$ $$\begin{equation*}
    Q_n^\varepsilon= \sup_{x\in\mathbb{R}^+,\, h\leq K/a_n} q_n^\varepsilon(x,h) \;\leq\; \mathtt{C}C_1 C_2\, \frac{1}{b^{-1}(n)} \;\to\; 0 \qquad (n\to\infty)\,,
\end{equation*}$$ and (eq:step2_alt) follows.

### Third step

This is the central step: we prove that $$\begin{equation*}
    \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\; G^{x,h}_n \;\overset{\star}{\sim}\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\; {\ensuremath{\mathcal G}} ^{x,h}\,,
\end{equation*}$$ that is for every $K>0$ $$\begin{equation}
\label{eq:step3_alt}
    \limsup_{\varepsilon\to 0} \, \limsup_{n\to\infty} \, \sup_{x\in\mathbb{R}^+,\, h\leq K/a_n} a_n\,\Bigg| \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, G^{x,h}_n \;-\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\, {\ensuremath{\mathcal G}} ^{x,h} \Bigg| = 0\,.
\end{equation}$$

By the triangle inequality $$\begin{equation}
\label{eq:int1}
\begin{split}
    &a_n\,\Bigg| \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, G^{x,h}_n \;-\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\, {\ensuremath{\mathcal G}} ^{x,h} \Bigg| \\
    &\qquad \leq\; a_n\,\int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, \big| G^{x,h}_n - {\ensuremath{\mathcal G}} ^{x,h} \big| \;+\; a_n\,\Bigg| \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, {\ensuremath{\mathcal G}} ^{x,h} \;-\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\, {\ensuremath{\mathcal G}} ^{x,h} \Bigg|\,,
\end{split}
\end{equation}$$ and we study separately the two terms in the r.h.s. above.

#### First term

With a rough estimate we have $$\begin{equation}
 \label{eq:int1.5}
\begin{split}
    &a_n\,\int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, \big| G^{x,h}_n - {\ensuremath{\mathcal G}} ^{x,h} \big|\\
    &\qquad \leq\; \bigg[ \sup_{n\in\mathbb{N}} \mu_n\big(D_{1}^\infty\big) \bigg] \, \Bigg( \sup_{(\alpha,\beta)\in D_{1-\varepsilon}^\infty} a_n\, \Big| G^{x,h}_n(\alpha,\beta) - {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \Big| \Bigg)\,,
\end{split}
\end{equation}$$ and notice the prefactor in the r.h.s. is bounded since $\mu_n (D_1^\infty) \to \mu (D_1^\infty)$. For the remaining term, we use the triangle inequality and the definition (eq:def_G) of ${\ensuremath{\mathcal G}} ^{x,h}$, getting $$\begin{equation}
\label{eq:int2}
\begin{split}
    &a_n\,\Big| G^{x,h}_n(\alpha,\beta) - {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \Big|\\
    &\qquad\quad \;\leq\; \bigg(\frac{a_n}{a_{\lfloor(1-\alpha)n\rfloor}}\bigg)\, a_{\lfloor(1-\alpha)n\rfloor}\, \bigg| G^{x,h}_n(\alpha,\beta) - \frac{h\,a_n}{a_{\lfloor(1-\alpha)n\rfloor}} \, \varphi\bigg(  \frac{a_n\, (x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}} \bigg)  \bigg|\\
    &\qquad\qquad\ \ +\; (h\,a_n)\, \bigg| \frac{a_n}{a_{\lfloor(1-\alpha)n\rfloor}} \, \varphi\bigg(  \frac{a_n\, (x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}} \bigg) - \frac{1}{\sqrt{1-\alpha}} \, \varphi\bigg( \frac{x-\beta}{\sqrt{1-\alpha}} \bigg) \bigg|\,.
\end{split}
\end{equation}$$

Let us look at the first term in the r.h.s. above: by the by the uniform convergence property of regularly varying sequences (eq:RV_unif_conv) we have $$\begin{equation}
 \label{eq:int3}
    \sup_{\alpha\in(0,1-\varepsilon)} \bigg| \frac{a_n}{a_{\lfloor(1-\alpha)n\rfloor}} - \frac{1}{\sqrt{1-\alpha}}\, \bigg| \to 0 \qquad (n\to\infty)\,,
\end{equation}$$ hence the prefactor is uniformly bounded. For the remaining part, from the expression (eq:def_G_alt) for $G^{x,h}_n$ it is clear that one can apply Stone’s LLT, see (eq:llt_alt), yielding $$\begin{equation*}
    \sup_{(\alpha,\beta) \in D_{1-\varepsilon}^\infty,\, x\in\mathbb{R}^+,\, h\leq K/a_n} \; a_{\lfloor(1-\alpha)n\rfloor}\, \bigg| G^{x,h}_n(\alpha,\beta) - \frac{h\,a_n}{a_{\lfloor(1-\alpha)n\rfloor}} \, \varphi\bigg(  \frac{a_n\, (x-\beta)}{a_{\lfloor(1-\alpha)n\rfloor}} \bigg)  \bigg| \;\to\;0
\end{equation*}$$ as $n\to\infty$.

For the second term in the r.h.s. of (eq:int2), notice that the prefactor $(h\, a_n)$ gives no problem since $h\leq K/a_n$ in our limit. On the other hand, it is easily seen that the absolute value is vanishing as $n\to\infty$, uniformly for $(\alpha,\beta) \in D_{1-\varepsilon}^\infty$ and for $x\in\mathbb{R}^+$: this is thanks to relation (eq:int3) and to the fact that the function $\varphi(x)$ is uniformly continuous. Coming back to equation (eq:int1.5), we have shown that $$\begin{equation}
\label{eq:int4}
    \limsup_{n\to\infty} \, \sup_{x\in\mathbb{R}^+,\,h\leq K/a_n} a_n\,\int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, \big| G^{x,h}_n - {\ensuremath{\mathcal G}} ^{x,h} \big| \;=\; 0\,.
\end{equation}$$

#### Second term

Using the definition (eq:def_G) of ${\ensuremath{\mathcal G}} ^{x,h}$, the second term in the r.h.s. of equation (eq:int1) can be written as $$\begin{equation}
\label{eq:int5}
\begin{split}
    &a_n\,\Bigg| \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, {\ensuremath{\mathcal G}} ^{x,h} \;-\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\, {\ensuremath{\mathcal G}} ^{x,h} \Bigg| \\
    &\qquad =\; (h\,a_n)\, \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n\, \Psi(\alpha, x-\beta) \;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi(\alpha, x-\beta)\; \Bigg|
\end{split}
\end{equation}$$ where we have introduced the shorthand $$\begin{equation*}
    \Psi(s, t) := \frac{1}{\sqrt{1-s}} \, \varphi\bigg( \frac{t}{\sqrt{1-s}} \bigg) \,\boldsymbol{1}_{(t\geq 0)}\,.
\end{equation*}$$

As usual, for us $(h\,a_n)\leq K$ and we can thus concentrate on the absolute value in the r.h.s. of (eq:int5). Observe that, for fixed $x\geq 0$, the function $(\alpha,\beta) \mapsto \Psi(\alpha, x-\beta)$ on the domain $D_{1-\varepsilon}^\infty$ is bounded, and continuous except on the line $\beta=x$: since $\mu_n \Rightarrow \mu$, it follows that for fixed $x$ the r.h.s. of (eq:int5) is vanishing as $n\to\infty$. However, we would like the convergence to be uniform in $x\in\mathbb{R}^+$: this stronger result holds true too, as one can verify by approximating $\Psi$ with a sequence of uniformly continuous functions (the details are carried out in Appendix 7). The net result is $$\begin{equation}
 \label{eq:int6}
    \limsup_{n\to\infty} \, \sup_{x\in\mathbb{R}^+,\,h\leq K/a_n} \, a_n\,\Bigg| \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu_n\, {\ensuremath{\mathcal G}} ^{x,h} \;-\; \int_{D_{1-\varepsilon}^x} \text{\rm d}\mu\, {\ensuremath{\mathcal G}} ^{x,h} \Bigg| \;=\; 0\,.
\end{equation}$$

Putting together relations (eq:int1), (eq:int4) and (eq:int6) it is easily seen that (eq:step3_alt) holds (even without taking the limit in $\varepsilon$), and the step is completed.

### Fourth step

We finally show that $$\begin{equation*}
    \int_{D_{1-\varepsilon}^{x}} \text{\rm d}\mu\; {\ensuremath{\mathcal G}} ^{x,h} \;\overset{\star}{\sim}\; \int_{D_{1}^x} \text{\rm d}\mu\; {\ensuremath{\mathcal G}} ^{x,h} \,,
\end{equation*}$$ that is, for every $K>0$ $$\begin{equation}
 \label{eq:step4_alt}
    \limsup_{\varepsilon\to 0}\, \limsup_{n\to\infty}\, \sup_{x\in\mathbb{R}^+,\, h\leq K/a_n} a_n \int_{[1-\varepsilon,1)\times [0,x)}  \text{\rm d}\mu (\alpha,\beta)\, {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) = 0\,.
\end{equation}$$

This is very easy: observe that $$\begin{equation*}
    {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \leq \frac{h}{\sqrt{2\pi}\, \sqrt{1-\alpha}}\,,
\end{equation*}$$ as one can check from the explicit expressions for ${\ensuremath{\mathcal G}} ^{x,h}$ (eq:def_G) and $\varphi(x)$ (eq:clt). Hence $$\begin{equation*}
    a_n \int_{[1-\varepsilon,1)\times [0,x)}  \text{\rm d}\mu (\alpha,\beta)\, {\ensuremath{\mathcal G}} ^{x,h}(\alpha,\beta) \;\leq\; \frac{(h a_n)}{\sqrt{2\pi}} \int_{[1-\varepsilon,1)\times [0,\infty)}  \text{\rm d}\mu (\alpha,\beta) \frac{1}{\sqrt{1-\alpha}} \,,
\end{equation*}$$ and (eq:step4_alt) follows, because the function $$\begin{equation*}
    \big\{ (\alpha,\beta) \mapsto (1-\alpha)^{-1/2} \big\} \in {\ensuremath{\mathbb L}} ^1\big( D_1^\infty,\,\text{\rm d}\mu \big)\,,
\end{equation*}$$ as on can easily verify. This completes the proof of Theorem 1.

## An elementary fact

We prove the claim stated in the proof of Proposition 5, in a slightly more general context. Namely, let $\mu_n,\,\mu$ be finite measures on the domain $D:=[0,1)\times[0,\infty)$, with $\mu(\partial D)=0$. Assume that $\mu_n(D) \to \mu(D)$ as $n\to\infty$, and that $$\begin{equation}
 \label{eq:claim1}
    \liminf_{n\to\infty} \mu_n \big( (a_1,a_2] \times (b_1,b_2] \big) \;\geq\; \mu \big( (a_1,a_2] \times (b_1,b_2] \big)\,,
\end{equation}$$ for all $0<a_1<a_2<1$, $0<b_1<b_2<\infty$. What we are going to show is that $$\begin{equation}
 \label{eq:claim2}
    \exists\ \lim_{n\to\infty} \mu_n \big( (a_1,a_2] \times (b_1,b_2] \big) \;=\; \mu \big( (a_1,a_2] \times (b_1,b_2] \big)\,,
\end{equation}$$ for all $0<a_1<a_2<1$, $0<b_1<b_2<\infty$, and this implies that $\mu_n \Rightarrow \mu$.

Suppose that (eq:claim2) does not hold: then for some rectangle $Q:= (x_1,x_2] \times (y_1,y_2]$ contained in the interior of $D$ and for some $\varepsilon>0$ one has $$\begin{equation}
 \label{eq:absurd}
    \limsup_{n\to\infty} \mu_n(Q) \;\geq\; \mu(Q) + \varepsilon\,.
\end{equation}$$ We introduce for $\eta \in (0,1/2)$ the rectangle $W:=(\eta,1-\eta] \times (\eta, 1/\eta]$: by choosing $\eta$ sufficiently small we can assume that $W \supseteq Q$ and that $$\begin{equation}
\label{eq:app_step1}
    \mu(W) \geq \mu(D)-\varepsilon/2
\end{equation}$$ (we recall that by hypothesis $\mu(\partial D)=0$). The rectangle $W$ can be easily written as a *disjoint* union $$\begin{equation*}
    W = Q \cup \mathop{\mathrm{\bigcup}}_{i=1}^4 Q_i\,,
\end{equation*}$$ where the rectangles $Q_i$ (whose exact definition however is immaterial) are defined by $$\begin{eqnarray*}
    &Q_1 := (\eta,1-\eta]\times(\eta,y_1] \qquad &Q_2 := (\eta, x_1] \times (y_1,y_2]\\
    &Q_3 := (x_2, 1-\eta] \times (y_1,y_2] \qquad &Q_4 := (\eta,1-\eta]\times(y_2,1/\eta]\,.
\end{eqnarray*}$$ Now, on the one hand we have $$\begin{equation*}
    \limsup_{n\to\infty} \mu_n(W) \;\leq\; \limsup_{n\to\infty} \mu_n(D) \;=\; \mu(D)\,,
\end{equation*}$$ but on the other hand $$\begin{align*}
    &\limsup_{n\to\infty} \mu_n(W) \;=\; \limsup_{n\to\infty} \mu_n\bigg(Q \cup \mathop{\mathrm{\bigcup}}_{i=1}^4 Q_i \bigg) \;\geq\; \limsup_{n\to\infty} \mu_n(Q) + \liminf_{n\to\infty} \mu_n\bigg(\mathop{\mathrm{\bigcup}}_{i=1}^4 Q_i \bigg) \\
    &\qquad \overset{\eqref{eq:absurd}}{\geq} \mu(Q) + \varepsilon+ \sum_{i=1}^4 \liminf_{n\to\infty} \mu_n( Q_i) \;\overset{\eqref{eq:claim1}}{\geq} \mu(Q) + \varepsilon+ \sum_{i=1}^4 \mu(Q_i) \;=\; \varepsilon+ \mu(W) \\
    &\qquad \overset{\eqref{eq:app_step1}}{\geq} \mu(D) + \varepsilon/2\,,
\end{align*}$$ which evidently is absurd, hence (eq:claim2) holds true.

## An integral

We are going to give a more direct proof of relation (eq:conj): substituting the explicit expressions for $\varphi(x)$, $\varphi^+(x)$, $\mu$ given in equations (eq:clt), (eq:pos_clt), (eq:def_mu) and performing an elementary change of variable, we can rewrite it as $$\begin{equation}
 \label{eq:conj1}
    x \, e^{-x^2/2} \;=\; \frac{x^2}{\sqrt{2\pi}} \int_0^1 \text{\rm d}w \int_0^1 \text{\rm d}z \; \frac{w}{z^{3/2}(1-z)^{1/2}} \, e^{-\frac{x^2}{2} \big[ \frac{w^2}{z} + \frac{(1-w)^2}{(1-z)} \big]}\,.
\end{equation}$$

Altough it is possible to perform explicitly the integration in the r.h.s. above, it is easier to proceed in a different way. Let $\{B_t\}$ be a standard Brownian motion and let $T_a := \inf\{t: B_t=a\}$ be its first passage time: then the law of $T_a$ is given by $$\begin{equation*}
    {\ensuremath{\mathbb P}} \big( T_a \in \text{\rm d}t \big) = g(a,t)\, \text{\rm d}t\,, \qquad g(a,t) := \frac{a}{\sqrt{2\pi}\, t^{3/2}} e^{-a^2/2t}\,.
\end{equation*}$$ By the strong Markov property, for $x>0$ and $w\in(0,1)$ we have the equality in law $T_x \sim T_{wx} + T_{(1-w)x}$ , where we mean that $T_{wx}$ and $T_{(1-w)x}$ are independent. Therefore $$\begin{equation*}
    g(x,1) = \int_0^1 \text{\rm d}z\, g\big(wx,z\big)\, g\big((1-w)x,1-z\big)\,,
\end{equation*}$$ and integrating over $w \in (0,1)$ we get $$\begin{equation}
 \label{eq:app_rel1}
    g(x,1) = \int_0^1 \text{\rm d}w \int_0^1 \text{\rm d}z\, g\big(wx,z\big)\, g\big((1-w)x,1-z\big)\,.
\end{equation}$$

Now observe that relation (eq:conj1) can be written as $$\begin{align*}
    g(x,1) &= \int_0^1 \text{\rm d}w \int_0^1 \text{\rm d}z\, \frac{1-z}{1-w}\, g\big(wx,z\big)\, g\big((1-w)x,1-z\big)\\
    &= \int_0^1 \text{\rm d}w \int_0^1 \text{\rm d}z\, \frac{z}{w}\, g\big(wx,z\big)\, g\big((1-w)x,1-z\big)\,,
\end{align*}$$ and comparing with (eq:app_rel1) we are left with showing that $$\begin{equation*}
    \int_0^1 \text{\rm d}w \int_0^1 \text{\rm d}z\, \bigg( 1- \frac{z}{w} \bigg)\, g\big(wx,z\big)\, g\big((1-w)x,1-z\big)\;=\; 0 \\
\end{equation*}$$ However, the l.h.s. above can be decomposed in $$\begin{equation*}
    \int_0^1 \text{\rm d}w \int_w^1 \text{\rm d}z\; \big( \ldots \big) \;+\; \int_0^1 \text{\rm d}w \int_0^w \text{\rm d}z\; \big( \ldots \big) \;=:\; I_1 \;+\; I_2 \,,
\end{equation*}$$ and with a change of variable one easily verifies that $I_1=-I_2$.

## A uniformity result

We are going to show that $$\begin{equation}
\label{eq:app_but}
    \limsup_{n\to\infty} \, \sup_{x\in\mathbb{R}^+} \, \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n\, \Psi(\alpha, x-\beta) \;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi(\alpha, x-\beta)\; \Bigg| \;=\; 0\,,
\end{equation}$$ where we recall that $D_a^b := [0,a) \times [0,b)$ and the function $\Psi$ is defined by $$\begin{equation*}
    \Psi(s, t) := \frac{1}{\sqrt{1-s}} \, \varphi\bigg( \frac{t}{\sqrt{1-s}} \bigg) \,\boldsymbol{1}_{(t\geq 0)}\,.
\end{equation*}$$

Let us consider the fixed domain $T:=[0,1-\varepsilon]\times \mathbb{R}$. Here the function $\Psi$ is bounded, $\|\Psi\|_{\infty,T} = 1/\sqrt{2\pi\varepsilon}$, and continuous except on the line $t=0$. We can easily build a family of approximations $\{\Psi_\delta\}$ of $\Psi$ that are bounded and uniformly continuous on the whole $T$, setting for $\delta>0$ $$\begin{equation*}
    \Psi_\delta(s,t) := \begin{cases}
\Psi(s,t) & t \geq 0\\
\Psi(s,0)\cdot (1+t/\delta) & t \in [-\delta, 0]\\
0 & t \leq -\delta
\end{cases} \,.
\end{equation*}$$ Notice that $\|\Psi_\delta\|_{\infty,T} = \|\Psi\|_{\infty,T}$, and that for $(s,t)\in T$ $$\begin{equation}
 \label{eq:app_int}
    \big|\Psi(s,t) - \Psi_\delta(s,t)\big| \leq \|\Psi\|_{\infty,T} \, \boldsymbol{1}_{[-\delta, 0]}(t)\,.
\end{equation}$$

Let us introduce for short the notation $\Psi^x(\alpha,\beta):=\Psi (\alpha,x-\beta)$, and analogously for $\Psi_\delta$. From the triangle inequality we get $$\begin{equation}
 \label{eq:app_step2}
\begin{split}
    \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n\, \Psi^x & \;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi^x\; \Bigg| \;\leq\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n \, \big| \Psi^x - \Psi^x_\delta\big| \\
    &\;+\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu \, \big| \Psi^x - \Psi^x_\delta\big| \;+\; \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n\, \Psi^x_\delta\;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi^x_\delta\; \Bigg|\,.
\end{split}
\end{equation}$$ Using relation (eq:app_int), the first two terms in the r.h.s. above can be estimated by $$\begin{equation*}
    \|\Psi\|_{\infty,T} \, \Big( \mu_n \big( [0,1-\varepsilon]\times[x,x+\delta] \big) + \mu \big( [0,1-\varepsilon]\times[x,x+\delta] \big) \Big)\,.
\end{equation*}$$ Since $\mu$ is an absolutely continuous and finite measure, its distribution function is uniformly continuous: therefore for every $\eta>0$ we can take $\delta_0$ sufficiently small so that $$\begin{equation*}
    \sup_{x\in\mathbb{R}^+}\, \mu \big( [0,1-\varepsilon]\times[x,x+\delta_0] \big) \leq \frac{\eta}{4\|\Psi\|_{\infty,T}}\,.
\end{equation*}$$ On the other hand, we know that for every $x\geq 0$ $$\begin{equation*}
    \mu_n \big( [0,1-\varepsilon]\times[x,x+\delta_0] \big) \to \mu \big( [0,1-\varepsilon]\times[x,x+\delta_0] \big) \qquad (n\to\infty)\,,
\end{equation*}$$ and this convergence is uniform for $x\in\mathbb{R}^+$, as it can be easily checked. Hence by the triangle inequality we can choose $n_0$ so large that $$\begin{equation*}
    \sup_{n\geq n_0} \, \sup_{x\in\mathbb{R}^+}\, \mu_n \big( [0,1-\varepsilon]\times[x,x+\delta_0] \big) \leq \frac{\eta}{2\|\Psi\|_{\infty,T}}\,.
\end{equation*}$$ Finally, observe that for fixed $\delta_0$ the family of functions $\{\Psi^x_{\delta_0}\}_{x\in\mathbb{R}^+}$ is equibounded and equicontinuous: since $\mu_n \Rightarrow \mu$, from a classical result [10, Cor. in §VIII.1] we have that the third term in the r.h.s. of (eq:app_step2) with $\delta=\delta_0$ is vanishing as $n\to\infty$ uniformly for $x\in\mathbb{R}^+$. Therefore we can assume that $n_0$ has been chosen so large that $$\begin{equation*}
    \sup_{n\geq n_0} \,  \sup_{x\in\mathbb{R}^+}\, \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n \, \Psi^x_{\delta_0} \;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi^x_{\delta_0}\; \Bigg| \;\leq\; \frac{\eta}{4}\,.
\end{equation*}$$

Applying the preceding bounds to equation (eq:app_step2) with $\delta=\delta_0$, we have shown that for every $\eta>0$ we can find $n_0$ such that for every $n\geq n_0$ $$\begin{equation*}
    \sup_{x\in\mathbb{R}^+}\, \Bigg| \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu_n\, \Psi^x \;-\; \int_{D_{1-\varepsilon}^\infty} \text{\rm d}\mu\, \Psi^x\; \Bigg| \;\leq\; \eta\,,
\end{equation*}$$ and equation (eq:app_but) is proved.

## Acknowledgments

I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After the submission of this paper I received reference [4] from Ron A. Doney and I would like to thank him for that. I also want to express all my gratitude to the referee for a number of important remarks that led to the improvement of several results.

## References

**[1]** L. Alili and R. A. Doney (1999), *Wiener-Hopf factorization revisited and some applications*, Stoc. Stoc. Rep. **66**, 87–102.

**[2]** N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), *Regular variation*, Cambridge University Press.

**[3]** E. Bolthausen (1976), *On a functional central limit theorem for random walks conditioned to stay positive*, Ann. Prob. **4**, No. 3, 480–485.

**[4]** A. Bryn–Jones and R. A. Doney (2004), *A functional central limit theorem for random walks conditional to stay non-negative*, M.C.S.S. report.

**[5]** R. A. Doney (1980), *Moments of ladder heights in random walks*, J. Appl. Prob. **17**, 248–252.

**[6]** R. A. Doney (1985), *Conditional Limit Theorems for Asymptotically Stable Random Walks*, Z. Wahrscheinlichkeitstheorie verw. Gebiete **70**, 351–360.

**[7]** R. A. Doney and P. E. Greenwood (1993), *On the joint distribution of ladder variables of random walks*, Prob. Theory Rel. Fields **94**, 457–472.

**[8]** R. A. Doney (1995), *Spitzer’s condition and ladder variables in random walks*, Prob. Theory Rel. Fields **101**, 577–580.

**[9]** R. A. Doney (1997), *One–sided local large deviation and renewal theorems in the case of infinite mean*, Prob. Theory Rel. Fields **107**, 451–465.

**[10]** W. Feller (1971), *An Introduction to Probability Theory and Its Applications*, vol. 2, 2nd ed., John Wiley and Sons, New York.

**[11]** B. V. Gnedenko and A. N. Kolmogorov (1954), *Limit distributions for sums of independent random variables* (Transl. by K. L. Chung), Addison-Wesley.

**[12]** P. E. Greenwood, E. Omey and J. L. Teugels (1982), *Harmonic renewal measures and bivariate domains of attraction in fluctuation theory*, J. Aust. Math. Soc., Ser. A **32**, 412–422.

**[13]** D. L. Iglehart (1974), *Functional central limit theorems for random walks conditioned to stay positive*, Ann. Prob. **2**, 608–619.

**[14]** R. W. Keener (1992), *Limit theorems for random walks conditioned to stay positive*, Ann. Probab. **20**, 801–824.

**[15]** D. Revuz and M. Yor (1994), *Continuous martingales and Brownian motion*, 3rd ed., Springer-Verlag, Berlin.

**[16]** C. Stone (1965), *A local limit theorem for nonlattice multi-dimensional distribution functions*, Ann. Math. Stat. $\boldsymbol{36}$, 546–551.

**[17]** C. Stone (1967), *On local and ratio limit theorems*, in *Proc. Fifth Berkeley Symposium Math. Stat. Prob.* (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.
