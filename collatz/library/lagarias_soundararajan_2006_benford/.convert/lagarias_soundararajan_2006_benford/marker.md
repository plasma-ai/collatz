# Benford's Law for the 3x + 1 Function

Jeffrey C. Lagarias

K. Soundararajan

Dept. of Mathematics University of Michigan Ann Arbor, MI 48109-1109

(August 9, 2006)

#### ABSTRACT

Benford's law (to base B) for an infinite sequence  $\{x_k : k \geq 1\}$  of positive quantities  $x_k$  is the assertion that  $\{\log_B x_k : k \geq 1\}$  is uniformly distributed (mod 1). The 3x+1 function T(n) is given by  $T(n) = \frac{3n+1}{2}$  if n is odd, and  $T(n) = \frac{n}{2}$  if n is even. This paper studies the initial iterates  $x_k = T^{(k)}(x_0)$  for  $1 \leq k \leq N$  of the 3x+1 function, where N is fixed. It shows that for most initial values  $x_0$ , such sequences approximately satisfy Benford's law, in the sense that the discrepancy of the finite sequence  $\{\log_B x_k : 1 \leq k \leq N\}$  is small.

Mathematics Subject Classification (2000) Primary: 11B83, Secondary: 11J71, 37A45, 60G10

## 1. Introduction

The 3x + 1 problem concerns the behavior under iteration of the map  $T : \mathbb{Z} \to \mathbb{Z}$  given by  $T(n) = \frac{n}{2}$  or  $T(n) = \frac{3n+1}{2}$  according as n is even or odd. That is, T(2m) = m and T(2m+1) = 3m+2. The notorious 3x+1 Conjecture asserts that when started from any positive integer n, some iterate  $T^{(k)}(n) = 1$ ; it remains unsolved. Surveys of work on this problem appear in Lagarias [14] and Wirsching [26].

It is well known that the initial iterates of this map exhibit a "random" character. This holds in the sense that the initial iterates of a randomly selected integer appear to be even or odd with equal probability. Such a result can be rigorously justified if one takes the interval  $1 \le n \le X = 2^k$  and considers only the first  $k = \log_2 X$  iterations (see [14, Theorem A]). This leads to the rapid decay of most trajectories of the iteration under T, at an exponential rate, with an expected decrease by a multiplicative factor  $\sqrt{\frac{3}{4}} \approx 0.86602$  at each step. These facts support the conjecture that all orbits of the 3x+1 iteration enter a bounded set, and hence fall into a finite number of periodic orbits. Heuristic stochastic models (Lagarias and Weiss [15], Borovkov and Pfeifer [4]) predict that for an integer of size about X the "random" character above persists for about the first  $\alpha \log X$  iterates, with  $\alpha = \left(\frac{1}{2}\log\frac{3}{4}\right)^{-1} \approx 6.95212$ ; the model predicts most integers of size near X will arrive at the periodic orbit  $\{1,2\}$  near this number of iterations. The stochasic model in [15] also predicts that for large n the number of steps to enter a periodic orbit should never exceed  $42\log n$ . Experimentally, Roosendaal [23] has

found a number n of size  $7.2 \cdot 10^{21}$  which requires about  $36.7 \log n$  iterations before entering the periodic orbit  $\{1, 2\}$ .

The present paper concerns the base B expansion of the initial sequence of the first N iterates of the 3x+1 map on a random starting value n, drawn from  $1 \leq n \leq X$  where  $X \geq 2^N$ . This is in the region of the dynamics where most trajectories are decreasing at an exponential rate, before they enter a periodic orbit. It shows that, in a certain sense, the leading digits of the base B expansion of most such sequences approximately satisfy a strong form of Benford's law. Here Benford's law concerns the distribution of the initial digits in the base B expansion of an infinite sequence  $\mathcal{X} = \{x_1, x_2, x_3, ...\}$  of positive real numbers. The original version of Benford [1] in 1938 concerned the first few leading digits in the decimal expansion of real numbers in tables; the distribution had already been formulated by Newcomb [20] in 1881. An infinite sequence  $\mathcal{X}$  is said to satisfy the strong Benford's law (to base B) if for each fixed  $k \geq 1$ , the first k digits in the B-ary expansion of  $\{x_1, x_2, x_3, ...\}$  approach limiting probabilities given by the "B-ary Benford distribution", which we specify below. This is known to be equivalent to the condition that the associated infinite sequence  $y_i := \log_B x_i$  is uniformly distributed modulo one (Diaconis [6, Theorem 1]). In what follows we adopt this criterion as our definition of Benford's law.

This paper is motivated by work of Kontorovich and Miller [11], who showed that certain statistics drawn from 3x+1 iterates approximately obey Benford's law. They treated a version of the 3x+1 iteration in which the initial starting point  $w_0$  is an odd integer, and they studied the subset of the successive odd integers  $\{w_1, w_2, ...\}$  appearing in the 3x+1 iteration of  $w_0$ . Here  $w_i = T^{(k_i)}(w_0)$  where  $k = k_i$  is the *i*-th value where  $T^{(k)}(w_0)$  is odd. They showed that for a suitable natural initial distribution on the odd integers drawn from  $1 \le w_0 \le X$ , and for a suitable number k of iterates (growing slowly with X), as  $X \to \infty$  the distribution of the B-ary digits of the ratios  $w_k/w_0$  approached the B-ary Benford distribution, provided that B was not a power of 2. More precisely, they obtained the Benford distribution in a double limit, in which  $X \to \infty$  with k held fixed, and after this taking  $k \to \infty$ . They also gave results of numerical simulations indicating that the distribution of the odd 3x+1 iterates  $\{w_1, w_2, ..., w_k\}$  starting from an odd  $w_0$  themselves should approximately satisfy Benford's law, for all integer bases B not a power of 2. In the case where B is a power of 2, they showed that a double limiting distribution exists, but is not the B-ary Benford distribution.

The main result of this paper, Theorem 2.1 in §2, establishes in a quantitative form the assertion that most initial sequences of the first N iterates of the 3x + 1 function approximately satisfy the strong Benford law. It applies to a finite sequences of initial 3x + 1 iterates  $\{x_1, x_2, ..., x_N\}$ , and obtains an upper bound on the discrepancy  $D(\{y_1, y_2, ..., y_N\})$  of the sequence of numbers  $y_j = \log_B x_j$  for most such sequences. The discrepancy is a well-known statistic which is a measure of distance to the uniform distribution. It is defined in §2, and relevant properties of discrepancy are treated in §3. We obtain an explicit upper bound on the number of "exceptional" sequences for which the discrepancy is large. We treat 3x + 1 iterates including both even and odd iterates, and our main result implies convergence to a generalized Benford's law for all bases  $B \geq 2$ , including B being a power of 2. The anomalous behavior of powers of 2 in the results of Kontorovich and Miller [11] is associated to their restriction to the subset of iterates that are odd integers.

The basic approach is as follows. We use the fact that the initial iterates of a large randomly chosen integer n are well approximated by a stochastic process that takes  $T(n) = \frac{n}{2}$  or  $T(n) = \frac{3n}{2}$  with equal probability. Taking logarithms to the base B, we are reduced to studying the

stochastic process which sets either

$$y_{n+1} = y_n + \theta_1,$$

or

$$y_{n+1} = y_n + \theta_2$$

with equal probability, where

$$\theta_1 = \log_B \frac{3}{2}$$
 and  $\theta_2 = \log_B \frac{1}{2}$ .

