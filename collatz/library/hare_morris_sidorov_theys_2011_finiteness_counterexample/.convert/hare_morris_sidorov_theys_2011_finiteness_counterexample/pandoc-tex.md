# An explicit counterexample to the Lagarias-Wang finiteness conjecture

Kevin G. Hare; Ian D. Morris; Nikita Sidorov; Jacques Theys

## Abstract

The joint spectral radius of a finite set of real $d \times d$ matrices is defined to be the maximum possible exponential rate of growth of long products of matrices drawn from that set. A set of matrices is said to have the *finiteness property* if there exists a periodic product which achieves this maximal rate of growth. J. C. Lagarias and Y. Wang conjectured in 1995 that every finite set of real $d \times d$ matrices satisfies the finiteness property. However, T. Bousch and J. Mairesse proved in 2002 that counterexamples to the finiteness conjecture exist, showing in particular that there exists a family of pairs of $2 \times 2$ matrices which contains a counterexample. Similar results were subsequently given by V. D. Blondel, J. Theys and A. A. Vladimirov and by V. S. Kozyakin, but no explicit counterexample to the finiteness conjecture has so far been given. The purpose of this paper is to resolve this issue by giving the first completely explicit description of a counterexample to the Lagarias-Wang finiteness conjecture. Namely, for the set $$\mathsf{A}_{\alpha_*}:=
\left\{\left(\begin{array}{cc}1&1\\0&1\end{array}\right),
\alpha_*\left(\begin{array}{cc}1&0\\1&1\end{array}\right)\right\}$$ we give an explicit value of $$\alpha_* \simeq 0.749326546330367557943961948091344672091327370236064317358024\ldots$$ such that $\mathsf{A}_{\alpha_*}$ does not satisfy the finiteness property.

[^1]

## Introduction

If $A$ is a $d\times d$ real or complex matrix and $\|\cdot\|$ is a matrix norm, the spectral radius $\rho(A)$ of the matrix $A$ admits the well-known characterisation $$\rho(A) = \lim_{n \to \infty}\|A^n\|^{1/n},$$ a result known as Gelfand’s formula. The *joint spectral radius* generalises this concept to sets of matrices. Given a finite set of $d \times d$ real matrices $\mathsf{A} = \{A_1,\ldots,A_r\}$, we by analogy define the joint spectral radius $\varrho(\mathsf{A})$ to be the quantity $$\varrho(\mathsf{A}):=\limsup_{n \to \infty} \max\left\{\left\|A_{i_1}\cdots A_{i_n}\right\|^{1/n} \colon i_j \in \{1,\ldots,r\}\right\},$$ a definition introduced by G.-C. Rota and G. Strang in 1960 [45] (reprinted in [44]). Note that the pairwise equivalence of norms on finite dimensional spaces implies that the quantity $\varrho(\mathsf{A})$ is independent of the choice of norm used in the definition.

The joint spectral radius has been found to arise naturally in a range of mathematical contexts including control and stability [1, 11, 20, 28], coding theory [37], the regularity of wavelets and other fractal structures [12, 13, 36, 42], numerical solutions to ordinary differential equations [19], and combinatorics [4, 14]. As such the problem of accurately estimating the joint spectral radius of a given finite set of matrices is a topic of ongoing research interest [5, 18, 32, 31, 38, 40, 48, 49].

In this paper we study a property related to the computation of the joint spectral radius of a set of matrices, termed the *finiteness property*. A set of $d \times d$ real matrices $\mathsf{A}:=\{A_1,\ldots,A_r\}$ is said to satisfy the finiteness property if there exist integers $i_1,\ldots,i_n$ such that $\varrho(\mathsf{A}) = \rho(A_{i_1}\cdots A_{i_n})^{1/n}$. The *finiteness conjecture* of J. Lagarias and Y. Wang [34] asserted that every finite set of $d \times d$ real matrices has the finiteness property; a conjecture equivalent to this statement was independently posed by L. Gurvits in [20], where it was attributed to E. S. Pyatnitskiı̆. In special cases, this finiteness property is known to be true, see for example [10, 25]. The existence of counterexamples to the finiteness conjecture was established in 2002 by T. Bousch and J. Mairesse [8], with alternative constructions subsequently being given by V. Blondel, J. Theys and A. Vladimirov [6] and V. S. Kozyakin [29]. However, in all three of these proofs it is shown only that a certain family of pairs of $2 \times 2$ matrices must contain a counterexample, and no explicit counterexample has yet been constructed. The problem of constructing an explicit counterexample has been remarked upon as difficult, with G. Strang commenting that an explicit counterexample may never be established [44]. In this paper, we resolve this issue by giving the first completely explicit construction of a counterexample to the Lagarias-Wang finiteness conjecture.

Let us define a pair of $2 \times 2$ real matrices by $$A_0:=\left(\begin{array}{cc}1&1\\0&1\end{array}\right), \qquad A_1:=\left(\begin{array}{cc}1&0\\1&1\end{array}\right),$$ and for each $\alpha \in [0,1]$ let us define $\mathsf{A}_\alpha:=\{A_0,\alpha A_1\}$. The construction of Blondel-Theys-Vladimirov [6] shows that there exists $\alpha \in [0,1]$ for which $\mathsf{A}_\alpha$ does not satisfy the finiteness property. The proof operates indirectly by demonstrating that the set of all parameter values $\alpha$ for which the finiteness property *does* hold is insufficient to cover the interval $[0,1]$. In this paper we extend [6] substantially by describing the behaviour of $\varrho(\mathsf{A}_\alpha)$ as the parameter $\alpha$ is varied in a rather deep manner. This allows us to prove the following theorem:

**Theorem 1**. *Let $(\tau_n)_{n=0}^\infty$ denote the sequence of integers defined by $\tau_0:=1$, $\tau_1,\tau_2:=2$, and $\tau_{n+1}:=\tau_n\tau_{n-1}-\tau_{n-2}$ for all $n \geq 2$,[^2] and let $(F_n)_{n=0}^\infty$ denote the sequence of Fibonacci numbers, defined by $F_0:=0$, $F_1:=1$ and $F_{n+1}:=F_n+F_{n-1}$ for all $n \geq 1$. Define a real number $\alpha_* \in (0,1]$ by $$\begin{equation}
\label{eq:alphastar}
\alpha_*:=\lim_{n \to \infty}
\left(\frac{\tau_n^{F_{n+1}}}{\tau_{n+1}^{F_n}}\right)^{(-1)^n}= \prod_{n=1}^\infty \left(1-\frac{\tau_{n-1}}{\tau_n \tau_{n+1}}\right)^{(-1)^n F_{n+1}}.
\end{equation}$$ Then this infinite product converges unconditionally, and $\mathsf{A}_{\alpha_*}$ does not have the finiteness property.*

The convergence in both of the limits given in Theorem 1 is extremely rapid, being of order $O\left(\exp(-\delta \phi^n)\right)$ where $\delta>0$ is some constant and $\phi$ is the golden ratio. An explicit error bound is given subsequently to the proof of Theorem 1. Using this bound we may compute the approximation $$\alpha_* \simeq 0.749326546330367557943961948091344672091327370236064317358024\ldots$$ which is rigorously accurate to all decimal places shown.

We shall now briefly describe the technical results which underlie the proof of Theorem 1. For each $\alpha \in [0,1]$ let us write $A_0^{(\alpha)}:=A_0$ and $A_1^{(\alpha)}:=\alpha A_1$ so that $\mathsf{A}_\alpha=\left\{A_0^{(\alpha)},A_1^{(\alpha)}\right\}$. The principal technical question which is addressed in this paper is the following: if we are given that for some finite sequence of values $u_1,\ldots,u_n \in \{0,1\}$, the matrix $$\begin{equation}
\label{introproduct}A^{(\alpha)}_{u_n}A^{(\alpha)}_{u_{n-1}}\cdots A^{(\alpha)}_{u_2}A^{(\alpha)}_{u_1}
\end{equation}$$ is “large” in some suitable sense – for example, if its spectral radius is close to the value $\varrho(\mathsf{A}_\alpha)^n$ - then what may we deduce about the combinatorial structure of the sequence of values $u_i$, and how does this answer change as the parameter $\alpha$ is varied? A key technical step in the proof of Theorem 1, therefore, is to show that the magnitude of the product (introproduct) is maximised when the sequence $u_1,u_2,\ldots,u_n$ is a *balanced word*. This result depends in a rather essential manner on several otherwise unpublished results from the fourth named author’s 2005 PhD thesis [47], which are substantially strengthened in the present paper.

In the following section we shall introduce the combinatorial ideas needed to describe balanced words. We are then able to state our main technical theorem, describe its relationship to previous research in ergodic theory and the theory of the joint spectral radius, and give a brief overview of how Theorem 1 is subsequently deduced. The detailed structure of this paper is described at the end of the following section.

## Notation and statement of technical results

Throughout this paper we denote the set of all $d \times d$ real matrices by $\mathbf{M}_d(\mathbb{R})$. The symbol ${|\!|\!|}\cdot{|\!|\!|}$ will be used to denote the norm on $\mathbf{M}_d(\mathbb{R})$ which is induced by the Euclidean norm on $\mathbb{R}^d$, which satisfies ${|\!|\!|}B{|\!|\!|}=\rho(B^*B)^{1/2}$ for every $B \in  \mathbf{M}_d(\mathbb{R})$. Other norms shall be denoted using the symbol $\| \cdot \|$. We shall say that a norm $\|\cdot\|$ on $\mathbf{M}_2(\mathbb{R})$ is *submultiplicative* if $\|AB\| \leq \|A\|\cdot\|B\|$ for all $A, B \in \mathbf{M}_2(\mathbb{R})$. For the remainder of this paper we shall also denote $\varrho(\mathsf{A}_\alpha)$ simply by $\varrho(\alpha)$.

For the purposes of this paper we define a *finite word*, or simply *word* to be sequence $u=(u_i)$ belonging to $\{0,1\}^n$ for some integer $n \geq 0$. We will typically use $u$, $v$ or $w$ to represent finite words. If $u \in \{0,1\}^n$ then we say that $u$ is length $n$, which we denote by $|u| = n$. If $|u|$ is zero then the word $u$ is called *empty*. The number of terms of $u$ which are equal to $1$ is denoted by $|u|_1$. If $u$ is nonempty, the quantity $|u|_1/|u|$ is called the *$1$-ratio* of $u$ and is written $\varsigma(u)$. The two possible words of length one shall often be denoted simply by $0$ and $1$. We denote the set of all finite words by $\Omega$.

We will define an *infinite word* to be a sequence $x = (x_i)$ belonging to $\{0,1\}^\mathbb{N}$. We will typically use $x$, $y$ or $z$ to represent infinite words. If the word can be either finite or infinite, we will typically use $\omega$. We denote the set of all infinite words by $\Sigma$, and define a metric $d$ on $\Sigma$ as follows. Given $x,y \in \Sigma$ with $x=(x_i)_{i=1}^\infty$ and $y=(y_i)_{i=1}^\infty$, define $\mathfrak{n}(x,y):=\inf \{i \geq 1 \colon x_i \neq y_i\}$. We now define $d(x,y):=1/2^{\mathfrak{n}(x,y)}$ for all $x,y \in \Sigma$, where we interpret the symbol $1/2^\infty$ as being equal to zero. The topology on $\Sigma$ which is generated by the metric $d$ coincides with the infinite product topology on $\Sigma=\{0,1\}^{\mathbb{N}}$. In particular $\Sigma$ is compact and totally disconnected. For any nonempty finite word $u=(u_i)_{i=1}^n$ the set $\{x \in \Sigma \colon x_i=u_i \text{ for all }1 \leq i \leq n\}$ is both closed and open. Since every open ball in $\Sigma$ has this form for some $u$, the collection of all such sets generates the topology of $\Sigma$.

We define the *shift transformation* $T \colon \Sigma \to \Sigma$ by $T[(x_i)_{i=1}^\infty]:=(x_{i+1})_{i=1}^\infty$. The shift transformation is continuous and surjective. We define the projection $\pi_n : \Sigma \to \Omega$ by $\pi_n[(x_i)_{i=1}^\infty] =  (x_i)_{i=1}^n$.

If $u = u_1 u_2 \dots u_n$ and $v = v_1 v_2 \dots v_m$ are finite words, then we define the *concatenation* of $u$ with $v$ as $u v = u_1 u_2 \dots u_n v_1 v_2 \dots v_m$, the finite word of length $n + m$. Note that if $u$ is the empty word then $uv=vu=v$ for every word $v$. The set $\Omega$ endowed with the operation of concatenation is a semigroup.

Given a word $u$ and positive integer $n$ we let $u^n$ denote the linear concatenation of $n$ copies of $u$, so that for example $u^4:=uuuu$. If $u$ is a nonempty word of length $n$, we let $u^\infty$ denote the unique infinite word $x \in \Sigma$ such that $x_{kn+i}=u_i$ for all integers $i,k$ with $k \geq 1$ and $1 \leq i \leq n$. Clearly any infinite word $x \in \Sigma$ satisfies $T^nx=x$ for an integer $n \geq 1$ if and only if there exists a word $u$ such that $x=u^\infty$ and $|u|$ divides $n$.

If $u$ is a nonempty word, and $\omega$ is either a finite or infinite word, we say that $u$ is a *subword* of $\omega$ if there exists an integer $k \geq 0$ such that $u_i=\omega_{k+i}$ for all integers $i$ in the range $1 \leq i \leq |u|$. We denote this relationship by $u \prec \omega$. Clearly $u \prec \omega$ if and only if there exist a possibly empty word $v \in \Omega$ and a finite or infinite word $\omega'$ such that $\omega = au\omega'$. An infinite word $x$ is said to be *recurrent* if every finite subword $u \prec x$ occurs as a subword of $x$ an infinite number of times. A finite or infinite word $\omega$ is called *balanced* if for every pair of finite subwords $u,v$ such that $u,v \prec \omega$ and $|u|=|v|$, we necessarily have $||u|_1-|v|_1| \leq 1$. Clearly $\omega$ is balanced if and only if every subword of $\omega$ is balanced. An infinite balanced word which is not eventually periodic is called *Sturmian*.

The following standard result describes the principal properties of balanced infinite words which will be applied in this paper:

**Theorem 2**. *If $x \in \Sigma$ is balanced then the limit $\varsigma(x):= \lim_{n \to \infty} \varsigma(\pi_n(x))$ exists. For each $\gamma \in [0,1]$, let $X_\gamma$ denote the set of all recurrent balanced infinite words $x \in \Sigma$ for which $\varsigma(x)=\gamma$. These sets have the following properties:*

1)  *Each $X_\gamma$ is compact and nonempty.*

2)  *For each $\gamma \in [0,1]$, the restriction of $T$ to $X_\gamma$ is a continuous, minimal, uniquely ergodic transformation of $X_\gamma$. If $\mu$ is the unique ergodic probability measure supported in $X_\gamma$, then $\mu(\{x \colon x_1=1\})=\gamma$.*

3)  *If $\gamma = p/q \in [0,1] \cap \mathbb{Q}$ in lowest terms then the cardinality of $X_\gamma$ is $q$, and for each $x \in X_\gamma$ we have $X_\gamma = \{x,Tx,\ldots,T^{q-1}x\}$. If $\gamma \in [0,1] \setminus \mathbb{Q}$ then $X_\gamma$ is uncountably infinite.*

**Example 3**. We have $X_{2/5}=\{(00101)^\infty, (01010)^\infty, (10100)^\infty, (01001)^\infty, (10010)^\infty\}$.

Theorem 2 does not appear to exist in the literature in the precise form given above, but it may be established without difficulty by combining various results from the second chapter of [35]. The key step in obtaining Theorem 2 is to show that $x \in X_\gamma$ if and only if there exists $\delta \in [0,1)$ such that either $x_n \equiv \lfloor (n+1)\gamma+\delta \rfloor  - \lfloor n\gamma + \delta\rfloor$, or $x_n \equiv \lceil (n+1)\gamma+\delta \rceil  - \lceil n\gamma + \delta\rceil$, see Lemmas 2.1.14 and 2.1.15 of [35]. Once this identification has been made, the dynamical properties of $X_\gamma$ under the shift transformation largely follow from the properties of the rotation map $z \mapsto z+\gamma$ defined on $\mathbb{R}/\mathbb{Z}$.

Given a nonempty finite word $u=(u_i)^n_{i=1}$ and real number $\alpha \in [0,1]$, we put $$\mathcal{A}^{(\alpha)}(u):= A^{(\alpha)}_{u_n}A^{(\alpha)}_{u_{n-1}}\cdots A^{(\alpha)}_{u_2}A^{(\alpha)}_{u_1}$$ and $$\mathcal{A}(u):=A_{u_n}A_{u_{n-1}}\cdots A_{u_2}A_{u_1}=\mathcal{A}^{(1)}(u).$$ For every $x \in \Sigma$, $\alpha \in [0,1]$ and $n \geq 1$ we also define $$\mathcal{A}^{(\alpha)}(x,n):=\mathcal{A}^{(\alpha)}(\pi_n(x)),\qquad \mathcal{A}(x,n):=\mathcal{A}(\pi_n(x))=\mathcal{A}^{(1)}(x,n).$$ Note that the function $\mathcal{A}(x,n)$ satisfies the cocycle relationship $$\mathcal{A}(x,n+m) = \mathcal{A}(T^nx,m)\mathcal{A}(x,n)$$ for every $x \in \Sigma$, $n,m \geq 1$.

Our main task in proving Theorem 1 is to characterise those infinite words $x \in \Sigma$ for which $\mathcal{A}(x,n)$ grows rapidly in terms of the sets $X_\gamma$. To do this we must be able to specify what is meant by rapid growth. Let us therefore say that an infinite word $x \in \Sigma$ is a *strongly extremal* word for $\mathsf{A}_\alpha$ if there is a constant $\delta>0$ such that ${|\!|\!|}\mathcal{A}^{(\alpha)}(x,n){|\!|\!|}\geq \delta \varrho(\alpha)^n$ for all $n\geq 1$, and *weakly extremal* for $\mathsf{A}_\alpha$ if $\lim_{n\to\infty} {|\!|\!|}\mathcal{A}^{(\alpha)}(x,n){|\!|\!|}^{1/n}=\varrho(\alpha)$. It is obvious that every strongly extremal word is also weakly extremal. Note also that since all norms on $\mathbf{M}_2(\mathbb{R})$ are equivalent, these definitions are unaffected if another norm $\|\cdot\|$ is substituted for ${|\!|\!|}\cdot {|\!|\!|}$. We shall say that $\mathfrak{r} \in [0,1]$ is the *unique optimal $1$-ratio* of $\mathsf{A}_\alpha$ if for every $x \in \Sigma$ which is weakly extremal for $\mathsf{A}_\alpha$ we have $\varsigma(\pi_n(x)) \to \mathfrak{r}$. Note that the existence of a unique optimal $1$-ratio is a nontrivial property, and is shown in Theorem 4. For example, if $\mathsf{A}\subset \mathbf{M}_2(\mathbb{R})$ is a pair of isometries then no unique optimal $1$-ratio for $\mathsf{A}$ exists. It is not difficult to see that if $\mathsf{A}_\alpha$ has a unique optimal $1$-ratio which is irrational, then $\mathsf{A}_\alpha$ cannot satisfy the finiteness property, and it is this principle which underlies the present work as well as the work of Bousch-Mairesse [8] and Kozyakin [29].

