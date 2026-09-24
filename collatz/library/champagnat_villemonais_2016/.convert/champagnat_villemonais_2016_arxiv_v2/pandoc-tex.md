# Exponential convergence to quasi-stationary distribution and $Q$-process

Nicolas Champagnat$^{1,2}$, Denis Villemonais$^{1,2}$

## Abstract

For general, almost surely absorbed Markov processes, we obtain necessary and sufficient conditions for exponential convergence to a unique quasi-stationary distribution in the total variation norm. These conditions also ensure the existence and exponential ergodicity of the $Q$-process (the process conditioned to never be absorbed). We apply these results to one-dimensional birth and death processes with catastrophes, multi-dimensional birth and death processes, infinite-dimensional population models with Brownian mutations and neutron transport dynamics absorbed at the boundary of a bounded domain.

*Keywords:* process with absorption; quasi-stationary distribution; $Q$-process; Dobrushin’s ergodicity coefficient; uniform mixing property; birth and death process; neutron transport process.

*2010 Mathematics Subject Classification.* Primary: 60J25; 37A25; 60B10; 60F99. Secondary: 60J80; 60G10; 92D25.

## Introduction

Let $(\Omega,({\cal F}_t)_{t\geq 0},(X_t)_{t\geq 0},(P_t)_{t\geq 0},(\mathbb{P}_x)_{x\in E\cup \{\partial\}})$ be a time homogeneous Markov process with state space $E\cup\{\partial\}$ [31, Definition III.1.1], where $(E,{\cal E})$ is a measurable space and $\partial\not\in E$. We recall that $\mathbb{P}_x(X_0=x)=1$, $P_t$ is the transition function of the process satisfying the usual measurability assumptions and Chapman-Kolmogorov equation. The family $(P_t)_{t\geq 0}$ defines a semi-group of operators on the set ${\cal B}(E\cup\{\partial\})$ of bounded Borel functions on $E\cup\partial$ endowed with the uniform norm. We will also denote by $p(x;t,dy)$ its transition kernel, *i.e.* $P_t f(x)=\int_{E\cup\{\partial\}} f(y) p(x;t,dy)$ for all $f\in{\cal B}(E\cup\{\partial\})$. For all probability measure $\mu$ on $E\cup\{\partial\}$, we will use the notation $$\mathbb{P}_\mu(\cdot):=\int_{E\cup\{\partial\}}\mathbb{P}_x(\cdot)\mu(dx).$$ We shall denote by $\mathbb{E}_x$ (resp. $\mathbb{E}_\mu$) the expectation corresponding to $\mathbb{P}_x$ (resp. $\mathbb{P}_\mu$).

We consider a Markov processes absorbed at $\partial$. More precisely, we assume that $X_s=\partial$ implies $X_t=\partial$ for all $t\geq s$. This implies that $$\tau_\partial:=\inf\{t\geq 0,X_t=\partial\}$$ is a stopping time. We also assume that $\tau_\partial<\infty$ $\mathbb{P}_x$-a.s. for all $x\in E$ and for all $t\geq 0$ and $\forall x\in E$, $\mathbb{P}_x(t<\tau_\partial)>0$.

Our first goal is to prove that Assumption (A) below is a necessary and sufficient criterion for the existence of a unique quasi-limiting distribution $\alpha$ on $E$ for the process $(X_t,t\geq 0)$, i.e. a probability measure $\alpha$ such that for all probability measure $\mu$ on $E$ and all $A\in{\cal E}$, $$\begin{align}
\label{eq:QLD}
\lim_{t\rightarrow+\infty}\mathbb{P}_\mu(X_t\in A\mid t<\tau_\partial)=\alpha(A),
\end{align}$$ where, in addition, the convergence is exponential and uniform with respect to $\mu$ and $A$. In particular, $\alpha$ is also the unique *quasi-stationary distribution* [28], i.e. the unique probability measure $\alpha$ such that $\mathbb{P}_\alpha(X_t\in\cdot\mid
t<\tau_\partial)=\alpha(\cdot)$ for all $t\geq 0$.

##### Assumption (A)

There exists a probability measure $\nu$ on $E$ such that

- there exists $t_0,c_1>0$ such that for all $x\in E$, $$\mathbb{P}_x(X_{t_0}\in\cdot\mid t_0<\tau_\partial)\geq c_1\nu(\cdot);$$

- there exists $c_2>0$ such that for all $x\in E$ and $t\geq 0$, $$\mathbb{P}_\nu(t<\tau_\partial)\geq c_2\mathbb{P}_x(t<\tau_\partial).$$

**Theorem 1**. *Assumption (A) implies the existence of a probability measure $\alpha$ on $E$ such that, for any initial distribution $\mu$, $$\begin{align}
%  \label{eq:expo-cv-explicit}
  \left\|\mathbb{P}_\mu(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}\leq
  2(1-c_1c_2)^{\lfloor t/t_0\rfloor},
\end{align}$$ where $\lfloor\cdot\rfloor$ is the integer part function and $\|\cdot\|_{TV}$ is the total variation norm.*

*Conversely, if there is uniform exponential convergence for the total variation norm in (eq:QLD), then Assumption (A) holds true.*

Stronger versions of this theorem and of the other results presented in the introduction will be given in the next sections.

The quasi-stationary distribution describes the distribution of the process on the event of non-absorption. It is well known (see [28]) that when $\alpha$ is a quasi-stationary distribution, there exists $\lambda_0>0$ such that, for all $t\geq 0$, $$\begin{align}
\label{eq:alphaPtbis}
\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_0 t}.%\text{ and }e^{\lambda_0 t}\alpha(P_t)=\alpha.
\end{align}$$ The following proposition characterizes the limiting behaviour of the absorption probability for other initial distributions.

**Proposition 2**. *There exists a non-negative function $\eta$ on $E\cup\{\partial\}$, positive on $E$ and vanishing on $\partial$, such that $$\begin{align*}
\mu(\eta)=\lim_{t\rightarrow\infty} e^{\lambda_0 t}\mathbb{P}_\mu(t<\tau_\partial),
\end{align*}$$ where the convergence is uniform on the set of probability measures $\mu$ on $E$.*

Our second goal is to study consequences of Assumption (A) on the behavior of the process $X$ conditioned to never be absorbed, usually referred to as the $Q$-process (see [1] in discrete time and for example [5] in continuous time).

**Theorem 3**. *Assumption (A) implies that the family $(\mathbb{Q}_x)_{x\in E}$ of probability measures on $\Omega$ defined by $$\mathbb{Q}_x(A)=\lim_{t\rightarrow+\infty}\mathbb{P}_x(A\mid t<\tau_\partial),\ \forall A\in{\cal F}_s,\ \forall s\geq 0,$$ is well defined and the process $(\Omega,({\cal F}_t)_{t\geq 0},(X_t)_{t\geq
  0},(\mathbb{Q}_x)_{x\in E})$ is an $E$-valued homogeneous Markov process. In addition, this process admits the unique invariant distribution $$\begin{align*}
\beta(dx)=\frac{\eta(x)\alpha(dx)}{\int_E \eta(y)\alpha(dy)}
\end{align*}$$ and, for any $x\in E$, $$\begin{align*}
\left\|\mathbb{Q}_{x}(X_t\in\cdot)-\beta\right\|_{TV}\leq 2(1-c_1c_2)^{\lfloor t/t_0\rfloor}.
\end{align*}$$*

The study of quasi-stationary distributions goes back to [38] for branching processes and [12, 33, 13] for Markov chains in finite or denumerable state spaces, satisfying irreducibility assumptions. In these works, the existence and the convergence to a quasi-stationary distribution are proved using spectral properties of the generator of the absorbed Markov process. This is also the case for most further works. For example, a extensively developed tool to study birth and death processes is based on orthogonal polynomials techniques of [23], applied to quasi-stationary distributions in [22, 6, 34]. For diffusion processes, we can refer to [30] and more recently [4, 5, 26], all based on the spectral decomposition of the generator. Most of these works only study one-dimensional processes, whose reversibility helps for the spectral decomposition. Processes in higher dimensions were studied either assuming self-adjoint generator in [5], or using abstract criteria from spectral theory like in [30, 10] (the second one in infinite dimension). Other formulations in terms of abstract spectral theoretical criteria were also studied in [24]. The reader can refer to [28, 11, 36] for introductory presentations of the topic.

Most of the previously cited works do not provide convergence results nor estimates on the speed of convergence. The articles studying these questions either assume abstract conditions which are very difficult to check in practice [33, 24], or prove exponential convergence for very weak norms [4, 5, 26].

More probabilistic methods were also developed. The older reference is based on a renewal technique [21] and proves the existence and convergence to a quasi-stationary distribution for discrete processes for which Assumption (A1) is not satisfied. More recently, one-dimensional birth and death processes with a unique quasi-stationary distribution have been shown to satisfy (eq:QLD) with uniform convergence in total variation [27]. Convergence in total variation for processes in discrete state space satisfying strong mixing conditions was obtained in [9] using Fleming-Viot particle systems whose empirical distribution approximates conditional distributions [37]. Sufficient conditions for exponential convergence of conditioned systems in discrete time can be found in [15] with applications of discrete generation particle techniques in signal processing, statistical machine learning, and quantum physics. We also refer the reader to [16, 17, 18] for approximations techniques of non absorbed trajectories in terms of genealogical trees.

In this work, we obtain in Section 2 necessary and sufficient conditions for exponential convergence to a unique quasi-stationary distribution for general (virtually any) Markov processes (we state a stronger form of Theorem 1). We also obtain spectral properties of the infinitesimal generator as a corollary of our main result. Our non-spectral approach and results fundamentally differ from all the previously cited references, except [27, 9] which only focus on very specific cases. In Section 3, we show, using penalisation techniques [32], that the same conditions are sufficient to prove the existence of the $Q$-process and its exponential ergodicity, uniformly in total variation. This is the first general result showing the link between quasi-stationary distributions and $Q$-processes, since we actually prove that, for general Markov processes, the uniform exponential convergence to a quasi-stationary distribution implies the existence and ergodicity of the $Q$-process.

Section 4 is devoted to applications of the previous results to specific examples of processes. Our goal is not to obtain the most general criteria, but to show how Assumption (A) can be checked in different practical situations. We first obtain necessary and sufficient conditions for one-dimensional birth and death processes with catastrophe in Section 4.1.1. We show next how the method of the proof can be extended to treat several multi-dimensional examples in Section 4.1.2. One of these examples is infinite-dimensional (as in [10]) and assumes Brownian mutations in a continuous type space. Our last example is the neutron transport process in a bounded domain, absorbed at the boundary (Section 4.2). This example belongs to the class of piecewise-deterministic Markov processes, for which up to our knowledge no results on quasi-stationary distributions are known. In this case, the absorption rate is unbounded, in the sense that the absorption time cannot be stochastically dominated by an exponential random variable with constant parameter. Other examples of Markov processes with unbounded absorption rate can be studied thanks to Theorem 4. For example, the study of diffusion processes on $\mathbb{R}^+$ absorbed at $0$, or on $\mathbb{R}_+^d$, absorbed at $0$ or $\mathbb{R}_+^d\setminus(\mathbb{R}_+^*)^d$ is relevant for population dynamics (see for example [4, 5]) and is studied in [8]. More generally, the great diversity of applications of the very similar probabilistic criterion for processes without absorption (see all the works building on [29]) indicates the wide range of applications and extensions of our criteria that can be expected.

The paper ends with the proof of the main results of Section 2 and 3 in Sections 5 and 6.

## Existence and uniqueness of a quasi-stationary distribution

### Assumptions

We begin with some comments on Assumption (A).

When $E$ is a Polish space, Assumption (A1) implies that $X_t$ comes back fast in compact sets from any initial conditions. Indeed, there exists a compact set $K$ of $E$ such that $\nu(K)>0$ and therefore, $\inf_{x\in E}\mathbb{P}_x(\tau_{K\cup\{\partial\}}<t_0)>0$, where $\tau_{K\cup\{\partial\}}$ is the first hitting time of $K\cup\{\partial\}$ by $X_t$. When $E=(0,+\infty)$ or $\mathbb{N}$ and $\partial=0$, this is implied by the fact that the process $X$ *comes down from infinity* [4] (see Section 4.1 for the discrete case).

Assumption (A2) means that the highest non-absorption probability among all initial points in $E$ has the same order of magnitude as the non-absorption probability starting from distribution $\nu$. Note also that (A2) holds true when, for some $A\in {\cal E}$ such that $\nu(A)>0$ and some $c'_2>0$, $$\begin{align*}
\inf_{y\in A}\mathbb{P}_y\left(t<\tau_\partial\right)\geq c'_2 \sup_{x\in E}\mathbb{P}_x\left(t<\tau_\partial\right).
\end{align*}$$

We now introduce the apparently weaker assumption (A’) and the stronger assumption (A”), proved to be equivalent in Theorem 4 below.

##### Assumption (A’)

There exists a family of probability measures $(\nu_{x_1,x_2})_{x_1,x_2\in E}$ on $E$ such that,

- there exists $t_0,c_1>0$ such that, for all $x_1,x_2\in E$, $$\mathbb{P}_{x_i}(X_{t_0}\in\cdot\mid t_0<\tau_\partial)\geq c_1\nu_{x_1,x_2}(\cdot)\text{ for }i=1,2;$$

- there exist a constant $c_2>0$ such that for all $x_1,x_2\in E$ and $t\geq 0$, $$\mathbb{P}_{\nu_{x_1,x_2}}(t<\tau_\partial)\geq c_2\sup_{x\in E}\mathbb{P}_x(t<\tau_\partial).$$

##### Assumption (A”)

Assumption (A1) is satisfied and

(A$2''$)  
for any probability measure $\mu$ on $E$, the constant $c_2(\mu)$ defined by $$\begin{align*}
c_2(\mu):=  \inf_{t\geq0,\,\rho\in {\cal M}_1(E)}\frac{\mathbb{P}_{\mu}(t<\tau_\partial)}{\mathbb{P}_\rho(t<\tau_\partial)}
\end{align*}$$ is positive, where ${\cal M}_1(E)$ is the set of probability measures on $E$.

### Results

The next result is a detailed version of Theorem 1.

**Theorem 4**. *The following conditions (i)–(vi) are equivalent.*

\(i\)  
*Assumption (A).*

\(ii\)  
*Assumption (A’).*

\(iii\)  
*Assumption (A”).*

\(iv\)  
*There exist a probability measure $\alpha$ on $E$ and two constants $C,\gamma>0$ such that, for all initial distribution $\mu$ on $E$, $$\begin{align}
  \label{eq:expo-cv}
  \left\|\mathbb{P}_\mu(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}\leq C e^{-\gamma t},\ \forall t\geq 0.
\end{align}$$*

\(v\)  
*There exist a probability measure $\alpha$ on $E$ and two constants $C,\gamma>0$ such that, for all $x\in E$, $$\begin{align*}
  \left\|\mathbb{P}_x(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}\leq C e^{-\gamma t},\ \forall t\geq 0.
\end{align*}$$*

\(vi\)  
*There exists a probability measure $\alpha$ on $E$ such that $$\begin{align}
\label{eq:epsilon-t}
\int_0^\infty  \sup_{x\in E}\left\|\mathbb{P}_x(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}dt<\infty.
\end{align}$$*

*In this case, $\alpha$ is the unique quasi-stationary distribution for the process. In addition, if Assumption (A’) is satisfied, then (iv) holds with the explicit bound $$\begin{align}
  \label{eq:expo-cv-explicit}
  \left\|\mathbb{P}_\mu(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}\leq
  2(1-c_1c_2)^{\lfloor t/t_0\rfloor}.
\end{align}$$*

This result and the others of this section are proved in Section 5.

One can expect that the constant $C$ in (iv) might depend on $\mu$ proportionally to $\|\mu-\alpha\|_{TV}$. This is indeed the case, but with a constant of proportionality depending on $c_2(\mu)$, defined in Assumption (A$2$”), as shown by the following result.

**Corollary 5**. *Hypotheses (i–vi) imply that, for all probability measures $\mu_1,\mu_2$ on $E$, and for all $t>0$, $$\begin{align*}
 \left\|\mathbb{P}_{\mu_1}(X_t\in\cdot\mid t<\tau_\partial)-\mathbb{P}_{\mu_2}(X_t\in\cdot\mid t<\tau_\partial)\right\|_{TV}\leq \frac{(1-c_1 c_2)^{\lfloor t/t_0\rfloor}}{c_2(\mu_1)\wedge c_2(\mu_2)}\|\mu_1-\mu_2\|_{TV}.
\end{align*}$$*

*Remark 1*. It immediately follows from (eq:alphaPtbis) and (A”) that $$\begin{align}
  \label{eq:youpi2}
    e^{-\lambda_0 t}\leq  \sup_{\rho\in{\cal M}_1(E)}\mathbb{P}_{\rho}(t<\tau_\partial) \leq   \frac{e^{-\lambda_0 t}}{c_2(\alpha)}.
\end{align}$$ In the proof of Theorem 4, we actually prove that one can take $$\begin{align}
    \label{eq:ineg-c2-de-alpha}
    c_2(\alpha)= \sup_{s>0} \exp\left(
      -\lambda_0s-\frac{Ce^{(\lambda_0-\gamma)s}}{1-e^{-\gamma s}}
    \right),
\end{align}$$ where $C$ and $\gamma$ satisfy (eq:expo-cv).

*Remark 2*. In the case of Markov processes without absorption, Meyn and Tweedie [29, Chapter 16] give several equivalent criteria for the exponential ergodicity with respect to $\|\cdot\|_{TV}$, among which are unconditioned versions of (iv) and (v). The last results can be interpreted as an extension of these criteria to conditioned processes. Several differences remain.