In §4 we consider this process in its own right, for arbitrary  $(\theta_1, \theta_2)$ . We first show that the realizations

$$\omega = \{y_n : n = 1, 2, 3, ...\}$$

of such a stochastic process for general  $(\theta_1, \theta_2)$  are uniformly distributed modulo one with probability one, if and only if at least one of  $\theta_1$  or  $\theta_2$  is irrational. The main result of §4 shows that if the numbers  $\theta_1$  and  $\theta_2$  are not simultaneously well approximable by rational numbers, as specified by a two-dimensional "Diophantine property", then for any fixed N most initial segments of length N are close to the uniform distribution, quantitatively given by an upper bound on their discrepancy.

In §5 we apply the results of §4 to the 3x+1 iteration. We show using a result of Rhin [22] that  $\theta_1 = \log_B \frac{3}{2}$  and  $\theta_2 = \log_B \frac{1}{2}$  have suitable two-dimensional Diophantine properties for the results in §4 to apply. Then we establish that the 3x+1 iterates are sufficiently close to realizations of the stochastic process to obtain upper bounds on the discrepancy of sequences for most initial inputs, provided we average over  $1 \le n \le X$ , and for N iterates we require  $X \ge 2^N$ . Putting all these results together yields the main result, Theorem 2.1.

The main result is established here for the 3X+1 function, but the methods used apply equally well to number-theoretic maps of a similar nature, such as the Qx+1 function, for odd Q, with  $T_Q(n) = \frac{n}{2}$  or  $T_Q(n) = \frac{Qn+1}{2}$  according as n is even or odd. Results analogous to Theorem 2.1 should hold for the distribution of the first N iterates of such functions. For  $Q \geq 5$  it is expected that most initial values of the Qx+1 iteration never enter a periodic orbit, but diverge to  $+\infty$ . It seems possible that the infinite sequence  $\{x_n : n \geq 0\}$  of a divergent orbit might actually satisfy a strong Benford's law. However at present there seems no approach to address this question; even the existence of a divergent orbit for the Qx+1 function, for any  $Q \geq 5$ , remains an open problem.

There has been other work showing that the iterates of certain dynamical systems satisfy Benford's law, see Berger, Bunimovich and Hill [3] and Berger [2]. For various properties of Benford's law, see Hill [9], [10]. Finally we observe that the approach of Kontorovich and Miller [11] to Benford's law for 3x + 1 iterates introduced several ideas to this problem, including approximation to a stochastic process (not the one studied here), as well as a relation to Diophantine properties of certain constants. Their approach starts from a structure formula for odd iterates of the 3x + 1 function given by Sinai [25] and extended in Kontorovich and Sinai [12] to a wider class of maps. Their main result ([11, Theorem 5.3]) for the 3x + 1 function establishes the uniform distribution in a double limit of  $y_i := \log_B(\frac{w_i}{w_0})$  for any real base B such that  $\log_B 2$  satisfies a one-dimensional Diophantine property, as defined in §4 below.

**Notation.** We let  $\lfloor x \rfloor$  denote the largest integer that does not exceed x, and we let  $\{\{x\}\} := x - \lfloor x \rfloor$  denote the fractional part of x, with  $0 \leq \{\{x\}\} < 1$ . Finally  $||x|| = \min_{n \in \mathbb{Z}} |n - x|$  denotes the distance of x from its nearest integer.

## 2. Main Result

Benford's law concerns the distribution of the initial digits in the base B expansion of an infinite sequence  $\mathcal{X} = \{x_1, x_2, x_3, ...\}$  of positive real numbers. An infinite sequence is said to satisfy the strong Benford's law (to base B) if the associated infinite sequence  $\mathcal{Y} = \{y_1, y_2, y_3, ...\}$  given by the base B logarithms  $y_i := \log_B x_i$  is uniformly distributed modulo one. Suppose that the numbers  $x_n$  have B-ary expansion

$$x_n = B^{M_n} \left( \sum_{k=0}^{\infty} d_k^{(n)} B^{-k} \right)$$

with  $1 \le d_0^{(n)} \le B - 1$  and  $0 \le d_k^{(n)} \le B - 1$  for  $k \ge 1$ . Benford's law is the statement that

$$\operatorname{Prob}\left[d_0^{(n)} = d\right] = \log_B(d+1) - \log_B d$$

for  $1 \le d \le B-1$ , in which the "probability" is interpreted as a limiting frequency in the first N values of  $x_n$  as  $N \to \infty$ . More generally the *strong Benford probability* of observing a given block of K digits  $[d_0d_1...d_{K-1}]$ , with  $d_0 \ne 0$ , is given by

Prob 
$$\left[ d_0^{(n)} d_1^{(n)} \cdots d_{K-1}^{(n)} := d_0 d_1 \cdots d_{K-1} \right] = \log_B(r + B^{-K+1}) - \log_B r,$$

where

<span id="page-3-0"></span>
$$r = \sum_{j=0}^{K-1} d_j B^{-j}.$$
 (2.1)

The departure from uniform distribution modulo one of a finite set  $\mathcal{Y}$  can be measured using the discrepancy.

**Definition 2.1.** The discrepancy  $D(\mathcal{Y})$  of a finite set  $\mathcal{Y} = \{y_1, y_2, ..., y_N\}$  of real numbers is defined as follows. For  $0 \le \alpha \le \beta \le 1$  set

$$Z(\mathcal{Y}; \alpha, \beta) := \frac{1}{N} \#\{i : \alpha \le \{\{y_i\}\}\} \le \beta\}.$$
 (2.2)

in which  $\{\{y\}\} = y - \lfloor y \rfloor$  is the fractional part of y, and then let

$$D(\mathcal{Y}; \alpha, \beta) := Z(\mathcal{Y}; \alpha, \beta) - (\beta - \alpha). \tag{2.3}$$

The (normalized) discrepancy  $D(\mathcal{Y})$  is then

$$D(\mathcal{Y}) := \sup_{0 \le \alpha \le \beta \le 1} |D(\mathcal{Y}; \alpha, \beta)|. \tag{2.4}$$

It is also given by

$$D(\mathcal{Y}) = \sup_{0 \le \alpha \le 1} D(\mathcal{Y}; 0, \alpha) - \inf_{0 \le \alpha \le 1} D(\mathcal{Y}; 0, \alpha). \tag{2.5}$$

One has  $0 \le D(\mathcal{Y}) \le 1$ ; smaller values of  $D(\mathcal{Y})$  correspond to more uniformly spaced sets  $\mathcal{Y}$  modulo one. No finite distribution can be perfectly uniform, so there is a nonzero lower bound on the discrepancy of all sequences of length N. This minimal value of the discrepancy

is attained by equally spaced elements  $y_i = \frac{i}{N}$  for  $0 \le i \le N-1$ , with  $D(\mathcal{Y}) = \frac{1}{N}$ . This notion of discrepancy is translation-invariant; that is, for any real  $y_0$ , one has

$$D(\mathcal{Y} + y_0) = D(\mathcal{Y}). \tag{2.6}$$

Some authors treat instead a (normalized) non-translation invariant discrepancy

$$D^*(\mathcal{Y}) := \sup_{0 < \alpha < 1} \left| Z(\mathcal{Y}; 0, \alpha) - \alpha \right|.$$