The principal technical result of this paper is the following theorem which allows us to relate all of the concepts defined so far in this section:

**Theorem 4**. *There exists a continuous, non-decreasing surjection $\mathfrak{r} \colon [0,1] \to [0,\frac{1}{2}]$ such that for each $\alpha$, $\mathfrak{r}(\alpha)$ is the unique optimal $1$-ratio of $\mathsf{A}_\alpha$. For each $\alpha \in [0,1]$, every element of $X_{\mathfrak{r}(\alpha)}$ is strongly extremal for $\mathsf{A}_\alpha$. Moreover, for every compact set $K \subset (0,1]$ there exists a constant $C_K>1$ such that*

*$$\begin{equation}
\label{niceformula}
C_K^{-1} \leq  \frac{\rho\left(\mathcal{A}^{(\alpha)}(x,n)\right)}{\varrho(\alpha)^n} \leq \frac{\left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(x,n)\right|\!\right|\!\right|}{\varrho(\alpha)^n} \leq C_K
\end{equation}$$ whenever $\alpha \in K$, $x \in X_{\mathfrak{r}(\alpha)}$ and $n \geq 1$. Conversely, if $x \in \Sigma$ is a recurrent infinite word which is strongly extremal for $\mathsf{A}_\alpha$ then $x \in X_{\mathfrak{r}(\alpha)}$, and if $x \in \Sigma$ is any infinite word which is weakly extremal for $\mathsf{A}_\alpha$ then $(1/n)\sum_{k=0}^{n-1}\mathrm{dist}(T^kx,X_{\mathfrak{r}(\alpha)}) \to 0$.*

*Remark 5*. The definition of a strongly extremal infinite word is similar to the one previously proposed by V.  S. Kozyakin [30], whereas the definition of a weakly extremal infinite word is similar to a definition used previously by the fourth named author [47]. In both instances the infinite word is simply referred to as ‘extremal’.

*Remark 6*. Note that balanced/Sturmian words (and measures) arise as optimal trajectories in various optimisation problems – see, e.g., [7, 9, 23, 24].

*Remark 7*. A less general version of parts of Theorem 4 was proved in [47].

The structure of the paper is as follows: Sections 3 and 4 deal with important preliminaries, such as general properties of joint spectral radius and of balanced words. In Section 5 we show that every strongly extremal infinite word is balanced. In Section 6 we introduce an important auxiliary function $S$ defined as the logarithm of the exponent growth of the norm of an arbitrary matrix product taken along balanced words with a fixed 1-ratio. In Section 7 we apply results from preceding sections to prove Theorem 4. Finally, in Section 8 we deduce Theorem 1 from Theorem 4. Section 9 contains some open questions and conjectures.

We believe it is worth describing here briefly how Theorem 4 leads to Theorem 1. Once we have established the existence of such a function $\mathfrak r$, we may take any irrational $\gamma$ and conclude that any element $\alpha$ of the preimage $\mathfrak r^{-1}(\gamma)$ is a counterexample to the finiteness conjecture (since any weakly extremal word must be aperiodic).

To construct a specific counterexample, we take $\gamma=\frac{3-\sqrt5}2$ and choose the *Fibonacci word* $u_\infty$ as a strongly extremal word for this 1-ratio. Recall that $u_\infty=\lim_n u_{(n)}$, where $u_{(1)}=1, u_{(2)}=0$ and $u_{(n+1)}=u_{(n)}u_{(n-1)}$ for $n\ge2$. Now consider the morphism $h:\Omega\to\mathbf{M}_2(\mathbb{R})$ such that $h(0)=A_0, h(1)=A_1$. Denote $B_n:=h(u_{(n)})$; we thus have $B_{n+1}=B_n B_{n-1}$. One can easily show that $\mathrm{tr}\,(B_n)=\tau_n$, the sequence described in Theorem 1. To obtain explicit formulae for $\alpha_*$, we show that the auxillary function $S$ introducted in Section 6 is differentiable at $\gamma = \frac{3-\sqrt{5}}{2}$ and that $-\log\alpha_*=S'\left(\frac{3-\sqrt5}2\right)$. We then compute this derivative, which will yield ([eq:alphastar]).

## General properties of the joint spectral radius and extremal infinite words

We shall begin with some general results concerning the joint spectral radius. The following characterisation of the joint spectral radius will prove useful on a number of occasions:

**Lemma 8**. *Let $\alpha \in [0,1]$ and let $\|\cdot\|$ be any submultiplicative matrix norm. Then: $$\varrho(\alpha) = \inf_{n \geq 1}\max\left\{\left\|\mathcal{A}(x,n)\right\|^{1/n}\colon x \in \Sigma\right\} =\sup_{n \geq 1}\max\left\{\rho\left(\mathcal{A}(x,n)\right)^{1/n}\colon x \in \Sigma\right\}.$$*

*Proof.* We review some arguments from [2, 12]. Fix $\alpha \in [0,1]$ and a matrix norm $\|\cdot\|$, and define $$\varrho_n^+(\alpha,\|\cdot\|):= \max\left\{\left\|A^{(\alpha)}_{i_1}\cdots A^{(\alpha)}_{i_n}\right\|\colon (i_1,\ldots,i_n)\in\{0,1\}^n\right\} = \max \left\{\left\|A^{(\alpha)}(x,n)\right\| \colon x \in \Sigma\right\}$$ and $$\varrho_n^-(\alpha):=\max\left\{\rho\left(A^{(\alpha)}_{i_1}\cdots A^{(\alpha)}_{i_n}\right)\colon i_1,\ldots,i_n\in\{0,1\}\right\} = \max \left\{\rho\left(A^{(\alpha)}(x,n) \right)\colon x \in \Sigma\right\}.$$ Clearly each $\varrho_n^+(\alpha,\|\cdot\|)$ is nonzero, and $\varrho_{n+m}^+(\alpha,\|\cdot\|) \leq \varrho_{n}^+(\alpha,\|\cdot\|)\varrho_{m}^+(\alpha,\|\cdot\|)$ for every $n, m \geq 1$. Applying Fekete’s subadditivity lemma [15] to the sequence $\log \varrho_n^+(\alpha,\|\cdot\|)$ we obtain $$\lim_{n \to \infty} \varrho^+_n(\alpha,\|\cdot\|)^{1/n} = \inf_{n \geq 1} \varrho^+_n(\alpha,\|\cdot\|)^{1/n}.$$ In particular the limit superior in the definition of $\varrho(\alpha)$ is in fact a limit. A well-known result of Berger and Wang [2] implies that $$\lim_{n \to \infty} \varrho^+_n(\alpha,\|\cdot\|)^{1/n} = \limsup_{n \to \infty} \varrho^-_n(\alpha)^{1/n},$$ which in particular implies that the value $\varrho(\alpha)$ is independent of the choice of norm $\|\cdot\|$. Finally, note that if $\rho\left(A_{i_1}^{(\alpha)}\cdots A_{i_n}^{(\alpha)}\right)=\varrho^-_n(\alpha)$ for some $n$, then $\varrho_{nm}^-(\alpha) \geq \rho((A_{i_1}\cdots A_{i_n})^m) = \varrho_n^-(\alpha)^m$ for each $m \geq 1$, and hence the limit superior above is also a supremum. ◻

We may immediately deduce the following corollary, which was originally noted by C. Heil and G. Strang [22]:

**Lemma 9**. *The function $\varrho \colon [0,1] \to\mathbb{R}$ is continuous.*

*Proof.* The first of the two identities given in Lemma 8 shows that $\varrho$ is equal to the pointwise infimum of a family of continuous functions, and hence is upper semi-continuous. The second identity shows that $\varrho$ also equals the pointwise supremum of a family of continuous functions, and hence is lower semi-continuous. ◻

**Lemma 10**. *For each $\alpha\in(0,1]$ there exists a matrix norm $\|\cdot\|_\alpha$ such that $\left\|A_i^{(\alpha)}\right\|_\alpha \leq \varrho(\alpha)$ for $i=0,1$. The matrix norms $\|\cdot\|_\alpha$ may be chosen so that the following additional property is satisfied: for every compact set $K \subset (0,1]$ there exists a constant $M_K>1$ such that $M_K^{-1}\|B\|_\alpha \leq {|\!|\!|}B{|\!|\!|}\leq M_K \|B\|_\alpha$ for all $B \in \mathbf{M}_2(\mathbb{R})$ and all $\alpha \in K$.*

*Proof.* Let $\mathsf{B}=\{B_1,\ldots,B_r\}$ be any finite set of $d \times d$ real matrices and let $\varrho(\mathsf{B})$ be its joint spectral radius. We say that $\mathsf{B}$ is *irreducible* if the only linear subspaces $V \subseteq\mathbb{R}^d$ such that $B_iV \subseteq V$ for every $i$ are $\{0\}$ and $\mathbb{R}^d$. A classic theorem of N. E. Barabanov [1] shows that if $\mathsf{B}$ is irreducible then there exists a constant $M_{\mathsf{B}}>1$ such that for each $n \geq 1$, $$\max\{\|B_{i_1}\dots B_{i_n}\| \colon i_j \in \{1,\ldots,r\}\} \leq M_{\mathsf{B}}\varrho(\mathsf{B})^n.$$ Note in particular that necessarily $\varrho(\mathsf{B})>0$. It is then straightforward to see that if we define for each $v \in \mathbb{R}^d$ $$\|v\|_{\mathsf{B}}:= \sup_{n \geq 0}\left\{\varrho(\mathsf{B})^{-n}\max {|\!|\!|}B_{i_1}\cdots B_{i_n}v{|\!|\!|}\colon i_j \in \{1,\ldots,r\}\right\},$$ where ${|\!|\!|}\cdot{|\!|\!|}$ denotes the Euclidean norm, then $\|\cdot\|_{\mathsf{B}}$ is a norm on $\mathbb{R}^d$ which satisfies $\|B_i v\|_{\mathsf{B}} \leq \varrho(\mathsf{B})\|v\|_{\mathsf{B}}$ for every $i \in \{1,\ldots,r\}$ and $v \in \mathbb{R}^d$. It follows that the operator norm on $\mathbf{M}_2(\mathbb{R})$ induced by $\|\cdot\|_{\mathsf{B}}$ has the property $\|B_i\|_{\mathsf{B}} \leq \varrho(\mathsf{B})$ for each $B_i$. More recent results due to F. Wirth [49, Thm. 4.1] and V. S. Kozyakin [33] show that the constants $M_{\mathsf{B}}$ may be chosen so as to depend continuously on the set of matrices $\mathsf{B}$, subject to the condition that the perturbed matrix families also do not have invariant subspaces. It is easily shown that $\mathsf{A}_\alpha$ is irreducible for every $\alpha \in (0,1]$ and so the lemma follows from these general results. ◻

We immediately obtain the following:

**Lemma 11**. *For each $\alpha \in (0,1]$ we have $\varrho(\alpha)>1$.*

*Proof.* Assume $\varrho(\alpha) \leq 1$ for some $\alpha \in (0,1]$. Then we have $\sup\{\|A^{(\alpha)}\left(0^n\right)\|_\alpha\colon n \geq 1\} \leq 1$ by Lemma 10 and consequently $\sup\{{|\!|\!|}A^n_0{|\!|\!|}\colon n \geq 1\}<\infty$. Since $A_0^n=\left(\begin{smallmatrix} 1 & n \\ 0 & 1\end{smallmatrix}\right)$, we have $\lim_{n \to \infty}{|\!|\!|}A_0^n{|\!|\!|}=+ \infty$ and therefore we must have $\varrho(\alpha)>1$. ◻

Fix some norm $\|\cdot\|_\alpha$ which satisfies the conditions of Lemma 10. The following key result is a variation on part of [38, Thm 2.2]. We include a proof here for the sake of completeness.

**Lemma 12**. *For each $\alpha \in (0,1]$ define $$Z_\alpha:=\bigcap_{n=1}^\infty \left\{x \in \Sigma \colon \left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha = \varrho(\alpha)^n\right\}.$$ Then each $Z_\alpha$ is compact and nonempty, and satisfies $TZ_\alpha \subseteq Z_\alpha$.*

*Proof.* Fix $\alpha \in (0,1]$ and define for each $n\geq 1$ $$Z_{\alpha,n}:= \left\{x \in \Sigma \colon \left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha = \varrho(\alpha)^n\right\}.$$ Clearly each $Z_{\alpha,n}$ is closed. If some $Z_{\alpha,n}$ were to be empty, then by Lemma 10 we would have $\sup\left\{\left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha \colon x \in \Sigma\right\} < \varrho(\alpha)^n$, contradicting Lemma 8. For each $n \geq 1$ we have $Z_{\alpha,n+1}\subseteq Z_{\alpha,n}$, since if $x \in Z_{\alpha,n+1}$ then $$\begin{align*}
\varrho(\alpha)^{n+1}= \left\|\mathcal{A}^{(\alpha)}(x,n+1)\right\|_\alpha &\leq \left\|\mathcal{A}^{(\alpha)}(T^nx,1)\right\|_\alpha \left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha \\&\leq \varrho(\alpha)
\left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha \leq \varrho(\alpha)^{n+1}
\end{align*}$$ using Lemma 10 and it follows that $x \in Z_{\alpha,n}$ also. We deduce that the set $Z_\alpha = \bigcap_{n=1}^\infty Z_{\alpha,n}$ is nonempty. Since each $Z_{\alpha,n}$ is closed, $Z_\alpha$ is closed and hence is compact. Finally, if $x \in Z_{\alpha,n+1}$ then we also have $$\begin{align*}
\varrho(\alpha)^{n+1}= \left\|\mathcal{A}^{(\alpha)}(x,n+1)\right\|_\alpha &\leq \left\|\mathcal{A}^{(\alpha)}(Tx,n)\right\|_\alpha \left\|\mathcal{A}^{(\alpha)}(x,1)\right\|_\alpha \\&\leq \varrho(\alpha)\left\|\mathcal{A}^{(\alpha)}(Tx,n)\right\|_\alpha \leq \varrho(\alpha)^{n+1}
\end{align*}$$ so that $Tx \in Z_{\alpha,n}$, and we deduce from this that $TZ_\alpha \subseteq Z_\alpha$. ◻

The remaining lemmas in this section will be applied in the proof of Theorem 4 to characterise the extremal orbits of $\mathsf{A}_\alpha$.

**Lemma 13**. *Let $\alpha \in (0,1]$ and $x\in\Sigma$. If $x$ is recurrent and strongly extremal for $\mathsf A_\alpha$, then $x \in Z_\alpha$.*

*Proof.* Let $\alpha \in (0,1]$ and $x\in\Sigma \setminus Z_\alpha$, and suppose that $x$ is recurrent. We shall show that $\liminf_{n \to \infty} \varrho(\alpha)^{-n}\left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha = 0$ and therefore $x$ is not strongly extremal, which proves the lemma. Since $x \notin Z_\alpha$, there exist $\varepsilon>0$ and $n_0 \geq 1$ such that $\left\|\mathcal{A}^{(\alpha)}(x,n_0)\right\|_\alpha <(1-\varepsilon)\varrho(\alpha)^{n_0}$. Since $x$ is recurrent, it follows that for each $k \geq 1$ we may find integers $r_k>r_{k-1}>\ldots >r_2>r_1=0$ such that $\left\|\mathcal{A}^{(\alpha)}(T^{r_i}x,n_0)\right\|_\alpha <(1-\varepsilon)\varrho(\alpha)^{n_0}$ for each $i$. By increasing $k$ and passing to a subsequence if necessary, it is clear that we may assume additionally that $r_{i+1}>r_i+n_0$ for $1 \leq i < k$. Define also $r_{k+1}:=r_k+n_0+1$. We have $$\begin{align*}
\left\|\mathcal{A}^{(\alpha)}(x,r_{k+1})\right\|_\alpha & \leq \prod_{i=1}^{k} \left\|\mathcal{A}^{(\alpha)}(T^{r_i}x,n_0)\right\|_\alpha \left\|\mathcal{A}^{(\alpha)}(T^{r_i+n_0}x,r_{i+1}-r_i-n_0)\right\|_\alpha \\
&\leq (1-\varepsilon)^k \varrho(\alpha)^{r_{k+1}},
\end{align*}$$ and since $k$ may be taken arbitrarily large we conclude that $$\liminf_{n \to \infty} \varrho(\alpha)^{-n}\left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha = 0,$$ as desired. ◻

The following lemma is a straightforward corollary of a more general result due to S. J. Schreiber [46, Lemma 1]:

**Lemma 14**. *Let $(f_n)$ be a sequence of continuous functions from $\Sigma$ to $\mathbb{R}$ such that $f_{n+m}(x) \leq f_n(T^mx)+f_m(x)$ for all $x \in \Sigma$ and $n,m \geq 1$. Then for each $x \in \Sigma$ and $m \geq 1$, $$\liminf_{n \to \infty}\frac{1}{nm}\sum_{k=0}^{n-1}f_m(T^kx) \geq \liminf_{n \to \infty} \frac{1}{n}f_n(x).$$*

**Lemma 15**. *Let $\alpha \in (0,1]$ and suppose that the restriction of $T$ to $Z_\alpha$ is uniquely ergodic, with $\mu$ being its unique $T$-invariant Borel probability measure. Then $\mathfrak{r}:=\mu\left(\{x \in \Sigma \colon x_1 =1\}\right)$ is the unique optimal $1$-ratio of $\mathsf{A}_\alpha$, and if $x \in \Sigma$ is weakly extremal, then $$\lim_{n \to \infty}\frac1n\sum_{k=0}^{n-1} \mathrm{dist}\left(T^kx,\mathrm{supp}\,\mu\right) =0.$$*

