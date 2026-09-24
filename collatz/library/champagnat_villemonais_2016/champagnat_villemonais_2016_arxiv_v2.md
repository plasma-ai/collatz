# Exponential convergence to quasi-stationary distribution and $Q$-process

Nicolas Champagnat  Denis Villemonais

## Abstract

For general, almost surely absorbed Markov processes, we obtain necessary and sufficient conditions for exponential convergence to a unique quasi-stationary distribution in the total variation norm. These conditions also ensure the existence and exponential ergodicity of the $Q$-process (the process conditioned to never be absorbed). We apply these results to one-dimensional birth and death processes with catastrophes, multi-dimensional birth and death processes, infinite-dimensional population models with Brownian mutations and neutron transport dynamics absorbed at the boundary of a bounded domain.

Keywords: process with absorption; quasi-stationary distribution; $Q$-process; Dobrushin’s ergodicity coefficient; uniform mixing property; birth and death process; neutron transport process.

2010 Mathematics Subject Classification. Primary: 60J25; 37A25; 60B10; 60F99. Secondary: 60J80; 60G10; 92D25.

## 1 Introduction

Let $(\Omega,({\cal F}_{t})_{t\geq 0},(X_{t})_{t\geq 0},(P_{t})_{t\geq 0},(\mathbb{P}_{x})_{x\in E\cup\{\partial\}})$ be a time homogeneous Markov process with state space $E\cup\{\partial\}$ [31, Definition III.1.1], where $(E,{\cal E})$ is a measurable space and $\partial\not\in E$. We recall that $\mathbb{P}_{x}(X_{0}=x)=1$, $P_{t}$ is the transition function of the process satisfying the usual measurability assumptions and Chapman-Kolmogorov equation. The family $(P_{t})_{t\geq 0}$ defines a semi-group of operators on the set ${\cal B}(E\cup\{\partial\})$ of bounded Borel functions on $E\cup\partial$ endowed with the uniform norm. We will also denote by $p(x;t,dy)$ its transition kernel, i.e. $P_{t}f(x)=\int_{E\cup\{\partial\}}f(y)p(x;t,dy)$ for all $f\in{\cal B}(E\cup\{\partial\})$. For all probability measure $\mu$ on $E\cup\{\partial\}$, we will use the notation

$$\mathbb{P}_{\mu}(\cdot):=\int_{E\cup\{\partial\}}\mathbb{P}_{x}(\cdot)\mu(dx).$$

We shall denote by $\mathbb{E}_{x}$ (resp. $\mathbb{E}_{\mu}$) the expectation corresponding to $\mathbb{P}_{x}$ (resp. $\mathbb{P}_{\mu}$).

We consider a Markov processes absorbed at $\partial$. More precisely, we assume that $X_{s}=\partial$ implies $X_{t}=\partial$ for all $t\geq s$. This implies that

$$\tau_{\partial}:=\inf\{t\geq 0,X_{t}=\partial\}$$

is a stopping time. We also assume that $\tau_{\partial}<\infty$ $\mathbb{P}_{x}$-a.s. for all $x\in E$ and for all $t\geq 0$ and $\forall x\in E$, $\mathbb{P}_{x}(t<\tau_{\partial})>0$.

Our first goal is to prove that Assumption (A) below is a necessary and sufficient criterion for the existence of a unique quasi-limiting distribution $\alpha$ on $E$ for the process $(X_{t},t\geq 0)$, i.e. a probability measure $\alpha$ such that for all probability measure $\mu$ on $E$ and all $A\in{\cal E}$,

$$\lim_{t\rightarrow+\infty}\mathbb{P}_{\mu}(X_{t}\in A\mid t<\tau_{\partial})=\alpha(A), \tag{1.1}$$

where, in addition, the convergence is exponential and uniform with respect to $\mu$ and $A$. In particular, $\alpha$ is also the unique *quasi-stationary distribution* [28], i.e. the unique probability measure $\alpha$ such that $\mathbb{P}_{\alpha}(X_{t}\in\cdot\mid t<\tau_{\partial})=\alpha(\cdot)$ for all $t\geq 0$.

##### Assumption (A)

There exists a probability measure $\nu$ on $E$ such that

- there exists $t_{0},c_{1}>0$ such that for all $x\in E$,

  $$\mathbb{P}_{x}(X_{t_{0}}\in\cdot\mid t_{0}<\tau_{\partial})\geq c_{1}\nu(\cdot);$$

- there exists $c_{2}>0$ such that for all $x\in E$ and $t\geq 0$,

  $$\mathbb{P}_{\nu}(t<\tau_{\partial})\geq c_{2}\mathbb{P}_{x}(t<\tau_{\partial}).$$

**Theorem 1.1.** Assumption (A) implies the existence of a probability measure $\alpha$ on $E$ such that, for any initial distribution $\mu$,

$$\left\|\mathbb{P}_{\mu}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}, \tag{1.2}$$

where $\lfloor\cdot\rfloor$ is the integer part function and $\|\cdot\|_{TV}$ is the total variation norm.

Conversely, if there is uniform exponential convergence for the total variation norm in (1.1), then Assumption (A) holds true.

Stronger versions of this theorem and of the other results presented in the introduction will be given in the next sections.

The quasi-stationary distribution describes the distribution of the process on the event of non-absorption. It is well known (see [28]) that when $\alpha$ is a quasi-stationary distribution, there exists $\lambda_{0}>0$ such that, for all $t\geq 0$,

$$\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_{0}t}. \tag{1.3}$$

The following proposition characterizes the limiting behaviour of the absorption probability for other initial distributions.

**Proposition 1.2.** There exists a non-negative function $\eta$ on $E\cup\{\partial\}$, positive on $E$ and vanishing on $\partial$, such that

$$\mu(\eta)=\lim_{t\rightarrow\infty}e^{\lambda_{0}t}\mathbb{P}_{\mu}(t<\tau_{\partial}),$$

where the convergence is uniform on the set of probability measures $\mu$ on $E$.

Our second goal is to study consequences of Assumption (A) on the behavior of the process $X$ conditioned to never be absorbed, usually referred to as the $Q$-process (see [1] in discrete time and for example [5] in continuous time).

**Theorem 1.3.** Assumption (A) implies that the family $(\mathbb{Q}_{x})_{x\in E}$ of probability measures on $\Omega$ defined by

$$\mathbb{Q}_{x}(A)=\lim_{t\rightarrow+\infty}\mathbb{P}_{x}(A\mid t<\tau_{\partial}),\ \forall A\in{\cal F}_{s},\ \forall s\geq 0,$$

is well defined and the process $(\Omega,({\cal F}_{t})_{t\geq 0},(X_{t})_{t\geq 0},(\mathbb{Q}_{x})_{x\in E})$ is an $E$-valued homogeneous Markov process. In addition, this process admits the unique invariant distribution

$$\beta(dx)=\frac{\eta(x)\alpha(dx)}{\int_{E}\eta(y)\alpha(dy)}$$

and, for any $x\in E$,

$$\left\|\mathbb{Q}_{x}(X_{t}\in\cdot)-\beta\right\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}.$$

The study of quasi-stationary distributions goes back to [38] for branching processes and [12, 33, 13] for Markov chains in finite or denumerable state spaces, satisfying irreducibility assumptions. In these works, the existence and the convergence to a quasi-stationary distribution are proved using spectral properties of the generator of the absorbed Markov process. This is also the case for most further works. For example, a extensively developed tool to study birth and death processes is based on orthogonal polynomials techniques of [23], applied to quasi-stationary distributions in [22, 6, 34]. For diffusion processes, we can refer to [30] and more recently [4, 5, 26], all based on the spectral decomposition of the generator. Most of these works only study one-dimensional processes, whose reversibility helps for the spectral decomposition. Processes in higher dimensions were studied either assuming self-adjoint generator in [5], or using abstract criteria from spectral theory like in [30, 10] (the second one in infinite dimension). Other formulations in terms of abstract spectral theoretical criteria were also studied in [24]. The reader can refer to [28, 11, 36] for introductory presentations of the topic.

Most of the previously cited works do not provide convergence results nor estimates on the speed of convergence. The articles studying these questions either assume abstract conditions which are very difficult to check in practice [33, 24], or prove exponential convergence for very weak norms [4, 5, 26].

More probabilistic methods were also developed. The older reference is based on a renewal technique [21] and proves the existence and convergence to a quasi-stationary distribution for discrete processes for which Assumption (A1) is not satisfied. More recently, one-dimensional birth and death processes with a unique quasi-stationary distribution have been shown to satisfy (1.1) with uniform convergence in total variation [27]. Convergence in total variation for processes in discrete state space satisfying strong mixing conditions was obtained in [9] using Fleming-Viot particle systems whose empirical distribution approximates conditional distributions [37]. Sufficient conditions for exponential convergence of conditioned systems in discrete time can be found in [15] with applications of discrete generation particle techniques in signal processing, statistical machine learning, and quantum physics. We also refer the reader to [16, 17, 18] for approximations techniques of non absorbed trajectories in terms of genealogical trees.

In this work, we obtain in Section 2 necessary and sufficient conditions for exponential convergence to a unique quasi-stationary distribution for general (virtually any) Markov processes (we state a stronger form of Theorem 1.1). We also obtain spectral properties of the infinitesimal generator as a corollary of our main result. Our non-spectral approach and results fundamentally differ from all the previously cited references, except [27, 9] which only focus on very specific cases. In Section 3, we show, using penalisation techniques [32], that the same conditions are sufficient to prove the existence of the $Q$-process and its exponential ergodicity, uniformly in total variation. This is the first general result showing the link between quasi-stationary distributions and $Q$-processes, since we actually prove that, for general Markov processes, the uniform exponential convergence to a quasi-stationary distribution implies the existence and ergodicity of the $Q$-process.

Section 4 is devoted to applications of the previous results to specific examples of processes. Our goal is not to obtain the most general criteria, but to show how Assumption (A) can be checked in different practical situations. We first obtain necessary and sufficient conditions for one-dimensional birth and death processes with catastrophe in Section 4.1.1. We show next how the method of the proof can be extended to treat several multi-dimensional examples in Section 4.1.2. One of these examples is infinite-dimensional (as in [10]) and assumes Brownian mutations in a continuous type space. Our last example is the neutron transport process in a bounded domain, absorbed at the boundary (Section 4.2). This example belongs to the class of piecewise-deterministic Markov processes, for which up to our knowledge no results on quasi-stationary distributions are known. In this case, the absorption rate is unbounded, in the sense that the absorption time cannot be stochastically dominated by an exponential random variable with constant parameter. Other examples of Markov processes with unbounded absorption rate can be studied thanks to Theorem 2.1. For example, the study of diffusion processes on $\mathbb{R}^{+}$ absorbed at $0$, or on $\mathbb{R}_{+}^{d}$, absorbed at $0$ or $\mathbb{R}_{+}^{d}\setminus(\mathbb{R}_{+}^{*})^{d}$ is relevant for population dynamics (see for example [4, 5]) and is studied in [8]. More generally, the great diversity of applications of the very similar probabilistic criterion for processes without absorption (see all the works building on [29]) indicates the wide range of applications and extensions of our criteria that can be expected.

The paper ends with the proof of the main results of Section 2 and 3 in Sections 5 and 6.

## 2 Existence and uniqueness of a quasi-stationary distribution

### 2.1 Assumptions

We begin with some comments on Assumption (A).

When $E$ is a Polish space, Assumption (A1) implies that $X_{t}$ comes back fast in compact sets from any initial conditions. Indeed, there exists a compact set $K$ of $E$ such that $\nu(K)>0$ and therefore, $\inf_{x\in E}\mathbb{P}_{x}(\tau_{K\cup\{\partial\}}<t_{0})>0$, where $\tau_{K\cup\{\partial\}}$ is the first hitting time of $K\cup\{\partial\}$ by $X_{t}$. When $E=(0,+\infty)$ or $\mathbb{N}$ and $\partial=0$, this is implied by the fact that the process $X$ *comes down from infinity* [4] (see Section 4.1 for the discrete case).

Assumption (A2) means that the highest non-absorption probability among all initial points in $E$ has the same order of magnitude as the non-absorption probability starting from distribution $\nu$. Note also that (A2) holds true when, for some $A\in{\cal E}$ such that $\nu(A)>0$ and some $c^{\prime}_{2}>0$,

$$\inf_{y\in A}\mathbb{P}_{y}\left(t<\tau_{\partial}\right)\geq c^{\prime}_{2}\sup_{x\in E}\mathbb{P}_{x}\left(t<\tau_{\partial}\right).$$

We now introduce the apparently weaker assumption (A’) and the stronger assumption (A”), proved to be equivalent in Theorem 2.1 below.

##### Assumption (A’)

There exists a family of probability measures $(\nu_{x_{1},x_{2}})_{x_{1},x_{2}\in E}$ on $E$ such that,

- there exists $t_{0},c_{1}>0$ such that, for all $x_{1},x_{2}\in E$,

  $$\mathbb{P}_{x_{i}}(X_{t_{0}}\in\cdot\mid t_{0}<\tau_{\partial})\geq c_{1}\nu_{x_{1},x_{2}}(\cdot)\text{ for }i=1,2;$$

- there exist a constant $c_{2}>0$ such that for all $x_{1},x_{2}\in E$ and $t\geq 0$,

  $$\mathbb{P}_{\nu_{x_{1},x_{2}}}(t<\tau_{\partial})\geq c_{2}\sup_{x\in E}\mathbb{P}_{x}(t<\tau_{\partial}).$$

##### Assumption (A”)

Assumption (A1) is satisfied and

(A$2^{\prime\prime}$)  
for any probability measure $\mu$ on $E$, the constant $c_{2}(\mu)$ defined by

$$c_{2}(\mu):=\inf_{t\geq 0,\,\rho\in{\cal M}_{1}(E)}\frac{\mathbb{P}_{\mu}(t<\tau_{\partial})}{\mathbb{P}_{\rho}(t<\tau_{\partial})}$$

is positive, where ${\cal M}_{1}(E)$ is the set of probability measures on $E$.

### 2.2 Results

The next result is a detailed version of Theorem 1.1.

**Theorem 2.1.** The following conditions (i)–(vi) are equivalent.

\(i\)  
Assumption (A).

\(ii\)  
Assumption (A’).

\(iii\)  
Assumption (A”).

\(iv\)  
There exist a probability measure $\alpha$ on $E$ and two constants $C,\gamma>0$ such that, for all initial distribution $\mu$ on $E$,

$$\left\|\mathbb{P}_{\mu}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}\leq Ce^{-\gamma t},\ \forall t\geq 0. \tag{2.1}$$

\(v\)  
There exist a probability measure $\alpha$ on $E$ and two constants $C,\gamma>0$ such that, for all $x\in E$,

$$\left\|\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}\leq Ce^{-\gamma t},\ \forall t\geq 0.$$

\(vi\)  
There exists a probability measure $\alpha$ on $E$ such that

$$\int_{0}^{\infty}\sup_{x\in E}\left\|\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}dt<\infty. \tag{2.2}$$

In this case, $\alpha$ is the unique quasi-stationary distribution for the process. In addition, if Assumption (A’) is satisfied, then (iv) holds with the explicit bound

$$\left\|\mathbb{P}_{\mu}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}. \tag{2.3}$$

This result and the others of this section are proved in Section 5.

One can expect that the constant $C$ in (iv) might depend on $\mu$ proportionally to $\|\mu-\alpha\|_{TV}$. This is indeed the case, but with a constant of proportionality depending on $c_{2}(\mu)$, defined in Assumption (A$2$”), as shown by the following result.

**Corollary 2.2.** Hypotheses (i–vi) imply that, for all probability measures $\mu_{1},\mu_{2}$ on $E$, and for all $t>0$,

$$\left\|\mathbb{P}_{\mu_{1}}(X_{t}\in\cdot\mid t<\tau_{\partial})-\mathbb{P}_{\mu_{2}}(X_{t}\in\cdot\mid t<\tau_{\partial})\right\|_{TV}\leq\frac{(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}}{c_{2}(\mu_{1})\wedge c_{2}(\mu_{2})}\|\mu_{1}-\mu_{2}\|_{TV}.$$

**Remark 1.** It immediately follows from (1.3) and (A”) that

$$e^{-\lambda_{0}t}\leq\sup_{\rho\in{\cal M}_{1}(E)}\mathbb{P}_{\rho}(t<\tau_{\partial})\leq\frac{e^{-\lambda_{0}t}}{c_{2}(\alpha)}. \tag{2.4}$$

In the proof of Theorem 2.1, we actually prove that one can take

$$c_{2}(\alpha)=\sup_{s>0}\exp\left(-\lambda_{0}s-\frac{Ce^{(\lambda_{0}-\gamma)s}}{1-e^{-\gamma s}}\right), \tag{2.5}$$

where $C$ and $\gamma$ satisfy (2.1).

**Remark 2.** In the case of Markov processes without absorption, Meyn and Tweedie [29, Chapter 16] give several equivalent criteria for the exponential ergodicity with respect to $\|\cdot\|_{TV}$, among which are unconditioned versions of (iv) and (v). The last results can be interpreted as an extension of these criteria to conditioned processes. Several differences remain.

1.  In the case without absorption, the equivalence between the unconditioned versions of criteria (iv) and (v) is obvious. In our case, the proof is not immediate.