This is related to  $D(\mathcal{Y})$  by the inequlities  $D^*(\mathcal{Y}) \leq D(\mathcal{Y}) \leq 2D^*(\mathcal{Y})$ .

Our definition of discrepancy follows Kuipers and Niederreiter [13] and Drmota and Tichy [7]). A few authors (Montgomery [19]) study an unnormalized discrepancy that does not divide by N; this version of the discrepancy takes values between 0 and N.

<span id="page-4-0"></span>The main result of this paper is an upper bound on discrepancy of the base B logarithms of most initial 3x + 1 sequences.

**Theorem 2.1.** Let  $B \ge 2$  be a fixed integer base. For each  $N \ge 1$  and each  $X \ge 2^N$ , most initial seeds  $x_0$  in  $1 \le x_0 \le X$  have first N initial 3x + 1 iterates  $\{x_k : 1 \le k \le N\}$  that satisfy the discrepancy bound

$$D(\{\log_B x_k : 1 \le k \le N\}) \le 2N^{-\frac{1}{36}}.$$
(2.7)

The set  $\mathcal{E}(X,B)$  of exceptional initial seeds  $x_0$  in  $1 \leq x_0 \leq X$  that do not satisfy this bound has cardinality

$$|\mathcal{E}(X,B)| \le c(B)N^{-\frac{1}{36}}X,\tag{2.8}$$

where c(B) is a positive constant depending only on B.

This result implies approximation to base B Benford's law, as follows. Let  $\mathcal{X} = \{x_1, ..., x_N\}$  be a set of positive real numbers, and set  $y_i = \log_B x_i$  and  $\mathcal{Y} = \{y_1, ..., y_N\}$ . Let  $1 \le r < B$  be a B-ary rational as in (2.1) with  $1 \le r < B$ . Requiring that the first K digits of  $x_n$  match the digits of r is clearly equivalent to having  $\{\{y_n\}\}$  lie in the interval  $[\log_B r, \log_B (r + B^{-K+1}))$ . From the definition of discrepancy, we have that

$$\left| \frac{1}{N} \# \left\{ 1 \le i \le N : \log_B r \le \left\{ \left\{ \log_B x_i \right\} \right\} < \log_B (r + B^{-K+1}) \right\} - \log_B \left( \frac{r + B^{-K+1}}{r} \right) \right|$$

is bounded above by  $D(\{y_1, y_2, ..., y_N\})$ , independent of K. Theorem 2.1 upper bounds this discrepancy for the initial iterates of most 3x + 1 sequences.

### 3. Discrepancy and Exponential Sums

We will use standard criteria for uniform distribution of an infinite sequence  $\mathcal{Y} = \{y_1, y_2, ...\}$  in terms of exponential sums and of the discrepancy of its initial segments ([19, Chap. 1]).

<span id="page-4-1"></span>For an infinite sequence  $\mathcal{Y} = \{y_1, y_2, ...\}$  we let  $\mathcal{Y}_N$  denote the first N elements of  $\mathcal{Y}$ . For integers k, we associate to  $\mathcal{Y}_N$  the 'Fourier coefficients'

$$\hat{U}_N(k,\mathcal{Y}) = \hat{U}(k,\mathcal{Y}_N) := \sum_{j=1}^N e^{2\pi i k y_j}.$$
 (3.1)

**Proposition 3.1.** For an infinite sequence  $\mathcal{Y} = \{y_1, y_2, ...\}$  of real numbers, the following conditions on  $\mathcal{Y}$  are equivalent.