1.  In the case without absorption, the equivalence between the unconditioned versions of criteria (iv) and (v) is obvious. In our case, the proof is not immediate.

2.  In the case without absorption, the unconditioned version of criterion (vi) can be replaced by the weaker assumption $\sup_{x\in
          E}\|\mathbb{P}_x(X_t\in\cdot)-\alpha\|_{TV}\rightarrow 0$ when $t\rightarrow +\infty$. Whether (vi) can be improved in such a way remains an open problem in general. However, if one assumes that there exists $c'_2>0$ such that for all $t\geq 0$, $$\begin{align*}
          \inf_{\rho\in{\cal M}_1(E)}\mathbb{P}_\rho(t<\tau_\partial)\geq c'_2 \sup_{\rho\in{\cal M}_1(E)}\mathbb{P}_\rho(t<\tau_\partial),
    \end{align*}$$ then one can adapt the arguments of Corollary 5 to prove that $$\begin{align*}
          \sup_{x\in E}\left\|\mathbb{P}_x(X_t\in\cdot\mid t<\tau_\partial)-\alpha(\cdot)\right\|_{TV}\xrightarrow[t\rightarrow\infty]{} 0
    \end{align*}$$ implies (i–vi).

3.  The extension to quasi-stationary distributions of criteria based on Lyapunov functions as in [29] requires a different approach because the survival probability and conditional expectations can not be expressed easily in terms of the infinitesimal generator.

4.  In the irreducible case, there is a weaker alternative to the Dobrushin-type criterion of Hypothesis (A1) known as Doeblin’s condition: there exist $\mu\in{\cal M}_1(E)$, $\varepsilon<1$, $t_0,\delta>0$ such that, for all measurable set $A$ satisfying $\mu(A)>\varepsilon$, $$\begin{align*}
          \inf_{x\in E}\mathbb{P}_x(X_{t_0}\in A)\geq \delta.
    \end{align*}$$ It is possible to check that the conditional version of this criterion implies the existence of a probability measure $\nu\neq \mu$ such that (A1) is satisfied. Unfortunately $\nu$ is far from being explicit in this case and (A2), which must involve the measure $\nu$, is no more a tractable condition, unless one can prove directly (A$2$”) instead of (A2).

It is well known (see [28]) that when $\alpha$ is a quasi-stationary distribution, there exists $\lambda_0>0$ such that, for all $t\geq 0$, $$\begin{align}
\label{eq:alphaPt}
\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_0 t}\quad\text{and}\quad e^{\lambda_0 t}\alpha P_t=\alpha.
\end{align}$$ The next result is a detailed version of Proposition 2.

**Proposition 6**. *There exists a non-negative function $\eta$ on $E\cup\{\partial\}$, positive on $E$ and vanishing on $\partial$, defined by $$\begin{align*}
\eta(x)=\lim_{t\rightarrow\infty} \frac{\mathbb{P}_x(t<\tau_\partial)}{\mathbb{P}_\alpha(t<\tau_\partial)}=\lim_{t\rightarrow +\infty} e^{\lambda_0 t}\mathbb{P}_x(t<\tau_\partial),
\end{align*}$$ where the convergence holds for the uniform norm on $E\cup\{\partial\}$ and $\alpha(\eta)=1$. Moreover, the function $\eta$ is bounded, belongs to the domain of the infinitesimal generator $L$ of the semi-group $(P_t)_{t\geq 0}$ on $({\cal B}(E\cup\{\partial\}),\|\cdot\|_\infty)$ and $$\begin{align*}
L\eta=-\lambda_0\eta.
\end{align*}$$*

In the irreducible case, exponential ergodicity is known to be related to a spectral gap property (see for instance [25]). Our results imply a similar property under the assumptions (i–vi) for the infinitesimal generator $L$ of the semi-group on $({\cal B}(E\cup\{\partial\}),\|\cdot\|_{\infty})$.

**Corollary 7**. *If $f\in {\cal B}(E\cup\{\partial\})$ is a right eigenfunction for $L$ for an eigenvalue $\lambda$, then either*

1.  *$\lambda=0$ and $f$ is constant,*

2.  *or $\lambda=-\lambda_0$ and $f=\alpha(f)\eta$,*

3.  *or $\lambda\leq -\lambda_0-\gamma$, $\alpha(f)=0$ and $f(\partial)=0$.*

## Existence and exponential ergodicity of the $Q$-process

We now study the behavior of the $Q$-process. The next result is a detailed version of Theorem 3.

**Theorem 8**. *Assumption (A) implies the three following properties.*

\(i\) Existence of the $Q$-process.  
*There exists a family $(\mathbb{Q}_x)_{x\in E}$ of probability measures on $\Omega$ defined by $$\lim_{t\rightarrow+\infty}\mathbb{P}_x(A\mid t<\tau_\partial)=\mathbb{Q}_x(A)$$ for all ${\cal F}_s$-measurable set $A$. The process $(\Omega,({\cal F}_t)_{t\geq 0},(X_t)_{t\geq
  0},(\mathbb{Q}_x)_{x\in E})$ is an $E$-valued homogeneous Markov process. In addition, if $X$ is a strong Markov process under $\mathbb{P}$, then so is $X$ under $\mathbb{Q}$.*

\(ii\) Transition kernel.  
*The transition kernel of the Markov process $X$ under $(\mathbb{Q}_x)_{x\in E}$ is given by $$\begin{align*}
\tilde{p}(x;t,dy)=e^{\lambda_0 t}\frac{\eta(y)}{\eta(x)}p(x;t,dy).
\end{align*}$$ In other words, for all $\varphi\in{\cal B}(E)$ and $t\geq 0$, $$\begin{align}
\label{eq:semi-group-Q}
\tilde{P}_t\varphi(x)=\frac{e^{\lambda_0 t}}{\eta(x)}P_t(\eta\varphi)(x)
\end{align}$$ where $(\tilde{P}_t)_{t\geq 0}$ is the semi-group of $X$ under $\mathbb{Q}$.*

\(iii\) Exponential ergodicity.  
*The probability measure $\beta$ on $E$ defined by $$\begin{align*}
\beta(dx)%=\frac{\eta(x)\alpha(dx)}{\int_E \eta(y)\alpha(dy)}
=\eta(x)\alpha(dx).
\end{align*}$$ is the unique invariant distribution of $X$ under $\mathbb{Q}$. Moreover, for any initial distributions $\mu_1,\mu_2$ on $E$, $$\begin{align*}
\left\|\mathbb{Q}_{\mu_1}(X_t\in\cdot)-\mathbb{Q}_{\mu_2}(X_t\in\cdot)\right\|_{TV}\leq (1-c_1c_2)^{\lfloor t/t_0\rfloor}\|\mu_1-\mu_2\|_{TV},
\end{align*}$$ where $\mathbb{Q}_\mu=\int_E \mathbb{Q}_x\,\mu(dx)$.*

Note that, as an immediate consequence of Theorem 4, the uniform exponential convergence to a quasi-stationary distribution implies points (i–iii) of Theorem 8.

We investigate now the characterization of the $Q$-process in term of its weak infinitesimal generator (see [19, Ch I.6]). Let us recall the definition of the bounded pointwise convergence: for all $f_n$, $f$ in ${\cal B}(E\cup\{\partial\})$, we say that $$\begin{align*}
\text{b.p.-}\lim_{n\rightarrow\infty} f_n=f
\end{align*}$$ if and only if $\sup_{n} \|f_n\|_{\infty}<\infty$ and for all $x\in E\cup\{\partial\}$, $f_n(x)\rightarrow f(x)$.

The weak infinitesimal generator $L^w$ of $(P_t)$ is defined as $$\begin{align*}
L^w f= \text{b.p.-}\lim_{h\rightarrow 0} \frac{P_h f-f}{h},
\end{align*}$$ for all $f\in {\cal B}(E\cup\{\partial\})$ such that the above b.p.–limit exists and $$\begin{align*}
\text{b.p.-}\lim_{h\rightarrow 0} P_h L^w f=L^w f.
\end{align*}$$ We call weak domain and denote by ${\cal D}(L^w)$ the set of such functions $f$. We define similarly the b.p.–limit in ${\cal B}(E)$ and the weak infinitesimal generator $\tilde{L}^w$ of $(\tilde{P}_t)$ and its weak domain ${\cal D}(\tilde{L}^w)$.

**Theorem 9**. *Assume that (A) is satisfied. Then $$\begin{align}
\label{eq:domain-l-tilde}
{\cal D}(\tilde{L}^w)=\left\{f\in{\cal B}(E),\;\eta f\in{\cal D}(L^w)\text{ and }\frac{L^w(\eta f)}{\eta}\text{is bounded}\right\}
\end{align}$$ and, for all $f\in{\cal D}(\tilde{L}^w)$, $$\begin{align*}
\tilde{L}^wf=\lambda_0 f+\frac{L^w(\eta f)}{\eta}.
\end{align*}$$ If in addition $E$ is a topological space and $\cal E$ is the Borel $\sigma$-field, and if for all open set $U\subset E$ and $x\in U$, $$\begin{align}
\label{eq:stochasticallycontinuous}
\lim_{h\rightarrow 0} p(x;h,U)
%\stackrel{def}{=}
= \lim_{h\rightarrow 0} P_h \mathds{1}_{U}(x)=1,
\end{align}$$ then the semi-group $(\tilde{P}_t)$ is uniquely determined by its weak infinitesimal generator $\tilde{L}^w$.*

Let us emphasize that (eq:stochasticallycontinuous) is obviously satisfied if the process $X$ is almost surely càdlàg.

*Remark 3*. One can wonder if the weak infinitesimal generator can be replaced in the previous result by the standard one. Then Hille-Yoshida Theorem would give necessary and sufficient condition for a strongly continuous contraction semi-group on a Banach space $B$ to be characterized by its standard infinitesimal generator (see for example [20, Thm 1.2.6, Prop 1.2.9]). However this is an open question that we couldn’t solve. To understand the difficulty, observe that even the strong continuity of $\tilde{P}$ cannot be easily deduced from the strong continuity of $P$: in view of (eq:semi-group-Q), if $\eta f\in B$, we have $$\begin{align*}
\left\|\tilde{P}_t f-f\right\|_\infty\xrightarrow[t\rightarrow 0]{} 0
\quad\Leftrightarrow\quad 
\left\|\frac{1}{\eta}\left(P_t(\eta f)-\eta f\right)\right\|_\infty\xrightarrow[t\rightarrow 0]{} 0.
\end{align*}$$ We don’t know whether the last convergence can be deduced from the strong continuity of $P$ or if counter examples exist.

## Applications

This section is devoted to the application of Theorems 4 and 8 to discrete and continuous examples. Our goal is to show how Assumption (A) can be checked in different practical situations.

### Generalized birth and death processes

Our goal is to apply our results to generalized birth and death processes. In subsection 4.1.1, we extend known criteria to one dimensional birth and death processes with catastrophe. In subsection 4.1.2, we apply a similar method to multi-dimensional and infinite dimensional birth and death processes.

#### Birth and death processes with catastrophe

We consider an extension of classical birth and death processes with possible mass extinction. Our goal is to extend the recent result from [27] on the characterisation of exponential convergence to a unique quasi-stationary distribution. The existence of quasi-stationary distributions for similar processes was studied in [35].

Let $X$ be a birth and death process on $\mathbb{Z}_+$ with birth rates $(b_n)_{n\geq 0}$ and death rates $(d_n)_{n\geq 0}$ with $b_0=d_0=0$ and $b_k,d_k>0$ for all $k\geq 1$. We also allow the process to jump to $0$ from any state $n\geq 1$ at rate $a_n\geq 0$. In particular, the jump rate from $1$ to $0$ is $a_1+d_1$. This process is absorbed in $\partial=0$.

**Theorem 10**. *Assume that $\sup_{n\geq 1} {a_n}<\infty$. Conditions (i-vi) of Theorem 4 are equivalent to $$\begin{align}
\label{eq:def-S}
S:=\sum_{k\geq 1}\frac{1}{d_k\alpha_k}\sum_{l\geq k} \alpha_l <\infty,
\end{align}$$ with $\alpha_k=\left(\prod_{i=1}^{k-1} b_i\right)/\left(\prod_{i=1}^{k} d_i\right).$*

*Moreover, there exist constants $C,\gamma>0$ such that $$\begin{align}
  \label{eq:bd-1}
    \left\|\mathbb{P}_{\mu_1}(X_t\in\cdot\mid t<\tau_\partial)-\mathbb{P}_{\mu_2}(X_t\in\cdot\mid t<\tau_\partial)\right\|_{TV}\leq Ce^{-\gamma
      t}\|\mu_1-\mu_2\|_{TV}
\end{align}$$ for all $\mu_1,\mu_2\in\mathcal{M}_1(E)$ and $t\geq 0$.*

The last inequality and the following corollary of Theorem 8 are original results, even in the simpler case of birth and death processes without catastrophes.

**Corollary 11**. *Under the assumption that $\sup_{n\geq 1} a_n<\infty$ and $S<\infty$, the family $(\mathbb{Q}_x)_{x\in E}$ of probability measures on $\Omega$ defined by $$\begin{align}
  \label{eq:bd-2}
\lim_{t\rightarrow+\infty}\mathbb{P}_x(A\mid t<\tau_\partial)=\mathbb{Q}_x(A),\ \forall A\in{\cal F}_s,\ \forall s\geq 0,
\end{align}$$ is well defined. In addition, the process $X$ under $(\mathbb{Q}_x)$ admits the unique invariant distribution $$\begin{align*}
\beta(dx)=\eta(x)\alpha(dx)
\end{align*}$$ and there exist constants $C,\gamma>0$ such that, for any $x\in E$, $$\begin{align}
  \label{eq:bd-3}
\left\|\mathbb{Q}_{x}(X_t\in\cdot)-\beta\right\|_{TV}\leq Ce^{-\gamma t}.
\end{align}$$*

*Remark 4*. In view of Point 2. in Remark 2, we actually also have the following property. Conditionally on non-extinction, $X$ converges uniformly in total variation to some probability measure $\alpha$ if and only if it satisfies (i–vi).

*Proof of Theorem 10.* Let $Y$ be the birth and death process on $\mathbb{Z}_+$ (without catastrophe) with birth and death rates $b_n$ and $d_n$ from state $n$. The process $X$ and $Y$ can be coupled such that $X_t=Y_t$, for all $t<\tau_\partial$ almost surely.

