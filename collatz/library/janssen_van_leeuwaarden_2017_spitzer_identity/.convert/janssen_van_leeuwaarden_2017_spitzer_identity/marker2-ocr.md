# Spitzer's identity for discrete random walks \*

A.J.E.M. Janssen <sup>†</sup> J.S.H. van Leeuwaarden <sup>‡</sup>

December 6, 2017

## Abstract

Spitzer's identity describes the position of a reflected random walk over time in terms of a bivariate transform. Among its many applications in probability theory are congestion levels in queues and random walkers in physics. We present a derivation of Spitzer's identity for random walks with bounded jumps to the left, only using basic properties of analytic functions and contour integration. The main novelty is a reversed approach that recognizes a factored polynomial expression as the outcome of Cauchy's formula.

**Keywords:** Spitzer's identity; fluctuation theory; transform methods; complex analysis

## 1 Introduction

Random walks are ubiquitous in the modern stochastics literature. This paper deals with the one-dimensional random walk on  $\mathbb{Z}$  describing the partial sums  $S_n := X_1 + \cdots + X_n$  ( $S_0 := 0$ ) of i.i.d. random variables  $X_1, X_2, \dots$ . The stochastic process  $(S_n, n \geq 0)$ , the random walk with steps  $X_n$ , arises in many areas of science to describe the evolution of certain objects subject to random fluctuations, including random walkers in physics, congestion levels in queueing theory and capital positions in insurance mathematics [9, 13]. If we indeed think of a random walk  $(S_n, n \geq 0)$  as modeling capital or congestion, the monetary/physical interpretation means that large values of  $S_n$  are of particular interest, and it is natural to consider the sequence  $\bar{M}_n := \max\{S_0, S_1, \dots, S_n\}$ . The study of  $(\bar{M}_n, n \geq 0)$  and related quantities is referred to as the fluctuation theory of the random walk, a central topic in most classic probability textbooks [3, 7, 8, 12, 21].

Fluctuation theory became highly topical by the rise of queueing theory in the first half of the twentieth century, with foundational works of A.K. Erlang and F. Pollaczek (see the historical account in [14]) and as primary example the waiting time process in the single-server queue. Let consecutive customers arriving to a single-server queue be numbered  $n = 1, 2, \dots$ . Denote by  $B_n$  the service time of customer  $n$ , and by  $C_n$  the time between the arrivals of customers  $n$  and  $n + 1$ . Then with  $X_{n+1} := B_n - C_n$ , and  $W_n$  the waiting time of customer  $n$ , the waiting time process (also known as the Lindley process) is given by

$$W_{n+1} = (W_n + X_{n+1})^+, \quad n = 0, 1, \dots, \quad (1.1)$$

---

\*Dedicated to Prof. Onno J. Boxma on the occasion of his 65th birthday

<sup>†</sup>Department of Mathematics and Computer Science, Eindhoven University of Technology, The Netherlands

<sup>‡</sup>Department of Mathematics and Computer Science, Eindhoven University of Technology, The Netherlands. Email: j.s.h.v.leeuwaarden@tue.nl (corresponding author)

with  $x^+ = \max(0, x)$ ,  $W_0$  assumed zero, and  $X_1, X_2, \dots$  i.i.d. random variables. It is readily seen that  $W_n$  equals  $M_n = \max\{0, X_n, X_n + X_{n-1}, \dots, X_n + \dots + X_1\}$ , and hence  $W_n, \bar{M}_n$  and  $M_n$  are all equal in distribution. This connects queueing theory to many seemingly unrelated questions in applied probability, combinatorics and physics about  $M_n$  (see e.g. [3, 4, 12, 18]).

For general distributions of  $X_n$ , pioneering work of Pollaczek [19, 20] (see also [16, Section 5] and [24, page 174]) resulted in formal solutions of the distribution of  $M_n$  in terms of complex contour integrals (see [1, 5, 15] for the algorithmic aspects of these contour integrals). For the case of general i.i.d.  $X_1, X_2, \dots$ , Spitzer [23] used combinatorial arguments to establish the identity now bearing his name.