- (1) The sequence  $\mathcal{Y}$  is uniformly distributed modulo one.
- (2) (Weyl's criterion) For each nonzero integer k we have

$$\lim_{N \to \infty} \frac{1}{N} |\hat{U}_N(k, \mathcal{Y})| = 0. \tag{3.2}$$

(3) For any properly Riemann integrable function F on [0,1],

$$\lim_{N \to \infty} \frac{1}{N} \sum_{j=1}^{N} F(y_j) = \int_0^1 F(t)dt.$$
 (3.3)

(4) The discrepancy  $D(\mathcal{Y}_N)$  satisfies

$$\lim_{N \to \infty} D(\{y_1, y_2, ..., y_N\}) = 0. \tag{3.4}$$

**Proof.** Here (1)-(3) are Weyl's criterion in [19, page 1], and the equivalence of (1) and (4) appears in [19, page 2].

<span id="page-5-0"></span>We will need a quantitative relation between exponential sums  $\hat{U}_N(k,\mathcal{Y})$  and discrepancy, given by the Erdős-Turan inequality.

**Proposition 3.2.** (Erdős-Turan Inequality) For any positive integer  $K \geq 1$ ,

$$D(\{y_1, y_2, ..., y_N\}) \le \frac{1}{K+1} + 3\sum_{k=1}^{K} \frac{1}{k} \left| \frac{1}{N} \sum_{n=1}^{N} e^{2\pi i k y_n} \right|$$
(3.5)

**Proof.** This is a weak form of the Erdős-Turan inequality. A short proof of it is given in Montgomery [19, page 8] (after normalizing the discrepancy). For a stronger form see Kuipers and Neiderreiter [13, Ch. 2, Theorem 2.5].

<span id="page-5-1"></span>We will also need the following simple bound on the change in discrepancy under perturbation.

**Proposition 3.3.** If  $|y_i - \tilde{y}_i| \le \epsilon$  for  $1 \le i \le N$  then

$$|D(\{y_1, y_2, ..., y_N\}) - D(\{\tilde{y}_1, \tilde{y}_2, ..., \tilde{y}_N\})| \le 2\epsilon.$$
 (3.6)

**Proof.** Let  $\mathcal{Y}$  and  $\mathcal{Y}'$  denote the sets in the Proposition. Suppose first the discrepancy  $D(\mathcal{Y})$  is attained on an interval  $J = [\alpha, \beta]$  with  $Z(\mathcal{Y}; J) - |J| > 0$ . If  $\alpha > \epsilon$  and  $\beta < 1 - \epsilon$ , then with  $J' = [\alpha - \epsilon, \beta + \epsilon]$  we see that  $Z(\mathcal{Y}'; J') \geq Z(\mathcal{Y}; J)$  and it follows that

$$D(\mathcal{Y}') \ge Z(\mathcal{Y}'; J') - |J'| \ge Z(\mathcal{Y}; J) - |J| - 2\epsilon = D(\mathcal{Y}) - 2\epsilon.$$

If  $\alpha < \epsilon$  or  $\beta > 1 - \epsilon$  we would still like to consider  $J' \subset [0,1]$  which is the image  $\pmod{1}$  of the interval  $[\alpha - \epsilon, \beta + \epsilon]$ . The only issue is that J' now consists of two intervals, one near 0 and the other near 1. However, the complement  $J'^c$  is a genuine interval and we have  $|J'^c| - Z(\mathcal{Y}'; J'^c) = Z(\mathcal{Y}'; J') - |J'| \geq D(\mathcal{Y}) - 2\epsilon$ . Thus we have again that  $D(\mathcal{Y}') \geq D(\mathcal{Y}) - 2\epsilon$ .

In the remaining case that the discrepancy  $D(\mathcal{Y})$  is attained on an interval  $J = [\alpha, \beta]$  with  $|J| - Z(\mathcal{Y}; J) > 0$ , we consider  $J' = [\alpha + \epsilon, \beta - \epsilon]$  if  $\beta - \alpha > 2\epsilon$ , and J' to be the empty interval otherwise. We deduce in this case also that  $D(\mathcal{Y}') \geq D(\mathcal{Y}) - 2\epsilon$ .

Since  $\mathcal{Y}$  and  $\mathcal{Y}'$  are interchangeable in the argument, we obtain  $D(\mathcal{Y}) \geq D(\mathcal{Y}') - 2\epsilon$ , completing the proof.

In the sequel we will obtain bounds on exponential sums and from this derive bounds on the discrepancy using the Erdős-Turan inequality. We will approximate the values  $y_i = \log_B x_i$  of the 3x+1 iterates of a randomly drawn initial value  $x_0$  by the values of a stochastic process, of a type which we analyze in the next section.

### 4. Stochastic Process

We study the following family of stochastic processes. We suppose that we are given two real numbers  $(\theta_1, \theta_2)$ , and an initial value  $y_0$ . The discrete stochastic process  $\mathcal{P}(\theta_1, \theta_2, y_0)$  has realizations of the form

$$\omega = (y_1, y_2, y_3, \dots) \tag{4.1}$$

in which the  $y_i$  are generated from the initial value  $y_0$  by choosing

$$y_{n+1} = y_n + \theta_1$$
 with probability  $\frac{1}{2}$ , and  $y_{n+1} = y_n + \theta_2$  with probability  $\frac{1}{2}$ , (4.2)

<span id="page-6-0"></span>where each step is an independent Bernoulli trial. We think of the  $y_i$  as given modulo one, in which case this process is a Bernoulli mixture of two rotations of the circle.

**Theorem 4.1.** If at least one of  $\theta_1$  or  $\theta_2$  is irrational, then for any fixed initial value  $y_0$  the process  $\mathcal{P}(\theta_1, \theta_2, y_0)$  has a probability one subset of realizations  $\omega = (y_1, y_2, ...)$  that are uniformly distributed modulo one. Equivalently, with probability one,

<span id="page-6-3"></span>
$$\lim_{N \to \infty} D(\{y_1, ..., y_N\}) = 0. \tag{4.3}$$

Note that if  $\theta_1$  and  $\theta_2$  are both rational numbers, then the values  $y_i$  can only take a finite number of distinct values modulo one and no realization  $\omega$  is uniformly distributed modulo one. We also remark that Theorem 4.1 may be easily generalized to cover Bernoulli mixtures of K rotations of the circle.

Theorem 4.1 will be derived using exponential sums. We first study finite initial segments of length N of such a stochastic process  $\mathcal{P}(\theta_1, \theta_2, y_0)$ . We let

$$\omega_N := (y_1, y_2, ..., y_N).$$

denote such an initial segment, and write  $\mathbb{E}_{\omega_N}[f(\omega_N)]$  for the expected value of a random variable over the process restricted to these initial segments. We begin by calculating the second moment of the individual Fourier coefficients  $\hat{U}_N(k,\omega)$  of  $\omega_N$ .

<span id="page-6-4"></span><span id="page-6-1"></span>**Lemma 4.1.** For each  $N \geq 1$  and each  $k \in \mathbb{Z}$ 

$$\mathbb{E}_{\omega_N}\left[|\hat{U}_N(k,\omega)|^2\right] = N + 2\operatorname{Re}\left(\sum_{r=1}^N (N-r)\left(\frac{e^{2\pi ik\theta_1} + e^{2\pi ik\theta_2}}{2}\right)^r\right). \tag{4.4}$$

<span id="page-6-2"></span>If at least one of  $\theta_1$  or  $\theta_2$  is irrational, then for each non-zero integer k and each  $N \geq 1$ 

$$\mathbb{E}_{\omega_N} \left[ |\hat{U}_N(k,\omega)|^2 \right] \le \left( 1 + \frac{8}{|2 - e^{2\pi i k \theta_1} - e^{2\pi i k \theta_2}|} \right) N \le \left( 1 + \frac{1}{\|k\theta_1\|^2 + \|k\theta_2\|^2} \right) N, \tag{4.5}$$

where  $\|\xi\| = \min_{n \in \mathbb{Z}} |\xi - n|$  denotes the distance between  $\xi$  and its nearest integer.

**Proof.** Observe that

$$|\hat{U}_N(k,\omega)|^2 = \Big|\sum_{j=1}^N e^{2\pi i k y_j}\Big|^2 = N + 2 \operatorname{Re}\Big(\sum_{1 \le j < \ell \le N} e^{2\pi i k (y_\ell - y_j)}\Big).$$

If we write  $r = \ell - j$  then  $y_{\ell} - y_{j}$  is a sum of r random variables each taking the values  $\theta_{1}$  or  $\theta_{2}$  with equal probability. Thus

$$\mathbb{E}_{\omega_N} \left[ e^{2\pi i k (y_\ell - y_j)} \right] = \left( \frac{e^{2\pi i k \theta_1} + e^{2\pi i k \theta_2}}{2} \right)^{\ell - j}.$$

Since for  $1 \le r \le N$  there are N-r pairs  $1 \le j < \ell \le N$  with  $\ell-j=r$ , we conclude that

$$\mathbb{E}_{\omega_N}\Big[|\hat{U}_N(k,\omega)|^2\Big] = N + 2 \operatorname{Re}\Big(\sum_{r=1}^N (N-r)\Big(\frac{e^{2\pi i k \theta_1} + e^{2\pi i k \theta_2}}{2}\Big)^r\Big).$$

This proves (4.4).

For any  $z \neq 1$  we note that

$$\sum_{r=1}^{N} (N-r)z^{r} = \frac{(N-1)z - Nz^{2} + z^{N+1}}{(1-z)^{2}},$$

<span id="page-7-0"></span>and so, if  $|z| \leq 1$  and  $z \neq 1$  we get that

$$\left| \sum_{r=1}^{N} (N-r)z^r \right| \le \frac{N|z-z^2| + |z-z^{N+1}|}{|1-z|^2} \le \frac{2N}{|1-z|}. \tag{4.6}$$

If at least one of  $\theta_1$  or  $\theta_2$  is irrational, then for non-zero k we have that  $e^{2\pi ik\theta_1} + e^{2\pi ik\theta_2} \neq 2$ , and of course  $|e^{2\pi i\theta_1} + e^{2\pi i\theta_2}| \leq 2$ . Combining (4.4), and (4.6) with  $z = (e^{2\pi ik\theta_1} + e^{2\pi ik\theta_2})/2$ , we obtain that

$$\mathbb{E}_{\omega_N}\Big[|\hat{U}_N(k,\omega)|^2\Big] \le \Big(1 + \frac{8}{|2 - e^{2\pi i k\theta_1} - e^{2\pi i k\theta_2}|}\Big)N.$$

For  $|\xi| \le 1/2$  note that  $\sin^2(\pi \xi) \ge 4\xi^2$  and so

$$|2 - e^{2\pi i k \theta_1} - e^{2\pi i k \theta_2}| \ge 2 - \cos(2\pi k \theta_1) - \cos(2\pi k \theta_2)$$

$$= 2\left(\sin^2(\pi k \theta_1) + \sin^2(\pi k \theta_2)\right) \ge 8\left(\|k\theta_1\|^2 + \|k\theta_2\|^2\right),$$

which completes the proof of (4.5).

**Proof of Theorem 4.1** We suppose that at least one of  $\theta_1$  or  $\theta_2$  is irrational. We claim that for each nonzero k there holds

<span id="page-7-1"></span>
$$\operatorname{Prob}_{\omega}\left[\lim_{N\to\infty}\frac{1}{N}|\hat{U}_{N}(k,\omega)|=0\right]=1. \tag{4.7}$$

Thus, for each fixed non-zero integer k, there is a probability one set of  $\omega$  such that  $\lim_{N\to\infty}\frac{1}{N}|\hat{U}_N(k,\omega)|=0$ . Since the set of non-zero integers k is countable, it follows that the set of all  $\omega$  for which  $\lim_{N\to\infty}\frac{1}{N}|\hat{U}_N(k,\omega)|=0$  holds simultaneously for all non-zero integers k still has probability one. (Its complement is a countable union of sets of measure zero.)

Now by Weyl's criterion (Proposition 3.1(2)) all such  $\omega$  are uniformly distributed modulo one. Proposition 3.1(4) then yields (4.3) with probability one.

<span id="page-8-1"></span>To prove (4.7) it suffices to show that for each  $1 \ge \delta > 0$ 

$$P_{\delta} := \operatorname{Prob}_{\omega} \left[ \limsup_{N \to \infty} \frac{1}{N} |\hat{U}_{N}(k, \omega)| \ge \delta \right] = 0. \tag{4.8}$$

For  $j \ge 1$  set  $N_j := \left\lfloor \frac{1}{(1-\frac{\delta}{2})^j} \right\rfloor$ . If  $N_j \le N < N_{j+1}$  is such that  $|\hat{U}_N(k,\omega)| \ge \delta N$ , then we see that

$$|\hat{U}_{N_j}(k,\omega)| \ge |\hat{U}_N(k,\omega)| - \Big|\sum_{\ell=N_j+1}^N e^{2\pi i k y_\ell}\Big| \ge \delta N - (N-N_j) \ge N_j - \Big(\frac{1-\delta}{1-\frac{\delta}{2}}\Big)N_j \ge \frac{\delta}{2}N_j.$$

<span id="page-8-0"></span>Therefore, for any  $B \geq 1$ ,

$$P_{\delta} \leq \operatorname{Prob}_{\omega} \left[ \limsup_{j \to \infty} \frac{1}{N_{j}} |\hat{U}_{N_{j}}(k, \omega)| \geq \frac{\delta}{2} \right] \leq \sum_{j=R}^{\infty} \operatorname{Prob}_{\omega} \left[ |\hat{U}_{N_{j}}(k, \omega)| \geq \frac{\delta N_{j}}{2} \right]. \tag{4.9}$$

Now

$$\operatorname{Prob}_{\omega}\left[|\hat{U}_{N_{j}}(k,\omega)| \geq \frac{\delta N_{j}}{2}\right] \leq \left(\frac{\delta N_{j}}{2}\right)^{-2} E_{\omega}\left[|\hat{U}_{N_{j}}(k,\omega)|^{2}\right],$$

and by Lemma 4.1 this is

$$\leq \frac{4}{\delta^2} \Big( 1 + \frac{1}{\|k\theta_1\|^2 + \|k\theta_2\|^2} \Big) \frac{1}{N_j}.$$

We use this in (4.9), and obtain that for any  $B \geq 1$ ,

$$P_{\delta} \le \frac{4}{\delta^2} \left( 1 + \frac{1}{\|k\theta_1\|^2 + \|k\theta_2\|^2} \right) \sum_{j=B}^{\infty} \frac{1}{N_j}.$$

Since the  $N_j$  grow exponentially, letting  $B \to \infty$  we may conclude that  $P_{\delta} = 0$ . This establishes (4.8), and (4.7) and the Theorem follows.

For general non-rational pairs  $(\theta_1, \theta_2)$  the convergence rate to zero in (4.3), or equivalently (4.7), can be arbitrarily slow. To obtain explicit bounds on the convergence rate in (4.3) one must impose restrictions on the Diophantine approximation properties of the numbers  $\theta_1$  and  $\theta_2$ . The following definition has been much used in connection with "small divisors" problems in dynamical systems, cf. Herman [8], Yoccoz [27], [28], and in number theoretical dynamics cf. Marklof [16].

**Definition 4.1.** A real number  $\theta$  is said to be Diophantine with exponent  $\alpha$  if there is a positive constant  $C(\theta)$  such that for all integers  $k \geq 1$ 

$$||k\theta|| \ge C(\theta)|k|^{-\alpha}. \tag{4.10}$$

Any real number that is Diophantine with some positive exponent  $\alpha$  is irrational; necessarily  $\alpha \geq 1$ . For any  $\alpha > 1$ , the set of real numbers that are Diophantine with exponent  $\alpha$  has full Lebesgue measure. In fact the exceptional set of real numbers that are not Diophantine with a given exponent  $\alpha > 1$  has Hausdorff dimension  $f(\alpha)$  with  $f(\alpha) < 1$ . Liouville numbers are those

real numbers that are not Diophantine for any finite exponent, and they form an uncountable set of Hausdorff dimension zero. The set of real numbers that are Diophantine with exponent  $\alpha = 1$  comprise the *badly approximable numbers*, and these form a set of Hausdorff dimension one but Lebesgue measure zero.

In this paper we use the following generalization of this notion to simultaneous approximation, which is the complement of the notion of d-dimensional very well approximable vectors appearing in Schmidt [24].

**Definition 4.2.** The vector  $(\theta_1, \theta_2, ..., \theta_d)$  of real numbers is said to be d-dimensional Diophantine with exponent  $\alpha$  if there is a positive constant  $C(\theta_1, \theta_2, ..., \theta_d)$  such that for all integers  $k \geq 1$ 

$$\max(\|k\theta_1\|, \|k\theta_2\|, ..., \|k\theta_d\|) \ge C(\theta_1, \theta_2, ..., \theta_d)k^{-\alpha}.$$
(4.11)

This notion has been used in the dynamical system context by Marklof [17], [18]. Here we use the case d=2. The multidimensional notion is less restrictive than the case d=1 in the sense that if any  $\theta_i$  is one-dimensional Diophantine with exponent  $\alpha$ , then the vector  $(\theta_1,...,\theta_d)$  will be d-dimensional Diophantine with the same or smaller exponent.

<span id="page-9-1"></span>The next result gives bounds on the expected size of the discrepancy of a finite initial segment of this stochastic process, under suitable Diophantine conditions on  $(\theta_1, \theta_2)$ .

**Theorem 4.2.** Suppose that the pair  $(\theta_1, \theta_2)$  is two-dimensional Diophantine with exponent  $\alpha$ . Then there is a constant  $C_2(\theta_1, \theta_2)$  such that for all  $N \geq 1$ ,

$$\mathbb{E}_{\omega_N}[D(\{y_1, y_2, ..., y_N\})] \le C_2(\theta_1, \theta_2) N^{-\frac{1}{2(1+\alpha)}}.$$
(4.12)

<span id="page-9-0"></span>**Proof.** The Erdős-Turan inequality (Proposition 3.2) gives that for any K,

$$\mathbb{E}_{\omega_N}[D(\{y_1, ..., y_N\})] \le \frac{1}{K+1} + 3\sum_{k=1}^K \frac{1}{kN} \mathbb{E}_{\omega_N}[|\hat{U}_N(k, \omega)|]. \tag{4.13}$$

By the Cauchy-Schwarz inequality, (4.5), and the definition of the two-dimensional Diophantine property we have that

$$\mathbb{E}_{\omega_N}[|\hat{U}_N(k,\omega)|] \le \left(\mathbb{E}_{\omega_N}\Big[|\hat{U}_N(k,\omega)|^2\Big]\right)^{\frac{1}{2}} \le (1 + C(\theta_1, \theta_2)^{-2}k^{2\alpha})^{\frac{1}{2}}\sqrt{N}. \tag{4.14}$$

Using this in (4.13) we obtain that for an appropriate constant  $C_1(\theta_1, \theta_2)$ ,

$$E_{\omega_N}[D(\{y_1,...,y_N\})] \le \frac{1}{K+1} + C_1(\theta_1,\theta_2) \frac{K^{\alpha}}{\sqrt{N}}.$$

Choosing  $K = N^{\frac{1}{2(1+\alpha)}}$  we obtain the Theorem.

**Remark.** The stochastic process studied in this section can be reformulated in terms of the iterates of a skew-product dynamical system, as defined in Cornfeld, Fomin and Sinai [5, Chap. 10] and Petersen [21]. Let  $\Sigma = \{0,1\}^{\mathbb{N}}$  denote the set of all zero-one sequences  $\mathbf{s} = (s_0, s_1, s_2, ...)$ , with the product topology, which is a compact space with natural invariant

measure, and let  $S: \Sigma \to \Sigma$  be the shift operator  $S(s_0, s_1, s_2, ...) = (s_1, s_2, s_3, ...)$ . The skew-product dynamical system  $T: \Sigma \times \mathbb{T} \to \Sigma \times \mathbb{T}$  over the base  $\Sigma$ , with fibers  $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ , is defined by

$$T(\mathbf{s}, x) := (S(\mathbf{s}), x + f(s_0) \pmod{1}),$$

with  $f(0) = \theta_1, f(1) = \theta_2$ , respectively. Here the initial condition is  $(\mathbf{s}^{(0)}, x_0)$ , with  $\mathbf{s}^{(0)} \in \Sigma$  being a random starting point. The invariant measure on  $\Sigma \times \mathbb{T}$  is the product measure, using Lebesgue measure on  $\mathbb{T}$ , and T is ergodic with respect to this measure if at least one of  $\theta_1$  and  $\theta_2$  is irrational. The initial result of this section (Theorem 4.1) shows weak convergence of almost all orbits to Lebesgue measure on  $\mathbb{T}$  for the dynamical system. This result is true in great generality for ergodic skew products. However the detailed result on rate of convergence to Lebesgue measure (Theorem 4.2) relies on specific properties of this dynamical system.

## 5. Application to the 3x + 1 map

We can describe the 3x+1 iteration applied to an integer m in terms of the parity of its iterates. We set  $T^{(0)}(m) = m$  and define the parity sequence  $\{b_k(m) : k \geq 0\}$  with each  $b_k(m) \in \{0, 1\}$  by

$$b_k(m) \equiv T^{(k)}(m) \pmod{2}. \tag{5.1}$$

<span id="page-10-0"></span>**Proposition 5.1.** (1) The k-th iterate  $T^{(k)}(m)$  for  $k \geq 1$  has the form

$$T^{(k)}(m) = \frac{3^{b_0(m) + \dots + b_{k-1}(m)}}{2^k} m + R_k(m)$$
(5.2)

<span id="page-10-1"></span>in which the remainder term

$$R_k(m) := \sum_{j=0}^{k-1} b_j(m) \frac{3^{b_{j+1}(m) + \dots + b_{k-1}(m)}}{2^{k-j}}$$
(5.3)

depends only on  $m \pmod{2^k}$ .

(2) Each  $b_k(m)$  depends only on  $m \pmod{2^{k+1}}$ . For each vector  $(b_0, b_1, ..., b_{N-1}) \in \{0,1\}^N$  there is a unique residue class  $m \pmod{2^N}$  such that

$$b_k(m) = b_k \text{ for } 0 < k < N - 1.$$
 (5.4)

**Proof.** (1) This is easily proved by induction on k, see Lagarias [14, (2.6)].

(2) This is also proved by induction on k, see Lagarias [14, Theorem B].

We define  $x_k(m) = T^{(k)}(m)$  and view

$$\tilde{x}_k(m) := \frac{3^{b_0(m) + \dots + b_{k-1}(m)}}{2^k} m \tag{5.5}$$

as an approximation to  $x_k(m)$ . Viewing the base  $B \ge 2$  as fixed, we set  $y_k(m) := \log_B x_k(m)$  and the main result will concern the discrepancy of most sets  $\mathcal{Y}_N(m) := \{y_1(m), ..., y_N(m)\}$ . We approximate the  $y_k(m)$  by

$$\tilde{y}_k(m) := \log_B \tilde{x}_k(m) = \log_B m + \left(\sum_{j=0}^{k-1} b_j(m)\right) \log_B 3 - k \log_B 2.$$
 (5.6)

and we will study the sets  $\tilde{\mathcal{Y}}_N(m) := \{\tilde{y}_1(m), ..., \tilde{y}_N(m)\}\)$  for variable m as realizations of a stochastic process of the kind treated in §4.