*Proof.* Let $\mathcal{M}$ denote the set of all Borel probability measures on $\Sigma$ equipped with the weak-\* topology, which is defined to be the smallest topology such that $\mu \mapsto \int f\,d\mu$ is continuous for every continuous function $f \colon \Sigma \to \mathbb{R}$. This topology makes $\mathcal{M}$ a compact metrisable space [41, Thm. II.6.4]. Let us fix $\alpha \in (0,1]$ and suppose that $x \in \Sigma$ is weakly extremal. For each $n \geq 1$ define $\mu_n:=(1/n)\sum_{k=0}^{n-1}\delta_{T^kx} \in \mathcal{M}$, where $\delta_z \in \mathcal{M}$ denotes the Dirac probability measure concentrated at $z \in \Sigma$. We claim that $\lim_{n \to \infty} \mu_n = \mu$ in the weak-\* topology.

Applying Lemma 14 with $f_n(x):=\log \left\|\mathcal{A}^{(\alpha)}\left(x,n\right)\right\|_\alpha$ and noting that $f_n(x) \leq n\log\varrho(\alpha)$ for all $x$ and $n$, we obtain $$\begin{equation}
\label{calc0}\lim_{n \to \infty} \int \frac{1}{N}  \log \left\|\mathcal{A}^{(\alpha)}\left(z,N\right)\right\|_\alpha d\mu_n(z)=\lim_{n \to \infty}\frac{1}{nN}\sum_{i=0}^{n - 1}\log\left\|\mathcal{A}^{(\alpha)}\left(T^ix,N\right)\right\|_\alpha =\log \varrho(\alpha)
\end{equation}$$ for every $N \geq 1$. As in the proof of Lemma 12 we let $Z_{\alpha,N} = \{z \in \Sigma \colon \|\mathcal{A}^{(\alpha)}(z,N)\|_\alpha=\varrho(\alpha)^N\}$ for each $N \geq 1$, and we recall that $Z_{\alpha,N+1}\subseteq Z_{\alpha,N}$ for every $N$. Let $\nu \in \mathcal{M}$ be any limit point of the sequence $(\mu_n)$. If $f \colon \Sigma \to \mathbb{R}$ is any continuous function then it follows easily from the definition of $(\mu_n)$ that $|\int f\,d\nu - \int f\circ T \,d\nu| \leq \limsup_{n \to \infty} |\int f\circ T  d\mu_n - \int f\,d\mu_n| =0$ and it follows that $\nu$ is $T$-invariant. For each $N \geq 1$ we have $$\int \frac{1}{N}  \log \left\|\mathcal{A}^{(\alpha)}(z,N)\right\|_\alpha d\nu(z)=\log \varrho(\alpha),$$ and since $\left\|\mathcal{A}^{(\alpha)}(z,N) \right\|_\alpha\leq \varrho(\alpha)^N$ for all $z \in \Sigma$ it follows from this that $\nu\left(Z_{\alpha,N}\right)=1$. Since this applies for every $N$, and $Z_{\alpha,N+1} \subseteq Z_{\alpha,N}$ for every $N$, we deduce that $\nu(Z_\alpha)=1$. By hypothesis $\mu$ is the unique $T$-invariant element of $\mathcal{M}$ giving full measure to $Z_\alpha$, and it follows that $\nu = \mu$. We have shown that $\mu$ is the only weak-\* accumulation point of the sequence $(\mu_n)$, and since $\mathcal{M}$ is compact and metrisable we deduce that $\lim_{n \to \infty}\mu_n=\mu$, which completes the proof of the claim.

The proof of the lemma now follows easily. Let $f \colon \Sigma \to \mathbb{R}$ be the characteristic function of the set $\{x \in \Sigma \colon x_1=1\}$, and note that $f$ is continuous since this set is both open and closed. Define a further continuous function by $g(x):=\mathrm{dist}(x,\mathrm{supp}\,\mu)$. Since $\mu_n \to \mu$ we may easily derive $$\lim_{n \to \infty} \varsigma(\pi_n(x)) = \lim_{n \to \infty} \frac{1}{n}\sum_{i=0}^{n-1}f\left(T^ix\right) = \lim_{n \to \infty} \int f\,d\mu_n = \int f\,d\mu = \mu(\{x \in \Sigma \colon x_1=1\})=\mathfrak{r}$$ and $$\lim_{n \to \infty} \frac{1}{n}\sum_{i=0}^{n-1}\mathrm{dist}(T^ix,\mathrm{supp}\,\mu) = \lim_{n \to \infty} \int g\,d\mu_n = \int g\,d\mu =0$$ as required. The proof is complete. ◻

## General properties of balanced words

In this short and mostly expository section we present some combinatorial properties of balanced words which will be applied in subsequent sections. We first require some additional definitions.

Given two nonempty finite words $u,v$ of equal length, we write $u < v$ if $u$ strictly precedes $v$ in the lexicographical order: that is, $u < v$ if and only if there is $k \geq 1$ such that $u_k=0$, $v_k=1$, and $u_i=v_i$ when $1 \leq i <k$. We define the *reverse* of a finite word $u$, which we denote by $\tilde u$, to be the word obtained by listing the terms of $u$ in reverse order. That is, if $u = u_1 u_2 \cdots u_n$ then $\tilde u = u_n u_{n-1} \cdots u_1$. We say that a finite word $p$ is a *palindrome* if $\tilde p = p$. Since the reverse of the empty word is also the empty word, the empty word is a palindrome. We say that two finite words $u$ and $v$ of equal length are *cyclic permutations* of each other, and write $u \simeq v$, if there exist finite words $a$ and $b$ such that $u=ab$ and $v=ba$. For each $n\geq 0$ this defines an equivalence relation on the set of words of length $n$.

We begin by collecting together some standard results from [35]:

**Lemma 16**. *Let $\gamma \in (0,1)$ and $x \in X_\gamma$, and choose any $N > \max\{\lceil \gamma^{-1}\rceil, \lceil (1-\gamma)^{-1}\rceil\}$. Then neither $0^N$ nor $1^N$ is a subword of $x$.*

*Proof.* Let $u \prec x$ with $|u|=N$. By [35, Prop. 2.1.10] we have $\gamma|u| +  1 \geq |u|_1 \geq \gamma |u| -1$. In particular we have $|u|_1 > \gamma \lceil \gamma^{-1}\rceil - 1 \geq 0$ and $|u|-|u|_1 > (1-\gamma)\lceil (1-\gamma)^{-1}\rceil -1\geq 0$, so $0<|u|_1<|u|$ and $u$ cannot be equal to $0^N$ or $1^N$. ◻

**Definition 17**. Let $\mathcal{W} \subset \Omega \times \Omega$ be the smallest set with the following two properties: $(0,1) \in \mathcal{W}$; if $(u,v)\in \mathcal{W}$, then $(uv,v) \in \mathcal{W}$ and $(u,vu)\in\mathcal{W}$. We say that $u \in \Omega$ is a *standard word* if either $(v,u) \in \mathcal{W}$ or $(u,v)\in \mathcal{W}$ for some $v \in \Omega$.

**Lemma 18**. *The set of standard words has the following properties:*

1)  *If $u$ is standard, with $|u|=q$ and $|u|_1=p$, then $u^\infty \in X_{p/q}$.*

2)  *For every $\gamma \in [0,1]$ there exists $x \in X_\gamma$ such that for infinitely many $q \in \mathbb{N}$ the word $\pi_q(x)$ is standard.*

*Proof.* (i). If $q=1$ then the result is trivial. For $q>1$, [35, Prop. 2.2.15] shows that every standard word is balanced. If $u$ is standard, then it is clear from the definition that $u^n$ is a subword of a standard word for every $n \geq 1$. In particular every $u^n$ is balanced and therefore $u^\infty$ is balanced.

(ii). Let $x$ be the infinite word defined by $x_n:= \lfloor \gamma(n+2)\rfloor - \lfloor \gamma(n+1)\rfloor \in \{0,1\}$ for all $n \geq 1$. This word is called the *characteristic word* for $\gamma$. It is shown in [35, Prop 2.2.15] that $x$ has the required properties. ◻

The following result is given in the proof of [35, Prop. 2.1.3]. Note that $p$ may be the empty word; for example, this is true in the case $w = 0011$.

**Lemma 19**. *Let $w$ be a finite word which is not balanced, let $u$ and $v$ be subwords of $w$ of equal length such that $|u|_1 \geq 2+|v|_1$, and suppose that $u,v$ have the minimum possible length for which this property may be satisfied. Then there is a palindrome $p$ such that $u=1p 1$ and $v = 0 p 0$.*

The following two results arise in the fourth named author’s PhD thesis [47]:

**Lemma 20**. *Let $w$ be a finite word and $p$ a palindrome, and suppose that $0p0$ and $1p1$ are subwords of $w$. Then there is a finite word $b$, which may be empty, such that either $0p0b1p1$ or $1p1b0p0$ is a subword of $w$.*

*Proof.* Recall that $u\prec v$ means that $u$ is a subword of $v$. Since $0p0$ and $1p1$ are both subwords of $w$, the only alternative is that they occur in an overlapping manner: that is, there are finite words $d,e,f$ such that $0d1e0f1 \prec w$, where $d1e=e0f=p$, or similarly with $0$ and $1$ interchanged. Since $\tilde p = p$, the relation $d1e=e0f=p$ implies $\tilde e 1 \tilde d = e0f$, and since $|\tilde e | = |e|$ we obtain $1=0$, a contradiction. We conclude that the words $0p0$ and $1p1$ cannot overlap, and the result follows. ◻

**Lemma 21**. *Let $u$ be a finite word which is not balanced. Then there exist words $a,w,b$ such that $a w b \prec u$ and one of the following two possibilities holds: either $\tilde b > a$ and $\tilde w > w$, or $\tilde a > b$ and $w > \tilde w$.*

*Proof.* Combining Lemmas 19 and 20 we find that there exist words $p,v$ such that $\tilde p = p$ and either $0p0v1p1 \prec u$, or $1p1v0p0 \prec u$. In the former case we may take $a:=0p$, $b:=p1$ and $w:=0v1$, and in the latter case we may take $a:=1p$, $b:=p0$ and $w:=1v0$. ◻

Finally, we require the following lemma which characterises those finite words for which all cyclic permutations are balanced. This result appears to be something of a “folklore theorem” in the theory of balanced words; to the best of our knowledge, the proof which we present here is original. A version of this result appears as [3, Thm 6.9]. Note that the word $u:=1001$ is an example of a balanced word with the property that $u^\infty$ is not balanced.

**Lemma 22**. *Let $u$ be a nonempty finite word. Then the following are equivalent:*

1)  *Every cyclic permutation of $u$ is balanced.*

2)  *The finite word $u^2$ is balanced.*

3)  *The infinite word $u^\infty$ is balanced.*

*Proof.* It is clear that (iii)$\implies$(ii)$\implies$(i). To prove the implication (i)$\implies$(ii) by we shall show that if $u$ is a nonempty finite word such that $u^2$ is not balanced, then there is a cyclic permutation of $u$ which is not balanced.

Let us then suppose that $u$ is a finite nonempty word such that $u^2$ is not balanced. Let $a,b$ be subwords of $u^2$ of equal length such that $||a|_1-|b|_1|\geq 2$, and suppose that no pair of shorter subwords may be found which also has this property. Clearly we have $||a|_1-|b|_1|=2$, and without loss of generality we shall assume that $|a|_1=2+|b|_1$. By Lemma 19 there exists a palindrome $p$ such that $a=1p1$ and $b=0p0$, and it follows from Lemma 20 that $|a|,|b| \leq |u|$. We may therefore choose words $c$ and $d$ such that $|c|=|d| = |u|-|a|=|u|-|b|$ and $ac \simeq bd \simeq u$. Since $|ac|_1=|bd|_1=|u|_1$ we have $|d|_1=2+|c|_1$, and since $a$ and $b$ are the shortest words with this property we must have $|b|=|a|\leq |c|$. Now, since $ac \simeq u$, it is not difficult to see that every word which is a subword of some cyclic permutation of $u$ and has length at most $|c|$ must occur as a subword of the word $cac$. In particular $b \prec cac$, and since $|b|=|a|$ we have either $b \prec ca$ or $b \prec ac$. In either case we have shown that there exists a cyclic permutation of $u$ which has both $a$ and $b$ as subwords, and no word with that property may be balanced. We conclude that (i) cannot not hold when (ii) does not hold, and so (i)$\implies$(ii) as required.

It is now straightforward to show that (ii)$\implies$(iii). Let $u$ be a finite nonempty word such that $u^2$ is balanced; then every cyclic permutation of $u$ is balanced, since the cyclic permutations of $u$ are precisely the subwords of $u^2$ with length $|u|$. Now, the cyclic permutations of $u^2$ are precisely the words of the form $v^2$ where $v \simeq u$; but since (i)$\implies$(ii), all of these cyclic permutations must be balanced also. Applying the implication (i)$\implies$(ii) again we deduce that $u^4$ is balanced. Repeating this procedure inductively shows that $u^{2^k}$ is balanced for every $k \geq 1$, and this yields (iii). ◻

## Relationships between balanced words and extremal orbits

The principal goal of this section is to show that for each $\alpha \in (0,1]$, every recurrent $x \in \Sigma$ which is strongly extremal for $\mathsf{A}_\alpha$ is balanced. We also prove some related ancillary results which will be applied in the following section.

The following valuable lemma shows that under quite mild conditions the trace, spectral radius, Euclidean norm and smallest diagonal element of a matrix of the form $\mathcal{A}(u)$ approximate each other quite closely. For every $B \in \mathbf{M}_2(\mathbb{R})$ we define $\mathfrak{d}(B)$ to be the minimum modulus of the diagonal entries of $B$.

**Lemma 23**. *Let $\alpha \in [0,1]$ and $N \geq 2$, and let $u$ be a nonempty finite word such that $0^N, 1^N \nprec u$. Then, $$\frac{1}{2N^2}\left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(u)\right|\!\right|\!\right|\leq \mathfrak{d}\left(\mathcal{A}^{(\alpha)}(u)\right) \leq \frac{1}{2}\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u) \leq \rho\left(\mathcal{A}^{(\alpha)}(u)\right) \leq \left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(u)\right|\!\right|\!\right|.$$*

*Proof.* Let $\mathfrak{m}(B)$ denote the maximum of the entries of a non-negative matrix $B \in \mathbf{M}_2(\mathbb{R})$. The inequalities $${|\!|\!|}B{|\!|\!|}= \sqrt{\rho(B^*B)} \leq \sqrt{\mathrm{tr}\,(B^*B)} \leq 2\mathfrak{m}(B)$$ and $$\mathfrak{d}(B) \leq \frac{1}{2}\mathrm{tr}\,B \leq \rho(B) \leq {|\!|\!|}B{|\!|\!|}$$ are elementary. To prove the lemma, it therefore suffices to show that $\mathfrak{m}\left(\mathcal{A}^{(\alpha)}(u)\right) \leq N^2 \mathfrak{d}(\mathcal{A}^{(\alpha)}(u))$ whenever $0^N, 1^N \nprec u$. Since $\mathcal{A}^{(\alpha)}(u)\equiv \alpha^{|u|_1}\mathcal{A}(u)$ it is clearly sufficient to consider only the case $\alpha=1$.

Let us prove this inequality. We shall suppose that the final symbol occurring in $u$ is $0$, since the opposite case is easily dealt with by symmetry. Let $n \geq 1$ and $a_1,\ldots,a_n \geq 1$ be integers such that either $u=0^{a_n}1^{a_{n-1}}0^{a_{n-2}}\cdots1^{a_2}0^{a_1}$ with $n$ odd, or $u=1^{a_n}0^{a_{n-1}}1^{a_{n-2}}\cdots1^{a_2}0^{a_1}$ with $n$ even. By hypothesis we have $a_k \leq N-1$ for every $k$.

For $1 \leq k \leq n$ let us define $$\frac{p_k}{q_k}:=
\cfrac{1}{a_1+
\cfrac{1}{a_2+\dotsb+
\cfrac{1}{a_{k-1}+
\cfrac{1}{a_k}
}}}$$ in least terms, and define also $p_0,q_{-1}:=0$ and $p_{-1},q_0:=1$. The integers $p_k, q_k$ then satisfy the recurrence relations $p_{k}=a_{k}p_{k-1}+p_{k-2}$ and $q_{k}=a_{k}q_{k-1}+q_{k-2}$ for all $k$ in the range $1\leq k\leq n$. A well-known formula for $p_k/q_k$ implies $$\mathcal{A}(u)=A_0^{a_n}A_1^{a_{n-1}}\cdots A_0^{a_1} = \left(\begin{array}{cc}1&a_n\\0&1\end{array}\right) \left(\begin{array}{cc}1&0\\a_{n-1}&1\end{array}\right)\cdots \left(\begin{array}{cc}1&a_1\\0&1\end{array}\right)= \left(\begin{array}{cc}p_n&q_n\\p_{n-1}&q_{n-1}\end{array} \right)$$ if $n$ is odd, and $$\mathcal{A}(u)=A_1^{a_n}A_0^{a_{n-1}}\cdots A_0^{a_1} = \left(\begin{array}{cc}1&0\\a_n&1\end{array}\right)
\left(\begin{array}{cc}1&a_{n-1}\\0&1\end{array}\right)\cdots \left(\begin{array}{cc}1&a_1\\0&1\end{array}\right)= \left(\begin{array}{cc}p_{n-1}&q_{n-1}\\p_{n}&q_{n} \end{array}\right)$$ if $n$ is even (see, e.g., [16]). If $n$ is odd then clearly $\mathfrak{d}(\mathcal{A}(u))=\min\{p_n,q_{n-1}\}$, and since $q_n=a_{n}q_{n-1}+q_{n-2} \leq (a_{n}+1)q_{n-1} \leq Nq_{n-1}$ and $p_{n}/q_{n} \geq 1/(a_1+1) \geq 1/N$ we obtain $\mathfrak{m}(\mathcal{A}(u))=q_n \leq \min\{Np_n,Nq_{n-1}\}< N^2 \mathfrak{d}(\mathcal{A}(u))$ as required. If $n$ is even then similarly $\mathfrak{m}(\mathcal{A}(u))=q_n \leq N q_{n-1} \leq N^2 p_{n-1}=N^2\mathfrak{d}(\mathcal{A}(u))$. The proof is complete. ◻

Let $a,w,b$ be nonempty finite words with $|a|=|b|$. We shall say that $(a,w,b)$ is a *suboptimal triple* if either $\tilde a > b$ and $w > \tilde w$, or $\tilde b > a$ and $\tilde w > w$. We require the following lemma due to V. Blondel, J. Theys and A. Vladimirov [6, Lemma 4.2]:

**Lemma 24**. *Let $w$ be a nonempty finite word. Then $\mathcal{A}(\tilde w) - \mathcal{A}(w) = k(w)J$, where $k(w) \in \mathbb{Z}$ and $$J := A_0A_1 - A_1A_0 = \left(\begin{array}{cc}1&0\\0&-1\end{array}\right).$$ Moreover, $k(w)$ is positive if and only if $w > \tilde w$, and negative if and only if $w < \tilde w$.*

The following is a slightly strengthened version of [6, Lemma 4.3]:

**Lemma 25**. *Let $(a,w,b)$ be a suboptimal triple, let $B_1,B_2$ be non-negative matrices, and let $\alpha \in [0,1]$. Then $$\mathrm{tr}\,\left(B_1 \mathcal{A}^{(\alpha)}(a \tilde w b)B_2\right)\geq \mathrm{tr}\,\left(B_1\mathcal{A}^{(\alpha)}(a w b)B_2\right) + \alpha^{|a w b|_1}\mathfrak{d}(B_1)\mathfrak{d}(B_2).$$*

*Proof.* Since $\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u)=\alpha^{|u|_1}\mathrm{tr}\,\mathcal{A}(u)$ for every finite word $u$ it is clearly sufficient to treat only the case $\alpha=1$. We shall deal first with the case where $\tilde a >b$ and $w > \tilde w$, the alternative case being similar. Since $\tilde a > b$ we may write $a=u 1 c$, $b=\tilde c 0 \tilde v$ for some finite words $c$, $u$ and $v$ (which may be empty). Note that $J$ satisfies the relations $$A_1JA_1= A_0JA_0 = J,\qquad A_0JA_1 = \left(\begin{array}{cc}0 & -1\\ -1 & -1\end{array}\right),\qquad A_1JA_0 = \left(\begin{array}{cc}1 & 1\\ 1 & 0\end{array}\right),$$ and hence by Lemma 24, $$\mathrm{tr}\,\left(\mathcal{A}(a)(\mathcal{A}(\tilde w) - \mathcal{A}(w))\mathcal{A}(b)\right)=k(w) \mathrm{tr}\,\left(\mathcal{A}(u)\left(\begin{array}{cc}1 & 1\\ 1 & 0\end{array}\right)\mathcal{A}(\tilde v)\right)  \geq 1.$$ Now, a direct calculation shows that for any non-negative matrix $C \in \mathbf{M}_2(\mathbb{R})$ we have $\mathrm{tr}\,(B_1CB_2) \geq \mathfrak{d}(B_1)\mathfrak{d}(B_2)\mathrm{tr}\,(C)$. Since the matrix $\mathcal{A}(a)(\mathcal{A}(\tilde w) - \mathcal{A}(w))\mathcal{A}(b)$ is non-negative, we deduce that $$\begin{align*}
 \mathrm{tr}\,(B_1 \mathcal{A}(a \tilde w b)B_2)-  \mathrm{tr}\,(B_1\mathcal{A}(a w b)B_2) &=\mathrm{tr}\,\left(B_1 \mathcal{A}(a)(\mathcal{A}(\tilde w) - \mathcal{A}(w))\mathcal{A}(b) B_2\right)\\
&\geq \mathfrak{d}(B_1)\mathfrak{d}(B_2) \mathrm{tr}\,\left( \mathcal{A}(a)(\mathcal{A}(\tilde w) - \mathcal{A}(w))\mathcal{A}(b) \right)\\
& \geq \mathfrak{d}(B_1)\mathfrak{d}(B_2)
\end{align*}$$ as required. In the case where $\tilde b > a$ and $\tilde w > w$, the integer $k(w)$ and the matrix $A_0JA_1$ each contribute a negative sign to the product $\mathcal{A}(a)(\mathcal{A}(\tilde w) - \mathcal{A}(w))\mathcal{A}(b))$ and the same conclusion may be reached. ◻

We may now prove the following two results which will allow us to characterise extremal orbits in terms of balanced words:

**Lemma 26**. *Let $0 \leq \frac{p}{q} \leq 1$, with the integers $p$ and $q$ not necessarily coprime. Suppose that $|u|=q$, $|u|_1=p$ and $$\begin{equation}
\label{jt}\rho(\mathcal{A}(u)) = \max\left\{\rho(\mathcal{A}(v)) \colon |v|=q\text{ and }|v|_1=p\right\}.
\end{equation}$$ Then the infinite word $u^\infty$ is balanced.*

*Proof.* We shall begin by showing that if $u$ has the properties described then it is balanced. Let us assume for a contradiction that $u$ has these properties but is *not* balanced. By Lemma 21, there exists a suboptimal triple $(a,w,b)$ such that $a w b \prec u$. Let us write $u = s_1 a w b s_2$ and define $\hat u:=s_1 a \tilde w b s_2$. By Lemma 25 we have $\mathrm{tr}\,(\mathcal{A}(\hat u)) > \mathrm{tr}\,(\mathcal{A}(u))$. Since $\mathcal{A}(\hat u)$ and $\mathcal{A}(u)$ are both non-negative matrices with unit determinant, it follows that $$\begin{align*}
\rho(\mathcal{A}(\hat u)) &= \frac{1}{2}\left(\mathrm{tr}\,(\mathcal{A}(\hat u)) + \sqrt{\mathrm{tr}\,(\mathcal{A}(\hat u))^2  -4}\right)> \frac{1}{2}\left(\mathrm{tr}\,(\mathcal{A}(u)) + \sqrt{\mathrm{tr}\,(\mathcal{A}(u))^2  -4}\right) \\ &= \rho(\mathcal{A}(u)).
\end{align*}$$ Since clearly $|\hat u| = |u|$ and $|\hat u |_1 = |u|_1$ this is a contradiction, so $u$ must be balanced as required.

Now, suppose that $u$ satisfies (jt) with $|u|_1=p$ and $|u|=q$, and that $v$ is a cyclic permutation of $u$. It is a well-known property of the spectral radius that $\rho(B_1B_2)=\rho(B_2B_1)$ for any $B_1,B_2 \in \mathbf{M}_2(\mathbb{R})$, and it follows from this that $\rho(\mathcal{A}(v))=\rho(\mathcal{A}(u))$. By applying the preceding argument to $v$ it follows that $v$ is also balanced. We conclude that all of the cyclic permutations of $u$ are balanced, and by Lemma 22 this implies that $u^\infty$ is balanced as required. ◻

**Proposition 27**. *Let $\alpha \in (0,1]$ and suppose that $x \in Z_\alpha$. Then $x$ is balanced.*

*Proof.* To prove the proposition, let us suppose that there exists a recurrent infinite word $x \in Z_\alpha$ which is not balanced. We shall then be able to deduce a contradiction, and the result follows. The general principle of the proof is that if $x$ is recurrent and not balanced, then we can construct a word based on $x$ along which the trace of the product $\mathcal{A}^{(\alpha)}(x,n)$ grows “too rapidly”.

Fix a real number $C_\alpha>1$ such that $C_\alpha^{-1}\|B\|_\alpha \leq \|B\| \leq  C_\alpha \|B\|_\alpha$ for all $B\in \mathbf{M}_2(\mathbb{R})$. By Lemma 11 we have $\varrho(\alpha)>1$, and by Gelfand’s formula we have $\left\|\mathcal{A}^{(\alpha)}\left(0^n\right)\right\|^{1/n}_\alpha \to 1$ as $n \to \infty$. It follows in particular that there is an integer $N_0 \geq 2$ such that $\left\|\mathcal{A}^{(\alpha)}\left(0^{N_0}\right)\right\|_\alpha < \varrho(\alpha)^{N_0}$ and therefore $0^{N_0} \nprec z$ for every $z \in Z_\alpha$. Similarly we may choose $N_1 \geq 2$ such that $1^{N_1} \nprec z$ for every $z \in Z_\alpha$. Let $N:= \max\{N_0,N_1\}$, and choose a further integer $M \geq 2$ such that $$\max\left\{\left\|\mathcal{A}^{(\alpha)}\left(0^M\right)\right\|_\alpha, \left\|\mathcal{A}^{(\alpha)}\left(1^M\right)\right\|_\alpha\right\} <\frac{\varrho(\alpha)^M }{ 2C_\alpha N^2}.$$ If $v$ is any subword of $x$, then there exists $n \geq 0$ such that $\mathcal{A}^{(\alpha)}(v)=\mathcal{A}^{(\alpha)}(T^nx,|v|)$, and since $T^nx \in Z_\alpha$ this implies $$\begin{equation}
\label{pfbal1} \mathfrak{d}\left(\mathcal{A}^{(\alpha)}(v)\right)\geq \frac{1}{2N^2}\left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(v)\right|\!\right|\!\right|\geq \frac{1}{2C_\alpha N^2}\left\|\mathcal{A}^{(\alpha)}\left(T^nx,|v|\right)\right\|_\alpha = \frac{\varrho(\alpha)^{|v|}}{2C_\alpha N^2},
\end{equation}$$ where we have used Lemma 23. On the other hand, for any nonempty finite word $u$, $$\begin{equation}
\label{pfbal4}\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u) \leq 2\rho\left(\mathcal{A}^{(\alpha)}(u)\right) \leq 2 \left\|\mathcal{A}^{(\alpha)}(u)\right\|_\alpha \leq 2\varrho(\alpha)^{|u|}.
\end{equation}$$ Now, since $x$ is not balanced, it by definition has a subword which is not balanced. Applying Lemma 25 to this subword we deduce that there exists a suboptimal triple $(a, w,b)$ such that $a w b \prec x$. Define $\ell:=|a w b|$, and fix an integer $K \geq 1$ such that $$\left(1+\frac{\alpha^\ell}{16C_\alpha^2 N^4 M^2 \varrho(\alpha)^\ell}\right)^K> 2C_\alpha N^2.$$ Since $x$ is recurrent there are infinitely many occurrences of the word $a w b$ as a subword of $x$, and so we may choose words $s_1,\ldots,s_{K+1}$ such that the word $$u^{(0)}:= s_1 (a w b) s_2 (a w b) s_3 \ldots\ldots s_K (a w b) s_{K+1}$$ is a subword of $x$. Let $L:=|u^{(0)}|$, and for $i=1,\ldots,K$ define a new word $u^{(i)}$ by reversing the first $i$ explicit instances of the word $w$ in $u^{(0)}$; that is, $$u^{(1)}:= s_1 (a \tilde w b) s_2 (a w b) s_3 \ldots\ldots s_K (a w b) s_{K+1},$$ $$u^{(2)}:= s_1 (a \tilde w b) s_2 (a \tilde w b) s_3 \ldots\ldots s_K (a w b) s_{K+1},$$ and so forth, up to $$u^{(K)}:= s_1 (a \tilde w b) s_2 (a \tilde w b) s_3 \ldots\ldots s_K (a \tilde w b) s_{K+1}.$$ Note that for each $i$ we have, by applying Lemma 25 $i$ times and using (pfbal1), $$\begin{equation}
\label{pfbal5}\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(i)}) \geq \mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(0)}) \geq 2\mathfrak{d}\left(\mathcal{A}^{(\alpha)}(u^{(0)}) \right)\geq \frac{\varrho(\alpha)^L}{C_\alpha N^{2}},
\end{equation}$$ since $u^{(0)}$ is a subword of $x$. As a consequence we observe that $0^M\nprec u^{(i)}$ for every $i$, since if we were to have $0^M \prec u^{(i)}$ for some $i$ then we could obtain $$\begin{align*}
\frac{\varrho(\alpha)^L}{2C_\alpha N^2} \leq \frac{1}{2}\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(i)}) &\leq \rho\left(\mathcal{A}^{(\alpha)}(u^{(i)})\right) \leq \left\|\mathcal{A}^{(\alpha)}(u^{(i)})\right\|_\alpha \\&\leq \left\|\mathcal{A}^{(\alpha)}\left(0^M\right)\right\|_\alpha . \varrho(\alpha)^{L-M} <\frac{\varrho(\alpha)^L}{2C_\alpha N^2},
\end{align*}$$ a contradiction. Clearly an analogous contradiction would arise if we were to have $1^M \prec u^{(i)}$ and we conclude that $1^M \nprec u^{(i)}$ also.

Now, for $i=1,\ldots,K$ let $c^{(i)}$, $d^{(i)}$ be those words such that $u^{(i-1)}=c^{(i)} a w b d^{(i)}$ and $u_{i}=c^{(i)} a \tilde w b d^{(i)}$. Note that $|c^{(i)}|+|d^{(i)}|+\ell = L$ for each $i$. Making $i$ applications of Lemma 25 and using (pfbal1) yields $$\begin{align*}
\mathrm{tr}\,\mathcal{A}^{(\alpha)}(c^{(i)}) &=\mathrm{tr}\,\mathcal{A}^{(\alpha)}\left(s_1(a\tilde w b)s_2 \ldots s_{i-1} (a\tilde w b)s_i\right) \\
&\geq \mathrm{tr}\,\mathcal{A}^{(\alpha)}\left(s_1(a w b)s_2 \ldots s_{i-1} (a w b)s_i\right) \geq \frac{\varrho(\alpha)^{|c^{(i)}|}}{2C_\alpha N^2},
\end{align*}$$ since the last of these words is a subword of $u^{(0)}$, and $u^{(0)}$ is a subword of $x$. Since $c^{(i)} \prec u^{(i)}$ and $0^M, 1^M\nprec u^{(i)}$ we have $0^M , 1^M \nprec c^{(i)}$, and by Lemma 23 in combination with the preceding inequality this implies $$\begin{equation}
\label{pfbal2} \mathfrak{d}\left(\mathcal{A}^{(\alpha)}(c^{(i)})\right) \geq \frac{1}{4M^2}\mathrm{tr}\,\mathcal{A}^{(\alpha)}(c^{(i)}) \geq \frac{\varrho(\alpha)^{|c^{(i)}|}}{4C_\alpha N^2 M^2}.
\end{equation}$$ Equally, since $d^{(i)} \prec u^{(0)}$ and $u^{(0)}$ is a subword of $x$, we may apply (pfbal1) to obtain $$\begin{equation}
\label{pfbal3}\mathfrak{d} \left(\mathcal{A}^{(\alpha)}(d^{(i)}) \right)\geq \frac{\varrho(\alpha)^{|d^{(i)}|}}{2C_\alpha N^2}.
\end{equation}$$ We may now complete the proof. Combining (pfbal2), (pfbal3), and (pfbal4) we obtain for each $i$ $$\alpha^{|a w b|_1}\mathfrak{d}\left( \mathcal{A}^{(\alpha)}(c^{(i)})\right) \mathfrak{d}\left( \mathcal{A}^{(\alpha)}(d^{(i)})\right) \geq \frac{\alpha^\ell\varrho(\alpha)^{L-\ell}}{8C_\alpha^2 N^4 M^2}\geq \frac{\alpha^\ell}{16C_\alpha^2 N^4 M^2\varrho(\alpha)^\ell} \mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(i-1)}),$$ and hence by Lemma 25, $$\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(i)}) \geq \left(1+\frac{\alpha^\ell}{16C_\alpha^2 N^4M^2\varrho(\alpha)^\ell}\right)\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(i-1)}).$$ In combination with (pfbal4) and (pfbal5) this yields $$\begin{align*}
2\varrho(\alpha)^L \geq \mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(K)}) &\geq \left(1+\frac{\alpha^\ell}{16C_\alpha^2 N^4M^2\varrho(\alpha)^\ell}\right)^K\mathrm{tr}\,\mathcal{A}^{(\alpha)}(u^{(0)}) \\&\geq \left(1+\frac{\alpha^\ell}{16C_\alpha^2 N^4M^2\varrho(\alpha)^\ell}\right)^K \cdot\frac{\varrho(\alpha)^L}{C_\alpha N^2},
\end{align*}$$ contradicting our choice of $K$. The proof is complete. ◻

## Study of the growth of matrix products along balanced words

In this section we analyse in detail the exponential growth rate of $\mathcal{A}(x,n)$ in the limit as $n \to \infty$ for $x \in X_\gamma$, investigating in particular the manner in which this value depends on $\gamma$. A construction with similar properties is discussed briefly in [8, §4.3]. The results of this section are summarised in the following proposition:

**Proposition 28**.

- *There exists a continuous concave function $S \colon [0,1] \to \mathbb{R}$ such that for each $\gamma \in [0,1]$, $$\lim_{n \to \infty} \frac{1}{n}\log\left|\!\left|\!\left|\mathcal{A}(x,n)\right|\!\right|\!\right|= \lim_{n \to \infty} \frac{1}{n}\log\rho(\mathcal{A}(x,n)) = S(\gamma)$$ uniformly for $x \in X_\gamma$.*

- *If $\gamma=p/q \in [0,1]\cap\mathbb{Q}$ then $S(\gamma)=q^{-1}\log \rho(\mathcal{A}(x,q))$ for every $x \in X_\gamma$.*

- *The function $S$ also satisfies $\inf_{\gamma\in[0,1]} S = S(0)=S(1)=0$, $\sup S = S(1/2)=\log \varrho(1)$, and $S(\gamma)=S(1-\gamma)$ for all $\gamma \in [0,1]$.*

- *The function $S$ is non-decreasing on $\left[0,\frac12\right]$.*

The proof of Proposition 28 is given in the form of a sequence of lemmas. Specifically, the result follows by combining Lemmas 29–31 and Lemma 33 below.

**Lemma 29**. *Let $\gamma \in [0,1]$. Then there exists a real number $S(\gamma)$ such that $$\lim_{n \to \infty}\frac{1}{n}\log \left|\!\left|\!\left|\mathcal{A}(x,n)\right|\!\right|\!\right|=\lim_{n \to \infty}\frac{1}{n}\log\rho( \mathcal{A}(x,n))=S(\gamma)$$ uniformly over $x \in X_\gamma$.*

*Proof.* In the cases $\gamma=0$, $\gamma=1$ the lemma is trivial, since by Theorem 2 the set $X_\gamma$ consists of a single point which is fixed under $T$, and the result follows by Gelfand’s formula. To prove the lemma in the nontrivial cases we use a result due to A. Furman [17] on uniform convergence for linear cocycles over homeomorphisms. Since in general the transformations $T \colon X_\gamma \to X_\gamma$ are not homeomorphisms, this is achieved via an auxiliary construction.