2.  In the case without absorption, the unconditioned version of criterion (vi) can be replaced by the weaker assumption $\sup_{x\in E}\|\mathbb{P}_{x}(X_{t}\in\cdot)-\alpha\|_{TV}\rightarrow 0$ when $t\rightarrow+\infty$. Whether (vi) can be improved in such a way remains an open problem in general. However, if one assumes that there exists $c^{\prime}_{2}>0$ such that for all $t\geq 0$,

    $$\inf_{\rho\in{\cal M}_{1}(E)}\mathbb{P}_{\rho}(t<\tau_{\partial})\geq c^{\prime}_{2}\sup_{\rho\in{\cal M}_{1}(E)}\mathbb{P}_{\rho}(t<\tau_{\partial}),$$

    then one can adapt the arguments of Corollary 2.2 to prove that

    $$\sup_{x\in E}\left\|\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha(\cdot)\right\|_{TV}\xrightarrow[t\rightarrow\infty]{}0$$

    implies (i–vi).

3.  The extension to quasi-stationary distributions of criteria based on Lyapunov functions as in [29] requires a different approach because the survival probability and conditional expectations can not be expressed easily in terms of the infinitesimal generator.

4.  In the irreducible case, there is a weaker alternative to the Dobrushin-type criterion of Hypothesis (A1) known as Doeblin’s condition: there exist $\mu\in{\cal M}_{1}(E)$, $\varepsilon<1$, $t_{0},\delta>0$ such that, for all measurable set $A$ satisfying $\mu(A)>\varepsilon$,

    $$\inf_{x\in E}\mathbb{P}_{x}(X_{t_{0}}\in A)\geq\delta.$$

    It is possible to check that the conditional version of this criterion implies the existence of a probability measure $\nu\neq\mu$ such that (A1) is satisfied. Unfortunately $\nu$ is far from being explicit in this case and (A2), which must involve the measure $\nu$, is no more a tractable condition, unless one can prove directly (A$2$”) instead of (A2).

It is well known (see [28]) that when $\alpha$ is a quasi-stationary distribution, there exists $\lambda_{0}>0$ such that, for all $t\geq 0$,

$$\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_{0}t}\quad\text{and}\quad e^{\lambda_{0}t}\alpha P_{t}=\alpha. \tag{2.6}$$

The next result is a detailed version of Proposition 1.2.

**Proposition 2.3.** There exists a non-negative function $\eta$ on $E\cup\{\partial\}$, positive on $E$ and vanishing on $\partial$, defined by

$$\eta(x)=\lim_{t\rightarrow\infty}\frac{\mathbb{P}_{x}(t<\tau_{\partial})}{\mathbb{P}_{\alpha}(t<\tau_{\partial})}=\lim_{t\rightarrow+\infty}e^{\lambda_{0}t}\mathbb{P}_{x}(t<\tau_{\partial}),$$

where the convergence holds for the uniform norm on $E\cup\{\partial\}$ and $\alpha(\eta)=1$. Moreover, the function $\eta$ is bounded, belongs to the domain of the infinitesimal generator $L$ of the semi-group $(P_{t})_{t\geq 0}$ on $({\cal B}(E\cup\{\partial\}),\|\cdot\|_{\infty})$ and

$$L\eta=-\lambda_{0}\eta.$$

In the irreducible case, exponential ergodicity is known to be related to a spectral gap property (see for instance [25]). Our results imply a similar property under the assumptions (i–vi) for the infinitesimal generator $L$ of the semi-group on $({\cal B}(E\cup\{\partial\}),\|\cdot\|_{\infty})$.

**Corollary 2.4.** If $f\in{\cal B}(E\cup\{\partial\})$ is a right eigenfunction for $L$ for an eigenvalue $\lambda$, then either

1.  $\lambda=0$ and $f$ is constant,

2.  or $\lambda=-\lambda_{0}$ and $f=\alpha(f)\eta$,

3.  or $\lambda\leq-\lambda_{0}-\gamma$, $\alpha(f)=0$ and $f(\partial)=0$.

## 3 Existence and exponential ergodicity of the $Q$-process

We now study the behavior of the $Q$-process. The next result is a detailed version of Theorem 1.3.

**Theorem 3.1.** Assumption (A) implies the three following properties.

\(i\) Existence of the $Q$-process.  
There exists a family $(\mathbb{Q}_{x})_{x\in E}$ of probability measures on $\Omega$ defined by

$$\lim_{t\rightarrow+\infty}\mathbb{P}_{x}(A\mid t<\tau_{\partial})=\mathbb{Q}_{x}(A)$$

for all ${\cal F}_{s}$-measurable set $A$. The process $(\Omega,({\cal F}_{t})_{t\geq 0},(X_{t})_{t\geq 0},(\mathbb{Q}_{x})_{x\in E})$ is an $E$-valued homogeneous Markov process. In addition, if $X$ is a strong Markov process under $\mathbb{P}$, then so is $X$ under $\mathbb{Q}$.

\(ii\) Transition kernel.  
The transition kernel of the Markov process $X$ under $(\mathbb{Q}_{x})_{x\in E}$ is given by

$$\tilde{p}(x;t,dy)=e^{\lambda_{0}t}\frac{\eta(y)}{\eta(x)}p(x;t,dy).$$

In other words, for all $\varphi\in{\cal B}(E)$ and $t\geq 0$,

$$\tilde{P}_{t}\varphi(x)=\frac{e^{\lambda_{0}t}}{\eta(x)}P_{t}(\eta\varphi)(x) \tag{3.1}$$

where $(\tilde{P}_{t})_{t\geq 0}$ is the semi-group of $X$ under $\mathbb{Q}$.

\(iii\) Exponential ergodicity.  
The probability measure $\beta$ on $E$ defined by

$$\beta(dx)=\eta(x)\alpha(dx).$$

is the unique invariant distribution of $X$ under $\mathbb{Q}$. Moreover, for any initial distributions $\mu_{1},\mu_{2}$ on $E$,

$$\left\|\mathbb{Q}_{\mu_{1}}(X_{t}\in\cdot)-\mathbb{Q}_{\mu_{2}}(X_{t}\in\cdot)\right\|_{TV}\leq(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}\|\mu_{1}-\mu_{2}\|_{TV},$$

where $\mathbb{Q}_{\mu}=\int_{E}\mathbb{Q}_{x}\,\mu(dx)$.

Note that, as an immediate consequence of Theorem 2.1, the uniform exponential convergence to a quasi-stationary distribution implies points (i–iii) of Theorem 3.1.

We investigate now the characterization of the $Q$-process in term of its weak infinitesimal generator (see [19, Ch I.6]). Let us recall the definition of the bounded pointwise convergence: for all $f_{n}$, $f$ in ${\cal B}(E\cup\{\partial\})$, we say that

$$\text{b.p.-}\lim_{n\rightarrow\infty}f_{n}=f$$

if and only if $\sup_{n}\|f_{n}\|_{\infty}<\infty$ and for all $x\in E\cup\{\partial\}$, $f_{n}(x)\rightarrow f(x)$.

The weak infinitesimal generator $L^{w}$ of $(P_{t})$ is defined as

$$L^{w}f=\text{b.p.-}\lim_{h\rightarrow 0}\frac{P_{h}f-f}{h},$$

for all $f\in{\cal B}(E\cup\{\partial\})$ such that the above b.p.–limit exists and

$$\text{b.p.-}\lim_{h\rightarrow 0}P_{h}L^{w}f=L^{w}f.$$

We call weak domain and denote by ${\cal D}(L^{w})$ the set of such functions $f$. We define similarly the b.p.–limit in ${\cal B}(E)$ and the weak infinitesimal generator $\tilde{L}^{w}$ of $(\tilde{P}_{t})$ and its weak domain ${\cal D}(\tilde{L}^{w})$.

**Theorem 3.2.** Assume that (A) is satisfied. Then

$${\cal D}(\tilde{L}^{w})=\left\{f\in{\cal B}(E),\;\eta f\in{\cal D}(L^{w})\text{ and }\frac{L^{w}(\eta f)}{\eta}\text{is bounded}\right\} \tag{3.2}$$

and, for all $f\in{\cal D}(\tilde{L}^{w})$,

$$\tilde{L}^{w}f=\lambda_{0}f+\frac{L^{w}(\eta f)}{\eta}.$$

If in addition $E$ is a topological space and $\cal E$ is the Borel $\sigma$-field, and if for all open set $U\subset E$ and $x\in U$,

$$\lim_{h\rightarrow 0}p(x;h,U)=\lim_{h\rightarrow 0}P_{h}\mathds{1}_{U}(x)=1, \tag{3.3}$$

then the semi-group $(\tilde{P}_{t})$ is uniquely determined by its weak infinitesimal generator $\tilde{L}^{w}$.

Let us emphasize that (3.3) is obviously satisfied if the process $X$ is almost surely càdlàg.

**Remark 3.** One can wonder if the weak infinitesimal generator can be replaced in the previous result by the standard one. Then Hille-Yoshida Theorem would give necessary and sufficient condition for a strongly continuous contraction semi-group on a Banach space $B$ to be characterized by its standard infinitesimal generator (see for example [20, Thm 1.2.6, Prop 1.2.9]). However this is an open question that we couldn’t solve. To understand the difficulty, observe that even the strong continuity of $\tilde{P}$ cannot be easily deduced from the strong continuity of $P$: in view of (3.1), if $\eta f\in B$, we have

$$\left\|\tilde{P}_{t}f-f\right\|_{\infty}\xrightarrow[t\rightarrow 0]{}0\quad\Leftrightarrow\quad\left\|\frac{1}{\eta}\left(P_{t}(\eta f)-\eta f\right)\right\|_{\infty}\xrightarrow[t\rightarrow 0]{}0.$$

We don’t know whether the last convergence can be deduced from the strong continuity of $P$ or if counter examples exist.

## 4 Applications

This section is devoted to the application of Theorems 2.1 and 3.1 to discrete and continuous examples. Our goal is to show how Assumption (A) can be checked in different practical situations.

### 4.1 Generalized birth and death processes

Our goal is to apply our results to generalized birth and death processes. In subsection 4.1.1, we extend known criteria to one dimensional birth and death processes with catastrophe. In subsection 4.1.2, we apply a similar method to multi-dimensional and infinite dimensional birth and death processes.

#### 4.1.1 Birth and death processes with catastrophe

We consider an extension of classical birth and death processes with possible mass extinction. Our goal is to extend the recent result from [27] on the characterisation of exponential convergence to a unique quasi-stationary distribution. The existence of quasi-stationary distributions for similar processes was studied in [35].

Let $X$ be a birth and death process on $\mathbb{Z}_{+}$ with birth rates $(b_{n})_{n\geq 0}$ and death rates $(d_{n})_{n\geq 0}$ with $b_{0}=d_{0}=0$ and $b_{k},d_{k}>0$ for all $k\geq 1$. We also allow the process to jump to $0$ from any state $n\geq 1$ at rate $a_{n}\geq 0$. In particular, the jump rate from $1$ to $0$ is $a_{1}+d_{1}$. This process is absorbed in $\partial=0$.

**Theorem 4.1.** Assume that $\sup_{n\geq 1}{a_{n}}<\infty$. Conditions (i-vi) of Theorem 2.1 are equivalent to

$$S:=\sum_{k\geq 1}\frac{1}{d_{k}\alpha_{k}}\sum_{l\geq k}\alpha_{l}<\infty, \tag{4.1}$$

with $\alpha_{k}=\left(\prod_{i=1}^{k-1}b_{i}\right)/\left(\prod_{i=1}^{k}d_{i}\right).$

Moreover, there exist constants $C,\gamma>0$ such that

$$\left\|\mathbb{P}_{\mu_{1}}(X_{t}\in\cdot\mid t<\tau_{\partial})-\mathbb{P}_{\mu_{2}}(X_{t}\in\cdot\mid t<\tau_{\partial})\right\|_{TV}\leq Ce^{-\gamma t}\|\mu_{1}-\mu_{2}\|_{TV} \tag{4.2}$$

for all $\mu_{1},\mu_{2}\in\mathcal{M}_{1}(E)$ and $t\geq 0$.

The last inequality and the following corollary of Theorem 3.1 are original results, even in the simpler case of birth and death processes without catastrophes.

**Corollary 4.2.** Under the assumption that $\sup_{n\geq 1}a_{n}<\infty$ and $S<\infty$, the family $(\mathbb{Q}_{x})_{x\in E}$ of probability measures on $\Omega$ defined by

$$\lim_{t\rightarrow+\infty}\mathbb{P}_{x}(A\mid t<\tau_{\partial})=\mathbb{Q}_{x}(A),\ \forall A\in{\cal F}_{s},\ \forall s\geq 0, \tag{4.3}$$

is well defined. In addition, the process $X$ under $(\mathbb{Q}_{x})$ admits the unique invariant distribution

$$\beta(dx)=\eta(x)\alpha(dx)$$

and there exist constants $C,\gamma>0$ such that, for any $x\in E$,

$$\left\|\mathbb{Q}_{x}(X_{t}\in\cdot)-\beta\right\|_{TV}\leq Ce^{-\gamma t}. \tag{4.4}$$

**Remark 4.** In view of Point 2. in Remark 2, we actually also have the following property. Conditionally on non-extinction, $X$ converges uniformly in total variation to some probability measure $\alpha$ if and only if it satisfies (i–vi).

*Proof of Theorem 4.1.* Let $Y$ be the birth and death process on $\mathbb{Z}_{+}$ (without catastrophe) with birth and death rates $b_{n}$ and $d_{n}$ from state $n$. The process $X$ and $Y$ can be coupled such that $X_{t}=Y_{t}$, for all $t<\tau_{\partial}$ almost surely.

We recall (see [34]) that $S<\infty$ if and only if the birth and death process $Y$ comes down from infinity, in the sense that

$$\sup_{n\geq 0}\mathbb{E}_{n}(\tau^{\prime}_{\partial})<\infty,$$

where $\tau^{\prime}_{\partial}=\inf\{t\geq 0,\ Y_{t}=0\}$. More precisely, for any $z\geq 0$,

$$\sup_{n\geq z}\mathbb{E}_{n}(T^{\prime}_{z})=\sum_{k\geq z+1}\frac{1}{d_{k}\alpha_{k}}\sum_{l\geq k}\alpha_{l}<\infty, \tag{4.5}$$

where $T^{\prime}_{z}=\inf\{t\geq 0,\ Y_{t}\leq z\}$. Note that this equality remains true even when the sum is infinite.

Let us first assume that (A1) is satisfied. This will be sufficient to prove that $S<\infty$. Let $z$ be large enough so that $\nu(\{1,\ldots,z\})>0$. Then, for all $n\geq 1$,

$$\begin{aligned}\mathbb{P}_{n}(Y_{t_{0}}\leq z)&\geq\mathbb{P}_{n}(X_{t_{0}}\leq z\text{\ and\ }t_{0}\leq\tau_{\partial})\\ &\geq c_{1}\nu(\{1,\ldots,z\})\mathbb{P}_{n}(t_{0}\leq\tau_{\partial}).\end{aligned}$$

Since the jump rate of $X$ to $0$ from any state is always smaller than $\overline{q}=d_{1}+\sup_{n\geq 1}{a_{n}}$, the absorption time dominates an exponential r.v. of parameter $\overline{q}$. Thus $\mathbb{P}_{n}(t_{0}\leq\tau_{\partial})\geq e^{-\overline{q}t_{0}}$ and hence

$$\inf_{n\geq 1}\mathbb{P}_{n}(Y_{t_{0}}\leq z)\geq ce^{-\overline{q}t_{0}},$$

for some $c>0$. Defining $\theta=\inf\{n\geq 0,\ Y_{nt_{0}}\leq z\}$, we deduce from the Markov property that, for all $n\geq 1$ and $k\geq 0$,

$$\mathbb{P}_{n}(\theta>k+1\mid\theta>k)\leq\sup_{m>z}\mathbb{P}_{m}(Y_{t_{0}}\geq z)\leq 1-ce^{-\overline{q}t_{0}}.$$

Thus $\mathbb{P}_{n}(\theta>k)\leq(1-ce^{-\overline{q}t_{0}})^{k}$ and $\sup_{n\geq z}\mathbb{E}_{n}(T^{\prime}_{z})\leq\sup_{n\geq z}\mathbb{E}_{n}(t_{0}\theta)<\infty$. By (4.5), this entails $S<\infty$.

Conversely, let us assume that $S<\infty$. For all $\varepsilon>0$ there exists $z$ such that

$$\sup_{n\geq z}\mathbb{E}_{n}(T^{\prime}_{z})\leq\varepsilon.$$

Therefore, $\sup_{n\geq z}\mathbb{P}_{n}(T^{\prime}_{z}\geq 1)\leq\varepsilon$ and, applying recursively the Markov property, $\sup_{n\geq z}\mathbb{P}_{n}(T^{\prime}_{z}\geq k)\leq\varepsilon^{k}$. Then, for all $\lambda>0$, there exists $z\geq 1$ such that

$$\sup_{n\geq 1}\mathbb{E}_{n}(e^{\lambda T^{\prime}_{z}})<+\infty. \tag{4.6}$$

Fix $x_{0}\in E$ and let us check that this exponential moment implies (A2) and then (A1) with $\nu=\delta_{x_{0}}$. We choose $\lambda=1+\overline{q}$ and apply the previous construction of $z$. Defining the finite set $K=\{1,2,\ldots,z\}\cup\{x_{0}\}$ and $\tau_{K}=\inf\{t\geq 0,\,X_{t}\in K\}$, we thus have