<span id="page-11-2"></span>The following lemma shows that the error of approximation of  $\mathcal{Y}_N(m)$  by  $\tilde{\mathcal{Y}}_N(m)$  is exponentially small in N for most m.

**Lemma 5.1.** Let the integer  $B \geq 2$  be fixed. There exists an exceptional subset  $E_B(N)$  of integers  $1 \leq m \leq 2^N$  such that

$$|E_B(N)| \le 2^{1 + \frac{99}{100}N},$$

<span id="page-11-0"></span>and such that if  $1 \le m \le 2^N$  is not in  $E_B(N)$  then

$$|y_k(n) - \tilde{y}_k(n)| \le 2^{1 - \frac{1}{100}N} \quad \text{for } 1 \le k \le N,$$
 (5.7)

for every  $n \equiv m \pmod{2^N}$ .

**Proof.** We will prove more, and show that the set  $E_B(N)$  may be taken to be the set of integers  $1 \leq m \leq 2^N$  such that either  $m \leq 2^{\frac{99}{100}N}$ , or  $b_0(m) + \ldots + b_{N-1}(m) \leq \frac{2}{5}N$ . Since all  $2^N$  possible choices for the parities  $b_0(m), \ldots, b_{N-1}(m)$  occur exactly once, we see that the number of m satisfying the second criterion above is  $\leq \sum_{j \leq \frac{2}{5}N} {N \choose j} \leq 2^{H(\frac{2}{5})N} \leq 2^{\frac{99}{100}N}$ , where  $H(x) = -x \log_2 x - (1-x) \log_2 (1-x)$  is the binary entropy function. Thus  $|E_B(N)| \leq 2^{1+\frac{99}{100}N}$ , as desired. It remains now to show (5.7) holds for  $m \notin E_B(N)$ .