We recall (see [34]) that $S<\infty$ if and only if the birth and death process $Y$ comes down from infinity, in the sense that $$\begin{align*}
\sup_{n\geq 0}\mathbb{E}_n(\tau'_\partial)<\infty,
\end{align*}$$ where $\tau'_\partial=\inf\{t\geq 0,\ Y_t=0\}$. More precisely, for any $z\geq 0$, $$\begin{align}
\label{eq:descente-infini}
\sup_{n\geq z}\mathbb{E}_n(T'_z)= \sum_{k\geq z+1}\frac{1}{d_k\alpha_k}\sum_{l\geq k} \alpha_l <\infty,
\end{align}$$ where $T'_z=\inf\{t\geq 0,\ Y_t\leq z\}$. Note that this equality remains true even when the sum is infinite.

Let us first assume that (A1) is satisfied. This will be sufficient to prove that $S<\infty$. Let $z$ be large enough so that $\nu(\{1,\ldots,z\})>0$. Then, for all $n\geq 1$, $$\begin{align*}
\mathbb{P}_n(Y_{t_0}\leq z)&\geq \mathbb{P}_n(X_{t_0}\leq z\text{\ and\ }t_0\leq\tau_\partial)\\
&\geq c_1 \nu(\{1,\ldots,z\})\mathbb{P}_n(t_0\leq\tau_\partial).
\end{align*}$$ Since the jump rate of $X$ to $0$ from any state is always smaller than $\overline{q}=d_1+\sup_{n\geq 1} {a_n}$, the absorption time dominates an exponential r.v. of parameter $\overline{q}$. Thus $\mathbb{P}_n(t_0\leq\tau_\partial)\geq e^{-\overline{q} t_0}$ and hence $$\begin{equation*}
  % \label{eq:temps-absorption}
  \inf_{n\geq 1}\mathbb{P}_n(Y_{t_0}\leq z)\geq ce^{-\overline{q} t_0},
\end{equation*}$$ for some $c>0$. Defining $\theta=\inf\{n\geq 0,\ Y_{nt_0}\leq z\}$, we deduce from the Markov property that, for all $n\geq 1$ and $k\geq 0$, $$\mathbb{P}_n(\theta> k+1\mid\theta> k)\leq\sup_{m>z}\mathbb{P}_m(Y_{t_0}\geq z)\leq 1-ce^{-\overline{q} t_0}.$$ Thus $\mathbb{P}_n(\theta> k)\leq(1-ce^{-\overline{q} t_0})^k$ and $\sup_{n\geq z}\mathbb{E}_n(T'_z)\leq \sup_{n\geq z}\mathbb{E}_n(t_0\theta)<\infty$. By (eq:descente-infini), this entails $S<\infty$.

Conversely, let us assume that $S<\infty$. For all $\varepsilon>0$ there exists $z$ such that $$\begin{align*}
\sup_{n\geq z}\mathbb{E}_n(T'_z)\leq \varepsilon.
\end{align*}$$ Therefore, $\sup_{n\geq z}\mathbb{P}_n(T'_z\geq 1)\leq\varepsilon$ and, applying recursively the Markov property, $\sup_{n\geq z}\mathbb{P}_n(T'_z\geq
k)\leq\varepsilon^k$. Then, for all $\lambda>0$, there exists $z\geq 1$ such that $$\begin{equation}
  \label{eq:moment-expo}
  \sup_{n\geq 1}\mathbb{E}_n(e^{\lambda T'_z})<+\infty.
\end{equation}$$

Fix $x_0\in E$ and let us check that this exponential moment implies (A2) and then (A1) with $\nu=\delta_{x_0}$. We choose $\lambda=1+\overline{q}$ and apply the previous construction of $z$. Defining the finite set $K=\{1,2,\ldots,z\}\cup\{x_0\}$ and $\tau_K=\inf\{t\geq 0,\,X_t\in K\}$, we thus have $$\begin{align}
\label{eq:expo-moment}
A:=\sup_{x\in E}\mathbb{E}_x(e^{\lambda \tau_K\wedge \tau_\partial})<\infty.
\end{align}$$

Let us first observe that for all $y,z\in K$, $\mathbb{P}_y(X_1=z)\mathbb{P}_z(t<\tau_\partial)\leq\mathbb{P}_y(t+1<\tau_\partial)\leq\mathbb{P}_y(t<\tau_\partial)$. Therefore, the constant $C^{-1}:=\inf_{y,z\in K}\mathbb{P}_y(X_1=z)>0$ satisfies the following inequality: $$\begin{equation}
    \label{eq:ineq-PB-catastrophe}
    \sup_{x\in K}\mathbb{P}_x(t<\tau_\partial)\leq C\inf_{x\in K}\mathbb{P}_x(t<\tau_\partial),\quad\forall t\geq 0.
\end{equation}$$ Moreover, since $\lambda$ is larger than the maximum absorption rate $\overline{q}$, for $t\geq s$, $$\begin{align*}
%\label{eq:ineq-2-discrete-case}
e^{-\lambda s}\mathbb{P}_{x_0}(t-s<\tau_\partial)\leq \mathbb{P}_{x_0}(t-s<\tau_\partial)\inf_{x\geq 1}\mathbb{P}_{x}(s<\tau_\partial)\leq \mathbb{P}_{x_0}(t<\tau_\partial).
\end{align*}$$ For all $x\in E$, we deduce from Chebyshev’s inequality and (eq:expo-moment) that $$\begin{align*}
%\label{eq:ineq-3-discrete-case}
\mathbb{P}_x(t<\tau_K\wedge \tau_\partial)\leq Ae^{-\lambda t}.
\end{align*}$$ Using the last three inequalities and the strong Markov property, we have $$\begin{align*}
    \mathbb{P}_x(t<\tau_\partial) & =\mathbb{P}_x(t<\tau_K\wedge\tau_\partial)+\mathbb{P}_x(\tau_K\wedge\tau_\partial\leq t<\tau_\partial)\\
&\leq Ae^{-\lambda t}+\int_0^t \sup_{y\in K\cup\{\partial\}}\mathbb{P}_y(t-s<\tau_\partial)\mathbb{P}_x(\tau_K\wedge\tau_\partial\in ds) \\
        & \leq A\mathbb{P}_{x_0}(t<\tau_\partial)+ C\int_0^t \mathbb{P}_{x_0}(t-s<\tau_\partial)\mathbb{P}_x(\tau_K\wedge\tau_\partial\in ds) \\
    & \leq  A\mathbb{P}_{x_0}(t<\tau_\partial)+C\,\mathbb{P}_{x_0}(t<\tau_\partial)\int_0^t e^{\lambda s}\,\mathbb{P}_x(\tau_K\wedge\tau_\partial\in ds)\\
    &\leq A(1+C)\mathbb{P}_{x_0}(t<\tau_\partial).
\end{align*}$$ This shows (A2) for $\nu=\delta_{x_0}$.

Let us now show that $(A1)$ is satisfied. We have, for all $x\in E$, $$\begin{align*}
\mathbb{P}_x(\tau_K<t)&= \mathbb{P}_x(\tau_K<t\wedge\tau_\partial)\geq \mathbb{P}_x(t<\tau_\partial)-\mathbb{P}_x(t<\tau_K\wedge\tau_\partial)\\
&\geq e^{-\overline{q}t}-Ae^{-\lambda t}.
\end{align*}$$ Since $\lambda>\overline{q}$, there exists $t_0>0$ such that $$\begin{align*}
\inf_{x\in E} \mathbb{P}_x(\tau_K<t_0-1) >0.
\end{align*}$$ But the irreducibility of $X$ and the finiteness of $K$ imply that $\inf_{y\in K}\mathbb{P}_y(X_1=x_0)>0$, thus the Markov property entails $$\begin{align*}
\inf_{x\in E}\mathbb{P}_x(X_{t_0}=x_0)\geq\inf_{x\in E}\mathbb{E}_x[\mathds{1}_{\tau_K<t_0-1}\inf_{y\in K}\mathbb{P}_y(X_1=x_0)e^{-q_{x_0}(t_0-1-\tau_K)}]>0,
\end{align*}$$ where $q_{x_0}=a_{x_0}+b_{x_0}+d_{x_0}$ is the the jump rate from state $x_0$, which implies (A1) for $\nu=\delta_{x_0}$. Finally, using Theorem 4, we have proved that (i–vi) holds.

In order to conclude the proof, we use Corollary 5 and the fact that $$\inf_{x\in E} c_2(\delta_x)\geq  \inf_{x\in E}\mathbb{P}_x(X_{t_0}=x_0)c_2(\delta_{x_0})>0.$$ This justifies the last part of Theorem 10. ◻

#### Extensions to multi-dimensional birth and death processes

In this section, our goal is to illustrate how the previous result and proof apply in various multi-dimensional cases, using comparison arguments. We focus here on a few instructive examples in order to illustrate the tools of our method and its applicability to a wider range of models. We will consider three models of multi-specific populations, with competitive or cooperative interaction within and among species.

Our first example deals with a birth and death process in $\mathbb{Z}_+^d$, where each coordinate represent the number of individuals of distinct types (or in different geographical patches). We will assume that mutations (or migration) from each type (or patch) to each other is possible at birth, or during the life of individuals. In this example, the absorbing state $\partial=0$ corresponds to the total extinction of the population.

We consider in our second example a cooperative birth and death process without mutation (or migration), where extinct types remain extinct forever. In this case, the absorbing states are $\partial=\mathbb{Z}_+^d\setminus\mathbb{N}^d$, where $\mathbb{N}=\{1,2,\ldots\}$.

Our last example shows how these techniques apply to discrete populations with continuous type space and Brownian genetical drift. Such multitype birth and death processes in continuous type space naturally arise in evolutionary biology [7] and the existence of a quasi-stationary distribution of similar processes has been studied in [10].

*Example 1* (Birth and death processes with mutation or migration). $\$\
We consider a $d$-dimensional birth and death process with type-dependent individual birth and death rates $X$, where individuals compete with each others with type dependent coefficients. We denote by $\lambda_{ij}> 0$ the birth rate of an individual of type $j$ from an individual of type $i$, $\mu_i> 0$ the death rate of an individual of type $i$ and by $c_{ij}>0$ the death rate of an individual of type $i$ from competition with an individual of type $j$. More precisely, if $x\in\mathbb{Z}_+^d$, denoting by $b^i(x)$ (resp. $d^i(x)$) the birth (resp. death) rate of an individual of type $i$ in the population $x$, we have $$\begin{align*}
\begin{cases}
b^i(x)=\sum_{j=1}^d \lambda_{ji}x_j, \\
d^i(x)=\mu_i x_i + \sum_{j=1}^d c_{ij} x_ix_j.
\end{cases}
\end{align*}$$ Note that $\partial=0$ is the only absorbing state for this process.

The process $X$ can be coupled with a birth and death process $Y$ such that $|X_t|\leq Y_t$ with birth and death rates $$\begin{gather}
  % \label{eq:1}
  b_n:=nd\sup_{i,j}\lambda_{ij} \geq \sup_{x\in\mathbb{Z}_+^d,\ |x|=n} \sum_{i=1}^d b^i(x) \label{eq:def-bn}\\
  d_n:=n\inf_{i}\mu_i+n^2\inf_{i,j}c_{ij}\leq \inf_{x\in\mathbb{Z}_+^d,\ |x|=n} \sum_{i=1}^d d^i(x), \label{eq:def-dn}
\end{gather}$$ where $|x|=x_1+\cdots+x_d$. We can check that $S$, defined in (eq:def-S), is finite and hence one obtains (eq:moment-expo) and (eq:expo-moment) exactly as in the proof of Theorem 10. From these inequalities, the proof of (A2) and (A1) is the same as for Theorem 10, with $K=\{x\in E,\,|x|\leq z\}\cup\{x_0\}$ and $\overline{q}=\max_{i}\mu_i+c_{ii}<\infty$.

Hence there exists a unique quasi-stationary distribution. Moreover, conditions (i–vi) hold as well as (eq:bd-1), (eq:bd-2) and (eq:bd-3).

*Example 2* (Weak cooperative birth and death process without mutation). $\$\
We consider a $d$-dimensional birth and death process with type-dependent individual birth and death rates, where individuals of the same type compete with each others and where individuals of different types cooperate with each others. Denoting by $\lambda_i\geq 0$ and $\mu_i\geq 0$ the individual birth and death rates, by $c_{ii}>0$ the intra-type individual competition rate and by $c_{ij}\geq 0$ the inter-type individual cooperation rate for any types $i\neq j$, we thus have the following multi-dimensional birth and death rates: $$\begin{align*}
\begin{cases}
b^i(x)=\lambda_i x_i + \sum_{j\neq i} c_{ij} x_ix_j\\
d^i(x)=\mu_i x_i + c_{ii} x_i^2.
\end{cases}
\end{align*}$$ This process is absorbed in $\partial=\mathbb{Z}_+^d\setminus\mathbb{N}^d$.

We assume that the inter-type cooperation is weak, relatively to the competition between individuals of same types. More formally, we assume that, for all $i\in \{1,\ldots,d\}$, $$\begin{align}
\label{eq:weak-cooperation-assumption}
\left(1-\frac{1}{d}\right)\max_{i\neq j} \frac{c_{ij}+c_{ji}}{2} < \frac{1}{\beta}
%\sum_{i=1}^d \frac{1}{\beta^2 c_{ii}},
\end{align}$$ where $\beta=\sum_{j=1}^d \frac{1}{c_{jj}}$.

We claim that there exists a unique quasi-stationary distribution and that conditions (i–vi) hold as well as (eq:bd-1), (eq:bd-2) and (eq:bd-3).

Indeed the same coupling argument as in the last example can be used with $b_n$ and $d_n$ defined as $$\begin{align*}
b_n&:= n\max_{i\in\{1,\ldots,d\}} \lambda_i +  n^2\left(1-\frac{1}{d}\right) \max_{i< j}  \frac{c_{ij}+c_{ji}}{2},\\
d_n&:= n \min_{i\in\{1,\ldots,d\}}\mu_i + \frac{n^2}{\beta}.
\end{align*}$$ From this definition, one can check that $$\begin{align*}
\sup_{x\in\mathbb{Z}_+^d,\,|x|=n}&\sum_{i=1}^d b^i(x)\leq 
\max_{i\in\{1,\ldots,d\}} \lambda_i \sum_{i=1}^d x_i +  \max_{i< j}  \frac{c_{ij}+c_{ji}}{2}\sum_{i\neq j}x_ix_j\\
&\leq n \max_{i\in\{1,\ldots,d\}} \lambda_i+ \max_{i< j}  \frac{c_{ij}+c_{ji}}{2} \left(n^2-n^2\min_{y\in \mathbb{R}_+^d, |y|=1} \sum_{i=1}^d y_i^2\right)= b_n
\end{align*}$$ and $$\begin{align*}
%d_n&:= n \min_{i\in\{1,\ldots,d\}}\mu_i + n^2 \min_{y\in \R_+^d, |y|=1} \sum_{i=1}^d c_{ii}y_i^2\\
%&\leq 
\inf_{x\in\mathbb{Z}_+^d,\,|x|=n}\sum_{i=1}^d d^i(x) 
   \geq n \min_{i\in\{1,\ldots,d\}}\mu_i + n^2 \min_{y\in \mathbb{R}_+^d, |y|=1} \sum_{i=1}^d c_{ii}y_i^2.
\end{align*}$$ Since the function $y\mapsto \sum_{i=1}^d c_{ii}y_i^2$ on $\{y\in \mathbb{R}_+^d, |y|=1\}$ reaches its minimum at $(1/c_{11},\ldots,1/c_{dd})/\beta$, we have $$\begin{align*}
\inf_{x\in\mathbb{Z}_+^d,\,|x|=n}\sum_{i=1}^d d^i(x) \geq d_n.
\end{align*}$$ Now we deduce from (eq:weak-cooperation-assumption) that $b_n/d_{n+1}$ converges to a limit smaller than 1. Hence, $$\begin{align*}
    S':=\sum_{k\geq d}\frac{1}{d_k\alpha'_k}\sum_{l\geq k} \alpha'_l <\infty,
\end{align*}$$ with $\alpha'_k=\left(\prod_{i=d}^{k-1} b_i\right)/\left(\prod_{i=d}^{k} d_i\right)$. This implies that, for any $\lambda>0$, there exists $z$ such that (eq:moment-expo) holds. Because of the cooperative assumption, the maximum absorption rate is given by $\overline{q}=\max_{i} \mu_i+c_{ii}<\infty$ and we can conclude following the proof of Theorem 10, as in Example 1.

*Example 3* (Infinite dimensional birth and death processes). $\$\
We consider a birth and death process $X$ evolving in the set ${\cal M}$ of finite point measures on $\mathbb{T}$, where $\mathbb{T}$ is the set of individual types. We refer to [10] for a study of the existence of quasi-stationary distributions for similar processes.

If $X_t=\sum_{i=1}^n \delta_{x_i}$, the population at time $t$ is composed of $n$ individuals of types $x_1,\ldots,x_n$. For simplicity, we assume that $\mathbb{T}$ is the unit torus of $\mathbb{R}^d$, $d\geq 1$, and that each individual’s type is subject to mutation during its life according to independent standard Brownian motions in $\mathbb{T}$.

We denote by $\lambda(x)> 0$ the birth rate of an individual of type $x\in\mathbb{T}$, $\mu(x)> 0$ its death rate and by $c(x,y)>0$ the death rate of an individual of type $x$ from competition with an individual of type $y$, where $\lambda$, $\mu$ and $c$ are continuous functions. More precisely, if $\xi=\sum_{i=1}^n \delta_{x_i}\in{\cal M}\setminus\{0\}$, denoting by $b(x_i,\xi)$ (resp. $d(x_i,\xi)$) the birth (resp. death) rate of an individual of type $x_i$ in the population $\xi$, we have $$\begin{align*}
\begin{cases}
b(x_i,\xi)=\lambda(x_i), \\
d(x_i,\xi)=\mu(x_i) + \int_{\mathbb{T}}c(x_i,y)d\xi(y).
\end{cases}
\end{align*}$$ This corresponds to clonal reproduction. Similarly to Example 1, we assume that the process is absorbed at $\partial=0$ (see [7] for the construction of this process).

We claim that there exists a unique quasi-stationary distribution and that conditions (i–vi) hold as well as (eq:bd-1), (eq:bd-2) and (eq:bd-3).

Indeed, one can check as in example 1 that there exists $t_0\geq 0$ such that $$\begin{align*}
\inf_{\xi\in{\cal M}}\mathbb{P}_{\xi}(|\text{Supp }X_{t_0}|=1)>0.
\end{align*}$$ Observe that for all measurable set $\Gamma\subset \mathbb{T}$, $$\begin{align*}
\mathbb{P}_{\delta_x}(X_{1}=\delta_y,\text{ with }y\in \Gamma)\geq e^{-\sup_{x\in\mathbb{T}}(b(x,\delta_x)+d(x,\delta_x))}\mathbb{P}_x(\tilde{B}_1\in \Gamma),
\end{align*}$$ where $\tilde{B}$ is a standard Brownian motion in $\mathbb{T}$. Hence, defining $\nu$ as the law of $\delta_U$, where $U$ is uniform on $\mathbb{T}$, there exists $c_1>0$ such that, for all measurable set $A\subset {\cal M}$, $$\begin{align*}
\inf_{\xi\in{\cal M}}\mathbb{P}_{\xi}(X_{t_0+1}\in A)\geq c_1\nu(A).
\end{align*}$$ This entails (A1) for the measure $\nu$. As in the two previous examples, (A2) follows from similar computations as in the proof of Theorem 10. In particular, there exists $n_0$ such that $\sup_{\xi\in\mathcal{M}}\mathbb{E}_\xi(e^{\lambda\tau_{K_{n_0}}\wedge\tau_\partial})<\infty$, where $\lambda=1+\sup_{x\in\mathbb{T}}[\mu(x)+c(x,x)]$ and $$K_{n_0}=\{\xi\in\mathcal{M},\ |\text{Supp}(\xi)|\leq n_0\}.$$ The new difficulty is to prove (eq:ineq-PB-catastrophe). Since absorption occurs only from states with one individual, this is equivalent to: there exists a constant $C>0$ such that, for all $t\geq 0$, $x_0\in\mathbb{T}$, $$\begin{equation}
  \label{eq:proof-brownian-mutation-1}
  \mathbb{P}_{\delta_{x_0}}(t<\tau_\partial)\geq C\sup_{\xi\in K_{n_0}}\mathbb{P}_\xi(t<\tau_\partial).
\end{equation}$$ If this holds, we conclude the proof as for Theorem 10.

To prove (eq:proof-brownian-mutation-1), let us first observe that the jump rate from any state of $K_{n_0}$ is uniformly bounded from above by a constant $\rho<\infty$. Hence, we can couple the process $X_t$ with an exponential r.v. $\tau$ with parameter $\rho$ independent of the Brownian motions driving the mutations in such a way that $X$ does not jump in the time interval $[0,\tau]$. For any $x\in\mathbb{T}^n$ and any Brownian motion $B$ on $\mathbb{T}^n$ independant of $\tau$, we have $$\mathbb{P}(x+B_{\tau\wedge 1}\in\Gamma)\leq \mathbb{P}(x+B_{\tau}\in\Gamma)+\mathbb{P}(x+B_{1}\in\Gamma)\leq C\text{Leb}(\Gamma),\quad\forall \Gamma\in\mathcal{B}(\mathbb{T}^n),$$ where the last inequality follows from the explicit density of $B_{\tau}$ [3, Eq. 1.0.5]. From this it is easy to deduce that there exists $C'<\infty$ such that, for all $1\leq n\leq n_0$, $A\in\mathcal{B}(K_n\setminus K_{n-1})$ and $\xi\in K_n\setminus K_{n-1}$, $$\mathbb{P}_\xi(X_{\tau\wedge 1}\in A)\leq C'\mathcal{U}_n(A),$$ where $\mathcal{U}_n$ is the law of $\sum_{i=1}^n\delta_{U_i}$, where $U_1,\ldots,U_n$ are i.i.d. uniform r.v. on $\mathbb{T}$. Since one also has $$\mathbb{P}_{\delta_{x_0}}(X_1\in A)\geq\mathbb{P}_{\delta_{x_0}}(|\text{Supp}(X_{1/2})|=n,\, X_1\in A)\geq C''\mathcal{U}_n(A),\quad\forall A\in\mathcal{B}(K_n\setminus K_{n-1})$$ for a constant $C''$ independent of $A$, we have proved that $$\mathbb{P}_{\delta_{x_0}}(X_1\in A)\geq C \sup_{\xi\in K_n\setminus K_{n-1}}\mathbb{P}_\xi(X_{\tau\wedge 1}\in A),\quad\forall A\in\mathcal{B}(K_n\setminus K_{n-1})$$ for a constant $C$ independent of $A$ and $n\leq n_0$. We can now prove (eq:proof-brownian-mutation-1): for all fixed $\xi\in
K_n\setminus K_{n-1}$, $$\begin{align*}
  \mathbb{P}_{\delta_{x_0}}(t+1<\tau_\partial) &\geq \int_{K_n\setminus K_{n-1}}\mathbb{P}_{\zeta}(t<\tau_\partial)\mathbb{P}_{\delta_{x_0}}(X_1\in d\zeta) \\
  & \geq C\int_{K_n\setminus K_{n-1}}\mathbb{P}_{\zeta}(t<\tau_\partial)\mathbb{P}_\xi(X_{\tau\wedge 1}\in d\zeta) \\
  & = C\mathbb{P}_\xi(\tau\wedge 1+t<\tau_\partial)\geq C\mathbb{P}_\xi(t+1<\tau_\partial).
\end{align*}$$

### Absorbed neutron transport process

The propagation of neutrons in fissible media is typically modeled by neutron transport systems, where the trajectory of the particle is composed of straight exponential paths between random changes of directions [14, 39]. An important problem to design nuclear devices is the so-called shielding structure, aiming to protect humans from ionizing particles. It is in particular crucial to compute the probability that a neutron exits the shielding structure $D$ before its absorption by the medium [2]. This question is of course related to the quasi-stationary behavior of neutron tranport, where absorption corresponds to the exit of a neutron from $D$.

We consider a piecewise-deterministic process of neutron transport with constant velocity. Let $D$ be an open connected bounded domain of $\mathbb{R}^2$, let $S^2$ be the unit sphere of $\mathbb{R}^2$ and $\sigma(du)$ be the uniform probability measure on $S^2$. We consider the Markov process $(X_t,V_t)_{t\geq 0}$ in $D\times S^2$ constructed as follows: $X_t=\int_0^t V_s\,ds$ and the velocity $V_t\in S^2$ is a pure jump Markov process, with constant jump rate $\lambda>0$ and uniform jump probability distribution $\sigma$. In other words, $V_t$ jumps to i.i.d. uniform values in $S^2$ at the jump times of a Poisson process. At the first time where $X_t\not\in D$, the process immediately jumps to the cemetery point $\partial$, meaning that the process is absorbed at the boundary of $D$. An example of path of the process $(X,V)$ is shown in Fig. 1. For all $x\in D$ and $u\in S^2$, we denote by $\mathbb{P}_{x,u}$ (resp. $\mathbb{E}_{x,u}$) the distribution of $(X,V)$ conditionned on $(X_0,V_0)=(x,u)$ (resp. the expectation with respect to $\mathbb{P}_{x,u}$).

**Figure 1:** A sample path of the neutron transport process $(X,V)$. The times $J_1<J_2<\ldots$ are the successive jump times of $V$.

*Remark 5*. The assumptions of contant velocity, uniform jump distribution, uniform jump rates and on the dimension of the process can be relaxed but we restrict here to the simplest case to illustrate how conditions (A1) and (A2) can be checked. In particular, it is easy to extend our results to variants of the process where, for instance, the jump measure for $V$ may depend on the state of the process, provided this measure is absolutely continuous w.r.t. $\sigma$ with density uniformly bounded from above and below.

We denote by $\partial D$ the boundary of the domain $D$, $\text{diam}(D)$ its diameter, and for all $A\subset\mathbb{R}^2$ and $x\in\mathbb{R}^2$, by $d(x,A)$ the distance of $x$ to the set $A$: $d(x,A)=\inf_{y\in A}|x-y|$. We also denote by $B(x,r)$ the open ball of $\mathbb{R}^2$ centered at $x$ with radius $r$. We assume that the domain $D$ is connected and smooth enough, in the following sense.

##### Assumption (B)

We assume that there exists $\varepsilon>0$ such that

- $D_{\varepsilon}:=\{x\in D:d(x,\partial D)>\varepsilon\}$ is non-empty and connected;

- there exists $0<s_\varepsilon<t_\varepsilon$ and $\underline{\sigma}>0$ such that, for all $x\in D\setminus
    D_\varepsilon$, there exists $K_x\subset S^2$ measurable such that $\sigma(K_x)\geq \underline{\sigma}$ and for all $u\in K_x$, $x+su\in D_\varepsilon$ for all $s\in[s_\varepsilon,t_\varepsilon]$ and $x+su\not\in \partial D$ for all $s\in[0,s_\varepsilon]$.

As illustrated by Fig. 2, assumption (B2) means that, for all $x \in D\setminus D_\varepsilon$, the set $$L_x:=\left\{y\in\mathbb{R}^2:|y-x|\in[s_\varepsilon,t_\varepsilon]\text{\ and\
}\frac{y-x}{|y-x|}\in K_x\right\}$$ is included in $D_\varepsilon$ and has Lebesgue measure larger than $\frac{\underline{\sigma}}{2}(t_\varepsilon^2-s_\varepsilon^2)>0$.

**Figure 2:** The sets $K_x$ and $L_x$ of Assumption (B2).

These assumptions are true for example if $\partial D$ is a $C^2$ connected compact manifold, since then the so-called interior sphere condition entails the existence of a cone $K_x$ satisfying (B2) provided $\varepsilon$ is small enough compared to the maximum curvature of the manifold.

**Theorem 12**. *Assumption (B) implies (i–vi) in Theorem 4.*

*Proof.* In all the proof, we will make use of the following notation: for all $k\geq 1$, let $J_k$ be the $k$-th jump time of $V_t$ (the absorption time is not considered as a jump, so $J_{k+1}=\infty$ if $J_k<\infty$ and $X_t$ hits $\partial D$ after $J_k$ and before the $(k+1)$-th jump of $V_t$).

Let us first prove (A1). The following properties are easy consequences of the boundedness of $D$ and Assumption (B).

**Lemma 13**.

\(i\)  
*There exists $n\geq 1$ and $x_1,\ldots,x_n\in D_{\varepsilon}$ such that $D_{\varepsilon}\subset\bigcup_{i=1}^n
    B(x_i,\varepsilon/16)$.*

\(ii\)  
*For all $x,y\in D_{\varepsilon}$, there exists $m\leq n$ and $i_1,\ldots, i_m$ distinct in $\{1,\ldots,n\}$ such that $x\in B(x_{i_1},\varepsilon/16)$, $y\in B(x_{i_m},\varepsilon/16)$ and for all $1\leq j\leq m-1$, $B(x_{i_j},\varepsilon/16)\cap B(x_{i_{j+1}},\varepsilon/16)\not=\emptyset$.*

The next lemma is proved just after the current proof.

**Lemma 14**. *For all $x\in D$, $u\in S^2$ and $t>0$ such that $d(x,\partial D)>t$, the law of $(X_t,V_t)$ under $\mathbb{P}_{x,u}$ satisfies $$\mathbb{P}_{x,u}(X_t\in dz,\,V_t\in dv)\geq \frac{\lambda^2 e^{-\lambda t}}{4\pi t}\, \frac{(t-|z-x|)^2}{t+|z-x|}\mathds{1}_{z\in
    B(x,t)}\Lambda(dz)\sigma(dv),$$ where $\Lambda$ is Lebesgue’s measure on $\mathbb{R}^2$.*

This lemma has the following immediate consequence. Fix $i\not=j$ in $\{1,\ldots,n\}$ such that $B(x_i,\varepsilon/16)\cap
B(x_j,\varepsilon/16)\not=\emptyset$. Then, for all $x\in B(x_i,\varepsilon/16)$ and $u\in S^2$, $$\mathbb{P}_{x,u}(X_{\varepsilon/2}\in dz,\,V_{\varepsilon/2}\in dv)\geq C_\varepsilon\mathds{1}_{B(x_j,\varepsilon/8)\cup
  B(x_i,\varepsilon/8)}(z)\Lambda(dz)\,\sigma(dv),$$ for a constant $C_\varepsilon>0$ independent of $x$, $i$ and $j$.

Combining this result with Lemma 13, one easily deduces that for all $x\in D_\varepsilon$, $u\in S^2$ and $m\geq n$, $$\begin{equation*}
  % \label{eq:neutron-1}
  \mathbb{P}_{x,u}(X_{m\varepsilon/2}\in dz,\,V_{m\varepsilon/2}\in dv)\geq
  C_\varepsilon c^{m-1}_\varepsilon\mathds{1}_{D_\varepsilon}(z)\Lambda(dz)\,\sigma(dv),
\end{equation*}$$ where $c_\varepsilon=C_\varepsilon\Lambda(B(\varepsilon/16))=C_\varepsilon\pi\varepsilon^2/256$. Proceeding similarly, but with a first time step of length in $[\varepsilon/2,\varepsilon)$, we can also deduce from Lemma 14 that, for all $t\geq n\varepsilon/2$, $$\begin{equation}
  \label{eq:neutron-1}
  \mathbb{P}_{x,u}(X_{t}\in dz,\,V_{t}\in dv)\geq C'_\varepsilon c^{\lfloor
    2t/\varepsilon\rfloor-1}_\varepsilon\mathds{1}_{D_\varepsilon}(z)\Lambda(dz)\,\sigma(dv)
\end{equation}$$ for a contant $C'_\varepsilon>0$.

This entails (A1) with $\nu$ the uniform probability measure on $D_\varepsilon\times S^2$ and any $t_0\geq n\varepsilon/2$, but only for initial conditions in $D_\varepsilon\times S^2$.

Now, assume that $x\in D\setminus D_\varepsilon$ and $u\in S^2$. Let $$s=\inf\{t\geq 0: x+tu\in D_\varepsilon\cup\partial D\}.$$ If $x+su\in \partial D_\varepsilon$, then $\mathbb{P}_{x,u}(X_{s}\in \partial D_\varepsilon)\geq e^{-\lambda s}\geq
e^{-\lambda\,\text{diam}(D)}$, and thus, combining this with (eq:neutron-1), for all $t> n\varepsilon/2$, $$\begin{multline*}
  \mathbb{P}_{x,u}(X_{s+t}\in dz,\,V_{s+t}\in dv\mid s+t<\tau_\partial)\geq
  \mathbb{P}_{x,u}(X_{s+t}\in dz,\,V_{s+t}\in dv) \\ \geq
  e^{-\lambda\,\text{diam}(D)} C'_\varepsilon c^{\lfloor 2t/\varepsilon\rfloor-1}_\varepsilon\mathds{1}_{D_\varepsilon}(z)\Lambda(dz)\,\sigma(dv).
\end{multline*}$$ If $x+su\in\partial D$, $$\begin{align*}
  \mathbb{P}_{x,u}(X_{t_\varepsilon}\in D_\varepsilon,\,t_\varepsilon<\tau_\partial) & \geq
  \mathbb{P}(J_1<s\wedge(t_\varepsilon-s_\varepsilon),\,V_{J_1}\in K_{x+uJ_1},\,J_2>t_\varepsilon) \\ & \geq
  \underline{\sigma}e^{-\lambda t_\varepsilon} \mathbb{P}(J_1<s\wedge(t_\varepsilon-s_\varepsilon)).
\end{align*}$$ Hence (eq:neutron-1) entails, for all $t\geq n\varepsilon/2$ such that $t+t_\varepsilon\geq s$, $$\begin{multline*}
  \mathbb{P}_{x,u}(X_{t_\varepsilon+t}\in dz,\,V_{t_\varepsilon+t}\in dv\mid t_\varepsilon+t<\tau_\partial) \\ 
  \begin{aligned}
    & \geq \frac{\mathbb{P}_{x,u}(X_{t_\varepsilon}\in D_\varepsilon,\,t_\varepsilon<\tau_\partial,\,X_{t_\varepsilon+t}\in
      dz,\,V_{t_\varepsilon+t}\in dv)}{\mathbb{P}_{x,u}(t+t_\varepsilon<\tau_\partial)} % \\ & \geq \frac{\mathbb{P}_{x,u}(X_{t_\varepsilon}\in
      % D_\varepsilon,\,t_\varepsilon<\tau_\d,\,X_{s+t}\in dz,\,V_{s+t}\in dv)}{\mathbb{P}_{x,u}(t_\varepsilon<\tau_\d)}
    \\ & \geq \frac{\mathbb{P}(J_1<s\wedge(t_\varepsilon-s_\varepsilon))}{\mathbb{P}(J_1<s)}
    \underline{\sigma}e^{-\lambda t_\varepsilon} c^{\lfloor
      2t/\varepsilon\rfloor+1}_\varepsilon\mathds{1}_{D_\varepsilon}(z)\Lambda(dz)\,\sigma(dv).
  \end{aligned}
\end{multline*}$$ Since $t_\varepsilon\leq \text{diam}(D)$, we have for all $0<s\leq \text{diam}(D)$ $$\frac{\mathbb{P}(J_1<s\wedge(t_\varepsilon-s_\varepsilon))}{\mathbb{P}(J_1<s)}\geq
\frac{1-e^{-\lambda(t_\varepsilon-s_\varepsilon)}}{1-e^{-\lambda\,\text{diam}(D)}}>0.$$ Hence, we have proved (A1) with $\nu$ the uniform probability measure on $D_\varepsilon\times S^2$ and $t_0=\frac{n\varepsilon}{2}+\text{diam}(D)$.

Now we come to the proof of (A2). This can be done in two steps: first, we prove that for all $x\in D$ and $u\in S^2$, $$\begin{equation}
  \label{eq:neutron-3}
  \mathbb{P}_{x,u}(J_4<\infty,\,X_{J_4}\in dz)\leq C\mathds{1}_D(z)\Lambda(dz)
\end{equation}$$ for some constant $C$ independent of $x$ and $u$; second $$\begin{equation}
  \label{eq:neutron-2}
  \mathbb{P}_\nu(J_1<\infty,\,X_{J_1}\in dz)\geq c\mathds{1}_D(z)\Lambda(dz)
\end{equation}$$ for some constant $c>0$.

Since for all $k\geq 1$, conditionally on $\{J_k<\infty\}$, $V_{J_k}$ is uniformly distributed on $S^2$ and independent of $X_{J_k}$, this is enough to conclude as follows: by (eq:neutron-3) and the inequality $J_4\leq 4\,\text{diam}(D)$ a.s. on $\tau_\partial>t$, for all $t\geq
4\,\text{diam}(D)$, $$\begin{align*}
  \mathbb{P}_{x,u}(t<\tau_\partial) & \leq\mathbb{E}_{x,u}[\mathbb{P}_{X_{J_4},V_{J_4}}(t-4\,\text{diam}(D)<\tau_\partial)] \\ & \leq
  C\iint_D\int_{S^2}\mathbb{P}_{z,v}(t-4\,\text{diam}(D)<\tau_\partial)\sigma(dv)\Lambda(dz).
\end{align*}$$ Similarly, (eq:neutron-2) entails that, for all $t\geq \text{diam}(D)$, $$\mathbb{P}_\nu(t<\tau_\partial)\geq c\iint_D\int_{S^2}\mathbb{P}_{z,v}(t<\tau_\partial)\sigma(dv)\Lambda(dz),$$ and thus, for all $t\geq 5\,\text{diam}(D)$, $$\mathbb{P}_{x,u}(t<\tau_\partial)\leq\frac{C}{c}\mathbb{P}_\nu(t-4\,\text{diam}(D)<\tau_\partial).$$ Now, it follows from (A1) that $\mathbb{P}_\nu((X_{t_0},V_{t_0})\in\cdot)\geq c_1\mathbb{P}_\nu(t_0<\tau_\partial)\nu(\cdot)$ and thus $$\begin{align*}
  \mathbb{P}_\nu(t-4\,\text{diam}(D)+t_0<\tau_\partial) & =\mathbb{E}_\nu[\mathbb{P}_{X_{t_0},V_{t_0}}(t-4\,\text{diam}(D)<\tau_\partial)] \\ &
  \geq c_1\mathbb{P}_\nu(t-4\,\text{diam}(D)<\tau_\partial).
\end{align*}$$ Iterating this inequality as needed completes the proof of (A2).

So it only remains to prove (eq:neutron-3) and (eq:neutron-2). We start with (eq:neutron-3). We denote by $(\hat{X}_t,\hat{V}_t)_{t\geq 0}$ the neutron transport process in $\hat{D}=\mathbb{R}^2$, coupled with $(X,V)$ such that $\hat{X}_t=X_t$ and $\hat{V}_t=V_t$ for all $t<\tau_\partial$. We denote by $\hat{J}_1<\hat{J}_2<\ldots$ the jumping times of $\hat{V}$. It is clear that $\hat{J}_k=J_k$ for all $k\geq 1$ such that $J_k<\infty$.

Now, $\hat{X}_{\hat{J}_4}=Y_1+Y_2+Y_3+Y_4$, where the r.v. $Y_1,\ldots,Y_4$ are independent, $Y_1=x+u Z$, where $Z$ is an exponential r.v. of parameter $\lambda$, and $Y_2,Y_3,Y_4$ are all distributed as $V Z$, where $V$ is uniform on $S^2$ and independent of $Z$. Using the change of variable from polar to Cartesian coordinates, one checks that $VZ$ has density $g(z)=\frac{\lambda
  e^{-\lambda|z|}}{2\pi|z|}$ w.r.t. $\Lambda(dz)$, so that $g\in L^{3/2}(\mathbb{R}^2)$. Applying twice Young’s inequality, one has $g*g*g\in L^\infty(\mathbb{R}^2)$. Hence, for all $f\in \mathcal{B}(\mathbb{R}^2)$, $$\mathbb{E}_{x,u}[f(X_{J_4});\,J_4<\tau_\partial]\leq\mathbb{E}[f(\hat{X}_{\hat{J}_4})]\leq \|g*g*g\|_{\infty}\iint_{\mathbb{R}^2}f(z)\Lambda(dz).$$ Hence (eq:neutron-3) is proved.

We finally prove (eq:neutron-2). For all $x,y\in\mathbb{R}^2$, we denote by $[x,y]$ the segment delimited by $x$ and $y$. For all $f\in\mathcal{B}(\mathbb{R}^2)$, $$\begin{align*}
  \mathbb{E}_\nu[f(X_{J_1});\,J_1<\infty] & =\iint_{D_\varepsilon}\frac{\Lambda(dx)}{\Lambda(D_\varepsilon)}\int_{S^2}\sigma(du)\int_0^\infty
  \mathds{1}_{[x,x+su]\subset D}\,\lambda e^{-\lambda s}f(x+su)\,ds \\
  & =\iint_{D_\varepsilon}\frac{\Lambda(dx)}{\Lambda(D_\varepsilon)}\iint_{D}\Lambda(dz)\mathds{1}_{[x,z]\subset
    D}\,\frac{\lambda e^{-\lambda |z-x|}}{2\pi|z-x|}f(z) \\
  & \geq \frac{\lambda e^{-\lambda\,\text{diam}(D)}}{2\pi\text{diam}(D) \Lambda(D_\varepsilon)}\iint_{D}\Lambda(dz) f(z)\iint_{D_\varepsilon}\Lambda(dx)\mathds{1}_{[x,z]\subset
    D}.
\end{align*}$$ Now, for all $z\in D\setminus D_\varepsilon$, using assumption (B2), $$\iint_{D_\varepsilon}\mathds{1}_{[x,z]\subset
  D}\,\Lambda(dx)\geq\Lambda(L_z)\geq\frac{\underline{\sigma}}{2}(t_\varepsilon^2-s_\varepsilon^2),$$ and for all $z\in D_\varepsilon$, $$\iint_{D_\varepsilon}\mathds{1}_{[x,z]\subset
  D}\,\Lambda(dx)\geq\Lambda(D_\varepsilon\cap B(z,\varepsilon)).$$ Since the map $z\mapsto\Lambda(D_\varepsilon\cap B(z,\varepsilon))$ is continuous and positive on the compact set $\overline{D_\varepsilon}$, we have proved (eq:neutron-2). ◻

*Proof of Lemma 14.* Using twice the relation: for all bounded measurable $f$, $k\geq 1$, $t\geq 0$, $x\in D$ and $u\in S^2$, $$\begin{multline*}
  \mathbb{E}_{x,u}[f(X_t,V_t);J_k\leq t<J_{k+1}] \\ =\int_0^t ds\lambda e^{-\lambda
    s}\int_{S^2}\sigma(dv)\mathbb{E}_{x+su,v}[f(X_{t-s},V_{t-s});J_{k-1}\leq t-s< J_k],
\end{multline*}$$ we obtain $$\begin{multline*}
  \mathbb{E}_{x,u}[f(X_t,V_t);J_2\leq t< J_3]=\lambda^2 e^{-\lambda t} \\ \int_{S^2}\sigma(dv) \int_{S^2}\sigma(dw)
  \int_0^t ds\int_0^{t-s} d\theta f(x+su+\theta v+(t-s-\theta)w,w).
\end{multline*}$$ For all $x,y,z\in \mathbb{R}^2$, we denote by $[x,y,z]$ the triangle of $\mathbb{R}^2$ delimited by $x$, $y$ and $z$. Using the well-known fact that a point in $[x,y,z]$ with barycentric coordinates distributed uniformly on the simplex is distributed uniformly on $[x,y,z]$, we deduce that $$\begin{multline*}
  \mathbb{E}_{x,u}[f(X_t,V_t);J_2\leq t< J_3] \\ =\frac{\lambda^2t^2}{2} e^{-\lambda t} \int_{S^2}\sigma(dv)
  \int_{S^2}\sigma(dw)\iint_{[u,v,w]} f(x+tz,w)\,\frac{\Lambda(dz)}{\Lambda([u,v,w])}.
\end{multline*}$$

Now, for all $u,v,w\in S^2$, $$\Lambda([u,v,w])=\frac{1}{2}|u-w|\,|v-v'|\leq |u-w|,$$ where $v'$ is the orthogonal projection of $v$ on the line $(u,w)$ (see fig. 3), and where we used the fact that $|v-v'|\leq 2$.

**Figure 3:** The triangle $[u,v,w]$ and the point $v'$.

Moreover, for fixed $t\geq 0$, $x\in D$, $u,w\in S^2$, $$\begin{multline*}
  \int_{S^2}\sigma(dv)\iint_{[u,v,w]}
  f(x+tz,w)\,\Lambda(dz) =\frac{1}{2\pi}\int_0^{2\pi}d\theta\iint_{[u,v_\theta,w]}f(x+tz,w)\Lambda(dz) \\
  \begin{aligned}
    & =\frac{1}{2\pi}\int_0^{2\pi}d\theta\iint_{B(1)}f(x+tz,w)\mathds{1}_{z\in[u,v_\theta,w]}\Lambda(dz) \\
    & =\iint_{B(1)} f(x+tz,w)\frac{\wideparen{u_zw_z}}{2\pi}\Lambda(dz), % \\
    % & \geq\iint_{|z|\leq \delta} f(x+tz,w)\frac{\wideparen{u_zw_z}}{2\pi}\Lambda(dz)
  \end{aligned}
\end{multline*}$$ where $v_\theta=(\cos\theta,\sin\theta)\in\mathbb{R}^2$, $B(r)$ is the ball centered at 0 of radius $r$ of $\mathbb{R}^2$, $u_z$ (resp. $w_z$) is the symmetric of $u$ (resp. $w$) with respect to $z$ in $S^2$ (see Fig. 4) and $\wideparen{uv}$ is the length of the arc between $u$ and $v$ in $S^2$.

**Figure 4:** Definition of $u_z$, $w_z$, $\wideparen{u_zw_z}$, $z_0$, $u_0$ and $w_0$. The angle marked $\rrparenthesis$ is larger than the one marked $)$.

Fix $0<\delta<1$, and let $z_0$ be the farthest point in $B(\delta)$ from $\{u,w\}$ (this point is unique except when the segment $[u,w]$ between $u$ and $w$ is a diameter of $S^2$). We set $u_0=u_{z_0}$ and $w_0=w_{z_0}$ (see Fig. 4). Note that Thales’ theorem implies that $$|u_0-w_0|=\frac{1-\delta}{1+\delta}|u-w|.$$ Then, for any $z\in B(\delta)$, we have $\widehat{uz_0w}\leq\widehat{uzw}$, where $\widehat{xyz}$ is the measure of the angle formed by the segments $[y,x]$ and $[y,z]$. Since in addition $|z_0-u_0|=|z_0-w_0|\leq 1$ and $|z-u_z|\wedge|z-w_z|\geq 1-\delta$, Thales’ theorem yields $$\frac{|u_z-w_z|}{1-\delta}\geq |u_0-w_0|.$$ Puting everything together, we deduce that $$\begin{align*}
  \mathbb{E}_{x,u}[f(X_t,V_t); & J_2\leq t< J_3] \\
  & \geq\frac{\lambda^2t^2}{4\pi} e^{-\lambda t} \int_{S^2}\sigma(dw)\iint_{B(1)}f(x+tz,w)\frac{|u_z-w_z|}{|u-w|}\Lambda(dz) \\
  & \geq\frac{\lambda^2t^2}{4\pi} e^{-\lambda t} \int_{S^2}\sigma(dw)\iint_{B(1)}f(x+tz,w)\frac{(1-|z|)^2}{1+|z|}\Lambda(dz).
\end{align*}$$ This ends the proof of Lemma 14. ◻

## Quasi-stationary distribution: proofs of the results of Section 2

This section is devoted to the proofs of Theorem 4 (Sections 5.1 and 5.2), Corollary 5 (Section 5.3), Proposition 6 (Section 5.4) and Corollary 7 (Section 5.5). In Theorem 4, the implications (iii)$\Rightarrow$(i)$\Rightarrow$(ii) and (iv)$\Rightarrow$(v)$\Rightarrow$(vi) are obvious so we only need to prove (ii)$\Rightarrow$(iv) and (vi)$\Rightarrow$(iii).

### (ii) implies (iv)

Assume that $X$ satisfies Assumption (A’). We shall prove the result assuming (A1’) holds for $t_0=1$. The extension to any $t_0$ is immediate.

*Step 1: control of the distribution at time 1, conditionally on non-absorption at a later time.*\
Let us show that, for all $t\geq 1$ and for all $x_1,x_2\in E$, there exists a probability measure $\nu^t_{x_1,x_2}$ on $E$ such that, for all measurable set $A\subset E$, $$\begin{align}
\label{eq:control-of-distribution}
\mathbb{P}_{x_i}\left(X_1\in A\mid t<\tau_\partial\right)\geq c_1c_2\nu^t_{x_1,x_2}(A),\text{ for }i=1,2.
\end{align}$$ Fix $x_1,x_2\in E$, $i\in\{1,2\}$, $t\geq 1$ and a measurable subset $A\subset E$. Using the Markov property, we have $$\begin{align*}
\mathbb{P}_{x_i}\left(X_1\in A\text{ and }t<\tau_\partial\right)
&=\mathbb{E}_{x_i}\left[\mathds{1}_A(X_1)\mathbb{P}_{X_1}\left(t-1<\tau_{\partial}\right)\right]\\
&=\mathbb{E}_{x_i}\left[\mathds{1}_A(X_1)\mathbb{P}_{X_1}\left(t-1<\tau_{\partial}\right)\mid 1<\tau_{\partial}\right]\mathbb{P}_{x_i}\left(1<\tau_{\partial}\right)\\
&\geq c_1\nu_{x_1,x_2}\left(\mathds{1}_A(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)\mathbb{P}_{x_i}\left(1<\tau_{\partial}\right),
\end{align*}$$ by Assumption (A1’). Dividing both sides by $\mathbb{P}_{x_i}\left(t<\tau_{\partial}\right)$, we deduce that $$\begin{align*}
\mathbb{P}_{x_i}\left(X_1\in A\mid t<\tau_\partial\right)
&\geq 
c_1\nu_{x_1,x_2}\left(\mathds{1}_A(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)
\frac{\mathbb{P}_{x_i}\left(1<\tau_{\partial}\right)}
{\mathbb{P}_{x_i}\left(t<\tau_{\partial}\right)}.
\end{align*}$$ Using again the Markov property, we have $$\begin{align*}
\mathbb{P}_{x_i}\left(t<\tau_{\partial}\right)\leq \mathbb{P}_{x_i}\left(1<\tau_{\partial}\right)\sup_{y\in E}\mathbb{P}_y\left(t-1<\tau_{\partial}\right),
\end{align*}$$ so that $$\begin{align*}
\mathbb{P}_{x_i}\left(X_1\in A\mid t<\tau_\partial\right)
&\geq c_1
\frac{\nu_{x_1,x_2}\left(\mathds{1}_A(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}
{\sup_{y\in E}\mathbb{P}_y\left(t-1<\tau_{\partial}\right)}.
\end{align*}$$ Now Assumption (A2’) implies that the non-negative measure $$\begin{align*}
B\mapsto \frac{\nu_{x_1,x_2}\left(\mathds{1}_B(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}
{\sup_{y\in E}\mathbb{P}_y\left(t-1<\tau_{\partial}\right)}
\end{align*}$$ has a total mass greater than $c_2$. Therefore (eq:control-of-distribution) holds with $$\begin{align*}
\nu^t_{x_1,x_2}(B)= \frac{\nu_{x_1,x_2}\left(\mathds{1}_B(\cdot)\mathbb{P}_{\cdot}\left(t-1<\tau_{\partial}\right)\right)}
{\mathbb{P}_{\nu_{x_1,x_2}}\left(t-1<\tau_{\partial}\right)}
\end{align*}$$

*Step 2: exponential contraction for Dirac initial distributions*\
We now prove that, for all $x,y\in E$ and $T\geq 0$ $$\begin{align}
\label{eq:thm1-step2}
\left\|\mathbb{P}_x\left(X_T\in \cdot\mid T<\tau_{\partial}\right)-\mathbb{P}_y\left(X_T\in \cdot\mid T<\tau_{\partial}\right)\right\|_{TV}\leq 2(1-c_1c_2)^{\lfloor T \rfloor}.
\end{align}$$ Let us define, for all $0 \leq s \leq
 t\leq T$ the linear operator $R_{s,t}^T$ by $$\begin{align*}
  R_{s,t}^T f(x)&= \mathbb{E}_x(f(X_{t-s})\mid T-s< \tau_{\partial})\\
                &= \mathbb{E}(f(X_{t})\mid X_s=x,\ T< \tau_{\partial}),
\end{align*}$$ by the Markov property. For any $T>0$, the family $(R_{s,t}^T)_{0\leq s\leq t\leq T}$ is a Markov semi-group: we have, for all $0\leq u\leq s\leq t\leq T$ and all bounded measurable function $f$, $$\begin{equation*}
   R_{u,s}^T (R_{s,t}^T f)(x) = R_{u,t}^T f(x).
   %\EE_x(\EE_{X_{s-u}}(f(X_{t-s})\ |\ T-s< \tau_{\partial}) \ |\ T-u< \tau_{\partial}).
\end{equation*}$$ This can be proved as Lemma 12.2.2 in [15] or by observing that a Markov process conditioned by an event in its tail $\sigma$-field remains Markovian (but no longer time-homogeneous).

For any $x_1,x_2\in E$, we have by (eq:control-of-distribution) that $\delta_{x_i} R_{s,s+1}^T-c_1 c_2\nu^{T-s}_{x_1,x_2}$ is a positive measure whose mass is $1-c_1 c_2$, for $i=1,2$. We deduce that $$\begin{multline*}
   \left\|\delta_{x_1} R_{s,s+1}^T-\delta_{x_2} R_{s,s+1}^T \right\|_{TV}\\
   \begin{aligned}
   &\leq
   \|\delta_{x_1} R_{s,s+1}^T - c_1 c_2 \nu^{T-s}_{x_1,x_2}\|_{TV}
   +\|\delta_{x_2} R_{s,s+1}^T - c_1 c_2 \nu^{T-s}_{x_1,x_2}\|_{TV}\\
   &\leq
   2(1-c_1 c_2).
   \end{aligned}
\end{multline*}$$

Let $\mu_1,\mu_2$ be two mutually singular probability measures on $E$ and any $f\geq 0$, we have $$\begin{align*}
   \left\|\mu_1 R_{s,s+1}^T-\mu_2 R_{s,s+1}^T \right\|_{TV}
   &\leq \iint_{E^2} 
   \left\|\delta_{x} R_{s,s+1}^T-\delta_{y} R_{s,s+1}^T \right\|_{TV}
   d\mu_1\otimes d\mu_2(x,y)\\
   &\leq 2(1-c_1c_2)=(1-c_1c_2)\|\mu_1-\mu_2\|_{TV}.
\end{align*}$$

Now if $\mu_1$ and $\mu_2$ are any two different probability measures (not necessarily mutually singular), one can apply the previous result to the mutually singular probability measures $\frac{(\mu_1-\mu_2)_+}{(\mu_1-\mu_2)_+(E)}$ and $\frac{(\mu_1-\mu_2)_-}{(\mu_1-\mu_2)_-(E)}$. Then $$\begin{multline*}
  \left\|\frac{(\mu_1-\mu_2)_+}{(\mu_1-\mu_2)_+(E)} R_{s,s+1}^T-\frac{(\mu_1-\mu_2)_-}{(\mu_1-\mu_2)_-(E)} R_{s,s+1}^T \right\|_{TV}\\
   \leq (1-c_1 c_2) \left\|\frac{(\mu_1-\mu_2)_+}{(\mu_1-\mu_2)_+(E)}-\frac{(\mu_1-\mu_2)_-}{(\mu_1-\mu_2)_-(E)}\right\|_{TV}.
\end{multline*}$$ Since $\mu_1(E)=\mu_2(E)=1$, we have $(\mu_1-\mu_2)_+(E)=(\mu_1-\mu_2)_-(E)$. So multiplying the last inequality by $(\mu_1-\mu_2)_+(E)$, we deduce that $$\begin{multline*}
   \|(\mu_1-\mu_2)_+ R_{s,s+1}^T-(\mu_1-\mu_2)_- R_{s,s+1}^T \|_{TV}\\
   \leq (1-c_1c_2) \|(\mu_1-\mu_2)_+-(\mu_1-\mu_2)_-\|_{TV}.
\end{multline*}$$ Since $(\mu_1-\mu_2)_+-(\mu_1-\mu_2)_-=\mu_1-\mu_2$, we obtain $$\begin{equation*}
 \label{eq:ergodicite1}
   \|\mu_1 R_{s,s+1}^T-\mu_2 R_{s,s+1}^T \|_{TV}\leq (1-c_1c_2) \|\mu_1-\mu_2\|_{TV}.
\end{equation*}$$ Using the semi-group property of $(R_{s,t}^T)_{s,t}$, we deduce that, for any $x,y\in E$, $$\begin{align*}
   \|\delta_x R_{0,T}^T - \delta_y R_{0,T}^T\|_{TV}
   &=\|\delta_x R^T_{0,T-1} R_{T-1,T}^T - \delta_y R_{0,T-1}^T R_{T-1,T}^T\|_{TV}\\
           &\leq \left(1-c_1c_2\right)\|\delta_x R_{0,T-1}^T - \delta_y R_{0,T-1}^T\|_{TV}\\
           &\leq\ \ldots\ \leq  2 \left(1-c_1c_2\right)^{\lfloor T\rfloor}.
\end{align*}$$ By definition of $R_{0,T}^T$, this inequality immediately leads to (eq:thm1-step2).

*Step 3: exponential contraction for general initial distributions*\
We prove now that inequality (eq:thm1-step2) extends to any pair of initial probability measures $\mu_1,\mu_2$ on $E$, that is, for all $T\geq 0$, $$\begin{align}
\label{eq:thm1-step3}
\left\|\mathbb{P}_{\mu_1}\left(X_T\in \cdot\mid T<\tau_{\partial}\right)-\mathbb{P}_{\mu_2}\left(X_T\in \cdot\mid T<\tau_{\partial}\right)\right\|_{TV}\leq 2(1-c_1c_2)^{\lfloor T \rfloor}.
\end{align}$$ Let $\mu_1$ be a probability measure on $E$ and $x\in E$. We have $$\begin{align*}
  &\|\mathbb{P}_{\mu_1}(X_T\in\cdot\mid T<\tau_\partial)-\mathbb{P}_{x}(X_T\in\cdot\mid T<\tau_\partial)\|_{TV}\\
  &=\frac{1}{\mathbb{P}_{\mu_1}(T<\tau_\partial)}\|\mathbb{P}_{\mu_1}(X_T\in\cdot)-\mathbb{P}_{\mu_1}(T<\tau_\partial)\mathbb{P}_{x}(X_T\in\cdot\mid T<\tau_\partial)\|_{TV}\\
  &\leq
  \frac{1}{\mathbb{P}_{\mu_1}(T<\tau_\partial)} \int_{y\in E}
  \|\mathbb{P}_{y}(X_T\in\cdot)-\mathbb{P}_{y}(T<\tau_\partial)\mathbb{P}_x(X_T\in\cdot\mid T<\tau_\partial)\|_{TV}d\mu_1(y)\\
  &\leq   \frac{1}{\mathbb{P}_{\mu_1}(T<\tau_\partial)} \int_{y\in E}
  \mathbb{P}_{y}(T<\tau_\partial)\|\mathbb{P}_{y}(X_T\in\cdot\mid T<\tau_\partial)-\mathbb{P}_x(X_T\in\cdot\mid T<\tau_\partial)\|_{TV}d\mu_1(y)\\
  &\leq  \frac{1}{\mathbb{P}_{\mu_1}(T<\tau_\partial)} \int_{y\in E}
  \mathbb{P}_{y}(T<\tau_\partial) 2 (1-c_1c_2)^{\lfloor T\rfloor}d\mu_1(y)\\
  &\leq 2 (1-c_1c_2)^{\lfloor T\rfloor}.
\end{align*}$$ The same computation, replacing $\delta_x$ by any probability measure, leads to (eq:thm1-step3).

*Step 4: existence and uniqueness of a quasi-stationary distribution for $X$.*\
Let us first prove the uniqueness of the quasi-stationary distribution. If $\alpha_1$ and $\alpha_2$ are two quasi-stationary distributions, then we have $\mathbb{P}_{\alpha_i}(X_t\in\cdot|t<
\tau_{\partial})=\alpha_i$ for $i=1,2$ and any $t\geq 0$. Thus, we deduce from inequality (eq:thm1-step3) that $$\begin{equation*}
  \|\alpha_1-\alpha_2\|_{TV}\leq 2 (1-c_1c_2)^{\lfloor t\rfloor},\ \forall t\geq 0,
\end{equation*}$$ which yields $\alpha_1=\alpha_2$.

Let us now prove the existence of a QSD. By [28, Proposition 1], this is equivalent to prove the existence of a quasi-limiting distribution for $X$. So we only need to prove that $\mathbb{P}_x(X_t\in\cdot|t<\tau_{\partial})$ converges when $t$ goes to infinity, for some $x\in E$. We have, for all $s,t\geq 0$ and $x\in E$, $$\begin{align}
 \mathbb{P}_x\left(X_{t+s}\in\cdot\mid t+s<\tau_{\partial}\right)
 &=\frac{\delta_x P_{t+s}}{\delta_x P_{t+s}\mathds{1}_E}
 =\frac{\delta_x P_tP_s}{\delta_x P_t P_s\mathds{1}_E}=\frac{\delta_x R_{0,s}^s P_t}{\delta_x R_{0,s}^sP_t\mathds{1}_E}\notag\\
 &=\mathbb{P}_{\delta_x R_{0,s}^s}\left(X_t\in\cdot\mid t<\tau_{\partial}\right),\label{eq:semigroup2}
\end{align}$$ where we use the identity $R_{0,s}^sf(x)=\frac{P_s f(x)}{P_s\mathds{1}_E(x)}$ for the third equality. Hence $$\begin{align*}
  \|\mathbb{P}_x(X_t\in\cdot|t<\tau_{\partial})&-\mathbb{P}_x(X_{t+s}\in\cdot|t+s<\tau_{\partial})\|_{TV}\\
  &=\|\mathbb{P}_x(X_t\in\cdot|t<\tau_{\partial})-\mathbb{P}_{\delta_x R_{0,s}^{s}}(X_{t}\in\cdot|t<\tau_{\partial})\|_{TV}\\
  &\leq 2 \left(1-c_1c_2\right)^{\lfloor t\rfloor}
  \xrightarrow[s,t\rightarrow+\infty]{} 0.
\end{align*}$$ In particular the sequence $(\mathbb{P}_x(X_t\in\cdot\mid t<\tau_{\partial}))_{t\geq 0}$ is a Cauchy sequence for the total variation norm. The space of probability measures on $E$ equipped with the total variation norm is complete, so $\mathbb{P}_x(X_t\in\cdot\mid t<\tau_{\partial})$ converges when $t$ goes to infinity to some probability measure $\alpha$ on $E$.

Finally Equation (eq:expo-cv-explicit) follows from (eq:thm1-step3) with $\mu_1=\mu$ and $\mu_2=\alpha$. Therefore we have proved (iv) and the last statement of Theorem 4 concerning existence and uniqueness of a quasi-stationary distribution and the explicit expression for $C$ and $\gamma$.

### (vi) implies (iii)

Assume that (eq:epsilon-t) holds with some probability measure $\alpha$ on $E$. Let us define $$\begin{align*}
\varepsilon(t)=\sup_{x\in E}\left\|\mathbb{P}_x(X_t\in\cdot\mid t<\tau_\partial)-\alpha\right\|_{TV}.
\end{align*}$$

*Step 1: $\varepsilon(\cdot)$ is non-increasing and $\alpha$ is a quasi-stationary distribution*\
For all $s,t\geq 0$, $x\in E$ and $A\in{\cal E}$, $$\begin{align*}
|\mathbb{P}_x(X_{t+s}\in A &\mid t+s<\tau_\partial)-\alpha(A)\\
&=\left|\frac{\mathbb{E}_x\left\{\mathds{1}_{t<\tau_\partial}\mathbb{P}_{X_t}(s<\tau_\partial)\left[\mathbb{P}_{X_t}(X_s\in A\mid s<\tau_\partial)-\alpha(A)\right]\right\}}{\mathbb{P}_x(t+s<\tau_\partial)}\right|\\
&\leq \frac{\mathbb{E}_x\left\{\mathds{1}_{t<\tau_\partial}\mathbb{P}_{X_t}(s<\tau_\partial)\left|\mathbb{P}_{X_t}(X_s\in A\mid s<\tau_\partial)-\alpha(A)\right|\right\}}{\mathbb{P}_x(t+s<\tau_\partial)}\\
&\leq \varepsilon(s).
\end{align*}$$ Taking the supremum over $x$ and $A$, we deduce that the function $\varepsilon(\cdot)$ is non-increasing. By (eq:epsilon-t), this implies that $\varepsilon(t)$ goes to $0$ when $t\rightarrow+\infty$. By Step 4 above, $\alpha$ is a quasi-stationary distribution and there exists $\lambda_0>0$ such $\mathbb{P}_{\alpha}(t<\tau_{\partial})=e^{-\lambda_0 t}$.

*Step 2: proof of (A$2''$) for $\mu=\alpha$*\
We define, for all $s\geq 0$, $$\begin{align*}
A(s)=\frac{\sup_{x\in E}\mathbb{P}_x(s<\tau_{\partial})}{\mathbb{P}_\alpha(s<\tau_{\partial}).}=e^{\lambda_0 s}\sup_{x\in E}\mathbb{P}_x(s<\tau_{\partial}).
\end{align*}$$ Our goal is to prove that $A$ is bounded. The Markov property implies, for $s\leq t$, $$\begin{align*}
\mathbb{P}_x(t<\tau_{\partial})=\mathbb{P}_x(s<\tau_{\partial})\,\mathbb{E}\left(\mathbb{P}_{X_s}(t-s<\tau_{\partial})\mid s<\tau_{\partial}\right).
\end{align*}$$ By (eq:epsilon-t), the total variation distance between $\alpha$ and ${\cal L}_x(X_s\mid s<\tau_{\partial})$ is smaller than $\varepsilon(s)$, so $$\begin{align*}
\mathbb{P}_x(t<\tau_{\partial})\leq \mathbb{P}_x(s<\tau_{\partial})\,\left(\mathbb{P}_{\alpha}(t-s<\tau_{\partial})+\varepsilon(s)\sup_{y\in E}\mathbb{P}_y(t-s<\tau_\partial)\right).
\end{align*}$$ For $s\leq t$, we thus have $$\begin{align}
\label{eq:psi}
A(t)\leq A(s)\left(1+\varepsilon(s)A(t-s)\right).
\end{align}$$ The next lemma proves that $$\begin{align}
\label{eq:A2-for-alpha}
\mathbb{P}_{\alpha}(t<\tau_\partial)=e^{-\lambda_0 t}\geq c_2(\alpha)\sup_{x\in E}\mathbb{P}_x(t<\tau_\partial)
\end{align}$$ for the constant $c_2(\alpha)=1/\sup_{s>0} A(s)$ and concludes Step 2.

**Lemma 15**. *A function $A:\mathbb{R}_+\mapsto\mathbb{R}_+$ satisfying (eq:psi) for all $s\leq t$ is bounded.*

*Proof.* We introduce the non-decreasing function $\psi(t)=\sup_{0\leq s\leq t} A_s.$ It follows from (eq:psi) that, for all $s\leq u\leq t$, $$\begin{align*}
A(u)\leq \psi(s)\left(1+\varepsilon(s)\psi(t-s)\right).
\end{align*}$$ Since this inequality holds also for $u\leq s$, we obtain for all $s\leq t$, $$\begin{align}
\psi(t)\leq \psi(s)\left(1+\varepsilon(s)\psi(t-s)\right).
\end{align}$$ By induction, for all $N\geq 1$ and $s\geq 0$, $$\begin{align}
\psi(Ns)&\leq \psi(s)\prod_{k=1}^{N-1}\left(1+\varepsilon(ks)\psi(s)\right)\notag\\
&\leq \psi(s)\exp\left(\psi(s)\sum_{k=1}^{N-1} \varepsilon(ks)\right)\notag\\
&\leq \psi(s)\exp\left(\psi(s)\sum_{k=1}^{\infty} \varepsilon(ks)\right),\label{eq:psi-s-lemma}
%&\leq \psi(s)\prod_{k=1}^{\infty}\left(1+Ce^{-\gamma sk}\psi(s)\right).
\end{align}$$ where $\sum_{k=1}^{\infty} \varepsilon(ks)<\infty$ by (eq:epsilon-t).

Since $\psi$ is non-decreasing, it is bounded. ◻

*Remark 6*. Note that, under Assumption (v), $\varepsilon(t)\leq Ce^{-\gamma t}$. Using the fact that $\psi(s)\leq e^{\lambda_0 s}$, we deduce from (eq:psi-s-lemma) that, for all $s>0$, $$\begin{align*}
    A(Ns)\leq \exp\left(
      \lambda_0s+\frac{Ce^{(\lambda_0-\gamma)s}}{1-e^{-\gamma s}}
    \right).
\end{align*}$$ This justifies (eq:ineg-c2-de-alpha) in Remark 1.

*Step 3: proof of (A$2''$)*\
Applying Step 3 of Section 5.1 with $\mu_1=\rho$ and $\delta_x=\alpha$, we easily obtain $$\begin{align*}
\varepsilon(t)=\sup_{\rho\in{\cal M}_1(E)}\left\|\mathbb{P}_{\rho}(X_t\in\cdot\mid t<\tau_\partial)-\alpha\right\|_{TV}.
\end{align*}$$ Let $\mu$ be a probability measure on $E$. For any $s\geq 0$, let us define $\mu_s(\cdot)=\mathbb{P}_{\mu}(X_s\in\cdot\mid s<\tau_\partial)$. We have $\|\mu_s-\alpha\|_{TV}\leq \varepsilon(s)$ and so $$\begin{align*}
\mathbb{P}_{\mu_s}(t-s<\tau_\partial)&\geq \mathbb{P}_{\alpha}(t-s<\tau_\partial)-\varepsilon(s)\sup_{x\in E}\mathbb{P}_{x}(t-s<\tau_\partial)\\
&\geq e^{-\lambda_0(t-s)}-\frac{\varepsilon(s)}{c_2(\alpha)}e^{-\lambda_0(t-s)}
\end{align*}$$ by (eq:A2-for-alpha). Since $\varepsilon(s)$ decreases to $0$, there exists $s_0$ such that $\varepsilon(s_0)/c_2(\alpha)=1/2$. Using the Markov property, we deduce that, for any $t\geq s_0$, $$\begin{align*}
\mathbb{P}_{\mu}(t<\tau_\partial)&=\mathbb{P}_{\mu_{s_0}}(t-s_0<\tau_\partial)\mathbb{P}_{\mu}(s_0<\tau_\partial)\\
&\geq \frac{e^{-\lambda_0 (t-s_0)}}{2} \mathbb{P}_{\mu}(s_0<\tau_\partial).
\end{align*}$$ Therefore, by (eq:A2-for-alpha), we have proved that $$\begin{align*}
\mathbb{P}_{\mu}(t<\tau_\partial)\geq c_2(\mu)\sup_{x\in E}\mathbb{P}_x(t<\tau_\partial)
\end{align*}$$ for $$\begin{align*}
c_2(\mu)=\frac{1}{2}c_2(\alpha)e^{\lambda_0 s_0}\mathbb{P}_\mu(s_0<\tau_\partial)>0.
\end{align*}$$

*Step 4: construction of the measure $\nu$ in (A1)*\
We define the measure $\nu$ as the infimum of the family of measures $(\delta_x R_{0,2t}^{2t})_{x\in E}$, as defined in the next lemma, for a fixed $t$ such that $c_2(\alpha)\geq 2\varepsilon(t)$. To prove $(A1)$ for $t_0=2t$, we only need to check that $\nu$ is a positive measure.

**Lemma 16**. *Let $(\mu_x)_{x\in F}$ be a family of positive measures on $E$ indexed by an arbitrary set $F$. For all $A\in {\cal E}$, we define $$\begin{align*}
\mu(A)=\inf\left\{\sum_{i=1}^n \mu_{x_i}(B_i) \mid n\geq 1,\,x_1,\ldots,x_n\in F,\, B_1,\ldots,B_n\in{\cal E}\text{ partition of }A\right\}.
\end{align*}$$ Then $\mu$ is the largest non-negative measure on $E$ such that $\mu\leq \mu_x$ for all $x\in F$ and is called the infimum measure of $(\mu_x)_{x\in F}$.*

*Proof of Lemma 16.* Clearly $\mu(A)\geq 0$ for all $A\in{\cal E}$ and $\mu(\emptyset)=0$. Let us prove the $\sigma$-additivity. Consider disjoints measurable sets $A_1,A_2,\ldots$ and define $A=\cup_{k} A_k$. Let $B_1,\ldots,B_n$ be a measurable partition of $A$. Then $$\begin{align*}
\sum_{i=1}^n \mu_{x_i}(B_i)=\sum_{k=1}^\infty \sum_{i=1}^n \mu_{x_i}(B_i\cap A_k)\geq \sum_{k=1}^\infty \mu(A_k).
\end{align*}$$ Hence $\mu(A)\geq \sum_{k=1}^\infty \mu(A_k)$.

Fix $K\geq 1$ and $\epsilon>0$. For all $k\in\{1,\ldots,K\}$, let $(B_i^k)_{i\in \{1,\ldots,n_k\}}$ be a partition of $A_i$ and $(x^k_i)_{i\in \{1,\ldots,n_k\}}$ be such that $$\begin{align*}
\mu(A_k)\geq \sum_{i=1}^{n_k} \mu_{x_i^k}(B_i^k)-\frac{\epsilon}{2^k}.
\end{align*}$$ Then $$\begin{align*}
\sum_{k=1}^K\mu(A_k)\geq \sum_{k=1}^K \left(\sum_{i=1}^{n_k} \mu_{x_i^k}(B_i^k)-\frac{\epsilon}{2^k}\right)\geq \mu\left(\bigcup_{k=1}^K A_k\right)-\epsilon.
\end{align*}$$ Since, for any $x_0\in F$, $$\begin{align*}
\mu(A)\leq \mu\left(\bigcup_{k=1}^K A_k\right)+\mu_{x_0}\left(A\setminus \bigcup_{k=1}^K A_k\right),
\end{align*}$$ choosing $K$ large enough, $\mu(A)\leq \mu\left(\cup_{k=1}^K A_k\right)+\epsilon$. Combining this with the previous inequality, we obtain $$\begin{align*}
\mu(A)\geq \sum_{k=1}^\infty \mu(A_k)\geq \mu(A)-2\epsilon.
\end{align*}$$ This concludes the proof that $\mu$ is a non-negative measure.

Let us now prove that $\mu$ is the largest non-negative measure on $E$ such that $\mu\leq \mu_x$ for all $x\in F$. Let $\hat{\mu}$ be another measure such that $\hat{\mu}\leq \mu_x$. Then, for all $A\in{\cal E}$ and $B_1,\ldots,B_n$ a measurable partition of $A$ and $x_1,\ldots,x_n\in F$, $$\begin{align*}
\hat{\mu}(A)=\sum_{i=1}^n\hat{\mu}(B_i)\leq \sum_{i=1}^n \mu_{x_i}(B_i).
\end{align*}$$ Taking the infimum over $(B_i)$ and $(x_i)$ implies that $\hat{\mu}\leq \mu$. ◻

Let us now prove that $\nu$ is a positive measure. By (eq:semigroup2), for any $x\in E$, $t\geq 0$ and $A\subset E$ measurable, $$\begin{align*}
\delta_x R^{2t}_{0,2t}(A)&=\mathbb{P}_{\delta_x R^t_{0,t}}\left(X_t\in A|t<\tau_{\partial}\right)\\
&=\frac{\int_E \mathbb{P}_y(X_t\in A)\delta_x R^t_{0,t}(dy)}{\int_E \mathbb{P}_y(t<\tau_\partial)\delta_x R^t_{0,t}(dy)}.
\end{align*}$$ By Step 2, we have $$\begin{align*}
\delta_x R^{2t}_{0,2t}(A)&\geq 
c_2(\alpha)e^{\lambda_0 t}\int_E \mathbb{P}_y(X_t\in A)\delta_x R^t_{0,t}(dy).
\end{align*}$$ We set $\nu_{t,x}^+=(\alpha-\delta_x R_{0,t}^t)_+$. Using the inequality (between measures) $\delta_x R_{0,t}^t\geq \alpha-\nu_{t,x}^+$, $$\begin{align*}
\delta_x R^{2t}_{0,2t}(A)&\geq c_2(\alpha)\alpha(A)-
c_2(\alpha)e^{\lambda_0 t}\int_E \mathbb{P}_y(X_t\in A\mid t<\tau_\partial)\mathbb{P}_y(t<\tau_\partial)\nu_{t,x}^+(dy).
\end{align*}$$ Since $\nu_{t,x}^+$ is a positive measure, Step 2 implies again $$\begin{align*}
\delta_x R^{2t}_{0,2t}(A)&\geq c_2(\alpha)\alpha(A)-
\int_E \mathbb{P}_y(X_t\in A\mid t<\tau_\partial)\nu_{t,x}^+(dy)\\
&= c_2(\alpha)\alpha(A)-
\int_E \delta_y R^t_{0,t}(A)\nu_{t,x}^+(dy)\\
&\geq \left(c_2(\alpha)-\nu_{t,x}^+(E)\right)\alpha(A)-\int_E \left(\delta_y R^t_{0,t}(A)-\alpha(A)\right)\nu_{t,x}^+(dy)\\
&\geq \left(c_2(\alpha)-\varepsilon(t)\right)\alpha(A)-\int_E \left(\delta_y R^t_{0,t}(A)-\alpha(A)\right)_+\nu_{t,x}^+(dy),
\end{align*}$$ where the inequality $\nu_{t,x}^+(E)\leq \varepsilon(t)$ follows from (eq:epsilon-t). Moreover $\nu_{t,x}^+=(\alpha-\delta_x R_{0,t}^t)_+\leq \alpha$, therefore $$\begin{align*}
%\label{eq:youpi}
\delta_x R^{2t}_{0,2t}(A)&\geq \left(c_2(\alpha)-\varepsilon(t)\right)\alpha(A)-\int_E \left(\delta_y R^t_{0,t}(A)-\alpha(A)\right)_+\alpha(dy).
\end{align*}$$ Hence, for all $B_1,\ldots,B_n$ a measurable partition of $E$ and all $x_1,\ldots,x_n\in E$, $$\begin{align*}
\sum_{i=1}^n \delta_{x_i} R_{0,2t}^2t(B_i)\geq 
\left(c_2(\alpha)-\varepsilon(t)\right)\alpha(E)-\int_E \sum_{i=1}^n\left(\delta_y R^t_{0,t}(B_i)-\alpha(B_i)\right)_+\alpha(dy).
\end{align*}$$ Now $$\begin{align*}
\sum_{i=1}^n\left(\delta_y R^t_{0,t}(B_i)-\alpha(B_i)\right)_+
\leq \left\|\delta_y R^t_{0,t}(B_i)-\alpha(B_i)\right\|_{TV} \leq \varepsilon(t).
\end{align*}$$ Therefore $\nu(E)\geq c_2(\alpha)-2\varepsilon(t)>0$.

This concludes the proof of Theorem 4.

### Proof of Corollary 5

Assume that the hypotheses of Theorem 4 are satisfied and let $\mu_1,\mu_2$ be two probability measures and $t\geq 0$. Without loss of generality, we assume that $\mathbb{P}_{\mu_1}(t<\tau_\partial)\geq \mathbb{P}_{\mu_2}(t<\tau_\partial)$ and prove that $$\begin{align*}
\left\|\mathbb{P}_{\mu_1}\left(X_t\in\cdot\mid t<\tau_\partial\right)-\mathbb{P}_{\mu_2}\left(X_t\in\cdot\mid t<\tau_\partial\right)\right\|\leq \frac{(1-c_1c_2)^{\lfloor t/t_0\rfloor}}{c_2(\mu_1)}\|\mu_1-\mu_2\|_{TV}.
\end{align*}$$ Using the relation $$\begin{align*}
\mu_1 P_t=(\mu_1-(\mu_1-\mu_2)_+)P_t+(\mu_1-\mu_2)_+P_t,
\end{align*}$$ the similar one for $\mu_2 P_t$ and $\mu_1-(\mu_1-\mu_2)_+=\mu_2-(\mu_2-\mu_1)_+$, we can write $$\begin{align}
\label{eq:mu1-mu2}
\frac{\mu_1 P_t}{\mu_1 P_t\mathds{1}_E}-\frac{\mu_2 P_t}{\mu_2 P_t\mathds{1}_E}=\alpha_1 P_t-\alpha_2 P_t,
\end{align}$$ where $\alpha_1$ and $\alpha_2$ are the positive measures defined by $$\begin{align*}
\alpha_1=\frac{(\mu_1-\mu_2)_+}{\mu_1 P_t\mathds{1}_E}
\end{align*}$$ and $$\begin{align*}
\alpha_2=\frac{(\mu_2-\mu_1)_+}{\mu_2 P_t\mathds{1}_E}+\left(\frac{1}{\mu_2 P_t\mathds{1}_E}-\frac{1}{\mu_1 P_t\mathds{1}_E}\right)\times\left(\mu_1-(\mu_1-\mu_2)_+\right).
\end{align*}$$ We immediately deduce from(eq:mu1-mu2), that $\alpha_1P_t\mathds{1}_E=\alpha_2P_t\mathds{1}_E$, so that $$\begin{align*}
\|\alpha_1 P_t-\alpha_2 P_t\|_{TV}&=\alpha_1 P_t\mathds{1}_E\left\|\frac{\alpha_1}{\alpha_1P_t\mathds{1}_E}P_t-\frac{\alpha_2}{\alpha_2P_t\mathds{1}_E}P_t\right\|_{TV}\\
& \leq 2(1-c_1c_2)^{\lfloor t/t_0\rfloor}\alpha_1P_t\mathds{1}_E.
\end{align*}$$ Since $$\begin{align*}
\alpha_1 P_t\mathds{1}_E&=\frac{(\mu_1-\mu_2)_+P_t\mathds{1}_E}{\mu_1P_t\mathds{1}_E}\\
&\leq (\mu_1-\mu_2)_+(E)\frac{\sup_{\rho\in{\cal M}_1(E)}\rho P_t\mathds{1}_E}{\mu_1P_t\mathds{1}_E}\leq \frac{\|\mu_1-\mu_2\|_{TV}}{2c_2(\mu_1)}
\end{align*}$$ by definition of $c_2(\mu_1)$, the proof of Corollary 5 is complete.

### Proof of Proposition 6

*Step 1: Existence of $\eta$.*\
For all $x\in E$ and $t\geq 0$, we set $$\begin{align*}
\eta_t(x)=\frac{\mathbb{P}_x(t<\tau_\partial)}{\mathbb{P}_\alpha(t<\tau_\partial)}=e^{\lambda_0 t}\mathbb{P}_x(t<\tau_\partial).
\end{align*}$$ By the Markov property $$\begin{align*}
\eta_{t+s}(x)&=e^{\lambda_0 (t+s)}\mathbb{E}_x\left(\mathds{1}_{t<\tau_\partial}\mathbb{P}_{X_t}(s<\tau_\partial)\right)\\
&=\eta_t(x)\mathbb{E}_x\left(\eta_s(X_t)\mid t<\tau_\partial\right).
\end{align*}$$ By (A$2''$), $\int_E\eta_s(y)\rho(dy)$ is uniformly bounded by $1/c_2(\alpha)$ in $s$ and in $\rho\in{\cal M}_1(E)$. Therefore, by (eq:expo-cv), $$\begin{align*}
\left|\mathbb{E}_x\left(\eta_s(X_t)\mid t<\tau_\partial\right)- \alpha(\eta_s)\right|
\leq \frac{C}{c_2(\alpha)}e^{-\gamma t}.
\end{align*}$$ Since, $\alpha(\eta_s)=1$, we obtain $$\begin{align*}
\sup_{x\in E}\left|\eta_{t+s}(x)-\eta_t(x)\right|\leq \frac{C}{c_2(\alpha)^2}e^{-\gamma t}.
\end{align*}$$ That implies that $(\eta_t)_{t\geq 0}$ is a Cauchy family for the uniform norm and hence converges uniformly to a bounded limit $\eta$. By Lebesgue’s theorem, $\alpha(\eta)=1$.

It only remains to prove that $\eta(x)>0$ for all $x\in E$. This is an immediate consequence of (A$2''$).

*Step 2: Eigenfunction of the infinitesimal generator.*\
We prove now that $\eta$ belongs to the domain of the infinitesimal generator $\cal L$ of the semi-group $(P_t)_{t\geq 0}$ and that $$\begin{align}
\label{eq:Leta}
{\cal L}\eta=-\lambda_0\eta.
\end{align}$$ For any $h>0$, we have by the dominated convergence theorem and Step 1, $$\begin{align*}
P_h\eta(x)&=\mathbb{E}_x\left(\eta(X_h)\right)
=\lim_{t\rightarrow\infty}\frac{\mathbb{E}_x\left(\mathbb{P}_{X_h}(t<\tau_\partial)\right)}{\mathbb{P}_{\alpha}(t<\tau_\partial)}.
\end{align*}$$ We have $\mathbb{P}_{\alpha}(t<\tau_\partial)=e^{-\lambda_0 h}\mathbb{P}_{\alpha}(t+h<\tau_\partial)$. Hence, by the Markov property, $$\begin{align*}
P_h\eta(x) &= \lim_{t\rightarrow\infty}e^{-\lambda_0 h}\frac{\mathbb{P}_{x}(t+h<\tau_\partial)}{\mathbb{P}_{\alpha}(t+h<\tau_\partial)}\\
           &= e^{-\lambda_0 h} \eta(x).
\end{align*}$$ Since $\eta$ is uniformly bounded, it is immediate that $$\begin{align*}
\frac{P_h\eta-\eta}{h}\xrightarrow[h\rightarrow 0]{\|\cdot\|_{\infty}}-\lambda_0 \eta.
\end{align*}$$ By definition of the infinitesimal generator, this implies that $\eta$ belongs to the domain of $\cal L$ and that (eq:Leta) holds.

### Proof of Corollary 7

Since $Lf=\lambda f$, we have $\mathbb{E}_x(f(X_t))=P_t f(x)=e^{\lambda t} f(x)$. When $f(\partial)\neq 0$, taking $x=\partial$, we see that $\lambda=0$ and, taking $x\not= \partial$, the left hand side converges to $f(\partial)$ and thus $f$ is constant. So let us assume that $f(\partial)=0$. By property (v), $$\begin{align*}
\frac{P_t f(x)}{P_t\mathds{1}_E(x)}-\alpha(f)\xrightarrow[t\rightarrow +\infty]{} 0
\end{align*}$$ uniformly in $x\in E$ and exponentially fast. Assume first that $\alpha(f)\neq 0$, then by Proposition 6, $$\begin{align*}
\frac{e^{(\lambda+\lambda_0)t} f(x)}{\eta(x)}\xrightarrow[t\rightarrow+\infty]{} \alpha(f),\ \forall x\in E.
\end{align*}$$ We deduce that $\lambda=-\lambda_0$ and $f(x)=\alpha(f)\eta(x)$ for all $x\in E\cup\{\partial\}$. Assume finally that $\alpha(f)=0$, then, using (eq:youpi2) to give a lower bound for $1/P_t\mathds{1}_E(x)$, we deduce that $$\begin{align*}
c_2(\alpha) e^{(\gamma+\lambda+\lambda_0)t}f(x)\leq \frac{e^{\gamma t}P_tf(x)}{P_t\mathds{1}_E(x)},\ \forall x\in E,
\end{align*}$$ where the right hand side is bounded by property (v) of Theorem 4. Thus $\gamma+\lambda+\lambda_0\leq 0$.

## $Q$-process: proofs of the results of Section 3

We first prove Theorem 8 in Subsection 6.1 and then Theorem 9 in Subsection 6.2.

### Proof of Theorem 8

*Step 1: existence of the $Q$-process $\mathbb{Q}_x$ and expression of its transition kernel.* We introduce $\Gamma_t=\mathds{1}_{t<\tau_\partial}$ and define the probability measure $$\begin{align*}
Q^{\Gamma,x}_t=\frac{\Gamma_t}{\mathbb{E}_x\left(\Gamma_t\right)}\mathbb{P}_x,
\end{align*}$$ so that the $Q$-process exists if and only if $Q_t^{\Gamma,x}$ admits a proper limit when $t\rightarrow\infty$. We have by the Markov property $$\begin{align*}
\frac{\mathbb{E}_x\left(\Gamma_t\mid{\cal F}_s\right)}{\mathbb{E}_x\left(\Gamma_t\right)}=\frac{\mathds{1}_{s<\tau_\partial}\mathbb{P}_{X_s}\left(t-s<\tau_\partial\right)}{\mathbb{P}_x\left(t<\tau_\partial\right)}.
\end{align*}$$ By Proposition 6, this is uniformly bounded and converges almost surely to $$\begin{align*}
 M_s:=\mathds{1}_{s<\tau_\partial}e^{\lambda_0 s}\frac{\eta(X_s)}{\eta(x)}.
\end{align*}$$ By the dominated convergence Theorem, we obtain that $$\begin{align*}
\mathbb{E}_x\left(M_s\right)=1.
\end{align*}$$ By the penalisation’s theorem of Roynette, Vallois and Yor [32,  Theorem 2.1], these two conditions imply that $M$ is a martingale under $\mathbb{P}_x$ and that $Q_t^{\Gamma,x}(\Lambda_s)$ converges to $\mathbb{E}_x\left(M_s\mathds{1}_{\Lambda_s}\right)$ for all $\Lambda_s\in{\cal F}_s$ when $t\rightarrow\infty$. This means that $\mathbb{Q}_x$ is well defined and $$\begin{align*}
\mathchoice
                  {\setbox 1\hbox{${\displaystyle \frac{d\mathbb{Q}_x}{d\mathbb{P}_x}}_{\scriptstyle {\cal F}_s}$}
                  {\frac{d\mathbb{Q}_x}{d\mathbb{P}_x}\,\smash{\vrule height .8\ht 1 depth .85\dp 1}}_{\,{\cal F}_s}}
                  {\setbox 1\hbox{${\textstyle \frac{d\mathbb{Q}_x}{d\mathbb{P}_x}}_{\scriptstyle {\cal F}_s}$}
                  {\frac{d\mathbb{Q}_x}{d\mathbb{P}_x}\,\smash{\vrule height .8\ht 1 depth .85\dp 1}}_{\,{\cal F}_s}}
                  {\setbox 1\hbox{${\scriptstyle \frac{d\mathbb{Q}_x}{d\mathbb{P}_x}}_{\scriptscriptstyle {\cal F}_s}$}
                  {\frac{d\mathbb{Q}_x}{d\mathbb{P}_x}\,\smash{\vrule height .8\ht 1 depth .85\dp 1}}_{\,{\cal F}_s}}
                  {\setbox 1\hbox{${\scriptscriptstyle \frac{d\mathbb{Q}_x}{d\mathbb{P}_x}}_{\scriptscriptstyle {\cal F}_s}$}
                  {\frac{d\mathbb{Q}_x}{d\mathbb{P}_x}\,\smash{\vrule height .8\ht 1 depth .85\dp 1}}_{\,{\cal F}_s}}=M_s.
\end{align*}$$ In particular, the transition kernel of the $Q$-process is given by $$\begin{align*}
\tilde{p}(x;t,dy)=e^{\lambda_0 t}\frac{\eta(y)}{\eta(x)}p(x;t,dy).
\end{align*}$$

Let us now prove that $(\mathbb{Q}_x)_{x\in E}$ defines a Markov process, that is $$\begin{align*}
\mathbb{E}_{\mathbb{Q}_x}\left(f(X_t)\mid {\cal F}_s\right)&=\mathbb{E}_{\mathbb{Q}_x}\left(f(X_t)\mid X_s\right),
\end{align*}$$ for all $s<t$ and all $f\in{\cal B}(E)$. One easily checks from the definition of the conditional expectation that $$\begin{align*}
M_s\mathbb{E}_{\mathbb{Q}_x}\left(f(X_t)\mid{\cal F}_s\right)&=\mathbb{E}_{x}\left(M_t f(X_t)\mid{\cal F}_s\right)
\end{align*}$$ By definition of $M_t$ and by the Markov property of $\mathbb{P}_x$, we deduce that $$\begin{align*}
M_s \mathbb{E}_{\mathbb{Q}_x}\left(f(X_t)\mid{\cal F}_s\right)=\mathbb{E}_x(M_t f(X_t)\mid {X}_s).
\end{align*}$$ Since $\mathbb{E}_{x}\left(M_t f(X_t)\mid X_s\right)=M_s \mathbb{E}_{\mathbb{Q}_x}\left(f(X_t)\mid X_s\right)$, this implies the Markov property for the $Q$-process. The same proof gives the strong Markov property of $X$ under $(\mathbb{Q}_x)_{x\in E}$ provided that $X$ is strong Markov under $(\mathbb{P}_x)_{x\in E}$.

This concludes parts $i)$ and $ii)$ of Theorem 8.

*Step 2: exponential ergodicity of the $Q$-process.*\
Let us first check that $\beta$ is invariant for $X$ under $\mathbb{Q}$. By (eq:alphaPt) and (eq:semi-group-Q), we have for all $t\geq 0$ and $\varphi\in{\cal B}(E)$ $$\begin{align*}
\alpha(\eta\tilde{P}_t\varphi)&=e^{\lambda_0 t}\alpha(P_t(\eta\varphi))=\alpha(\eta\varphi).
\end{align*}$$ Since $\eta$ is bounded, $\beta$ is well defined and is an invariant distribution for $X$ under $\mathbb{Q}$.

By (eq:ergodicite1) and the semi-group property of $(R_{s,t}^T)_{s,t}$, we have for all $\mu_1,\mu_2\in{\cal M}_1(E)$ and all $t\leq T$ $$\begin{align*}
\left\|\mu_1 R^T_{0,t}-\mu_2 R^T_{0,t} \right\|_{TV}\leq (1-c_1c_2)^{\lfloor t/t_0\rfloor}\|\mu_1-\mu_2\|_{TV}.
\end{align*}$$ By definition of $R^T_{0,t}$ and by dominated convergence when $T\rightarrow\infty$, we obtain $$\begin{align*}
\left\| \mathbb{Q}_{\mu_1}(X_t\in \cdot)-\mathbb{Q}_{\mu_2}(X_t\in \cdot)\right)\|_{TV}\leq (1-c_1c_2)^{\lfloor t/t_0\rfloor}\|\mu_1-\mu_2\|_{TV}.
\end{align*}$$ Taking $\mu_2=\beta$, this implies that $X$ is exponentially ergodic under $\mathbb{Q}$ with unique invariant distribution $\beta$.

### Proof of Theorem 9

*Step 1: computation of $\tilde{L}^w$ and a first inclusion in (eq:domain-l-tilde).*\
Let us first show that $$\begin{align*}
{\cal D}(\tilde{L}^w)\supset \left\{f\in{\cal B}(E),\;\eta f\in{\cal D}(L^w)\text{ and }\frac{L^w(\eta f)}{\eta}\text{is bounded}\right\}.
\end{align*}$$ Let $f$ belong to the set in the r.h.s. of the last equation. We have $$\begin{align}
\label{eq:ptilde-utile}
\frac{\tilde{P}_h f-f}{h}&=\frac{e^{\lambda_0 h}}{\eta} \frac{P_h(\eta f)-\eta f}{h}+f\frac{e^{\lambda_0 h}-1}{h}.
\end{align}$$ So, obviously, $\frac{\tilde{P}_h f-f}{h}$ converges pointwise to $\tilde{L}^w f$. By [19, I.1.15.C], $$\begin{align*}
P_t (\eta f)-\eta f=\int_0^t P_s L^w (\eta f) ds.
\end{align*}$$ Since $|L^w(\eta f)|\leq C\eta$ for some constant $C>0$ and $P_s \eta=e^{\lambda_0 s}\eta$, we obtain $$\begin{align*}
\left|P_t (\eta f)-\eta f\right|\leq C \frac{e^{\lambda_0 t}-1}{\lambda_0}\eta.
\end{align*}$$ Therefore the r.h.s. of (eq:ptilde-utile) is uniformly bounded. Finally, $\tilde{L}^w f$ is the b.p.–limit of $\frac{\tilde{P}_h f-f}{h}$.

It only remains to check that b.p.-$\lim \tilde{P}_h\tilde{L}^w f=\tilde{L}^wf$. Since $\tilde{L}^wf$ is bounded, we only have to prove the pointwise convergence. We have $$\begin{align*}
\tilde{P}_h\tilde{L}^w f&=\lambda_0 \tilde{P}_h f+\tilde{P}_h\frac{L^w(\eta f)}{\eta}= \lambda_0 \tilde{P}_h f+\frac{e^{\lambda_0 h}}{\eta}P_h L^w(\eta f)
\end{align*}$$ where the last equality comes from (eq:semi-group-Q). Since $\eta f\in{\cal D}(L^w)$, the pointwise convergence is clear.

*Step 2: the second inclusion in (eq:domain-l-tilde).*\
Let $f\in {\cal D}(\tilde{L}^w)$. We have b.p.–convergence in (eq:ptilde-utile) and, since $\eta$ and $f$ are bounded, $\frac{P_h (\eta f)-\eta f}{h}$ b.p.–converges to some limit $g\in{\cal B}(E\cup\{\partial\})$ (recall that by convention $\eta f(\partial)=0$) such that $$\begin{align*}
g=\eta \tilde{L}^w f-\lambda_0 \eta f.
\end{align*}$$ Let us check that b.p.-$\lim P_h g=g$. Since $g$ is bounded, we only have to prove the pointwise convergence. We have $$\begin{align*}
P_h g&=P_h(\eta \tilde{L}^w f)-\lambda_0 P_h(\eta f)=\eta e^{-\lambda_0 h} \tilde{P}_h \tilde{L}^w f-\lambda_0 P_h(\eta f),
\end{align*}$$ by (eq:semi-group-Q). Since $f\in {\cal D}(\tilde{L}^w)$, the first term converges pointwise $\eta \tilde{L}^w f$. The second term converges to $-\lambda_0 \eta f$ since we have proved the b.p.–convergence of $\frac{P_h (\eta f)-\eta f}{h}$. We deduce that $$\begin{align*}
\text{b.p.-}\lim_{h\rightarrow 0} P_h(g)= \eta \tilde{L}^w f-\lambda_0 \eta f =g.
\end{align*}$$ Thus $\eta f\in {\cal D}(L^w)$ and $L^w(\eta f)=\eta \tilde{L}^w f-\lambda_0 \eta f$, so that $|L^w(\eta f)|\leq C\eta$ for some constant $C>0$.

*Step 3: characterization of $(\tilde{P}_t)$ by $\tilde{L}^w$*\
We assume that $E$ is a topological space and that $\cal E$ is the Borel $\sigma$-field. By [19, Thm II.2.3], the result follows if $(\tilde{P}_t)$ is stochastically continuous, *i.e.*, for all open set $U\subset E$ and all $x\in U$, $$\begin{align*}
\tilde{P}_h\mathds{1}_U(x)\xrightarrow[h\rightarrow 0]{}1.
\end{align*}$$ By (eq:semi-group-Q), we have $$\begin{align*}
\tilde{P}_t\mathds{1}_{U^c}(x)&=\frac{e^{\lambda_0t}}{\eta(x)}P_t(\eta\mathds{1}_{U^c})(x)\leq \frac{e^{\lambda_0t}\|\eta\|_{\infty}}{\eta(x)}P_t(\mathds{1}_{U^c})(x).
\end{align*}$$ The results follows from the assumption (eq:stochasticallycontinuous).

We are grateful to the anonymous referee for constructive comments and suggestions.

## References

**[1]** K. B. Athreya and P. E. Ney. *Branching processes*. Springer-Verlag, New York, 1972. Die Grundlehren der mathematischen Wissenschaften, Band 196.

**[2]** F. Bachoc, A. Bachouch, and L. Lenôtre. Hasting-Metropolis algorithm on Markov chains for small-probability estimation. Preprint, 2014.

**[3]** A. N. Borodin and P. Salminen. *Handbook of Brownian motion—facts and formulae*. Probability and its Applications. Birkhäuser Verlag, Basel, second edition, 2002.

**[4]** P. Cattiaux, P. Collet, A. Lambert, S. Martı́nez, S. Méléard, and J. San Martı́n. Quasi-stationary distributions and diffusion models in population dynamics. *Ann. Probab.*, 37(5):1926–1969, 2009.

**[5]** P. Cattiaux and S. Méléard. Competitive or weak cooperative stochastic lotka-volterra systems conditioned to non-extinction. *J. Math. Biology*, 60(6):797–829, 2010.

**[6]** J. A. Cavender. Quasi-stationary distributions of birth-and-death processes. *Adv. Appl. Probab.*, 10(3):570–586, 1978.

**[7]** N. Champagnat and S. Méléard. Invasion and adaptive evolution for individual-based spatially structured populations. *J. Math. Biol.*, 55(2):147–188, 2007.

**[8]** N. Champagnat and D. Villemonais. Exponential convergence to quasi-stationary distribution for one-dimensional and multi-dimensional diffusions. In progress, 2014.

**[9]** B. Cloez and M.-N. Thai. Quantitative results for the Fleming-Viot particle system in discrete space. *ArXiv e-prints*, Dec. 2013.

**[10]** P. Collet, S. Martinez, S. Méléard, and J. San Martin. Quasi-stationary distributions for structured birth and death processes with mutations. *Probability Theory and Related Fields*, 151:191–231, 2011.

**[11]** P. Collet, S. Martı́nez, and J. San Martı́n. *Quasi-stationary distributions*. Probability and its Applications (New York). Springer, Heidelberg, 2013. Markov chains, diffusions and dynamical systems.

**[12]** J. N. Darroch and E. Seneta. On quasi-stationary distributions in absorbing discrete-time finite Markov chains. *J. Appl. Probability*, 2:88–100, 1965.

**[13]** J. N. Darroch and E. Seneta. On quasi-stationary distributions in absorbing continuous-time finite Markov chains. *J. Appl. Probability*, 4:192–196, 1967.

**[14]** R. Dautray and J.-L. Lions. *Mathematical analysis and numerical methods for science and technology. Vol. 6*. Springer-Verlag, Berlin, 1993. Evolution problems. II, With the collaboration of Claude Bardos, Michel Cessenat, Alain Kavenoky, Patrick Lascaux, Bertrand Mercier, Olivier Pironneau, Bruno Scheurer and Rémi Sentis, Translated from the French by Alan Craig.

**[15]** P. Del Moral. *Mean field simulation for Monte Carlo integration*, volume 126 of *Monographs on Statistics and Applied Probability*. CRC Press, Boca Raton, FL, 2013.

**[16]** P. Del Moral and A. Doucet. Particle motions in absorbing medium with hard and soft obstacles. *Stochastic Analysis and Applications*, 22(5):1175–1204, 2004.

**[17]** P. Del Moral and A. Guionnet. On the stability of interacting processes with applications to filtering and genetic algorithms. *Annales de l’Institut Henri Poincaré*, 37(2):155–194, 2001.

**[18]** P. Del Moral and L. Miclo. Branching and interacting particle systems approximations of feynman-kac formulae with applications to non-linear filtering. *Séminaire de Probabilités XXXIV, Lecture Notes in Mathematics, Springer*, 1729:1–145, 2000.

**[19]** E. B. Dynkin. *Markov processes. Vols. I, II*, volume 122 of *Translated with the authorization and assistance of the author by J. Fabius, V. Greenberg, A. Maitra, G. Majone. Die Grundlehren der Mathematischen Wissenschaften, Bände 121*. Academic Press Inc., Publishers, New York, 1965.

**[20]** S. N. Ethier and T. G. Kurtz. *Markov processes*. Wiley Series in Probability and Mathematical Statistics: Probability and Mathematical Statistics. John Wiley & Sons Inc., New York, 1986. Characterization and convergence.

**[21]** P. A. Ferrari, H. Kesten, S. Martinez, and P. Picco. Existence of quasi-stationary distributions. A renewal dynamical approach. *Ann. Probab.*, 23(2):501–521, 1995.

**[22]** P. Good. The limiting behavior of transient birth and death processes conditioned on survival. *J. Austral. Math. Soc.*, 8:716–722, 1968.

**[23]** S. Karlin and J. L. McGregor. The differential equations of birth-and-death processes, and the Stieltjes moment problem. *Trans. Amer. Math. Soc.*, 85:489–546, 1957.

**[24]** R. Knobloch and L. Partzsch. Uniform conditional ergodicity and intrinsic ultracontractivity. *Potential Analysis*, 33:107–136, 2010.

**[25]** M. Ledoux. *The concentration of measure phenomenon*, volume 89 of *Mathematical Surveys and Monographs*. American Mathematical Society, Providence, RI, 2001.

**[26]** J. Littin C. Uniqueness of quasistationary distributions and discrete spectra when $\infty$ is an entrance boundary and 0 is singular. *J. Appl. Probab.*, 49(3):719–730, 2012.

**[27]** S. Martinez, J. San Martin, and D. Villemonais. Existence and uniqueness of a quasi-stationary distribution for Markov processes with fast return from infinity. *J. Appl. Probab.*, 2013. to appear.

**[28]** S. Méléard and D. Villemonais. Quasi-stationary distributions and population processes. *Probability Surveys*, 2012. To appear.

**[29]** S. Meyn and R. Tweedie. *Markov chains and stochastic stability*. Cambridge University Press New York, NY, USA, 2009.

**[30]** R. G. Pinsky. On the convergence of diffusion processes conditioned to remain in a bounded region for large time to limiting positive recurrent diffusion processes. *Ann. Probab.*, 13(2):363–378, 1985.

**[31]** L. C. G. Rogers and D. Williams. *Diffusions, Markov processes, and martingales. Vol. 1*. Cambridge Mathematical Library. Cambridge University Press, Cambridge, 2000. Foundations, Reprint of the second (1994) edition.

**[32]** B. Roynette, P. Vallois, and M. Yor. Some penalisations of the Wiener measure. *Jpn. J. Math.*, 1(1):263–290, 2006.

**[33]** E. Seneta and D. Vere-Jones. On quasi-stationary distributions in discrete-time Markov chains with a denumerable infinity of states. *J. Appl. Probab.*, 3:403–434, 1966.

**[34]** E. A. van Doorn. Quasi-stationary distributions and convergence to quasi-stationarity of birth-death processes. *Adv. in Appl. Probab.*, 23(4):683–700, 1991.

**[35]** E. A. van Doorn. Conditions for the existence of quasi-stationary distributions for birth-death processes with killing. *Stochastic Process. Appl.*, 122(6):2400–2410, 2012.

**[36]** E. A. van Doorn and P. K. Pollett. Quasi-stationary distributions for discrete-state models. *European J. Oper. Res.*, 230(1):1–14, 2013.

**[37]** D. Villemonais. General approximation method for the distribution of markov processes conditioned not to be killed. *ESAIM: Probability and Statistics*, eFirst, 2 2014.

**[38]** A. M. Yaglom. Certain limit theorems of the theory of branching random processes. *Doklady Akad. Nauk SSSR (N.S.)*, 56:795–798, 1947.

**[39]** A. Zoia, E. Dumonteil, and A. Mazzolo. Collision densities and mean residence times for $d$-dimensional exponential flights. *Phys. Rev. E*, 83:041137, Apr 2011.