$$A:=\sup_{x\in E}\mathbb{E}_{x}(e^{\lambda\tau_{K}\wedge\tau_{\partial}})<\infty. \tag{4.7}$$

Let us first observe that for all $y,z\in K$, $\mathbb{P}_{y}(X_{1}=z)\mathbb{P}_{z}(t<\tau_{\partial})\leq\mathbb{P}_{y}(t+1<\tau_{\partial})\leq\mathbb{P}_{y}(t<\tau_{\partial})$. Therefore, the constant $C^{-1}:=\inf_{y,z\in K}\mathbb{P}_{y}(X_{1}=z)>0$ satisfies the following inequality:

$$\sup_{x\in K}\mathbb{P}_{x}(t<\tau_{\partial})\leq C\inf_{x\in K}\mathbb{P}_{x}(t<\tau_{\partial}),\quad\forall t\geq 0. \tag{4.8}$$

Moreover, since $\lambda$ is larger than the maximum absorption rate $\overline{q}$, for $t\geq s$,

$$e^{-\lambda s}\mathbb{P}_{x_{0}}(t-s<\tau_{\partial})\leq\mathbb{P}_{x_{0}}(t-s<\tau_{\partial})\inf_{x\geq 1}\mathbb{P}_{x}(s<\tau_{\partial})\leq\mathbb{P}_{x_{0}}(t<\tau_{\partial}).$$

For all $x\in E$, we deduce from Chebyshev’s inequality and (4.7) that

$$\mathbb{P}_{x}(t<\tau_{K}\wedge\tau_{\partial})\leq Ae^{-\lambda t}.$$

Using the last three inequalities and the strong Markov property, we have

$$\begin{aligned}\mathbb{P}_{x}(t<\tau_{\partial})&=\mathbb{P}_{x}(t<\tau_{K}\wedge\tau_{\partial})+\mathbb{P}_{x}(\tau_{K}\wedge\tau_{\partial}\leq t<\tau_{\partial})\\ &\leq Ae^{-\lambda t}+\int_{0}^{t}\sup_{y\in K\cup\{\partial\}}\mathbb{P}_{y}(t-s<\tau_{\partial})\mathbb{P}_{x}(\tau_{K}\wedge\tau_{\partial}\in ds)\\ &\leq A\mathbb{P}_{x_{0}}(t<\tau_{\partial})+C\int_{0}^{t}\mathbb{P}_{x_{0}}(t-s<\tau_{\partial})\mathbb{P}_{x}(\tau_{K}\wedge\tau_{\partial}\in ds)\\ &\leq A\mathbb{P}_{x_{0}}(t<\tau_{\partial})+C\,\mathbb{P}_{x_{0}}(t<\tau_{\partial})\int_{0}^{t}e^{\lambda s}\,\mathbb{P}_{x}(\tau_{K}\wedge\tau_{\partial}\in ds)\\ &\leq A(1+C)\mathbb{P}_{x_{0}}(t<\tau_{\partial}).\end{aligned}$$

This shows (A2) for $\nu=\delta_{x_{0}}$.

Let us now show that $(A1)$ is satisfied. We have, for all $x\in E$,

$$\begin{aligned}\mathbb{P}_{x}(\tau_{K}<t)&=\mathbb{P}_{x}(\tau_{K}<t\wedge\tau_{\partial})\geq\mathbb{P}_{x}(t<\tau_{\partial})-\mathbb{P}_{x}(t<\tau_{K}\wedge\tau_{\partial})\\ &\geq e^{-\overline{q}t}-Ae^{-\lambda t}.\end{aligned}$$

Since $\lambda>\overline{q}$, there exists $t_{0}>0$ such that

$$\inf_{x\in E}\mathbb{P}_{x}(\tau_{K}<t_{0}-1)>0.$$

But the irreducibility of $X$ and the finiteness of $K$ imply that $\inf_{y\in K}\mathbb{P}_{y}(X_{1}=x_{0})>0$, thus the Markov property entails

$$\inf_{x\in E}\mathbb{P}_{x}(X_{t_{0}}=x_{0})\geq\inf_{x\in E}\mathbb{E}_{x}[\mathds{1}_{\tau_{K}<t_{0}-1}\inf_{y\in K}\mathbb{P}_{y}(X_{1}=x_{0})e^{-q_{x_{0}}(t_{0}-1-\tau_{K})}]>0,$$

where $q_{x_{0}}=a_{x_{0}}+b_{x_{0}}+d_{x_{0}}$ is the the jump rate from state $x_{0}$, which implies (A1) for $\nu=\delta_{x_{0}}$. Finally, using Theorem 2.1, we have proved that (i–vi) holds.

In order to conclude the proof, we use Corollary 2.2 and the fact that

$$\inf_{x\in E}c_{2}(\delta_{x})\geq\inf_{x\in E}\mathbb{P}_{x}(X_{t_{0}}=x_{0})c_{2}(\delta_{x_{0}})>0.$$

This justifies the last part of Theorem 4.1.

∎

#### 4.1.2 Extensions to multi-dimensional birth and death processes

In this section, our goal is to illustrate how the previous result and proof apply in various multi-dimensional cases, using comparison arguments. We focus here on a few instructive examples in order to illustrate the tools of our method and its applicability to a wider range of models. We will consider three models of multi-specific populations, with competitive or cooperative interaction within and among species.

Our first example deals with a birth and death process in $\mathbb{Z}_{+}^{d}$, where each coordinate represent the number of individuals of distinct types (or in different geographical patches). We will assume that mutations (or migration) from each type (or patch) to each other is possible at birth, or during the life of individuals. In this example, the absorbing state $\partial=0$ corresponds to the total extinction of the population.

We consider in our second example a cooperative birth and death process without mutation (or migration), where extinct types remain extinct forever. In this case, the absorbing states are $\partial=\mathbb{Z}_{+}^{d}\setminus\mathbb{N}^{d}$, where $\mathbb{N}=\{1,2,\ldots\}$.

Our last example shows how these techniques apply to discrete populations with continuous type space and Brownian genetical drift. Such multitype birth and death processes in continuous type space naturally arise in evolutionary biology [7] and the existence of a quasi-stationary distribution of similar processes has been studied in [10].

**Example 1 (Birth and death processes with mutation or migration).**  \
We consider a $d$-dimensional birth and death process with type-dependent individual birth and death rates $X$, where individuals compete with each others with type dependent coefficients. We denote by $\lambda_{ij}>0$ the birth rate of an individual of type $j$ from an individual of type $i$, $\mu_{i}>0$ the death rate of an individual of type $i$ and by $c_{ij}>0$ the death rate of an individual of type $i$ from competition with an individual of type $j$. More precisely, if $x\in\mathbb{Z}_{+}^{d}$, denoting by $b^{i}(x)$ (resp. $d^{i}(x)$) the birth (resp. death) rate of an individual of type $i$ in the population $x$, we have

$$\begin{cases}b^{i}(x)=\sum_{j=1}^{d}\lambda_{ji}x_{j},\\
d^{i}(x)=\mu_{i}x_{i}+\sum_{j=1}^{d}c_{ij}x_{i}x_{j}.\end{cases}$$

Note that $\partial=0$ is the only absorbing state for this process.

The process $X$ can be coupled with a birth and death process $Y$ such that $|X_{t}|\leq Y_{t}$ with birth and death rates

$$\begin{gather*}b_{n}:=nd\sup_{i,j}\lambda_{ij}\geq\sup_{x\in\mathbb{Z}_{+}^{d},\ |x|=n}\sum_{i=1}^{d}b^{i}(x) \tag{4.9}\\ d_{n}:=n\inf_{i}\mu_{i}+n^{2}\inf_{i,j}c_{ij}\leq\inf_{x\in\mathbb{Z}_{+}^{d},\ |x|=n}\sum_{i=1}^{d}d^{i}(x), \tag{4.10}\end{gather*}$$

where $|x|=x_{1}+\cdots+x_{d}$. We can check that $S$, defined in (4.1), is finite and hence one obtains (4.6) and (4.7) exactly as in the proof of Theorem 4.1. From these inequalities, the proof of (A2) and (A1) is the same as for Theorem 4.1, with $K=\{x\in E,\,|x|\leq z\}\cup\{x_{0}\}$ and $\overline{q}=\max_{i}\mu_{i}+c_{ii}<\infty$.

Hence there exists a unique quasi-stationary distribution. Moreover, conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

**Example 2 (Weak cooperative birth and death process without mutation).**  \
We consider a $d$-dimensional birth and death process with type-dependent individual birth and death rates, where individuals of the same type compete with each others and where individuals of different types cooperate with each others. Denoting by $\lambda_{i}\geq 0$ and $\mu_{i}\geq 0$ the individual birth and death rates, by $c_{ii}>0$ the intra-type individual competition rate and by $c_{ij}\geq 0$ the inter-type individual cooperation rate for any types $i\neq j$, we thus have the following multi-dimensional birth and death rates:

$$\begin{cases}b^{i}(x)=\lambda_{i}x_{i}+\sum_{j\neq i}c_{ij}x_{i}x_{j}\\
d^{i}(x)=\mu_{i}x_{i}+c_{ii}x_{i}^{2}.\end{cases}$$

This process is absorbed in $\partial=\mathbb{Z}_{+}^{d}\setminus\mathbb{N}^{d}$.

We assume that the inter-type cooperation is weak, relatively to the competition between individuals of same types. More formally, we assume that, for all $i\in\{1,\ldots,d\}$,

$$\left(1-\frac{1}{d}\right)\max_{i\neq j}\frac{c_{ij}+c_{ji}}{2}<\frac{1}{\beta} \tag{4.11}$$

where $\beta=\sum_{j=1}^{d}\frac{1}{c_{jj}}$.

We claim that there exists a unique quasi-stationary distribution and that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Indeed the same coupling argument as in the last example can be used with $b_{n}$ and $d_{n}$ defined as

$$\begin{aligned}b_{n}&:=n\max_{i\in\{1,\ldots,d\}}\lambda_{i}+n^{2}\left(1-\frac{1}{d}\right)\max_{i<j}\frac{c_{ij}+c_{ji}}{2},\\ d_{n}&:=n\min_{i\in\{1,\ldots,d\}}\mu_{i}+\frac{n^{2}}{\beta}.\end{aligned}$$

From this definition, one can check that

$$\begin{aligned}\sup_{x\in\mathbb{Z}_{+}^{d},\,|x|=n}&\sum_{i=1}^{d}b^{i}(x)\leq\max_{i\in\{1,\ldots,d\}}\lambda_{i}\sum_{i=1}^{d}x_{i}+\max_{i<j}\frac{c_{ij}+c_{ji}}{2}\sum_{i\neq j}x_{i}x_{j}\\ &\leq n\max_{i\in\{1,\ldots,d\}}\lambda_{i}+\max_{i<j}\frac{c_{ij}+c_{ji}}{2}\left(n^{2}-n^{2}\min_{y\in\mathbb{R}_{+}^{d},|y|=1}\sum_{i=1}^{d}y_{i}^{2}\right)=b_{n}\end{aligned}$$

and

$$\inf_{x\in\mathbb{Z}_{+}^{d},\,|x|=n}\sum_{i=1}^{d}d^{i}(x)\geq n\min_{i\in\{1,\ldots,d\}}\mu_{i}+n^{2}\min_{y\in\mathbb{R}_{+}^{d},|y|=1}\sum_{i=1}^{d}c_{ii}y_{i}^{2}.$$

Since the function $y\mapsto\sum_{i=1}^{d}c_{ii}y_{i}^{2}$ on $\{y\in\mathbb{R}_{+}^{d},|y|=1\}$ reaches its minimum at $(1/c_{11},\ldots,1/c_{dd})/\beta$, we have

$$\inf_{x\in\mathbb{Z}_{+}^{d},\,|x|=n}\sum_{i=1}^{d}d^{i}(x)\geq d_{n}.$$

Now we deduce from (4.11) that $b_{n}/d_{n+1}$ converges to a limit smaller than 1. Hence,

$$S^{\prime}:=\sum_{k\geq d}\frac{1}{d_{k}\alpha^{\prime}_{k}}\sum_{l\geq k}\alpha^{\prime}_{l}<\infty,$$

with $\alpha^{\prime}_{k}=\left(\prod_{i=d}^{k-1}b_{i}\right)/\left(\prod_{i=d}^{k}d_{i}\right)$. This implies that, for any $\lambda>0$, there exists $z$ such that (4.6) holds. Because of the cooperative assumption, the maximum absorption rate is given by $\overline{q}=\max_{i}\mu_{i}+c_{ii}<\infty$ and we can conclude following the proof of Theorem 4.1, as in Example 1.

**Example 3 (Infinite dimensional birth and death processes).**  \
We consider a birth and death process $X$ evolving in the set ${\cal M}$ of finite point measures on $\mathbb{T}$, where $\mathbb{T}$ is the set of individual types. We refer to [10] for a study of the existence of quasi-stationary distributions for similar processes.

If $X_{t}=\sum_{i=1}^{n}\delta_{x_{i}}$, the population at time $t$ is composed of $n$ individuals of types $x_{1},\ldots,x_{n}$. For simplicity, we assume that $\mathbb{T}$ is the unit torus of $\mathbb{R}^{d}$, $d\geq 1$, and that each individual’s type is subject to mutation during its life according to independent standard Brownian motions in $\mathbb{T}$.

We denote by $\lambda(x)>0$ the birth rate of an individual of type $x\in\mathbb{T}$, $\mu(x)>0$ its death rate and by $c(x,y)>0$ the death rate of an individual of type $x$ from competition with an individual of type $y$, where $\lambda$, $\mu$ and $c$ are continuous functions. More precisely, if $\xi=\sum_{i=1}^{n}\delta_{x_{i}}\in{\cal M}\setminus\{0\}$, denoting by $b(x_{i},\xi)$ (resp. $d(x_{i},\xi)$) the birth (resp. death) rate of an individual of type $x_{i}$ in the population $\xi$, we have

$$\begin{cases}b(x_{i},\xi)=\lambda(x_{i}),\\
d(x_{i},\xi)=\mu(x_{i})+\int_{\mathbb{T}}c(x_{i},y)d\xi(y).\end{cases}$$

This corresponds to clonal reproduction. Similarly to Example 1, we assume that the process is absorbed at $\partial=0$ (see [7] for the construction of this process).

We claim that there exists a unique quasi-stationary distribution and that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Indeed, one can check as in example 1 that there exists $t_{0}\geq 0$ such that

$$\inf_{\xi\in{\cal M}}\mathbb{P}_{\xi}(|\text{Supp }X_{t_{0}}|=1)>0.$$

Observe that for all measurable set $\Gamma\subset\mathbb{T}$,

$$\mathbb{P}_{\delta_{x}}(X_{1}=\delta_{y},\text{ with }y\in\Gamma)\geq e^{-\sup_{x\in\mathbb{T}}(b(x,\delta_{x})+d(x,\delta_{x}))}\mathbb{P}_{x}(\tilde{B}_{1}\in\Gamma),$$

where $\tilde{B}$ is a standard Brownian motion in $\mathbb{T}$. Hence, defining $\nu$ as the law of $\delta_{U}$, where $U$ is uniform on $\mathbb{T}$, there exists $c_{1}>0$ such that, for all measurable set $A\subset{\cal M}$,

$$\inf_{\xi\in{\cal M}}\mathbb{P}_{\xi}(X_{t_{0}+1}\in A)\geq c_{1}\nu(A).$$

This entails (A1) for the measure $\nu$. As in the two previous examples, (A2) follows from similar computations as in the proof of Theorem 4.1. In particular, there exists $n_{0}$ such that $\sup_{\xi\in\mathcal{M}}\mathbb{E}_{\xi}(e^{\lambda\tau_{K_{n_{0}}}\wedge\tau_{\partial}})<\infty$, where $\lambda=1+\sup_{x\in\mathbb{T}}[\mu(x)+c(x,x)]$ and

$$K_{n_{0}}=\{\xi\in\mathcal{M},\ |\text{Supp}(\xi)|\leq n_{0}\}.$$

The new difficulty is to prove (4.8). Since absorption occurs only from states with one individual, this is equivalent to: there exists a constant $C>0$ such that, for all $t\geq 0$, $x_{0}\in\mathbb{T}$,

$$\mathbb{P}_{\delta_{x_{0}}}(t<\tau_{\partial})\geq C\sup_{\xi\in K_{n_{0}}}\mathbb{P}_{\xi}(t<\tau_{\partial}). \tag{4.12}$$

If this holds, we conclude the proof as for Theorem 4.1.

To prove (4.12), let us first observe that the jump rate from any state of $K_{n_{0}}$ is uniformly bounded from above by a constant $\rho<\infty$. Hence, we can couple the process $X_{t}$ with an exponential r.v. $\tau$ with parameter $\rho$ independent of the Brownian motions driving the mutations in such a way that $X$ does not jump in the time interval $[0,\tau]$. For any $x\in\mathbb{T}^{n}$ and any Brownian motion $B$ on $\mathbb{T}^{n}$ independant of $\tau$, we have

$$\mathbb{P}(x+B_{\tau\wedge 1}\in\Gamma)\leq\mathbb{P}(x+B_{\tau}\in\Gamma)+\mathbb{P}(x+B_{1}\in\Gamma)\leq C\text{Leb}(\Gamma),\quad\forall\Gamma\in\mathcal{B}(\mathbb{T}^{n}),$$