Suppose now that  $m \notin E_B(N)$  and that  $n \equiv m \pmod{2^N}$ . Proposition 5.1 gives that  $b_{k-1}(n) = b_{k-1}(m)$  and  $R_k(n) = R_k(m)$  for  $1 \le k \le N$ . Observe that

$$\frac{x_k(n)}{\tilde{x}_k(n)} = 1 + \frac{R_k(n)}{\tilde{x}_k(n)} = 1 + \frac{R_k(m)}{\tilde{x}_k(n)} \le 1 + \frac{R_k(m)}{\tilde{x}_k(m)} = \frac{x_k(m)}{\tilde{x}_k(m)},$$

from which it follows that  $y_k(n) - \tilde{y}_k(n) \le y_k(m) - \tilde{y}_k(m)$ . Thus it suffices to verify (5.7) for n = m.

From (5.3) we see that

$$R_k(m) \le \sum_{j=0}^{k-1} \frac{3^{k-j-1}}{2^{k-j}} \le \left(\frac{3}{2}\right)^k.$$

<span id="page-11-1"></span>Applying this bound together with  $\log(1+\xi) \leq \xi$ , we obtain that

$$y_k(m) - \tilde{y}_k(m) = \log_B \left( 1 + \frac{R_k(m)}{\tilde{x}_k(m)} \right) \le \frac{1}{\log B} \frac{R_k(m)}{\tilde{x}_k(m)} \le \frac{1}{\log B} \frac{1}{m} 3^{k - b_0(m) - \dots - b_{k-1}(m)}.$$
 (5.8)

