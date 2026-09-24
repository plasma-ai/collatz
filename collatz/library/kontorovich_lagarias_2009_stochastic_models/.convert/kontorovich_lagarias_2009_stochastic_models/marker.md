# Stochastic Models for the 3x + 1 and 5x + 1 Problems

Alex V. Kontorovich [∗](#page-0-0) Department of Mathematics Brown University Providence, RI alexk@math.brown.edu

Jeffrey C. Lagarias [†](#page-0-1) Department of Mathematics University of Michigan Ann Arbor, MI 48109-1109 lagarias@umich.edu

(October 7, 2009)

#### Abstract

This paper discusses stochastic models for predicting the long-time behavior of the trajectories of orbits of the 3x + 1 problem and, for comparison, the 5x + 1 problem. The stochastic models are rigorously analyzable, and yield heuristic predictions (conjectures) for the behavior of 3x + 1 orbits and 5x + 1 orbits.

# 1. Introduction

The 3x + 1 problem concerns the following operation on integers: if an integer is odd "multiply by three and add one," while if it is even "divide by two." This operation is given by the Collatz function

$$C(n) = \begin{cases} 3n+1 & \text{if } n \equiv 1 \pmod{2}, \\ \frac{n}{2} & \text{if } n \equiv 0 \pmod{2}. \end{cases}$$
 (1.1)

The 3x + 1 problem concerns what happens if one iterates this operation starting from a given positive integer n. The unsolved 3x + 1 Problem or Collatz problem is to prove (or disprove) that such iterations always eventually reach the number 1 (and therefter cycle, taking values 1, 4, 2, 1). This problem goes under many other names, including: Syracuse Problem, Hasse's Algorithm, Kakutani's Problem and Ulam's Problem.

<span id="page-0-0"></span><sup>∗</sup>AVK received support from an NSF Postdoc, grant DMS 0802998.

<span id="page-0-1"></span><sup>†</sup> JCL received support from NSF Grants DMS-0500555 and DMS-0801029.

The 3x+1 Conjecture has now been verified for all  $n \leq 5.67 \times 10^{18}$  by computer experiments [31].

#### 1.1. 3x + 1 Function

There are a number of different functions that encode the 3x+1 problem, which proceed through the iteration at different speeds. The following two functions prove to be more convenient for probabilistic analysis than the Collatz function. The first of these is the 3x+1 function T(n)(or 3x+1 map)

$$T(n) = \begin{cases} \frac{3n+1}{2} & \text{if } n \equiv 1 \pmod{2}, \\ \frac{n}{2} & \text{if } n \equiv 0 \pmod{2}. \end{cases}$$
 (1.2)

This function divides out one power of 2, after an odd input is encountered; it is defined on the domain of all integers.

The second function, the accelerated 3x + 1 function U(n), is defined on the domain of all odd integers, and removes all powers of 2 at each step. It is given by

$$U(n) = \frac{3n+1}{2^{\text{ord}_2(3n+1)}},\tag{1.3}$$

in which  $\operatorname{ord}_2(n)$  counts the number of powers of 2 dividing n. The function U(n) was studied by Crandall [14] in 1978.

The long-term dynamics under iteration of the 3x + 1 map has proved resistant to rigorous analysis. It is conjectured that there is a finite positive constant C so that all trajectories eventually enter and stay in the region  $-C \le n \le C$ . In particular, there are finitely many periodic orbits and all trajectories eventually enter one of these periodic orbits. On the domain of positive integers it is conjectured there is is a single periodic orbit  $\{1,2\}$ ; this is part of the 3x + 1 Conjecture. On the domain of negative integers, the known periodic orbits are the three orbits  $\{-1\}$ ,  $\{-5, -7, -10\}$  and  $\{-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34\}$ .

#### 1.2. 5x + 1 Problem

For comparison purposes, we also consider the 5x + 1 problem, which concerns iterates of the Collatz 5x + 1 function

$$C_5(n) = \begin{cases} 5n+1 & \text{if } n \equiv 1 \pmod{2} ,\\ \frac{n}{2} & \text{if } n \equiv 0 \pmod{2} . \end{cases}$$
 (1.4)

For this function we also have analogues of the other two functions above. We define the 5x + 1 function  $T_5(n)$  (or 5x + 1 map), given by

$$T_5(n) = \begin{cases} \frac{5n+1}{2} & \text{if } n \equiv 1 \pmod{2}, \\ \frac{n}{2} & \text{if } n \equiv 0 \pmod{2}. \end{cases}$$
 (1.5)

It is defined on the set of all integers.

The second function, the accelerated 5x + 1 function  $U_5(n)$ , is defined on the domain of all odd integers, and removes all powers of 2 at each step. It is given by

$$U_5(n) = \frac{5n+1}{20rd_2(5n+1)},\tag{1.6}$$

in which  $ord_2(n)$  counts the number of powers of 2 dividing n.

The long-term dynamics under iteration of the 5x + 1 map on the integers is conjecturally quite different from the 3x + 1 map. It is conjectured that a density one set of integers belong to divergent trajectories, ones with  $|T^{(k)}(n)| \to \infty$ . It is also conjectured that there are a finite number of periodic orbits, which include the orbits  $\{1, 3, 8, 4, 2\}$  and  $\{13, 33, 83, 208, 104, 52, 26\}$  on the positive integers and the orbit  $\{-1, -2\}$  on the negative integers. An infinite number of trajectories eventually enter one of these orbits, but the set of all integers entering each of these orbits is believed to have density zero.

#### 1.3. Stochastic models

This paper is concerned with probabilistic models for the behavior of the 3x + 1 function iterates, and for comparison, the 5x + 1 function iterates. The absence of rigorous analysis of the long-term behavior under iteration of these functions provides one motivation to formulate probabilistic models of the behavior of the 3x + 1 map and 5x + 1 map. These models can make predictions that can be compared to empirical data, which, by uncovering discrepancies, may lead to the discovery of new hidden regularities in their behavior under iterations. Note that both the 3x + 1 map and the 5x + 1 map have the positive integers and negative integers as invariant subsets; thus their dynamics can be studied separately on these domains. The original problems concern their dynamics restricted to the positive integers.

Here we survey what is known about iteration of these maps, in frameworks which have a probabilistic interpretation. A great deal is known about the initial behavior of the iteration of the 3x + 1 map and 5x + 1 map; such results are summarized in §2 and §7, respectively. Here some models for the 5x + 1 problem are new, developed in parallel with models in Lagarias and Weiss [23]. The major unsolved questions have to do with the behavior of long term aspects of the iterations. It is here that stochastic models have an important role to play. We present models for forward iteration of the map which are of random walk or Markov process type, and

models for backwards iteration of the map, which are branching processes or branching random walks. Such models can address how the iteration behaves for a randomly selected input value n. More sophisticated models address behavior of "extremal" input values. Analysis of these latter models typically uses some variant of the theory of large deviations.

We are interested in using these stochastic models to explore similarities and differences between the iteration behavior of the 3x + 1 and 5x + 1 functions. There are many similarities which are exact parallels, listed in the concluding §[11.](#page-60-0) The main differences are: in short term iteration on the integers Z, 3x + 1 iterates tend to get smaller, while 5x + 1 iterates tend to get larger (in absolute value). For long term iteration it is conjectured that all 3x + 1 trajectories eventually enter finite cycles; it is conjectured that almost all 5x + 1 trajectories diverge. Stochastic models permit making some quantitative versions of this behavior. These include the following (conjectural) predictions.

- 1. The number of integers 1 ≤ n ≤ x whose 3x + 1 forward orbit reaches 1 is about x η3+o(1) , where η<sup>3</sup> = 1.
- 2. Restricting to those integers 1 ≤ n ≤ x whose 3x + 1 map forward orbit includes 1, the trajectories of most such n reach 1 after about 6.95212 log n steps.
- 3. Only finitely many 3x + 1 map trajectories starting at x reach 1 after more than (γ<sup>3</sup> + ) log x steps, while infinitely many positive x reach 1 after more than (γ<sup>3</sup> − ) log x steps, where γ<sup>3</sup> ≈ 41.67765.
- 4. The number of integers 1 ≤ n ≤ x whose 5x + 1 map forward orbit includes 1 is about x <sup>η</sup>5+o(1), where η<sup>5</sup> ≈ 0.65049.
- 5. Restricting to those integers 1 ≤ n ≤ x whose 5x + 1 map forward orbit includes 1, the trajectories of most such n reach 1 after about 9.19963 log n steps.
- 6. Only finitely many 5x + 1 map trajectories starting at x reach 1 after more than (γ<sup>5</sup> + ) log x steps, while infinitely many positive x reach 1 after more than (γ<sup>5</sup> − ) log x steps, where γ<sup>5</sup> ≈ 84.76012.

In the case of the 3x + 1 map, extensive numerical evidence supports these predictions. There has been much less computational testing of the 5x + 1 map, and the predictions above are less tested in these cases.

We also survey a number of rigorous results that fit in this framework: these results describe aspects of the initial part of the iteration. These include symbolic dynamics for accelerated iteration, given in §[6,](#page-32-0) which were used by Kontorovich and Sinai [\[18\]](#page-63-1) to show that suitably scaled versions of initial trajectories converge in a limit to geometric Brownian motion. These also include results on Benford's law for the initial base B digits of the initial iterates of the functions above, given in §[9.](#page-55-0)

#### 1.4. Contents of the paper

In §2 through §6 we first consider the 3x + 1 function. Then in §7 and §8 we give comparison results for the 5x + 1 problem. In §9 and §10 we give results on Benford's law and for 2-adic generalizations, in parallel for both the 3x + 1 function and 5x + 1 function.

In §2 we discuss the iteration of the 3x + 1 map. We describe its symbolic dynamics, and formulate several statistics of orbits, which will be studied via stochastic models in later sections. We state various rigorously proved results about these statistics. For a given starting value n, these statistics include the  $\lambda$ -stopping time  $\sigma_{\lambda}(n)$ , the total stopping time  $\sigma_{\infty}(n)$ , the maximum excursion value t(n), and counting functions  $N_k(n)$  and  $N_k^*(n)$ , for the number of backward iterates at depth k of a given integer a, with the latter only counting iterates that are not divisible by 3. We also review what has been rigorously proved about these statistics, and give tables of empirical results known about these statistics, found by large scale computations. Further data appears in the paper of Oliveira e Silva [31] (in this volume).

In §3 we discuss stochastic models for a single orbit under forward iteration of the 3x + 1 map. These include a multiplicative random product model (MRP model) and a logarithmic rescaling giving an additive random walk model taking unequal steps (BRW model), which has a negative drift. These models predict that all orbits converge to a bounded set, and that the total stopping time  $\sigma_{\infty}(n)$  for the 3x + 1 map of a random starting point n should be about  $6.95212 \log n$  steps, and as  $n \to \infty$  have a Gaussian distribution around this value, with standard deviation proportional to  $\sqrt{\log n}$ .

In §4 we discuss models for extreme values of the total stopping time of the 3x + 1 map. We introduce a repeated random walk model (RRW model) which produces a random trajectory separately for each integer n. We present results obtained using the theory of large deviations which rigorously determine behavior in this model of a statistic which is an analogue of the scaled total stopping time  $\gamma(n) := \frac{\sigma_{\infty}(n)}{\log n}$ . The model predicts that the limit superior of these values should be a constant  $\gamma_{RRW} \approx 41.67765$ , which is larger than the average value 6.95212 this variable takes. This prediction agrees fairly well with the empirical data given in §2.

In  $\S 5$  we survey results concerning forward iteration of the accelerated 3x+1 map. These include a complete description of its symbolic dynamics. We also show that a suitable scaling limit of these trajectories is a geometric Brownian motion, and discuss the equidistribution of various images via entropy.

In §6 we describe stochastic models simulating backward iteration of the 3x+1 function. These models grow random labelled trees, whose levels describe branching random walks. These models give exact answers for the expected number of leaves at a given depth k, analogous to the number of integers having total stopping time k, and also predict the extremal behavior of the scaled total stopping time function  $\gamma(n) := \frac{\sigma_{\infty}(n)}{\log n}$ . It yields a prediction for the limit superior of these values to be  $\gamma_{BP} \approx 41.677647$ , the same value as for the repeated random walk process above.

In §7 and §8 we present analogous results for the 5x + 1 map. Much less empirical study has been made for iteration of the 5x + 1 function, so there is less empirical data available for comparison.

In §7 we define 5x+1 statistics of orbits. These are analogues of the 3x+1 statistics given in §3, but some require modification to reflect the fact that 5x+1 orbits grow on average. We also review what is known rigorously about the behavior of this function; in particular the symbolic dynamics of the forward iteration of the 5x+1 map is exactly the same as that for the 3x+1 map. The statistics introduced include a reverse analogue of the stopping time, the  $\lambda^+$ -stopping time  $\sigma_{\lambda}^+(n)$ , and also the total stopping time  $\sigma_{\infty}(n;T_5)$ , Since most trajectories are believed to be unbounded, the total stopping time is believed to take the value  $+\infty$  for almost all initial conditons. In place of the maximum excursion value, we consider the minimum excursion value  $t^-(n)$ !

In §8 we present results on stochastic models for the 5x+1 iteration. These include repeated random walk models for the forward iteration of this function, paralleling results of §4; the convergence to Brownian motion of appropriately scaled trajectories, paralleling results of §5; and branching random walk models for inverse iteration, paralleling results of §6. In the latter case we present some new results. The most interesting results of the analysis of these models is the prediction that the number of integers below x which iterate under the 5x+1 to 1 should be about  $x^{\delta_5+o(1)}$  with  $\delta_5\approx 0.65041$ , and that all integers below x that eventually iterate to 1 necessarily do it in at most  $(\gamma_{5,BP}+o(1))\log x$  steps, where  $\gamma_{5,BP}\approx 84.76012$ .

In §9 we discuss another property of 3x+1 iterates and 5x+1 iterates: Benford's law. In this context "Benford's law" asserts that the distribution of the initial decimal digits of numbers in a trajectory  $\{T^{(k)}(n): 1 \le k \le m\}$  approaches a particular non-uniform probability distribution, the Benford distribution, in which an initial digit less than k occurs with probability  $\log_{10} k$ , so that 1 is the most likely initial digit. We summarize results showing that most initial starting values of both the 3x+1 map and the 5x+1 map have initial iterates exhibiting Benford-like behavior; this property holds for any fixed finite set of initial iterates.

In §10 we review results on the extensions to the domain of 2-adic integers  $\mathbb{Z}_2$  of the functions  $T_3(n)$  and  $T_5(n)$ . These functions have the pleasant property that their definition makes sense 2-adically, and each function has a unique continuous 2-adic extension, which we denote  $\tilde{T}_3: \mathbb{Z}_2 \to \mathbb{Z}_2$  and  $\tilde{T}_5: \mathbb{Z}_2 \to \mathbb{Z}_2$ , respectively. These extended maps are measure-preserving for the 2-adic Haar measure, and are ergodic in a very strong sense. The interesting feature is that at the level of 2-adic extensions the 3x+1 map and 5x+1 map are identical maps from the perspective of measure theory. They are both topologically and measurably conjugate to the full shift on the 2-adic integers, hence they are topologically and measurably conjugate to each other! Thus their dynamics are "the same." This contrasts with the great difference between these maps view on the domain of integers.

In §11 we present concluding remarks, summarizing this paper, comparing properties under iteration of the 3x + 1 map and 5x + 1 map. The short-run behavior under iteration of these maps have some strong similarities. However all evidence indicates that the long-run behavior

of iteration for the 3x + 1 map and the 5x + 1 map on the integers Z is very different. We also list a set of insights and topics for further investigation.

Notation. For convenience, when comparing the 3x + 1 maps with the corresponding 5x + 1 maps, we may write C3(n), T3(n), U3(n) in place of C(n), T(n), U(n) above.

Acknowledgments. The authors thank Steven J. Miller for a careful reading of and many corrections to an earlier draft of this manuscript. AVK wishes to thank the hospitality of Dorian Goldfeld and Columbia University during this project.

# <span id="page-6-0"></span>2. The 3x + 1 Function: Symbolic Dynamics and Orbit Statistics

In this section we consider the 3x + 1 map T(n). We recall basic properties of its symbolic dynamics. We also define several different statistics for describing its behavior on individual trajectories, and summarize what is rigorously proved about these statistics. In later sections we will present probabilistic models which are intended to model the behavior of these statistics.

# 2.1. 3x + 1 Symbolic Dynamics: Parity Sequence

The behavior of the map T(n) under iteration is completely described by the parities of the successive iterates.

<span id="page-6-2"></span>Definition 2.1 (i) For a function T : Z → Z and input value n ∈ Z define the parity sequence of n to be

$$S(n) := (n \pmod{2}, T(n) \pmod{2}, T^{(2)}(n) \pmod{2}, \dots)$$
(2.1)

in which T (k) (n) denotes the k-th iterate, so that T (2)(n) := T(T(n)). This is an infinite vector of zeros and ones.

(ii) For k ≥ 1 its k-truncated parity sequence is a vector giving the initial segment of k terms of S(n), i.e.

$$S^{[k]}(n) := (n \pmod{2}, T(n) \pmod{2}, T^{(2)}(n) \pmod{2}, \cdots, T^{(k-1)}(n) \pmod{2}). \tag{2.2}$$

A basic result on the iteration is as follows.

<span id="page-6-1"></span>Theorem 2.1 (Parity Sequence Symbolic Dynamics) The k-truncated parity sequence S [k] (n) of the first k iterates of the 3x + 1 map T(x) is periodic in n with period 2 k . Each of the 2 k possible 0 − 1 vectors occurs exactly once in the initial segment 1 ≤ n ≤ 2 k .

Proof. This result is due to Terras [\[38\]](#page-64-2) in 1976 and Everett [\[16\]](#page-63-2) in 1977. A proof is given as Theorem B in Lagarias [\[21\]](#page-63-3).

An immediate consequence is that an integer n is uniquely determined by the parity sequence S(n) of its forward orbit. To see this, note that any two distinct integers fall in different residue classes ( mod 2<sup>k</sup> ) for large enough k, so will have different parity sequences. The parity sequence thus provides a symbolic dynamics which keeps track of the orbit. Taken on the integers, only countably many different parity sequences occur out of the uncountably many possible infinite 0 − 1 sequences.

# 2.2. 3x + 1 Stopping Time Statistics: λ-stopping times

The initial statistic we consider is the number of iteration steps needed to observe a fixed amount of decrease of size in the iterate.

Definition 2.2 For fixed λ > 0 the λ-stopping time σλ(n) of a map T : Z → Z from input n is the minimal value of k ≥ 0 such that T (k) (n) < λn, e.g.

<span id="page-7-1"></span>
$$\sigma_{\lambda}(n) := \inf \left\{ k \ge 0 : \frac{T^{(k)}(n)}{n} < \lambda \right\}. \tag{2.3}$$

If no such value k exists, we set σλ(n) = +∞.

This notion for λ = 1 was introduced in 1976 by Terras [\[38\]](#page-64-2) who called it the stopping time, and denoted it σ(n). The more general λ-stopping time is interesting in the range 0 < λ ≤ 1; it satisfies σλ(n) = 0 for all λ > 1.

Terras [\[38\]](#page-64-2) studied the set of numbers having stopping time at most k, denoted

$$S_1(k) := \{n : \sigma_1(n) \le k\}.$$
 (2.4)

He used Theorem [2.1](#page-6-1) to show ([\[38\]](#page-64-2), [\[39\]](#page-64-3)) that this set of integers has a natural density, as defined below, and that this density approaches 1 as k → ∞.

Later this result was generalized. Rawsthorne [\[32\]](#page-64-4) in 1985 introduced the case of general λ, and Borovkov and Pfeifer [\[10,](#page-63-4) Theorem 2] in 2000 considered criteria with several stopping time conditions.

There are several notions of density of a set Σ of the natural numbers N = {1, 2, 3, ...}. The lower asymptotic density D(Σ) is defined for all infinite sets Σ, and is given by

$$\underline{\mathbb{D}}(\Sigma) := \liminf_{t \to \infty} \frac{1}{t} |\{ n \in \Sigma : \ n \le t \}|. \tag{2.5}$$

The assertion that an infinite set Σ ⊂ N of natural numbers has a natural density D(Σ) is the assertion that the following limit exists:

<span id="page-7-2"></span>
$$\mathbb{D}(\Sigma) := \lim_{t \to \infty} \frac{1}{t} |\{ n \in \Sigma : n \le t \}|. \tag{2.6}$$

Sets with a natural density automatically have D(Σ) = D(Σ).

<span id="page-7-0"></span>Theorem 2.2 (λ-Stopping Time Natural Density)

- (i) For the 3x + 1 map T(n), and any fixed 0 < λ ≤ 1 and k ≥ 1, the set Sλ(k) of integers having λ-stopping time at most k has a well-defined natural density D(Sλ(k)).
  - (ii) For λ fixed and k → ∞, this natural density satisfies

$$\mathbb{D}(S_{\lambda}(k)) \to 1. \tag{2.7}$$

In particular, the set of numbers with finite λ-stopping time has natural density 1.

**Proof.** For the special case  $\lambda=1$ , that is the stopping time, this is the basic result of Terras [38], [39], obtained also by Everett [16]. A proof for  $\lambda=1$  is given as Theorem A in Lagarias [21]. The idea is that by Theorem 2.1, each arithmetic progression (mod  $2^k$ ) has iterates that multiply by a certain pattern of  $\frac{1}{2}$  or  $\frac{3}{2}$  for the first k steps. A certain subset of the  $2^k$ -arithmetic progressions (mod  $2^k$ ) will have the product of these numbers fall below  $\lambda$ , and these arithmetic progressions give the density. To see that the density goes to 1 as  $k \to \infty$ , one must show that most arithmetic progressions (mod  $2^k$ ) have a product smaller than one. Theorem 2.1 says that all products occur equally likely, and since the geometric mean of these products is  $\left(\frac{3}{4}\right)^{\frac{1}{2}} < 1$ , one can establish that such a decrease occurs for all but an exponentially small set of patterns, of size  $O(2^{0.94995k})$  out of  $2^k$  possible patterns. One can show a similar result for decrease by a factor of any fixed  $\lambda$ , and a proof of natural density for general  $\lambda > 0$  is given in Borovkov and Pfeifer [10, Theorem 3].

The results above are rigorous results, and therefore we have no compelling need to find stochastic models to model the behavior of stopping times. Nevertheless stochastic models intended to analyze other statistics produce in passing models for stopping time distributions. In §3.1 we present such a model, which gives an interpretation of these stopping time densities as exact probabilities of certain events.

**Remark.** The analysis in Theorem 2.2 treats  $\lambda$  as fixed. In fact one can also prove rigorous results which allow  $\lambda$  to vary slowly (as a function of n), under the restriction that  $\lambda \leq \log_2 n$ .

#### 2.3. 3x + 1 Stopping Time Statistics: Total Stopping Times

The following concept concerns the speed at which positive integers iterate to 1 under the map T, assuming they eventually get there.

**Definition 2.3** The total stopping time  $\sigma_{\infty}(n)$  for iteration of the 3x + 1 map T(n) is defined for positive integers n by

$$\sigma_{\infty}(n) := \inf\{k \ge 0 : T^{(k)}(n) = 1\}.$$

We set  $\sigma_{\infty}(n) = +\infty$  if no finite k has this property.

The 3x + 1 Conjecture asserts that all positive integers have a finite total stopping time.

Concerning lower bounds for this statistic, there are some rigorous results. First, since each step decreases n by at most a factor of 2, we trivially have

$$\sigma_{\infty}(n) \ge \frac{\log n}{\log 2} \approx 1.4426 \log n.$$

<span id="page-8-0"></span>The strongest result on the existence of integers having a large total stopping time is the following result of Applegate and Lagarias [5, Theorem 1.1].

Theorem 2.3 (Lower Bound for 3x + 1 Total Stopping Times) There are infinitely many n whose total stopping time satisfies

<span id="page-9-0"></span>
$$\sigma_{\infty}(n) \ge \left(\frac{29}{29\log 2 - 14\log 3}\right)\log n \approx 6.14316\log n.$$
(2.8)

Nothing has been rigorously proved about either the average size of the total stopping time, or about upper bounds for the total stopping time (since such would imply the main conjecture!). This provides motivation to study stochastic models for this statistic, to make guesses how it may behave.

The various stochastic models discussed in §[3,](#page-17-0) as well as empirical evidence given below, suggest that the size of this statistic will always be proportional to log n. This motivates the following definition.

Definition 2.4 For n ≥ 1 the scaled total stopping time γ∞(n) of the 3x + 1 function is given by

<span id="page-9-1"></span>
$$\gamma_{\infty}(n) := \frac{\sigma_{\infty}(n)}{\log n}.$$
 (2.9)

This value will be finite for all positive n only if the 3x + 1 conjecture is true.

A stochastic model in §[3](#page-17-0) makes strong predictions about the distribution of scaled total stopping times: they should have a Gaussian distribution with mean

$$\mu := \left(\frac{1}{2}\log\frac{4}{3}\right)^{-1} \approx 6.95212$$

and variance

$$\sigma := \frac{1}{2}\log 3\left(\frac{1}{2}\log\frac{4}{3}\right)^{\frac{3}{2}},$$

cf. Theorem [3.2.](#page-19-0) In particular, half of all integers ought to have a total stopping time σ∞(n) ≥ µ log n ≈ 6.95212 log n. It seems scandalous that there is no unconditional proof that infinitely many n have a stopping time at least this large, compared to the bound [\(2.8\)](#page-9-0) in Theorem [2.3](#page-8-0) above!

We next define a limiting constant associated with extremal values of the scaled total stopping time for the 3x + 1 map.

Definition 2.5 The 3x + 1 scaled stopping constant is the quantity

<span id="page-9-2"></span>
$$\gamma = \gamma_3 := \limsup_{n \to \infty} \gamma_{\infty}(n) = \limsup_{n \to \infty} \frac{\sigma_{\infty}(n)}{\log n}.$$
 (2.10)

We now give empirical data about these extremal values. Table [1](#page-10-0) presents empirical data on record holders for the function γ∞(n), compiled by Roosendaal [\[33\]](#page-64-5). This table also includes data on another statistic called the ones-ratio (or completeness), taken from Roosendaal [\[33,](#page-64-5)

| k   | #k-th record<br>nk            | σ∞(nk) | ones(nk) | ones<br>−<br>ratio | γ∞(nk)    |
|-----|-------------------------------|--------|----------|--------------------|-----------|
| 1   | 3                             | 5      | 2        | 0.400000           | 4.551196  |
| 2   | 7                             | 11     | 5        | 0.454545           | 5.652882  |
| 3   | 9                             | 13     | 6        | 0.461358           | 5.916555  |
| 4   | 27                            | 70     | 41       | 0.585714           | 21.238915 |
| 5   | 230 631                       | 278    | 164      | 0.589928           | 22.512720 |
| 6   | 626 331                       | 319    | 189      | 0.592476           | 23.899366 |
| 7   | 837 799                       | 329    | 195      | 0.592705           | 24.122828 |
| 8   | 1 723 519                     | 349    | 207      | 0.593123           | 24.303826 |
| 9   | 3 732 423                     | 374    | 222      | 0.593583           | 24.714906 |
| 10  | 5 649 499                     | 384    | 228      | 0.593750           | 24.699176 |
| 11  | 6 649 279                     | 416    | 248      | 0.596154           | 26.479917 |
| 12  | 8 400 511                     | 429    | 256      | 0.596737           | 26.907006 |
| 13  | 63 728 127                    | 592    | 357      | 0.603041           | 32.943545 |
| 14  | 3 743 559 068 799             | 966    | 583      | 0.603520           | 33.366656 |
| 15  | 100 759 293 214 567           | 1134   | 686      | 0.604938           | 35.169600 |
| ?16 | 104 899 295 810 901 231       | 1404   | 850      | 0.605413           | 35.823841 |
| ?17 | 268 360 655 214 719 480 367   | 1688   | 1022     | 0.605450           | 35.885221 |
| ?18 | 6 852 539 645 233 079 741 799 | 1840   | 1115     | 0.605978           | 36.595864 |
| ?19 | 7 219 136 416 377 236 271 195 | 1848   | 1120     | 0.606061           | 36.716918 |

<span id="page-10-0"></span>Table 1: Record Values for γ∞(n) and for ones-ratio(n).

Completeness and Gamma Records]. The function ones(n) counts the number of odd iterates of the 3x + 1 function to reach 1 starting from n (including 1), and

ones-ratio(n) := ones(n)/
$$\sigma_{\infty}(n)$$
. (2.11)

Table [1](#page-10-0) shows that the function γ(n) is not a monotone increasing function of the ones-ratio, compare rows 9 and 10. The values with question marks mean that all intermediate values have not been searched, so these values are not known to be record holders.

In §[4](#page-22-0) we present a stochastic model which makes a prediction for the extremal value of γ. A quite different model is discussed in §[7,](#page-38-0) which makes exactly the same prediction! For both models the analogue of the constant γ := lim sup γ∞(n) exists and equals a constant which numerically is approximately 41.677647, with corresponding ones-ratio of about 0.609091. Compare these predictions with the data in Table [1.](#page-10-0)

# 2.4. 3x + 1 Size Statistics: Maximum Excursion Values

Another interesting statistic is the maximum value attained in a trajectory, which we call the maximum excursion value.

Definition 2.6 The maximum excursion value t(n) is the maximum value occurring in the forward iteration of the integer n, i.e.

$$t(n) := \max(T^{(k)}(n) : k \ge 0), \tag{2.12}$$

with t(n) = +∞ if the trajectory is divergent.

| k  | #k-th record $n_k^*$  | $t(n_k^*)$     | $r(n_k^*)$ | $\rho(n_k^*)$ |
|----|-----------------------|----------------|------------|---------------|
| 1  | $\frac{\tilde{z}}{2}$ | 2              | 0.500      | 1.000         |
| 2  | 3                     | 8              | 0.889      | 1.893         |
| 3  | 7                     | 26             | 0.531      | 1.674         |
| 4  | 15                    | 80             | 0.356      | 1.618         |
| 5  | 27                    | 4 616          | 6.332      | 2.560         |
| 6  | 255                   | 6 560          | 0.101      | 1.586         |
| 7  | 447                   | 19 682         | 0.099      | 1.620         |
| 8  | 639                   | 20 782         | 0.051      | 1.539         |
| 9  | 703                   | 125 252        | 0.253      | 1.792         |
| 10 | 1 819                 | 638 468        | 0.193      | 1.781         |
| 11 | 4 255                 | 3 405 068      | 0.188      | 1.800         |
| 12 | 4 591                 | 4 076 810      | 0.193      | 1.805         |
| 13 | 9 663                 | 13 557 212     | 0.145      | 1.790         |
| 14 | 20 895                | 25 071 632     | 0.057      | 1.712         |
| 15 | 26 623                | 53 179 010     | 0.075      | 1.746         |
| 16 | 31 911                | 60 506 432     | 0.059      | 1.728         |
| 17 | 60 975                | 296 639 576    | 0.080      | 1.771         |
| 18 | 77 671                | 785 412 368    | 0.130      | 1.819         |
| 19 | 113 383               | 1 241 055 674  | 0.097      | 1.799         |
| 20 | 138 367               | 1 399 161 680  | 0.073      | 1.779         |
| 21 | 159 487               | 8 601 188 876  | 0.338      | 1.861         |
| 22 | 270 271               | 12 324 038 948 | 0.169      | 1.858         |
| 23 | 665 215               | 26 241 642 656 | 0.059      | 1.789         |
| 24 | 704 511               | 28 495 741 760 | 0.057      | 1.788         |
| 25 | 1 042 431             | 45 119 577 824 | 0.042      | 1.770         |

<span id="page-11-1"></span>Table 2: Seeds n giving record heights for 3x + 1 maximum excursion value t(n).

The quantity t(n) will be finite for all n if and only if there are no divergent trajectories for the 3x + 1 problem (but does not exclude the possibility of as yet unknown loops).

We define the following extremal statistic for maximum excursions.

**Definition 2.7** Let the 3x + 1 maximum excursion ratio be given by

<span id="page-11-0"></span>
$$\rho(n) := \frac{\log t(n)}{\log n}.\tag{2.13}$$

Then the 3x + 1 maximum excursion constant is the quantity

<span id="page-11-2"></span>
$$\rho := \limsup_{n \to \infty} \rho(n) = \limsup_{n \to \infty} \frac{\log t(n)}{\log n}.$$
 (2.14)

The maximal excursion constant will be  $+\infty$  if there is a divergent trajectory. The fact that the logarithmic scaling used in defining this constant is the "correct" scaling is justified by empirical data given in Oliveira e Silva [31] (in this volume) and by the predictions of the stochastic model given in §3. As explained in §4.3, the stochastic model prediction for the maximum excursion constant is  $\rho = 2$ .

<span id="page-12-0"></span>Figure 2.1: A plot of n versus the maximal excursion ratio  $\rho(n)$  for  $3 \le n \le 1\,042\,431$  and odd, cf. (2.13). The only seeds n in this range with  $\rho(n) > 2$  are n = 27, 31, 41, 47, 55, and 63 (which all look at this scale as if they are on the <math>y-axis).

| n                         | t(n)                                               | r(n)  | $\rho(n)$ |
|---------------------------|----------------------------------------------------|-------|-----------|
| 27                        | 4 616                                              | 6.332 | 2.560     |
| 319 804 831               | 707 118 223 359 971 240                            | 6.914 | 2.099     |
| 1 410 123 943             | 3 562 942 561 397 226 080                          | 1.792 | 2.028     |
| 3 716 509 988 199         | 103 968 231 672 274 974 522 437 732                | 7.527 | 2.070     |
| 9 016 346 070 511         | 126 114 763 591 721 667 597 212 096                | 1.551 | 2.015     |
| 1 254 251 874 774 375     | 1 823 036 311 464 280 263 720 932 141 024          | 1.159 | 2.004     |
| 1 980 976 057 694 848 447 | 32 012 333 661 096 566 765 082 938 647 132 369 010 | 8.158 | 2.050     |

<span id="page-12-1"></span>Table 3: Values of n for which the maximal excursion ratio  $\rho(n) = \frac{\log t(n)}{\log n} > 2$  (equivalently,  $r(n) = t(n)/n^2 > 1$ ), culled from Oliveira e Silva's [31, Table 8] record t(n) values.

In Table 2 we give the set of initial champion values for the maximum excursion, extracted from data of Oliveira e Silva [30]. For comparison we give for each the ratio  $r(n) := \frac{t(n)}{n^2}$  and the value of the maximal excursion ratio  $\rho(n) = \frac{\log t(n)}{\log n}$ . It is also useful to examine the larger table to  $10^{18}$  given in Oliveira e Silva [31].

While record values of t(n) have received tremendous computational attention, there has not been a substantial amount of effort put into congregating those n with large  $\rho(n)$  (the difference being that the former seeks seeds n with large values of t(n), whereas the latter seeks large values of t(n) relative to the size of n). We have computed that the only seeds  $n < 10^6$  for which  $\rho(n) > 2$  are:  $n \in \{27, 31, 41, 47, 55, 63\}$ , cf. Figure 2.1.

Nevertheless, some "large" values of  $\rho(n)$  already appear in tables of large t(n)'s. In Table 3 we extract from a table of t(n) champions computed by Oliveira e Silva [31] the subset of seeds n for which  $\rho(n) > 2$ , i.e.

$$r(n) = \frac{t(n)}{n^2} > 1.$$

Only seven such values appear. This data seems to (however weakly) support Conjecture 4.2.

#### <span id="page-13-0"></span>**2.5.** 3x + 1 Count Statistics: Inverse Iterate Counts

In considering backwards iteration of the 3x + 1 function, we can ask: given an integer a how many numbers n have  $T^{(k)}(n) = a$ , that is, iterate forward to a after exactly k iterations?

The set of backwards iterates of a given number a can be pictured as a tree; we call these 3x+1 trees and describe their structure in §6. Here  $N_k(a)$  counts the number of leaves at depth k of a tree with root node a, and  $N_k^*(a)$  counts the number of leaves in a pruned 3x+1 tree, in which all nodes with label  $n \equiv 0 \pmod{3}$  have been removed. The definitions are as follows.

**Definition 2.8** (1) Let  $N_k(a)$  count the number of integers that forward iterate under the 3x + 1 map T(n) to a after exactly k iterations, i.e.

$$N_k(a) := |\{n : T^{(k)}(n) = a\}|.$$
 (2.15)

(2) Let  $N_k^*(a)$  count the number of integers not divisible by 3 that forward iterate under the 3x + 1 map T(n) to a after exactly k iterations, i.e.

$$N_k^*(a) := |\{n : T^{(k)}(n) = a, \ n \not\equiv 0 \pmod{3}\}|. \tag{2.16}$$

The case a=1 is of particular interest, since the quantities then count integers that iterate to 1. We set

$$N_k := N_k(1), \qquad N_k^* := N_k^*(1).$$

The secondary quantity  $N_k^*(a)$  is introduced because it is somewhat more convenient for analysis. It satisfies the monotonicity properties  $N_k^*(a) \leq N_{k+1}^*(a)$  and

$$N_k^*(m) \le N_k(a) \le \sum_{j=0}^k N_j^*(m) \le (k+1)N_k^*(a).$$

We have the trivial exponential upper bound

<span id="page-14-0"></span>
$$N_k(a) \le 2^k. \tag{2.17}$$

since each number has at most 2 preimages. We are interested in the exponential growth rate of Nk(a).

Definition 2.9 (1) For a given a the 3x + 1 tree growth constant δ3(a) is given by

$$\delta_3(a) := \limsup_{k \to \infty} \frac{1}{k} \left( \log N_k(a) \right). \tag{2.18}$$

(2) The 3x + 1 universal tree growth constant is δ = δ<sup>3</sup> = δ3(1).

The constant δ3(a) exists and is finite, as follows from the upper bound [\(2.17\)](#page-14-0). It is easy to prove unconditionally that δ3(3a) = 0, because the only preimages of a number 3a are 2k3a and Nk(3a) = 1 for all k ≥ 1. The interesting case is when a 6≡ 0 (mod 3).

Applegate and Lagarias [\[2\]](#page-62-0) determined by computer the maximal and minimal number of leaves in pruned 3x+ 1 trees of depth k for k ≤ 30. The maximal and minimal number of leaves in such trees at level k is given by

$$N_k^+ := \max\{N_k^*(a) : a \pmod{3^{k+1}} \text{ with } a \not\equiv 0 \pmod{3}\}$$

and

$$N_k^- := \min\{N_k^*(a) : a \pmod{3^{k+1}} \text{ with } a \not\equiv 0 \pmod{3}\},\$$

respectively. Counts for the number of leaves in maximum and minimum size trees of various depths k are given in the following table, taken from Applegate and Lagarias ([\[2\]](#page-62-0), [\[4\]](#page-62-1)). It is known that the average number of leaves at depth k (averaged over a) is proportional to 4 3 k , therefore in Table [4](#page-15-0) below we include the value ( <sup>4</sup> 3 ) <sup>k</sup> and the scaled statistics

$$D_k^{\pm} := N_k^{\pm} \left(\frac{4}{3}\right)^{-k}.$$

This table also gives the number of distinct types of trees of each depth (there are some symmetries which speed up the calculation).

Applegate and Lagarias [\[2,](#page-62-0) Theorem 1.1] proved the following result by an easy induction using this table.

Theorem 2.4 (3x + 1 Tree Sizes) For any fixed a 6≡ 0 (mod 3) and for all sufficiently large k,

$$(1.302053)^k \le N_k^*(a) \le (1.358386)^k. \tag{2.19}$$

In consequence, for any a 6≡ 0(mod 3),

$$\log(1.302053) \le \delta_3(a) \le \log(1.358386). \tag{2.20}$$

We describe probabilistic models for 3x + 1 inverse iterates in §[6.](#page-32-0) The models are Galton-Watson processes for the number of leaves in the tree, and branching random walks for the sizes of the labels in the tree. The model prediction is that δ3(a) = log 4 3 for all a 6≡ 0 (mod 3).

| k  | # tree types | −<br>N<br>k | +<br>N<br>k | k<br><br>4<br>3 | −<br>D<br>k | +<br>D<br>k |
|----|--------------|-------------|-------------|-----------------|-------------|-------------|
| 1  | 4            | 1           | 2           | 1.33            | 0.750       | 1.500       |
| 2  | 8            | 1           | 3           | 1.78            | 0.562       | 1.688       |
| 3  | 14           | 1           | 4           | 2.37            | 0.422       | 1.688       |
| 4  | 24           | 2           | 6           | 3.16            | 0.633       | 1.898       |
| 5  | 42           | 2           | 8           | 4.21            | 0.475       | 1.898       |
| 6  | 76           | 3           | 10          | 5.62            | 0.534       | 1.780       |
| 7  | 138          | 4           | 14          | 7.49            | 0.534       | 1.869       |
| 8  | 254          | 5           | 18          | 9.99            | 0.501       | 1.802       |
| 9  | 470          | 6           | 24          | 13.32           | 0.451       | 1.802       |
| 10 | 876          | 9           | 32          | 17.76           | 0.507       | 1.802       |
| 11 | 1638         | 11          | 42          | 23.68           | 0.465       | 1.774       |
| 12 | 3070         | 16          | 55          | 31.57           | 0.507       | 1.742       |
| 13 | 5766         | 20          | 74          | 42.09           | 0.475       | 1.758       |
| 14 | 10850        | 27          | 100         | 56.12           | 0.481       | 1.782       |
| 15 | 20436        | 36          | 134         | 74.83           | 0.481       | 1.791       |
| 16 | 38550        | 48          | 178         | 99.77           | 0.481       | 1.784       |
| 17 | 72806        | 64          | 237         | 133.03          | 0.481       | 1.782       |
| 18 | 137670       | 87          | 311         | 177.38          | 0.490       | 1.753       |
| 19 | 260612       | 114         | 413         | 236.50          | 0.482       | 1.746       |
| 20 | 493824       | 154         | 548         | 315.34          | 0.488       | 1.738       |
| 21 | 936690       | 206         | 736         | 420.45          | 0.490       | 1.751       |
| 22 | 1778360      | 274         | 988         | 560.60          | 0.489       | 1.762       |
| 23 | 3379372      | 363         | 1314        | 747.47          | 0.486       | 1.758       |
| 24 | 6427190      | 484         | 1744        | 996.62          | 0.486       | 1.750       |
| 25 | 12232928     | 649         | 2309        | 1328.83         | 0.488       | 1.738       |
| 26 | 23300652     | 868         | 3084        | 1771.77         | 0.490       | 1.741       |
| 27 | 44414366     | 1159        | 4130        | 2362.36         | 0.491       | 1.748       |
| 28 | 84713872     | 1549        | 5500        | 3149.81         | 0.492       | 1.746       |
| 29 | 161686324    | 2052        | 7336        | 4199.75         | 0.489       | 1.747       |
| 30 | 308780220    | 2747        | 9788        | 5599.67         | 0.491       | 1.748       |

<span id="page-15-0"></span>Table 4: Normalized extreme values for 3x + 1 trees of depth k

#### **2.6.** 3x + 1 Count Statistics: Total Inverse Iterate Counts

In considering backwards iteration of the 3x + 1 function from an integer a, complete data is the set of integers that contain a in their forward orbit. The 3x + 1 problem concerns exactly this question for a = 1. The following function describes this set.

**Definition 2.10** Given an integer a, the inverse iterate counting function  $\pi_a(x)$  counts the number of integers n with  $|n| \leq x$  that contain a in their forward orbit under the 3x+1 function. That is,

$$\pi_a(x) := \#\{n : |n| \le x \text{ and } T^{(k)}(n) = a \text{ for some } k \ge 0\}.$$
 (2.21)

It is possible to obtain rigorous lower bounds for this counting function. For  $a \equiv 0 \pmod 3$  the set of inverse iterates is exactly  $\{2^k a : k \geq 0\}$  and  $\pi_a(x) = \lfloor \log_2(\frac{2x}{|a|}) \rfloor$  grows logarithmically. If  $a \not\equiv 0 \pmod 3$  then  $\pi_a(x)$  satisfies a bound  $\pi_a(x) > x^c$  for some positive c, as was first shown by Crandall [14] in 1978. The strongest method currently known to obtain lower bounds on  $\pi_a(x)$  was initiated by Krasikov [19] in 1989, and extended in [3], [20]. It gives the following result.

<span id="page-16-0"></span>**Theorem 2.5** (Inverse Iterate Lower Bound) For each  $a \not\equiv 0 \pmod{3}$ , there is a positive constant  $x_0(a)$  such that for all  $x \geq x_0(a)$ ,

$$\pi_a(x) \ge x^{0.84}. (2.22)$$

**Proof.** This is proved in Krasikov and Lagarias [20]. The proof uses systems of difference inequalities (mod  $3^k$ ), analyzed in Applegate and Lagarias [3], and by increasing k one gets better exponents. The exponent above was obtained by computer calculation using k = 9.

The following statistics measure the size of the inverse iterate set in the sense of fractional dimension.

**Definition 2.11** Given an integer a, the upper and lower 3x + 1 growth exponents for a are given by

$$\eta_3^+(a) := \limsup_{x \to \infty} \frac{\log \pi_a(x)}{\log x},$$

and

$$\eta_3^-(a) := \liminf_{x \to \infty} \frac{\log \pi_a(x)}{\log x}.$$

If these quantities are equal, we define the 3x + 1 growth exponent  $\eta_3(a)$  to be  $\eta_3(a) = \eta_3^+(a) = \eta_3^-(a)$ .

We clearly have  $\eta_3(a) = 0$  if  $a \equiv 0 \pmod{3}$ . For the remaining values Applegate and Lagarias made the following conjecture.

<span id="page-16-1"></span>Conjecture 2.1 (3x + 1 Growth Exponent Conjecture) For all integers  $a \not\equiv 0 \pmod{3}$ , the 3x + 1 growth exponent  $\eta_3(a)$  exists, with

$$\eta_3(a) = 1. (2.23)$$

The truth of the 3x + 1 Conjecture would imply that η3(1) = 1; however it does not seem to determine η3(a) for all such a. Applegate and Lagarias [\[2,](#page-62-0) Conjecture A] made the stronger conjecture that for each a 6≡ 0 (mod 3) πa(x) grows linearly, i.e. there is a constant c<sup>a</sup> > 0 such that πa(x) > cax holds for all x ≥ 1.

Note that Theorem [2.5](#page-16-0) shows that η − 3 (a) ≥ 0.84 when a 6≡ 0 ( mod 3). Thus the lower bound in Conjecture [2.1](#page-16-1) thus seems approachable. A stochastic model in §[6.5](#page-38-1) makes the prediction that η3(a) = 1.

# <span id="page-17-0"></span>3. 3x + 1 Forward Iteration: Random Product and Random Walk Models

In this section we formulate stochastic models intended to predict the behavior of iterations of the 3x + 1 map T(n) on a "random" starting value n. These models are exactly analyzable. We describe results obtained for these models, which can be viewed as predictions for the "average" behavior of the 3x + 1 function.

# <span id="page-17-1"></span>3.1. Multiplicative Random Product Model and λ-stopping times

Recall that the λ-stopping time is defined (see [\(2.3\)](#page-7-1)) by

$$\sigma_{\lambda}(n) := \inf\{k \ge 0 : \frac{T^{(k)}(n)}{n} < \lambda\}.$$

Rawsthorne [\[32\]](#page-64-4) and Borovkov and Pfeifer [\[10\]](#page-63-4) obtained a probabilistic interpretation of the λstopping time, as follows. They consider a stochastic model which studies the random products

$$Y_k := X_1 X_2 \cdots X_k,$$

in which the X<sup>i</sup> are each independent identically distributed (i.i.d.) random variables X<sup>i</sup> having the discrete distribution

$$X_i = \begin{cases} \frac{3}{2} & \text{with probability } \frac{1}{2}, \\ \\ \frac{1}{2} & \text{with probability } \frac{1}{2}. \end{cases}$$

We call this the 3x + 1 multiplicative random product (3x + 1 MRP) model.

This model does not include the choice of the starting value of the iteration, which would correspond to X0; the random variable Y<sup>k</sup> really models the ratio <sup>T</sup> (k) (X0) X<sup>0</sup> . They define for λ > 0 the λ-stopping time random variable

$$V_{\lambda}(\omega) := \inf\{k : Y_k \le \lambda\},\tag{3.1}$$

where ω = (X1, X2, X3, . . .) denotes a sequence of random variables as above. This random vector ω will model the effect of choosing a random starting value n = X<sup>0</sup> in iteration of the 3x + 1 map.

This stochastic model can be used to exactly describe the density of λ-stopping times, as follows. Let P[E] denote the probability of an event E.

Theorem 3.1 (λ-Stopping Time Density Formula) For the 3x + 1 function T(n) the natural density D(Sλ(k)) for integers having λ-stopping time at most k is given exactly by the formula

$$\mathbb{D}(S_{\lambda}(k)) = \mathbb{P}[V_{\lambda}(\omega) \le k], \tag{3.2}$$

in which V<sup>λ</sup> is the λ-stopping time random variable in the 3x + 1 multiplicative random product (MRP) model.

Proof. In 1985 Rawsthorne [\[32,](#page-64-4) Theorem 1] proved a weaker version of this result, with D(Sλ(k)) replaced by the lower asymptotic density D(Sλ(k)). The result, using natural density, is a special case of Borovkov and Pfeifer [\[10,](#page-63-4) Theorem 3].

It is natural to apply the 3x+1 MPR model with an initial condition added, which is a proxy for the expected behavior of the total stopping time. To do this we must allow variable λ (as a function of n), in a range of parameters where there is no rigorous proof that the model behavior agrees with that of iteration of the map T(n), namely for λ = α log n with various α > 1. What is missing is a result saying that it accurately matches the behavior of iteration of the 3x+1 map.

The behavior of the resulting probabilistic model is rigorously analyzable, as we discuss in the next subsection, cf. Theorem [3.2](#page-19-0) below.

# 3.2. Additive Random Walk Model and Total Stopping Times

The 3x + 1 iteration takes x<sup>0</sup> = n and x<sup>k</sup> = T (k) (n). In studying the iteration, it is often more convenient to use a logarithmic scale and set y<sup>k</sup> = log x<sup>k</sup> (natural logarithm) so that

$$y_k = \log x_k := \log T^{(k)}(n).$$

Then we have

<span id="page-18-0"></span>
$$y_{k+1} = \begin{cases} y_k + \log \frac{3}{2} + e_k & \text{if } x \equiv 1 \pmod{2}, \\ y_k + \log \frac{1}{2} & \text{if } x \equiv 0 \pmod{2}, \end{cases}$$
 (3.3)

with

<span id="page-18-1"></span>
$$e_k := \log\left(1 + \frac{1}{3x_k}\right). \tag{3.4}$$

Here e<sup>k</sup> is small as long as |xk| is large.

Theorem [2.1](#page-6-1) implies that if an integer is drawn at random from [1, 2 k ] then its k-truncated parity sequence will be uniformly distributed in {0, 1} k . In consequence, equations [\(3.3\)](#page-18-0) and [\(3.4\)](#page-18-1) show that the quantities log T (k) (n) (natural logarithm) can be modeled by a random walk starting at initial position  $y_0 = \log n$  and taking steps of size  $\log \frac{3}{2}$  if the parity value is odd, and  $\log \frac{1}{2}$  if it is even.

The MRP model considered before is converted to an additive model by making a logarithmic change of variable, taking new random variables  $W_k := \log X_k$ . The additive model considers the random variables  $Z_k$  which are a sum of random variables

$$Z_k := Z_0 + \log Y_k = Z_0 + W_1 + W_2 + \dots + W_k.$$

Here  $Z_0$  is a specified initial starting point, and  $Z_k$  is the result of a (biased) random walk, taking steps of size either  $\log \frac{3}{2}$  or  $\log \frac{1}{2}$  with equal probability. In terms of these variables, the  $\lambda$ -stopping time random variable above is

$$V_{\lambda}(\omega) = \inf\{k : Z_k - Z_0 \le \log \lambda\}.$$

We consider the approximation of this iteration process by the following stochastic model, which we term the 3x+1 Biased Random Walk Model (3x+1 BRW Model). For an integer  $n \ge 1$  it separately makes a random walk which takes steps of size  $\log \frac{1}{2}$  half the time and  $\log \frac{3}{2}$  half the time. We can write such a random variable as

$$\xi_k := -\log 2 + \delta_k \log 3$$
,

in which  $\delta_k$  are independent Bernoulli zero-one random variables. The random walk positions  $\{Z_k : k \geq 0\}$ , are then random variables having starting value  $Z_0 = \log n$ , and with

$$Z_k := Z_0 + \xi_1 + \xi_2 + \dots + \xi_k.$$

The  $Z_k$  define a biased random walk, whose expected drift  $\mu$  is given by

<span id="page-19-1"></span>
$$\mu := E[\xi_k)] = -\log 2 + \frac{1}{2}\log 3 = \frac{1}{2}\log\left(\frac{3}{4}\right) \approx -0.14384.$$
 (3.5)

The variance  $\sigma$  of each step is given by

$$\sigma := \text{Var}[\xi_k] = \frac{1}{2} \log 3 \approx 0.54930.$$

In the addive model we associate to a random walk a total stopping time random variable

$$S_{\infty}(n) := \min\{k > 0 : Z_k \le 0, \text{ given } Z_0 = \log n\},\$$

which detects when the walk first crosses 0 (this corresponds in the multiplicative model to reaching 1). The expected number of steps to reach a nonpositive value starting from  $Z_0 = \log n$  is

$$E[S_{\infty}(n)] = \frac{1}{|\mu|} \log a = \frac{1}{\frac{1}{2} \log(\frac{4}{3})} \log n \approx 6.95212 \log n.$$

<span id="page-19-0"></span>As noted in §2, Borovkov and Pfeifer [10] consider the multiplicative stochastic model obtained by exponentiation of the positions of the biased random walk above, from a given starting value  $X_0 = e^{n_0}$ . They conclude the following result [10, Theorem 5].

Theorem 3.2 (3X+1 BRW Gaussian Limit Distribution) In the Biased Random Walk Model, for each fixed n ≥ 2 define the normalized random variable

$$Z_{\infty}(n) := \frac{S_{\infty}(n) - \frac{1}{\mu} \log n}{\mu^{-\frac{3}{2}} \sigma \sqrt{\log n}},$$

which has cumulative distribution function Pn(x) := Prob[Z∞(n) < x]. Here µ = | 1 2 log <sup>3</sup> 4 |, and σ = 1 2 log 3. Then for each fixed real x, allowing n to vary, one has

$$P_n(x) := \operatorname{Prob}[Z_{\infty}(n) < x] \longrightarrow \Phi(x), \quad as \quad n \to \infty,$$

where Φ(x) = √ 1 2π R x −∞ e − <sup>1</sup> 2 t 2 dt is the cumulative distribution function of the standard normal distribution N(0, 1).

Borovkov and Pfeifer note further that the rate of convergence of the normalized distribution Pn(x) with fixed n to the limiting normal distribution as n → ∞ is uniform in x, but is quite slow. They assert that for all n ≥ 2 and all −∞ < x < ∞,

<span id="page-20-0"></span>
$$|P_n(x) - \Phi(x)| = O\left((\log n)^{-\frac{1}{2}}\right),$$
 (3.6)

where the implied constant in the O-symbol is absolute.

They also propose a better approximation to the distribution of the total stopping time of a random integer of size near n, reflecting the fact that it is nonnegative random variable. They assert that the rescaled variable

$$Y_{\infty}(n) := \frac{S_{\infty}(n)}{\log n}$$

should have a good second order approximation given by the nonnegative random variable Y˜ (n) having the distribution function

$$\Psi_n(x) = C_n \frac{\sqrt{\log n}}{\sigma} \int_0^x \frac{1}{\sqrt{2\pi t^3}} e^{-\frac{(\mu t - 1)^2 \log n}{2\sigma^2 t}} dt, \quad x > 0.$$

in which C<sup>n</sup> is a normalizing constant ([\[10,](#page-63-4) eqn. (25)]).

They view the random variable S∞(n) as providing a model for the total stopping time σ∞(n) of the 3x+1 function, where one compares the ensemble of values {σ∞(n) : x ≤ n ≤ c1x} with c<sup>1</sup> > 1 fixed with independent samples of values S∞(n). The result above (with error term O √ 1 log n ) predicts that for any > 0 the number of values that do not satisfy

$$\left(\frac{1}{\mu} - \frac{1}{(\log x)^{\frac{1}{2} - \epsilon}}\right) \log x \le \sigma_{\infty}(n) \le \left(\frac{1}{\mu} + \frac{1}{(\log x)^{\frac{1}{2} - \epsilon}}\right) \log x$$

is o(x), as x → ∞. They compare the distribution of Y˜ (n) with numerical data <sup>σ</sup>∞(n) log n for the 3x + 1 function for n ≈ 10<sup>6</sup> and find fairly good agreement.

Figure 3.2: Histograms for σ∞(x0)/ ln x<sup>0</sup> and its stochastic analog T(n)/ ln n with fitted density. Taken from Borovkov-Pfeifer [\[10\]](#page-63-4).

# <span id="page-22-0"></span>4. 3x + 1 Forward Iteration: Large Deviations and Extremal Trajectories

Lagarias and Weiss [\[23\]](#page-64-1) formulated and studied stochastic models which are intended to give predictions for the extremal behavior of iteration of the 3x + 1 map T(n).

# 4.1. 3X + 1 Repeated Random Walk Model

Lagarias and Weiss studied the following Repeated Random Walk Model (3x + 1 RRW Model). For each integer n ≥ 1, independently run a 3x + 1 biased random walk model trial with starting value Z0,n = log n. That is, generate an infinite sequence of independent random walks {Zk,n : k ≥ 0}, with one walk generated for each value of n. The model data is the countable set of random variables

$$\omega := \{ Z_{k,n} : n \ge 1, \ k \ge 0 \}, \tag{4.1}$$

in which the initial starting points Z0,n := log n are deterministic, and all other random variables stochastic. From this data, one can form random variables that are functions of ω, corresponding to the total stopping times and the maximum excursion values above.

The 3x + 1 RRW model is exactly analyzable, and makes predictions for the value of the scaled stopping time constant, and for the maximum excursion constant. A subtlety of the RRW model is the fact that there are exponentially many trials with inputs of a given length j, namely for those n with e <sup>j</sup> ≤ n < ej+1, which have initial condition j ≤ Z0,n < j + 1, so that the theory of large deviations becomes relevant to the analysis.

# 4.2. 3x + 1 RRW Model Prediction: Extremal Total Stopping Times

The 3x+ 1 RRW model can be used to produce statistics analogous to the scaled total stopping time γ∞(n) and the 3x + 1 scaled stopping time constant γ, cf. [\(2.9\)](#page-9-1) and [\(2.10\)](#page-9-2).

For a given trial ω it yields an infinite sequence of total stopping time random variables

$$S_{\infty}(\omega) := (S_{\infty}(1), S_{\infty}(2), S_{\infty}(3), \dots, S_{\infty}(n), \dots),$$

where S∞(n) is computed using the individual random walk Rn. Thus we can compute the scaled statistics <sup>S</sup>∞(n) log n for n ≥ 2, and set

$$\gamma(\omega) := \limsup_{n \to \infty} \frac{S_{\infty}(n)}{\log n}.$$

as a stochastic analogue of the quantity γ.

<span id="page-22-1"></span>The 3x + 1 RRW model has the following asymptotic limiting behavior for this statistic, given by Lagarias and Weiss [\[23,](#page-64-1) Theorem 2.1].

Theorem 4.1 (3x + 1 RRW Scaled Stopping Time Constant) For the 3x + 1 RRW model, with probability one the scaled stopping time

$$\gamma(\omega) := \limsup_{n \to \infty} \frac{S_{\infty}(n)}{\log n}$$

is finite and equals a constant

γRRW ≈ 41.677647,

which is the unique real number γ > 2 log <sup>4</sup> 3 −<sup>1</sup> ≈ 6.952 of the fixed point equation

$$\gamma \ g\left(\frac{1}{\gamma}\right) = 1. \tag{4.2}$$

Here the rate function g(a) is given by

$$g(a) := \sup_{\theta \in \mathbb{R}} (\theta a - \log M_{RRW}(\theta)), \qquad (4.3)$$

in which

<span id="page-23-2"></span>
$$M_{RRW}(\theta) := \frac{1}{2} \left( 2^{\theta} + \left( \frac{2}{3} \right)^{\theta} \right) \tag{4.4}$$

is a moment generating function associated to the random walk.

Lagarias and Weiss also obtain a density result on the number of n getting values close to the extremal constant, as follows ([\[23,](#page-64-1) Theorem 2.2]).

<span id="page-23-0"></span>Theorem 4.2 (3x + 1 RRW Scaled Stopping Time Distribution) For the 3x + 1 RRW model, and for any constant α satisfying

$$\left(\frac{1}{2}\log\frac{4}{3}\right)^{-1} < \alpha < \gamma_{RRW},\tag{4.5}$$

one has the bound

$$E\left[\left|\left\{n \le x : \frac{S_{\infty}(n)}{\log n} \ge \alpha\right\}\right|\right] \le \left(1 - \alpha g\left(\frac{1}{\alpha}\right)\right)^{-1} x^{1 - \alpha g(1/\alpha)}. \tag{4.6}$$

In the reverse direction, for any > 0 this expected value satisfies

$$E\left[\left|\left\{n \le x : \frac{S_{\infty}(n)}{\log n} \ge \alpha\right\}\right|\right] \ge x^{1-\alpha g(1/\alpha)-\epsilon}$$
(4.7)

for all sufficiently large x ≥ x0().

This theorem says that not only is there an upper bound γRRW on the asymptotic limiting value of the stopping ratio, but the set of n for which one gets a value above α becomes very sparse (in the logarithmic sense) as α approaches γRRW from below. Theorem [4.2](#page-23-0) is analogous to obtaining a multifractal spectrum for this problem. This result is well-suited for comparison with experimental data on 3x + 1 iterates.

<span id="page-23-1"></span>This analysis suggest the following prediction, which we state as a conjecture.

<span id="page-24-1"></span>Figure 4.3: Scaled trajectories of n<sup>k</sup> maximizing γ(n) for record values from Table [1](#page-10-0) (thin for 1 ≤ k ≤ 10; regular for 11 ≤ k ≤ 15; thick for 16 ≤ k ≤ 19), plotted against the predicted trajectory.

Conjecture 4.1 (3x + 1 Scaled Stopping Constant Conjecture) The 3x + 1 scaled stopping constant γ is finite and is given by

$$\gamma = \gamma_{RRW} \approx 41.677647. \tag{4.8}$$

The large deviations model does more than predict an extremal value, it also predicts that the numbers that approach the extremal value must have a trajectory of iterates whose graph have a specified shape, which is a linear function when properly scaled. In Figure [4.3](#page-24-1) we graph the set of scaled points

$$\left\{ \left( \frac{k}{\log n}, \frac{\log T^{(k)}(n)}{\log n} \right) : 0 \le k \le \sigma_{\infty}(n) \right\}.$$

The predicted large deviations extremal trajectory in this scaling has graph a straight line connecting the points (0, 1) and (γRRW , 0). Figure [4.3](#page-24-1) shows the scaled trajectories with starting seeds n<sup>k</sup> taken from Table [1,](#page-10-0) i.e. those with record values for γ∞(n). Compare to Lagarias and Weiss [\[23,](#page-64-1) Figure 3].

# <span id="page-24-0"></span>4.3. 3x + 1 RRW Model Prediction: Maximum Excursion Constant

For the 3x+1 RRW Stochastic Model, an appropriate statistic for a single trial that corresponds to the maximum excursion value is

$$t(n;\omega) := \sup(e^{Z_{k,n}} : k \ge 0).$$

The 3x + 1 RRW model behavior for extremal behavior of maximum excursions t(n; ω) is given in the following result [\[23,](#page-64-1) Theorem 2.3].

**Theorem 4.3** (3x + 1 RRW Maximum Excursion Constant) For the 3x + 1 RRW model, with probability one the quantities  $t(n, \omega)$  are finite for every  $n \ge 1$ . In addition, with probability one the random quantity

$$\rho(\omega) := \limsup_{n \to \infty} \frac{\log t(n; \omega)}{\log n} = \limsup_{n \to \infty} \left( \sup_{k \ge 0} \frac{Z_{k,n}}{\log n} \right)$$
(4.9)

equals the constant

$$\rho_{RRW} = 2. \tag{4.10}$$

Lagarias and Weiss also prove [23, Theorem 2.4] a result permitting a quantitative comparison with data.

**Theorem 4.4** (3x + 1 RRW Maximum Excursion Density Function) For the 3x + 1 RRW model, for any fixed  $0 < \alpha < 1$ , the expected value

$$E\left[\left|\left\{n \le x : \frac{\log t(n;\omega)}{\log n} \ge 2 - \alpha\right\}\right|\right] = x^{\alpha(1-o(1))},\tag{4.11}$$

as  $x \to \infty$ .

These theorems suggest formulating the following conjecture.

<span id="page-25-0"></span>Conjecture 4.2 The 3x + 1 maximum excursion constant  $\rho$  defined in (2.14) is finite and is given by

$$\rho = 2. \tag{4.12}$$

The large deviations model also makes a prediction on the graphs of the trajectories achieving maximum excursion, when plotted as the scaled data points

$$\left\{ \left( \frac{k}{\log n}, \frac{\log T^{(k)}(n)}{\log n} \right) : \ 0 \le k \le \sigma_{\infty}(n) \right\}.$$

It asserts that extremal large deviation trajectories should approximate two line segments, the first with vertices (0,1) to (7.645,2) and then from this vertex to (21.55,0). The slope of the first line segment is  $\frac{3}{4}\log 3 - \log 2 \approx 0.1308$  and that of the second line segment is  $(\frac{1}{2}\log\frac{3}{4})^{-1} \approx -0.1453$ . This prediction is shown as a dotted black line in Figure 4.4; it shows substantial agreement with the empirical evidence.

#### <span id="page-25-1"></span>4.4. 3x + 1 RRW Model: Critique

The 3x + 1 repeated random walk model has the feature that random walks for different n are independent. However the actual 3x + 1 map certainly has a great deal of dependency built in, due to the fact that trajectories coalesce under forward iteration. For example, trajectories of numbers 8n + 4 and 8n + 5 always coalesce after 3 iterations of T. After coalescence, the trajectories are completely correlated. In fact, the 3x + 1 Conjecture predicts that all trajectories of positive integers n reach the orbit  $\{1,2\}$  and then cycle, whence they all should coalesce into

<span id="page-26-1"></span>Figure 4.4: Scaled trajectories of seeds n from Table 3, plotted against the predicted trajectory. The trajectory of n = 27 is thin, while the others are thick.

exactly two classes, namely those that reach 1 in an odd number of iterations of T, and those that reach this orbit under an even number of iterations.

For this reason, it is not apparent a priori whether the prediction in Conjecture 4.1 above of the constant  $\gamma = \gamma_{RRW}$  is reasonable. Our faith in Conjecture 4.1 relies on the fact that first, the same prediction is made using a branching random walk model that incorporates dependency in the model, see Theorem 6.4 in §6, and second, on comparison with empirical data in Table 1.

#### <span id="page-26-0"></span>5. 3x + 1 Accelerated Forward Iteration : Brownian Motion

Now we consider the accelerated 3x + 1 function U. Recall that U is defined on odd integers, and removes all powers of 2 in one fell swoop. Iterates of the accelerated function U are of course equivalent (from the point of view of the main conjecture) to those of T, but there are some subtle differences which make studying both points of view appealing.

For an odd integer n, we let  $\mathfrak{o}(n)$  count the number of powers of 2 dividing 3n+1, so that

$$\mathfrak{o}(n) := \operatorname{ord}_2(3n+1). \tag{5.1}$$

Then the accelerated 3x + 1 function U is given by:

$$U(n) := \frac{3n+1}{2^{\mathfrak{o}(n)}}.\tag{5.2}$$

In analogy with the (truncated) parity sequence, cf. Definition 2.1, we make the following definition, giving a symbolic dynamics for the accelerated 3x + 1 map.

Definition 5.1 (i) For an odd integer n, define the o-sequence of n to be

$$V(n) := (\mathfrak{o}_1(n), \mathfrak{o}_2(n), \mathfrak{o}_3(n), \ldots)$$

$$(5.3)$$

where

$$\mathfrak{o}_k(n) := \mathfrak{o}(U^{(k)}(n)),$$

and U (k) (n) denotes the k-th iterate of U, as usual. This is an infinite vector of positive integers.

(ii) For k ≥ 1 the k-truncated o-sequence of n is:

$$V^{[k]}(n) := (\mathfrak{o}_1(n), \mathfrak{o}_2(n), \dots, \mathfrak{o}_k(n))$$
(5.4)

i.e. a vector giving the initial segment of k terms of V (n).

Definition 5.2 For an odd integer n and k ≥ 1, let the k-size sk(n) be the sum of the entries in V [k] (n), that is

$$\mathfrak{s}_k(n) := \mathfrak{o}_1(n) + \mathfrak{o}_2(n) + \cdots + \mathfrak{o}_k(n).$$

# 5.1. The Structure Theorem

Notice that U(n) is not only odd, but is also relatively prime to 3. Hence we lose no generality by restricting the domain for U from Z to the (more natural) set Π of positive integers prime to 2 and 3, i.e.

$$\Pi := \{ n \in \mathbb{Z} : \gcd(n, 6) = 1 \}. \tag{5.5}$$

Moreover, Π is the disjoint union of Π(1) and Π(5), where Π(ε) consists of positive integers congruent to ε (mod 6), ε = 1 or 5.

Definition 5.3 Given ε = 1 or 5, k ≥ 1, and a vector (o1, . . . , ok) of positive integers, let

$$\Sigma^{(\varepsilon)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)$$

be the set of all n ∈ Π(ε) with V [k] (n) = (o1, . . . , ok).

The result analogous to Theorem [2.1](#page-6-1) is given by Sinai [\[35\]](#page-64-7) and Kontorovich-Sinai [\[18\]](#page-63-1).

<span id="page-27-0"></span>Theorem 5.1 (Structure Theorem for o Symbolic Dynamics) Fix ε = 1 or 5, and let n ∈ Π(ε) . (i) The k-truncated o-sequence V [k] (n) of the first k iterates of the accelerated map U(n) is periodic in n. Its period is 6 · 2 s , where

$$\mathfrak{s} = \mathfrak{s}_k(n) = \mathfrak{o}_1(n) + \mathfrak{o}_2(n) + \cdots + \mathfrak{o}_k(n).$$

- (ii) For any k ≥ 1 and <sup>s</sup> ≥ k, each of the s−1 k−1 possible vectors (o1, · · · , ok) with o<sup>j</sup> ≥ 1 and o<sup>1</sup> + · · · + o<sup>k</sup> = s occurs exactly once as V [k] (n) for some n ∈ Π(ε) in the initial segment 1 ≤ n < 6 · 2 s .
  - (iii) The least element n<sup>0</sup> ∈ Σ (ε) (o1, . . . , ok) satisfies n<sup>0</sup> < 6 · 2 s ; moreover

$$\Sigma^{(\varepsilon)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k) = \left\{6 \cdot 2^{\mathfrak{s}} \cdot m + n_0\right\}_{m=0}^{\infty}.$$

**Proof.** This is proved as part one of the Structure Theorem in Kontorovich-Sinai [18]. Here (iii) follows immediately from (i) and (ii).

Again one easily shows that an integer n is uniquely determined by the  $\mathfrak{o}$ -sequence V(n) of its forward U-orbit.

Moreover, the following result shows that the image under the iterated map  $U^{(k)}$  of  $n \in \Sigma^{(\varepsilon)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)$  is also a nice arithmetic progression!

<span id="page-28-1"></span>**Theorem 5.2** (Iterated Structure Theorem) Fix  $\varepsilon = 1$  or 5,  $k \ge 1$ , a vector  $(\mathfrak{o}_1, \dots, \mathfrak{o}_k)$ , and let  $\mathfrak{s} = \mathfrak{o}_1 + \dots + \mathfrak{o}_k$ . Suppose  $1 \le n_0 < 6 \cdot 2^{\mathfrak{s}}$  is the least element of  $\Sigma^{(\varepsilon)}(\mathfrak{o}_1, \dots, \mathfrak{o}_k)$ . Then there is a  $\delta_k = 1$  or 5 and an  $r_k \in \{0, 1, 2, \dots, 3^k - 1\}$ , both depending only on  $\varepsilon$  and  $(\mathfrak{o}_1, \dots, \mathfrak{o}_k)$ , such that, for each positive integer m,

<span id="page-28-0"></span>
$$U^{(k)}(6 \cdot 2^{\mathfrak{s}} \cdot m + n_0) = 6(3^k \cdot m + r_k) + \delta_k. \tag{5.6}$$

Moreover,  $\delta_k$  is determined by the congruence

<span id="page-28-2"></span>
$$\delta_k \equiv 2^{\mathfrak{o}_k} \pmod{3}. \tag{5.7}$$

**Proof.** This is part two of the Structure Theorem in Kontorovich-Sinai [18]. Note that m is the same number on both sides of (5.6); this equation says that an arithmetic progression with common difference  $6 \cdot 2^{\mathfrak{s}}$  mapped under  $U^{(k)}$  to one with common difference  $6 \cdot 3^k$ .

#### 5.2. Probability Densities

We first tweak the notion of natural density defined in (2.6) on subsets of the natural numbers, by restricting to just elements of our domain  $\Pi$ . For a subset  $\Sigma \subset \Pi$ , let the  $\Pi$ -natural density be

$$\mathbb{D}_{\Pi}(\Sigma) := \lim_{t \to \infty} \frac{3}{t} \left| \left\{ n \in \Sigma : n \le t \right\} \right| = \lim_{t \to \infty} \frac{\left| \left\{ n \in \Sigma : n \le t \right\} \right|}{\left| \left\{ n \in \Pi : n \le t \right\} \right|},$$

provided that the limit exists. (The factor 3 appears because  $\Pi$  contains two residue classes modulo 6.)

For a vector  $(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)$ , let

$$\Sigma(\mathfrak{o}_1,\ldots,\mathfrak{o}_k):=\Sigma^{(1)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)\ \cup\ \Sigma^{(5)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k).$$

Recall that a random variable X is geometrically distributed with parameter  $0 < \rho < 1$  if

$$\mathbb{P}[X = m] = \rho^{m-1}(1 - \rho)$$
 for  $m = 1, 2, 3, ...$ 

**Theorem 5.3** (Geometric Distribution)

(1) The sets  $\Sigma(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)$  have a  $\Pi$ -natural density given by

<span id="page-29-0"></span>
$$\mathbb{D}_{\Pi}\left(\Sigma(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)\right) = 2^{-\mathfrak{s}} = 2^{-\mathfrak{o}_1} \cdot 2^{-\mathfrak{o}_2} \cdots 2^{-\mathfrak{o}_k}. \tag{5.8}$$

(2) This natural density matches the probability density of the distribution for independent geometrically distributed random variables  $(\mathfrak{p}_1,...,\mathfrak{p}_k)$  with parameter  $\rho = \frac{1}{2}$ , which have

$$\mu_{\mathfrak{o}} := \mathbb{E}[\mathfrak{p}_i] = 2, \quad and \quad \sigma_{\mathfrak{o}} := Var[\mathfrak{p}_i] = 2.$$

That is,

<span id="page-29-1"></span>
$$\mathbb{P}[(\mathfrak{p}_1 = \mathfrak{o}_1, \dots, \mathfrak{p}_k = \mathfrak{o}_k)] = \mathbb{D}_{\Pi} \left( \Sigma(\mathfrak{o}_1, \dots, \mathfrak{o}_k) \right). \tag{5.9}$$

**Proof.** (1) The existence of a natural density is automatic, since these sets are finite unions of arithmetic progressions. For  $\varepsilon = 1$  or 5, we easily compute from Theorem 5.1 that

$$\mathbb{D}_{\Pi}\left(\Sigma^{(\varepsilon)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)\right) = 3 \cdot \frac{1}{6 \cdot 2^{\mathfrak{o}_1 + \cdots + \mathfrak{o}_k}} = \frac{1}{2} \cdot 2^{-\mathfrak{s}},$$

and hence (5.8) follows.

(2) The identity (5.9) is immediate from independence and (5.8).

We now deduce the following result.

<span id="page-29-3"></span>**Theorem 5.4** (Central Limit Theorem) For the accelerated 3x + 1 map U, with symbolic iterates  $(\mathfrak{o}_1, \mathfrak{o}_2, \ldots)$ , the scaled ordinates satisfy

$$\lim_{k\to\infty} \mathbb{D}_{\Pi} \left[ n : \frac{\mathfrak{o}_1(n) + \dots + \mathfrak{o}_k(n) - \mu_{\mathfrak{o}}k}{\sqrt{\sigma_{\mathfrak{o}}k}} < a \right] = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^a e^{-u^2/2} du.$$

**Proof.** This follows immediately from the argument above and the Central Limit Theorem for geometrically distributed random variables.

Compare the above to Theorem 3.2. The rate of convergence is again quite slow (this feature is shared by Borovkov-Pfeifer; see (3.6)).

#### 5.3. Brownian Motion

Consider some starting value  $x_0 = n \in \Pi$ , denote its iterates by  $x_k := U^{(k)}(x_0)$ , and take logarithms  $y_k := \log x_k$ . As in (3.3), the multiplicative behavior of U is converted via logarithms to an additive behavior. Normalize the above by

<span id="page-29-2"></span>
$$\omega_k := \frac{y_k - y_0 - k \log(\frac{3}{4})}{\sqrt{2k} \log 2}.$$
 (5.10)

<span id="page-29-4"></span>Then we have the following scaling limits for "random" accelerated trajectories, chosen in the sense of density.

<span id="page-30-0"></span>Figure 5.5: A sample path of the 3x + 1 map. Here we took the starting value  $x_0 = 123\,456\,789\,135\,791\,113\,151\,719$ , computed 150 iterates of U, and plotted  $\omega_k$ .

**Theorem 5.5** (Geometric Brownian Motion Increments) Fix a partition of the interval [0,1] as  $0 = t_0 < t_1 < \cdots < t_r = 1$ . Given an integer k, set  $k_j = \lfloor t_j k \rfloor$ , with  $j = 1, \ldots, r$ . Then for any  $a_j < b_j$ ,

$$\mathbb{D}_{\Pi}\left[x_0: a_j < \omega_{k_j} - \omega_{k_{j-1}} < b_j, \text{ for all } j = 1, 2, \dots, r\right] \quad \to \quad \prod_{j=1}^r \left(\Phi(b_j) - \Phi(a_j)\right),$$

as  $k \to \infty$ , where recall that  $\Phi(a)$  is the cumulative distribution function for the standard normal distribution:

 $\Phi(a) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{a} e^{-u^2/2} du.$ 

**Proof.** This appears as Theorem 5 in Kontorovich-Sinai [18]. See Figure 5.5.

The interpretation of the above result is that the paths of the accelerated 3x + 1 map, when properly scaled, approach those of a geometric Brownian motion, that is, a stochastic process whose logarithm is a Brownian motion, or a Weiner process.

**Remark.** There are in fact **two** limits taken in the above theorem, whose order is highly non-interchangeable! The first limit is hidden inside the definition of density, that is, first we take the limit as  $x \to \infty$  of the set of all  $x_0 < x$  satisfying the given condition with the number k of iterates of U fixed, and only then do we let  $k \to \infty$ . If  $x_0$  were to be fixed and k allowed to grow, there would be nothing stochastic at all happening, since we believe the 3x+1 Conjecture!

**Remark.** The drift, as given in (5.10), is  $\log(\frac{3}{4}) \approx -0.28768$ . Compare this to (3.5), where the drift of the Biased Random Walk model is computed to be  $\frac{1}{2}\log(\frac{3}{4}) \approx -0.14384$ . While it is not surprising that the accelerated map U should have a more aggressive pull to the origin, it is curious that it is exactly twice as fast (on an exponential scale) as the 3x + 1 function T.

**Remark.** Given that the drift of the (logarithm of the) accelerated 3x + 1 function U is  $\mu = \log(\frac{3}{4})$ , one expects that the typical total stopping time of a seed n is roughly

$$\frac{1}{|\mu|}\log n \approx 3.476\log n.$$

#### 5.4. Entropy

**Definition 5.4** The entropy of a random variable X taking values in  $[M] := \{1, 2, \dots, M\}$  is given by

$$H := -\sum_{m=1}^{M} \mathbb{P}[X=m] \log \mathbb{P}[X=m].$$

The following facts are classical:

- (i) If X is distributed uniformly in [M] then  $H = \log M$ .
- (ii) The entropy H is maximized by the uniform distribution.

The first is an elementary exercise, while the second is proved easily using, e.g., Lagrange's multiplier method.

In light of Theorem 5.2, for any fixed  $k \ge 1$ , the value  $0 \le r_k \le 3^k - 1$  is a function of the values  $\varepsilon$  and  $(\mathfrak{o}_1, \ldots, \mathfrak{o}_k)$ , and hence has a natural density. For a fixed  $\mathfrak{r} \in [0, 3^k - 1]$  we write

$$\mathbb{D}_{\Pi}[x_0:r_k(x_0)=\mathfrak{r}] \qquad \text{to mean} \qquad \sum_{\substack{(\mathfrak{o}_1,\ldots,\mathfrak{o}_k),\ \varepsilon\in\{1,5\}\\r_k(\varepsilon,\mathfrak{o}_1,\ldots,\mathfrak{o}_k)=\mathfrak{r}}} \mathbb{D}_{\Pi}[\Sigma^{(\varepsilon)}(\mathfrak{o}_1,\ldots,\mathfrak{o}_k)].$$

One might hope that  $r_k$  (which is a deterministic function but can be thought of as a "random variable") is close to being uniformly distributed in  $\{0, 1, \ldots, 3^k - 1\}$ ; then one could attempt to "bootstrap" iterations of U to one-another to have better quantitative control on various asymptotic densities with k not too large. Were this to be the case, the entropy (defined for this using  $\mathbb{D}_{\Pi}$  in place of  $\mathbb{P}$ ) would be  $\log 3^k = k \log 3$ .

**Theorem 5.6** (Entropy of  $r_k$ ) There is some constant c > 0 such that the entropy H of  $r_k$  satisfies:

$$H \ge k \log 3 - c \log k$$
.

**Proof.** This statement is Theorem 5.1 in Sinai [35].

The function  $r_k$  in Theorem 5.2 is accompanied by the residue class  $\delta_k \in \{1, 5\}$ , which satisfies, cf. (5.7),

$$\delta_k \equiv 2^{\mathfrak{o}_k} \pmod{3}$$
.

It follows immediately from the fact that  $\mathfrak{o}_k$  is geometrically distributed with parameter 1/2, that

$$\mathbb{D}_{\Pi}[x_0 : \delta_k(x_0) = 1] = \mathbb{D}_{\Pi}[x_0 : \mathfrak{o}_k \text{ is even }] = \frac{1}{3},$$

and hence of course,  $\mathbb{D}_{\Pi}[x_0:\delta_k(x_0)=5]=\frac{2}{3}$ .

Moreover, if  $r_k$  is uniformly distributed, then so are the digits  $h_k(j) \in \{0, 1, 2\}$  in its 3-adic expansion:

$$r_k = h_k(k-1) \cdot 3^{k-1} + h_k(k-2) \cdot 3^{k-2} + \dots + h_k(1) \cdot 3 + h_k(0).$$

Note that only the first few leading digits  $h_k(k-1), h_k(k-2), \dots, h_k(k-t)$  are needed to specify that location of  $r_k/3^k$ , to within an error of  $1/3^t$ .

**Theorem 5.7** (Joint Uniform Distribution) The joint distributions of  $(r_k/3^k, \delta_k)$  converge weakly to the uniform distribution, that is, for any fixed  $t \geq 1$  and  $\mathfrak{h}_1, \ldots, \mathfrak{h}_t \in \{0, 1, 2\}$ , as  $k \to \infty$ ,

$$\mathbb{D}_{\Pi}[x_0: h_k(k-1) = \mathfrak{h}_1, h_k(k-2) = \mathfrak{h}_2, \dots, h_k(k-t) = \mathfrak{h}_t, \delta_k(x_0) = 1] \to \frac{1}{3^t} \cdot \frac{1}{3},$$

and

$$\mathbb{D}_{\Pi}[x_0: h_k(k-1) = \mathfrak{h}_1, h_k(k-2) = \mathfrak{h}_2, \dots, h_k(k-t) = \mathfrak{h}_t, \delta_k(x_0) = 5] \to \frac{1}{3^t} \cdot \frac{2}{3}.$$

**Proof.** This appears as Theorem 1 in Sinai [36]. See also [37].

#### <span id="page-32-0"></span>**6.** 3x + 1 Backwards Iteration: 3x + 1 Trees

One can also model backwards iteration of the 3x + 1 map T(x).

Backwards iteration is described by a tree of inverse iterates, and there are either one or two inverse iterates. Here

$$T^{(-1)}(n) = \begin{cases} \{2n\} & \text{if } n \equiv 0, 1 \pmod{3}, \\ \{2n, \frac{2n-1}{3}\} & \text{if } n \equiv 2 \pmod{3}. \end{cases}$$

Starting from a root node labelled a we can grow an infinite tree  $\mathcal{T}(a)$  of all the inverse iterates of a. Each node in the tree is labelled by its associated 3x+1 function value. To a node labelled n we add either one or two (directed) edges from the elements of  $T^{-1}(n)$  to n, and we label these two edges by the value of this element.

#### 6.1. Pruned 3x + 1 Trees

Next we note that any  $a \equiv 0 \pmod{3}$  has exactly one inverse iterate, which itself is  $0 \pmod{3}$ . Thus if  $a \equiv 0 \pmod{3}$  the set of inverse iterates forms a single branch that never divides. However if  $a \not\equiv 0 \pmod{3}$  then the tree grows exponentially in size. It is convenient therefore to restrict to numbers  $a \not\equiv 0 \pmod{3}$  and furthermore to prune such a tree to remove all nodes

 $n \equiv 0 \pmod{3}$ . This produces an (infinite depth) pruned tree  $\mathcal{T}^*(a)$  which is described by inverse iterates of the modified map

$$\tilde{T}^{(-1)}(n) = \begin{cases}
\{2n\} & \text{if } n \equiv 1, 4, 5 \text{ or } 7 \pmod{9}, \\
\{2n, \frac{2n-1}{3}\} & \text{if } n \equiv 2 \text{ or } 8 \pmod{9},
\end{cases}$$
(6.1)

applied starting with root node labelled  $n_0 := a$ . The pruning operation is depicted in Figure 6.6, with root node assigned depth 0.

<span id="page-33-0"></span>Figure 6.6: 3x + 1 trees  $\mathcal{T}_k(a)$  and "pruned" 3x + 1 tree  $\mathcal{T}_k^*(a)$ , with k = 4.

We obtain a reduced tree  $\overline{\mathcal{T}}^*(a)$  obtained by labelling each node with the (mod 2) residue class of the 3x + 1 value assigned to that node. (One may also think of this as labelling the directed edge leaving this node, with the exception of the root node.)

We let  $\mathcal{T}_k^*(a)$  denote the pruned tree with root node  $n_0 = a$ , cut off at depth k, and we let  $\overline{\mathcal{T}}_k^*(a)$  denote the same tree, keeping only the node labels (mod 2), for all nodes except the root node, where no data is kept. Let  $N^*(k;a)$  count the number of depth k leaves in this tree. Then we have

$$N^*(k,a) := |\{n : n \not\equiv 0 \pmod{3} \text{ and } T^{(k)}(n) = a\}|.$$
(6.2)

We have  $N^*(k,a) \leq 2^k$  as a consequence of the fact that each 3x + 1 tree has at most two upward branches at each node.

The following result gives information on the sizes of depth k trees over all possible tree types ([23, Theorem 3.1]).

#### <span id="page-33-1"></span>**Theorem 6.1** (Structure of Pruned 3x + 1 Trees)

(1) For  $k \ge 1$  and  $a \not\equiv 0 \pmod{3}$ , the structure of the pruned level k tree  $\overline{\mathcal{T}}_k^*(a)$ , and hence the number  $N^*(k,a)$ , is completely determined by  $a \pmod{3^{k+1}}$ .

(2) There are 2 · 3 k residue classes a (mod 3k+1) with a 6≡ 0 (mod 3). For these

$$\sum_{\substack{a \pmod{3^{k+1}} \\ m \not\equiv 0 \pmod{3}}} N^*(k, a) = 2 \cdot 4^k. \tag{6.3}$$

It follows that if a residue class a (mod 3k+1) with a 6≡ 0(mod 3) is picked with the uniform distribution, the expected number of leaves in the random tree T ∗ k (a) is exactly 4 3 k .

We now consider the complete set of numbers having total stopping time k. Set

$$N_k := |\{n : \sigma_{\infty}(n) = k\}|.$$
 (6.4)

Recall from §[2.5](#page-13-0) that N<sup>k</sup> = Nk(1), where Nk(a) counts the number of integers that iterate to a after exactly k iterations of the 3x + 1 map T. We defined there the 3x + 1 tree growth constants

$$\delta_3(a) := \limsup_{k \to \infty} \frac{1}{k} \log N_k(a).$$

Theorem [6.1](#page-33-1) suggests the following conjecture for these tree growth constants, made by Lagarias and Weiss [\[23\]](#page-64-1).

<span id="page-34-0"></span>Conjecture 6.1 For each a 6≡ 0 (mod 3), the 3x + 1 tree growth constant δ3(a) is given by

$$\delta_3(a) = \log\left(\frac{4}{3}\right). \tag{6.5}$$

Applegate and Lagarias [\[2\]](#page-62-0) determined by computer the maximal and minimal number of leaves in 3x + 1 trees of depth k for k ≥ 30. The maximal and minimal number of leaves in such trees at level k is given by

$$N_k^+ := \max\{N_k^*(a) : a \pmod{3^{k+1}} \text{ with } a \not\equiv 0 \pmod{3}\}.$$

and

$$N_k^- = \min\{N_k^*(a): \ a \ (\text{mod} \ 3^{k+1}) \ \text{with} \ a \not\equiv 0 \ (\text{mod} \ 3)\},$$

respectively. Figure [6.7](#page-35-0) pictures maximal and minimal trees for depth k = 5. (Circled nodes indicate an omitted inverse iterate under T −1 that is ≡ 0 (mod 3).)

The data on these counts N±(k) was presented already in §[2.5,](#page-13-0) cf. Table [4.](#page-15-0) Based on this data, Applegate and Lagarias [\[4,](#page-62-1) Conjecture C] formulated the following strengthened conjecture, which implies Conjecture [6.1.](#page-34-0)

Conjecture 6.2 The maximal and minimal number of leaves of 3x+1 trees satisfy, as k → ∞,

$$N_k^- = \left(\frac{3}{4}\right)^{k+o(k)} \tag{6.6}$$

$$N_k^+ = \left(\frac{3}{4}\right)^{k+o(k)}. (6.7)$$

<span id="page-35-0"></span>Figure 6.7: Maximal and Minimal depth 5 pruned 3x + 1 Trees

#### **6.2.** 3x + 1 Backwards Stochastic Models: Branching Random Walks

Lagarias and Weiss [23] formulated stochastic models for the growth of 3x + 1 trees that were multi-type branching processes. Such models grow a random tree, with nodes marked as several different kinds of individuals. In this case the number of nodes of each type at each depth k (also called generation k) can be viewed as the output of the branching process. The particular branching processes they used are multi-type Galton-Watson processes.

Lagarias and Weiss also modeled the size of preimages of elements in a (pruned) 3x + 1 tree. This size is specified by a real number attached to each node. Branching process models which attach to each node in the tree a real number giving the position of those individuals on a line, according to some (possibly random) rule, are models called multi-type branching random walks. Here the location of the individuals on the line give the random walk aspect; offspring nodes at level k are shifted in position from their parent ancestor at level k-1 by a point process. The process starts with a root node giving a single progenitor at level 0 (generation 0).

Lagarias and Weiss defined a hierarchy of branching random walk models, which they denoted  $\mathcal{B}[3^j]$ , for each  $j \geq 0$ . These branching random walk models, having several kinds of individuals, model the backwards iteration viewed (mod  $3^j$ ). The model for j = 0 is simpler than the other models.

3x + 1 Branching Random walk  $\mathcal{B}[3^0]$ . There is one type of individual. With probability  $\frac{2}{3}$  an individual has a single offspring located at a position shifted by  $\log 2$  on the line from its progenitor, and with probability  $\frac{1}{3}$  it has two offspring located at positions shifted  $\log 2$  and  $\log \frac{2}{3}$  on the line from their progenitor. If the progenitor is in generation (or depth) k-1, the offspring are in generation k. The tree is grown from a single individual at generation 0, with specified location  $\log a$ .

The more general models for  $j \geq 1$  are given as follows.

3x+1 Branching Random walk  $\mathcal{B}[3^j], (j \geq 1)$ . There are  $p=2\cdot 3^{j-1}$  types of individuals, indexed by residue classes  $a\pmod{3^j}$  with  $a\not\equiv 0\pmod{3}$ . The distribution of offspring of an individual of type  $a\pmod{3^j}$ , at any given depth k in the branching, is determined as follows: Regard  $a\pmod{3^j}$  labelling a node at depth d-1. Regard it as being, with probability  $\frac{1}{3}$  each, one of the three possible residue classes  $\tilde{a}\pmod{3^{j+1}}$  consistent with it. The tree (of depth 1) with  $\tilde{a}$  as root node, given by  $(T^*)^{-1}(\tilde{a})$  has either one or two progeny, at depth 1 and their node labels are well-defined classes  $(\text{mod } 3^j)$ , either  $2\tilde{a}$  or, if it legally occurs,  $\frac{2\tilde{a}-1}{3}\pmod{3^j}$ . The branching random walk then produces an individual of type  $2\tilde{a}$  at generation k+1 whose position is additively shifted by  $\log 2$  from that of the generation k progenitor node, plus, if legal, another labelled  $\frac{2\tilde{a}-1}{3}$ , which is shifted in position by  $\log(\frac{2}{3})$  on the line from that of the generation k-node. The tree is grown from a single individual at depth 0, with specified type and location  $\log a$ .

In these models, the behavior of the random walk part of the model can be completely reconstructed from knowing the type of each node. This is a very special property of these branching random walk models, which does not hold for general branching random walks.

In such models, one may think of the nodes as representing individuals, with individuals at level k being children of a particular individual at level k-1; the random walk aspect indicates position in space of these individuals.

Let  $\omega$  denote a single realization of such a branching random walk  $\mathcal{B}[3^j]$  which starts from a single individual  $\omega_{0,1}$  of type 1 (mod  $3^j$ ) at depth 0, with initial position labeled  $\log a$ . Here  $\omega$  describes a particular infinite tree. We let  $N_k(\omega)$  denote the number of individuals at level k of the tree. We let  $S(\omega_k, j)$  denote the position of the j-th individual at level k in the tree, for  $1 \leq j \leq N_k(\omega)$ .

These models are all supercritical branching processes in the following very strong sense. In every random realization  $\omega$ , the number of nodes at level d grows exponentially in d, and there are no extinction events.

Lagarias and Weiss [23] observed that the predictions of these models stabilized for all  $j \ge 1$ , as far as the behavior of asymptotic statistics related to 3x + 1 trees is concerned. This is illustrated in the following theorems.

#### **6.3.** 3x + 1 Backwards Model Prediction: Tree Sizes

Concerning the number of nodes  $N_k(\omega)$  in a realized tree at depth k, Lagarias and Weiss proved the following result [23, Corollary 3.1].

<span id="page-36-0"></span>**Theorem 6.2** (3x + 1 Stochastic Tree Size) For all  $j \ge 0$ , a realization  $\omega$  of a tree grown in the 3x + 1 branching random walk model  $\mathcal{B}[3^j]$  has

$$\lim_{k \to \infty} \frac{1}{k} (\log N_k(\omega)) = \log \left(\frac{4}{3}\right), \quad \text{for almost every } \omega.$$
 (6.8)

This result only uses the Galton-Watson structure built into the process B[3<sup>j</sup> ]. Its prediction is consistent with the rigourous results on average tree size for pruned 3x + 1 trees given in Theorem [6.1,](#page-33-1) and it also supports Conjecture [6.1.](#page-34-0)

# 6.4. 3x + 1 Backwards Model Prediction: Extremal Total Stopping Times

Next, as a statistic that corresponds to an extremal trajectory, consider the first birth in generation k, which is the leftmost individual on the line at depth k in the branching random walk. Denote the location of this individual by L ∗ k (ω), for a given realization ω of the random walk. Lagarias and Weiss [\[23,](#page-64-1) Theorem 3.4] proved the following result.

<span id="page-37-1"></span>Theorem 6.3 (Asymptotic First Birth Location) For any 3x+1 branching random walk model B[3<sup>j</sup> ] with j ≥ 2, there is a constant βBP such that for all j ≥ 0, the branching random walk B[3<sup>j</sup> ] has asymptotic first birth (leftmost birth)

$$\lim_{k \to \infty} L_k^*(\omega) = \beta_{BP} \quad \text{for almost every } \omega. \tag{6.9}$$

This constant βBP ≈ 0.02399 is determined uniquely by the properties that it is the unique β > 0 that satisfies

$$\tilde{g}(\beta) = 0 \tag{6.10}$$

where

$$\tilde{g}(a) := -\sup_{\theta \le 0} \left( a\theta - \log M_{BP}(\theta) \right). \tag{6.11}$$

Here MBP (θ) is the branching process moment generating function

<span id="page-37-2"></span>
$$M_{BP}(\theta) := 2^{\theta} + \frac{1}{3} (\frac{2}{3})^{\theta}.$$
 (6.12)

Since the first birth individual at depth k corresponds to taking k iterations to reach the root node, we can define a branching process scaled stopping limit γBP (ω). This is the BP model's prediction for the scaled stopping constant γ from [\(2.10\)](#page-9-2), defined by

$$\gamma_{BP}(\omega) := \limsup_{k \to \infty} \frac{k}{L_k^*(\omega)}.$$

Theorem [6.3](#page-37-1) implies that this value is constant (almost surely independent of ω), and takes the value

$$\gamma_{BP} = (\beta_{BP})^{-1}. (6.13)$$

Note that since βBP ≈ 0.02399, we have 1/βBP ≈ 41.7. At this point we have two completely different predictions for the scaled stopping constant γ, one from the RRW model (cf. Theorem [4.1\)](#page-22-1) which approximates forward iterations, and another from the BP models which estimate backwards iterations. Applegate and Lagarias then prove [\[23,](#page-64-1) Theorem 4.1] the following striking identity.

<span id="page-37-0"></span>Theorem 6.4 (3x + 1 Random Walk-Branching Random Walk Duality) The 3x + 1 repeated random walk (RRW) stochastic model scaled stopping time limit γRRW and the 3x+ 1 branching random walk (BP) model B[3<sup>j</sup> ] with j ≥ 0, scaled stopping time limit γBP are identical! I.e.,

$$\gamma_{RRW} = \gamma_{BP}.\tag{6.14}$$

Proof. This is a consequence [\[23\]](#page-64-1) of an identity relating the moment generating functions associated to the two models, which is MBP (θ) = MRRW (θ + 1); compare [\(4.4\)](#page-23-2) and [\(6.12\)](#page-37-2).

Remark. Recall the critique of the RRW model given in §[4.4,](#page-25-1) that various trajectories coalesce in their forward iterates. But the BP models, by their tree construction, completely take into account the dependence caused by coalescing trajectories! Since both models predict the same exact value for γ, it appears the critique has been thwarted off.

# <span id="page-38-1"></span>6.5. 3x + 1 Backwards Model Prediction: Total Preimage Counts

We next consider what the branching process models have to say about the number of integers below x that eventually iterate to a given integer a.

The following result gives, for the simplest branching random walk model, an almost sure asymptotic of the number of inverse iterates of size below a given bound ([\[23,](#page-64-1) Theorem 4.2]).

Theorem 6.5 (Stochastic Inverse Iterate Counts) For a realization ω of the branching random walk B[1], let I ∗ (t; ω) count the number of progeny located at positions S(ωk,j ) ≤ x, i.e.

$$I^*(x;\omega) := \#\{\omega_{k,j} : S(\omega_{k,j}) \le x, \text{for any } k \ge 1, \ 1 \le j \le N_k(\omega)\}.$$
 (6.15)

Then the asymptotic estimate

$$I^*(x;\omega) = x^{1+o(1)} \quad as \quad x \to \infty \tag{6.16}$$

holds almost surely.

The model statistic I ∗ (x; ω) functions as a proxy for the function πa(x), where log a gives the position of the root node of the branching random walk. This result is the stochastic analogue of Conjecture [2.1](#page-16-1) about the 3x + 1 growth exponent.

# <span id="page-38-0"></span>7. The 5x + 1 Function: Symbolic Dynamics and Orbit Statistics

We now turn for comparison to the 5x + 1 iteration. Some features of the dynamics of this iteration are similar to that of the 3x+ 1 problem, and some are different. Here the dynamics of iteration in the long run are expected to be quite different globally from the 3x+1 problem; most trajectories are expected to diverge. In this section we formulate several orbit statistics for this map, some the same as for the 3x+1 map, and some changed. We review basic results on them.

# 7.1. 5x + 1 Forward Iteration: Symbolic Dynamics

The basic features of the 5x + 1 problem are similar to the 3x + 1 problem. We introduce the parity sequence

$$S_5(n) := (n \pmod{2}, T_5(n) \pmod{2}, T_5^{(2)}(n) \pmod{2}, \dots).$$
(7.1)

<span id="page-38-2"></span>The symbolic dynamics is similar to the 3x+ 1 map: all finite initial symbol sequences of length k occur, each one for a single residue class (mod 2<sup>k</sup> ).

**Theorem 7.1** (5x + 1 Parity Sequence Symbolic Dynamics) The k-truncated parity sequence  $S_5^{[k]}(n)$  of the first k iterates of the 5x + 1 map T(x) is periodic in n with period  $2^k$ . Each of the  $2^k$  possible 0-1 vectors occurs exactly once in the initial segment  $1 \le n \le 2^k$ .

**Proof.** The proof of this result exactly parallels that of Theorem 2.1.

As before, the parity sequence of an orbit of  $x_0$  uniquely determines  $x_0$ .

Analysis of this recursion, assuming even and odd iterates are equally likely, as prescribed by Theorem 7.1, we find the logarithms of iterates grow in size on the average.

# 7.2. 5x + 1 Forward Iteration: $\lambda^+$ - Stopping Times

Most 5x + 1 iteration sequences grow on average, rather than shrinking on average. An appropriate notion of stopping time for this situation is as follows.

**Definition 7.1** For fixed  $\lambda \geq 1$ , the  $\lambda^+$ -stopping time  $\sigma_{\lambda}^+(n)$  of a map  $T_5: \mathbb{Z} \to \mathbb{Z}$  for input n is the minimal value of  $k \geq 0$  such that  $T_5^{(k)} n > \lambda n$ , e.g.

$$\sigma_{\lambda}^{+}(n) := \inf\{k \ge 0 : \frac{T_5^{(k)}(n)}{n} > \lambda\}.$$
 (7.2)

If no such value k exists, we set  $\sigma_{\lambda}^{+}(n) = +\infty$ .

One now has the following result, which parallels Theorem 2.2 for the 3x + 1 map, except that here iterates grow in size rather than shrink in size.

<span id="page-39-0"></span>**Theorem 7.2** ( $\lambda^+$ -Stopping Time Natural Density)

- (i) For the 5x + 1 map  $T_5(n)$ , and fixed  $\lambda \geq 1$  and  $k \geq 1$ , the set  $S_{\lambda}^+(k)$  of integers having  $\lambda^+$ -stopping time at most k has a well-defined natural density  $\mathbb{D}(S_{\lambda}^+(k))$ .
  - (ii) This natural density satisfies

$$\lim_{k \to \infty} \mathbb{D}(S_{\lambda}^{+}(k)) = 1. \tag{7.3}$$

In particular, the set of numbers with finite  $\lambda^+$ -stopping time has natural density 1.

**Proof.** Claim (i) follows using the Parity Sequence Theorem 7.1. Here the set is a finite union of arithmetic progressions (mod  $2^k$ ), except a finite number of initial elements may be omitted from each such progression.

The result (ii) can be established by a similar argument to that used for the 3x + 1 problem in Theorem 2.2.

Here we note a surprise: there are infinitely many exceptional integers n that have  $\lambda^+$ -stopping time equal to  $+\infty$ ! This occurs because the 5x+1 problem has a periodic orbit  $\{1,3,8,4,2\}$ , and infinitely many positive seeds  $n_0$  eventually enter this orbit, e.g.  $n_0 = \frac{2^{4k}-1}{5}$  for any  $k \geq 2$ . All of these integers have  $\sigma_{\lambda}^+(n_0) = +\infty$ . Nevertheless Theorem 7.2 asserts that such integers have natural density zero.

#### 7.3. 5x + 1 Stopping Time Statistics: Total Stopping Times

The 5x + 1 problem has a finite orbit containing 1, and we may define total stopping time as for the 3x + 1 function.

**Definition 7.2** For  $n \ge 1$  the total stopping time  $\sigma_{\infty}(n; T_5)$  of the 5x + 1 function is given by

$$\sigma_{\infty}(n; T_5) := \inf\{k \ge 1 : T_5^{(k)}(n) = 1\}. \tag{7.4}$$

We set  $\sigma_{\infty}(n; T_5) = +\infty$  if no finite k has this property.

Here we expect that the vast majority of positive n will belong to divergent trajectories, and only a small minority of n have a well-defined finite value  $\sigma_{\infty}(n; T_5) < \infty$ . It is an open problem to prove that even a single trajectory (such as that emanating from the starting seed  $n_0 = 7$ ) is divergent!

The best we can currently show unconditionally is a lower bound on the size of the extremal total stopping time that grows proportionally to  $\log n$ .

**Theorem 7.3** (Lower Bound for 5x + 1 Total Stopping Times) There are infinitely many n whose total stopping time satisfies

$$\sigma_{\infty}(n, T_5) \ge \left(\frac{\log 2 + \log 5}{(\log 2)^2}\right) \log n \approx 4.79253 \log n. \tag{7.5}$$

**Proof.** The Parity Sequence Theorem 6.2 implies there is at least one odd number  $n_k$  with  $1 \le n_k < 2^k$  whose first k-1 iterates are also odd, so that  $T_5^{(k)}(n_k) \ge (\frac{5}{2})^k n_k$ . Since a single step can divide by at most 2, we necessarily have (using  $\log n_k \le k \log 2$ ),

$$\frac{\sigma_{\infty}(n_k, T_5)}{\log n_k} \ge \frac{k}{\log n_k} + \left(\frac{k \log \frac{5}{2} + \log n_k}{\log 2}\right) \frac{1}{\log n_k} \ge \frac{2}{\log 2} + \frac{\log \frac{5}{2}}{(\log 2)^2} \approx 4.79253.$$

We do not know if these numbers  $n_k$  have a finite total stopping time.

The methods of Applegate and Lagarias [4] for 3x + 1 trees can potentially be applied to this problem, to further improve this lower bound, and to establish it for numbers n having a finite total stopping time.

An interesting challenge is whether one can show for each c > 0 that only a density zero set of n have  $\frac{\sigma_{\infty}(n;T_5)}{\log n} < c$ . A stochastic model in §8.9 predicts that all but finitely many trajectories having  $\sigma_{\infty}(n) > 85 \log n$  will necessarily have  $\sigma_{\infty}(n) = +\infty$ , so establishing this for c = 85 would be consistent with the prediction that only a density zero set of n have 1 in their forward orbit under  $T_5$ .

#### 7.4. 5x + 1 Size Statistics: Minimum Excursion Values

In the topsy-turvy world of the 5x + 1 problem, since most trajectories get large, our substitute for the maximum excursion constant is the following reversed notion.

**Definition 7.3** For an integer n the minimal excursion value  $t^-(n)$  of the 5x + 1 function is given by

$$t^{-}(n) := \inf\{|T_5^{(k)}(n)| : k \ge 0\}. \tag{7.6}$$

We have  $t^{-}(0) = 0$ , while infinitely many n will have minimum excursion value equal to 1.

**Definition 7.4** For  $n \ge 1$  the minimal excursion constant  $\rho_5^-(n)$  of the 5x + 1 function is given by

$$\rho_5^-(n) := \liminf_{n \to \infty} \frac{\log t^-(n)}{\log n}. \tag{7.7}$$

We now immediately have the following result.

<span id="page-41-0"></span>**Theorem 7.4** The 5x + 1 minimum excursion constant is given by

$$\rho_5^- = 0. (7.8)$$

**Proof.** The inverse orbit of n=1 for  $T_5$  contains  $\{2^j: j \geq 1\}$ , whence  $t^-(2^j)=1$ .

We state this easy result as a theorem, because it has the remarkable feature, among all the constants associated to these 3x + 1 and 5x + 1 maps, of being unconditionally proved! It also has the interesting feature that the stochastic models below make an incorrect prediction in this case, cf. Theorem 8.4.

#### 7.5. 5x + 1 Count Statistics: 5x + 1 Tree Sizes

In considering backwards iteration of the 5x + 1 function, we can ask: given an integer a how many numbers n iterate forward to a after exactly k iterations, that is,  $T_5^{(k)}(n) = a$ ?

The set of backwards iterates of a given number a can again be pictured as a tree; we call these 5x + 1 trees. Now  $N_k(a)$  counts the number of leaves at depth k of the tree with root node a, and  $N_k^*$  counts the number of leaves in a pruned 5x + 1 tree, which is one from which all nodes with label  $n \equiv 0 \pmod{5}$  have been removed. The definitions are as follows.

**Definition 7.5** (1) Let  $N_k(a; T_5)$  count the number of integers that forward iterate under the 5x + 1 map  $T_5(n)$  to a after exactly k iterations, i.e.

$$N_k(a; T_5) := |\{n : T_5^{(k)}(n) = a\}|.$$
 (7.9)

(2) Let  $N_k^*(a; T_5)$  count the number of integers not divisible by 5 that forward iterate under the 5x + 1 map  $T_5(n)$  to a after exactly k iterations, i.e.

$$N_k^*(a; T_5) := |\{n : T_5^{(k)}(n) = a, \ n \not\equiv 0 \pmod{5}\}|. \tag{7.10}$$

The case a = 1 is of particular interest, since the quantities then count integers that iterate to 1, and in this case we let

$$N_{k,5} := N_k(1; T_5), \qquad N_{k,5}^* := N_k^*(1; T_5).$$

Definition 7.6 (1) For a given a the 5x + 1 tree growth constant δ5(a) for a is given by

$$\delta_5(a) := \limsup_{k \to \infty} \frac{1}{k} \left( \log N_k(a; T_5) \right). \tag{7.11}$$

(2) The 5x + 1 tree growth constant δ<sup>5</sup> = δ5(1).

The constant δ5(a) exists and is finite, as follows from the same upper bound as in [\(2.17\)](#page-14-0).

The following result gives information on the sizes of depth k pruned 5x + 1 trees over all possible tree types.

#### <span id="page-42-0"></span>Theorem 7.5 (Structure of Pruned 5x + 1 Trees)

- (1) For k ≥ 1 and a 6≡ 0(mod 5), the structure of the pruned level k tree T ∗ k (a), and hence the number N<sup>∗</sup> k (a; T5), is completely determined by a (mod 5k+1).
  - (2) There are 4 · 5 k residue classes a (mod 5k+1) with a 6≡ 0 (mod 5). For these

$$\sum_{\substack{a \pmod{5^{k+1}}\\ a \not\equiv 0 \pmod{5}}} N_k^*(a; T_5) = 4 \cdot 6^k. \tag{7.12}$$

It follows that if a residue class a (mod 5k+1) with a 6≡ 0(mod 5) is picked with the uniform distribution, the expected number of leaves in the random tree T ∗ k (a) is exactly 6 5 k .

Proof. This result is shown by a method exactly similar to the 3x+ 1 tree case ([\[23,](#page-64-1) Theorem 3.1]). We omit details.

Theorem [7.5](#page-42-0) suggests the following conjecture.

Conjecture 7.1 For each a 6≡ 0 (mod 5), the 5x + 1 tree growth constant δ5(a) is given by

$$\delta_5(a) = \log\left(\frac{6}{5}\right). \tag{7.13}$$

Compare this conjecture with the prediction of Theorem [8.7.](#page-52-1)

#### 7.6. 5x + 1 Count Statistics: Total Inverse Iterate Counts

In considering backwards iteration of the 5x + 1 function from an integer a, the complete data is the set of integers that contain a in their forward orbit. The following function describes this set.

**Definition 7.7** Given an integer a, the inverse iterate counting function  $\pi_{a,5}(x)$  counts the number of integers n with  $|n| \leq x$  that contain a in their forward orbit under the 3x+1 function. That is

$$\pi_{a,5}(x) := \#\{n : |n| \le x \text{ such that some } T_5^{(k)}(n) = a, \ k \ge 0\}.$$
(7.14)

The inverse tree methods for the 3x + 1 problem carry over to the 5x + 1 problem, so that one can obtain a result qualitatively of the following type, by similar proofs.

<span id="page-43-0"></span>**Theorem 7.6** (Inverse Iterate Lower Bound) There is a positive constant  $c_1$  such that the following holds. For each  $a \not\equiv 0 \pmod{5}$ , there is some  $x_0(a)$  such that for all  $x \geq x_0(a)$ ,

<span id="page-43-1"></span>
$$\pi_{a,5}(x) \ge x^{c_1}. (7.15)$$

The following statistics measure the size of the inverse iterate set in the sense of fractional dimension.

**Definition 7.8** Given an integer a, the upper and lower 5x + 1 growth exponents for a are given by

$$\eta_5^+(a) := \limsup_{x \to \infty} \frac{\log \pi_{a,5}(x)}{\log x},$$

and

$$\eta_5^-(a) := \liminf_{x \to \infty} \frac{\log \pi_{a,5}(x)}{\log x}.$$

If these quantities are equal, we define the 5x + 1 growth exponent  $\eta_5(a)$  to be  $\eta_5(a) = \eta_5^+(a) = \eta_5^-(a)$ .

In parallel with conjectures for the 3x + 1 map, we formulate the following conjecture.

Conjecture 7.2 (5x + 1 Growth Exponent Conjecture) For all integers  $a \not\equiv 0 \pmod{5}$ , the 3x+1 growth exponent  $\eta_5(a)$  exists, and takes a constant value  $\eta_5$  independent of a. This value satisfies

$$\eta_5 < 1. \tag{7.16}$$

The stochastic models discussed in §8 suggest that the constant  $\eta_5$  exists and takes a value strictly smaller than 1. There is some controversy concerning the conjectured value of the constant. In §8 we present a repeated random walk model and a branching random walk model that both suggest the value  $\eta_5 \approx 0.649$ . A different branching random walk model formulated by Volkov [40] suggests the value  $\eta_5 \approx 0.678$ . Lower bounds toward this conjecture can be rigorously established, cf. Theorem 7.6 above. We have not bothered to determine  $c_1$  in (7.15), though we suspect it is well below either of the above predictions, and hence cannot distinguish between them.

# <span id="page-44-0"></span>8. 5x + 1 Function: Stochastic Models and Results

We now discuss stochastic models for the 5x + 1 problem paralleling those for the 3x + 1 problem. These include random walk models for forward iteration of the 5x + 1 map, analysis of the accelerated 5x + 1 map, and branching random walks for the backwards iteration of the 5x + 1 map.

# 8.1. 5x + 1 Forward Iteration: Multiplicative Random Product Model

Concerning forward iteration, we may formulate a multiplicative random product model parallel to that in §[3.](#page-17-0) Consider the random products

$$Y_k := X_1 X_2 \cdots X_k,$$

in which the X<sup>i</sup> are each independent identically distributed (i.i.d.) random variables X<sup>i</sup> having the discrete distribution

$$X_i = \begin{cases} \frac{5}{2} & \text{with probability } \frac{1}{2}, \\ \\ \frac{1}{2} & \text{with probability } \frac{1}{2}. \end{cases}$$

We call this the 5x + 1 multiplicative random product (MRP) model.

As before, this model does not include the choice of starting value of the iteration, which would correspond to <sup>X</sup>0; the random variable <sup>Y</sup><sup>k</sup> really models the ratio <sup>T</sup> (k) 5 (X0) X<sup>0</sup> . We define for λ <sup>+</sup> ≥ 1 the λ <sup>+</sup>-stopping time random variable

$$V_{\lambda}^{+}(\omega) := \inf\{k : Y_k \ge \lambda\}. \tag{8.1}$$

where ω = (X1, X2, X3, · · ·) denotes a sequence of random variables as above. This random vector ω models the change in size of a random starting value n = X<sup>0</sup> that occurs on iteration of the 5x + 1 map.

This stochastic model can be used to exactly account for the density of λ <sup>+</sup>-stopping times, as follows.

<span id="page-44-1"></span>Theorem 8.1 (λ <sup>+</sup>-Stopping Time Density Formula) For the 5x + 1 map T5(n) and any fixed λ > 1, the natural density D(Sλ(k)) for integers having λ <sup>+</sup>-stopping time at most k is given exactly by the formula

$$\mathbb{D}(S_{\lambda}^{+}(k)) = \mathbb{P}[V_{\lambda}^{+}(\omega) \le k], \tag{8.2}$$

in which V + λ is the λ <sup>+</sup>-stopping time random variable in the multiplicative random product (MRP) model.

Proof. This follows by a parallel argument to that in Borovkov and Pfeifer [\[10,](#page-63-4) Theorem 3] for the 3x + 1 problem.

Theorem [8.1](#page-44-1) is the stochastic model parallel of Theorem [7.2.](#page-39-0)

# 8.2. 5x + 1 Forward Iteration: Additive Random Walk Model

We next formulate additive random walk models, obtained after logarithmic rescaling of the 5x + 1 iteration. The 5x + 1 iteration takes x<sup>0</sup> = n and x<sup>k</sup> = T (k) 5 (n). Using a logarithmic rescaling with y<sup>k</sup> = log x<sup>k</sup> (natural logarithm) we have

$$y_k = \log x_k := \log T^{(k)}(n).$$

Then we have

$$y_{k+1} = \begin{cases} y_k + \log \frac{5}{2} + e_k & \text{if } x \equiv 1 \pmod{2}, \\ y_k + \log \frac{1}{2} & \text{if } x \equiv 0 \pmod{2}, \end{cases}$$
 (8.3)

with

<span id="page-45-1"></span>
$$e_k := \log\left(1 + \frac{1}{5x_k}\right). \tag{8.4}$$

Here e<sup>k</sup> is small as long as |xk| is large.

We approximate the deterministic process above with the following random walk model with unequal size steps. We take random variables

$$W_k := -\log 2 + \delta_k \log 5,$$

in which δ<sup>k</sup> are i.i.d. Bernoulli random variables. The random walk positions {Z<sup>k</sup> : k ≥ 0}, are then random variables having starting value Z<sup>0</sup> = log m, for some fixed initial condition m > 1, and with

$$Z_k = Z_0 + W_1 + W_2 + \dots + W_k.$$

The Z<sup>k</sup> define a biased random walk, whose expected drift µ is given by

$$\mu := E[W_k] = -\log 2 + \frac{1}{2}\log 5 = \frac{1}{2}\log\left(\frac{5}{4}\right) \approx 0.11157.$$

The variance σ of each step is given by

$$\sigma := \text{Var}[W_k] = \frac{1}{2} \log 5 \approx 0.80472.$$

Call this random walk the 5x + 1 Biased Random Walk Model (5x + 1 BRW Model).

Since the mean of this random walk is positive, this biased random walk has a positive drift. This positive drift implies that a random trajectory diverges with probability one.

<span id="page-45-0"></span>Theorem 8.2 For the 5x + 1 BRW model, with probability one, a trajectory {Z<sup>k</sup> : k ≥ 0} diverges to +∞.

Proof. This is an elementary fact about random walks with positive drift.

This result implies that a generic trajectory has total stopping time equal to +∞. That is, starting from Z<sup>0</sup> = log n, the probability P[En] of the event E<sup>n</sup> that for some k ≥ 1, the total stopping time condition Z<sup>k</sup> ≤ 0 is satisfied, is strictly smaller than 1, i.e., P[En] < 1. It is positive but decreases to 0 as n increases to +∞. (To not confuse this fact with Theorem [8.2,](#page-45-0) even if Z<sup>k</sup> dips below 0, it charges back up to infinity, almost surely.)

To obtain a result parallel to those of §[3](#page-17-0) on the average behavior of numbers n having a finite total stopping time, one needs to condition on the set of n that have a finite total stopping time. This appears an approachable problem, but requires a more complicated analysis than that given in [\[23\]](#page-64-1) or Borovkov and Pfeifer [\[10\]](#page-63-4).

# 8.3. 5x + 1 Forward Iteration: Repeated Random Walk Model

Next, paralleling §[4,](#page-22-0) we formulate a 5x + 1 Repeated Random Walk (RRW) model as follows. A model trial is the countable set of random variables

$$\omega := \{ Z_{k,n} : k \ge 0, n \ge 1 \}, \tag{8.5}$$

having initial condition Z0,n = log n, with the individual random walks being 5x + 1 biased random walks, as above. In the following subsections we consider other predictions that RRW model makes for various statistics.

<span id="page-46-0"></span>Theorem 8.3 For the 5x+ 1 RRW model, with probability one, for every n ≥ 1 the trajectory {Zk,n : k ≥ 0} diverges to +∞.

Proof. This follows immediately from Theorem [8.2,](#page-45-0) since the complement of this event is a countable union of measure zero events.

One might misinterpret the above as suggesting that the 5x+1 RRW model predicts that all trajectories are unbounded. Of course this is an incorrect prediction. The 5x + 1 iteration has some finite cycles, and furthermore there are infinite number of integers that eventually enter one of these cycles. The stochastic model above cannot account for such bounded trajectories! Instead we interpret the stochastic model prediction to be that a density one set of integers lie on unbounded trajectories.

This should make you very worried about relying on stochastic models to predict that 3x+1 trajectories decay! There could potentially be a set of measure zero escaping to infinity, which the model simply cannot see. Such a pathological trajectory is the heart and soul of the 3x + 1 problem, and root cause of its difficulty!

#### 8.4. 5x + 1 RRW Model Prediction: Minimum Excursion Constant

The 5x + 1 RRW model has the following analogues of minimal excursion values and of the minimum excursion constant.

**Definition 8.1** For a realization  $\omega = \{Z_{k,n} : k \geq 0, n \geq 1\}$  of the 5x + 1 RRW model, the minimal excursion value  $t^-(n,\omega)$  is given, for each  $n \geq 1$ , by

$$t^{-}(n,\omega) := \inf\{e^{Z_{k,n}} : k \ge 0\}. \tag{8.6}$$

Theorem 8.3 implies that with probability one the value  $t^-(n,\omega)$  is well-defined and strictly positive.

**Definition 8.2** For a realization  $\omega$  of the 5x+1 RRW model, the *minimum excursion constant*  $\rho_5^-(\omega)$  is given by

$$\rho_5^-(\omega) := \liminf_{n \to \infty} \frac{\log t^-(n, \omega)}{\log n}.$$
(8.7)

Now a large deviations analysis yields the following result.

<span id="page-47-0"></span>**Theorem 8.4** (5x + 1 RRW Minimum Excursion Constant) For the 5x + 1 RRW model, with probability one the quantities  $t^-(n,\omega)$  are finite for every  $n \ge 1$ . In addition, with probability one the random quantity

$$\rho_{5,RRW}^{-}(\omega) := \liminf_{n \to \infty} \frac{\log t^{-}(n;\omega)}{\log n} = \liminf_{n \to \infty} \left( \inf_{k \ge 0} \frac{Z_{k,n}}{\log n} \right)$$
(8.8)

equals the constant

$$\rho_{5,RRW}^{-} = 1 - \frac{1}{\theta^*} \approx -1.86466,$$
(8.9)

in which  $\theta^* \approx 0.3490813$  is the larger of the two real roots of the equation  $M_{5,RRW}(\theta) = 1$ , where  $M_{5,RRW}(\theta) := \frac{1}{2} \left( 2^{\theta} + (\frac{2}{5})^{\theta} \right)$  is a moment generating function associated to the random walk.

**Proof.** This is proved by a large deviations argument similar to that used for the maximum excursion constant for the 3x + 1 problem in Lagarias and Weiss [23, Theorem 2.3]. We sketch the main computation. We estimate the probability P(r, H, x) on a single trial starting at  $\log x$  of having

$$-Z_{r\log x,\log x} \ge H\log x.$$

We define a by the condition H = ar and find that the probability is given by Chernoff's bound as

$$P(r, H, x) = \exp(-g_{5,RRW}(a)r \log x(1 + o(1)),$$

in which

<span id="page-47-1"></span>
$$g_{5,RRW}(a) := \sup_{\theta \in \mathbb{R}} \left( a\theta - \log M_{5,RRW}(\theta) \right) \tag{8.10}$$

is a large deviations rate function, which is the Legendre transform of the logarithm of the moment generating function  $M_{5,RRW}(\theta) = \frac{1}{2} \left( 2^{\theta} + \frac{5}{2} \right)^{\theta}$ . The repeated random walk makes x

trials 1 ≤ n ≤ x so the probability of a success over these trials is xP(r, H, x), and we want this to be at least x , so that a success occurs infinitely often as x → ∞. (We also will let → 0, so we set it equal to zero in what follows.) We want therefore to maximize H = ar subject to the constraint that g5,RRW (a)r ≤ 1. To maximize we may take g(a)r = 1, whence r = g(a) can be used to eliminate the variable r. We now have the maximization problem to maximize H := <sup>a</sup> g5,RRW (a) over 0 < a < ∞. One finds an extremality condition for maximization which yields

$$H^* = \frac{1}{\theta(a^*)},$$

where a <sup>∗</sup> achieves the maximum, and θ ∗ is the corresponding value in the Legendre transform. Uniqueness of the maximum follows from convexity properties of the function log MRRW (θ). Detailed error estimates are also needed to verify that this the maximum gives the dominant contribution.

This constant ρ − <sup>5</sup>,RRW found in Theorem [8.4](#page-47-0) is negative, i.e. the minimum excursion in the model reaches a real number much smaller than 1! As a prediction for the 5x + 1 problem, this disagrees with the exact answer for minimum excursion constant for the 5x+ 1 problem ρ − <sup>5</sup> = 0 given in Theorem [7.4.](#page-41-0)

We view this inaccurate prediction as stemming from the discrepancy that the 5x + 1 function takes only values on the integer lattice, and that its additive correction term is not accounted for in this stochastic model. That is, the stochastic model will not necessarily make good predictions on behavior of an orbit once an orbit reaches a small value, e.g. |x| < C for any fixed constant C. We may hope that the 5x + 1 model still makes an accurate prediction concerns the question: how many integers reach some small value, for example reaching the interval |x| < C.

# 8.5. 5x + 1 RRW Model Prediction: Total Stopping Time Counts

We can interpret the false prediction above for minimum excursions in a constructive way: as soon as a 5x + 1 trajectory achieves a size e <sup>Z</sup>k,n < 1, it enters a periodic orbit. Therefore this condition can be treated as a "stopping time" condition that detects when a trajectory reaches the value 1.

<span id="page-48-0"></span>Theorem 8.5 (5x + 1 RRW Total Stopping Time Counts) For the 5x + 1 RRW model and for a given ω, let

$$S_{\infty}(\omega) := \{ n \ge 1 : e^{Z_{k,n}} < 1 \text{ holds for some } k \ge 1 \}.$$

Collect those seeds n whose trajectory according to ω "reaches 1". Let π5(· ; ω) denote the corresponding counting function,

$$\pi_5(x;\omega) := \#\{1 \le n \le x : n \in S_\infty(\omega)\}.$$

Then

$$\lim_{x \to \infty} \frac{\log \pi_5(x; \omega)}{\log x} = \eta_{5,RRW}, \qquad \text{for almost every } \omega.$$

Here  $\eta_{5,RRW} \approx 0.65049$  is given by  $\eta_{5,RRW} = 1 - \theta_{5,RRW}$  where  $\theta_{5,RRW} \approx 0.34951$  is the unique positive solution to the equation

<span id="page-49-0"></span>
$$M_{5,RRW}(\theta) := \frac{1}{2} \left( 2^{\theta} + \left( \frac{5}{2} \right)^{\theta} \right) = 1.$$
 (8.11)

**Proof.** This can be proved by a large deviations model similar in nature to those considered in Lagarias and Weiss [23, Theorem 2.4]. We sketch the main estimate. For  $k = r \log x$ , consider the probability P(r, x) that for a single random walk  $e^{Z_{k,\log x}} < 1$ . Since we make x draws for  $1 \le n \le x$  in the repeated random walk, the expected number of such individuals satisfying this property will be xP(r, x). This probability is estimated using Chernoff's bound to be

$$P(r,x) = \exp(-g_{5,RRW}(a)r\log x(1+o(1)),$$

where  $a = \frac{1}{r}$ , and  $g_{5,RRW}$  is the large deviations rate function (8.10) in Theorem 8.4. We now maximize this probability over r. To do this we eliminate r using  $r = \frac{1}{a}$ , so we want to determine

$$\tau_{5,RRW} := \min_{0 \le a < \infty} \frac{g_{5,RRW}(a)}{a}.$$

Then we obtain  $xP(r,x) \leq x^{1-\tau_{5,RRW}+o(1)}$  for all r, with equality holding for  $r=\frac{1}{a^*}$  where  $a^*$  be the value that attains the maximum of  $f(a):=\frac{g_{5,RRW}(a)}{a}$  taken on the positive half-line. The extremality conditions for the minimum leads to the condition  $M_{RRW}(\theta(a^*))=1$ , where  $\theta$  is the Legendre transform variable, and also to the identity

$$\tau_{5,RRW} = \frac{g_{5,RRW}(a^*)}{a^*} = \theta(a^*) := \theta_{5,RRW}.$$

The strict convexity of the function  $\log M_{RRW}(\theta)$  is used to get a unique minimum, with  $\eta_{5,RRW} = 1 - \tau_{5,RRW}$ . For a rigorous proof, one must control various error estimates to show the dominant contribution to the probability comes from a small region near  $a^*$ .

**Remark.** The value of  $\theta_{5,RRW}$  in the minimization problem in the proof of Theorem 8.5 turns out to be identical to that in the maximization problem that is needed for proving Theorem 8.4.

#### **8.6.** 5x + 1 Accelerated Forward Iteration: Brownian Motion.

Kontorovich and Sinai [18] extended the Structure Theorem (that is, Theorems 5.1 and 5.2) and the consequences on the Central Limit Theorem (Theorem 5.4) and geometric Brownian motion (Theorem 5.5) to a class of functions which they called (d, g, h)-maps. The case d = 2, g = 5, and h = 1 corresponds to the accelerated 5x + 1 function,  $U_5(n)$ .

The analogous distribution and Central Limit Theorems are proved in the same way, leading to the following.

**Theorem 8.6** (Geometric Brownian Motion) The rescaled paths of the accelerated 5x+1 map are those of a geometric Brownian motion with drift  $\log(\frac{5}{4})$ . By this we mean the following.

For an initial seed  $x_0$  which is relatively prime to both 2 and 5, denote its iterates by  $x_k := U_5^{(k)}(x_0)$ , let  $y_k := \log x_k$  and define the scaled variable

$$\omega_k := \frac{y_k - y_0 - k \log(\frac{5}{4})}{\sqrt{2k} \log 2}.$$

Partition the interval [0,1] as  $0 = t_0 < t_1 < \cdots < t_r = 1$ , and set  $k_j = \lfloor t_j k \rfloor$ . Then for any  $a_j < b_j$ ,  $j = 1, \ldots, r$ ,

$$\lim_{k \to \infty} \mathbb{P}\left[x_0 : a_j < \omega_{k_j} - \omega_{k_{j-1}} < b_j, \text{ for all } j = 1, 2, \dots, r\right] = \prod_{j=1}^r \left(\Phi(b_j) - \Phi(a_j)\right),$$

where  $\Phi(a)$  is the cumulative distribution function for the standard normal distribution.

**Proof.** This is a consequence of Theorem 5 in Kontorovich-Sinai [18].

**Remark.** The accelerated drift,  $\log(\frac{5}{4})$ , is again double that of the Biased Random Walk model, which predicts a drift of  $\frac{1}{2}\log(\frac{5}{4})$ . A zero-mean, unit-variance Wiener process  $W_t$  satisfies the "law of iterated logs" almost surely, that is:

$$\limsup_{t \to \infty} \frac{|W_t|}{\sqrt{2t \log \log t}} = 1,$$

with probability 1. Hence the drift being positive implies that almost every 5x + 1 trajectory escapes to infinity (yet we emphasize again that we do not know how to prove this for a single given trajectory!).

#### 8.7. 5x + 1 Backwards Stochastic Models: Branching Random Walks

We next formulate branching random walks to model the 5x + 1 iteration in exact analogy with the 3x + 1 models. We denote these models  $\mathcal{B}[5^j]$  for  $j \ge 0$ .

5x+1 Branching Random walk  $\mathcal{B}[5^0]$ . There is one type of individual. With probability  $\frac{4}{5}$  an individual has a single offspring located at a position shifted by  $\log 2$  on the line from its progenitor, and with probability  $\frac{1}{5}$  it has two offspring located at positions shifted  $\log 2$  and  $\log \frac{2}{5}$  on the line from their progenitor. If the progenitor is in generation k-1, the offspring are in generation k. The tree is grown from a single individual in generation 0, the root, with specified initial location  $\log a$ .

The more general models for  $j \geq 1$  are given as follows.

5x + 1 Branching Random walk  $\mathcal{B}[5^j], (j \ge 1)$ . There are  $p = 4 \cdot 5^{j-1}$  types of individuals, indexed by residue classes  $a \pmod{5^j}$  with  $a \ne 0 \pmod{5}$ . The distribution of offspring of an

individual of type  $a \pmod{5^j}$ , at any given generation (or depth) k in the branching, is determined as follows: Suppose  $a \pmod{5^j}$  is the type of a node at depth k-1. Now regard it as being, with probability  $\frac{1}{5}$  each, one of the five possible residue classes  $\tilde{a} \pmod{5^{j+1}}$  consistent with its class (mod  $5^j$ ). A tree of depth 1 having  $\tilde{a}$  as root node, then has either one or two progeny, at depth 1, given by  $(T^*)^{-1}(\tilde{a})$ , whose node labels are well-defined classes (mod  $5^j$ ), either  $2\tilde{a}$  or, if it legally occurs,  $\frac{2\tilde{a}-1}{3} \pmod{5^j}$ . The branching random walk then produces an individual of type  $2\tilde{a}$  at generation k whose position is additively shifted by  $\log 2$  from that of the generation k-1 progenitor node of type  $\tilde{a}$  plus, if legal, another node of type  $\frac{2\tilde{a}-1}{5} \pmod{5^j}$ , which is shifted in position by  $\log(\frac{2}{5})$  on the line from that of the generation k-1-node. The tree is grown from a single individual at depth 0, with specified type and location  $\log a$ .

Just as in the 3x + 1 branching random walk models, the behavior of the random walk part of the model can completely reconstructed from knowing the type of each node.

For the rest of this section, let  $\omega$  denote a single realization of such a branching random walk  $\mathcal{B}[5^j]$  which starts from a single individual  $\omega_{0,1}$  of type 1 (mod  $5^j$ ) at depth 0, with initial position label  $\log |a|$ . Here  $\omega$  describes a particular infinite tree. We let  $N_k(\omega)$  denote the number of individuals at level k of the tree. We let  $S(\omega_k, j)$  denote the position of the j-th individual at level k in the tree, for  $1 \leq j \leq N_k(\omega)$ .

These models are supercritical branching processes exactly as for the 3x+1 case: In every random realization  $\omega$ , the number of nodes at level d grows exponentially in d, and there are no extinction events.

In terms of growth of trees of inverse iterates, these models will accurately represent certain features of 5x + 1 trees, and not others. They might accurately describe tree sizes. However these branching random walks very likely do not accurately model positions of inverse iterates of the 5x + 1 in certain crucial ways. Namely, individuals whose branching walk position is negative (corresponding to a 5x + 1 iteration value x falling in the interval (0,1)) are where the correction term  $e_k$  in (8.4) in the 5x + 1 iteration becomes significant, breaking the size connection of the model iterates and the 5x + 1 iterates.

We now give some quantities of the trees associated to a realization  $\omega$  of the branching random walk  $\mathcal{B}[5^j]$ . We let  $N_k := N_k(\omega)$  denote the number of individuals in generation k, and let  $\{\omega_{k,i}: 1 \leq i \leq N_k(\omega)\}$  denote the set of all individuals in generation i, ordered by their branching random walk locations on the line, denoted

$$L(\omega_{k,1}) \le L(\omega_{k,2}) \le \cdots \le L(\omega_{k,N_k}).$$

The *size* of the element  $\omega_{k,i}$ , viewed as analogues of the 5x+1 iterates, is the exponentiated quantity

$$Z_{k,i} := e^{L(\omega_{k,i})}. (8.12)$$

The branching random walk has the property that the sizes of most individuals in a tree will tend to get larger. (This initially seems rather surprising, but note that if a forward orbit is unbounded, then necessarily all backward orbits leading to it must be unbounded as well!) We

are interested in individuals whose size under the 5x + 1 iteration is around a given value x. The tree models will detect individuals whose size is larger than x.

In the following subsections we address for the 5x + 1 branching random walk models the following questions.

- 1. What is the exponential growth rate of the quantities Nk(ω), as a function of k?
- 2. What is the maximum level k that has some individual Zk,i ≤ x? This requires analyzing the size of the first birth location L(ωk,1).
- 3. How does the total number of individuals π5(x; ω) in the 5x + 1 ttree having location Zk,i ≤ x grow as a function of x?

# 8.8. Backwards Iteration Prediction: 5x + 1 Tree Counts

<span id="page-52-1"></span>The size of 5x + 1 trees can be estimated for these models B[5<sup>j</sup> ] , as follows.

Theorem 8.7 (5x + 1 Stochastic Tree Size) For all j ≥ 0 a realization ω of a tree grown in the 5x + 1 branching random walk model B[5<sup>j</sup> ] satisfies

$$\lim_{k \to \infty} \frac{1}{k} (\log N_k(\omega)) = \log \left(\frac{6}{5}\right), \quad almost \quad surely.$$
 (8.13)

Proof. This is proved in exactly similar fashion to the 3x+1 stochastic model case in Lagarias and Weiss [\[23,](#page-64-1) Corollary 3.1]

This result only uses the Galton-Watson process branching structure built into the branching random walk B[5<sup>j</sup> ]. It does not depend on the sizes of the iterates.

The conclusion of Theorem [8.7,](#page-52-1) viewed as a prediction of the growth behavior of 5x + 1 trees, is consistent with the rigourous results on average tree size for pruned 5x + 1 trees given in Theorem [7.5.](#page-42-0)

# <span id="page-52-0"></span>8.9. Backwards Iteration Prediction: Extremal Finite Total Stopping Times

As indicated above, most integers for the 5x + 1 map will not have a finite total stopping time. However it is of interest to analyze the small subset of integers that do have a total stopping time; these are exactly the integers in the tree of inverse iterates of a = 1. We analyze what is the maximum generation k that contains an individual having size e <sup>L</sup>(ωk,i) ≤ x.

<span id="page-52-2"></span>Denote the location of this first birth individual in generation k by L ∗ k (ω) := L(ωk,1), for a given realization ω of the random walk.

Figure 8.8: A plot of a versus  $\bar{g}_{5,BP}(a)$ , in the range  $\log(2/5) < a < \frac{1}{6}\log(64/5)$ .

<span id="page-53-0"></span>

<span id="page-53-2"></span>Figure 8.9: A plot of a versus  $\theta^*$ , in the range  $\log(2/5) < a < \frac{1}{6}\log(64/5)$ .

**Theorem 8.8** (Asymptotic 5x + 1 First Birth Location) There is a constant  $\beta_{5,BP}$  such that, for all  $j \geq 1$ , the branching random walk model  $\mathcal{B}[3^j]$  has asymptotic first birth (leftmost birth)

$$\lim_{k \to \infty} \frac{1}{k} L_k^*(\omega) = \beta_{5,BP} \qquad a. s.$$
(8.14)

This constant  $\beta_{5,BP} \approx 0.01179816$  is determined uniquely by the properties that it is the unique constant with  $\beta > 0$  that satisfies

$$\overline{g}_{5,BP}(\beta) = 0, \tag{8.15}$$

where

<span id="page-53-1"></span>
$$\overline{g}_{5,BP}(a) := -\sup_{\theta \le 0} \left( a\theta - \log\left(2^{\theta} + \frac{1}{5}(\frac{2}{5})^{\theta}\right) \right). \tag{8.16}$$

**Proof.** This is proved by an argument analogous to the 3x + 1 case analyzed in Lagarias and Weiss [23, Theorem 3.4], cf. Theorem 6.3. Here we use a branching process (inverse) moment generating function

$$M_{5,BP}(\theta) := 2^{\theta} + \frac{1}{5} \left(\frac{2}{5}\right)^{\theta}.$$
 (8.17)

in computing the rate function  $\overline{g}_{5,BP}(a)$ . We note that  $\overline{g}_{5,BP}(a)$  is increasing for  $\log \frac{2}{5} < a < \frac{1}{6} \log \frac{64}{5}$ , (see Figure 8.8) and on this range the value  $\theta^* := \theta(a)$  achieving the extremum in (8.16) is an increasing function of a, reaching the value  $\theta = 0$  at the upper endpoint (see Figure 8.9). We have  $\overline{g}_{5,BP}(a) = \log(\frac{6}{5})$  for  $\frac{1}{6} \log \frac{64}{5} \le a < \infty$ .

Now one defines a branching random walk stopping limit

$$\gamma_{5,BP}(\omega) := \limsup_{k \to \infty} \frac{k}{L_k^*(\omega)}.$$

Theorem 8.8 implies that this value is constant almost surely, equaling a value  $\gamma_{5,BP}$  given by

$$\gamma_{5,BP} = \frac{1}{\beta_{5,BP}} \approx 84.76012. \tag{8.18}$$

One can show the constants  $\gamma_{5,BP}$  and  $\gamma_{5,RRW}$  agree, just as for the 3x+1 stochastic models.

**Theorem 8.9** (5x + 1 Random Walk-Branching Random Walk Duality) The 5x + 1 repeated random walk (RRW) scaled stopping time limit  $\gamma_{5,RRW}$  and the branching random walk stopping limit  $\gamma_{5,BP}$  for the 5x + 1 branching random walk (BP) model  $\mathcal{B}[5^j]$  with j = 0, are related by

$$\gamma_{5,RRW} = \gamma_{5,BP}.\tag{8.19}$$

**Proof.** This result is proved using a relation between moment generating functions

$$M_{5 \ BP}(\theta) = M_{5 \ BBW}(\theta + 1),$$

compare (8.11) and (8.16). It is identical in spirit to the proof in Lagarias and Weiss [23, Theorem 4.1].  $\blacksquare$ 

The analogue of this result applied to the 5x+1 problem would be the following heuristic prediction: For any constant  $\gamma > \gamma_{5,BP}$  all but finitely many trajectories having total stopping time  $\sigma_{\infty}(n) > \gamma \log n$  necessarily have  $\sigma_{\infty}(n) = +\infty$ . We could take  $\gamma = 85$ , for example.

#### 8.10. Backwards Iteration Prediction: Total Preimage Counts

The following result gives, for the simplest branching random walk model  $\mathcal{B}[5^0]$ , an almost sure asymptotic for the number of inverse iterates of size below a given bound.

<span id="page-54-0"></span>**Theorem 8.10** (Stochastic Inverse Iterate Counts) For a realization  $\omega$  of the branching random walk  $\mathcal{B}[1]$ , let  $I^*(t;\omega)$  count the number of progeny located at positions  $Z(\omega_{k,j}) \leq x$ , i.e.

$$I^*(x;\omega) := \#\{\omega_{k,j} : Z(\omega_{k,j}) \le x, \text{for any } k \ge 1, \ 1 \le j \le N_k(\omega)\}.$$
 (8.20)

This quantity satsfies with probability one the asymptotic estimate

$$I^*(x;\omega) = x^{\eta_{5,BP} + o(1)} \quad as \quad x \to \infty, \tag{8.21}$$

in which  $\eta_{5,BP} \approx 0.650919$  is the maximum value of  $f(a) := \frac{1}{a}\overline{g}_{5,BP}(a)$  taken over the interval  $0 \le a < \frac{1}{6}\log\frac{64}{5}$ .

**Proof.** This is proved by a large deviations argument similar to that used in Lagarias and Weiss [23, Theorem 4.2]. One counts the number of progeny at level k for each level k satisfying the bound, by estimating the probability that a random leaf satisfies the appropriate large deviations bound. One shows that this number peaks for  $k \approx \theta_{5,BP} \log x$ , where  $\theta_{5,BP} = \frac{1}{a^*} \approx 9.19963$ , where  $a^* \approx 0.1087$  is the value of a achieving the maximum above. One shows that the right side is an upper bound for all levels k, and that the sum total of levels  $k > 100 \log x$  contribute negligibly to the sum.

The model statistic  $I^*(x;\omega)$  functions as a proxy for the 5x+1 count function  $\pi_a^*(x)$ , where  $\log |a|$  gives the position of the root node of the branching random walk. This result is the stochastic analogue of Conjecture 2.1 about the 3x+1 growth exponent. The argument above also makes the prediction is that the levels k at which the bulk of the members of  $\pi_a(x)$  occur has  $k \approx \frac{1}{a^*} \log x$ .

**Remark.** An entirely different set of branching random walk models has been developed by S. Volkov [40] to model the 5x+1 problem. Volkov models counting all non-divergent trajectories of the 5x+1 problem, which are those which enter some finite cycle, and denotes the number of these below x by Q(x). Thus  $\pi_5(x) \leq Q(x)$ , and conjecturally these should be of similar orders of growth. It is expected there are finitely many cycles, and each should absorb roughly the same number of integers below x, in the sense of the exponent in the power of x involved.

Volkov's branching process stochastic models grow a complete binary tree, rather than a tree that may have either one or two branches from each node, as in the models above. He suggests that the 5x + 1 problem can be modeled by such trees, using an unusual encoding of the iterates (some edges encode several iteration steps of the inverse Collatz function). In order to do this, his node weights are chosen differently than above. He arrives at a predicted exponent  $\eta_{5,BP}^* \approx 0.678$ , which differs from the prediction  $\eta_{5,BP} \approx 0.650919$  made in Theorem 8.10 above. The empirical data Volkov presents seems insufficient to discriminate between these two predicted exponents. It would be interesting for this problem to be investigated further.

#### <span id="page-55-0"></span>9. Benford's Law for 3x + 1 and 5x + 1 Maps

Another curious statistic satisfied by the 3x + 1 function was discovered by Kontorovich and Miller [17]: Benford's Law.

In the late 1800s, Newcomb [29] noticed a surprising fact while perusing tables of logarithms: certain pages were significantly more worn than others. Numbers whose logarithm started with 1 were being referenced more frequently than other digits. Instead of observing one-ninth (about 11%) of entries having a leading digit of 1, as one would expect if the digits 1, 2, ..., 9 were

equally likely, over 30% of the entries had leading digit 1, and about 70% had leading digit less than 5. Since log<sup>10</sup> 2 ≈ 0.301 and log<sup>10</sup> 5 ≈ 0.699, Newcomb speculated that the probability of observing a digit less than k was log<sup>10</sup> k. This logarithmic phenomenon became known as Benford's Law after Benford [\[6\]](#page-63-9) collected and in 1938 popularized extensive empirical evidence of this distribution in diverse data sets.

Benford's law seems to hold for many sequences of numbers generated by dynamical systems having an "expanding" property, see Berger et al [\[7\]](#page-63-10) and Miller and Takloo-Bighash [\[28,](#page-64-12) Chap. 9]. Benford behavior has been empirically observed for initial digits of the first iterates of the 3x + 1 map or accelerated 3x + 1 map for a randomly chosen initial number n. Here we survey some rigorous theorems quantifying this statement, for initial iterates. Similar Benford results can be proved for the 5x + 1 function.

We emphasize that the Benford law behavior quantifed here concerns behavior on a fixed finite set of initial iterates of these maps. Indeed, the 3x + 1 conjecture predicts that Benford behavior cannot hold for the full infinite set of forward iterates, since conjecturally they become periodic! However it remains possible that a strong form of Benford behavior could hold on (infinite) divergent orbits of the 5x + 1 problem.

# 9.1. Benford's Law and Uniform Distribution of Logarithms

To make Benford's law precise, we say that the mantissa function M(n) ∈ [1, 10) is the leading entry of n in "scientific notation", that is, n = M(n) · 10blog<sup>10</sup> <sup>n</sup><sup>c</sup> . Benford's law concerns the distribution of leading digit of the mantissa, while one can also consider the distribution of the lower order digits of the mantissa.

<span id="page-56-0"></span>Definition 9.1 An infinite sequence {n1, n2, . . . , nk, . . .} satisfies the strong Benford's Law (to base 10) if the logarithmic digit frequency holds for any order digits in the mantissa. That is, for any a ∈ [1, 10),

$$\lim_{x \to \infty} \frac{\#\{k \le x : \mathcal{M}(n_k) < a\}}{x} = \log_{10}(a). \tag{9.1}$$

The strong version of Benford's law is well known to be equivalent to uniform distribution mod 1 of the base 10 logarithms of the numbers in the sequence, cf. Diaconis [\[15,](#page-63-11) Theorem 1].

Theorem 9.1 (Strong Benford Law Criterion) A sequence {n1, n2, . . .} satisfies the strong Benford's Law (or "is strong Benford") to base 10 if and only if the sequence {log<sup>10</sup> n1, log<sup>10</sup> n2, . . .} is equidistributed (mod 1), that is, for any a ∈ [0, 1),

<span id="page-56-1"></span>
$$\lim_{x \to \infty} \frac{\#\{k \le x : \log_{10} n_k \pmod{1} < a\}}{x} = a. \tag{9.2}$$

The definition and theorem above extend to expansions in any integer base B ≥ 2. This result suggests the following general definition of strong Benford's Law to any real base B > 1.

Definition 9.2 Let B > 1 be a real number. A sequence {n1, n2, . . . , nk, . . .} satisfies the strong Benford's Law to base B if and only if the sequence {logB(n1), logB(n2), ...} is uniformly distributed modulo one.

This definition is equivalent to the earlier one for integers expanded in a radix expansion to any base B > 1. One can similarly define the mantissa function to any real base B > 1, extending Definition [9.1.](#page-56-0)

Benford's Law is stated for infinite sequences. However one can obtain approximate results that apply to finite sequences {x1, x2, ..., xk}, by using the following discrepancy measure of approximation to uniform distribution of such sequences.

Definition 9.3 Given a finite set Y = {y1, . . . , yk} of size k, for each 0 ≤ a < 1, set

$$\mathcal{D}(\mathcal{Y}; a) := \frac{\#\{j \le k : y_j \pmod{1} < a\}}{k} - a.$$

The discrepancy D(Y) is defined by

$$\mathcal{D}(\mathcal{Y}) := \sup_{0 \le a < 1} \mathcal{D}(\mathcal{Y}; a) - \inf_{0 \le a < 1} \mathcal{D}(\mathcal{Y}; a).$$

One always has D(Y) ≤ 1. The smallest possible discrepancy of a finite set Y is D(Y) = 1/k, attained by equally spaced elements y<sup>j</sup> = j k , 1 ≤ j ≤ k.

A small discrepancy indicates that the set Y is close to equidistributed modulo 1. In particular, for an infinite sequence X = {x<sup>j</sup> : j ≥ 1}, if X<sup>k</sup> = {x<sup>j</sup> : 1 ≤ j ≤ k} then X is uniformly distributed (mod 1) if and only if the discrepancies D(Xk) → 0 as k → ∞.

# 9.2. Benford's Law for 3x + 1 Function Iterates

Kontorovich and Miller [\[17\]](#page-63-8) considered iterates of the accelerated 3x + 1 function U(n). Fix an odd integer n = n0, and let {n1, n2, . . .} be the sequence of iterates from the starting seed n<sup>0</sup> ∈ Π, where Π consists of all positive integers relatively prime to 6. The main 3x+1 conjecture asserts that this sequence is eventually periodic, and hence it is impossible for [\(9.2\)](#page-56-1) to hold!

The following was their interpretation of (weak) "Benford behavior" for the 3x+ 1 function:

<span id="page-57-0"></span>Theorem 9.2 For x<sup>0</sup> = n ∈ Π, denote its accelerated 3x + 1 iterates by x<sup>k</sup> := U (k) (x0). Now set y<sup>k</sup> := log<sup>10</sup> x<sup>k</sup> and define the shifted variables

$$\omega_k := y_k - y_0 - k \log_{10} \left(\frac{3}{4}\right).$$

Then, for any a ∈ [0, 1),

$$\lim_{k \to \infty} \mathbb{D}_{\Pi} \Big[ x_0 : \ \omega_k \pmod{1} < a \Big] = a.$$

Proof. This is established as Theorem 5.3 in Kontorovich and Miller [\[17\]](#page-63-8).

Arguably, the normalization from y<sup>k</sup> to ω<sup>k</sup> in Theorem [9.2](#page-57-0) makes the above result only an approximation to "true" Benford behavior, which should be that DΠ[x<sup>0</sup> : y<sup>k</sup> ( mod 1) < a] → a as k → ∞.

Lagarias and Soundararajan [22] were able to use the non-accelerated 3x + 1 function T to show another approximation to Benford behavior, as follows.

<span id="page-58-1"></span>**Theorem 9.3** (Approximate Strong Benford's Law for 3x + 1 Map) Let B > 1 be any integer base. Then for a given  $N \ge 1$  and each  $X \ge 2^N$ , most initial starting values  $x_0$  in  $1 \le x_0 \le X$  have first N initial 3x + 1 iterates  $\{x_k : 1 \le k \le N\}$  that satisfy the discrepancy bound

$$\mathcal{D}\left(\{\log_B x_k (mod\ 1) : 1 \le k \le N\}\right) \le 2N^{-\frac{1}{36}}.\tag{9.3}$$

The exceptional set  $\mathcal{E}(X, B)$  of initial seeds  $x_0$  in  $1 \le x_0 \le X$  that do not satisfy the bound has cardinality

$$|\mathcal{E}(X,B)| \le c(B)N^{-\frac{1}{36}} \tag{9.4}$$

where c(B) is a positive constant depending only on the base B.

**Proof.** This is established as Theorem 2.1 in Lagarias and Soundararajan [22].

#### 9.3. Benford's Law for 5x + 1 Function Iterates

The 5x + 1 map also exhibits similar "Benford" behavior for its iterates. The results of [17] apply to general (d, g, h)-Maps, in particular, to the 5x + 1 function, giving a direct analogue of Theorem 9.2.

The method of proof in [22] of Theorem 9.3 should also extend to give qualitatively similar results in the 5x+1 case. This proof relied on the Parity Sequence Theorem for the 3x+1 map which has an exact analogue for the 5x+1 map. The proof in [22] also used some Diophantine approximation results for the transcendental number  $\alpha_3 := \log_2 3$ , and qualitatively similar Diophantine approximation results are valid for  $\alpha_5 := \log_2 5$  needed in the 5x+1 case.

These rigorous results concern only the initial iterates of 5x + 1 trajectories. However since the 5x + 1 map conjecturally has divergent orbits, it seems a plausible guess that a strong form of Benford behavior might hold on all infinite divergent orbits of the 5x + 1 map.

#### <span id="page-58-0"></span>10. 2-Adic Extensions of 3x + 1 and 5x + 1 Maps

What happens if we put these probabilistic models in a more general context? We can obtain a perfect set of symbolic dynamics if we extend the domain of these maps to the 2-adic integers. Such extensions are possible for both the 3x + 1 map  $T_3(x)$  and the 5x + 1 map  $T_5(x)$ .

**Theorem 10.1** The 3x + 1 map  $T_3$  and the 5x + 1 map  $T_5$  extend continuously from maps on the integers to maps on the 2-adic integers  $\mathbb{Z}_2$ , viewing  $\mathbb{Z}$  as a dense subset of  $\mathbb{Z}_2$ . Denoting the extensions by  $\tilde{T}_3$  and  $\tilde{T}_5$ , respectively, these maps have the following properties.

- (i) Both maps  $T_3$  and  $T_5$  are homeomorphisms of  $\mathbb{Z}_2$  to itself.
- (ii) Both maps  $\tilde{T}_3$  and  $\tilde{T}_5$  are measure-preserving maps on  $\mathbb{Z}_2$  for the standard 2-adic measure  $\mu_2$  on  $\mathbb{Z}_2$ .
  - (iii) Both maps  $\tilde{T}_3$  and  $\tilde{T}_5$  are strongly mixing with respect to the measure  $\mu_2$ , hence ergodic.

**Proof.** For the 3x + 1 map, properties (i)-(iii) are stated in Lagarias [21, Theorem K]. The property of strong mixing is an ergodic-theoretic notion explained there. Akin [1] gives another proof of these facts for the 3x + 1 map.

For the 5x + 1 map, properties (i)-(iii) may be established by proofs similar to the 3x + 1 map case. This is based on the fact that an analogue of Theorem 2.1 holds for the symbolic dynamics of iterating the 5x + 1 map. It is also a corollary of results of Bernstein and Lagarias [9, Sect. 4], whose results imply that (i)-(iii) hold more generally for all ax + b-maps. Here the ax + b map  $T_{a,b}$  is

$$T_{a,b}(x) := \begin{cases} \frac{ax+b}{2} & \text{if } x \equiv 1 \pmod{2}, \\ \frac{x}{2} & \text{if } x \equiv 0 \pmod{2}, \end{cases}$$

where a and b are odd integers.

A much stronger ergodicity result is valid for the 2-adic extensions of these maps. Define the 2-adic shift map  $S: \mathbb{Z}_2 \to \mathbb{Z}_2$  to be the 2-to-1 map given for  $\alpha = \sum_{j=0}^{\infty} a_j 2^j = .a_0 a_1 a_2...$ , with each  $a_j = 0$  or 1, by

$$S(\alpha) = S(.a_0 a_1 a_2 \cdots) := .a_1 a_2 a_3 \cdots$$

That is,

$$S(\alpha) = \begin{cases} \frac{\alpha - 1}{2} & \text{if } \alpha \equiv 1 \pmod{2} \\ \frac{\alpha}{2} & \text{if } \alpha \equiv 0 \pmod{2}. \end{cases}$$
 (10.1)

This map has the 2-adic measure as Haar measure, and is mixing in the strongest sense.

<span id="page-59-0"></span>**Theorem 10.2** The 2-adic extensions  $\tilde{T}_3$  of the 3x+1 map and  $\tilde{T}_5$  of the 5x+1 map are each topologically conjugate to the 2-adic shift map, by a conjugacy map  $\Phi_3$ , resp.  $\Phi_5$ . That is, these maps are homeomorphisms of  $\mathbb{Z}_2$  with  $\Phi_3^{-1} \circ \tilde{T}_3 \circ \Phi_3 = S$  and  $\Phi_5^{-1} \circ (T)_5 \circ \Phi_5 = S$ .

(1) The maps  $\Phi_j$ , j=3 or 5, are solenoidal, i.e. for each  $n \geq 1$  they have the property

$$x \equiv y \pmod{2^n} \longrightarrow \Phi_j(x) \equiv \Phi_j(y) \pmod{2^n}$$
.

(2) The inverses of these conjugacy maps are explicitly given by

$$\Phi_j^{-1}(\alpha) := \sum_{k=0}^{\infty} \left( T_j^{(k)}(\alpha) \pmod{2} \right) 2^k,$$

for j = 3 or 5, and the residue (mod 2) is taken to be 0 or 1.

**Proof.** These results follow from Bernstein and Lagarias [9, Sect. 3, 4], where results are proved for a general class of mappings including both the 3x + 1 map and 5x + 1 map.

Theorem 10.2 immediately gives the following corollary.

**Corollary 10.1** The 2-adic extensions  $\tilde{T}_3$  of the 3x + 1 map and  $\tilde{T}_5$  of the 5x + 1 map are topologically conjugate and metrically conjugate maps.

The corollary shows that from the viewpoint of extensions to the 2-adic integers, the 3x + 1 maps and the 5x + 1 maps have identical ergodic theory properties, i.e. they are both conjugate to the shift map. That is, their symbolic dynamics is "the same" in the topological sense, and their dynamics is also identical in the measure-theoretic sense.

The original 3x + 1 problem (resp. 5x + 1 problem) concerns their behavior when restricted to the dense set  $\mathbb{Z}$  inside  $\mathbb{Z}_2$ . This set  $\mathbb{Z}$  is countable, so has 2-adic measure zero, so the general properties of ergodic theory allow no conclusion to be drawn about behavior of iteration on these maps on  $\mathbb{Z}$ . Indeed empirical data and the stochastic models above show that the dynamics of iteration of the 3x + 1 map and 5x + 1 map are "not the same" on  $\mathbb{Z}$ .

To conclude, we remark that the two accelerated functions  $U_3$  and  $U_5$  also make sense 2-adically, in a restricted domain. Let  $\mathbb{Z}_2^{\times} = \{\alpha \in \mathbb{Z}_2 : \alpha \equiv 1 \pmod{2}\}$ . We have  $U_3 : \mathbb{Z}_2^{\times} \to \mathbb{Z}_2^{\times} \cup \{0\}$  (in the latter case we set  $U(-\frac{1}{3}) = 0$ .) and  $U_5 : \mathbb{Z}_2^{\times} \to \mathbb{Z}_2^{\times} \cup \{0\}$  (in the latter case we set  $U(-\frac{1}{5}) = 0$ .) It might prove worthwhile to find invariant measures for these functions, and to study their ergodic-theoretic behavior.

#### <span id="page-60-0"></span>11. Concluding Remarks

We have presented results on stochastic models simulating aspects of the behavior of the 3x + 1 function and 5x + 1 problems. These models resulted in specific predictions about various statistics of the orbits of these functions under iteration, which can be tested empirically. The experimental tests done so far have generally been consistent with these predictions.

#### 11.1. Comparisons

We compare and contrast the behavior of these two maps under iteration. The 3x + 1 map and 5x + 1 map are similar in the following dimensions.

- 1. (Symbolic dynamics) The allowed symbolic dynamics of even and odd iterates is the same for the 3x + 1 and 5x + 1 maps. Every finite symbol sequence is legal.
- 2. (Periodic orbits on the integers) Conjecturally, both the 3x+1 map and 5x+1 maps have a finite number of distinct periodic orbits on the domain  $\mathbb{Z}$ .
- 3. (Periodic orbits on rational numbers with odd denominator) Every possible symbolic dynamics for a periodic orbit is the periodic orbit for some rational starting point, for both the 3x + 1 map and 5x + 1 map. That is, extensions of the maps  $T_3$  and  $T_5$  to rational numbers with odd denominator each have  $2^p$  periodic orbits of period p, for each  $p \ge 1$ . Here the period p may not be the minimal period of the orbit, so a period p orbit is also counted as a period p = kn orbit for each  $p \ge 1$ .

- 4. (Benford Law behavior) Both the initial 3x + 1 function iterates of a random starting point, and the initial 5x + 1 iterates of a random starting point, with high probability exhibit strong Benford law behavior to any integer base B ≥ 2.
- 5. (2-adic extensions) The 2-adic extensions of the two maps are topologically and metrically conjugate. Therefore they have the same dynamics in the topological sense, and in the ergodic theory sense, on the domain Z2.

The main differences between the 3x + 1 maps and 5x + 1 maps concerns the change in size of their interates.

- 1. (Short-term behavior of iterates) For the 3x+1 map, the initial steps of most orbits shrink in size, while for the 5x + 1 map most orbits expand in size. This is rigorously quantified in §[2](#page-6-0) and §[7.](#page-38-0)
- 2. (Long-term behavior of iterates) The 3x + 1 and 5x + 1 conjecturally differ greatly in their long-term behavior of orbits on the integers. For the 3x + 1 map, conjecturally all orbits are bounded. For the 5x + 1 map, conjecturally a density one set of integers have unbounded orbits.

It is the long term behavior of iterates where all the difficulties connected with the 3x + 1 and 5x + 1 function lie.

# 11.2. Insights

Comparison of the results of these stochastic models, combined with deterministic results, deliver certain insights in understanding the 3x + 1 and 5x + 1 problem, and suggest topics for further work.

First, the 2-adic results indicate that the differences in of the dynamics of the 3x + 1 map T<sup>3</sup> and 5x + 1 map on the integers are invisible at the level of measure theory. Therefore these differences must depend in some way on number-theoretic features inside the integers Z.

Second, the behavior of the iteration of these function of in Z, viewed inside the 2-adic framework, must be encoded in the specific properties of the conjugacy maps Φ<sup>3</sup> and Φ<sup>5</sup> identifying these maps with the 2-adic shift map. Here we note that there is an explicit formula for the 3x + 1 conjugacy map, obtained by Bernstein [\[8\]](#page-63-14), and there is an analogous formula for the 5x + 1 conjugacy map as well. These conjugacy maps have an intricate structure, detailed in [\[9\]](#page-63-13), which might be worthy of further investigation.

Third, we observe that the ergodic behavior of the 2-adic extensions is exactly the behavior that served as a framework to formulate the random walk models presented in §[3,](#page-17-0) §[5,](#page-26-0) and §[7.](#page-38-0) These random walk models yield information by combining these model iterations with estimates of the size of iterates in the standard absolute value on the real line R. That is, they use information from an archimedean norm, rather than the non-archimedean norm on the 2-adic integers. Perhaps one needs to consider models that incorporate both norms at once, e.g. functions on R × Z2.

Fourth, a suitable maximal domain, larger than Z, on which to understand the difference between the 3x+1 map T<sup>3</sup> dynamics and the 5x+1 map T<sup>5</sup> dynamics appears to be the domain

$$\mathbb{Q}_{(2)} := \mathbb{Q} \cap \mathbb{Z}_2,$$

i.e. the set of rational numbers that are 2-adic integers. The set Q(2) is exactly the set of rational numbers having an odd denominator, and both T<sup>3</sup> and T<sup>5</sup> leave the set Q(2) invariant. This set includes all periodic orbits of both T<sup>3</sup> and T5, and from the viewpoint of existence of periodic orbits, these two maps are the same on Q(2). The difference in the dynamics of these maps on Z seems to have something to do with the distribution of these periodic orbits. Viewing Q(2) as having the topology induced from the 2-adic topology, one may conjecture that T<sup>3</sup> and T<sup>5</sup> are not topologically conjugate mappings on this domain.

Fifth, the 5x + 1 map exhibits various "exceptional" behaviors. Although almost all of its integer orbits (conjecturally) diverge, nevertheless there exists an infinite exceptional set of integers that have eventually periodic orbits. The density (fractional dimension) of such integers is predicted (conjecturally) to be a constant δ<sup>5</sup> ≈ 0.649, solving a large deviations functional equation. This seems a hard problem to resolve rigorously. Now, for the 3x + 1 map, a similar prediction is made by the models for the growth constant g = 1. It too is the solution of a large deviations functional equation. We currently know that 1 ≥ g ≥ 0.84. This analogy suggests that rigorously proving that the growth constant δ<sup>3</sup> = 1 may turn out to be a much harder problem than it seems at first glance.

Sixth, we note that there are extensions of the maps for backwards iteration to larger domains, to the invertible 3-adic integers Z ∗ 3 for the 3x + 1 map, and to the invertible 5-adic integers Z ∗ 5 for the 5c + 1 map. In effect the branching random walk models may fruitfully be extended to allowing root node labels that are invertible 3-adic integers (resp. 5-adic integers), and this provides enough information to grow the entire infinite tree. Various interesting properties of the extended 3x+ 1 trees obtained this way have been obtained, cf. [\[4\]](#page-62-1). This is a topic worth further investigation.

# References

- <span id="page-62-3"></span>[1] Ethan Akin, Why is the 3x+ 1 Problem Hard?, In: Chapel Hill Ergodic Theory Workshops (I. Assani, Ed.), Contemp. Math. vol 356, Amer. Math. Soc. 2004, pp. 1–20.
- <span id="page-62-0"></span>[2] D. Applegate and J. C. Lagarias, Density Bounds for the 3x + 1 Problem I. Tree-Search Method, Math. Comp., 64 (1995), 411–426.
- <span id="page-62-2"></span>[3] D. Applegate and J. C. Lagarias, Density Bounds for the 3x + 1 Problem II. Krasikov Inequalities, Math. Comp., 64 (1995), 427–438.
- <span id="page-62-1"></span>[4] D. Applegate and J. C. Lagarias, On the distribution of 3x + 1 trees, Experimental Mathematics 4 (1995), 101–117.

- <span id="page-63-5"></span>[5] D. Applegate and J. C. Lagarias, Lower bounds for the for the total stopping time of 3x+ 1 iterates, Math. Comp. 72 (2003), 1035–1049.
- <span id="page-63-9"></span>[6] F. Benford, The law of anomalous numbers, Proceedings of the American Philosophical Society 78 (1938), 551-572.
- <span id="page-63-10"></span>[7] A. Berger, L. Bunimovich and T. Hill, One-dimensional dynamical systems and Benford's law, Trans. Amer. Math. Soc. 357 (2005), 197–219.
- <span id="page-63-14"></span>[8] D. J. Bernstein, A non-iterative 2-adic statement of the 3x + 1 Conjecture, Proc. Amer. Math. Soc. 121 (1994), 405–408.
- <span id="page-63-13"></span>[9] D. J. Bernstein and J. C. Lagarias, The 3x + 1 Conjugacy Map, Canadian J. Math. 48 (1996), 1154–1169.
- <span id="page-63-4"></span>[10] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model, Theory of Probability and its Applications 45, No. 2 (2000), 300–310.
- [11] R. N. Buttsworth and K. R. Matthews, On some Markov matrices arising from the generalized Collatz mapping, Acta Arithmetica 55 (1990), 43–57.
- [12] M. Chamberland, An update on the 3x + 1 problem, (Catalan), Butlett´ı Societat Catalana de Matem`atiques 18 (2003), No.1, 19–45.
- [13] J. H. Conway, Unpredictable Iterations, Proc. 1972 Number Theory Conference (Univ. Colorado, Boulder, Colo., 1972 ), pp. 49–52. Univ. Colorado, Boulder, Colo. 1972.
- <span id="page-63-0"></span>[14] R. E. Crandall, On the '3x+1' problem, Math. Comp. 32 (1978), 1281–1292.
- <span id="page-63-11"></span>[15] P. Diaconis, The distribution of leading digits and uniform distribution (mod 1), Ann. Prob. 5 (1977), 72–81.
- <span id="page-63-2"></span>[16] C. J. Everett, Iteration of the number theoretic function f(2n) = n, f(2n + 1) = 3n + 2, Advances in Math. 25 (1977), 42–45.
- <span id="page-63-8"></span>[17] A. V. Kontorovich and S. J. Miller, Benford's law, values of L-functions, and the 3x + 1 problem, Acta Arithmetica 120 (2005), 269–297.
- <span id="page-63-1"></span>[18] A. V. Kontorovich and Ya. G. Sinai, Structure Theorem for (d, g, h)-maps, Bull. Braz. Math. Soc. (N.S.) 33 (2002), 213–224.
- <span id="page-63-6"></span>[19] I. Krasikov, How many numbers satisfy the 3x+1 Conjecture?, Internatl. J. Math. & Math. Sci. 12 (1989), 791–796.
- <span id="page-63-7"></span>[20] I. Krasikov and J. C. Lagarias, Bounds for the 3x+ 1 problem using difference inequalities, Acta Arithmetica 109 (2003), no. 3, 237–258.
- <span id="page-63-3"></span>[21] J. C. Lagarias, The 3x+1 problem and its generalizations, Amer. Math. Monthly 92 (1985), 3–23.
- <span id="page-63-12"></span>[22] J. C. Lagarias and K. Soundararajan, Benford's Law for the 3x + 1 Function, J. London Math. Soc. 74 (2006), 289–303.

- <span id="page-64-1"></span>[23] J. C. Lagarias and A. Weiss, The 3x + 1 Problem: Two Stochastic Models, Annals of Applied Probability 2 (1992), 229–261.
- [24] G. M. Leigh, A Markov process underlying the generalized Syracuse algorithm, Acta Arithmetica 46 (1986), 125–143.
- [25] K. R. Matthews, The generalized 3x + 1 mapping: Markov chains and ergodic theory, this volume.
- [26] K. R. Matthews and A. M. Watts, A generalization of Hasse's generalization of the Syracuse algorithm, Acta. Arithmetica 43 (1984), 167–175.
- [27] K. R. Matthews and A. M. Watts, A Markov approach to the generalized Syracuse algorithm, Acta Arithmetica 45 (1985), 29–42.
- <span id="page-64-12"></span>[28] S. J. Miller and R. Takloo-Bighash, An Invitation to Modern Number Theory, Princeton University Press: Princeton 2006.
- <span id="page-64-11"></span>[29] S. Newcomb, Note on the frequency of use of the different digits in natural numbers, Amer. J. Math. 4 (1881), 39-40.
- <span id="page-64-6"></span>[30] T. Oliveira e Silva, Maximum excursion and stopping time record-holders for the 3x + 1 problem: Computational results, Math. Comp. 68 (1999) No. 1, 371-384.
- <span id="page-64-0"></span>[31] T. Oliveira e Silva, Empirical verification of the 3x + 1 conjecture and related conjectures, in this volume.
- <span id="page-64-4"></span>[32] D. W. Rawsthorne, Imitation of an iteration, Math. Mag. 58 (1985), 172–176.
- <span id="page-64-5"></span>[33] E. Roosendaal, On the 3x+1 problem, website on distributed search for 3x + 1 records, <http://www.ericr.nl/wondrous>
- [34] A. Shwartz and A. Weiss, Large deviations for performance analysis. Queues, communications and computing With an appendix by Robert J. Vanderbei. Stochastic Modelling Series, Chapman & Hall: London 1995.
- <span id="page-64-7"></span>[35] Ya. G. Sinai, Statistical (3X + 1)-Problem, Dedicated to the memory of J¨urgen K. Moser. Comm. Pure Appl. Math. 56 No. 7 (2003), 1016–1028.
- <span id="page-64-8"></span>[36] Ya. G. Sinai, Uniform distribution in the (3x+1) problem, Moscow Math. Journal 3 (2003), No. 4, 1429–1440. (S. P. Novikov 65-th birthday issue).
- <span id="page-64-9"></span>[37] Ya. G. Sinai, A theorem about uniform distribution, Commun. Math. Phys. 252 (2004), 581–588. (F. Dyson birthday issue)
- <span id="page-64-2"></span>[38] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976), 241– 252.
- <span id="page-64-3"></span>[39] R. Terras, On the existence of a density, Acta Arith. 35 (1979), 101–102.
- <span id="page-64-10"></span>[40] S. Volkov, A probabilistic model for the 5k + 1 problem and related problems, Stochastic Processes and Applications 116 (2006), 662–674.

- [41] S. Wagon, The Collatz Problem, Math. Intelligencer 7, No. 1 (1985), 72–76.
- [42] G. J. Wirsching, On the combinatorial structure of 3x+ 1 predecessor sets, Discrete Math. 148 (1996), No. 3, 265–286.
- [43] G. J. Wirsching, The dynamical system generated by the 3n + 1 function, Lecture Notes in Math. No. 1681, Springer-Verlag: Berlin 1998.