where the last inequality follows from the explicit density of $B_{\tau}$ [3, Eq. 1.0.5]. From this it is easy to deduce that there exists $C^{\prime}<\infty$ such that, for all $1\leq n\leq n_{0}$, $A\in\mathcal{B}(K_{n}\setminus K_{n-1})$ and $\xi\in K_{n}\setminus K_{n-1}$,

$$\mathbb{P}_{\xi}(X_{\tau\wedge 1}\in A)\leq C^{\prime}\mathcal{U}_{n}(A),$$

where $\mathcal{U}_{n}$ is the law of $\sum_{i=1}^{n}\delta_{U_{i}}$, where $U_{1},\ldots,U_{n}$ are i.i.d. uniform r.v. on $\mathbb{T}$. Since one also has

$$\mathbb{P}_{\delta_{x_{0}}}(X_{1}\in A)\geq\mathbb{P}_{\delta_{x_{0}}}(|\text{Supp}(X_{1/2})|=n,\,X_{1}\in A)\geq C^{\prime\prime}\mathcal{U}_{n}(A),\quad\forall A\in\mathcal{B}(K_{n}\setminus K_{n-1})$$

for a constant $C^{\prime\prime}$ independent of $A$, we have proved that

$$\mathbb{P}_{\delta_{x_{0}}}(X_{1}\in A)\geq C\sup_{\xi\in K_{n}\setminus K_{n-1}}\mathbb{P}_{\xi}(X_{\tau\wedge 1}\in A),\quad\forall A\in\mathcal{B}(K_{n}\setminus K_{n-1})$$

for a constant $C$ independent of $A$ and $n\leq n_{0}$. We can now prove (4.12): for all fixed $\xi\in K_{n}\setminus K_{n-1}$,

$$\begin{aligned}\mathbb{P}_{\delta_{x_{0}}}(t+1<\tau_{\partial})&\geq\int_{K_{n}\setminus K_{n-1}}\mathbb{P}_{\zeta}(t<\tau_{\partial})\mathbb{P}_{\delta_{x_{0}}}(X_{1}\in d\zeta)\\ &\geq C\int_{K_{n}\setminus K_{n-1}}\mathbb{P}_{\zeta}(t<\tau_{\partial})\mathbb{P}_{\xi}(X_{\tau\wedge 1}\in d\zeta)\\ &=C\mathbb{P}_{\xi}(\tau\wedge 1+t<\tau_{\partial})\geq C\mathbb{P}_{\xi}(t+1<\tau_{\partial}).\end{aligned}$$

### 4.2 Absorbed neutron transport process

The propagation of neutrons in fissible media is typically modeled by neutron transport systems, where the trajectory of the particle is composed of straight exponential paths between random changes of directions [14, 39]. An important problem to design nuclear devices is the so-called shielding structure, aiming to protect humans from ionizing particles. It is in particular crucial to compute the probability that a neutron exits the shielding structure $D$ before its absorption by the medium [2]. This question is of course related to the quasi-stationary behavior of neutron tranport, where absorption corresponds to the exit of a neutron from $D$.

We consider a piecewise-deterministic process of neutron transport with constant velocity. Let $D$ be an open connected bounded domain of $\mathbb{R}^{2}$, let $S^{2}$ be the unit sphere of $\mathbb{R}^{2}$ and $\sigma(du)$ be the uniform probability measure on $S^{2}$. We consider the Markov process $(X_{t},V_{t})_{t\geq 0}$ in $D\times S^{2}$ constructed as follows: $X_{t}=\int_{0}^{t}V_{s}\,ds$ and the velocity $V_{t}\in S^{2}$ is a pure jump Markov process, with constant jump rate $\lambda>0$ and uniform jump probability distribution $\sigma$. In other words, $V_{t}$ jumps to i.i.d. uniform values in $S^{2}$ at the jump times of a Poisson process. At the first time where $X_{t}\not\in D$, the process immediately jumps to the cemetery point $\partial$, meaning that the process is absorbed at the boundary of $D$. An example of path of the process $(X,V)$ is shown in Fig. 1. For all $x\in D$ and $u\in S^{2}$, we denote by $\mathbb{P}_{x,u}$ (resp. $\mathbb{E}_{x,u}$) the distribution of $(X,V)$ conditionned on $(X_{0},V_{0})=(x,u)$ (resp. the expectation with respect to $\mathbb{P}_{x,u}$).

**Figure 1:** A sample path of the neutron transport process $(X,V)$. The times $J_{1}<J_{2}<\ldots$ are the successive jump times of $V$.

**Remark 5.** The assumptions of contant velocity, uniform jump distribution, uniform jump rates and on the dimension of the process can be relaxed but we restrict here to the simplest case to illustrate how conditions (A1) and (A2) can be checked. In particular, it is easy to extend our results to variants of the process where, for instance, the jump measure for $V$ may depend on the state of the process, provided this measure is absolutely continuous w.r.t. $\sigma$ with density uniformly bounded from above and below.

We denote by $\partial D$ the boundary of the domain $D$, $\text{diam}(D)$ its diameter, and for all $A\subset\mathbb{R}^{2}$ and $x\in\mathbb{R}^{2}$, by $d(x,A)$ the distance of $x$ to the set $A$: $d(x,A)=\inf_{y\in A}|x-y|$. We also denote by $B(x,r)$ the open ball of $\mathbb{R}^{2}$ centered at $x$ with radius $r$. We assume that the domain $D$ is connected and smooth enough, in the following sense.

##### Assumption (B)

We assume that there exists $\varepsilon>0$ such that

- $D_{\varepsilon}:=\{x\in D:d(x,\partial D)>\varepsilon\}$ is non-empty and connected;

- there exists $0<s_{\varepsilon}<t_{\varepsilon}$ and $\underline{\sigma}>0$ such that, for all $x\in D\setminus D_{\varepsilon}$, there exists $K_{x}\subset S^{2}$ measurable such that $\sigma(K_{x})\geq\underline{\sigma}$ and for all $u\in K_{x}$, $x+su\in D_{\varepsilon}$ for all $s\in[s_{\varepsilon},t_{\varepsilon}]$ and $x+su\not\in\partial D$ for all $s\in[0,s_{\varepsilon}]$.

As illustrated by Fig. 2, assumption (B2) means that, for all $x\in D\setminus D_{\varepsilon}$, the set

$$L_{x}:=\left\{y\in\mathbb{R}^{2}:|y-x|\in[s_{\varepsilon},t_{\varepsilon}]\text{\ and\ }\frac{y-x}{|y-x|}\in K_{x}\right\}$$

is included in $D_{\varepsilon}$ and has Lebesgue measure larger than $\frac{\underline{\sigma}}{2}(t_{\varepsilon}^{2}-s_{\varepsilon}^{2})>0$.

**Figure 2:** The sets $K_{x}$ and $L_{x}$ of Assumption (B2).

These assumptions are true for example if $\partial D$ is a $C^{2}$ connected compact manifold, since then the so-called interior sphere condition entails the existence of a cone $K_{x}$ satisfying (B2) provided $\varepsilon$ is small enough compared to the maximum curvature of the manifold.

**Theorem 4.3.** Assumption (B) implies (i–vi) in Theorem 2.1.

*Proof.* In all the proof, we will make use of the following notation: for all $k\geq 1$, let $J_{k}$ be the $k$-th jump time of $V_{t}$ (the absorption time is not considered as a jump, so $J_{k+1}=\infty$ if $J_{k}<\infty$ and $X_{t}$ hits $\partial D$ after $J_{k}$ and before the $(k+1)$-th jump of $V_{t}$).

Let us first prove (A1). The following properties are easy consequences of the boundedness of $D$ and Assumption (B).

**Lemma 4.4.**

\(i\)  
There exists $n\geq 1$ and $x_{1},\ldots,x_{n}\in D_{\varepsilon}$ such that $D_{\varepsilon}\subset\bigcup_{i=1}^{n}B(x_{i},\varepsilon/16)$.

\(ii\)  
For all $x,y\in D_{\varepsilon}$, there exists $m\leq n$ and $i_{1},\ldots,i_{m}$ distinct in $\{1,\ldots,n\}$ such that $x\in B(x_{i_{1}},\varepsilon/16)$, $y\in B(x_{i_{m}},\varepsilon/16)$ and for all $1\leq j\leq m-1$, $B(x_{i_{j}},\varepsilon/16)\cap B(x_{i_{j+1}},\varepsilon/16)\not=\emptyset$.

The next lemma is proved just after the current proof.

**Lemma 4.5.** For all $x\in D$, $u\in S^{2}$ and $t>0$ such that $d(x,\partial D)>t$, the law of $(X_{t},V_{t})$ under $\mathbb{P}_{x,u}$ satisfies

$$\mathbb{P}_{x,u}(X_{t}\in dz,\,V_{t}\in dv)\geq\frac{\lambda^{2}e^{-\lambda t}}{4\pi t}\,\frac{(t-|z-x|)^{2}}{t+|z-x|}\mathds{1}_{z\in B(x,t)}\Lambda(dz)\sigma(dv),$$

where $\Lambda$ is Lebesgue’s measure on $\mathbb{R}^{2}$.

This lemma has the following immediate consequence. Fix $i\not=j$ in $\{1,\ldots,n\}$ such that $B(x_{i},\varepsilon/16)\cap B(x_{j},\varepsilon/16)\not=\emptyset$. Then, for all $x\in B(x_{i},\varepsilon/16)$ and $u\in S^{2}$,

$$\mathbb{P}_{x,u}(X_{\varepsilon/2}\in dz,\,V_{\varepsilon/2}\in dv)\geq C_{\varepsilon}\mathds{1}_{B(x_{j},\varepsilon/8)\cup B(x_{i},\varepsilon/8)}(z)\Lambda(dz)\,\sigma(dv),$$

for a constant $C_{\varepsilon}>0$ independent of $x$, $i$ and $j$.

Combining this result with Lemma 4.4, one easily deduces that for all $x\in D_{\varepsilon}$, $u\in S^{2}$ and $m\geq n$,

$$\mathbb{P}_{x,u}(X_{m\varepsilon/2}\in dz,\,V_{m\varepsilon/2}\in dv)\geq C_{\varepsilon}c^{m-1}_{\varepsilon}\mathds{1}_{D_{\varepsilon}}(z)\Lambda(dz)\,\sigma(dv),$$

where $c_{\varepsilon}=C_{\varepsilon}\Lambda(B(\varepsilon/16))=C_{\varepsilon}\pi\varepsilon^{2}/256$. Proceeding similarly, but with a first time step of length in $[\varepsilon/2,\varepsilon)$, we can also deduce from Lemma 4.5 that, for all $t\geq n\varepsilon/2$,

$$\mathbb{P}_{x,u}(X_{t}\in dz,\,V_{t}\in dv)\geq C^{\prime}_{\varepsilon}c^{\lfloor 2t/\varepsilon\rfloor-1}_{\varepsilon}\mathds{1}_{D_{\varepsilon}}(z)\Lambda(dz)\,\sigma(dv) \tag{4.13}$$

for a contant $C^{\prime}_{\varepsilon}>0$.

This entails (A1) with $\nu$ the uniform probability measure on $D_{\varepsilon}\times S^{2}$ and any $t_{0}\geq n\varepsilon/2$, but only for initial conditions in $D_{\varepsilon}\times S^{2}$.

Now, assume that $x\in D\setminus D_{\varepsilon}$ and $u\in S^{2}$. Let

$$s=\inf\{t\geq 0:x+tu\in D_{\varepsilon}\cup\partial D\}.$$

If $x+su\in\partial D_{\varepsilon}$, then $\mathbb{P}_{x,u}(X_{s}\in\partial D_{\varepsilon})\geq e^{-\lambda s}\geq e^{-\lambda\,\text{diam}(D)}$, and thus, combining this with (4.13), for all $t>n\varepsilon/2$,

$$\mathbb{P}_{x,u}(X_{s+t}\in dz,\,V_{s+t}\in dv\mid s+t<\tau_{\partial})\geq\mathbb{P}_{x,u}(X_{s+t}\in dz,\,V_{s+t}\in dv)\\
\geq e^{-\lambda\,\text{diam}(D)}C^{\prime}_{\varepsilon}c^{\lfloor 2t/\varepsilon\rfloor-1}_{\varepsilon}\mathds{1}_{D_{\varepsilon}}(z)\Lambda(dz)\,\sigma(dv).$$

If $x+su\in\partial D$,

$$\begin{aligned}\mathbb{P}_{x,u}(X_{t_{\varepsilon}}\in D_{\varepsilon},\,t_{\varepsilon}<\tau_{\partial})&\geq\mathbb{P}(J_{1}<s\wedge(t_{\varepsilon}-s_{\varepsilon}),\,V_{J_{1}}\in K_{x+uJ_{1}},\,J_{2}>t_{\varepsilon})\\ &\geq\underline{\sigma}e^{-\lambda t_{\varepsilon}}\mathbb{P}(J_{1}<s\wedge(t_{\varepsilon}-s_{\varepsilon})).\end{aligned}$$

Hence (4.13) entails, for all $t\geq n\varepsilon/2$ such that $t+t_{\varepsilon}\geq s$,

$$\mathbb{P}_{x,u}(X_{t_{\varepsilon}+t}\in dz,\,V_{t_{\varepsilon}+t}\in dv\mid t_{\varepsilon}+t<\tau_{\partial})\\
\begin{aligned} &\geq\frac{\mathbb{P}_{x,u}(X_{t_{\varepsilon}}\in D_{\varepsilon},\,t_{\varepsilon}<\tau_{\partial},\,X_{t_{\varepsilon}+t}\in dz,\,V_{t_{\varepsilon}+t}\in dv)}{\mathbb{P}_{x,u}(t+t_{\varepsilon}<\tau_{\partial})}\\
&\geq\frac{\mathbb{P}(J_{1}<s\wedge(t_{\varepsilon}-s_{\varepsilon}))}{\mathbb{P}(J_{1}<s)}\underline{\sigma}e^{-\lambda t_{\varepsilon}}c^{\lfloor 2t/\varepsilon\rfloor+1}_{\varepsilon}\mathds{1}_{D_{\varepsilon}}(z)\Lambda(dz)\,\sigma(dv).\end{aligned}$$

Since $t_{\varepsilon}\leq\text{diam}(D)$, we have for all $0<s\leq\text{diam}(D)$

$$\frac{\mathbb{P}(J_{1}<s\wedge(t_{\varepsilon}-s_{\varepsilon}))}{\mathbb{P}(J_{1}<s)}\geq\frac{1-e^{-\lambda(t_{\varepsilon}-s_{\varepsilon})}}{1-e^{-\lambda\,\text{diam}(D)}}>0.$$

Hence, we have proved (A1) with $\nu$ the uniform probability measure on $D_{\varepsilon}\times S^{2}$ and $t_{0}=\frac{n\varepsilon}{2}+\text{diam}(D)$.

Now we come to the proof of (A2). This can be done in two steps: first, we prove that for all $x\in D$ and $u\in S^{2}$,

$$\mathbb{P}_{x,u}(J_{4}<\infty,\,X_{J_{4}}\in dz)\leq C\mathds{1}_{D}(z)\Lambda(dz) \tag{4.14}$$

for some constant $C$ independent of $x$ and $u$; second

$$\mathbb{P}_{\nu}(J_{1}<\infty,\,X_{J_{1}}\in dz)\geq c\mathds{1}_{D}(z)\Lambda(dz) \tag{4.15}$$

for some constant $c>0$.

Since for all $k\geq 1$, conditionally on $\{J_{k}<\infty\}$, $V_{J_{k}}$ is uniformly distributed on $S^{2}$ and independent of $X_{J_{k}}$, this is enough to conclude as follows: by (4.14) and the inequality $J_{4}\leq 4\,\text{diam}(D)$ a.s. on $\tau_{\partial}>t$, for all $t\geq 4\,\text{diam}(D)$,

$$\begin{aligned}\mathbb{P}_{x,u}(t<\tau_{\partial})&\leq\mathbb{E}_{x,u}[\mathbb{P}_{X_{J_{4}},V_{J_{4}}}(t-4\,\text{diam}(D)<\tau_{\partial})]\\ &\leq C\iint_{D}\int_{S^{2}}\mathbb{P}_{z,v}(t-4\,\text{diam}(D)<\tau_{\partial})\sigma(dv)\Lambda(dz).\end{aligned}$$

Similarly, (4.15) entails that, for all $t\geq\text{diam}(D)$,

$$\mathbb{P}_{\nu}(t<\tau_{\partial})\geq c\iint_{D}\int_{S^{2}}\mathbb{P}_{z,v}(t<\tau_{\partial})\sigma(dv)\Lambda(dz),$$

and thus, for all $t\geq 5\,\text{diam}(D)$,

$$\mathbb{P}_{x,u}(t<\tau_{\partial})\leq\frac{C}{c}\mathbb{P}_{\nu}(t-4\,\text{diam}(D)<\tau_{\partial}).$$

Now, it follows from (A1) that $\mathbb{P}_{\nu}((X_{t_{0}},V_{t_{0}})\in\cdot)\geq c_{1}\mathbb{P}_{\nu}(t_{0}<\tau_{\partial})\nu(\cdot)$ and thus