Since  $m \notin E_B(N)$  we have that  $m > 2^{\frac{99}{100}N}$ , and in addition that

$$k - \sum_{j=0}^{k-1} b_j(m) = \sum_{j=0}^{k-1} (1 - b_j(m)) \le \sum_{j=0}^{N-1} (1 - b_j(m)) \le N - \frac{2}{5}N = \frac{3}{5}N.$$

Thus from (5.8) we deduce for  $m \notin E_B(N)$  that

$$y_k(m) - \tilde{y}_k(m) \le \frac{1}{\log B} 2^{-\frac{99}{100}N} 3^{\frac{3}{5}N} \le 2^{1-\frac{1}{100}N},$$

(since  $3^{\frac{3}{5}} < 2^{\frac{98}{100}}$ ) which proves the Lemma.

We wish to bound the discrepancy of most sets  $\tilde{\mathcal{Y}}_N(m)$ , viewed over a range  $1 \leq m \leq X$ , with  $X > 2^N$ . We will study the translated sets

$$\tilde{\mathcal{Y}}_N^*(m) := \tilde{\mathcal{Y}}_N(m) - \log_B m, \tag{5.9}$$

so that the initial element  $\tilde{y}_0^*(m)$  is zero. Since the discrepancy function is translation invariant we have that

$$D(\tilde{\mathcal{Y}}_N^*(m)) = D(\tilde{\mathcal{Y}}_N(m)) \tag{5.10}$$

<span id="page-12-2"></span>Note also that  $\tilde{\mathcal{Y}}_N^*(m) = \tilde{\mathcal{Y}}_N^*(m+2^N)$  and so it will suffice to consider the range  $1 \leq m \leq 2^N$ .

**Lemma 5.2.** Let  $B \geq 2$  and  $N \geq 1$  be fixed. Then the ensemble  $\{\tilde{\mathcal{Y}}_N^*(m) : 1 \leq m \leq 2^N\}$  of  $2^N$  sequences of length N is identical in distribution with the distribution  $\omega_N$  of the first N elements of the stochastic process  $\mathcal{P}(\theta_1, \theta_2, y_0 = 0)$ , with parameters  $\theta_1 = \log_B \frac{3}{2}$  and  $\theta_2 = \log_B \frac{1}{2}$ .

**Proof.** From the definitions we see easily that  $\tilde{y}_k^*(m) = \tilde{y}_{k-1}^*(m) + \theta_1$  if  $b_{k-1}(m) = 1$ , and that  $\tilde{y}_k^*(m) = \tilde{y}_{k-1}^*(m) + \theta_2$  if  $b_{k-1}(m) = 0$ . Proposition 5.1(2) shows that for  $1 \leq m \leq 2^N$  all possible patterns  $(b_0, b_1, ..., b_{N-1})$  occur exactly once. This corresponds exactly to independent draws in the stochastic process  $\mathcal{P}(\theta_1, \theta_2, y_0 = 0)$ ; the  $2^N$  possible sequences  $\omega_N$  of length N of  $\mathcal{P}(\theta_1, \theta_2, y_0 = 0)$  have equal probabilities and match the sequences above.

<span id="page-12-1"></span>**Lemma 5.3.** For each real B > 1 the pair  $(\theta_1, \theta_2) = (\log_B \frac{3}{2}, \log_B \frac{1}{2})$  is two-dimensional Diophantine with exponent 7.616.

**Proof.** We invoke a result of Rhin [22] (see inequality (8) there) obtained using Padé approximation methods: There exists a positive constant C such that for integers  $u_0$ ,  $u_1$  and  $u_2$  with  $\max(|u_1|, |u_2|) \ge 1$  we have

$$|u_0 + u_1 \log 2 + u_2 \log 3| \ge C \left( \max(|u_1|, |u_2|) \right)^{-7.616}$$
 (5.11)

<span id="page-12-0"></span>Let k be a large positive integer and suppose that  $\ell_1$  is the nearest integer to  $k\theta_1$  and that  $-\ell_2$  is the nearest integer to  $k\theta_2$ . Thus  $|k\theta_1-\ell_1|=|k\theta_1|$  and  $|k\log_B 2-\ell_2|=|k\theta_2+\ell_2|=|k\theta_2|$ . Note that both  $\ell_1$  and  $\ell_2$  are positive and roughly of size k. On the one hand we see that

$$\left| \frac{\log(3/2)}{\log 2} - \frac{\ell_1}{\ell_2} \right| = \left| \frac{\ell_2 k \log_B(3/2) - \ell_1 k \log_B 2}{k \ell_2 \log_B 2} \right| \le \frac{\ell_2 \|k\theta_1\| + \ell_1 \|k\theta_2\|}{k \ell_2 \log_B 2}.$$

On the other hand we see that by (5.11)

$$\left| \frac{\log(3/2)}{\log 2} - \frac{\ell_1}{\ell_2} \right| = \left| \frac{\ell_2 \log 3 - (\ell_1 + \ell_2) \log 2}{\ell_2 \log 2} \right| \ge C \frac{(\ell_1 + \ell_2)^{-7.616}}{\ell_2 \log 2}.$$

Since  $\ell_1$  and  $\ell_2$  are roughly of size k, combining the above two statements immediately gives the Lemma.

**Proof of Theorem 2.1.** We view the integer  $B \geq 2$  and  $N \geq 1$  as fixed. Consider the realizations  $\omega_N$  of the stochastic process  $\mathcal{P}(\theta_1, \theta_2, y_0 = 0)$  with  $\theta_1 = \log_B \frac{3}{2}$  and  $\theta_2 = \log_B \frac{1}{2}$ . By Lemma 5.3 and Theorem 4.2 we obtain that (with  $\alpha = 7.616$ )

$$\mathbb{E}_{\omega_N}[D(\{y_1,\ldots,y_N\})] \le CN^{-\frac{1}{2(1+\alpha)}} \le CN^{-\frac{1}{18}},$$

for an appropriate positive constant C. Using Markov's inequality that  $\operatorname{Prob}[Y \geq a] \leq \frac{\mathbb{E}[Y]}{a}$  for a nonnegative random variable Y, we deduce that

$$\operatorname{Prob}\left[D(\{y_1,\ldots,y_n\}) \ge N^{-\frac{1}{36}}\right] \le CN^{-\frac{1}{36}}.$$