**Theorem 1** (Spitzer's identity [23, Theorem 3.1]) *For  $u, t \in \mathbb{C}$  with  $|u| < 1$  and  $\text{Im } t \geq 0$ ,*

$$\sum_{n \geq 0} u^n \mathbb{E}(e^{itM_n}) = \exp \left\{ \sum_{l=1}^{\infty} \frac{u^l}{l} \mathbb{E}(e^{itS_l^+}) \right\}. \quad (1.2)$$

In the course of a century, Spitzer's identity has been proved by several methods, some combinatorial, and some analytical. The most common method in the literature to derive Spitzer's identity is to transform the Lindley process (1.1) into an integral equation for the distribution function of consecutive queue lengths, which is of the Wiener-Hopf type. Switching then from distribution functions to characteristic functions gives rise to a functional equation which is amenable to Wiener-Hopf factorization. Wiener-Hopf factorization was first applied to the stationary single-server queue by Smith [22]. Being a corner stone of applied probability, Spitzer's identity is derived in the famous textbooks [3, Chapter 8], [7, Chapter 8], [8, Chapter 5], [12, Chapter 17], [21, Chapter 1] and [24, Chapter 4], and in all these books the method of choice is the Wiener-Hopf factorization.

In an expository paper on the single-server queue, Kingman [16] reviews the analytical and combinatorial methods to establish Spitzer's identity. According to Kingman [16], the proof methods for the general single-server queue leading to Spitzer's identity used by Pollaczek (contour integrals), Smith (Wiener-Hopf), and Spitzer (combinatorics) turn out to be all variants of a heavily disguised algebraic structure, essentially having to do with the special projection properties of the  $\max(0, \cdot)$  operator. This observation of Kingman, however, applies to the situation when a solution is required for quite general distributions of interarrival and service times, while much of the attention of queueing theorists has been directed to problems in which one or both of these distributions obey additional assumptions, so that more specialized techniques are applicable. These more restricted cases include random walks that are skip-free, so taking steps of maximal size one, in the positive (GI/M/1) or negative (M/G/1) direction, and the case in which the random variables  $X_n$  are integer-valued (or have a lattice distribution, that is, concentrated on the integer multiples of some real number). Using skip-free or lattice properties allows to analyze the process (1.1) by methods that do not rely on Spitzer's identity (1.2).

Indeed, using lattice assumptions, one can consider generating functions (or Laplace transforms) instead of characteristic functions, and the analytic properties of generating functions make it possible to solve for the bivariate generating function

$$\mathcal{F}(u, z) = \sum_{n \geq 0} u^n \mathbb{E}(z^{M_n}) \quad (1.3)$$

using the so-called kernel method. This method was first applied by Crommelin [10, 11] to the stationary version of Lindley's equation (1.1) with  $X_n = A_n - s$ ,  $A_n$  Poisson distributed and  $s$  a

nonnegative integer. The idea is to find the generating function by solving the functional equation for  $\mathcal{F}(u, z)$  using a factorization in terms of the complex-valued roots of the kernel  $z^s - u\mathbb{E}(z^{A_n})$  (see (2.4) below). The function  $\mathcal{F}(u, z)$  is also called Green's function, and like (1.2) completely characterizes the distribution of the position of the reflected random walk at all points in time. For random walks with lattice increments  $X_n$ , the kernel method has been applied to obtain  $\mathcal{F}(u, z)$  in [4, 18]. Building on this general result for  $\mathcal{F}(u, z)$ , we are able to construct a fully analytic proof of the following version of Spitzer's identity.

**Proposition 2** (Spitzer's identity for discrete queues) *Consider the stochastic process  $(M_n, n \geq 0)$  with  $X_n$  an integer-valued random variable with a support that is bounded from below. Then, for  $u, z \in \mathbb{C}$  with  $|u| < 1$  and  $|z| \leq 1$ ,*

$$\mathcal{F}(u, z) = \exp \left\{ \sum_{l=1}^{\infty} \frac{u^l}{l} \mathbb{E}(z^{S_l^+}) \right\}. \quad (1.4)$$

Let us stress that Proposition 2 is less general than Theorem 1. Over the years the identity has appeared under various conditions. Pollaczek [19, 20] assumed light-tailed distributions, and Spitzer's combinatorial proof [23] required the assumption of integer-valued increments, like in our setting. Building on the initial results of Pollaczek, Spitzer, and others, it was realized that a certain care was needed to give rigorous proofs when stretching the assumptions on the increment distribution, with Theorem 1 as the general version in which it appears in [3, 12, 21]. For instance, one could ask whether the Laplace transform is obtained by replacing "it" in (1.2) by  $-\theta$  with  $\theta > 0$ . Or in our case, whether the generating function in Proposition 2 can lead to a result for a Laplace transform, or even a characteristic function.

In Kingman's [16] words, Pollaczek's proof constitutes a dazzling series of manipulations, using an elaborate machinery of contour integration. This also explains why many contemporaries considered Pollaczek's work rather impenetrable. By using Laplace transforms instead of characteristic functions, Pollaczek was able to give an analytic derivation of Spitzer's identity. Like Pollaczek, our proof of Spitzer's identity relies strongly on analytic functions and contour integration. However, the combination of the additional assumptions of integer-valued and *bounded* increments, and a new idea that exploits the kernel method and the analytic properties of generating functions, leads to a short and transparent proof. Providing this proof for Proposition 2 is the principal goal of this paper. It would be relatively easy to extend the scope of Proposition 2. Any continuous distribution can be approximated arbitrarily closely by a lattice distribution (see [17, 25]), and then the discrete version of Spitzer's identity in Proposition 2 can be shown to hold under more general conditions on the distribution of the increments  $X_n$  using continuity arguments. This would introduce quite a few additional technicalities, though.

## 2 Proof of Spitzer's identity

We shall now prove Proposition 2. We consider the discrete queue described by the Markov chain  $(W_n, n \geq 0)$  in (1.1) with  $X_1, X_2, \dots$  a sequence of i.i.d. discrete random variables. We assume that  $X_n$  is integer valued, so that the random walk described by the process  $(M_n, n \geq 0)$  lives on the set of nonnegative integers. Let  $X$  denote a generic random variable equal in distribution to  $X_n$ , and assume

$$X \in \{-s, -s + 1, \dots, -1, 0, 1, \dots\} \quad (2.1)$$

with  $\mathbb{P}(X = -s) \in (0, 1)$  and  $s$  some positive integer. Letting

$$A_n = X_n + s, \quad (2.2)$$

we can write the probability generating function (pgf) of  $X$  as  $\mathbb{E}(z^X) = A(z)z^{-s}$  with  $A(z)$  the pgf of the nonnegative integer-valued random variable  $A$ . Hence,

$$M_{n+1} = (M_n + A_{n+1} - s)^+, \quad n = 0, 1, \dots \quad (2.3)$$

with  $A_1, A_2, \dots$  a sequence of i.i.d. discrete random variables with  $A \stackrel{d}{=} A_1$ . We assume that  $A(z)$  is analytic in a disk  $|z| < R$  with  $R > 1$ .

The outline of the proof of Proposition 2 is now as follows. We shall first obtain the following product representation for  $\mathcal{F}(u, z)$ , which only requires elementary manipulations of the recursion relation (2.3).

**Proposition 3** (Product representation) *For  $|u| < 1$  and  $|z| \leq 1$ ,*

$$\mathcal{F}(u, z) = \frac{1}{z^s - uA(z)} \prod_{k=0}^{s-1} \frac{z - z_k(u)}{1 - z_k(u)} \quad (2.4)$$

with  $z_k(u)$ ,  $k = 0, \dots, s-1$  the  $s$  roots of  $z^s - uA(z)$  within the unit disk  $|z| \leq 1$ .

Proposition 3 is well known, see e.g. [4, 6, 18], but we shall provide a concise derivation in Subsection 2.1 to make this paper self-contained. Continuing then with the representation (2.4), the next step in our proof of Spitzer's identity is to transform the expression (2.4) into a contour-integral representation. This is the main idea in this paper: interpret (2.4) as the outcome of Cauchy's residue theorem, the classical tool from complex analysis to evaluate integrals of analytic functions along closed curves, leading to the following result:

**Proposition 4** (Pollaczek integral) *Let  $0 < \nu < 1$ . There is a  $b \in (1, R)$  such that  $|uw^{-s}A(w)| < 1$  for  $|u| \leq \nu$ ,  $|z| < b = |w|$ , and*

$$\mathcal{F}(u, z) = \frac{1}{1-u} \exp\left(\frac{1}{2\pi i} \oint_{|w|=b} \frac{z-1}{(w-1)(w-z)} \ln(1-uw^{-s}A(w)) dw\right) \quad (2.5)$$

*holds for  $|u| \leq \nu$  and  $|z| < b$ . Here,  $\ln$  denotes the principal value logarithm, given for  $\zeta \in \mathbb{C}$  with  $-\pi < \arg(\zeta) < \pi$  by  $\ln \zeta = \ln |\zeta| + i \arg(\zeta)$ .*

The derivation of Proposition 4 is given in Subsection 2.2. The same proof technique has been used in [5] to establish a contour-integral formula for the pgf of the steady-state queue length in the fixed-cycle traffic-light queue. The proof of Spitzer's identity is then completed in Subsection 2.3 by series expansion of the functions in (2.5) and identifying the resulting contour integrals as probabilities using the inversion formula for generating functions.

## 2.1 Product representation (Proof of Proposition 3)

Let  $|z| \leq 1$ . Observe that

$$\begin{aligned} \mathbb{E}(z^{M_{n+1}}) &= \mathbb{E}(z^{(M_n + X_{n+1})^+}) \\ &= \mathbb{E}(z^{(M_n + X_{n+1})^+} \mathbf{1}_{\{M_n + X_{n+1} \geq 0\}}) + \mathbb{E}(z^{(M_n + X_{n+1})^+} \mathbf{1}_{\{M_n + X_{n+1} < 0\}}) \\ &= \mathbb{E}(z^{M_n + X_{n+1}}) - \mathbb{E}(z^{M_n + X_{n+1}} \mathbf{1}_{\{M_n + X_{n+1} < 0\}}) + \mathbb{P}(M_n + X_{n+1} < 0). \end{aligned} \quad (2.6)$$

Now  $\mathbb{E}(z^{M_n+X_{n+1}}) = \mathbb{E}(z^{M_n})A(z)z^{-s}$ ,

$$\mathbb{E}(z^{M_n+X_{n+1}}\mathbf{1}_{\{M_n+X_{n+1}<0\}}) = \sum_{r=0}^{s-1} \mathbb{P}(M_n + A_{n+1} = r)z^{r-s} \quad (2.7)$$

and  $\mathbb{P}(M_n + X_{n+1} < 0) = \sum_{r=0}^{s-1} \mathbb{P}(M_n + A_{n+1} = r)$ . This gives

$$\mathbb{E}(z^{M_{n+1}}) = \mathbb{E}(z^{M_n})A(z)z^{-s} + \sum_{r=0}^{s-1} \mathbb{P}(M_n + A_{n+1} = r)(1 - z^{r-s}). \quad (2.8)$$

We now derive an expression for the bivariate generating function

$$\mathcal{F}(u, z) = \sum_{n \geq 0} u^n \mathbb{E}(z^{M_n}), \quad |u| < 1, \quad |z| \leq 1, \quad (2.9)$$

using a similar approach as in e.g. [4, 6, 18]. From (2.8) we get

$$\mathcal{F}(u, z) = \mathbb{E}(z^{M_0}) + u \mathcal{F}(u, z)A(z)z^{-s} + u \sum_{r=0}^{s-1} (1 - z^{r-s})F_r(u) \quad (2.10)$$

with  $F_r(u) = \sum_{n=0}^{\infty} \mathbb{P}(M_n + A_{n+1} = r)u^n$ . Upon some rewriting we arrive at

$$\mathcal{F}(u, z) = \frac{N(u, z)}{z^s - uA(z)}, \quad (2.11)$$

$$N(u, z) = z^s \mathbb{E}(z^{M_0}) + u \sum_{r=0}^{s-1} (z^s - z^r)F_r(u). \quad (2.12)$$

The numerator  $N(u, z)$  is a polynomial in  $z$  of degree  $s$ , with coefficients depending on  $u$ . From  $|z^s| = 1 > |u| = |uA(1)| \geq |uA(z)|$  for  $|z| = 1$  and  $|u| < 1$ , we have by Rouché's theorem [2] that the denominator  $z^s - uA(z)$  has exactly  $s$  zeros within the open unit disk denoted by  $z_0(u), z_1(u), \dots, z_{s-1}(u)$ . The function  $\mathcal{F}(u, z)$  is analytic in the polydisk  $|u| < 1, |z| < 1$ . Therefore, the zeros in  $|z| < 1$  of the denominator in (2.11) should also be the zeros of the numerator.

Hence,

$$N(u, z) = \gamma(u) \prod_{k=0}^{s-1} (z - z_k(u)), \quad (2.13)$$

where  $\gamma(u)$  follows from (2.12) and  $N(u, 1) = 1$  since  $W_0 = 0$ . We thus arrive at the expression (2.4).

## 2.2 Pollaczek integral (Proof of Proposition 4)

Fix  $v \in (0, 1)$ . Since  $|A(w)| \leq A(|w|)$  when  $|w| < R$ , and  $A(1) = 1$ , there are points  $a, b$  with  $0 < a < 1 < b < R$  such that  $|w^s| > |uA(w)|$  holds for all  $u, |u| \leq v$  and all  $w, a \leq |w| \leq b$ . In particular, by Rouché's theorem, all  $s$  zeros  $z_k(u)$  of  $w^s - uA(w)$  with  $|w| \leq 1$  satisfy  $|z_k(u)| < a$  while  $w^s - uA(w)$  is zero-free in the annulus  $a \leq |w| \leq b$ , provided that  $|u| \leq v$ .

Now fix  $u \in (0, v)$  and  $z \in (a, 1)$ . Observe that  $\frac{z-w}{1-w}$  is negative real if and only if  $w \in (z, 1)$ , so the function  $\ln(\frac{z-w}{1-w})$  is analytic in  $w \in \mathbb{C} \setminus [z, 1]$  when we take the principal value  $\ln$ . Setting

$$k(w) = w^s - uA(w), \quad (2.14)$$

Figure 1: The four components  $C_z$ ,  $C_1$ ,  $L_+$  and  $L_-$  of the contour  $\mathcal{C}$ .

the function  $k'(w)/k(w)$  has its poles within  $|w| = a$  at  $w = z_k(u)$ ,  $k = 0, \dots, s-1$ . We allow here that several  $z_k(u)$  coincide, in which case the residue of  $k'(w)/k(w)$  at such a  $w = z_k(u)$  equals the multiplicity of the zero of  $k(w)$ . By Cauchy's theorem we then have that

$$\sum_{k=0}^{s-1} \ln\left(\frac{z-z_k(u)}{1-z_k(u)}\right) = \frac{1}{2\pi i} \oint_{|w|=a} \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw. \quad (2.15)$$

Using that  $k(w)$  is analytic and zero-free in  $a \leq |w| \leq b$ , we get, again by Cauchy's theorem,

$$\begin{aligned} \sum_{k=0}^{s-1} \ln\left(\frac{z-z_k(u)}{1-z_k(u)}\right) &= \frac{1}{2\pi i} \oint_{|w|=b} \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw \\ &\quad - \frac{1}{2\pi i} \oint_{\mathcal{C}} \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw, \end{aligned} \quad (2.16)$$

where  $\mathcal{C}$  is a contour contained in  $a \leq |w| \leq b$  that encircles the branch cut  $[z, 1]$  once in positive sense. We shall now show that

$$\frac{1}{2\pi i} \oint_{\mathcal{C}} \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw = \ln(1-u) - \ln k(z). \quad (2.17)$$

We take for  $\mathcal{C}$  the positively oriented contour consisting of the circles  $C_z(\delta)$  and  $C_1(\delta)$  of radii  $\delta$  around  $z$  and 1, respectively, together with the line segments  $L_{\pm}(\delta) = \{w = t \pm i0 \mid z + \delta \leq t \leq 1 - \delta\}$  where  $0 < \delta < \min\{z - a, \frac{1}{2}(1 - z), b - 1\}$ . See Fig. 1 for an illustration of  $\mathcal{C}$  and its four components. For  $t \in (z, 1)$ , we get (since  $\ln$  is the principal value)

$$\ln\left(\frac{z - (t \pm i0)}{1 - (t \pm i0)}\right) = \ln\left(\frac{t - z}{1 - t}\right) \mp \pi i, \quad (2.18)$$

in which  $\ln(\frac{t-z}{1-t})$  is real. Taking into account the orientation of  $L_{\pm}$ , this gives

$$\begin{aligned} & \frac{1}{2\pi i} \left( \int_{L_+} + \int_{L_-} \right) \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw \\ &= \frac{1}{2\pi i} \int_{z+\delta}^{1-\delta} \left( -\left(\ln\left(\frac{t-z}{1-t}\right) - \pi i\right) + \left(\ln\left(\frac{t-z}{1-t}\right) + \pi i\right) \right) \frac{k'(t)}{k(t)} dt \\ &= \int_{z+\delta}^{1-\delta} \frac{k'(t)}{k(t)} dt = \ln(k(1-\delta)) - \ln(k(z+\delta)), \end{aligned} \quad (2.19)$$

where we observe, see (2.14), that  $k(t) = t^s - uA(t) > 0$ ,  $t \in [z, 1]$ . Using  $k(1) = 1 - u$  and differentiability of  $k(t)$ ,  $z \leq t \leq 1$ , we then get

$$\frac{1}{2\pi i} \left( \int_{L_+} + \int_{L_-} \right) \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw = \ln(1-u) - \ln(k(z)) + O(\delta). \quad (2.20)$$

Furthermore, since  $\ln\left(\frac{z-w}{1-w}\right) = O(\ln \delta)$ ,  $w \in C_z(\delta)$  or  $C_1(\delta)$ ,

$$\frac{1}{2\pi i} \left( \oint_{C_z(\delta)} + \oint_{C_1(\delta)} \right) \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw = O(\delta \ln \delta). \quad (2.21)$$

Adding (2.20) and (2.21), and letting  $\delta \downarrow 0$ , gives (2.17).

Returning to (2.16), we see that

$$\sum_{k=0}^{s-1} \ln\left(\frac{z-z_k(u)}{1-z_k(u)}\right) = \frac{1}{2\pi i} \oint_{|w|=b} \ln\left(\frac{z-w}{1-w}\right) \frac{k'(w)}{k(w)} dw - (\ln(1-u) - \ln k(z)). \quad (2.22)$$

We rewrite the left-hand side of (2.22) as

$$\sum_{k=0}^{s-1} \ln\left(\frac{z-z_k(u)}{1-z_k(u)}\right) = \ln\left(\prod_{k=0}^{s-1} \frac{z-z_k(u)}{1-z_k(u)}\right) \quad (2.23)$$

with principal value logarithm at either side. Here we use that for  $a < z < 1$  and  $u > 0$  the  $z_k(u)$  come in conjugate pairs or are real in which case  $z_k(u) < a < z < 1$ , causing the product at the right-hand side of (2.23) to be positive and the left-hand side of (2.23) to be real by cancellation of all imaginary parts of the principal logarithms. Then, from (2.4), (2.14), (2.22) and (2.23),

$$\begin{aligned} \ln \mathcal{F}(u, z) &= -\ln(z^s - uA(z)) + \ln\left(\prod_{k=0}^{s-1} \frac{z-z_k(u)}{1-z_k(u)}\right) \\ &= -\ln(1-u) + \frac{1}{2\pi i} \oint_{|w|=b} \ln\left(\frac{z-w}{1-w}\right) \frac{(w^s - uA(w))'}{w^s - uA(w)} dw. \end{aligned} \quad (2.24)$$

To establish (2.5) from (2.24) for the  $u$  and  $z$  to which we have restricted ourselves, we compute

$$\frac{(w^s - uA(w))'}{w^s - uA(w)} = \frac{s}{w} + \frac{d}{dw} \ln(1 - uw^{-s}A(w)) \quad (2.25)$$

with analytic principal value logarithm since  $|uw^{-s}A(w)| < 1$  when  $0 < u < v$ ,  $a \leq |w| \leq b$ . Now

$$\oint_{|w|=b} \frac{1}{w} \ln\left(\frac{z-w}{1-w}\right) dw = 0 \quad (2.26)$$

by Cauchy's theorem, where we replace  $b$  in (2.26) by  $c \geq b$  and let  $c \rightarrow \infty$  while we observe that the integrand in (2.26) is  $O(1/w^2)$ . Then

$$\ln \mathcal{F}(u, z) = -\ln(1-u) + \frac{1}{2\pi i} \oint_{|w|=b} \ln\left(\frac{z-w}{1-w}\right) \frac{d}{dw} \ln(1 - uw^{-s}A(w)) dw. \quad (2.27)$$

Finally, by partial integration with continuous differentiable functions  $\ln\left(\frac{z-w}{1-w}\right)$  and  $\ln(1-uw^{-s}A(w))$  on the closed contour  $|w| = b$ , we get

$$\ln \mathcal{F}(u, z) = -\ln(1-u) + \frac{1}{2\pi i} \oint_{|w|=b} \left( \frac{d}{dw} \ln\left(\frac{z-w}{1-w}\right) \right) \ln(1-uw^{-s}A(w)) dw, \quad (2.28)$$

which establishes (2.5) for  $0 < u < v$ ,  $a < z < 1$ . We get the validity of (2.5) on the full ranges  $|u| \leq v$ ,  $|z| < b$  by analyticity, using that  $|uw^{-s}A(w)| < 1$  when  $|u| \leq v$  and  $|w| = b$ .

### 2.3 From integrals to infinite series

We continue from (2.28), and develop for  $|u| \leq v$  and  $|z| < b = |w|$ 

$$\frac{z-1}{(w-1)(w-z)} = \sum_{k=1}^{\infty} \frac{1-z^k}{w^{k+1}} \quad (2.29)$$

and

$$\ln(1-uw^{-s}A(w)) = -\sum_{l=1}^{\infty} \frac{1}{l} u^l w^{-sl} A^l(w). \quad (2.30)$$

This gives by absolute and uniform convergence

$$\ln \mathcal{F}(u, z) = -\ln(1-u) - \sum_{k=1}^{\infty} \sum_{l=1}^{\infty} \frac{1}{l} u^l (1-z^k) \frac{1}{2\pi i} \oint_{|w|=b} \frac{A^l(w)}{w^{k+sl+1}} dw. \quad (2.31)$$

Observe that, see (2.2),

$$\frac{1}{2\pi i} \oint_{|w|=b} \frac{A^l(w)}{w^{k+sl+1}} dw = \mathbb{P}\left(\sum_{i=1}^l A_i = k+sl\right) = \mathbb{P}(S_l = k) \quad (2.32)$$

and use that  $-\ln(1-u) = \sum_{l=1}^{\infty} u^l / l$  to get

$$\begin{aligned} \ln \mathcal{F}(u, z) &= \sum_{l=1}^{\infty} \frac{u^l}{l} - \sum_{l=1}^{\infty} \frac{u^l}{l} \sum_{k=1}^{\infty} (1-z^k) \mathbb{P}(S_l = k) \\ &= \sum_{l=1}^{\infty} \frac{u^l}{l} \left[ (1 - \mathbb{P}(S_l \geq 1)) + \sum_{k=1}^{\infty} z^k \mathbb{P}(S_l = k) \right], \end{aligned} \quad (2.33)$$

which gives (1.4). The identity (1.4) extends to all  $|u| < 1$  and  $|z| \leq 1$  by analyticity and continuity, which completes the proof.

### Acknowledgments

This work is supported by the NWO Gravitation Networks grant 024.002.003, an NWO TOP-GO grant and by an ERC Starting Grant.

## References

- [1] J. Abate, G.L. Choudhury, and W. Whitt. Calculation of the  $GI/G/1$  waiting-time distribution and its cumulants from Pollaczek's formulas. *Archiv fur Elektronik und Übertragungstechnik (International Journal of Electronics and Communication)*, 47(5/6):311–321, 1993.
- [2] I.J.B.F. Adan, J.S.H. van Leeuwaarden, and E.M.M. Winands. On the application of Rouché's theorem in queueing theory. *Operations Research Letters*, 34(3):355–360, 2006.
- [3] S. Asmussen. *Applied Probability and Queues*. Springer-Verlag, New York, second edition, 2003.
- [4] C. Banderier and Ph. Flajolet. Basic analytic combinatorics of directed lattice paths. *Theoret. Comput. Sci.*, 281(1-2):37–80, 2002.
- [5] M.A.A. Boon, A.J.E.M. Janssen, and J.S.H. van Leeuwaarden. Pollaczek contour integrals for the fixed-cycle traffic-light queue. *arXiv:1701.02872 (preprint)*, 2017.
- [6] H. Bruneel and B.G. Kim. *Discrete-Time Models for Communication Systems Including ATM*. Kluwer, Amsterdam, 1993.
- [7] K.L. Chung. *A Course in Probability Theory*. Academic Press, 2001.
- [8] J.W. Cohen. *The Single Server Queue*. North-Holland Publishing Co., Amsterdam, second edition, 1982.
- [9] A. Comtet and S.N. Majumdar. Precise asymptotics for a random walker's maximum. *Journal of Statistical Mechanics: Theory and Experiment*, 2005(06):P06013, 2005.
- [10] C.D. Crommelin. Delay probability formulae when the holding times are constant. *Post Office Electrical Engineers Journal*, 25:41–50, 1932.
- [11] C.D. Crommelin. Delay probability formulae. *Post Office Electrical Engineers Journal*, 26:266–274, 1934.
- [12] W. Feller. *An Introduction to Probability Theory and its Applications. Vol. II*. Second edition. John Wiley & Sons Inc., New York, 1971.
- [13] A.J.E.M. Janssen and J.S.H. van Leeuwaarden. On Lerch's transcendent and the Gaussian random walk. *The Annals of Applied Probability*, 17(2):421–439, 2007.
- [14] A.J.E.M. Janssen and J.S.H. van Leeuwaarden. Back to the roots of the M/D/s queue and the works of Erlang, Crommelin and Pollaczek. *Statistica Neerlandica*, 62(3):299–313, 2008.
- [15] A.J.E.M. Janssen, J.S.H. van Leeuwaarden, and B.W.J. Mathijsen. Novel heavy-traffic regimes for large-scale service systems. *SIAM Journal of Applied Mathematics*, 75(2):787–812, 2015.
- [16] J.F.C. Kingman. Spitzer's identity and its use in probability theory. *J. London Math. Soc.*, 37:309–316, 1962.
- [17] A.G. Konheim. An elementary solution of the queuing system  $G/G/1$ . *SIAM J. Comput.*, 4(4):540–545, 1975.

- [18] S.P. Lalley. Random walks on regular languages and algebraic systems of generating functions. In *Algebraic methods in statistics and probability* (Notre Dame, IN, 2000), volume 287 of *Contemp. Math.*, pages 201–230. Amer. Math. Soc., Providence, RI, 2001.
- [19] F. Pollaczek. Über eine Aufgabe der Wahrscheinlichkeitstheorie. I. *Math. Z.*, 32(1):64–100, 1930.
- [20] F. Pollaczek. Über eine Aufgabe der Wahrscheinlichkeitstheorie. II. *Math. Z.*, 32(1):729–750, 1930.
- [21] N.U. Prabhu. *Stochastic Storage Processes*. Springer-Verlag, New York, second edition, 1998.
- [22] W.L. Smith. On the distribution of queueing times. *Proc. Cambridge Philos. Soc.*, 49:449–461, 1953.
- [23] F. Spitzer. A combinatorial lemma and its application to probability theory. *Trans. Amer. Math. Soc.*, 82:323–339, 1956.
- [24] F. Spitzer. *Principles of Random Walk*. Springer, New York, second edition, 1976.
- [25] W. Stadje. A new approach to the Lindley recursion. *Statist. Probab. Lett.*, 31(3):169–175, 1997.