$$\begin{aligned}\mathbb{P}_{\nu}(t-4\,\text{diam}(D)+t_{0}<\tau_{\partial})&=\mathbb{E}_{\nu}[\mathbb{P}_{X_{t_{0}},V_{t_{0}}}(t-4\,\text{diam}(D)<\tau_{\partial})]\\ &\geq c_{1}\mathbb{P}_{\nu}(t-4\,\text{diam}(D)<\tau_{\partial}).\end{aligned}$$

Iterating this inequality as needed completes the proof of (A2).

So it only remains to prove (4.14) and (4.15). We start with (4.14). We denote by $(\hat{X}_{t},\hat{V}_{t})_{t\geq 0}$ the neutron transport process in $\hat{D}=\mathbb{R}^{2}$, coupled with $(X,V)$ such that $\hat{X}_{t}=X_{t}$ and $\hat{V}_{t}=V_{t}$ for all $t<\tau_{\partial}$. We denote by $\hat{J}_{1}<\hat{J}_{2}<\ldots$ the jumping times of $\hat{V}$. It is clear that $\hat{J}_{k}=J_{k}$ for all $k\geq 1$ such that $J_{k}<\infty$.

Now, $\hat{X}_{\hat{J}_{4}}=Y_{1}+Y_{2}+Y_{3}+Y_{4}$, where the r.v. $Y_{1},\ldots,Y_{4}$ are independent, $Y_{1}=x+uZ$, where $Z$ is an exponential r.v. of parameter $\lambda$, and $Y_{2},Y_{3},Y_{4}$ are all distributed as $VZ$, where $V$ is uniform on $S^{2}$ and independent of $Z$. Using the change of variable from polar to Cartesian coordinates, one checks that $VZ$ has density $g(z)=\frac{\lambda e^{-\lambda|z|}}{2\pi|z|}$ w.r.t. $\Lambda(dz)$, so that $g\in L^{3/2}(\mathbb{R}^{2})$. Applying twice Young’s inequality, one has $g*g*g\in L^{\infty}(\mathbb{R}^{2})$. Hence, for all $f\in\mathcal{B}(\mathbb{R}^{2})$,

$$\mathbb{E}_{x,u}[f(X_{J_{4}});\,J_{4}<\tau_{\partial}]\leq\mathbb{E}[f(\hat{X}_{\hat{J}_{4}})]\leq\|g*g*g\|_{\infty}\iint_{\mathbb{R}^{2}}f(z)\Lambda(dz).$$

Hence (4.14) is proved.

We finally prove (4.15). For all $x,y\in\mathbb{R}^{2}$, we denote by $[x,y]$ the segment delimited by $x$ and $y$. For all $f\in\mathcal{B}(\mathbb{R}^{2})$,

$$\begin{aligned}\mathbb{E}_{\nu}[f(X_{J_{1}});\,J_{1}<\infty]&=\iint_{D_{\varepsilon}}\frac{\Lambda(dx)}{\Lambda(D_{\varepsilon})}\int_{S^{2}}\sigma(du)\int_{0}^{\infty}\mathds{1}_{[x,x+su]\subset D}\,\lambda e^{-\lambda s}f(x+su)\,ds\\ &=\iint_{D_{\varepsilon}}\frac{\Lambda(dx)}{\Lambda(D_{\varepsilon})}\iint_{D}\Lambda(dz)\mathds{1}_{[x,z]\subset D}\,\frac{\lambda e^{-\lambda|z-x|}}{2\pi|z-x|}f(z)\\ &\geq\frac{\lambda e^{-\lambda\,\text{diam}(D)}}{2\pi\text{diam}(D)\Lambda(D_{\varepsilon})}\iint_{D}\Lambda(dz)f(z)\iint_{D_{\varepsilon}}\Lambda(dx)\mathds{1}_{[x,z]\subset D}.\end{aligned}$$

Now, for all $z\in D\setminus D_{\varepsilon}$, using assumption (B2),

$$\iint_{D_{\varepsilon}}\mathds{1}_{[x,z]\subset D}\,\Lambda(dx)\geq\Lambda(L_{z})\geq\frac{\underline{\sigma}}{2}(t_{\varepsilon}^{2}-s_{\varepsilon}^{2}),$$

and for all $z\in D_{\varepsilon}$,

$$\iint_{D_{\varepsilon}}\mathds{1}_{[x,z]\subset D}\,\Lambda(dx)\geq\Lambda(D_{\varepsilon}\cap B(z,\varepsilon)).$$

Since the map $z\mapsto\Lambda(D_{\varepsilon}\cap B(z,\varepsilon))$ is continuous and positive on the compact set $\overline{D_{\varepsilon}}$, we have proved (4.15). ∎

*Proof of Lemma 4.5.* Using twice the relation: for all bounded measurable $f$, $k\geq 1$, $t\geq 0$, $x\in D$ and $u\in S^{2}$,

$$\mathbb{E}_{x,u}[f(X_{t},V_{t});J_{k}\leq t<J_{k+1}]\\
=\int_{0}^{t}ds\lambda e^{-\lambda s}\int_{S^{2}}\sigma(dv)\mathbb{E}_{x+su,v}[f(X_{t-s},V_{t-s});J_{k-1}\leq t-s<J_{k}],$$

we obtain

$$\mathbb{E}_{x,u}[f(X_{t},V_{t});J_{2}\leq t<J_{3}]=\lambda^{2}e^{-\lambda t}\\
\int_{S^{2}}\sigma(dv)\int_{S^{2}}\sigma(dw)\int_{0}^{t}ds\int_{0}^{t-s}d\theta f(x+su+\theta v+(t-s-\theta)w,w).$$

For all $x,y,z\in\mathbb{R}^{2}$, we denote by $[x,y,z]$ the triangle of $\mathbb{R}^{2}$ delimited by $x$, $y$ and $z$. Using the well-known fact that a point in $[x,y,z]$ with barycentric coordinates distributed uniformly on the simplex is distributed uniformly on $[x,y,z]$, we deduce that

$$\mathbb{E}_{x,u}[f(X_{t},V_{t});J_{2}\leq t<J_{3}]\\
=\frac{\lambda^{2}t^{2}}{2}e^{-\lambda t}\int_{S^{2}}\sigma(dv)\int_{S^{2}}\sigma(dw)\iint_{[u,v,w]}f(x+tz,w)\,\frac{\Lambda(dz)}{\Lambda([u,v,w])}.$$

Now, for all $u,v,w\in S^{2}$,

$$\Lambda([u,v,w])=\frac{1}{2}|u-w|\,|v-v^{\prime}|\leq|u-w|,$$

where $v^{\prime}$ is the orthogonal projection of $v$ on the line $(u,w)$ (see fig. 3), and where we used the fact that $|v-v^{\prime}|\leq 2$.

**Figure 3:** The triangle $[u,v,w]$ and the point $v^{\prime}$.

Moreover, for fixed $t\geq 0$, $x\in D$, $u,w\in S^{2}$,

$$\int_{S^{2}}\sigma(dv)\iint_{[u,v,w]}f(x+tz,w)\,\Lambda(dz)=\frac{1}{2\pi}\int_{0}^{2\pi}d\theta\iint_{[u,v_{\theta},w]}f(x+tz,w)\Lambda(dz)\\
\begin{aligned} &=\frac{1}{2\pi}\int_{0}^{2\pi}d\theta\iint_{B(1)}f(x+tz,w)\mathds{1}_{z\in[u,v_{\theta},w]}\Lambda(dz)\\
&=\iint_{B(1)}f(x+tz,w)\frac{\wideparen{u_{z}w_{z}}}{2\pi}\Lambda(dz),\end{aligned}$$

where $v_{\theta}=(\cos\theta,\sin\theta)\in\mathbb{R}^{2}$, $B(r)$ is the ball centered at 0 of radius $r$ of $\mathbb{R}^{2}$, $u_{z}$ (resp. $w_{z}$) is the symmetric of $u$ (resp. $w$) with respect to $z$ in $S^{2}$ (see Fig. 4) and $\wideparen{uv}$ is the length of the arc between $u$ and $v$ in $S^{2}$.

**Figure 4:** Definition of $u_{z}$, $w_{z}$, $\wideparen{u_{z}w_{z}}$, $z_{0}$, $u_{0}$ and $w_{0}$. The angle marked $\rrparenthesis$ is larger than the one marked $)$.

Fix $0<\delta<1$, and let $z_{0}$ be the farthest point in $B(\delta)$ from $\{u,w\}$ (this point is unique except when the segment $[u,w]$ between $u$ and $w$ is a diameter of $S^{2}$). We set $u_{0}=u_{z_{0}}$ and $w_{0}=w_{z_{0}}$ (see Fig. 4). Note that Thales’ theorem implies that

$$|u_{0}-w_{0}|=\frac{1-\delta}{1+\delta}|u-w|.$$

Then, for any $z\in B(\delta)$, we have $\widehat{uz_{0}w}\leq\widehat{uzw}$, where $\widehat{xyz}$ is the measure of the angle formed by the segments $[y,x]$ and $[y,z]$. Since in addition $|z_{0}-u_{0}|=|z_{0}-w_{0}|\leq 1$ and $|z-u_{z}|\wedge|z-w_{z}|\geq 1-\delta$, Thales’ theorem yields

$$\frac{|u_{z}-w_{z}|}{1-\delta}\geq|u_{0}-w_{0}|.$$

Puting everything together, we deduce that

$$\begin{aligned}\mathbb{E}_{x,u}[f(X_{t},V_{t});&J_{2}\leq t<J_{3}]\\ &\geq\frac{\lambda^{2}t^{2}}{4\pi}e^{-\lambda t}\int_{S^{2}}\sigma(dw)\iint_{B(1)}f(x+tz,w)\frac{|u_{z}-w_{z}|}{|u-w|}\Lambda(dz)\\ &\geq\frac{\lambda^{2}t^{2}}{4\pi}e^{-\lambda t}\int_{S^{2}}\sigma(dw)\iint_{B(1)}f(x+tz,w)\frac{(1-|z|)^{2}}{1+|z|}\Lambda(dz).\end{aligned}$$

This ends the proof of Lemma 4.5. ∎

## 5 Quasi-stationary distribution: proofs of the results of Section 2

This section is devoted to the proofs of Theorem 2.1 (Sections 5.1 and 5.2), Corollary 2.2 (Section 5.3), Proposition 2.3 (Section 5.4) and Corollary 2.4 (Section 5.5). In Theorem 2.1, the implications (iii)$\Rightarrow$(i)$\Rightarrow$(ii) and (iv)$\Rightarrow$(v)$\Rightarrow$(vi) are obvious so we only need to prove (ii)$\Rightarrow$(iv) and (vi)$\Rightarrow$(iii).

### 5.1 (ii) implies (iv)

Assume that $X$ satisfies Assumption (A’). We shall prove the result assuming (A1’) holds for $t_{0}=1$. The extension to any $t_{0}$ is immediate.

Step 1: control of the distribution at time 1, conditionally on non-absorption at a later time.\
Let us show that, for all $t\geq 1$ and for all $x_{1},x_{2}\in E$, there exists a probability measure $\nu^{t}_{x_{1},x_{2}}$ on $E$ such that, for all measurable set $A\subset E$,

$$\mathbb{P}_{x_{i}}\left(X_{1}\in A\mid t<\tau_{\partial}\right)\geq c_{1}c_{2}\nu^{t}_{x_{1},x_{2}}(A),\text{ for }i=1,2. \tag{5.1}$$

Fix $x_{1},x_{2}\in E$, $i\in\{1,2\}$, $t\geq 1$ and a measurable subset $A\subset E$. Using the Markov property, we have