Invoking Lemma 5.2 we conclude that the exceptional set of m with  $1 \leq m \leq 2^N$  such that  $D(\tilde{\mathcal{Y}}_N(m)) \geq N^{-\frac{1}{36}}$  has cardinality at most  $CN^{-\frac{1}{36}}2^N$ . By Lemma 5.1 we know that for most  $1 \leq m \leq 2^N$  the sets  $\mathcal{Y}_N(m)$  and  $\tilde{\mathcal{Y}}_N(m)$  are very close term by term, and by Proposition 3.3 for such m the discrepancies  $D(\mathcal{Y}_N(m))$  and  $D(\tilde{\mathcal{Y}}_N(m))$  are very nearly equal. Thus we may deduce that the exceptional set of m with  $1 \leq m \leq 2^N$  such that

$$D(\mathcal{Y}_N(m)) \ge N^{-\frac{1}{36}} + 2^{2 - \frac{1}{100}N}$$

has cardinality at most

$$CN^{-\frac{1}{36}}2^N + 2^{1+\frac{99}{100}N}$$

This easily gives the conclusion of the theorem for  $X = 2^N$ .

It remains to treat the case  $X > 2^N$ . Suppose  $\ell 2^N < X \le (\ell+1)2^N$ , for some  $\ell \ge 1$ . Since the discrepancies  $D(\tilde{\mathcal{Y}}_N(m))$  are periodic  $\pmod{2^N}$  we see that the exceptional set of  $m \le X$  with large discrepancy contains no more than  $\ell+1$  times the number of exceptional  $m \le 2^N$ . This completes the proof.

**Acknowledgements.** We thank Jens Marklof for interesting discussions on this problem, and the reviewer for helpful comments and references. Both authors are partially supported by NSF grants.

### <span id="page-13-4"></span><span id="page-13-1"></span>References

- [1] F. Benford, The law of anomalous numbers, Proc. Amer. Phil. Soc. 78 (1938), 551–572.
- [2] A. Berger, Multi-dimensional dynamical systems and Benford's law, Discrete Contin. Dyn. Sys. 13 (2005), 219–237.
- <span id="page-13-3"></span>[3] A. Berger, L. Bunimovich and T. Hill, One-dimensional dynamical systems and Benford's law, Trans. Amer. Math. Soc. **357** (2005), 197–219.
- <span id="page-13-0"></span>[4] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model, Theory of Probability and its Applications 45, No. 2 (2000), 300–310.
- <span id="page-13-5"></span><span id="page-13-2"></span>[5] I. P. Cornfeld, S. V. Fomin and Ya. G. Sinai, Ergodic Theory, Springer-Verlag, New York 1982.
- [6] P. Diaconis, The distribution of leading digits and uniform distribution mod 1, Ann. Prob. 5 (1977), 72–81.

- <span id="page-14-12"></span><span id="page-14-10"></span>[7] M. Drmota and R. F. Tichy, Sequences, Discrepancies and Applications, Lecture Notes in Math. 1651, Springer-Verlag: New York 1997.
- <span id="page-14-6"></span>[8] M-R. Herman, Sur la conjugaison diff´erentiable des diff´eomorphismses du cercle `a des rotations, Publ. Math. IHES, No. 49 (1979), 5–233.
- [9] T. Hill, Base-invariance implies Benford's law, Proc. Amer. Math. Soc. 123 (1995), 187– 195.
- <span id="page-14-7"></span><span id="page-14-4"></span>[10] T. Hill, A statistical derivation of the significant digit law, Statistical Science 86 (1996), 358–363.
- <span id="page-14-8"></span>[11] A. V. Kontorovich and S. J. Miller, Benford's law, values of L-functions and the 3X + 1 problem, Acta Arithmetica 120 (2005), 269–297.
- <span id="page-14-9"></span>[12] A. V. Kontorovich and Ya. G. Sinai, Structure theorem for (d, g, h)-maps, Bull. Braz. Math. Soc. 33 (2002), 213–224.
- <span id="page-14-0"></span>[13] L. Kuipers and H. Niederreiter, Uniform Distribution of Sequences, John Wiley & Sons: New York 1974.
- [14] J. C. Lagarias, The 3x + 1 problem and its generalizations, Amer. Math. Monthly 92 (1985), 3–23.
- <span id="page-14-1"></span>[15] J. C. Lagarias and A. Weiss, The 3X + 1 problem: two stochastic models, Ann. Applied Prob. 2 (1992), 329–361.
- <span id="page-14-15"></span><span id="page-14-13"></span>[16] J. Marklof, Pair correlation densities of inhomogeneous quadratic forms, Ann. Math. 158 (2003), 419–471.
- [17] J. Marklof, Pair correlation densities of inhomogeneous quadratic forms II, Duke Math. J. 115 (2002) 409–434. (Correction, ibid 120 (2003), 227–228).
- <span id="page-14-16"></span><span id="page-14-11"></span>[18] J. Marklof, Mean square value of exponential sums related to the representation of integers as sums of squares, Acta Arith. 117 (2005), no. 4, 353–370.
- [19] H. L. Montgomery, Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis, CBMS Regional Conference Series No. 84, Amer. Math. Soc.: Providence, RI 1994.
- <span id="page-14-3"></span>[20] Simon Newcomb, Note on the frequency of use of the different digits in natural numbers, Amer. J. Math. 4 (1881) 39–40.
- <span id="page-14-17"></span><span id="page-14-5"></span>[21] K. R. Petersen, Ergodic Theory, Corrected reprint, Cambridge Univ. Press: Cambridge 1989.
- [22] G. Rhin, Approximants de Pad´e et mesures effectives d'irrationalit´e, in: S´eminaire de Th´eorie des Nombres, Paris 1985-1986, pp. 155–164, Progress in Mathematics, Vol. 71, Birkh¨auser, Boston 1987.
- <span id="page-14-14"></span><span id="page-14-2"></span>[23] E. Roosendaal, private communication (<sup>n</sup> = 72, <sup>19136</sup>, <sup>41637</sup>, <sup>72362</sup>, <sup>71195</sup> <sup>≈</sup> <sup>7</sup>.<sup>2</sup> · <sup>10</sup>21).
- [24] W. Schmidt, Approximation by algebraic numbers, Enseignement Math. 17 (1971), 187– 253.

- <span id="page-15-1"></span><span id="page-15-0"></span>[25] Ya. G. Sinai, Statistical (3x + 1) problem. Dedicated to the memory of J¨urgen K. Moser, Comm. Pure Appl. Math. 56 (2003), 1016–1028.
- [26] G. J. Wirsching, The Dynamical System Generated by the 3n+ 1 Function, Lecture Notes in Math. 1681, Springer-Verlag: New York 1998.
- <span id="page-15-2"></span>[27] J.-C. Yoccoz, Conjugaison diff´erentiable des diff´eomorphismes du cercle dont le nombre de rotation v´erifie une condition diophantienne, Ann. Sci. Ecole Norm. Sup. (4) ´ 17 (1984), 333–359.
- <span id="page-15-3"></span>[28] J.-C. Yoccoz, Analytic linearization of circle diffeomorphisms, in: Dynamical systems and small divisors (Certraro, 1998)), Lecture Notes in Math. 1784, Springer-Verlag: New York 2002, pp. 125–173.

Jeffrey C. Lagarias Dept. of Mathematics The University of Michigan Ann Arbor, MI 48109-1043 email: lagarias@umich.edu

K. Soundararajan Dept. of Mathematics The University of Michigan Ann Arbor, MI 48109-1043 email: ksound@umich.edu