Let us fix $\gamma \in (0,1)$. Define a space of two-sided sequences ${\hat X}_\gamma \subset \{0,1\}^{\mathbb{Z}}$ as follows: the sequence $x=(x_n)_{n \in \mathbb{Z}} \in \{0,1\}^{\mathbb{Z}}$ belongs to ${\hat{X}}_{\gamma}$ if and only if there exists $\delta \in [0,1]$ such that either $x_n \equiv  \lceil (n+1)\gamma + \delta \rceil - \lceil n\gamma + \delta \rceil$ for all $n \in \mathbb{Z}$, or $x_n \equiv  \lfloor (n+1)\gamma + \delta \rfloor - \lfloor n\gamma + \delta \rfloor$ for all $n \in \mathbb{Z}$.

It follows from the discussion subsequent to the statement of Theorem 2 that the two-sided sequence $(x_i)_{i \in \mathbb{Z}}$ belongs to ${\hat{X}}_\gamma$ if and only if the one-sided sequence $(x_{i+k})_{i =1}^\infty$ belongs to $X_\gamma$ for every $k \in \mathbb{Z}$. We equip ${\hat{X}}_\gamma$ with the topology it inherits from the infinite product topology on $\{0,1\}^{\mathbb{Z}}$, and define $\hat{T} \colon {\hat{X}}_\gamma \to {\hat{X}}_\gamma$ by $\hat{T}[(x_i)_{i \in \mathbb{Z}}]:=(x_{i+1})_{i \in \mathbb{Z}}$ analogously to the definition of $T$. In the same manner as for the transformation $T \colon X_\gamma \to X_\gamma$, one may show that $\hat T \colon {\hat{X}}_\gamma \to {\hat{X}}_\gamma$ is a continuous, uniquely ergodic transformation of a compact metrisable space.

Finally, we define $\hat{\mathcal{A}} \colon {\hat{X}}_\gamma \times \mathbb{Z} \to \mathbf{M}_2(\mathbb{R})$ in the following manner: given $x=(x_i)_{i \in \mathbb{Z}} \in {\hat{X}}_\gamma$ and $n \geq 1$, we define $\hat{\mathcal{A}}(x,n):=A_{x_n}\cdots A_{x_1}$, $\hat{\mathcal{A}}(x,-n):= A_{x_{-(n-1)}}^{-1}A_{x_{-(n-2)}}^{-1}\cdots A_{x_{0}}^{-1} = \hat{\mathcal{A}}(\hat{T}^{-n}x,n)^{-1}$, and $\hat{\mathcal{A}}(x,0)=I$. It may be directly verified that $\hat{\mathcal{A}}$ is continuous and satisfies the following cocycle relation: for all $x \in {\hat{X}}_\gamma$ and $n,m \in \mathbb{Z}$, we have $\hat{\mathcal{A}}(x,n+m)= \hat{\mathcal{A}}(\hat{T}^nx,m)\hat{\mathcal{A}}(x,n)$.

Now let $N\geq 1$ be as given by Lemma  16. For each $x \in X_\gamma$ we have $0^N, 1^N \nprec x$. Since for each $x = (x_i)_{i \in \mathbb{Z}} \in \hat{X}_\gamma$ we have $(x_i)_{i=1}^\infty \in X_\gamma$, it follows from this that the matrix product which defines $\hat{\mathcal{A}}(x,N)$ is a product of mixed powers of $A_0$ and $A_1$, and does not simply equal $A_0^N$ or $A_1^N$. A simple calculation shows that this implies that for each $x \in {\hat{X}}_\gamma$, all of the entries of the matrix $\hat{\mathcal{A}}(x,N)$ are strictly positive. We may therefore apply [17, Theorem 3] to deduce that there exists a real number $S(\gamma)$ such that $\frac{1}{n}\log \|\hat{\mathcal{A}}(x,n)\|$ converges uniformly to $S(\gamma)$ for $x \in {\hat{X}}_\gamma$. Since clearly for each $n \geq 1$, $$\left\{\hat{\mathcal{A}}(x,n) \colon x \in {\hat{X}}_\gamma\right\} = \left\{\mathcal{A}(x,n)\colon x \in X_\gamma\right\},$$ this implies that $\frac{1}{n}\log \|\mathcal{A}(x,n)\|$ converges uniformly to $S(\gamma)$ for $x \in X_\gamma$. Since as previously noted we have $0^N, 1^N \nprec x$ for all $x \in X_\gamma$, it follows immediately from Lemma 23 that also $\frac{1}{n}\log \rho(\mathcal{A}(x,n)) \to S(\gamma)$ uniformly over $x \in X_\gamma$. The proof is complete. ◻

**Lemma 30**. *The function $S$ has the following properties:*

1)  *Let $\gamma=p/q \in [0,1]$, not necessarily in least terms: then $S(\gamma)=q^{-1}\log \rho(\mathcal{A}(x,q))$ for every $x \in X_{p/q}$.*

2)  *Let $u$ be a finite word such that $|u|=q$, $|u|_1=p$. Then $S(p/q) \geq q^{-1}\log\rho(\mathcal{A}(u))$.*

3)  *Let $\gamma \in [0,1]$ be irrational. Then there exist $x \in X_\gamma$ and a sequence of rational numbers $(p_n/q_n)_{n=1}^\infty$ converging to $\gamma$ such that $S(p_n/q_n)=q_n^{-1}\log \rho(\mathcal{A}(x,q_n))$ for every $n \geq 1$.*

4)  *For every $\gamma \in [0,1]$ we have $S(\gamma)=S(1-\gamma)$.*

*Proof.* (i). By Theorem 2 we have $T^qx=x$ for every $x \in X_{p/q}$, and so for every $x\in X_{p/q}$, $$S(p/q) = \lim_{n \to \infty} \frac{1}{kq}\log\left|\!\left|\!\left|\mathcal{A}(x,kq)\right|\!\right|\!\right|= \lim_{k \to \infty}\frac{1}{kq}\log \left|\!\left|\!\left|\mathcal{A}(x,q)^k\right|\!\right|\!\right|= \frac{1}{q}\log \rho\left(\mathcal{A}(x,q)\right).$$

(ii). Clearly the set of all words $v$ such that $|v|=q$ and $|v|_1=p$ is finite, so there exists a word $v$ which attains the maximum value of $\rho(\mathcal{A}(v))$ within this set. In particular we have $\rho(\mathcal{A}(v))\geq \rho(\mathcal{A}(u))$. By Lemma 26 the infinite word $v^\infty \in \Sigma$ is balanced, and since it is clearly recurrent we have $v^\infty \in X_{p/q}$ by Theorem 2. By part (i) this implies $q^{-1}\log \rho(\mathcal{A}(v))=S(p/q)$ as required.

\(iii\) Let $x \in X_\gamma$ be as given by Lemma 18(ii), and let $(q_n)_{n=1}^\infty$ be a strictly increasing sequence of natural numbers such that $\pi_{q_n}(x)$ is a standard word for every $n$. Define $p_n:=|\pi_{q_n}(x)|_1$ for each $n \geq 1$. By the definition of $X_\gamma$ we have $p_n/q_n \to \gamma$. Since each $\pi_{q_n}(x)$ is standard, $[\pi_{q_n}(x)]^\infty \in X_{p_n/q_n}$ for each $n$ by Lemma 18(i), and by part (i) of the present lemma this implies $S(p_n/q_n)=q_n^{-1}\log \rho(\mathcal{A}(x,q_n))$.

\(iv\) For each finite or infinite word $\omega$, define $\overline{\omega}$ to be the *mirror image* of $\omega$, i.e., the unique word such that $\overline{\omega}_i=1$ if and only if $\omega_i=0$. It is clear that $x \in X_\gamma$ if and only if $\overline{x}\in X_{1-\gamma}$. Define $R=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and note that $R^{-1}A_0R=A_1$ and $R^{-1}A_1R=A_0$. If $x \in X_\gamma$ and $n \geq 1$, then $$R^{-1}\mathcal{A}(x,n)R=(R^{-1}A_{x_n}R)\cdots (R^{-1}A_{x_2}R)(R^{-1}A_{x_1}R) = \mathcal{A}(\overline{x},n)$$ and in particular $\rho(\mathcal{A}(x,n))=\rho(\mathcal{A}(\overline{x},n))$. It follows easily that $S(\gamma)=S(1-\gamma)$. ◻

**Lemma 31**. *The function $S$ satisfies $S(0)=\inf S = 0$ and $S(\frac{1}{2})=\sup S = \log \varrho(1)$.*

*Proof.* The reader may easily verify that $$\begin{equation}
\label{S1}{|\!|\!|}A_1{|\!|\!|}={|\!|\!|}A_0{|\!|\!|}={|\!|\!|}A_0A_1{|\!|\!|}^{\frac{1}{2}}={|\!|\!|}A_1A_0{|\!|\!|}^{\frac{1}{2}}=\rho(A_0A_1)^{1/2}= \frac{1+\sqrt{5}}{2}.
\end{equation}$$ By Theorem 2, we have $X_{1/2}=\{(01)^\infty,(10)^\infty\}$, so by Gelfand’s formula we have $$\lim_{n \to \infty}{|\!|\!|}\mathcal{A}(x,n){|\!|\!|}^{1/n} = \rho(A_0A_1)^{\frac{1}{2}} =  \rho(A_1A_0)^{\frac{1}{2}} = \frac{1+\sqrt{5}}{2}$$ when $x \in X_{1/2}$. Let us show that $\varrho(1)=\frac{1+\sqrt{5}}{2}$. In other words, we will prove that $$\sup\left\{{|\!|\!|}\mathcal{A}(x,n){|\!|\!|}^{1/n}\colon x\in\Sigma\right\} = \lim_{n\to\infty}{|\!|\!|}\mathcal{A}((01)^\infty,n){|\!|\!|}^{1/n} =\frac{1+\sqrt{5}}{2}.$$ Suppose $x$ has a tail different from $(01)^\infty$. Then it must contain one of the following subwords: $w_1=11(01)^n1,\ w_2=11(01)^n00, w_3=00(10)^n0, w_4=00(10)^n11$ with $n\ge0$. In view of mirror symmetry, it suffices to deal with $w_1$ and $w_2$. We will show that it is possible to replace them with subwords of $(01)^\infty$, $w_1'$ and $w_2'$ respectively, in such a way that the corresponding growth exponent does not decrease.