$$\begin{aligned}\mathbb{P}_{x_{i}}\left(X_{1}\in A\text{ and }t<\tau_{\partial}\right)&=\mathbb{E}_{x_{i}}\left[\mathds{1}_{A}(X_{1})\mathbb{P}_{X_{1}}\left(t-1<\tau_{\partial}\right)\right]\\ &=\mathbb{E}_{x_{i}}\left[\mathds{1}_{A}(X_{1})\mathbb{P}_{X_{1}}\left(t-1<\tau_{\partial}\right)\mid 1<\tau_{\partial}\right]\mathbb{P}_{x_{i}}\left(1<\tau_{\partial}\right)\\ &\geq c_{1}\nu_{x_{1},x_{2}}\left(\mathds{1}_{A}(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)\mathbb{P}_{x_{i}}\left(1<\tau_{\partial}\right),\end{aligned}$$

by Assumption (A1’). Dividing both sides by $\mathbb{P}_{x_{i}}\left(t<\tau_{\partial}\right)$, we deduce that

$$\mathbb{P}_{x_{i}}\left(X_{1}\in A\mid t<\tau_{\partial}\right) \geq c_{1}\nu_{x_{1},x_{2}}\left(\mathds{1}_{A}(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)\frac{\mathbb{P}_{x_{i}}\left(1<\tau_{\partial}\right)}{\mathbb{P}_{x_{i}}\left(t<\tau_{\partial}\right)}.$$

Using again the Markov property, we have

$$\mathbb{P}_{x_{i}}\left(t<\tau_{\partial}\right)\leq\mathbb{P}_{x_{i}}\left(1<\tau_{\partial}\right)\sup_{y\in E}\mathbb{P}_{y}\left(t-1<\tau_{\partial}\right),$$

so that

$$\mathbb{P}_{x_{i}}\left(X_{1}\in A\mid t<\tau_{\partial}\right) \geq c_{1}\frac{\nu_{x_{1},x_{2}}\left(\mathds{1}_{A}(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}{\sup_{y\in E}\mathbb{P}_{y}\left(t-1<\tau_{\partial}\right)}.$$

Now Assumption (A2’) implies that the non-negative measure

$$B\mapsto\frac{\nu_{x_{1},x_{2}}\left(\mathds{1}_{B}(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}{\sup_{y\in E}\mathbb{P}_{y}\left(t-1<\tau_{\partial}\right)}$$

has a total mass greater than $c_{2}$. Therefore (5.1) holds with

$$\nu^{t}_{x_{1},x_{2}}(B)=\frac{\nu_{x_{1},x_{2}}\left(\mathds{1}_{B}(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}{\mathbb{P}_{\nu_{x_{1},x_{2}}}\left(t-1<\tau_{\partial}\right)}$$

Step 2: exponential contraction for Dirac initial distributions\
We now prove that, for all $x,y\in E$ and $T\geq 0$

$$\left\|\mathbb{P}_{x}\left(X_{T}\in\cdot\mid T<\tau_{\partial}\right)-\mathbb{P}_{y}\left(X_{T}\in\cdot\mid T<\tau_{\partial}\right)\right\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor T\rfloor}. \tag{5.2}$$

Let us define, for all $0\leq s\leq t\leq T$ the linear operator $R_{s,t}^{T}$ by

$$\begin{aligned}R_{s,t}^{T}f(x)&=\mathbb{E}_{x}(f(X_{t-s})\mid T-s<\tau_{\partial})\\ &=\mathbb{E}(f(X_{t})\mid X_{s}=x,\ T<\tau_{\partial}),\end{aligned}$$

by the Markov property. For any $T>0$, the family $(R_{s,t}^{T})_{0\leq s\leq t\leq T}$ is a Markov semi-group: we have, for all $0\leq u\leq s\leq t\leq T$ and all bounded measurable function $f$,

$$R_{u,s}^{T}(R_{s,t}^{T}f)(x)=R_{u,t}^{T}f(x).$$

This can be proved as Lemma 12.2.2 in [15] or by observing that a Markov process conditioned by an event in its tail $\sigma$-field remains Markovian (but no longer time-homogeneous).

For any $x_{1},x_{2}\in E$, we have by (5.1) that $\delta_{x_{i}}R_{s,s+1}^{T}-c_{1}c_{2}\nu^{T-s}_{x_{1},x_{2}}$ is a positive measure whose mass is $1-c_{1}c_{2}$, for $i=1,2$. We deduce that

$$\left\|\delta_{x_{1}}R_{s,s+1}^{T}-\delta_{x_{2}}R_{s,s+1}^{T}\right\|_{TV}\\
\begin{aligned} &\leq\|\delta_{x_{1}}R_{s,s+1}^{T}-c_{1}c_{2}\nu^{T-s}_{x_{1},x_{2}}\|_{TV}+\|\delta_{x_{2}}R_{s,s+1}^{T}-c_{1}c_{2}\nu^{T-s}_{x_{1},x_{2}}\|_{TV}\\
&\leq 2(1-c_{1}c_{2}).\end{aligned}$$

Let $\mu_{1},\mu_{2}$ be two mutually singular probability measures on $E$ and any $f\geq 0$, we have

$$\begin{aligned}\left\|\mu_{1}R_{s,s+1}^{T}-\mu_{2}R_{s,s+1}^{T}\right\|_{TV}&\leq\iint_{E^{2}}\left\|\delta_{x}R_{s,s+1}^{T}-\delta_{y}R_{s,s+1}^{T}\right\|_{TV}d\mu_{1}\otimes d\mu_{2}(x,y)\\ &\leq 2(1-c_{1}c_{2})=(1-c_{1}c_{2})\|\mu_{1}-\mu_{2}\|_{TV}.\end{aligned}$$

Now if $\mu_{1}$ and $\mu_{2}$ are any two different probability measures (not necessarily mutually singular), one can apply the previous result to the mutually singular probability measures $\frac{(\mu_{1}-\mu_{2})_{+}}{(\mu_{1}-\mu_{2})_{+}(E)}$ and $\frac{(\mu_{1}-\mu_{2})_{-}}{(\mu_{1}-\mu_{2})_{-}(E)}$. Then

$$\left\|\frac{(\mu_{1}-\mu_{2})_{+}}{(\mu_{1}-\mu_{2})_{+}(E)}R_{s,s+1}^{T}-\frac{(\mu_{1}-\mu_{2})_{-}}{(\mu_{1}-\mu_{2})_{-}(E)}R_{s,s+1}^{T}\right\|_{TV}\\
\leq(1-c_{1}c_{2})\left\|\frac{(\mu_{1}-\mu_{2})_{+}}{(\mu_{1}-\mu_{2})_{+}(E)}-\frac{(\mu_{1}-\mu_{2})_{-}}{(\mu_{1}-\mu_{2})_{-}(E)}\right\|_{TV}.$$

Since $\mu_{1}(E)=\mu_{2}(E)=1$, we have $(\mu_{1}-\mu_{2})_{+}(E)=(\mu_{1}-\mu_{2})_{-}(E)$. So multiplying the last inequality by $(\mu_{1}-\mu_{2})_{+}(E)$, we deduce that

$$\|(\mu_{1}-\mu_{2})_{+}R_{s,s+1}^{T}-(\mu_{1}-\mu_{2})_{-}R_{s,s+1}^{T}\|_{TV}\\
\leq(1-c_{1}c_{2})\|(\mu_{1}-\mu_{2})_{+}-(\mu_{1}-\mu_{2})_{-}\|_{TV}.$$

Since $(\mu_{1}-\mu_{2})_{+}-(\mu_{1}-\mu_{2})_{-}=\mu_{1}-\mu_{2}$, we obtain

$$\|\mu_{1}R_{s,s+1}^{T}-\mu_{2}R_{s,s+1}^{T}\|_{TV}\leq(1-c_{1}c_{2})\|\mu_{1}-\mu_{2}\|_{TV}.$$

Using the semi-group property of $(R_{s,t}^{T})_{s,t}$, we deduce that, for any $x,y\in E$,

$$\begin{aligned}\|\delta_{x}R_{0,T}^{T}-\delta_{y}R_{0,T}^{T}\|_{TV}&=\|\delta_{x}R^{T}_{0,T-1}R_{T-1,T}^{T}-\delta_{y}R_{0,T-1}^{T}R_{T-1,T}^{T}\|_{TV}\\ &\leq\left(1-c_{1}c_{2}\right)\|\delta_{x}R_{0,T-1}^{T}-\delta_{y}R_{0,T-1}^{T}\|_{TV}\\ &\leq\ \ldots\ \leq 2\left(1-c_{1}c_{2}\right)^{\lfloor T\rfloor}.\end{aligned}$$

By definition of $R_{0,T}^{T}$, this inequality immediately leads to (5.2).

Step 3: exponential contraction for general initial distributions\
We prove now that inequality (5.2) extends to any pair of initial probability measures $\mu_{1},\mu_{2}$ on $E$, that is, for all $T\geq 0$,

$$\left\|\mathbb{P}_{\mu_{1}}\left(X_{T}\in\cdot\mid T<\tau_{\partial}\right)-\mathbb{P}_{\mu_{2}}\left(X_{T}\in\cdot\mid T<\tau_{\partial}\right)\right\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor T\rfloor}. \tag{5.3}$$

Let $\mu_{1}$ be a probability measure on $E$ and $x\in E$. We have

$$\begin{aligned}&\|\mathbb{P}_{\mu_{1}}(X_{T}\in\cdot\mid T<\tau_{\partial})-\mathbb{P}_{x}(X_{T}\in\cdot\mid T<\tau_{\partial})\|_{TV}\\ &=\frac{1}{\mathbb{P}_{\mu_{1}}(T<\tau_{\partial})}\|\mathbb{P}_{\mu_{1}}(X_{T}\in\cdot)-\mathbb{P}_{\mu_{1}}(T<\tau_{\partial})\mathbb{P}_{x}(X_{T}\in\cdot\mid T<\tau_{\partial})\|_{TV}\\ &\leq\frac{1}{\mathbb{P}_{\mu_{1}}(T<\tau_{\partial})}\int_{y\in E}\|\mathbb{P}_{y}(X_{T}\in\cdot)-\mathbb{P}_{y}(T<\tau_{\partial})\mathbb{P}_{x}(X_{T}\in\cdot\mid T<\tau_{\partial})\|_{TV}d\mu_{1}(y)\\ &\leq\frac{1}{\mathbb{P}_{\mu_{1}}(T<\tau_{\partial})}\int_{y\in E}\mathbb{P}_{y}(T<\tau_{\partial})\|\mathbb{P}_{y}(X_{T}\in\cdot\mid T<\tau_{\partial})-\mathbb{P}_{x}(X_{T}\in\cdot\mid T<\tau_{\partial})\|_{TV}d\mu_{1}(y)\\ &\leq\frac{1}{\mathbb{P}_{\mu_{1}}(T<\tau_{\partial})}\int_{y\in E}\mathbb{P}_{y}(T<\tau_{\partial})2(1-c_{1}c_{2})^{\lfloor T\rfloor}d\mu_{1}(y)\\ &\leq 2(1-c_{1}c_{2})^{\lfloor T\rfloor}.\end{aligned}$$

The same computation, replacing $\delta_{x}$ by any probability measure, leads to (5.3).

Step 4: existence and uniqueness of a quasi-stationary distribution for $X$.\
Let us first prove the uniqueness of the quasi-stationary distribution. If $\alpha_{1}$ and $\alpha_{2}$ are two quasi-stationary distributions, then we have $\mathbb{P}_{\alpha_{i}}(X_{t}\in\cdot|t<\tau_{\partial})=\alpha_{i}$ for $i=1,2$ and any $t\geq 0$. Thus, we deduce from inequality (5.3) that

$$\|\alpha_{1}-\alpha_{2}\|_{TV}\leq 2(1-c_{1}c_{2})^{\lfloor t\rfloor},\ \forall t\geq 0,$$

which yields $\alpha_{1}=\alpha_{2}$.

Let us now prove the existence of a QSD. By [28, Proposition 1], this is equivalent to prove the existence of a quasi-limiting distribution for $X$. So we only need to prove that $\mathbb{P}_{x}(X_{t}\in\cdot|t<\tau_{\partial})$ converges when $t$ goes to infinity, for some $x\in E$. We have, for all $s,t\geq 0$ and $x\in E$,

$$\begin{align*}\mathbb{P}_{x}\left(X_{t+s}\in\cdot\mid t+s<\tau_{\partial}\right)&=\frac{\delta_{x}P_{t+s}}{\delta_{x}P_{t+s}\mathds{1}_{E}}=\frac{\delta_{x}P_{t}P_{s}}{\delta_{x}P_{t}P_{s}\mathds{1}_{E}}=\frac{\delta_{x}R_{0,s}^{s}P_{t}}{\delta_{x}R_{0,s}^{s}P_{t}\mathds{1}_{E}}\\ &=\mathbb{P}_{\delta_{x}R_{0,s}^{s}}\left(X_{t}\in\cdot\mid t<\tau_{\partial}\right), \tag{5.4}\end{align*}$$

where we use the identity $R_{0,s}^{s}f(x)=\frac{P_{s}f(x)}{P_{s}\mathds{1}_{E}(x)}$ for the third equality. Hence

$$\begin{aligned}\|\mathbb{P}_{x}(X_{t}\in\cdot|t<\tau_{\partial})&-\mathbb{P}_{x}(X_{t+s}\in\cdot|t+s<\tau_{\partial})\|_{TV}\\ &=\|\mathbb{P}_{x}(X_{t}\in\cdot|t<\tau_{\partial})-\mathbb{P}_{\delta_{x}R_{0,s}^{s}}(X_{t}\in\cdot|t<\tau_{\partial})\|_{TV}\\ &\leq 2\left(1-c_{1}c_{2}\right)^{\lfloor t\rfloor}\xrightarrow[s,t\rightarrow+\infty]{}0.\end{aligned}$$

In particular the sequence $(\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial}))_{t\geq 0}$ is a Cauchy sequence for the total variation norm. The space of probability measures on $E$ equipped with the total variation norm is complete, so $\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial})$ converges when $t$ goes to infinity to some probability measure $\alpha$ on $E$.

Finally Equation (2.3) follows from (5.3) with $\mu_{1}=\mu$ and $\mu_{2}=\alpha$. Therefore we have proved (iv) and the last statement of Theorem 2.1 concerning existence and uniqueness of a quasi-stationary distribution and the explicit expression for $C$ and $\gamma$.

### 5.2 (vi) implies (iii)

Assume that (2.2) holds with some probability measure $\alpha$ on $E$. Let us define

$$\varepsilon(t)=\sup_{x\in E}\left\|\mathbb{P}_{x}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha\right\|_{TV}.$$

Step 1: $\varepsilon(\cdot)$ is non-increasing and $\alpha$ is a quasi-stationary distribution\
For all $s,t\geq 0$, $x\in E$ and $A\in{\cal E}$,

$$\begin{aligned}|\mathbb{P}_{x}(X_{t+s}\in A&\mid t+s<\tau_{\partial})-\alpha(A)\\ &=\left|\frac{\mathbb{E}_{x}\left\{\mathds{1}_{t<\tau_{\partial}}\mathbb{P}_{X_{t}}(s<\tau_{\partial})\left[\mathbb{P}_{X_{t}}(X_{s}\in A\mid s<\tau_{\partial})-\alpha(A)\right]\right\}}{\mathbb{P}_{x}(t+s<\tau_{\partial})}\right|\\ &\leq\frac{\mathbb{E}_{x}\left\{\mathds{1}_{t<\tau_{\partial}}\mathbb{P}_{X_{t}}(s<\tau_{\partial})\left|\mathbb{P}_{X_{t}}(X_{s}\in A\mid s<\tau_{\partial})-\alpha(A)\right|\right\}}{\mathbb{P}_{x}(t+s<\tau_{\partial})}\\ &\leq\varepsilon(s).\end{aligned}$$

Taking the supremum over $x$ and $A$, we deduce that the function $\varepsilon(\cdot)$ is non-increasing. By (2.2), this implies that $\varepsilon(t)$ goes to $0$ when $t\rightarrow+\infty$. By Step 4 above, $\alpha$ is a quasi-stationary distribution and there exists $\lambda_{0}>0$ such $\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_{0}t}$.

Step 2: proof of (A$2^{\prime\prime}$) for $\mu=\alpha$\
We define, for all $s\geq 0$,

$$A(s)=\frac{\sup_{x\in E}\mathbb{P}_{x}(s<\tau_{\partial})}{\mathbb{P}_{\alpha}(s<\tau_{\partial}).}=e^{\lambda_{0}s}\sup_{x\in E}\mathbb{P}_{x}(s<\tau_{\partial}).$$

Our goal is to prove that $A$ is bounded. The Markov property implies, for $s\leq t$,

$$\mathbb{P}_{x}(t<\tau_{\partial})=\mathbb{P}_{x}(s<\tau_{\partial})\,\mathbb{E}\left(\mathbb{P}_{X_{s}}(t-s<\tau_{\partial})\mid s<\tau_{\partial}\right).$$

By (2.2), the total variation distance between $\alpha$ and ${\cal L}_{x}(X_{s}\mid s<\tau_{\partial})$ is smaller than $\varepsilon(s)$, so

$$\mathbb{P}_{x}(t<\tau_{\partial})\leq\mathbb{P}_{x}(s<\tau_{\partial})\,\left(\mathbb{P}_{\alpha}(t-s<\tau_{\partial})+\varepsilon(s)\sup_{y\in E}\mathbb{P}_{y}(t-s<\tau_{\partial})\right).$$

For $s\leq t$, we thus have

$$A(t)\leq A(s)\left(1+\varepsilon(s)A(t-s)\right). \tag{5.5}$$

The next lemma proves that

$$\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_{0}t}\geq c_{2}(\alpha)\sup_{x\in E}\mathbb{P}_{x}(t<\tau_{\partial}) \tag{5.6}$$

for the constant $c_{2}(\alpha)=1/\sup_{s>0}A(s)$ and concludes Step 2.

**Lemma 5.1.** A function $A:\mathbb{R}_{+}\mapsto\mathbb{R}_{+}$ satisfying (5.5) for all $s\leq t$ is bounded.

*Proof.* We introduce the non-decreasing function $\psi(t)=\sup_{0\leq s\leq t}A_{s}.$ It follows from (5.5) that, for all $s\leq u\leq t$,

$$A(u)\leq\psi(s)\left(1+\varepsilon(s)\psi(t-s)\right).$$

Since this inequality holds also for $u\leq s$, we obtain for all $s\leq t$,

$$\psi(t)\leq\psi(s)\left(1+\varepsilon(s)\psi(t-s)\right). \tag{5.7}$$

By induction, for all $N\geq 1$ and $s\geq 0$,

$$\begin{align*}\psi(Ns)&\leq\psi(s)\prod_{k=1}^{N-1}\left(1+\varepsilon(ks)\psi(s)\right)\\ &\leq\psi(s)\exp\left(\psi(s)\sum_{k=1}^{N-1}\varepsilon(ks)\right)\\ &\leq\psi(s)\exp\left(\psi(s)\sum_{k=1}^{\infty}\varepsilon(ks)\right), \tag{5.8}\end{align*}$$

where $\sum_{k=1}^{\infty}\varepsilon(ks)<\infty$ by (2.2).

Since $\psi$ is non-decreasing, it is bounded.

∎

**Remark 6.** Note that, under Assumption (v), $\varepsilon(t)\leq Ce^{-\gamma t}$. Using the fact that $\psi(s)\leq e^{\lambda_{0}s}$, we deduce from (5.8) that, for all $s>0$,

$$A(Ns)\leq\exp\left(\lambda_{0}s+\frac{Ce^{(\lambda_{0}-\gamma)s}}{1-e^{-\gamma s}}\right).$$

This justifies (2.5) in Remark 1.

Step 3: proof of (A$2^{\prime\prime}$)\
Applying Step 3 of Section 5.1 with $\mu_{1}=\rho$ and $\delta_{x}=\alpha$, we easily obtain

$$\varepsilon(t)=\sup_{\rho\in{\cal M}_{1}(E)}\left\|\mathbb{P}_{\rho}(X_{t}\in\cdot\mid t<\tau_{\partial})-\alpha\right\|_{TV}.$$

Let $\mu$ be a probability measure on $E$. For any $s\geq 0$, let us define $\mu_{s}(\cdot)=\mathbb{P}_{\mu}(X_{s}\in\cdot\mid s<\tau_{\partial})$. We have $\|\mu_{s}-\alpha\|_{TV}\leq\varepsilon(s)$ and so

$$\begin{aligned}\mathbb{P}_{\mu_{s}}(t-s<\tau_{\partial})&\geq\mathbb{P}_{\alpha}(t-s<\tau_{\partial})-\varepsilon(s)\sup_{x\in E}\mathbb{P}_{x}(t-s<\tau_{\partial})\\ &\geq e^{-\lambda_{0}(t-s)}-\frac{\varepsilon(s)}{c_{2}(\alpha)}e^{-\lambda_{0}(t-s)}\end{aligned}$$

by (5.6). Since $\varepsilon(s)$ decreases to $0$, there exists $s_{0}$ such that $\varepsilon(s_{0})/c_{2}(\alpha)=1/2$. Using the Markov property, we deduce that, for any $t\geq s_{0}$,

$$\begin{aligned}\mathbb{P}_{\mu}(t<\tau_{\partial})&=\mathbb{P}_{\mu_{s_{0}}}(t-s_{0}<\tau_{\partial})\mathbb{P}_{\mu}(s_{0}<\tau_{\partial})\\ &\geq\frac{e^{-\lambda_{0}(t-s_{0})}}{2}\mathbb{P}_{\mu}(s_{0}<\tau_{\partial}).\end{aligned}$$

Therefore, by (5.6), we have proved that

$$\mathbb{P}_{\mu}(t<\tau_{\partial})\geq c_{2}(\mu)\sup_{x\in E}\mathbb{P}_{x}(t<\tau_{\partial})$$

for

$$c_{2}(\mu)=\frac{1}{2}c_{2}(\alpha)e^{\lambda_{0}s_{0}}\mathbb{P}_{\mu}(s_{0}<\tau_{\partial})>0.$$

Step 4: construction of the measure $\nu$ in (A1)\
We define the measure $\nu$ as the infimum of the family of measures $(\delta_{x}R_{0,2t}^{2t})_{x\in E}$, as defined in the next lemma, for a fixed $t$ such that $c_{2}(\alpha)\geq 2\varepsilon(t)$. To prove $(A1)$ for $t_{0}=2t$, we only need to check that $\nu$ is a positive measure.

**Lemma 5.2.** Let $(\mu_{x})_{x\in F}$ be a family of positive measures on $E$ indexed by an arbitrary set $F$. For all $A\in{\cal E}$, we define

$$\mu(A)=\inf\left\{\sum_{i=1}^{n}\mu_{x_{i}}(B_{i})\mid n\geq 1,\,x_{1},\ldots,x_{n}\in F,\,B_{1},\ldots,B_{n}\in{\cal E}\text{ partition of }A\right\}.$$

Then $\mu$ is the largest non-negative measure on $E$ such that $\mu\leq\mu_{x}$ for all $x\in F$ and is called the infimum measure of $(\mu_{x})_{x\in F}$.

*Proof of Lemma 5.2.* Clearly $\mu(A)\geq 0$ for all $A\in{\cal E}$ and $\mu(\emptyset)=0$. Let us prove the $\sigma$-additivity. Consider disjoints measurable sets $A_{1},A_{2},\ldots$ and define $A=\cup_{k}A_{k}$. Let $B_{1},\ldots,B_{n}$ be a measurable partition of $A$. Then

$$\sum_{i=1}^{n}\mu_{x_{i}}(B_{i})=\sum_{k=1}^{\infty}\sum_{i=1}^{n}\mu_{x_{i}}(B_{i}\cap A_{k})\geq\sum_{k=1}^{\infty}\mu(A_{k}).$$

Hence $\mu(A)\geq\sum_{k=1}^{\infty}\mu(A_{k})$.

Fix $K\geq 1$ and $\epsilon>0$. For all $k\in\{1,\ldots,K\}$, let $(B_{i}^{k})_{i\in\{1,\ldots,n_{k}\}}$ be a partition of $A_{i}$ and $(x^{k}_{i})_{i\in\{1,\ldots,n_{k}\}}$ be such that

$$\mu(A_{k})\geq\sum_{i=1}^{n_{k}}\mu_{x_{i}^{k}}(B_{i}^{k})-\frac{\epsilon}{2^{k}}.$$

Then

$$\sum_{k=1}^{K}\mu(A_{k})\geq\sum_{k=1}^{K}\left(\sum_{i=1}^{n_{k}}\mu_{x_{i}^{k}}(B_{i}^{k})-\frac{\epsilon}{2^{k}}\right)\geq\mu\left(\bigcup_{k=1}^{K}A_{k}\right)-\epsilon.$$

Since, for any $x_{0}\in F$,

$$\mu(A)\leq\mu\left(\bigcup_{k=1}^{K}A_{k}\right)+\mu_{x_{0}}\left(A\setminus\bigcup_{k=1}^{K}A_{k}\right),$$

choosing $K$ large enough, $\mu(A)\leq\mu\left(\cup_{k=1}^{K}A_{k}\right)+\epsilon$. Combining this with the previous inequality, we obtain

$$\mu(A)\geq\sum_{k=1}^{\infty}\mu(A_{k})\geq\mu(A)-2\epsilon.$$

This concludes the proof that $\mu$ is a non-negative measure.

Let us now prove that $\mu$ is the largest non-negative measure on $E$ such that $\mu\leq\mu_{x}$ for all $x\in F$. Let $\hat{\mu}$ be another measure such that $\hat{\mu}\leq\mu_{x}$. Then, for all $A\in{\cal E}$ and $B_{1},\ldots,B_{n}$ a measurable partition of $A$ and $x_{1},\ldots,x_{n}\in F$,

$$\hat{\mu}(A)=\sum_{i=1}^{n}\hat{\mu}(B_{i})\leq\sum_{i=1}^{n}\mu_{x_{i}}(B_{i}).$$

Taking the infimum over $(B_{i})$ and $(x_{i})$ implies that $\hat{\mu}\leq\mu$. ∎

Let us now prove that $\nu$ is a positive measure. By (5.4), for any $x\in E$, $t\geq 0$ and $A\subset E$ measurable,

$$\begin{aligned}\delta_{x}R^{2t}_{0,2t}(A)&=\mathbb{P}_{\delta_{x}R^{t}_{0,t}}\left(X_{t}\in A|t<\tau_{\partial}\right)\\ &=\frac{\int_{E}\mathbb{P}_{y}(X_{t}\in A)\delta_{x}R^{t}_{0,t}(dy)}{\int_{E}\mathbb{P}_{y}(t<\tau_{\partial})\delta_{x}R^{t}_{0,t}(dy)}.\end{aligned}$$

By Step 2, we have

$$\delta_{x}R^{2t}_{0,2t}(A) \geq c_{2}(\alpha)e^{\lambda_{0}t}\int_{E}\mathbb{P}_{y}(X_{t}\in A)\delta_{x}R^{t}_{0,t}(dy).$$

We set $\nu_{t,x}^{+}=(\alpha-\delta_{x}R_{0,t}^{t})_{+}$. Using the inequality (between measures) $\delta_{x}R_{0,t}^{t}\geq\alpha-\nu_{t,x}^{+}$,

$$\delta_{x}R^{2t}_{0,2t}(A) \geq c_{2}(\alpha)\alpha(A)-c_{2}(\alpha)e^{\lambda_{0}t}\int_{E}\mathbb{P}_{y}(X_{t}\in A\mid t<\tau_{\partial})\mathbb{P}_{y}(t<\tau_{\partial})\nu_{t,x}^{+}(dy).$$

Since $\nu_{t,x}^{+}$ is a positive measure, Step 2 implies again

$$\begin{aligned}\delta_{x}R^{2t}_{0,2t}(A)&\geq c_{2}(\alpha)\alpha(A)-\int_{E}\mathbb{P}_{y}(X_{t}\in A\mid t<\tau_{\partial})\nu_{t,x}^{+}(dy)\\ &=c_{2}(\alpha)\alpha(A)-\int_{E}\delta_{y}R^{t}_{0,t}(A)\nu_{t,x}^{+}(dy)\\ &\geq\left(c_{2}(\alpha)-\nu_{t,x}^{+}(E)\right)\alpha(A)-\int_{E}\left(\delta_{y}R^{t}_{0,t}(A)-\alpha(A)\right)\nu_{t,x}^{+}(dy)\\ &\geq\left(c_{2}(\alpha)-\varepsilon(t)\right)\alpha(A)-\int_{E}\left(\delta_{y}R^{t}_{0,t}(A)-\alpha(A)\right)_{+}\nu_{t,x}^{+}(dy),\end{aligned}$$

where the inequality $\nu_{t,x}^{+}(E)\leq\varepsilon(t)$ follows from (2.2). Moreover $\nu_{t,x}^{+}=(\alpha-\delta_{x}R_{0,t}^{t})_{+}\leq\alpha$, therefore

$$\delta_{x}R^{2t}_{0,2t}(A) \geq\left(c_{2}(\alpha)-\varepsilon(t)\right)\alpha(A)-\int_{E}\left(\delta_{y}R^{t}_{0,t}(A)-\alpha(A)\right)_{+}\alpha(dy).$$

Hence, for all $B_{1},\ldots,B_{n}$ a measurable partition of $E$ and all $x_{1},\ldots,x_{n}\in E$,

$$\sum_{i=1}^{n}\delta_{x_{i}}R_{0,2t}^{2}t(B_{i})\geq\left(c_{2}(\alpha)-\varepsilon(t)\right)\alpha(E)-\int_{E}\sum_{i=1}^{n}\left(\delta_{y}R^{t}_{0,t}(B_{i})-\alpha(B_{i})\right)_{+}\alpha(dy).$$

Now

$$\sum_{i=1}^{n}\left(\delta_{y}R^{t}_{0,t}(B_{i})-\alpha(B_{i})\right)_{+}\leq\left\|\delta_{y}R^{t}_{0,t}(B_{i})-\alpha(B_{i})\right\|_{TV}\leq\varepsilon(t).$$

Therefore $\nu(E)\geq c_{2}(\alpha)-2\varepsilon(t)>0$.

This concludes the proof of Theorem 2.1.

### 5.3 Proof of Corollary 2.2

Assume that the hypotheses of Theorem 2.1 are satisfied and let $\mu_{1},\mu_{2}$ be two probability measures and $t\geq 0$. Without loss of generality, we assume that $\mathbb{P}_{\mu_{1}}(t<\tau_{\partial})\geq\mathbb{P}_{\mu_{2}}(t<\tau_{\partial})$ and prove that

$$\left\|\mathbb{P}_{\mu_{1}}\left(X_{t}\in\cdot\mid t<\tau_{\partial}\right)-\mathbb{P}_{\mu_{2}}\left(X_{t}\in\cdot\mid t<\tau_{\partial}\right)\right\|\leq\frac{(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}}{c_{2}(\mu_{1})}\|\mu_{1}-\mu_{2}\|_{TV}.$$

Using the relation

$$\mu_{1}P_{t}=(\mu_{1}-(\mu_{1}-\mu_{2})_{+})P_{t}+(\mu_{1}-\mu_{2})_{+}P_{t},$$

the similar one for $\mu_{2}P_{t}$ and $\mu_{1}-(\mu_{1}-\mu_{2})_{+}=\mu_{2}-(\mu_{2}-\mu_{1})_{+}$, we can write

$$\frac{\mu_{1}P_{t}}{\mu_{1}P_{t}\mathds{1}_{E}}-\frac{\mu_{2}P_{t}}{\mu_{2}P_{t}\mathds{1}_{E}}=\alpha_{1}P_{t}-\alpha_{2}P_{t}, \tag{5.9}$$

where $\alpha_{1}$ and $\alpha_{2}$ are the positive measures defined by

$$\alpha_{1}=\frac{(\mu_{1}-\mu_{2})_{+}}{\mu_{1}P_{t}\mathds{1}_{E}}$$

and

$$\alpha_{2}=\frac{(\mu_{2}-\mu_{1})_{+}}{\mu_{2}P_{t}\mathds{1}_{E}}+\left(\frac{1}{\mu_{2}P_{t}\mathds{1}_{E}}-\frac{1}{\mu_{1}P_{t}\mathds{1}_{E}}\right)\times\left(\mu_{1}-(\mu_{1}-\mu_{2})_{+}\right).$$

We immediately deduce from(5.9), that $\alpha_{1}P_{t}\mathds{1}_{E}=\alpha_{2}P_{t}\mathds{1}_{E}$, so that

$$\begin{aligned}\|\alpha_{1}P_{t}-\alpha_{2}P_{t}\|_{TV}&=\alpha_{1}P_{t}\mathds{1}_{E}\left\|\frac{\alpha_{1}}{\alpha_{1}P_{t}\mathds{1}_{E}}P_{t}-\frac{\alpha_{2}}{\alpha_{2}P_{t}\mathds{1}_{E}}P_{t}\right\|_{TV}\\ &\leq 2(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}\alpha_{1}P_{t}\mathds{1}_{E}.\end{aligned}$$

Since

$$\begin{aligned}\alpha_{1}P_{t}\mathds{1}_{E}&=\frac{(\mu_{1}-\mu_{2})_{+}P_{t}\mathds{1}_{E}}{\mu_{1}P_{t}\mathds{1}_{E}}\\ &\leq(\mu_{1}-\mu_{2})_{+}(E)\frac{\sup_{\rho\in{\cal M}_{1}(E)}\rho P_{t}\mathds{1}_{E}}{\mu_{1}P_{t}\mathds{1}_{E}}\leq\frac{\|\mu_{1}-\mu_{2}\|_{TV}}{2c_{2}(\mu_{1})}\end{aligned}$$

by definition of $c_{2}(\mu_{1})$, the proof of Corollary 2.2 is complete.

### 5.4 Proof of Proposition 2.3

Step 1: Existence of $\eta$.\
For all $x\in E$ and $t\geq 0$, we set

$$\eta_{t}(x)=\frac{\mathbb{P}_{x}(t<\tau_{\partial})}{\mathbb{P}_{\alpha}(t<\tau_{\partial})}=e^{\lambda_{0}t}\mathbb{P}_{x}(t<\tau_{\partial}).$$

By the Markov property

$$\begin{aligned}\eta_{t+s}(x)&=e^{\lambda_{0}(t+s)}\mathbb{E}_{x}\left(\mathds{1}_{t<\tau_{\partial}}\mathbb{P}_{X_{t}}(s<\tau_{\partial})\right)\\ &=\eta_{t}(x)\mathbb{E}_{x}\left(\eta_{s}(X_{t})\mid t<\tau_{\partial}\right).\end{aligned}$$

By (A$2^{\prime\prime}$), $\int_{E}\eta_{s}(y)\rho(dy)$ is uniformly bounded by $1/c_{2}(\alpha)$ in $s$ and in $\rho\in{\cal M}_{1}(E)$. Therefore, by (2.1),

$$\left|\mathbb{E}_{x}\left(\eta_{s}(X_{t})\mid t<\tau_{\partial}\right)-\alpha(\eta_{s})\right|\leq\frac{C}{c_{2}(\alpha)}e^{-\gamma t}.$$

Since, $\alpha(\eta_{s})=1$, we obtain

$$\sup_{x\in E}\left|\eta_{t+s}(x)-\eta_{t}(x)\right|\leq\frac{C}{c_{2}(\alpha)^{2}}e^{-\gamma t}.$$

That implies that $(\eta_{t})_{t\geq 0}$ is a Cauchy family for the uniform norm and hence converges uniformly to a bounded limit $\eta$. By Lebesgue’s theorem, $\alpha(\eta)=1$.

It only remains to prove that $\eta(x)>0$ for all $x\in E$. This is an immediate consequence of (A$2^{\prime\prime}$).

Step 2: Eigenfunction of the infinitesimal generator.\
We prove now that $\eta$ belongs to the domain of the infinitesimal generator $\cal L$ of the semi-group $(P_{t})_{t\geq 0}$ and that

$${\cal L}\eta=-\lambda_{0}\eta. \tag{5.10}$$

For any $h>0$, we have by the dominated convergence theorem and Step 1,

$$P_{h}\eta(x) =\mathbb{E}_{x}\left(\eta(X_{h})\right)=\lim_{t\rightarrow\infty}\frac{\mathbb{E}_{x}\left(\mathbb{P}_{X_{h}}(t<\tau_{\partial})\right)}{\mathbb{P}_{\alpha}(t<\tau_{\partial})}.$$

We have $\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_{0}h}\mathbb{P}_{\alpha}(t+h<\tau_{\partial})$. Hence, by the Markov property,

$$\begin{aligned}P_{h}\eta(x)&=\lim_{t\rightarrow\infty}e^{-\lambda_{0}h}\frac{\mathbb{P}_{x}(t+h<\tau_{\partial})}{\mathbb{P}_{\alpha}(t+h<\tau_{\partial})}\\ &=e^{-\lambda_{0}h}\eta(x).\end{aligned}$$

Since $\eta$ is uniformly bounded, it is immediate that

$$\frac{P_{h}\eta-\eta}{h}\xrightarrow[h\rightarrow 0]{\|\cdot\|_{\infty}}-\lambda_{0}\eta.$$

By definition of the infinitesimal generator, this implies that $\eta$ belongs to the domain of $\cal L$ and that (5.10) holds.

### 5.5 Proof of Corollary 2.4

Since $Lf=\lambda f$, we have $\mathbb{E}_{x}(f(X_{t}))=P_{t}f(x)=e^{\lambda t}f(x)$. When $f(\partial)\neq 0$, taking $x=\partial$, we see that $\lambda=0$ and, taking $x\not=\partial$, the left hand side converges to $f(\partial)$ and thus $f$ is constant. So let us assume that $f(\partial)=0$. By property (v),

$$\frac{P_{t}f(x)}{P_{t}\mathds{1}_{E}(x)}-\alpha(f)\xrightarrow[t\rightarrow+\infty]{}0$$

uniformly in $x\in E$ and exponentially fast. Assume first that $\alpha(f)\neq 0$, then by Proposition 2.3,

$$\frac{e^{(\lambda+\lambda_{0})t}f(x)}{\eta(x)}\xrightarrow[t\rightarrow+\infty]{}\alpha(f),\ \forall x\in E.$$

We deduce that $\lambda=-\lambda_{0}$ and $f(x)=\alpha(f)\eta(x)$ for all $x\in E\cup\{\partial\}$. Assume finally that $\alpha(f)=0$, then, using (2.4) to give a lower bound for $1/P_{t}\mathds{1}_{E}(x)$, we deduce that

$$c_{2}(\alpha)e^{(\gamma+\lambda+\lambda_{0})t}f(x)\leq\frac{e^{\gamma t}P_{t}f(x)}{P_{t}\mathds{1}_{E}(x)},\ \forall x\in E,$$

where the right hand side is bounded by property (v) of Theorem 2.1. Thus $\gamma+\lambda+\lambda_{0}\leq 0$.

## 6 $Q$-process: proofs of the results of Section 3

We first prove Theorem 3.1 in Subsection 6.1 and then Theorem 3.2 in Subsection 6.2.

### 6.1 Proof of Theorem 3.1

Step 1: existence of the $Q$-process $\mathbb{Q}_{x}$ and expression of its transition kernel. We introduce $\Gamma_{t}=\mathds{1}_{t<\tau_{\partial}}$ and define the probability measure

$$Q^{\Gamma,x}_{t}=\frac{\Gamma_{t}}{\mathbb{E}_{x}\left(\Gamma_{t}\right)}\mathbb{P}_{x},$$

so that the $Q$-process exists if and only if $Q_{t}^{\Gamma,x}$ admits a proper limit when $t\rightarrow\infty$. We have by the Markov property

$$\frac{\mathbb{E}_{x}\left(\Gamma_{t}\mid{\cal F}_{s}\right)}{\mathbb{E}_{x}\left(\Gamma_{t}\right)}=\frac{\mathds{1}_{s<\tau_{\partial}}\mathbb{P}_{X_{s}}\left(t-s<\tau_{\partial}\right)}{\mathbb{P}_{x}\left(t<\tau_{\partial}\right)}.$$

By Proposition 2.3, this is uniformly bounded and converges almost surely to