Namely, put $w_1'=(10)^{n+1}1$ and $w_2'=(10)^{n+2}$. It is easy to see that for $n\ge1$, $$\begin{align*}
(A_0A_1)^n &= \begin{pmatrix} F_{2n} & F_{2n-1} \\ F_{2n-1} & F_{2n-2}  \end{pmatrix} \\
(A_1A_0)^n &= \begin{pmatrix} F_{2n-2} & F_{2n-1} \\ F_{2n-1} & F_{2n}  \end{pmatrix},
\end{align*}$$ where, as above, $(F_n)_{n=0}^\infty$ is the Fibonacci sequence (with $F_0=F_1=1$). Hence $$A_1^2(A_0A_1)^nA_1 = \begin{pmatrix} F_{2n+1} & F_{2n-1} \\ F_{2n+3} & F_{2n+1}  \end{pmatrix},$$ whereas $$(A_1A_0)^{n+1}A_1 = \begin{pmatrix} F_{2n+2} & F_{2n+1} \\ F_{2n+3} & F_{2n+2}  \end{pmatrix},$$ i.e., $\mathcal A(w_1')$ dominates $\mathcal A(w_1)$ entry-by-entry. Similarly, $$A_1^2(A_0A_1)^nA_0^2 = \begin{pmatrix} F_{2n} & F_{2n+2} \\ F_{2n+2} & F_{2n+4}  \end{pmatrix}$$ and $$(A_1A_0)^{n+2} = \begin{pmatrix} F_{2n+2} & F_{2n+3} \\ F_{2n+3} & F_{2n+4}  \end{pmatrix}.$$ Thus, $\varrho(1)= \frac{1+\sqrt{5}}{2}=e^{S(\frac{1}{2})}$, and since clearly $S(\gamma)\leq \log\varrho(1)$ for every $\gamma \in [0,1]$ this implies that $\sup S = S(1/2)$. On the other hand, it is clear that $X_0$ contains a single point $x$ corresponding to an infinite sequence of zeroes, and for this $x$ we have $S(0)=\log \rho(A_0)=0$. Finally, since every matrix $\mathcal{A}(x,n)$ is an integer matrix which has determinant one and is hence nonzero, every $x \in \Sigma$ has $\frac{1}{n}\log {|\!|\!|}\mathcal{A}(x,n){|\!|\!|}\geq 0$ for all $n$ and therefore $S(\gamma)\geq 0$ for every $\gamma$. ◻

**Lemma 32**. *The restriction of $S$ to $(0,1)\cap\mathbb{Q}$ is concave in the following sense: if $\gamma_1,\gamma_2,\lambda \in (0,1) \cap \mathbb{Q}$ then $S(\lambda \gamma_1+(1-\lambda)\gamma_2) \geq \lambda S(\gamma_1)+(1-\lambda)S(\gamma_2)$.*

*Proof.* For $i=1,2$ let $\gamma_i = p_i/q_i$ in least terms, and let $\lambda =k/m$. Let $M=\max\{q_1,q_2\}$. As a consequence of Lemma 30(i) there exist finite words $u^{(1)},u^{(2)} \in \Omega$ such that $|u^{(i)}|_1=p_i$, $|u^{(i)}|=q_i$ and $S(\gamma_i) = q_i^{-1}\log \mathcal{A}(u^{(i)})$ for each $i$.

Since $0<\gamma_1,\gamma_2<1$ we have $0<|p_i|<|q_i|$ and therefore $0^M, 1^M \nprec (u^{(i)})^\ell$ for $i=1,2$ and every $\ell \geq 1$. In particular, for each $\ell_1,\ell_2 \geq 1$ the word $(u^{(1)})^{\ell_1} (u^{(2)})^{\ell_2}$ does not have $0^{2M}$ or $1^{2M}$ as a subword, and hence by Lemma 23, $$\begin{align*}
\rho\bigl(\mathcal{A}(u^{(1)})^{\ell_1}(u^{(2)})^{\ell_2}\bigr) & \geq \mathfrak{d}\left(\mathcal{A}(u^{(1)})^{\ell_1}(u^{(2)})^{\ell_2}\right) \geq \mathfrak{d}(\mathcal{A}(u^{(1)})^{\ell_1})\mathfrak{d}(\mathcal{A} ((u^{(2)})^{\ell_2}) \\ &\geq \frac{1}{64M^4}\rho\left(\mathcal{A}(u^{(1)})^{\ell_1}\right) \rho\left(\mathcal{A}(u^{(2)})^{\ell_2}\right).
\end{align*}$$ Applying this inequality together with Lemma 30(ii), for each $n \geq 1$ we obtain $$\begin{align*}
S(\lambda \gamma_1 + (1-\lambda)\gamma_2) &= S\left(\frac{kp_1q_2 + (m-k)q_1p_2}{mq_1q_2}\right)\\
&\geq \frac{1}{nmq_1q_2}\log \rho(\mathcal{A}((u^{(1)})^{nkq_2}(u^{(2)})^{n(m-k)q_1}))\\
&\geq \frac{1}{nmq_1q_2}\left(\log \rho(\mathcal{A}((u^{(1)})^{nkq_2})) + \log \rho(\mathcal{A}((u^{(2)})^{n(m-k)q_1})) - \log 64M^4\right)\\
&= \frac{k}{mq_1}\log \rho(\mathcal{A}(u^{(1)})) + \frac{m-k}{mq_2}\log \rho(\mathcal{A}(u^{(2)})) - \frac{\log 64M^4}{nmq_1q_2}\\
&= \lambda S(\gamma_1) + (1-\lambda)S(\gamma_2) -\frac{\log 64M^4}{nmq_1q_2}.
\end{align*}$$ Taking the limit as $n \to \infty$ we obtain the desired result. ◻

**Lemma 33**. *The function $S \colon [0,1]\to \mathbb{R}$ is continuous and concave.*

*Proof.* By Lemma 32, the restriction of $S$ to $(0,1)\cap\mathbb{Q}$ is concave. Define a function $\widetilde S \colon [0,1] \to \mathbb{R}$ by $$\widetilde S(\gamma) := \lim_{\varepsilon \to 0}\sup\left\{S(\gamma_*) \colon \gamma_* \in (0,1) \cap \mathbb{Q} \text{ and }|\gamma_*-\gamma|<\varepsilon\right\}.$$ Note that $\widetilde S$ is well-defined since $S$ is bounded by Lemma  31. We shall show in several stages that $\widetilde S$ is continuous, concave, and equal to $S$ throughout $[0,1]$.

We first shall show that $\widetilde S$ is concave. Let $\gamma_1,\gamma_2,\lambda \in [0,1]$, and choose sequences of rationals $\left(\gamma_1^{(n)}\right)$, $\left(\gamma_2^{(n)}\right)$ and $\left(\lambda_n\right)$ belonging to $(0,1)$, converging respectively to $\gamma_1, \gamma_2$ and $\lambda$, such that $\lim_{n \to \infty} S\left(\gamma_i^{(n)}\right) = \widetilde S(\gamma_i)$ for $i=1,2$. We then have $$\begin{align*}
\widetilde S\left(\lambda \gamma_1 + \left(1-\lambda\right)\gamma_2\right) &\geq \limsup_{n \to \infty} S\left(\lambda_n \gamma_1^{(n)} + \left(1-\lambda_n\right)\gamma_2^{(n)}\right)\\
&\geq \limsup_{n \to \infty} \lambda_n S\left(\gamma_1^{(n)}\right) + \left(1-\lambda_n\right)S\left(\gamma_2^{(n)}\right)\\
&= \lim_{n \to \infty}\lambda_n S\left(\gamma_1^{(n)}\right) + \left(1-\lambda_n\right)S\left(\gamma_2^{(n)}\right)\\& = \lambda \widetilde S(\gamma_1)+\left(1-\lambda\right)\widetilde S(\gamma_2)
\end{align*}$$ using Lemma 32, and $\widetilde S$ is concave as claimed. In particular the restriction of $\widetilde S$ to the interval $(0,1)$ is continuous (see for example [43, Thm 10.3]).

We next claim that $\widetilde S(\gamma)=S(\gamma)$ for rational values $0<\gamma<1$. Given $\gamma \in (0,1) \cap \mathbb{Q}$, choose a sequence of rationals $(\gamma_n)$ such that $\gamma_n \to \gamma$ and $S(\gamma_n) \to \widetilde S(\gamma)$. If $0<\gamma \leq \gamma_n$ for some $n$ then $$S(\gamma) \geq  \left(1-\frac{\gamma}{\gamma_n}\right)S(0)+ \frac{\gamma}{\gamma_n}S(\gamma_n)= \frac{\gamma}{\gamma_n}S(\gamma_n),$$ and similarly if $\gamma_n<\gamma < 1$ then $$S(\gamma) \geq \left(\frac{1-\gamma}{1-\gamma_n}\right)S(\gamma_n) +\left(\frac{\gamma-\gamma_n}{1-\gamma_n}\right)S(1) \geq \left(\frac{1-\gamma}{1-\gamma_n}\right)S(\gamma_n).$$ It follows that by taking the limit as $n \to \infty$ we may obtain $S(\gamma) \geq \widetilde S(\gamma)$, and the converse inequality $\widetilde S(\gamma) \geq S(\gamma)$ is obvious from the definition of $\widetilde S$. This proves the claim.

We now claim that $\lim_{\gamma \to 0} \widetilde S(\gamma)=\widetilde S(0)=0=S(0)$ and $\lim_{\gamma \to 1}\widetilde S(\gamma)=\widetilde S(1)=0=S(1)$. Since $S(\gamma)=S(1-\gamma)$ for every $\gamma \in [0,1]$ by Lemma 30(iv) it is sufficient to prove only the first assertion. By Lemma 31 we have $S(0)=\inf S =0$ and therefore $\inf \widetilde S \geq 0$. Since $\widetilde S$ is concave there must exist $\delta>0$ such that the restriction of $\widetilde S$ to $[0,\delta)$ is monotone, and so if we can show that $\lim_{n \to \infty} \widetilde S(1/n)=0$ then the desired result will follow. By the preceding claim it is sufficient to show that $\lim_{n \to \infty} S(1/n)=0$. For each $n \geq 1$ it is easily verified using Lemma 22 that $(0^n1)^\infty \in X_{1/n}$, so using Lemma 30(i) we may estimate $$0 \leq S\left(\frac{1}{n}\right)=\frac{1}{n+1}\log \rho(A_0^n A_1)  \leq \frac{1}{n+1} \log \mathrm{tr}\,(A_0^n A_1) = \frac{\log (n+2)}{n+1}$$ and therefore $S(1/n) \to 0$. This completes the proof of the claim.

To complete the proof of the lemma it suffices to show that in fact $\widetilde S(\gamma) = S(\gamma)$ when $\gamma$ is irrational. Given $\gamma \in [0,1] \setminus \mathbb{Q}$, let $x \in X_\gamma$ and $(p_n/q_n)_{n=1}^\infty$ be as given by Lemma 30(iii). Since $\widetilde S$ is continuous and agrees with $S$ on the rationals, we may apply parts (iii) and (i) of Lemma 30 to obtain $$S(\gamma)= \lim_{n \to \infty} \frac{1}{q_n}\log \rho(\mathcal{A}(x,q_n)) = \lim_{n \to \infty} S\left(\frac{p_n}{q_n}\right) = \lim_{n \to \infty}\widetilde S\left(\frac{p_n}{q_n}\right) = \widetilde S(\gamma),$$ and we conclude that $\widetilde S \equiv S$ as desired. ◻

To conclude the proof of Proposition 28, we note that the function $S$ being non-decreasing on $\left[0,\frac12\right]$ follows from its concavity and the fact that $\max\limits_{\gamma\in[0,1/2]} S(\gamma)=S(1/2)$.

## Proof of Theorem 4

Before commencing the proof of Theorem 4, we require the following simple lemma:

**Lemma 34**. *For each $\alpha \in [0,1]$ we have $\varrho(\alpha) \geq e^{S(\gamma)}\alpha^\gamma$ for all $\gamma \in [0,1]$. If $\alpha \in (0,1]$ and $X_\gamma \cap Z_\alpha \neq \emptyset$, then $X_\gamma \subseteq Z_\alpha$ and $\varrho(\alpha)=e^{S(\gamma)}\alpha^\gamma$.*

*Proof.* In the case $\alpha=0$, an easy calculation using Proposition 28 and the definition of $\varrho$ shows that $\varrho(\alpha)=\rho(A_0)=1=e^{S(0)}$. It is therefore clear in this case that $\varrho(\alpha)=e^{S(\gamma)}\alpha^\gamma$ if and only if $\gamma=0$. For the rest of the proof let us fix $\alpha \in (0,1]$ and $\gamma \in [0,1]$. For each $x \in X_\gamma$, we have $$\begin{align*}
\log \varrho(\alpha) &=\limsup_{n \to \infty} \sup\left\{\frac{1}{n}\log \left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(z,n)\right|\!\right|\!\right|\colon z \in \Sigma\right\}\geq \lim_{n \to \infty} \frac{1}{n}\log \left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(x,n)\right|\!\right|\!\right|\\&= \lim_{n \to \infty} \left(\frac{1}{n}\log {|\!|\!|}\mathcal{A}(x,n){|\!|\!|}+ \varsigma(\pi_n(x))\log \alpha\right) = S(\gamma)+\gamma \log \alpha
\end{align*}$$ so that $\varrho(\alpha) \geq e^{S(\gamma)}\alpha^\gamma$. If $x \in X_\gamma \cap Z_\alpha$ then by the definition of $Z_\alpha$ we have $$S(\gamma)+\gamma\log\alpha=\lim_{n \to \infty} \frac{1}{n}\log \left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(x,n)\right|\!\right|\!\right|= \lim_{n \to \infty} \frac{1}{n}\log \left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha = \log \varrho(\alpha)$$ so that $\varrho(\alpha)=e^{S(\gamma)}\alpha^\gamma$, and since by Theorem 2 the restriction of $T$ to $X_\gamma$ is minimal it is clear that $X_\gamma \subseteq Z_\alpha$. ◻

We also require the following lemma, which is an easy consequence of a result in [6]:

**Lemma 35**. *Let $\alpha \in [0,1]$ and let $u,v$ be nonempty finite words such that $\rho(\mathcal{A}^{(\alpha)}(u))^{1/|u|} =\rho(\mathcal{A}^{(\alpha)}(v))^{1/|v|} =\varrho(\alpha)$. Then $\varsigma(u)=\varsigma(v)$.*

*Proof.* In [6], Blondel, Theys and Vladimirov define two nonempty finite words $u,v$ to be *essentially equal* if there exist finite words $a,b$ such that $au^\infty = bv^\infty$. In particular it is clear that if $u$ and $v$ are essentially equal then necessarily $\varsigma(u)=\varsigma(v)$. Blondel *et al.* then associate to each nonempty finite word $\omega$ the set $J_\omega=\{\alpha \in [0,1] \colon \mathcal{A}^{(\alpha)}(\omega) = \varrho(\alpha)^{|\omega|}\}$. In [6, Lemma  4.4] it is shown that if $J_u \cap J_v \neq \emptyset$ then $u$ and $v$ are essentially equal. We deduce from this that if $u$ and $v$ are nonempty finite words which satisfy $\rho(\mathcal{A}^{(\alpha)}(u))^{1/|u|} =\rho(\mathcal{A}^{(\alpha)}(v))^{1/|v|} =\varrho(\alpha)$ for some fixed $\alpha \in [0,1]$, then $\alpha \in J_u \cap J_v$ by definition; this implies that $u$ and $v$ are essentially equal, and therefore $\varsigma(u)=\varsigma(v)$. ◻

Now we are ready to prove Theorem 4.

**1. Existence of $\mathfrak r$.** We shall begin by showing that for each $\alpha \in (0,1]$ there exists a unique $\gamma \in [0,1]$ such that $X_{\gamma} \cap Z_\alpha \neq \emptyset$. Let $\alpha \in (0,1]$. By Lemma 12 the set $Z_\alpha$ is compact and invariant under $T$, and this implies that it contains a recurrent point (see e.g. [27, p.130]). It follows by Proposition 27 that $Z_\alpha$ contains a recurrent balanced infinite word, and hence there exists $\gamma_\alpha \in [0,1]$ such that $X_{\gamma_\alpha} \cap Z_\alpha \neq \emptyset$. By Lemma  34 it follows that $e^{S(\gamma_\alpha)}\alpha^{\gamma_\alpha}=\varrho(\alpha)$. We claim that $\gamma_\alpha$ is the unique element of $[0,1]$ with this property. By Lemma 34 this further implies that $X_\gamma \cap Z_\alpha = \emptyset$ when $\gamma\neq\gamma_\alpha$.

To prove this claim, let us suppose that $0 \leq \gamma_1 < \gamma_2 \leq 1$ with $e^{S(\gamma_1)}\alpha^{\gamma_1} =e^{S(\gamma_2)}\alpha^{\gamma_2} =\varrho(\alpha)$, and derive a contradiction. Choose $\lambda_1,\lambda_2 \in [0,1]$ such that $\tilde\gamma_1:=\lambda_1 \gamma_1 + (1-\lambda_1)\gamma_2$ and $\tilde\gamma_2:=\lambda_2 \gamma_1 + (1-\lambda_2)\gamma_2$ are both rational with $\gamma_1\leq \tilde \gamma_1 <\tilde \gamma_2 \leq \gamma_2$. Applying Proposition 28 we deduce $$\begin{align*}
S(\tilde\gamma_i)+\tilde\gamma_i\log\alpha &= S(\lambda_i\gamma_1+(1-\lambda_i)\gamma_2)+ (\lambda_i\gamma_1+(1-\lambda_i)\gamma_2)\log\alpha\\
&\geq \lambda_i(S(\gamma_1)+\gamma_1\log\alpha) +(1-\lambda_i)(S(\gamma_2)+\gamma_2\log\alpha) = \log\varrho(\alpha),
\end{align*}$$ and hence $e^{S(\tilde\gamma_i)}\alpha^{\tilde\gamma_i} \geq \varrho(\alpha)$, for $i=1,2$. Applying Lemma 34 it follows that $e^{S(\tilde\gamma_1)}\alpha^{\tilde\gamma_1} =e^{S(\tilde\gamma_2)}\alpha^{\tilde\gamma_2}=\varrho(\alpha)$. Let $x \in X_{\tilde\gamma_1}$ and $y \in X_{\tilde\gamma_2}$, and let $u:=\pi_{q_1}(x)$ and $v:=\pi_{q_2}(y)$. By Proposition 28 we have $\varrho(\alpha)=\rho(\mathcal{A}^{\alpha}(u))^{1/|u|} = \rho(\mathcal{A}^{\alpha}(v))^{1/|v|}$, and since $\varsigma(u)=\tilde\gamma_1<\tilde\gamma_2=\varsigma(v)$ this contradicts Lemma 35. The claim is proved.

Let us define $\mathfrak{r}(\alpha):=\gamma_\alpha$ for all $\alpha \in (0,1]$, and $\mathfrak{r}(0):=0$. Note that $\varrho(0)=\rho(A_0)=1=e^{S(0)}$ as a consequence of Lemma 8 and Proposition 28. It follows from this and the previous arguments that for all $\alpha,\gamma \in [0,1]$ we have $\varrho(\alpha) \geq e^{S(\gamma)}\alpha^\gamma$ with equality if and only if $\gamma=\mathfrak{r}(\alpha)$, and for all $\alpha \in (0,1]$ we have $X_\gamma \cap Z_\alpha \neq \emptyset$ precisely when $\gamma = \mathfrak{r}(\alpha)$, in which case $X_{\mathfrak{r}(\alpha)}\subseteq Z_\alpha$.

**2. Monotonicity of $\mathfrak r$.** We now show that the function $\mathfrak{r}$ thus defined is non-decreasing. Let us suppose that $\alpha_1,\alpha_2 \in [0,1]$ with $\mathfrak{r}(\alpha_1)<\mathfrak{r}(\alpha_2)$; this implies in particular that $\alpha_2$ is nonzero. By the preceding result we have $\varrho(\alpha_1)= e^{S(\mathfrak{r}(\alpha_1))}\alpha_1^{\mathfrak{r}(\alpha_1)}> e^{S(\mathfrak{r}(\alpha_2))}\alpha_1^{\mathfrak{r}(\alpha_2)}$ and similarly $\varrho(\alpha_2)= e^{S(\mathfrak{r}(\alpha_2))}\alpha_2^{\mathfrak{r}(\alpha_2)}> e^{S(\mathfrak{r}(\alpha_1))}\alpha_2^{\mathfrak{r}(\alpha_1)}$. Consequently $\alpha_1^{\mathfrak{r}(\alpha_2)-\mathfrak{r}(\alpha_1)} <e^{S(\mathfrak{r}(\alpha_1))-S(\mathfrak{r}(\alpha_2))} < \alpha_2^{\mathfrak{r}(\alpha_2)-\mathfrak{r}(\alpha_1)}$, and since $\mathfrak{r}(\alpha_2)-\mathfrak{r}(\alpha_1)>0$ we deduce that $\alpha_1<\alpha_2$. We conclude that if $0\leq \alpha_1<\alpha_2\leq 1$ then necessarily $\mathfrak{r}(\alpha_1)\leq \mathfrak{r}(\alpha_2)$ and therefore $\mathfrak{r}$ is non-decreasing as required.

**3. Continuity of $\mathfrak r$.** We may now show that $\mathfrak{r}$ is continuous. Given $\alpha_0 \in (0,1]$ let $\mathfrak{r}_-$ be the limit of $\mathfrak{r}(\alpha)$ as $\alpha \to \alpha_0$ from the left, which exists since $\mathfrak{r}$ is monotone. For every $\alpha \in (0,1]$ we have $\varrho(\alpha)= e^{S(\mathfrak{r}(\alpha))}\alpha^{\mathfrak{r}(\alpha)}$. By Lemma 9 and Proposition 28, $\varrho$ and $S$ are continuous, so taking the left limit at $\alpha_0$ yields $e^{S(\mathfrak{r}(\alpha_0))}\alpha_0^{\mathfrak{r}(\alpha_0)}= \varrho(\alpha_0)=e^{S(\mathfrak{r}_-)}\alpha_0^{\mathfrak{r}_-}$. Since $\mathfrak{r}(\alpha)$ is the unique value for which this equality may hold we deduce that $\mathfrak{r}(\alpha_0)= \mathfrak{r}_-$ as required. Similarly for every $\alpha_0 \in [0,1)$ the limit of $\mathfrak{r}(\alpha)$ as $\alpha \to\alpha_0$ from the right is equal to $\mathfrak{r}(\alpha_0)$, and we conclude that $\mathfrak{r}$ is continuous. Since $\mathfrak{r}(0)=0$ and $\mathfrak{r}(1)=1/2$ as a consequence of Proposition 28, and we have shown that $\mathfrak{r}$ is continuous and monotone, we deduce that $\mathfrak{r}$ maps $[0,1]$ surjectively onto $[0,\frac{1}{2}]$ as claimed.

**4. 1-ratio and characterisation of extremal orbits.** It remains to show that for each $\alpha$ the extremal orbits of $\mathsf{A}_\alpha$ may be characterised in terms of $X_{\mathfrak{r}(\alpha)}$ in the manner described by the Theorem, and that $\mathfrak{r}(\alpha)$ is the unique optimal $1$-ratio of $\mathsf{A}_\alpha$. In the case $\alpha=0$ it is obvious that $x \in \Sigma$ is weakly extremal if and only if it is strongly extremal, if and only if $x =0^\infty \in X_0$, and in this case the proof is then complete. For each $\alpha \in (0,1]$, Lemma 13 shows that every recurrent strongly extremal infinite word belongs to $Z_\alpha$, and therefore belongs to $X_{\mathfrak{r}(\alpha)}$ by Proposition 27 and the uniqueness property of $\mathfrak{r}(\alpha)$.

To show that weakly extremal infinite words accumulate on $X_{\mathfrak{r}(\alpha)}$ in the desired manner we require an additional claim. Given $\alpha \in (0,1]$, we assert that there is a unique $T$-invariant Borel probability measure whose support is contained in $Z_\alpha$, and that this support is equal to $X_{\mathfrak{r}(\alpha)}$. Indeed, let $\mu_{\mathfrak{r}(\alpha)}$ be the unique $T$-invariant measure with support equal to $X_{\mathfrak{r}(\alpha)}$, the existence of which is given by Theorem 2. If $\nu$ is a $T$-invariant Borel probability measure with $\mathrm{supp}\,\nu \subseteq Z_\alpha$, define $\widetilde X := \{x \in \mathrm{supp}\,\nu \colon x \text{ is recurrent}\}$. It follows from the Poincaré recurrence theorem that $\widetilde X$ is dense in $\mathrm{supp}\,\nu$ (see e.g. [27, Prop. 4.1.18]). By Proposition 27 every element of $\widetilde X$ is balanced, and since $\mathfrak{r}(\alpha)$ is the unique $\gamma \in [0,1]$ for which $X_\gamma \cap Z_\alpha \neq \emptyset$, it follows that $\widetilde X \subseteq X_{\mathfrak{r}(\alpha)}$. We conclude that $\mathrm{supp}\,\nu \subseteq X_{\mathfrak{r}(\alpha)}$ and therefore $\nu=\mu_{\mathfrak{r}(\alpha)}$ since the restriction of $T$ to $X_{\mathfrak{r}(\alpha)}$ is known to be uniquely ergodic, which proves the claim. By Theorem 2 we have $\mu_{\mathfrak{r}(\alpha)}(\{x \in \Sigma \colon x_1=1\}) =\mathfrak{r}(\alpha)$, and we may now apply Lemma  15 to see that if $x \in \Sigma$ is weakly extremal for $\mathsf{A}_\alpha$, then $(1/n) \sum_{k=0}^{n-1} \mathrm{dist}(x,X_{\mathfrak{r}(\alpha)}) \to 0$ and $\varsigma(\pi_n(x)) \to \mathfrak{r}(\alpha)$ as required.

It remains only to show that for each $\alpha \in (0,1]$, every $x \in X_{\mathfrak{r}(\alpha)}$ is strongly extremal in the strict fashion described by (niceformula). Given any compact set $K \subseteq (0,1]$, choose an integer $N_K$ large enough that $N_K>\max\{\lceil \mathfrak{r}(\alpha)^{-1}\rceil, \lceil (1-\mathfrak{r}(\alpha))^{-1}\rceil\}$ for every $\alpha \in K$, and let $M_K>1$ be the constant given by Lemma 10. Let $\alpha \in K$ and $x \in X_{\mathfrak{r}(\alpha)}$. By Lemma 16 we have $0^{N_K}, 1^{N_K} \nprec x$, and since $X \subseteq Z_\alpha$ we have $\|\mathcal{A}^{(\alpha)}(x,n)\|_\alpha=\varrho(\alpha)^n$ for all $n \geq 1$. Applying Lemma 23 and Lemma  10, $$\begin{align*}
\frac{\varrho(\alpha)^n}{2M_KN_K^2} &= \frac{1}{2M_KN_K^2}\left\|\mathcal{A}^{(\alpha)}(x,n) \right\|_\alpha \leq \frac{1}{2N_K^2}\left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(x,n)\right|\!\right|\!\right|\leq \rho\left(\mathcal{A}^{(\alpha)}(x,n)\right)\\& \leq \left|\!\left|\!\left|\mathcal{A}^{(\alpha)}(x,n)\right|\!\right|\!\right|\leq M_K\left\|\mathcal{A}^{(\alpha)}(x,n)\right\|_\alpha \leq M_K \varrho(\alpha)^n<2M_KN_K^2\varrho(\alpha)^n
\end{align*}$$ so that (niceformula) holds with $C_K:=2M_K N^2_K$. In particular this shows that for each $\alpha \in (0,1]$, every $x \in X_{\mathfrak{r}(\alpha)}$ is strongly extremal. The proof of the Theorem is complete.

## Proof of Theorem 1

Recall from Proposition 28 that there exists a continuous concave function $S \colon [0,1] \to \mathbb{R}$ such that for each $\gamma \in [0,1]$, $$S(\gamma)= \lim_{n \to \infty} \frac{1}{n} \log {|\!|\!|}\mathcal{A}(x,n){|\!|\!|}=\lim_{n \to \infty} \frac{1}{n} \log \rho(\mathcal{A}(x,n))$$ uniformly for $x \in X_\gamma$. We saw in the course of the proof of Theorem 4 that the function $\mathfrak{r} \colon [0,1] \to [0,\frac{1}{2}]$ is characterised by the fact that $\varrho(\alpha) \geq e^{S(\gamma)}\alpha^\gamma$ for all $\alpha,\gamma \in [0,1]$ with equality if and only if $\gamma=\mathfrak{r}(\alpha)$. Readers who have skipped the proof of Theorem 4 may note that this characterisation can be deduced easily from the definition of $S$ and the statement of Theorem 4.

The proof of Theorem 1 operates by exploiting the concavity of $S$ and the above relationship between $S$ and $\mathfrak{r}$ to compute a value $\alpha_* \in [0,1]$ such that $\mathfrak{r}(\alpha_*) \notin \mathbb{Q}$ as the limit of a series of approximations. We begin with a result from convex analysis.

**Lemma 36**. *For each $\gamma \in \left(0,\frac{1}{2}\right)$, we have $\mathfrak{r}^{-1}(\gamma)=\{\alpha_0\}$ with $\alpha_0 \in (0,1]$ if and only if $S$ is differentiable at $\gamma$ and $S'(\gamma)=-\log \alpha_0$.*

See Figure 1 for a graph of $S(\gamma)$ along with the tangent line of slope $\alpha_*$.

**Figure 1:** Graph of $S(\gamma)$, and tangent line at $\gamma \approx 0.3819660\dots$ of slope $-\log(0.74932\dots)$

$$\includegraphics[width=250pt,height=250pt]{alpha_0_0.5-2.ps}$$

*Proof.* Recall that if $f \colon [a,b] \to \mathbb{R}$ is a concave function then $\eta \in \mathbb{R}$ is called a *subgradient* of $f$ at $z \in [a,b]$ if $f(y) \leq f(z) + \eta(y-z)$ for all $y \in [a,b]$. Furthermore, $f$ is differentiable at $z \in (a,b)$ with $f'(z)=\eta$ if and only if $\eta$ is the unique subgradient of $f$ at $z$ (see for example [43, Thm 25.1]). To prove the lemma it therefore suffices to show that for each $\gamma \in (0,\frac{1}{2})$, $\eta\in \mathbb{R}$ is a subgradient of $S$ at $\gamma$ if and only if $e^{-\eta} \in (0,1]$ and $\mathfrak{r}(e^{-\eta})=\gamma$.

Let us prove that this is the case. For every $\alpha,\gamma\in [0,1]$ we have $e^{S(\mathfrak{r}(\alpha))}\alpha^{\mathfrak{r}(\alpha)} \geq e^{S(\gamma)}\alpha^\gamma$ with equality if and only if $\gamma=\mathfrak{r}(\alpha)$. For each fixed $\alpha \in (0,1)$ it now follows by a simple rearrangement that $-\log \alpha$ is a subgradient of $S$ at $\mathfrak{r}(\alpha)$. Conversely, suppose that $\eta \in \mathbb{R}$ is a subgradient of $S$ at some $\gamma_0 \in (0,\frac{1}{2})$. By Proposition 28, $S$ is monotone increasing on the interval $[0,\frac{1}{2}]$ and therefore we must have $\eta \geq 0$. Since $\eta$ is a subgradient we have $e^{S(\gamma_0)-\eta \gamma_0} \geq e^{S( \gamma)-\eta \gamma}$ for all $\gamma \in [0,1]$, and since $e^{-\eta} \in (0,1]$ it follows that $\gamma_0=\mathfrak{r}(e^{-\eta})$ as required. ◻

The following corollary is not needed in this paper but since it is straightforward, we believe it’s worth mentioning.

**Corollary 37**. *The function $S$ is strictly concave on $[0,1]$ and strictly increasing on $[0,1/2]$.*

*Proof.* If $S$ were not strictly concave, there would be an interval $(\gamma_1,\gamma_2)$ such that $S$ would be linear on this interval. Hence $S'$ would be constant on $(\gamma_1,\gamma_2)$ which would mean, in view of the previous lemma, that $\mathfrak r^{-1}(\gamma)$ would be constant for all $\gamma\in (\gamma_1,\gamma_2)$. This contradicts $\mathfrak r$ being well defined (Theorem 4), whence $S$ is strictly concave.

Since $S$ is non-decreasing, continuous and strictly concave on $[0,1/2]$, it is strictly increasing. ◻

Throughout this section we let $\phi:=\frac{1+\sqrt{5}}{2}$ denote the golden ratio. Recall that a real number $\gamma$ is said to be *Liouville* if for every $k>0$ there exist integers $p,q$ such that $0<|\gamma-p/q|< 1/q^k$. A classical theorem of Liouville asserts that no algebraic number can be Liouville (see, e.g., [21, Theorem 191]). In particular $\phi^{-2}$ is not Liouville.

**Lemma 38**. *Let $\gamma \in [0,\frac{1}{2}]$ and suppose that $\gamma$ is an irrational number which is not Liouville. Then there exists a unique $\alpha \in [0,1]$ such that $\mathfrak{r}(\alpha)=\gamma$.*

*Proof.* By Theorem 4 the function $\mathfrak{r}$ is surjective and monotone, so the set $\mathfrak{r}^{-1}(\gamma)$ is either a point or an interval. To show that this set cannot be an interval, we shall suppose that there exist $\alpha_0 \in (0,1)$ and $\varepsilon>0$ such that $\mathfrak{r}(\alpha)=\gamma$ for all $\alpha \in [e^{-\varepsilon}\alpha_0, e^{\varepsilon}\alpha_0]$, and derive a contradiction.

Since $\gamma$ is irrational but not Liouville, we may choose an integer $k>0$ such that for all integers $p,q$ with $q$ nonzero we have $\left|\gamma - p/q\right| > 1/q^k$. A theorem due to the second named author [38, Thm 1.2] implies that for every $r>0$, $$\max\left\{\rho\left(\mathcal{A}^{(\alpha_0)}(x,m)\right)^{\frac{1}{m}} \colon x \in \Sigma \text{ and }1 \leq m \leq n\right\} = \varrho(\alpha_0)+O\left(\frac{1}{n^r}\right)$$ in the limit as $n \to \infty$. In particular it follows that if $n$ is some sufficiently large integer, then there exist an integer $m$ and an infinite word $x \in \Sigma$ such that $1 \leq m \leq n$ and $$\begin{equation}
\label{rpoint2}\rho\left(\mathcal{A}^{(\alpha_0)}(x,m)\right)^{1/m} >\left(1-\frac{1}{n^{k+1}}\right)\varrho(\alpha)>e^{-\varepsilon n^{-k}}\varrho(\alpha).
\end{equation}$$ Let $\varsigma(\pi_m(x))=p/q$ in least terms; we shall suppose firstly that $\frac{p}{q}-\gamma>0$, the opposite case being similar. By hypothesis we have $\varrho(\lambda\alpha_0)= e^{S(\mathfrak{r}(\lambda\alpha_0))}(\lambda\alpha_0)^{\mathfrak{r}(\alpha_0)} = e^{S(\gamma)}(\lambda\alpha_0)^\gamma=\lambda^{\gamma}\varrho(\alpha_0)$ for every $\lambda \in [e^{-\varepsilon},e^{\varepsilon}]$, and also $\frac{p}{q}-\gamma = |\frac{p}{q}-\gamma| > q^{-k} \geq n^{-k}$. Combining this with (rpoint2) and Lemma  8 we obtain $$\begin{align*}
\varrho\left(e^{\varepsilon}\alpha_0\right) \geq \rho\left(\mathcal{A}^{\left(e^{\varepsilon}\alpha_0\right)}(x,m)\right)^{1/m} &=e^{\varepsilon p/q} \rho\left(\mathcal{A}^{(\alpha_0)}(x,m)\right)^{1/m}\\&> e^{\varepsilon p/q-\varepsilon n^{-k}}\varrho(\alpha_0) = e^{\varepsilon\left(p/q - \gamma- n^{-k}\right)}\varrho\left(e^{\varepsilon}\alpha_0\right)\\&> \varrho\left(e^{\varepsilon}\alpha_0\right),
\end{align*}$$ a contradiction. In the case $\frac{p}{q}-\gamma<0$ we may similarly arrive at the expression $$\varrho\left(e^{-\varepsilon}\alpha_0\right) >e^{-\varepsilon p/q - \varepsilon n^{-k}}\varrho(\alpha_0)= e^{\varepsilon\left(\gamma-p/q-n^{-k}\right)} \varrho\left(e^{-\varepsilon}\alpha_0\right) >\varrho\left(e^{-\varepsilon}\alpha_0\right)$$ which is also a contradiction. The proof is complete. ◻

Let $(F_n)_{n=0}^\infty$ denote the Fibonacci sequence, which is defined by $F_0:=0$, $F_1:=1$ together with the recurrence relation $F_{n+2}:=F_{n+1}+F_n$, and recall that $F_n = (\phi^n - (-1/\phi)^n)/\sqrt{5}$ for every $n \geq 0$. Define a sequence of integers $(\tau_n)_{n=0}^\infty$ by $\tau_0:=1$, $\tau_1=\tau_2:=2$, and $\tau_{n+1}:=\tau_{n}\tau_{n-1}-\tau_{n-2}$ for every $n \geq 2$. Finally, define a sequence of matrices $(B_n)_{n=1}^\infty$ by $B_1:=A_1$, $B_2:=A_0$ and $B_{n+1}:=B_{n}B_{n-1}$ for every $n \geq 2$. The key properties of $F_n$, $B_n$ and $\tau_n$ are summarised in the following three lemmas.

**Lemma 39**. *For each $n \geq 2$ the identities $S(F_{n-2}/F_n)=F_n^{-1}\log \rho(B_n)$ and $F_{n}F_{n-1}-F_{n+1}F_{n-2}=(-1)^n$ hold, and the value $\phi^{-2}$ lies strictly between $F_{n-2}/F_{n}$ and $F_{n-1}/F_{n+1}$.*

*Proof.* Define a sequence of finite words by $u_{(1)}:=1$, $u_{(2)}:=0$, and $u_{(n+1)}:=u_{(n)}u_{(n-1)}$ for every $n \geq 2$. Clearly we have $\mathcal{A}(u_{(n)})=B_n$ for all $n \geq 1$. A simple induction argument shows that each $u_{(n)}$ is a standard word in the sense defined in Lemma 18, and that $|u_{(n)}|=F_n$, $|u_{(n)}|_1=F_{n-2}$ for every $n \geq 2$. By Lemma 18 and Lemma 30(i) we therefore have $[u_{(n)}]^\infty \in X_{F_{n-2}/F_n}$ and consequently $S(F_{n-2}/F_{n}) = F_n^{-1}\log \rho(\mathcal{A}(u_{(n)}))=F_n^{-1}\log \rho(B_n)$ for every $n \geq 2$ as required. The remaining parts of the lemma follow from the fact that the fractions $F_{n-2}/F_n$ are precisely the continued fraction convergents of $\phi^{-2}$. Alternatively these results can be derived from the explicit formula for $(F_n)$. ◻

**Lemma 40**. *For each $n \geq 1$ we have $\mathrm{tr}\,B_n = \tau_n$.*

*Proof.* By direct evaluation the reader may obtain $\mathrm{tr}\,B_1 = \mathrm{tr}\,B_2 =2=\tau_1 = \tau_2$ and $\mathrm{tr}\,B_3 =3= \tau_3$, so it suffices to show that the sequence $(\mathrm{tr}\,B_n)$ satisfies the same recurrence relation as $(\tau_n)$ for all $n \geq 3$. Let us write $$B_n = \left(\begin{array}{cc}a_n&b_n\\c_n&d_n\end{array}\right)$$ for each $n\geq 1$. Notice that we have $a_nd_n-b_nc_n = \det B_n = 1$ for every $n$, and for each $n \geq 2$ the definition $B_{n+1}:=B_nB_{n-1}$ implies the identity $$\left(\begin{array}{cc}a_{n+1}&b_{n+1}\\ c_{n+1}&d_{n+1}\end{array}\right) = \left(\begin{array}{cc}a_na_{n-1}+b_nc_{n-1}& a_nb_{n-1}+b_nd_{n-1}\\c_na_{n-1}+d_nc_{n-1}& c_nb_{n-1}+d_nd_{n-1}\end{array}\right).$$ Fix any $n \geq 3$. By definition we have $$\mathrm{tr}\,B_{n+1} = a_{n+1}+d_{n+1} = a_n a_{n-1} + b_nc_{n-1} + c_n b_{n-1} + d_n d_{n-1}$$ and $$(\mathrm{tr}\,B_n)(\mathrm{tr}\,B_{n-1})= a_n a_{n-1}  + a_n d_{n-1} + d_na_{n-1}+d_n d_{n-1},$$ so we may compute $$\begin{align*}
(\mathrm{tr}\,B_n)(\mathrm{tr}\,B_{n-1})-\mathrm{tr}\,B_{n+1} &= a_n d_{n-1} +d_n a_{n-1}- b_n c_{n-1} - c_n b_{n-1}\\
&= d_{n-1}(a_{n-1}a_{n-2} + b_{n-1}c_{n-2}) + a_{n-1}(c_{n-1}b_{n-2}+d_{n-1}d_{n-2})\\
&\quad- c_{n-1}(a_{n-1}b_{n-2} + b_{n-1}d_{n-2}) - b_{n-1}(c_{n-1}a_{n-2}+d_{n-1}c_{n-2})\\
&= a_{n-2}(a_{n-1}d_{n-1}-b_{n-1}c_{n-1}) + d_{n-2}( a_{n-1}d_{n-1}-b_{n-1}c_{n-1} )\\
& = a_{n-2}+d_{n-2} = \mathrm{tr}\,B_{n-2},\
\end{align*}$$ which establishes the required recurrence relation. ◻

**Lemma 41**. *There exist constants $\delta_1,\delta_2>0$ such that $$\left|\log \tau_n - \log \rho(B_n)\right| =  O\left(e^{-\delta_1F_n}\right)$$ and $$\left|\log \left(1-\frac{\tau_{n-1}}{\tau_{n+1}\tau_{n}}\right)\right| = O\left(e^{-\delta_2F_n}\right)$$ in the limit as $n \to \infty$.*

*Proof.* It is clear that $F_{n-2}/F_n \to \phi^{-2}$ using the formula for $F_n$, and since $S$ is continuous it follows via Lemma 39 that $F_n^{-1}\log \rho(B_n) \to S(\phi^{-2})>0$. Since $\det B_n=1$ and $B_n$ is non-negative, the eigenvalues of $B_n$ are $\rho(B_n)$ and $\rho(B_n)^{-1}$ respectively, so for each $n \geq 1$ we have $\tau_n = \mathrm{tr}\,B_n = \rho(B_n) + \rho(B_n)^{-1}$, where we have used Lemma 40. Hence, $$0 \leq \log \tau_n - \log \rho(B_n) = \log \left(\frac{\rho(B_n)+\rho(B_n)^{-1}}{\rho(B_n)}\right)\leq \frac{1}{\rho(B_n)^2} = O\left(e^{-F_n S(\phi^{-2})}\right),$$ where we have used the elementary inequality $\log (1+x) \leq x$ which holds for all real $x$, and this proves the first part of the lemma.

It follows from this result that $\lim_{n \to \infty} F_n^{-1} \log \tau_n = S(\phi^{-2})$. We may therefore apply this to obtain

$$\begin{align*}
\lim_{n \to \infty}\frac{1}{F_n}\log \left(\frac{\tau_{n-1}}{\tau_{n+1}\tau_{n}}\right) &= \lim_{n \to \infty}\left(\frac{1}{F_n} \log \tau_{n-1} - \frac{1}{F_n} \log \tau_{n+1}- \frac{1}{F_n} \log \tau_{n}\right)\\&= S(\phi^{-2})(\phi^{-1} - \phi - 1) = -2 S(\phi^{-2})<0,
\end{align*}$$ from which the second part of the lemma follows easily. ◻

*Proof of Theorem 1*. We will show that $S'(\phi^{-2})=-\log \alpha_*$, where $\alpha_*$ satisfies the product and limit formulas given in the statement of the Theorem. By Lemma 36 this implies that $\mathfrak{r}(\alpha_*)=\phi^{-2} \notin \mathbb{Q}$, and by Theorem 4 this implies that $\mathsf{A}_{\alpha_*}$ does not satisfy the finiteness property.

By Lemma 36 together with Lemma 38, the derivative $S'(\phi^{-2})$ exists and is finite. Using Lemma  39 and Lemma 41, we may now compute $$\begin{align*}
S'(\phi^{-2})&=\lim_{n \to \infty}\frac{S\left(\frac{F_{n-1}}
{F_{n+1}}\right)-S\left(\frac{F_{n-2}}
{F_{n}}\right)}{\frac{F_{n-1}}
{F_{n+1}}-\frac{F_{n-2}}{F_{n}}}\\
&=\lim_{n \to \infty}\frac{\frac{1}{F_{n+1}}
\log\rho\left(B_{n+1}\right)-\frac{1}{F_{n}}\log
\rho\left(B_{n}\right)}{\frac{F_{n-1}}
{F_{n+1}}-\frac{F_{n-2}}{F_{n}}}\\
&=\lim_{n \to \infty}\frac{{F_{n}}
\log\rho\left(B_{n+1}\right)-{F_{n+1}}\log
\rho\left(B_{n}\right)}{F_nF_{n-1}-
F_{n+1}F_{n-2}}\\
&=\lim_{n \to
\infty}(-1)^n(F_{n}\log\rho\left(B_{n+1}\right)-F_{n+1}\log
\rho(B_n))\\
&=\lim_{n \to \infty}(-1)^n(F_{n}\log\tau_{n+1}-F_{n+1}\log
\tau_n).
\end{align*}$$ Let us define $$\alpha_* := e^{-S'(\phi^{-2})} =  \lim_{n \to \infty}
\left(\frac{\tau_n^{F_{n+1}}}{\tau_{n+1}^{F_n}}\right)^{(-1)^n}$$ which yields the first of the two expressions for $\alpha_*$. We shall derive the second expression. Let us write $\alpha_n:= (\tau_n^{F_{n+1}} / \tau_{n+1}^{F_n})^{(-1)^n}$ for each $n \geq 1$ so that $\alpha_* = \lim_{n \to \infty} \alpha_n$. Applying the recurrence relations for $(F_n)$ and $(\tau_n)$ once more, we obtain for each $n \geq 1$ $$\begin{align*}
\frac{\alpha_{n+1}}{\alpha_n}&= \frac{\left(\tau_{n+1}^{F_{n+2}}/ \tau_{n+2}^{F_{n+1}}\right)^{(-1)^{n+1}}} {\left(\tau_n^{F_{n+1}}/\tau_{n+1}^{F_n}\right)^{(-1)^n}} = \left(\frac{\tau_{n+2}^{F_{n+1}} \tau_{n+1}^{F_n}}{\tau_{n+1}^{F_{n+2}}\tau_n^{F_{n+1}}}\right)^{(-1)^n}\\ &= \left(\frac{\tau_{n+2}}{\tau_{n+1}\tau_{n}}\right)^{(-1)^n F_{n+1}} = \left(\frac{\tau_{n+1}\tau_n - \tau_{n-1}}{\tau_{n+1}\tau_{n}}\right)^{(-1)^n F_{n+1}} = \left(1-\frac{\tau_{n-1}}{\tau_{n+1}\tau_{n}}\right)^{(-1)^nF_{n+1}}.
\end{align*}$$ Since $\tau_1=\tau_2=2$ and $F_1 = F_2 = 1$ we have $\alpha_1=1$. Using the formula above we may now obtain for each $N\geq 2$ $$\alpha_{N} = \alpha_1 \prod_{n=1}^{N-1}\frac{\alpha_{n+1}}{\alpha_n} = \prod_{n=1}^{N-1}\left(1-\frac{\tau_{n-1}} {\tau_{n+1}\tau_n}\right)^{(-1)^nF_{n+1}}.$$ It follows from Lemma 41 that these partial products converge unconditionally in the limit $N \to \infty$, and taking this limit we obtain the desired infinite product expression for $\alpha_*$.

*Remark 42*. The proof of Theorem 1 may be extended to give an explicit estimate for the difference $|\alpha_*-\alpha_N|$ as follows. Note that for each $n \geq 3$ we have $1/3 \leq F_{n-2}/F_n \leq 1/2$ and therefore, by Proposition 28, $$\begin{align*}
F_n^{-1}\log \tau_n &\geq F_n^{-1}\log \rho(B_n) =  S\left(\frac{F_{n-2}}{F_n}\right) \\ &\geq  S\left(\frac{1}{3}\right)=\frac{\log \rho(A_0^2A_1)}{3}=\frac{\log (2+\sqrt{3})}{3}.
\end{align*}$$ On the other hand, if we define a sequence $(\tilde\tau_n)_{n=1}^\infty$ by $\tilde\tau_1=\tilde \tau_2 =\tau_1=\tau_2=2$ and $\tilde\tau_{n+1}:=\tilde\tau_n \tilde\tau_{n-1}$ for $n \geq 3$, then it is clear that $\tau_n \leq \tilde\tau_n = 2^{F_n}$ for every $n \geq 1$. Combining these estimates yields $$\begin{align*}
\left|\log\alpha_N-\log\alpha_*\right| &\leq \sum_{n=N}^\infty F_{n+1} \left|\log \left(1-\frac{\tau_{n-1}}{\tau_{n+1}\tau_n}\right)\right| \leq 2\sum_{n=N}^\infty \frac{F_{n+1}\tau_{n-1}}{\tau_{n+1}\tau_n}\\
&\leq 2\sum_{n=N}^\infty F_{n+1}\frac{2^{F_{n-1}}}{(2+\sqrt{3})^{F_{n+2}/3}}< C_1 \sum_{n=N}^\infty (\phi^{n+1}+1)\theta^{\phi^{n}}\\&\leq 120\sum_{n=N}^\infty \left(\frac{3}{4}\right)^{\phi^n}< 780\left(\frac{3}{4}\right)^{\phi^N}
\end{align*}$$ for all $N \geq 3$, where $$C_1:=\frac{4(2+\sqrt{3})^{1/3}}{\sqrt{5}}= 2.77475\ldots,\qquad\theta:=\left(\frac{8} {(2+\sqrt{3})^{\phi^3}}\right)^{\frac{1}{3\phi \sqrt{5}}}=0.72441\ldots$$ It follows in particular that the value $\alpha_{13}:=\tau_{14}^{F_{13}}/\tau_{13}^{F_{14}}$ satisfies $|\alpha_*-\alpha_{13}|<10^{-62}$, which yields the approximation given in the introduction.

## Further questions

*Is it true that $\alpha_*$ is irrational or transcendental?* The fast rate of convergence of the sequence $\left(\frac{\tau_n^{F_{n+1}}}{\tau_{n+1}^{F_n}}\right)^{(-1)^n}$ suggests that $\alpha_*$ is probably irrational; however, perhaps unexpectedly, this rate itself is not fast enough to claim this. Roughly, to apply known results (see, e.g., [39]), we need $\tau_n$ to grow like $A^{B^n}$ with $A>1$ and $B>2$. Then Theorem 1 from the aforementioned paper would apply. In our setting however we “only” have $B=\phi<2$.

A good illustration how tight the quoted result is is the famous Cantor infinite product $$\prod_{n=0}^\infty \left(1+\frac1{2^{2^n}}\right)$$ equal to 2, despite its “superfast” convergence rate. However, a similar product $$\prod_{n=0}^\infty \left(1+\frac1{2^{3^n}}\right)$$ is indeed irrational. We conjecture that $\alpha_{**}=\mathfrak{r}^{-1}(1-1/\sqrt2)$ (which corresponds to the substitution $0\to001,\ 1\to0$ similarly to $\alpha_*$ corresponding to the Fibonacci substitution $0\to01,\ 1\to0$) is irrational.

**2.** *Is $\mathfrak{r}^{-1}(\gamma)$ always a point when $\gamma$ is irrational?* We know this to be true if $\gamma$ is not Liouville (i.e., for all irrational $\gamma$ except a set of zero Hausdorff dimension) but the method used in Lemma 38 is somewhat limited. We hope to close this gap in a follow-up paper.

**3.** *If the answer to the previous question is yes, then is it true that $\mathfrak{r}^{-1}(\gamma)\notin\mathbb Q$ whenever $\gamma\notin\mathbb Q$?* This question is pertinent to a conjecture of Blondel and Jungers, which says that the finiteness property holds for all matrices with rational entries [26]. Our model should not, therefore, yield a counterexample to this conjecture.

**4.** *Is $\mathfrak{r}^{-1}(\gamma)$ always an interval with nonempty interior when $\gamma$ is rational?* It was shown by the fourth named author in his thesis [47] that $\mathfrak{r}^{-1}\left(\frac12\right)=\left[\frac45,1\right]$, and all other known examples indicate that the answer is positive. However proving this for a general $\gamma\in\mathbb Q$ seems like a difficult question.

**5.** *Does the set of all $\alpha$ such that $\mathfrak{r}(\alpha)\notin \mathbb{Q}$ have zero measure? Does it have zero Hausdorff dimension?* Analogues of these properties are claimed for Bousch-Mairesse’s example but proofs are not given [8].

We conjecture that the graph of $\mathfrak{r}$ is a devil’s staircase with the plateau regions corresponding to $\{\gamma: \mathfrak r(\gamma)\in\mathbb Q\}$ – see Figure 2.

**Figure 2:** Graph of $\mathfrak{r}(\gamma)$

$$\includegraphics[width=250pt,height=250pt,angle=270]{frakr.ps}$$

*Remark 43*. Between the time of submisssion and present, some progress has been made on some of the questions above. Interested readers are welcome to contact the authors above to find out the current progress on these problems.

## Acknowledgement

The authors are indebted to V. S. Kozyakin for his helpful remarks and suggestions.

## References

**[1]** N. E. Barabanov, *On the Lyapunov exponent of discrete inclusions. I*, Avtomat. i Telemekh., (1988), pp. 40–46.

**[2]** M. A. Berger and Y. Wang, *Bounded semigroups of matrices*, Linear Algebra Appl., 166 (1992), pp. 21–27.

**[3]** J. Berstel, A. Lauve, C. Reutenauer, and F. V. Saliola, *Combinatorics on words*, vol. 27 of CRM Monograph Series, American Mathematical Society, Providence, RI, 2009. Christoffel words and repetitions in words.

**[4]** V. D. Blondel, J. Cassaigne, and R. Jungers, *On the number of $\alpha$-power-free binary words of $2<\alpha\leq 7/3$*, Theoret. Comp. Sci., 410 (2009), pp. 2823–2833.

**[5]** V. D. Blondel and Y. Nesterov, *Computationally efficient approximations of the joint spectral radius*, SIAM J. Matrix Anal. Appl., 27 (2005), pp. 256–272 (electronic).

**[6]** V. D. Blondel, J. Theys, and A. A. Vladimirov, *An elementary counterexample to the finiteness conjecture*, SIAM J. Matrix Anal. Appl., 24 (2003), pp. 963–970 (electronic).

**[7]** T. Bousch, *Le poisson n’a pas d’arêtes*, Ann. Inst. H. Poincaré Probab. Statist., 36 (2000), pp. 489–508.

**[8]** T. Bousch and J. Mairesse, *Asymptotic height optimization for topical IFS, Tetris heaps, and the finiteness conjecture*, J. Amer. Math. Soc., 15 (2002), pp. 77–111 (electronic).

**[9]** S. Bullett and P. Sentenac, *Ordered orbits of the shift, square roots, and the devil’s staircase*, Math. Proc. Cambridge Philos. Soc., 115 (1994), pp. 451–481.

**[10]** A. Cicone, N. Guglielmi, S. Serra-Capizzano, and M. Zennaro, *Finiteness property of pairs of $2\times 2$ sign-matrices via real extremal polytope norms*, Linear Algebra Appl., 432 (2010), pp. 796–816.

**[11]** X. Dai, Y. Huang, and M. Xiao, *Almost sure stability of discrete-time switched linear systems: a topological point of view*, SIAM J. Control Optim., 47 (2008), pp. 2137–2156.

**[12]** I. Daubechies and J. C. Lagarias, *Sets of matrices all infinite products of which converge*, Linear Algebra Appl., 161 (1992), pp. 227–263.

**[13]** height 2pt depth -1.6pt width 23pt, *Two-scale difference equations. II. Local regularity, infinite products of matrices and fractals*, SIAM J. Math. Anal., 23 (1992), pp. 1031–1079.

**[14]** J. M. Dumont, N. Sidorov, and A. Thomas, *Number of representations related to a linear recurrent basis*, Acta Arith., 88 (1999), pp. 371–396.

**[15]** M. Fekete, *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*, Math. Z., 17 (1923), pp. 228–249.

**[16]** J. S. Frame, *Continued fractions and matrices*, Amer. Math. Monthly, 56 (1949), pp. 98–103.

**[17]** A. Furman, *On the multiplicative ergodic theorem for uniquely ergodic systems*, Ann. Inst. H. Poincaré Probab. Statist., 33 (1997), pp. 797–815.

**[18]** N. Guglielmi, F. Wirth, and M. Zennaro, *Complex polytope extremality results for families of matrices*, SIAM J. Matrix Anal. Appl., 27 (2005), pp. 721–743 (electronic).

**[19]** N. Guglielmi and M. Zennaro, *On the zero-stability of variable stepsize multistep methods: the spectral radius approach*, Numer. Math., 88 (2001), pp. 445–458.

**[20]** L. Gurvits, *Stability of discrete linear inclusion*, Linear Algebra Appl., 231 (1995), pp. 47–85.

**[21]** G. H. Hardy and E. M. Wright, *An introduction to the theory of numbers*, Oxford University Press, Oxford, sixth ed., 2008. Revised by D. R. Heath-Brown and J. H. Silverman.

**[22]** C. Heil and G. Strang, *Continuity of the joint spectral radius: application to wavelets*, in Linear algebra for signal processing (Minneapolis, MN, 1992), vol. 69 of IMA Vol. Math. Appl., Springer, New York, 1995, pp. 51–61.

**[23]** B. R. Hunt and E. Ott, *Optimal periodic orbits of chaotic systems occur at low period*, Phys. Rev. E, 54 (1996), pp. 328–337.

**[24]** O. Jenkinson, *Frequency locking on the boundary of the barycentre set*, Experiment. Math., 9 (2000), pp. 309–317.

**[25]** R. Jungers, *The joint spectral radius*, vol. 385 of Lecture Notes in Control and Information Sciences, Springer-Verlag, Berlin, 2009. Theory and applications.

**[26]** R. M. Jungers and V. D. Blondel, *On the finiteness property for rational matrices*, Linear Algebra Appl., 428 (2008), pp. 2283–2295.

**[27]** A. Katok and B. Hasselblatt, *Introduction to the modern theory of dynamical systems*, vol. 54 of Encyclopedia of Mathematics and its Applications, Cambridge University Press, Cambridge, 1995. With a supplementary chapter by Katok and Leonardo Mendoza.

**[28]** V. S. Kozyakin, *Algebraic unsolvability of a problem on the absolute stability of desynchronized systems*, Avtomat. i Telemekh., (1990), pp. 41–47.

**[29]** height 2pt depth -1.6pt width 23pt, *A dynamical systems construction of a counterexample to the finiteness conjecture*, in Proceedings of the 44th IEEE Conference on Decision and Control, and the European Control Conference 2005, Seville, Spain, December 2005, pp. 2338–2343.

**[30]** height 2pt depth -1.6pt width 23pt, *Structure of extremal trajectories of discrete linear systems and the finiteness conjecture*, Automat. Remote Control, 68 (2007), pp. 174–209.

**[31]** height 2pt depth -1.6pt width 23pt, *On the computational aspects of the theory of joint spectral radius*, Dokl. Akad. Nauk, 427 (2009), pp. 160–164.

**[32]** height 2pt depth -1.6pt width 23pt, *An explicit Lipschitz constant for the joint spectral radius*, Linear Algebra Appl., 433 (2010), pp. 12–18.

**[33]** height 2pt depth -1.6pt width 23pt, *On explicit a priori estimates of the joint spectral radius by the generalized Gelfand formula*, Differential Equations Dynam. Systems, 18 (2010), pp. 91–103.

**[34]** J. C. Lagarias and Y. Wang, *The finiteness conjecture for the generalized spectral radius of a set of matrices*, Linear Algebra Appl., 214 (1995), pp. 17–42.

**[35]** M. Lothaire, *Algebraic combinatorics on words*, Encyclopedia of Mathematics and its Applications, Cambridge University Press, Cambridge, 2002.

**[36]** M. Maesumi, *Calculating joint spectral radius of matrices and Hölder exponent of wavelets*, in Approximation theory IX, Vol. 2 (Nashville, TN, 1998), Innov. Appl. Math., Vanderbilt Univ. Press, Nashville, TN, 1998, pp. 205–212.

**[37]** B. E. Moision, A. Orlitsky, and P. H. Siegel, *On codes that avoid specified differences*, IEEE Trans. Inform. Theory, 47 (2001), pp. 433–442.

**[38]** I. D. Morris, *A rapidly-converging lower bound for the joint spectral radius via multiplicative ergodic theory*. to appear in Adv. Math.

**[39]** A. V. Nabutovsky, *Irrationality of limits of quickly convergent algebraic numbers sequences*, Proc. Amer. Math. Soc., 102 (1988), pp. 473–479.

**[40]** P. A. Parrilo and A. Jadbabaie, *Approximation of the joint spectral radius of a set of matrices using sum of squares*, in Hybrid systems: computation and control, vol. 4416 of Lecture Notes in Comput. Sci., Springer, Berlin, 2007, pp. 444–458.

**[41]** K. R. Parthasarathy, *Probability measures on metric spaces*, AMS Chelsea Publishing, Providence, RI, 2005. Reprint of the 1967 original.

**[42]** V. Y. Protasov, *The joint spectral radius and invariant sets of linear operators*, Fundam. Prikl. Mat., 2 (1996), pp. 205–231.

**[43]** R. T. Rockafellar, *Convex analysis*, Princeton Landmarks in Mathematics, Princeton University Press, Princeton, NJ, 1997. Reprint of the 1970 original, Princeton Paperbacks.

**[44]** G.-C. Rota, *Gian-Carlo Rota on analysis and probability*, Contemporary Mathematicians, Birkhäuser Boston Inc., Boston, MA, 2003. Selected papers and commentaries, Edited by Jean Dhombres, Joseph P. S. Kung and Norton Starr.

**[45]** G.-C. Rota and G. Strang, *A note on the joint spectral radius*, Nederl. Akad. Wetensch. Proc. Ser. A 63 = Indag. Math., 22 (1960), pp. 379–381.

**[46]** S. J. Schreiber, *On growth rates of subadditive functions for semiflows*, J. Differential Equations, 148 (1998), pp. 334–350.

**[47]** J. Theys, *Joint Spectral Radius: theory and approximations*. PhD thesis, Université Catholique de Louvain, 2005.

**[48]** J. N. Tsitsiklis and V. D. Blondel, *The Lyapunov exponent and joint spectral radius of pairs of matrices are hard—when not impossible—to compute and to approximate*, Math. Control Signals Systems, 10 (1997), pp. 31–40.

**[49]** F. Wirth, *The generalized spectral radius and extremal norms*, Linear Algebra Appl., 342 (2002), pp. 17–40.

[^1]: Research of K. G. Hare supported, in part, by NSERC of Canada. Research of I. D. Morris supported by the EPSRC grant EP/E020801/1.

[^2]: *This is the sequence A022405 from Sloane’s On-Line Encyclopedia of Integer Sequences.*