$$M_{s}:=\mathds{1}_{s<\tau_{\partial}}e^{\lambda_{0}s}\frac{\eta(X_{s})}{\eta(x)}.$$

By the dominated convergence Theorem, we obtain that

$$\mathbb{E}_{x}\left(M_{s}\right)=1.$$

By the penalisation’s theorem of Roynette, Vallois and Yor [32, Theorem 2.1], these two conditions imply that $M$ is a martingale under $\mathbb{P}_{x}$ and that $Q_{t}^{\Gamma,x}(\Lambda_{s})$ converges to $\mathbb{E}_{x}\left(M_{s}\mathds{1}_{\Lambda_{s}}\right)$ for all $\Lambda_{s}\in{\cal F}_{s}$ when $t\rightarrow\infty$. This means that $\mathbb{Q}_{x}$ is well defined and

$$\mathchoice{{\frac{d\mathbb{Q}_{x}}{d\mathbb{P}_{x}}\,\smash{\vrule height=5.55557pt,depth=2.12502pt}}_{\,{\cal F}_{s}}}{{\frac{d\mathbb{Q}_{x}}{d\mathbb{P}_{x}}\,\smash{\vrule height=3.88889pt,depth=2.12502pt}}_{\,{\cal F}_{s}}}{{\frac{d\mathbb{Q}_{x}}{d\mathbb{P}_{x}}\,\smash{\vrule height=2.77777pt,depth=1.49222pt}}_{\,{\cal F}_{s}}}{{\frac{d\mathbb{Q}_{x}}{d\mathbb{P}_{x}}\,\smash{\vrule height=2.77777pt,depth=2.07779pt}}_{\,{\cal F}_{s}}}=M_{s}.$$

In particular, the transition kernel of the $Q$-process is given by

$$\tilde{p}(x;t,dy)=e^{\lambda_{0}t}\frac{\eta(y)}{\eta(x)}p(x;t,dy).$$

Let us now prove that $(\mathbb{Q}_{x})_{x\in E}$ defines a Markov process, that is

$$\mathbb{E}_{\mathbb{Q}_{x}}\left(f(X_{t})\mid{\cal F}_{s}\right) =\mathbb{E}_{\mathbb{Q}_{x}}\left(f(X_{t})\mid X_{s}\right),$$

for all $s<t$ and all $f\in{\cal B}(E)$. One easily checks from the definition of the conditional expectation that

$$M_{s}\mathbb{E}_{\mathbb{Q}_{x}}\left(f(X_{t})\mid{\cal F}_{s}\right) =\mathbb{E}_{x}\left(M_{t}f(X_{t})\mid{\cal F}_{s}\right)$$

By definition of $M_{t}$ and by the Markov property of $\mathbb{P}_{x}$, we deduce that

$$M_{s}\mathbb{E}_{\mathbb{Q}_{x}}\left(f(X_{t})\mid{\cal F}_{s}\right)=\mathbb{E}_{x}(M_{t}f(X_{t})\mid{X}_{s}).$$

Since $\mathbb{E}_{x}\left(M_{t}f(X_{t})\mid X_{s}\right)=M_{s}\mathbb{E}_{\mathbb{Q}_{x}}\left(f(X_{t})\mid X_{s}\right)$, this implies the Markov property for the $Q$-process. The same proof gives the strong Markov property of $X$ under $(\mathbb{Q}_{x})_{x\in E}$ provided that $X$ is strong Markov under $(\mathbb{P}_{x})_{x\in E}$.

This concludes parts $i)$ and $ii)$ of Theorem 3.1.

Step 2: exponential ergodicity of the $Q$-process.\
Let us first check that $\beta$ is invariant for $X$ under $\mathbb{Q}$. By (2.6) and (3.1), we have for all $t\geq 0$ and $\varphi\in{\cal B}(E)$

$$\alpha(\eta\tilde{P}_{t}\varphi) =e^{\lambda_{0}t}\alpha(P_{t}(\eta\varphi))=\alpha(\eta\varphi).$$

Since $\eta$ is bounded, $\beta$ is well defined and is an invariant distribution for $X$ under $\mathbb{Q}$.

By (5.1) and the semi-group property of $(R_{s,t}^{T})_{s,t}$, we have for all $\mu_{1},\mu_{2}\in{\cal M}_{1}(E)$ and all $t\leq T$

$$\left\|\mu_{1}R^{T}_{0,t}-\mu_{2}R^{T}_{0,t}\right\|_{TV}\leq(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}\|\mu_{1}-\mu_{2}\|_{TV}.$$

By definition of $R^{T}_{0,t}$ and by dominated convergence when $T\rightarrow\infty$, we obtain

$$\left\|\mathbb{Q}_{\mu_{1}}(X_{t}\in\cdot)-\mathbb{Q}_{\mu_{2}}(X_{t}\in\cdot)\right)\|_{TV}\leq(1-c_{1}c_{2})^{\lfloor t/t_{0}\rfloor}\|\mu_{1}-\mu_{2}\|_{TV}.$$

Taking $\mu_{2}=\beta$, this implies that $X$ is exponentially ergodic under $\mathbb{Q}$ with unique invariant distribution $\beta$.

### 6.2 Proof of Theorem 3.2

Step 1: computation of $\tilde{L}^{w}$ and a first inclusion in (3.2).\
Let us first show that

$${\cal D}(\tilde{L}^{w})\supset\left\{f\in{\cal B}(E),\;\eta f\in{\cal D}(L^{w})\text{ and }\frac{L^{w}(\eta f)}{\eta}\text{is bounded}\right\}.$$

Let $f$ belong to the set in the r.h.s. of the last equation. We have

$$\frac{\tilde{P}_{h}f-f}{h} =\frac{e^{\lambda_{0}h}}{\eta}\frac{P_{h}(\eta f)-\eta f}{h}+f\frac{e^{\lambda_{0}h}-1}{h}. \tag{6.1}$$

So, obviously, $\frac{\tilde{P}_{h}f-f}{h}$ converges pointwise to $\tilde{L}^{w}f$. By [19, I.1.15.C],

$$P_{t}(\eta f)-\eta f=\int_{0}^{t}P_{s}L^{w}(\eta f)ds.$$

Since $|L^{w}(\eta f)|\leq C\eta$ for some constant $C>0$ and $P_{s}\eta=e^{\lambda_{0}s}\eta$, we obtain

$$\left|P_{t}(\eta f)-\eta f\right|\leq C\frac{e^{\lambda_{0}t}-1}{\lambda_{0}}\eta.$$

Therefore the r.h.s. of (6.1) is uniformly bounded. Finally, $\tilde{L}^{w}f$ is the b.p.–limit of $\frac{\tilde{P}_{h}f-f}{h}$.

It only remains to check that b.p.-$\lim\tilde{P}_{h}\tilde{L}^{w}f=\tilde{L}^{w}f$. Since $\tilde{L}^{w}f$ is bounded, we only have to prove the pointwise convergence. We have

$$\tilde{P}_{h}\tilde{L}^{w}f =\lambda_{0}\tilde{P}_{h}f+\tilde{P}_{h}\frac{L^{w}(\eta f)}{\eta}=\lambda_{0}\tilde{P}_{h}f+\frac{e^{\lambda_{0}h}}{\eta}P_{h}L^{w}(\eta f)$$

where the last equality comes from (3.1). Since $\eta f\in{\cal D}(L^{w})$, the pointwise convergence is clear.

Step 2: the second inclusion in (3.2).\
Let $f\in{\cal D}(\tilde{L}^{w})$. We have b.p.–convergence in (6.1) and, since $\eta$ and $f$ are bounded, $\frac{P_{h}(\eta f)-\eta f}{h}$ b.p.–converges to some limit $g\in{\cal B}(E\cup\{\partial\})$ (recall that by convention $\eta f(\partial)=0$) such that

$$g=\eta\tilde{L}^{w}f-\lambda_{0}\eta f.$$

Let us check that b.p.-$\lim P_{h}g=g$. Since $g$ is bounded, we only have to prove the pointwise convergence. We have

$$P_{h}g =P_{h}(\eta\tilde{L}^{w}f)-\lambda_{0}P_{h}(\eta f)=\eta e^{-\lambda_{0}h}\tilde{P}_{h}\tilde{L}^{w}f-\lambda_{0}P_{h}(\eta f),$$

by (3.1). Since $f\in{\cal D}(\tilde{L}^{w})$, the first term converges pointwise $\eta\tilde{L}^{w}f$. The second term converges to $-\lambda_{0}\eta f$ since we have proved the b.p.–convergence of $\frac{P_{h}(\eta f)-\eta f}{h}$. We deduce that

$$\text{b.p.-}\lim_{h\rightarrow 0}P_{h}(g)=\eta\tilde{L}^{w}f-\lambda_{0}\eta f=g.$$

Thus $\eta f\in{\cal D}(L^{w})$ and $L^{w}(\eta f)=\eta\tilde{L}^{w}f-\lambda_{0}\eta f$, so that $|L^{w}(\eta f)|\leq C\eta$ for some constant $C>0$.

Step 3: characterization of $(\tilde{P}_{t})$ by $\tilde{L}^{w}$\
We assume that $E$ is a topological space and that $\cal E$ is the Borel $\sigma$-field. By [19, Thm II.2.3], the result follows if $(\tilde{P}_{t})$ is stochastically continuous, i.e., for all open set $U\subset E$ and all $x\in U$,

$$\tilde{P}_{h}\mathds{1}_{U}(x)\xrightarrow[h\rightarrow 0]{}1.$$

By (3.1), we have

$$\tilde{P}_{t}\mathds{1}_{U^{c}}(x) =\frac{e^{\lambda_{0}t}}{\eta(x)}P_{t}(\eta\mathds{1}_{U^{c}})(x)\leq\frac{e^{\lambda_{0}t}\|\eta\|_{\infty}}{\eta(x)}P_{t}(\mathds{1}_{U^{c}})(x).$$

The results follows from the assumption (3.3).

Acknowledgements: We are grateful to the anonymous referee for constructive comments and suggestions.

## References

- [1] K. B. Athreya and P. E. Ney. Branching processes. Springer-Verlag, New York, 1972. Die Grundlehren der mathematischen Wissenschaften, Band 196.
- [2] F. Bachoc, A. Bachouch, and L. Lenôtre. Hasting-Metropolis algorithm on Markov chains for small-probability estimation. Preprint, 2014.
- [3] A. N. Borodin and P. Salminen. Handbook of Brownian motion—facts and formulae. Probability and its Applications. Birkhäuser Verlag, Basel, second edition, 2002.
- [4] P. Cattiaux, P. Collet, A. Lambert, S. Martínez, S. Méléard, and J. San Martín. Quasi-stationary distributions and diffusion models in population dynamics. Ann. Probab., 37(5):1926–1969, 2009.
- [5] P. Cattiaux and S. Méléard. Competitive or weak cooperative stochastic lotka-volterra systems conditioned to non-extinction.  J. Math. Biology, 60(6):797–829, 2010.
- [6] J. A. Cavender. Quasi-stationary distributions of birth-and-death processes. Adv. Appl. Probab., 10(3):570–586, 1978.
- [7] N. Champagnat and S. Méléard. Invasion and adaptive evolution for individual-based spatially structured populations.  J. Math. Biol., 55(2):147–188, 2007.
- [8] N. Champagnat and D. Villemonais. Exponential convergence to quasi-stationary distribution for one-dimensional and multi-dimensional diffusions. In progress, 2014.
- [9] B. Cloez and M.-N. Thai. Quantitative results for the Fleming-Viot particle system in discrete space. ArXiv e-prints, Dec. 2013.
- [10] P. Collet, S. Martinez, S. Méléard, and J. San Martin. Quasi-stationary distributions for structured birth and death processes with mutations. Probability Theory and Related Fields, 151:191–231, 2011.
- [11] P. Collet, S. Martínez, and J. San Martín. Quasi-stationary distributions. Probability and its Applications (New York). Springer, Heidelberg, 2013. Markov chains, diffusions and dynamical systems.
- [12] J. N. Darroch and E. Seneta. On quasi-stationary distributions in absorbing discrete-time finite Markov chains.  J. Appl. Probability, 2:88–100, 1965.
- [13] J. N. Darroch and E. Seneta. On quasi-stationary distributions in absorbing continuous-time finite Markov chains.  J. Appl. Probability, 4:192–196, 1967.
- [14] R. Dautray and J.-L. Lions. Mathematical analysis and numerical methods for science and technology. Vol. 6. Springer-Verlag, Berlin, 1993. Evolution problems. II, With the collaboration of Claude Bardos, Michel Cessenat, Alain Kavenoky, Patrick Lascaux, Bertrand Mercier, Olivier Pironneau, Bruno Scheurer and Rémi Sentis, Translated from the French by Alan Craig.
- [15] P. Del Moral. Mean field simulation for Monte Carlo integration, volume 126 of Monographs on Statistics and Applied Probability. CRC Press, Boca Raton, FL, 2013.
- [16] P. Del Moral and A. Doucet. Particle motions in absorbing medium with hard and soft obstacles. Stochastic Analysis and Applications, 22(5):1175–1204, 2004.
- [17] P. Del Moral and A. Guionnet. On the stability of interacting processes with applications to filtering and genetic algorithms. Annales de l’Institut Henri Poincaré, 37(2):155–194, 2001.
- [18] P. Del Moral and L. Miclo. Branching and interacting particle systems approximations of feynman-kac formulae with applications to non-linear filtering. Séminaire de Probabilités XXXIV, Lecture Notes in Mathematics, Springer, 1729:1–145, 2000.
- [19] E. B. Dynkin. Markov processes. Vols. I, II, volume 122 of Translated with the authorization and assistance of the author by J. Fabius, V. Greenberg, A. Maitra, G. Majone. Die Grundlehren der Mathematischen Wissenschaften, Bände 121. Academic Press Inc., Publishers, New York, 1965.
- [20] S. N. Ethier and T. G. Kurtz. Markov processes. Wiley Series in Probability and Mathematical Statistics: Probability and Mathematical Statistics. John Wiley & Sons Inc., New York, 1986. Characterization and convergence.
- [21] P. A. Ferrari, H. Kesten, S. Martinez, and P. Picco. Existence of quasi-stationary distributions. A renewal dynamical approach. Ann. Probab., 23(2):501–521, 1995.
- [22] P. Good. The limiting behavior of transient birth and death processes conditioned on survival.  J. Austral. Math. Soc., 8:716–722, 1968.
- [23] S. Karlin and J. L. McGregor. The differential equations of birth-and-death processes, and the Stieltjes moment problem. Trans. Amer. Math. Soc., 85:489–546, 1957.
- [24] R. Knobloch and L. Partzsch. Uniform conditional ergodicity and intrinsic ultracontractivity. Potential Analysis, 33:107–136, 2010.
- [25] M. Ledoux. The concentration of measure phenomenon, volume 89 of Mathematical Surveys and Monographs. American Mathematical Society, Providence, RI, 2001.
- [26] J. Littin C. Uniqueness of quasistationary distributions and discrete spectra when $\infty$ is an entrance boundary and 0 is singular.  J. Appl. Probab., 49(3):719–730, 2012.
- [27] S. Martinez, J. San Martin, and D. Villemonais. Existence and uniqueness of a quasi-stationary distribution for Markov processes with fast return from infinity.  J. Appl. Probab., 2013. to appear.
- [28] S. Méléard and D. Villemonais. Quasi-stationary distributions and population processes. Probability Surveys, 2012. To appear.
- [29] S. Meyn and R. Tweedie. Markov chains and stochastic stability. Cambridge University Press New York, NY, USA, 2009.
- [30] R. G. Pinsky. On the convergence of diffusion processes conditioned to remain in a bounded region for large time to limiting positive recurrent diffusion processes. Ann. Probab., 13(2):363–378, 1985.
- [31] L. C. G. Rogers and D. Williams. Diffusions, Markov processes, and martingales. Vol. 1. Cambridge Mathematical Library. Cambridge University Press, Cambridge, 2000. Foundations, Reprint of the second (1994) edition.
- [32] B. Roynette, P. Vallois, and M. Yor. Some penalisations of the Wiener measure. Jpn. J. Math., 1(1):263–290, 2006.
- [33] E. Seneta and D. Vere-Jones. On quasi-stationary distributions in discrete-time Markov chains with a denumerable infinity of states.  J. Appl. Probab., 3:403–434, 1966.
- [34] E. A. van Doorn. Quasi-stationary distributions and convergence to quasi-stationarity of birth-death processes. Adv. in Appl. Probab., 23(4):683–700, 1991.
- [35] E. A. van Doorn. Conditions for the existence of quasi-stationary distributions for birth-death processes with killing. Stochastic Process. Appl., 122(6):2400–2410, 2012.
- [36] E. A. van Doorn and P. K. Pollett. Quasi-stationary distributions for discrete-state models. European J. Oper. Res., 230(1):1–14, 2013.
- [37] D. Villemonais. General approximation method for the distribution of markov processes conditioned not to be killed. ESAIM: Probability and Statistics, eFirst, 2 2014.
- [38] A. M. Yaglom. Certain limit theorems of the theory of branching random processes. Doklady Akad. Nauk SSSR (N.S.), 56:795–798, 1947.
- [39] A. Zoia, E. Dumonteil, and A. Mazzolo. Collision densities and mean residence times for $d$-dimensional exponential flights. Phys. Rev. E, 83:041137, Apr 2011.
