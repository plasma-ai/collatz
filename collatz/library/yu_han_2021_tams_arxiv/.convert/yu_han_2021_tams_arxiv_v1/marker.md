# **DISCREPANCIES OF IRRATIONAL ROTATIONS, BINARY EXPANSIONS OF POWERS OF 3 AND AN IMPROVEMENT ON FURSTENBERG'S SLICING PROBLEM**

### HAN YU

ABSTRACT. In this paper, we study binary expansions of powers of 3 using discrepancy estimates for irrational rotations. We show that for almost all integers k ∈ N, the positions of digit 1 in the binary expansion of 3 k , viewed as a sequence of integers, contains 3-terms arithmetic progressions. The method we used to prove this result can be generalized to obtain a certain local structural result on intersections of ×2, ×3-invariant sets. In particular, we show that for A2, A<sup>3</sup> ∈ [0, 1] being two closed sets which are ×2, ×3 invariant respectively and dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> < 1, the intersection A<sup>2</sup> ∩ A<sup>3</sup> is uniformly sparse in a precise sense which we will also introduce in this paper.

## 1. INTRODUCTION AND MOTIVATION

Using ergodic theory, one can obtain many deep results in number theory which seem to be rather difficult to deal with directly with other number theoretic tools. Such connections between ergodic theory and number theory have a seen very rapid growth of interest. There are a lot materials in this field, for example [\[EKL06,](#page-44-0) Littlewood conjecture], [\[F67,](#page-45-0) rigidity of invariant sets], [\[M89,](#page-45-1) Oppenheim conjecture], [\[GT08,](#page-45-2) arithmetic progressions in primes]. In this paper, we shall make use of some discrepancy estimates for irrational rotations (see Section [5\)](#page-12-0) and obtain some results about digit expansions in different bases (see Section [6\)](#page-16-0). As a byproduct, our method can also lead us to an improvement of a result recently proved in [\[S16\]](#page-45-3), [\[W16\]](#page-45-4) and drive us a step further towards a stronger form of Furstenberg's slicing result. We shall discuss these matters in Section [7.](#page-23-0) In this section, we highlight some results in this paper and give some motivation for them as well. The results we list here will be discussed in detail later and here we state them without using any numerations but we point out where in this paper they will appear.

## 1.1. **Number theory.** Our motivating problem in this paper is the following conjecture.

<span id="page-0-0"></span>**Conjecture 1.1.** *For all but finitely many integers* k ≥ 0*, the binary expansion of* 3 k *contains* 3 *term arithmetic progressions of the digit* 1*. More precisely, we write the binary expansion of* 3 k *as a sequence of digits in* {0, 1} *. Then the positions of the digit* 1*, viewed as a subset of integers, contains* 3*-term arithmetic progressions. For example* 3 <sup>23</sup> = 1010111101011010111101110100001001011 *can be viewed as the set*

{1, 2, 4, 7, 12, 14, 15, 16, 18, 19, 20, 21, 23, 25, 26, 28, 30, 31, 32, 33, 35, 37}.

2010 *Mathematics Subject Classification.* Primary: 11K55, 28A50, 28A80, 28D05, 37C45. *Key words and phrases.* dynamical system, binary-ternary indepandency, discrepancy.

*Notice that we have counted the sequence from right to left.*

This conjecture is closely related to Erd˝os' ternary problem which asks whether all but only finitely many powers of 2 contains at least one digit 1 in ternary expansion, see [\[L09\]](#page-45-5) and [\[DW16\]](#page-44-1). For the above Conjecture [1.1,](#page-0-0) we can show the following result labelled as Theorem [6.2](#page-19-0) in Section [6.](#page-16-0) See Section [3](#page-3-0) for the meaning of the big-oh notation appears in below.

**Theorem.** *We consider the following set,*

W = {k ∈ N : k *fails to satisfy the statement of Conjecture [1.1](#page-0-0)*}.

*Then for all* > 0 *we have the following estimate,*

$$\#(W \cap [1, N]) = O_{\epsilon}(N^{\epsilon}).$$

This means that counterexamples of Conjecture [1.1\(](#page-0-0)if they exist) must be very rare. Here we used #A for the cardinality of a set A. Our method for proving Theorem [6.2](#page-19-0) is rather straightforward. What lies in the heart of the proof is the unique ergodicity and discrepancy estimates of irrational rotations of S 1 . With a similar method, we can also show the following result (Theorem [6.5\)](#page-20-0).

**Theorem.** *Let* p, q *be two distinct prime numbers and denote* dk,m *to be the number of digit ones in the first* m *digits of* q*-ary expansion of* p k . *Then we have*

$$\lim_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m(k)}}{m(k)} = \frac{1}{q}$$

*for a sequence* m(k), k ≥ 1 *non-decreasingly tending to* ∞ *and* m(k) ≤ k log p/ log q *for each* n ≥ 1.

This result is related to Erd˝os ternary problem, we will give more discussions in Section [6.3.](#page-20-1) We note here that although we state the above theorem in terms of prime numbers, it is possible to consider general pairs of integers p, q such that log p/ log q is an irrational number. We can replace digit one with any other digits in the statement of the above theorem. More generally, we can consider a certain block of digits. For example, one can study the appearance of digit block <sup>0</sup>120<sup>0</sup> in ternary expansions of 2 k , k ≥ 3. Let a be a finite sequence of digits over {0, . . . , q − 1} with length l ≥ 1. Let dk,m(k) (a) be the number of appearances of a among the first m(k) digits in the q-ary expansion of p k . Then we have the following result

$$\lim_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m(k)}(a)}{m(k)} = \frac{1}{q^{l}}.$$

Intuitively we can say that q-ary expansions of p k , k ≥ 1 are normal on average.

<span id="page-1-0"></span>1.2. **Dynamical system.** Our method for proving Theorem [6.2](#page-19-0) can be generalized to study some ×2, ×3 problems posed by Furstenberg. In particular, we shall illustrate a proof of the following stronger version of Furstenberg's slicing result. In the statement, we encounter the notions of the Hausdorff dimension (dimH), the Assouad dimension (dimA), densities and sparseness and invariant sets. They are defined and discussed in details in Sections [3.7](#page-5-0) and [3.8](#page-6-0) (for dimensions and densities), Section [4.2](#page-8-0) (for sparseness and the meaning of symbol W(.)) and Section [3.5](#page-4-0) (for invariant sets). For concreteness, the results we list here are about ×2, ×3 mod 1 invariant sets. They still hold if we replace 2,3 by p,q respectively such that  $\log p/\log q \notin \mathbb{Q}$ . The bound  $O(N^{27s})$  below needs to be changed to  $O(N^{C(p,q)s})$  with constants C(p,q) depending on p,q.

**Theorem.** Let  $A_2$ ,  $A_3$  be closed  $\times 2$ ,  $\times 3$  invariant sets respectively and  $\dim_H A_2 + \dim_H A_3 = s < 1/2$ . Then let  $l = l_{u,v} = A_2 \cap (uA_3 + v)$ ,  $u \neq 0$  be an intersection. The distance set |l - l| is supersparse near 0. Moreover, we have the following bound which is uniform with respect to  $a \in \mathbb{N}$ ,

$$\#(W(|l-l|) \cap [a+1, a+N]) = O(N^{27s}).$$

**Theorem.** Let  $A_2$ ,  $A_3$  be closed  $\times 2$ ,  $\times 3$  invariant sets respectively and  $\dim_H A_2 + \dim_H A_3 < 1$ . Then let  $l_{u,v} = A_2 \cap (uA_3 + v)$ ,  $u \neq 0$  be an intersection. For all  $a \in l_{u,v}$ ,  $l_{u,v}$  is super sparse near a. Moreover, for each  $\gamma > 0$ , the following bound is uniform with respect to  $|u| \in (\gamma, \gamma^{-1})$ ,  $a \in l_{u,v}$ ,  $k \in \mathbb{N}$ ,

$$\#(W(l_{u,v},a)\cap [k+1,k+N]) = o(N).$$

The above results are proved later as Theorem 8.1 and Theorem 10.1. In Section 4.2 we shall prove some relations between sparseness and fractal dimensions. In particular, we show that being sparse implies having zero dimension but the converse is in general not true. The idea of proving the results is closely related to the method we use in proving Theorem 6.2 together with the help of Sinai's factor theorem. In particular, we have the following weaker results as consequences,

- By Proposition 4.4: If  $\dim_H A_2 + \dim_H A_3 = s < 1/27$  then  $\mathcal{H}^g(l_{u,v}) = 0$  for the gauge function  $g(x) = \exp(-(-\log x)^{27s})$ .
- By Proposition 4.3: If  $\dim_H A_2 + \dim_H A_3 < 1$  then  $\dim_A l_{u,v} = 0$ .

In other words,  $l_{u,v}$  is actually far away from having positive dimension if  $\dim_{\mathrm{H}} A_2 + \dim_{\mathrm{H}} A_3$  is small. The above weaker consequences already revisit partially the results (see Section 7) in [S16] and [W16] on Furstenberg's slicing conjecture. We note here that one can modify Wu's and Shmerkin's methods to show that  $\dim_{\mathrm{A}} l_{u,v} = 0$  as well. We will illustrate Wu's method in Section 12.7 since it is closely related to what is in this paper. One could obtain the following uniform version of dimension estimate by Theorem 10.1, Proposition 4.3 and the discussions below Proposition 4.3.

<span id="page-2-0"></span>**Corollary 1.2** (A uniform estimate for the upper box dimension). Let  $A_2$ ,  $A_3$  be closed  $\times 2, \times 3$  invariant sets respectively and  $\dim_H A_2 + \dim_H A_3 < 1$ . For each pair of real numbers u, v with  $u \neq 0$ , let  $l_{u,v} = A_2 \cap (uA_3 + v), u \neq 0$  be the intersection. Let  $\gamma > 0$  be fixed. For each  $\epsilon > 0$  there is an integer  $N_{\epsilon}$  such that whenever  $|u| \in (\gamma, \gamma^{-1}), v \in \mathbb{R}$ 

$$N(l_{u,v}, 2^{-N}) \le 2^{\epsilon N}$$

for all  $N \geq N_{\epsilon}$ .

It is probably possible to extend the above results to situations when  $\dim_H A_2 + \dim_H A_3 \ge 1$ . However, in this case one cannot hope to obtain any sparseness result in the sense of Definition 4.2. In fact if  $\dim_H A_2 + \dim_H A_3 > 1$ , then by Marstrand slicing theorem [M99, Theorem 10.10] we see that there exist slices  $l \cap A_3 \times A_2$  with positive Hausdorff dimension. Then we see that there exist  $x \in l \cap A_3 \cap A_2$  such that  $l \cap A_3 \cap A_2$  is not sparse near x. In this case, one can consider a certain decomposition of the slices. If  $\dim_H A_2 + \dim_H A_3 = s \in [1, 2]$ , then either  $\dim_H A_2$  or

 $\dim_{\mathrm{H}} A_3$  is not smaller than s-1. Assume the first case, then for each  $\delta \in (0, \dim_{\mathrm{H}} A_2 - (s-1))$ and  $\epsilon > 0$ , by Lemma 11.1 we can find an integer m and two closed  $\times 2^m \mod 1$  sets  $A_2', A_2''$ such that:

- $\begin{array}{l} \bullet \ A_2 \subset A_2' + A_2'' \mod 1. \\ \bullet \ |\dim_{\mathcal{H}} A_2'' (s-1+\delta)| < \epsilon. \end{array}$
- $\dim_{\mathbf{H}} A_2' + \dim_{\mathbf{H}} A_3 < \dim_{\mathbf{H}} A_2 (s 1 + \delta) + 2\epsilon + \dim_{\mathbf{H}} A_3 = 1 + 2\epsilon \delta$ .

We choose  $\epsilon = \delta/2$  in above and as a result we see that  $\dim_H A_2' + \dim_H A_3 < 1$ . Observe that

$$l_{u,v} = A_2 \cap (uA_3 + v) \subset (A_2' + A_2'') \cap (uA_3 + v) = \bigcup_{t \in A_2''} (A_2' + t) \cap (uA_3 + v).$$

We see that  $A'_2 \cap (uA_3 + v)$  is super sparse near all  $a \in A'_2 \cap (uA_3 + v)$ . In this way  $l_{u,v}$  can be decomposed into a nearly (s-1)-dimensional family of subsets which are super sparse around every point they contained. This idea will be useful in a forthcoming sequel [BHY18] of this paper. For more details, see Section 11.

#### 2. STRUCTURE OF THIS PAPER

In Section 3, we briefly recall some basic terminology from dynamical systems, notions of dimensions and densities of integer sequences. In Section 4, we introduce notions of sparseness and their connections with fractal dimensions. We point out the importance of Section 4.3, the dipole direction structure will be useful later. In Section 5, we prove some target hitting estimates using discrepancy theory. Having all basic ingredients ready at hand, we prove our main results in Section 6, 8. We present in Section 9 a version of Sinai's factor theorem which is closely related to but different than the version which appeared in [W16, Section 6]. Then finally in Section 10, 11, we finish all the other proofs.

### 3. NOTATION

- <span id="page-3-0"></span>3.1. Coordinate system and projections. Throughout this paper, when we are working in  $\mathbb{R}^2$ , it is always assumed that we take a certain Cartesian coordinate system with axis X, Y and we write  $\pi_X$  for the projection function on X-component and similar for  $\pi_Y$ . Conventionally, we write *X* as the first coordinate. For example we have  $\pi_X(1,2) = 1$ .
- 3.2. **Filtrations, atoms and entropy.** Let X be a set with  $\sigma$ -algebra  $\mathcal{X}$ . A filtration of  $\sigma$ -algebras is a sequence  $\mathcal{F}_n \subset \mathcal{X}, n \geq 1$  such that

$$\mathcal{F}_1 \subset \mathcal{F}_2 \subset \cdots \subset \mathcal{X}$$
.

Given a measurable map  $S: X \to X$  and a finite measurable partition  $\mathcal{A}$  of X, we denote  $S^{-n}\mathcal{A}$ to be the following finite collection of sets (notice that S might not be invertible)

$$\{S^{-n}(A): A \in \mathcal{A}\}.$$

Then we use  $\vee_{i=0}^{n-1}S^{-i}\mathcal{A}$  to be the  $\sigma$ -algebra generated by  $S^{-i}\mathcal{A}, i\in[0,n-1].$  An atom in  $\vee_{i=0}^{n-1} S^{-i} \mathcal{A}$  is a set A that can be written as

$$A = \bigcap_{i} C_{i}$$

where for each  $i \in \{0, ..., n-1\}$ ,  $C_i \in S^{-i}\mathcal{A}$ . In other words, an atom in  $\bigvee_{i=0}^{n-1} S^{-i}\mathcal{A}$  can be also described as follows. Given a sequence  $\{A_i\}_{i=0}^n \in \mathcal{A}^{n+1}$ , we define the following set (which can be empty)

$$\{x \in X : x \in A_0, S(x) \in A_1, \dots, S^n(x) \in A_n\}.$$

The above set is an atom and all atoms have the above form. In this sense  $\vee_{i=0}^{n-1} S^{-i} \mathcal{A}$  is generated by a finite partition  $\mathcal{A}_{n-1}$  of X which is finer than  $\mathcal{A}$ . Let  $\mu$  be a probability measure. Then we define the entropy of  $\mu$  with respect to a finite partition  $\mathcal{A}$  as follows

$$H(\mu, \mathcal{A}) = -\sum_{A \in \mathcal{A}} \mu(A) \log \mu(A).$$

We define the entropy of S as follows

$$h(S,\mu) = \lim_{n \to \infty} \frac{1}{n} H(\mu, \mathcal{A}_{n-1}),$$

where A is a partition such that  $\bigvee_{i=1}^{\infty} S^{-i}A = \mathcal{X}$ . Here we implicitly used Sinai's entropy theorem, see [PY98, Lemma 8.8].

- 3.3. **Dynamical systems and factors.** A measurable dynamical system is denoted as  $(X, \mathcal{X}, S, \mu)$  where X is a set with  $\sigma$ -algebra  $\mathcal{X}$  and measure  $\mu$  and a measurable map  $S: X \to X$ . In case when  $\mathcal{X}$  is clear in context (for example Borel  $\sigma$ -algebra in Borel spaces) then we do not explicitly write it down. Given two dynamical systems  $(X, \mathcal{X}, S, \mu), (X_1, \mathcal{X}_1, S_1, \mu_1)$ , a measurable map  $f: X \to X_1$  is called a factorization map and  $(X_1, \mathcal{X}_1, S_1, \mu_1)$  is called a factor of  $(X, \mathcal{X}, S, \mu)$  if  $\mu_1 = f\mu$  and  $f \circ S = S_1 \circ f$ .
- 3.4. **Dynamics on product sets and components.** Let  $(X, S, \mu)$  be a measurable dynamical system with  $X = X_1 \times X_2$ . Denote the projection function  $\pi_1 : X \to X_1$ . Then the  $X_1$  component of the measure  $\mu$  is the projected measure  $\pi_1\mu$ . Let  $\mathcal{A}$  be a collection of subsets of X. The  $X_1$  component of  $\mathcal{A}$  is  $\pi_1\mathcal{A}$ . In the case when S is a product or skew-product of maps, namely, for  $(x_1, x_2) \in X$ ,  $S(x_1, x_2) = (S_1(x_1), S_2(x_1, x_2))$ , then  $(X_1, S_1, \pi_1\mu)$  is a factor of  $(X, S, \mu)$  and  $\pi_1\mu$  is S-invariant if  $\mu$  is S-invariant. We call  $(X_1, S_1, \pi_1\mu)$  the  $X_1$  component of  $(X, S, \mu)$ .
- <span id="page-4-0"></span>3.5.  $\times p \mod 1$  invariant sets. In this paper, given an integer  $p \geq 2$ , we use  $A_p$  to denote an arbitrary closed  $\times p \mod 1$  invariant subset of [0,1]. This is to say, for all  $a \in A_p$ ,  $\{pa\} \in A_p$ , where  $\{x\}$  is the fractional part of x. We say that  $A_p$  is strictly invariant if  $a \in A_p \iff \{pa\} \in A_p$ . For each closed  $\times p \mod 1$  invariant set  $A_p$ , it is known ( [F08, Theorem 5.1]) that  $\dim_{\mathrm{H}} A_p = \overline{\dim_{\mathrm{B}}} A_p$ , where  $\dim$  with different subscripts are notions of dimensions which will be defined below. In particular for any integers  $p, q \geq 2$ ,  $\dim_{\mathrm{H}} A_p \times A_q = \overline{\dim_{\mathrm{B}}} A_p \times A_q$ .
- 3.6. **Equidistribution.** Let  $X = \{x_n\}_{n \geq 1}$  be a sequence in [0,1]. We say that X equidistributes in [0,1] if for each interval  $[a,b] \subset [0,1]$  we have the following result,

$$\lim_{N \to \infty} \frac{1}{N} \sum_{n=1}^{N} \mathbb{1}_{[a,b]}(x_n) = b - a = \lambda([a,b]),$$

where  $\lambda$  is the Lebesgue measure on [0, 1].

- <span id="page-5-0"></span>3.7. **Dimensions.** We will encounter (and have encountered) in this paper various notions of fractal dimensions. We briefly introduce the definitions. For more details on the Hausdorff and box dimensions, see [F05, Chapters 2,3] and [M99, Chapters 4,5]. For the Assouad dimension, see [F14]. We shall use N(F,r) for the minimal covering number of a set F in  $\mathbb{R}^n$  with cubes of side length r > 0.
- 3.7.1. *Hausdorff dimension*. Let  $g:[0,1)\to [0,\infty)$  be a continuous function such that g(0)=0. Then for all  $\delta>0$  we define the following quantity

$$\mathcal{H}^g_{\delta}(F) = \inf \left\{ \sum_{i=1}^{\infty} g(\operatorname{diam}(U_i)) : \bigcup_i U_i \supset F, \operatorname{diam}(U_i) < \delta \right\}.$$

The g-Hausdorff measure of F is

$$\mathcal{H}^g(F) = \lim_{\delta \to 0} \mathcal{H}^g_{\delta}(F).$$

When  $g(x) = x^s$  then  $\mathcal{H}^g = \mathcal{H}^s$  is the s-Hausdorff measure and Hausdorff dimension of F is

$$\dim_{\mathbf{H}} F = \inf\{s \ge 0 : \mathcal{H}^s(F) = 0\} = \sup\{s \ge 0 : \mathcal{H}^s(F) = \infty\}.$$

3.7.2. *Box dimensions*. The upper box dimension of a bounded set *F* is

$$\overline{\dim}_{B} F = \limsup_{r \to 0} \left( -\frac{\log N(F, r)}{\log r} \right).$$

Similarly the lower box dimension of *F* is

$$\underline{\dim}_{\mathbf{B}} F = \liminf_{r \to 0} \left( -\frac{\log N(F, r)}{\log r} \right).$$

If the limsup and liminf are equal we call this value the box dimension of F and we denote it as  $\dim_B F$ .

3.7.3. Assouad and modified Assouad dimensions. The Assouad dimension of F is

$$\dim_{\mathcal{A}} F = \inf \left\{ s \ge 0 : (\exists C > 0) (\forall R > 0) (\forall r \in (0, R)) (\forall x \in F) \right.$$
$$N(B(x, R) \cap F, r) \le C \left(\frac{R}{r}\right)^{s} \right\},$$

where B(x, R) denotes the closed ball of centre x and radius R.

The modified Assouad dimension of F is

$$\dim_{\mathrm{mA}} F = \inf \left\{ \sup_{i \in \mathbb{N}} \{ \dim_{\mathrm{A}} F_i \} : F \subset \cup_i F_i \right\}.$$

In particularly any countable set has modified Assouad dimension 0 and it is easy to see that

$$\dim_{\mathrm{mA}} F \leq \dim_{\mathrm{A}} F$$
.

<span id="page-6-0"></span>3.8. **Densities of integer sequences.** We also work with various notions of densities of integer sequences. Let W ⊂ N be a sequence of integers and we temporally denote

$$\#_n W = \#\{i \in [1, n] : i \in W\}.$$

We will not use the above notation anywhere else in this paper. It is only convenient to use here. Now we recall two notions of density for integer sequences.

**Definition 3.1.** *The upper natural density of* W *is defined as*

$$\overline{d}(W) = \limsup_{n \to \infty} \frac{\#_n W}{n}.$$

*Similarly, we define the lower natural density by replacing the above* lim sup *with* lim inf *and write it as* d(W)*. If these two numbers coincide we call it the natural density of* W *and write it as* d(W).

**Definition 3.2.** *The upper Banach density of* W *is defined as*

$$d_B(W) = \limsup_{k,M \to \infty} \frac{1}{k} (\#_{M+k-1}W - \#_M W).$$

3.9. **The big** O **and small** o **notations.** Let f, g : N → [0, ∞) be two functions. We write

$$f = O(g)$$

if there exists positive number C > 0 such that

$$f(k) \le Cg(k)$$

for all k ∈ N. Similarly we write

$$f = o(g)$$

if for any > 0 there exists N ∈ N such that for all k ≥ N we have

$$f(k) \le \epsilon g(k)$$
.

In some occasions there is another parameter set S and we have functions f, g : N×S → [0, ∞). For each c ∈ S and we write f = Oc(g), oc(g) to indicate that the above tendencies depend on the choice of c. We say that f = O(g), o(g) uniformly for c ∈ S if the above tendencies do not depend on the choice of c.

3.10. **Weak convergence of measures and the Portmanteau theorem.** In Section [10,](#page-32-1) we need the notion of weak \* convergence of measures and the Portmanteau theorem. Let µk, k ≥ 1 be a sequence of probability measures on a Borel space X. We say that µ<sup>k</sup> → µ in weak \* sense (or weakly) if for all bounded continuous functions f : X → R

$$\lim_{k \to \infty} \int_X f d\mu_k = \int_X f d\mu.$$

The following version of the Portmanteau theorem is taken from [\[K06,](#page-45-11) Theorem 13.16] and [\[Su14,](#page-45-12) Theorem 1.3].

<span id="page-6-1"></span>**Theorem 3.3** (Portmanteau theorem)**.** *Let* µk, k ≥ 1 *be a sequence in* P(X) *(the space of Borel probability measures supported on* X*) where* X *is a Borel space. Let* µ ∈ P(X). *The following statements are equivalent:*

- $1: \mu_k \to \mu$  weakly;
- 2:  $\limsup_k \mu_k(K) \leq \mu(K)$  for all closed subsets K of X;
- 3:  $\lim_{k\to\infty}\int_X f d\mu_k = \int_X f d\mu$  for bounded and  $\mu$ -almost everywhere continuous real valued functions f on X.

There are a lot of other equivalent statements for the Portmanteau theorem, for more details, see [Su14] and the references therein. One particular use of the above result is related to invariant measures of almost continuous dynamical systems. More precisely, let X be a compact metric space. Let  $T: X \to X$  be a map (not necessary continuous). For each integer  $n \ge 1$ , let  $x_n \in X$  be arbitrarily chosen and let  $\mu_n = (n+1)^{-1} \sum_{i=0}^n \delta_{T^i(x_n)}$  be a sequence of probability measures on X. Let  $\mu$  be a weak \* limit point of this sequence. In the case when T is continuous, we know that  $\mu$  is T-invariant. This is the content of Kryloff-Bogoliouboff theorem. We can extend this result if T is only assumed to be  $\mu$ -almost everywhere continuous. In fact, for any  $f \in C(X)$ , we have the following result for a sequence of integers  $\{i_k\}_{k \ge 1}$  such that  $i_k \to \infty$ ,

$$\int_X f(x)d\mu(x) = \lim_{k \to \infty} \int_X f(x)d\mu_{i_k}(x).$$

Now we want to consider the same for the function  $f \circ T$ . It is continuous at where T is continuous. Then we see that  $f \circ T$  is  $\mu$ -almost everywhere continuous. We have the following result (by Theorem 3.3(3)),

$$\int_X f(T(x)) d\mu(x) = \lim_{k \to \infty} \int_X f(T(x)) d\mu_{i_k}(x) = \lim_{k \to \infty} \frac{1}{i_k + 1} \sum_{i=0}^{i_k} f(T(T^i(x_{i_k}))).$$

The last term is equal to

$$\lim_{k \to \infty} \frac{1}{i_k + 1} \left( \sum_{i=0}^{i_k} f(T^i(x_{i_k})) + f(T^{i_k + 1}(x_{i_k})) - f(x_{i_k}) \right)$$

which is the same as (recall that f is bounded)

$$\lim_{k \to \infty} \frac{1}{i_k + 1} \sum_{i=0}^{i_k} f((T^i(x_{i_k}))) = \int_X f(x) d\mu(x).$$

This shows that  $\mu$  is T-invariant. In general, it is not simple to show that T is  $\mu$ -almost everywhere continuous. There are some special cases when this is possible to be checked, see for example [W16, Section 5.2].

### 4. PRELIMINARIES

<span id="page-7-0"></span>4.1. **Doubling measures.** Later we shall use some facts about doubling measures. Here we are interested in doubling measures supported on compact subsets of  $\mathbb{R}$ . We have the following result. The proofs can be found in [VK], [L98, Theorem 6.10] and [KRS12].

<span id="page-7-1"></span>**Theorem 4.1.** Let  $A \subset \mathbb{R}$  be a compact set. Then there is a doubling probability measure supported on A. Namely, there is a measure  $\mu \in \mathcal{P}(A)$  and there exists an absolute constant (called the doubling constant for  $\mathbb{R}$ )  $D \geq 1$  such that for all  $a \in A$  and r > 0,

$$0 < \mu(B(x, 2r)) \le D\mu(B(x, r)) < \infty.$$

According to [\[L98,](#page-45-14) Section 6.13], the constant D for R can be chosen to be 2 × 3 × 4 × 9 5 .

<span id="page-8-0"></span>4.2. **Sparseness.** In this section, we introduce a new notion of the size of sets. Let A ⊂ R be a compact set, there are a lot of ways to describe the size of A, for example, the cardinality, the Lebesgue/Hausdorff measure and the Hausdorff, box, Assouad dimensions. We know that if dimBA > 0 then A must be infinite and the converse is in general not true. The point of this section is to introduce a notion of the size which interpolates between cardinality and fractal dimensions.

<span id="page-8-2"></span>**Definition 4.2.** *Let* l ⊂ R *be a compact set. We see that* l *is (super) sparse near* 0 *if*

$$W(l) = \{k \in \mathbb{N} : l \cap ([2^{-k-1}, 2^{-k}] \cup [-2^{-k}, -2^{-k-1}]) \neq \emptyset\}$$

*has upper (Banach) density* 0*. We call* W(l) *the sparse index of* l *near* 0*. More generally given any* a ∈ l*, we define the sparse index of* l *near* a *by* W(l, a) = W(l − a) *and we say that* l *is (super) sparse near* a *if and only if* l − a *is (super) sparse near* 0*. In general when* l ⊂ R 2 *is contained in a line not parallel with the* Y *-coordinate axis, we define* W(l, a) *as*

$$W(l,a) = W(\pi_Y(l), \pi_Y(a)).$$

It is easy to see that (super) sparseness is insensitive with respect to scaling. That is to say, if W(l, a) has upper natural density 0, then for each real number c 6= 0, W(cl, ca) also has natural density 0. A similar result holds for upper Banach density as well.

Given any set l ⊂ R, we denote |l − l| as its distance set. Intuitively, if |l − l| is sparse near 0 then l cannot be too large. A less restrictive notion is uniform sparseness. That is to say, for each δ > 0, there is an integer N<sup>δ</sup> such that #W(l, a) ∩ [1, . . . , N] ≤ δN for all a ∈ l, N ≥ Nδ. Similar notion of uniform super sparseness can be formulated as well. In particular, if |l − l| is (super) sparse then l is uniformly sparse.

<span id="page-8-1"></span>**Proposition 4.3.** *Given any uniformly sparse set* l ⊂ R, *we have* dimBl = 0. *If* l *is uniformly super sparse then* dim<sup>A</sup> l = 0. *The converse is in general not true. On the other hand, if* l *is finite then it is uniformly super sparse.*

*Proof.* The last conclusion is trivial. We now illustrate the third part. Let l<sup>0</sup> be the set {0} ∪ {2 <sup>−</sup>k}k≥<sup>0</sup> ⊂ [0, 1]. We see that dimBl<sup>0</sup> = 0 but we can see that l<sup>0</sup> is not sparse near 0 and therefore it is not uniformly sparse. Now we consider a general uniformly sparse set, for convenience, let l ∈ [0, 1]. Then we see that the following set has 0 upper natural density uniformly across a ∈ l,

$$W(l,a) = \{k \in \mathbb{N} : |l-l| \cap [2^{-k-1}, 2^{-k}] \neq \emptyset\}.$$

Since l is compact we assume that it is contained in [0, 1]. To bound the upper box dimension of l we shall use Theorem [4.1](#page-7-1) and find a doubling (with doubling constant D > 0) probability measure supported on l. Let a ∈ l be arbitrarily chosen and for any integer n ≥ 0 we can find a nested sequence of intervals a ∈ B(a, 2 −n ) ⊂ · · · ⊂ B(a, 1). Since we assumed that l ⊂ [0, 1] therefore we see that µ(B(a, 1)) = 1. Now we make use of the uniform sparseness of |l − l|. It is clear that if l ∩ B(a, 2−<sup>j</sup> ) \ B(a, 2−j−1) 6= ∅ then j ∈ W(l, a). This means that

 $l \cap B(a,2^{-j}) = l \cap B(a,2^{-j-1})$  if  $j \notin W(l,a)$ . Then we write

$$\mu(B(a,2^{-n})) = \mu(B(a,1)) \prod_{j=0}^{n-1} \frac{\mu(B(a,2^{-j-1}))}{\mu(B(a,2^{-j}))}.$$

If  $j \notin W(l, a)$  then  $l \cap \overline{B(a, 2^{-j}) \setminus B(a, 2^{-j-1})} = \emptyset$  therefore we see that,

$$\frac{\mu(B(a, 2^{-j-1}))}{\mu(B(a, 2^{-j}))} = 1,$$

otherwise if  $j \in W(l, a)$  we can still write

$$\frac{\mu(B(a, 2^{-j-1}))}{\mu(B(a, 2^{-j}))} \ge D^{-1}.$$

Since W(l,a) has natural density 0 uniformly across  $a \in l$ , we see that for all  $\epsilon > 0$  there exist a  $N_{\epsilon}$  such that for all  $a \in l, N \geq N_{\epsilon}$  we have

$$\#W(l,a) \cap [1,N] \le \epsilon N.$$

Then we see that for all  $N \geq N_{\epsilon}$ 

$$\mu(B(a, 2^{-N})) \ge D^{-\epsilon N}.$$

We can cover l with disjoint intervals of length  $2^{-N-1}$  and dentoe the collection of such intervals as  $\mathcal{N}_{N+1}$ , then for any  $I \in \mathcal{N}_{N+1}$  there is a  $a \in I \cap l$  such that  $I \subset B(a,2^{-N})$  and therefore  $\mu(I) \geq D^{-\epsilon(N)}$ . Since  $\mu$  is a probability measure we see that

$$\#\mathcal{N}_{N+1} \leq D^{\epsilon N}$$
.

This implies that  $\overline{\dim}_B l \leq \epsilon \log D/\log 2$ . and because  $\epsilon$  can be arbitrarily chosen we see that  $\overline{\dim}_B l = 0$ . The conclusion for the Asosuad dimension with the assumption of uniform super sparseness follows in a similar way. We will give more details for the Assouad dimension in the proof of Lemma 4.5.

Since the doubling constant D can be chosen independently with respect to l we see that with the uniform sparseness assumption, for each  $\epsilon > 0$  there is an integer  $N_{\epsilon}$  such that

$$N(l, 2^{-n}) \le D^{\epsilon n}$$

for all  $n \geq N_{\epsilon}$ . Therefore, if we have a collection of compact sets  $\{l_i\}_{i\in\mathcal{I}}$  of [0,1] and we assume uniform sparseness uniformly across  $i\in\mathcal{I}$  then for each  $\epsilon>0$  there is an integer  $N_{\epsilon}$  and for all  $n > N_{\epsilon}$ ,  $i\in\mathcal{I}$  we have

$$N(l_i, 2^{-n}) < D^{\epsilon n}$$
.

In general, if we can control W(l,a) individually for all  $a \in l$  then it is possible to say something about the Hausdorff measure of A with respect to a certain gauge function.

<span id="page-9-0"></span>**Proposition 4.4.** Let  $l \subset [0,1]$  be a compact set. Let  $f:[0,\infty) \to [0,\infty)$  be such that for all  $a \in l$ ,

$$\#W(l,a)\cap [1,N]=o_a(f(N))$$
 as  $N\to\infty$ .

We write a gauge function as  $g(x) = \exp(-f(1 - \log x/\log 2))$  for  $x \in (0,1)$ . Then we have  $\mathcal{H}^g(A) < \infty$ .

*Proof.* Since l is compact we can find a doubling probability measure with doubling constant D on it, see Theorem 4.1. Let c>0 be an arbitrarily chosen constant. Then for each  $a\in l$ , because of the sparseness of l around a with a similar argument as in the proof of Lemma 4.3 we see that there exists an integer  $N_a$  such that whenever  $N\geq N_a$  we have

$$\mu(B(a, 2^{-N})) \ge D^{-f(N)/c}$$
.

Since l is compact we see that there is a finite collection of intervals of form  $I_a = B(a, N_a)$  that covers l. By Besicovich's covering lemma( [M99, Chapter 2, Section 7]) we see that there exists a absolute constant C > 0 and for a finite subset A of l such that

$$\sum_{a \in A} D^{-f(N_a)/c} \le \sum_{a \in A} \mu(I_a) \le C.$$

Now we choose  $c = \max\{\log D, 1\}$ . Notice that  $f(N_a) = f(-\log 2^{-N_a}/\log 2)$  and  $2^{-N_a+1}$  is the length of  $D_{k_a}(a)$ . Let  $r_a$  be the length of  $I_a$ , we see that for an absolute constant C > 0,

$$\sum_{a \in A} \exp(-f(1 - \log r_a/\log 2)) \le C.$$

It is clear that we can bound  $\max_{a \in A} r_a$  to be arbitrarily small. This implies that  $\mathcal{H}^g(l) < \infty$ .  $\square$ 

In particular if f(N) = o(N) then we see that  $\dim_H l = 0$ . If  $f(N) = o(N^{\sigma})$  for  $\sigma \in (0,1)$  then we can choose  $g(x) = \exp(-(-\log x)^{\sigma})$ .

Now if  $l \subset [0,1]$  is super sparse near all  $a \in l$  we can say something about its modified Assouad dimension.

<span id="page-10-0"></span>**Proposition 4.5.** Let  $l \subset [0,1]$  be a compact set such that for all  $a \in l$ , l is super sparse near a then

$$\dim_{\mathsf{mA}} l = 0.$$

The converse is in general not true.

*Proof.* The converse part is seen with the same example  $\{0\} \cap \{2^{-k}\}_{k \ge 1}$  as before. To prove the other direction, we first find a doubling measure on l with doubling constant D > 0. Fix an  $\epsilon > 0$ , for each  $a \in l$  there exists  $M_a > 0$  such that whenever  $N > M_a$  and  $k \in \mathbb{N}$  we have

$$\#W(l, a) \cap [k + 1, k + N] < \epsilon N.$$

Now for each  $M \in \mathbb{N}$  we construct the following set

$$l_M = \{ a \in l : M_a = M \}.$$

Then we see that  $\bigcup_{M\in\mathbb{N}} l_M = l$ . For each  $M\in\mathbb{N}$  we want to show that  $\dim_A l_M = 0$  and the result of this lemma will follow.

Now let M be an arbitrarily chosen integer. For each  $a \in l_M$  and two numbers  $k_1, k_2 \geq 1$  such that  $k_2 - k_1 + 1 \geq M$  we want to estimate  $N(B(a, 2^{-k_1}) \cap l_M, 5 \times 2^{-k_2 + 1})$ . We cover  $B(a, 2^{-k_1}) \cap l_M$  with intervals of length  $2^{-k_2 + 1}$  as  $\bigcup_{b \in B(a, 2^{-k_1}) \cap l_M} B(b, 2^{-k_2})$ . Then we can choose a finite subcover and by Vitali's covering theorem we can choose a finite collection of points  $A \subset l_m$  such that

$$B(a, 2^{-k_1}) \cap l_M \subset \bigcup_{b \in A} B(b, 5 \times 2^{-k_2})$$

and for  $b_1, b_2 \in A, b_1 \neq b_2$ 

$$B(b_1, 2^{-k_2}) \cap B(b_2, 2^{-k_2}) = \emptyset.$$

Now for each  $b \in A \subset l_M$  We can write down the following nested sequence of intervals,

$$b \in B(b, 2^{-k_2}) \subset B(b, 2^{-k_2+1}) \subset \cdots \subset B(b, 2^{-k_1}) \subset B(b, 2^{-k_1+1})$$

Then we see that

$$\mu(B(b, 2^{-k_2})) = \mu(B(b, 2^{-k_1+1})) \frac{\mu(B(b, 2^{-k_1}))}{\mu(B(b, 2^{-k_1+1}))} \frac{\mu(B(b, 2^{-k_1-1}))}{\mu(B(b, 2^{-k_1}))} \times \dots \times \frac{\mu(B(b, 2^{-k_2+1}))}{\mu(B(b, 2^{-k_2+1}))} \frac{\mu(B(b, 2^{-k_2}))}{\mu(B(b, 2^{-k_2+1}))}.$$

Since  $k_2 - k_1 + 1 \ge M$  and  $b \in l_M$  we see that

$$\frac{\mu(B(b, 2^{-k_1}))}{\mu(B(b, 2^{-k_1+1}))} \times \cdots \times \frac{\mu(B(b, 2^{-k_2}))}{\mu(B(b, 2^{-k_2+1}))}$$
>  $D^{-\epsilon(k_2-k_1-1)}$ .

Then as a result we see that

$$\mu(B(b, 2^{-k_2})) \ge \mu(B(b, 2^{-k_1+1}))D^{-\epsilon(k_2-k_1+1)}$$

Since for  $b \in A$  the intervals  $B(b, 2^{-k_2})$  are disjoint and  $B(b, 2^{-k_2}) \subset B(a, 2^{-k_1+1})$  we see that

$$\mu(B(a,2^{-k_1+1})) \ge \sum_{b \in A} \mu(B(b,2^{-k_2})) \ge \sum_{b \in A} \mu(B(b,2^{-k_1+1})) D^{-\epsilon(k_2-k_1+1)}.$$

Furthermore we see that  $B(a, 2^{-k_1}) \subset B(b, 2^{-k_1+1})$  and therefore we have the following result

$$\mu(B(a, 2^{-k_1+1})) \ge \sum_{k \in A} \mu(B(a, 2^{-k_1})) D^{-\epsilon(k_2-k_1+1)}.$$

This implies that

$$\#A \le D^{\epsilon(k_2 - k_1 + 1)} \frac{\mu(B(a, 2^{-k_1 + 1}))}{\mu(B(a, 2^{-k_1}))} \le D^{\epsilon(k_2 - k_1 + 1) + 1}.$$

Therefore we see that,

$$N(B(a, 2^{-k_1}) \cap l_M, 5 \times 2^{-k_2+1}) \le D^{\epsilon(k_2-k_1+1)+1}.$$

Since the above holds for all  $a \in l_M$  and all  $k_1, k_2$  such that  $k_2 - k_1 + 1 \ge M$  we see that

$$\dim_{\mathcal{A}} l_M \le \epsilon \frac{\log D}{\log 2}.$$

This implies that  $\dim_A l_M = 0$  since  $\epsilon$  can be arbitrarily small. This concludes the proof.

<span id="page-12-1"></span>4.3. **Dipole set.** Let  $A \subset \mathbb{R}^2$  be a compact subset. Let  $E \subset [0, 2\pi]$  be a  $\delta$ -separated set of directions and for each  $e \in E$  we can find  $x_e, y_e \in A$  such that

$$|y_e - x_e| \in [1/6, 1.5]$$

and  $y_e-x_e$  points towards the direction e. Then we see that  $N(A,\delta)\geq 0.1\sqrt{\#E}$ . To see this, we only need to cover A with disjoint  $\delta$ -cubes and if there is a  $\delta$ -cubes contains M points of form  $x_e$  then the corresponding  $y_e$  are all at least  $0.01\delta$ -separated form each other and therefore  $N(A,\delta)\geq 0.01M$ . On the other hand if non of the  $\delta$ -cubes contains more than M many points of form  $x_e$  then  $N(A,\delta)\geq \#E/M$ . Then we see that for all integer M,

$$N(A, \delta) \ge \max\{0.01M, \#E/M\} \ge 0.1\sqrt{\#E}$$

**Definition 4.6.** Let  $A \subset \mathbb{R}^2$  be a compact subset, the dipole direction set of A is defined as follows,

$$DD(A) = \left\{ \frac{x - y}{|x - y|} : |x - y| \in [1/6, 1.5], x, y \in A \right\}.$$

It is easy to see that when A is compact DD(A) is also compact. We have shown the following lemma.

**Lemma 4.7.** For all compact subset  $A \subset \mathbb{R}^2$ , we have the following result

$$\overline{\dim}_{\mathbf{B}} A \ge 0.5 \overline{\dim}_{\mathbf{B}} DD(A).$$

5. IRRATIONAL ROTATIONS, DISCREPANCY AND TARGET HITTING

<span id="page-12-0"></span>Let  $\alpha \in (0,1)$  be an irrational number. Consider the rotation system  $R_{\alpha}:[0,1] \to [0,1]$  defined as follows,

$$R_{\alpha}(x) = x + \alpha \mod 1.$$

Then for any compact subset  $A \subset [0,1]$ , by Birkhoff's ergodic theorem( [PY98, Theorem 10.6]) we see that for Lebesgue almost all  $x \in [0,1]$ ,

$$\lim_{N \to \infty} \frac{1}{N} \sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(x)) = \lambda(A),$$

where  $\lambda$  is the Lebesgue measure on [0,1]. This implies that when A is small we expect that  $n \geq 0$ ,  $R_{\alpha}^n(x) \in A$  happens not so often. It is known that the circle rotation system with irrational  $\alpha$  is uniquely ergodic therefore it is expected that  $R_{\alpha}^n(0) \in A$  happens not so often. The following result states this intuition more precisely. Notice that the compactness of A is important because we want to use the unique ergodicity. For example we can take  $A = \{\{n\alpha\}\}_{n\geq 1}$  and this is a countable set with Lebesgue measure 0. By construction, W (see below) is equal to the whole set of integer. In this case we know that  $\overline{A} = [0,1]$ .

<span id="page-12-2"></span>**Lemma 5.1.** Let  $A \subset [0,1]$  be a compact set and for any irrational number  $\alpha \in (0,1)$  we construct the following sequence,

$$W = \{k \in \mathbb{N} : R_{\alpha}^{k}(0) = \{k\alpha\} \in A\}.$$

Then the upper Banach density of W is at most  $\lambda(A)$ .

*Proof.* For any > 0, we can cover A with intervals A ⊂ S <sup>i</sup>∈I I<sup>i</sup> such that I is a finite set and

$$\sum_{i\in\mathcal{I}}\lambda(I_i)\leq\lambda(A)+\epsilon.$$

Then we can approximate each 1I<sup>i</sup> with a continuous function f<sup>i</sup> : [0, 1] → [0, 1] such that fi(x) = 1 for x ∈ I<sup>i</sup> and fi(x) = 0 for x /∈ (1 + )I<sup>i</sup> , where (1 + )I<sup>i</sup> is the interval with the same centre as I<sup>i</sup> but its length is equal to (1 + ) times that of I<sup>i</sup> . Then because of the unique ergodicity we see that for each i ∈ I and x ∈ [0, 1),

$$\lim_{N \to \infty} \frac{1}{N} \sum_{i=0}^{N-1} f_i(R_{\alpha}^i(x)) = \int f_i d\lambda.$$

Furthermore the above limit holds uniformly across x ∈ [0, 1). Therefore for each i ∈ I there is a number N<sup>i</sup> which does not depend on x such that for each N ≥ N<sup>i</sup> and x ∈ [0, 1),

$$\frac{1}{N} \sum_{i=0}^{N-1} f_i(R_\alpha^i(x)) \le (1+\epsilon) \int f_i d\lambda \le (1+\epsilon)^2 \lambda(I_i).$$

Now let N = maxi∈I N<sup>i</sup> (this is where we use the finiteness of I) and we see that for any integers a, M such that M ≥ N we see that

$$W \cap [a+1, a+M] \subset \{k \in [a+1, a+M] : \{k\alpha\} \in A\} \subset \bigcup_{i \in \mathcal{I}} \{k \in [a+1, a+M] : \{k\alpha\} \in I_i\}.$$

Since M ≥ N for each i ∈ I we see that

$$\#\{k \in [a+1, a+M] : \{k\alpha\} \in I_i\} \le \sum_{k=0}^{M-1} f_i(R_\alpha^i(R_\alpha^a(0))) \le (1+\epsilon)^2 \lambda(I_i)M.$$

This implies that

$$\#W \cap [a+1, a+M] \le \sum_{i \in \mathcal{I}} (1+\epsilon)^2 \lambda(I_i) M \le (1+\epsilon)^2 (\lambda(A) + \epsilon) M.$$

Since > 0 and M > N can be chosen arbitrarily we see that the upper Banach density of W is at most λ(A).

It is natural to consider what happens when A is small in dimension. For this purpose it is very natural to consider error terms in ergodic limits. To some extends, this is known as the discrepancy theory for irrational rotations. We write α in the form of continued fractions [a1, a2, . . . , ] and let pn/q<sup>n</sup> be its partial fractions. Then we have the following inductive relation

$$q_{-1} = 0, q_1 = 1, q_{n+1} = a_n q_n + q_{n-1}, n \ge 1$$

It is known [\[O21\]](#page-45-16) that for any integer N ≥ 1 there is a unique expansion of the following form

$$N = \sum_{j=0}^{m} b_j q_j,$$

where m is determined by  $q_m \leq N < q_{m+1}$  with integer coefficients

$$b_i \in [0, a_{i+1}]$$
 and  $b_{i-1} = 0$  if  $b_i = a_{i+1}$ 

for all  $j \in \{0, ..., m\}$ . Then for any interval  $[0, x] \subset [0, 1]$  we have the following estimate by [DT97, Corollary 1.64],

$$\left| \frac{1}{N} \sum_{n=0}^{N-1} \mathbb{1}_{[0,x]}(R_{\alpha}^{n}(0)) - x \right| \le D_{N}(\alpha).$$

Here the error term (or discrepancy)  $D_N(\alpha)$  satisfies  $|D_N(\alpha)| \le C \sum_{n \le m} (a_n + b_n)$  for an absolute constant C > 0 that does not depend on the choices of  $\alpha$ , x and N. As a consequence, for any interval  $[x,y] \subset [0,1]$  we see that

$$\left| \frac{1}{N} \sum_{n=0}^{N-1} \mathbb{1}_{[x,y]} (R_{\alpha}^{n}(0)) - (y-x) \right| \le 2D_{N}(\alpha).$$
 (D)

In general, we have  $D_N(\alpha) \to 0$  for  $N \to \infty$ . For some special cases, it is possible to have a better estimate for  $D_N(\alpha)$ . For example, when  $\alpha \in [0,1]$  is a badly approximable number, namely there exists an integer M>0 and the continued fraction  $[a_1,a_2,\dots]$  is such that  $a_i \leq M$  for all integer  $i \in \mathbb{N}$ , then we see that

$$D_N(\alpha) = O_\alpha(N^{-1}\log N).$$

On the other hand, by [DT97, Theorem 1.72], for Lebesgue almost all  $\alpha \in [0, 1]$  we have

$$D_N(\alpha) = O_{\alpha}(N^{-1}\log N(\log\log N)^2).$$

In general, for a given  $\alpha$ , it is hard to determine  $D_N(\alpha)$  and this is one of the most central topics in discrepancy theory. However, see [B15], for two integers p,q>0, in the case when  $\alpha(p,q)=\log p/\log q\notin \mathbb{Q}$  there are numbers  $C(\alpha),c(\alpha)>0$  such that for all integers  $n,m\geq 1$ 

$$\left|\alpha - \frac{m}{n}\right| \ge c(\alpha) \frac{1}{n^{C(\alpha)}}.$$
 (1)

The best known example in this kind is when  $\alpha = \log 2/\log 3$  and in this case, see [R85, proposition and formula (6)(7) on page 160] the above inequality can be written as

$$\left|\alpha - \frac{m}{n}\right| \ge 0.0000000000001 \frac{1}{n^{14.3}}$$

The key point for the inequality (1) is that for any two different integers  $i_1, i_2$  we have

$$|\{i_1\alpha\} - \{i_2\alpha\}| = |i_1\alpha - i_2\alpha - M_1 + M_2|,$$

where  $M_1 = |i_1\alpha|, M_2 = |i_2\alpha|$ . Then we see that

$$|i_1\alpha - i_2\alpha - M_1 + M_2| = |i_1 - i_2| \left| \alpha - \frac{M_1 - M_2}{i_1 - i_2} \right|,$$

as we can assume that  $i_1 > i_2$ , the following inequality holds,

$$|\{i_1\alpha\} - \{i_2\alpha\}| = |i_1 - i_2| \left|\alpha - \frac{M_1 - M_2}{i_1 - i_2}\right| \ge c(\alpha) \frac{1}{i_1^{C(\alpha) - 1}}.$$
 (GAP)

Another deep result in this direction is the following Roth's theorem, see [R55].

<span id="page-15-0"></span>**Theorem 5.2** (Roth). If  $\alpha$  is an algebraic irrational number in (0,1), then for any  $\epsilon > 0$  there exist  $c_{\epsilon} > 0$  such that for all  $m, n \geq 1$ 

$$\left|\alpha - \frac{m}{n}\right| \ge \frac{c_{\epsilon}}{n^{2+\epsilon}}.$$

Now we shall collect the results above and prove the following lemmas.

<span id="page-15-1"></span>**Lemma 5.3.** Let  $A \subset [0,1]$  be a set with  $\overline{\dim}_B A = s < 1$ , then for any irrational number  $\alpha \in [0,1]$  we have the following inequality holds for all  $\epsilon \in (0,1-s)$ ,

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) = O_{\alpha,\epsilon}(ND_N^{1-s-\epsilon}(\alpha)).$$

*In particular if*  $\alpha$  *is a badly approximable number then* 

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) = O_{\alpha,\epsilon}(N^{s+\epsilon} \log N).$$

*Proof.* The in particular part follows easily from the general case by replacing  $D_N(\alpha)$  with  $O_\alpha(N^{-1}\log N)$ . In general case, let N be an integer. We want to find a scale  $r_N>0$  and cover A with  $k_N=N(A,r_N)$  many disjoint  $r_N$ -intervals. Then we can use inequality (D) for each  $r_N$ -interval and sum them up. Denote  $A^{r_N}$  to be the union of the  $r_N$ -covering of A then we see that

$$\sum_{n=0}^{N-1} \mathbb{1}_{A^{r_N}}(R_{\alpha}^n(0)) = Nr_N k_N + O(ND_N(\alpha)k_N).$$

Now we choose  $r_N = D_N(\alpha)$ , notice that  $D_N(\alpha) = o_\alpha(1)$  for all  $\alpha$  so  $r_N$  will be arbitrarily small if N is sufficiently large. Then we see that

$$\sum_{n=0}^{N-1} \mathbb{1}_{A^{r_N}}(R_{\alpha}^n(0)) = O(ND_N(\alpha)k_N).$$

As  $\overline{\dim}_B A = s < 1$ , we see that for any  $\epsilon > 0$ 

$$k_N = O_{\epsilon}(r_N^{-s-\epsilon}).$$

Then the result follows by replacing  $r_N$  with  $D_N(\alpha)$  and the fact that

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) \le \sum_{n=0}^{N-1} \mathbb{1}_{A^{r_N}}(R_\alpha^n(0)).$$

<span id="page-15-2"></span>**Lemma 5.4.** Let  $A \subset [0,1]$  be a set with  $\overline{\dim}_B A = s < 1$ , then for any irrational number of form  $\alpha = \log p / \log q$  with two integers p, q > 0, we have the following inequality holds for all  $\epsilon \in (0, 1-s)$ ,

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) = O_{\alpha,\epsilon}(N^{C(\alpha)(s+\epsilon)}),$$

*where* C(α) > 0 *is a constant depends only on* α*. When* α *is an algebraic irrational number the above holds with* C(α) *being equal to* 1.

**Remark 5.5.** *This lemma applies better in the case when* s *is small. For example if* α = log 2/ log 3 *then when* s < 1/14 *we have the following polynomial bound,*

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) = O(N^{0.95}).$$

*Proof.* Let N be a large integer and we consider the following sequence

$$S_N(\alpha) = \{\{i\alpha\}\}_{i \in [0,N]}.$$

Then it is clear that elements in S<sup>N</sup> (α) never coincide because α is an irrational number. Then by inequality (GAP) we see that there exist positive numbers c(α), C(α) > 0 such that for any x, y ∈ S<sup>N</sup> (α) with x 6= y,

$$|x - y| \ge c(\alpha) N^{-C(\alpha)+1}$$
.

Now we choose r<sup>N</sup> = N <sup>−</sup>C(α)+1 and cover A with k<sup>N</sup> = N(A, r<sup>N</sup> ) many disjoint r<sup>N</sup> -intervals. We denote again the union of those r<sup>N</sup> -intervals as Ar<sup>N</sup> . Then we see that

$$\sum_{n=0}^{N-1} \mathbb{1}_{A^{r_N}}(R_{\alpha}^n(0)) = O_{\alpha}(k_N).$$

This is because each r<sup>N</sup> -interval we use to cover A contains at most Oα(1) many points in S<sup>N</sup> (α). Then because of the dimension requirement of A we see that for any > 0,

$$k_N = O_{\epsilon}(r_N^{-s-\epsilon}).$$

Therefore we see that for a constant C 0 (α) we have

$$\sum_{n=0}^{N-1} \mathbb{1}_{A^{r_N}}(R_{\alpha}^n(0)) = O_{\alpha,\epsilon}(N^{C'(\alpha)(s+\epsilon)}).$$

This proves the general result and the special case about algebraic numbers follows by using Roth's Theorem (Theorem [5.2\)](#page-15-0).

## 6. MOTIVATING EXAMPLES

<span id="page-16-0"></span>In this section we talk about some problems in number theory to motivate later development. The results in this section are covered by those that will appear later. We give proofs here because these problems may be interesting on their own and the method can serve as a model of the arguments later on.

6.1. **Binary expansions for** β −k , k ≥ 0**.** Let k ≥ 0 be an integer and β > 1 be a real number. Consider the number β <sup>−</sup><sup>k</sup> and we can expand it with binary digits. More precisely, for any real number x ∈ [0, 1] there is an element ω = B(x) ∈ {0, 1} <sup>N</sup> such that

$$x = \sum_{i=1}^{\infty} \frac{\omega_i}{2^i}.$$

The choice of such ω is in general not unique. If it happens to be unique then we set ω(x) to be this uniquely determined sequence. Otherwise, it is known that if multiple choices are possible then there are exactly two and one of them is such that ω<sup>i</sup> = 0 for all but finitely many integers i. In this case we set ω(x) to be the terminating sequence, namely ω(x)<sup>i</sup> = 1 for only finitely many i. What we are interested in now are the following sets for k ≥ 0

$$A_k(\beta) = B(\beta^{-k}) = \{i \in \mathbb{N} : \omega(\beta^{-k})_i = 1\}.$$

A lot of questions can be asked about Ak(β). For example, does Ak(β) contains 3-term arithmetic progressions?

<span id="page-17-0"></span>**Theorem 6.1.** *For all* β > 1 *such that* log β/ log 2 *is irrational the following set*

$$W = \{k \in \mathbb{N} : A_k(\beta) \text{ does not have } 3 \text{ term arithmetic progression.} \}$$

*has natural density* 0. *If* log β/ log 2 *is badly approximable (for example the golden ratio* ( √ 5 − 1)/2*) we have the following estimate holds for all* > 0*,*

$$\#W \cap [1, N] = O_{\epsilon}(N^{\epsilon}).$$

*Proof.* Consider now the following set

F<sup>3</sup> = {x ∈ [0, 1] : B(x) does not contain 3 term arithmetic progressions}.

It can be checked that F<sup>3</sup> is closed, ×2 mod 1 invariant and we have

$$\dim_{\mathbf{B}} F_3 = 0.$$

The above result is proven in [\[Y18,](#page-45-19) Theorem 4.1, Theorem 4.4]. In order to increase the readability we briefly explain here the closeness which is crucial to our consideration. The dimension result follows from Szemerédi's theorem together with a direct counting method. F<sup>3</sup> is ×2 mod 1 invariant by construction. In order to show that it is closed we choose a x ∈ [0, 1] \ F3. If x does not have terminating binary expansion then x<sup>i</sup> ∈ [0, 1], x<sup>i</sup> → x if and only if for any N ≥ 1 there is a N<sup>0</sup> ≥ 1 such that for all i ≥ N<sup>0</sup> the binary expansions of x<sup>i</sup> and x share the first N digits. Since the binary expansion of x contains a 3-term arithmetic progression of positions of digit 1, we see that if i is large enough the binary expansion of x<sup>i</sup> contains a 3-term arithmetic progression for positions of digit 1 as well therefore x<sup>i</sup> ∈/ F<sup>3</sup> for all large enough i. Now if x has terminating binary expansion then for the convergence x<sup>i</sup> → x to hold, it is not necessarily true that x<sup>i</sup> and x eventually share arbitrarily long initial digital sequence. However if |x<sup>i</sup> − x| ≤ 2 <sup>−</sup><sup>N</sup> for a large integer N then either their binary expansions share the same first N digits or else x<sup>i</sup> has a long sequence of consecutive digits of 1, for example 0.011111111 is close to 0.1. In any cases, x<sup>i</sup> ∈/ F3. The above argument shows that any limit point of F<sup>3</sup> must belong to F<sup>3</sup> as well and this shows that F<sup>3</sup> is closed.

Let  $K = \{\beta^{-k}\}_{k \geq 0}$  and consider the product set  $K \times F_3$ . Denote the line  $l = \{y = x\}$  in  $\mathbb{R}^2$  and we see that  $A_k(\beta)$  does not contain 3 term arithmetic progression if and only if  $\beta^{-k} \in F_3$  and therefore

$$(\beta^{-k}, \beta^{-k}) \in l \cap (K \times F_3).$$

Consider now the following set which is the same as the set W in the statement of this lemma so we use the same symbol,

$$W = \{k \in \mathbb{N} : (\beta^{-k}, \beta^{-k}) \in l \cap (K \times F_3)\}.$$

For any  $k \in W$ , we want to find a suitable dynamical way mapping  $(\beta^{-k}, \beta^{-k})$  to  $(1, y_k)$  and  $y_k \in F_3$ . Now denote  $M = \lceil \log \beta / \log 2 \rceil$  and we define the following map

$$T(x,y) = (\beta x, y) \text{ if } \log(y/x) - \log \beta > -M \log 2$$

or else

$$T(x,y) = (\beta x, 2^M y).$$

Then it is easy to check that  $T^k(\beta^{-k}, \beta^{-k}) = (1, y_k)$  for  $y_k \in F_3 \cap [2^{-M}, 1]$ . It is also easy to check that

$$\log y_k = (-\log 2^M) R_{\log \beta/\log 2^M}^k(0).$$

If  $\alpha = \log \beta / \log 2^M$  is an irrational number we see that the closure of  $A = \{-\log y_k / \log 2^M\}_{k \in W} \subset [0,1]$  is rather large if W is large. However as  $\log(.)$  is smooth on interval  $[2^{-M},1]$  we see that

$$\overline{\dim}_{\mathbf{B}} A \leq \overline{\dim}_{\mathbf{B}} \log(F_3 \cap [2^{-M}, 1]) = 0.$$

By Lemma 5.3 we have the following result with s = 0,

$$\sum_{n=0}^{N-1} \mathbb{1}_{\overline{A}}(R_{\alpha}^{n}(0)) = O_{\alpha,\epsilon}(ND_{N}^{1-s-\epsilon}(\alpha)).$$

Then for all irrational number  $\alpha$  we see that

$$\sum_{n=0}^{N-1} \mathbb{1}_{\overline{A}}(R_{\alpha}^n(0)) = o_{\alpha}(N).$$

Now if  $k \in W$  then  $R_{\alpha}^{k}(0) \in \overline{A}$  by construction and we see that

$$\#W \cap [0,N] = o_{\alpha}(N).$$

The other part of the conclusion follows similarly by using better estimates for  $D_N(\alpha)$ , see Lemma 5.3.

6.2. **Binary expansions for powers of three.** Similarly we can consider binary expansions of  $3^k, k \ge 0$ . In this case for each integer  $k \ge 0$  the binary expansion of  $3^k$  can be seen as a finite 0, 1 sequence  $\omega(k)$  of length  $\approx k \log 3 / \log 2$ . That is to say

$$3^k = \sum_{i=0}^{\infty} \omega_i(k) 2^i.$$

Again consider the following set

$$A_k = B(3^k) = \{i \in \mathbb{N} : \omega_i(k) = 1\}.$$

Now for each  $k \ge 0$ ,  $A_k$  is a finite set and we can ask whether  $A_k$  contains a 3-term arithmetic progression.

<span id="page-19-0"></span>**Theorem 6.2.** Let  $A_k$  be as above, we consider the following set,

$$W = \{k \in \mathbb{N} : A_k \text{ does not have } 3 \text{ term arithmetic progression.} \}.$$

Then for all  $\epsilon > 0$  we have the following estimate,

$$\#W \cap [1, N] = O_{\epsilon}(N^{\epsilon}).$$

*Proof.* The proof is very similar to that of Theorem 6.1. Now instead of pulling points outwards we push point inwards. Consider now the following set

$$F_3' = \{t \in \mathbb{N} : B(t) \text{ does not contain } 3 \text{ term arithmetic progressions} \}.$$

It can be checked that for any integer  $k \geq 0$ ,  $F_3'/2^k \cap [0,1] \subset F_3$  where  $F_3$  is constructed in the proof of Theorem 6.1. Then let  $K = \{3^k\}_{k \geq 0}$  and we consider the product set  $K \times F_3'$ . Denote the line  $l = \{y = x\}$  in  $\mathbb{R}^2$  and we see that  $A_k$  does not contain 3 term arithmetic progression if and only if  $3^k \in F_3'$  and therefore

$$(3^k, 3^k) \in l \cap (K \times F_3').$$

Now we rewrite the set W as follows.

$$W = \{k \in \mathbb{N} : (3^k, 3^k) \in l \cap (K \times F_3')\}.$$

For any  $k \in W$ , we want to find a suitable dynamical way mapping  $(3^k, 3^k)$  to  $(1, y_k)$  and  $y_k/4 \in F_3$ . Now we define the following map

$$T(x, y) = (x/3, y)$$
 if  $\log(y/x) + \log 3 < \log 4$ 

or else

$$T(x,y) = (x/3, y/4).$$

Then it is easy to check that  $T^k(3^k,3^k)=(1,y_k)$  with  $y_k/4\in F_3\cap [0.25,1]$ . It is also easy to check that

$$\log y_k = (\log 4) R_{\log 3/\log 4}^k(0).$$

Let  $\alpha = \log 3/\log 4$  we see as before that the closure of  $A = \{-\log y_k/\log 4\}_{k\in W} \subset [0,1]$  is rather large if W is large. This time we use Lemma 5.4 and obtain following result,

$$\sum_{n=0}^{N-1} \mathbb{1}_A(R_\alpha^n(0)) = O_\epsilon(N^\epsilon).$$

Then we see that

$$\#W \cap [0,N] = O_{\epsilon}(N^{\epsilon}).$$

<span id="page-20-1"></span>6.3. **Erd ˝os ternary problem.** We can also estimate how many digit ones are there in the binary expansion of 3 k . In [\[DW16\]](#page-44-1) the following conjecture was posed.

<span id="page-20-2"></span>**Conjecture 6.3.** *Let* p, q *be two distinct prime numbers and denote* d<sup>k</sup> *to be the number of digit ones in the* q*-ary expansion of* p k . *Then we have*

$$\lim_{n \to \infty} \frac{d_k}{k} = \frac{1}{q} \frac{\log p}{\log q}.$$

This conjecture is stronger than Erd˝os ternary problem which can be seen by setting p = 2, q = 3. Let m ≤ k log p/ log q be an integer, we write dk,m for the number of digit ones in the first m digits of the q-ary expansion of p k . By [\[DW16,](#page-44-1) Theorem 3], we see that

$$\lim_{m \to \infty} \lim_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m}}{m} = \frac{1}{q}.$$
 (DW)

This is an averaged version of Conjecture [6.3.](#page-20-2) The proof in [\[DW16\]](#page-44-1) uses p-adic analysis and it is purely arithmetic. We note here that it can be reproved with discrepancy estimate as well. It is interesting to see whether the following slightly weaker result (compared with Conjecture [6.3\)](#page-20-2) holds.

<span id="page-20-3"></span>**Conjecture 6.4.** *Let* p, q *be two distinct prime numbers and denote* dk,m *to be the number of digit ones in the first* m *digits of* q*-ary expansion of* p k . *Then we have*

$$\lim_{k \to \infty} \frac{d_{k,m(k)}}{m(k)} = \frac{1}{q},$$

*where* m(k), k ≥ 1 *is a suitable integer sequence non-decreasingly tending to* ∞ *and* m(k) ≤ k log p/ log q *for each* n ≥ 1.

The above conjecture again answers Erd˝os ternary problem. Ideally, one may hope to prove the above conjecture with m(k) = [k log p/ log q] or at least the following averaged result (by switching the order of limits in (DW))

$$\lim_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_k}{k} = \frac{1}{q} \frac{\log p}{\log q}$$

as this would be more directly related with Conjecture [6.3.](#page-20-2) Towards this direction, we shall prove the following averaged version which is linked to Conjecture [6.4](#page-20-3)

<span id="page-20-0"></span>**Theorem 6.5.** *Let* p, q *be two distinct prime numbers and denote* dk,m *to be the number of digit ones in the first* m *digits of* q*-ary expansion of* p k . *Then we have*

$$\lim_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m(k)}}{m(k)} = \frac{1}{q}$$

*for a sequence* m(k), k ≥ 1 *non-decreasingly tending to* ∞ *and* m(k) ≤ k log p/ log q *for each* n ≥ 1.

*Proof.* For concreteness we choose q=2 and p=3. The proofs for other cases are the same. Let  $\epsilon>0$  be a small number which can be chosen arbitrarily. Consider the following set

$$F = \{k \in \mathbb{N} : |d_{k,m(k)}/m(k) - 1/3| \ge \epsilon\}.$$

We will choose  $m(k), k \geq 1$  later. Let  $K = \{2^k\}_{k \geq 0}$  and we consider the product set  $K \times F$ . We will be interested in  $l \cap K \times F$  for  $l = \{x = y\}$ , the diagonal line. For each  $(2^k, 2^k) \in l \cap K \times F$  we can map it to  $\{1\} \times \mathbb{R}$  just as in the proof of Theorem 6.2. As a result we obtain a point  $(1, 3^{\{k \log 2/\log 3\}})$ . We can decompose [1,3) into disjoint intervals (closed on the left and open on the right) of length  $3^{-m(k)+1}$ . Each interval is determined by the first m(k) digits of ternary expansions. More precisely, in each interval, all the numbers have the same first m(k) in their ternary expansion. Notice that since we are working in [1,3), all the numbers are of form  $1,\ldots$  or  $2,\ldots$  in terms of ternary expansion. We have in total  $3^{m(k)}$  many different combinations of m(k) digits. We are interested in the number of digit ones. If m(k) is large, we know that most of sequences over  $\{0,1,2\}$  of length m(k) would have roughly m(k)/3 many digit ones. More precisely, the number of sequences over  $\{0,1,2\}$  of length m(k) with more than  $m(k)(\epsilon+1/3)$  or less than  $m(k)(\epsilon-1/3)$  many digit ones can be bounded from above by

$$C3^{(1-\delta(\epsilon))m(k)}$$
.

where C is an absolute constant and  $\delta(\epsilon)$  is a constant that depends on  $\epsilon$ . In fact we can choose  $\delta(\epsilon) = 0.001\epsilon^2$ . This follows from a Chernoff-type estimate, see [TV, Theorem 1.8]. We denote this collection of intervals determined by above choices of sequence as  $\mathcal{I}$ . We apply the function  $\log_3(.)$  on [1,3) and as a result those intervals of length  $3^{-m(k)}$  are mapped to intervals in [0,1]. Since  $\log_3(.)$  is smooth in [1,3] we see that the length of the images of the intervals are between  $0.001 \times 3^{-m(k)}$  to  $1000 \times 3^{-m(k)}$ . We see that  $3^{k\log 2/\log 3}$  belongs to one of the intervals in  $\mathcal{I}$  therefore  $\{k\log 2/\log 3\}$  belongs to one of the intervals in  $\log_3(\mathcal{I})$ . Now we can apply the discrepancy estimate. For each interval  $J \in \log_3(\mathcal{I})$ , we see that

$$\left| \sum_{i=0}^{N} \mathbb{1}_{J}(\left\{ i \log 2 / \log 3 \right\}) - N\lambda(J) \right| \leq ND_{N}$$

where  $D_N \to 0$  as  $N \to \infty$  and  $\lambda$  is the Lebesgue measure. We replace N by k and denote  $I = \bigcup_{J \in \log_3(\mathcal{I})} J$  (finite union) as a result we see that

$$\sum_{i=0}^{k} \mathbb{1}_{I}(\{i \log 2/\log 3\}) = k\lambda(I) + O(kD_{k}\#\mathcal{I}).$$

As we discussed above,  $\#\mathcal{I} \leq C3^{m(k)(1-\delta(\epsilon))}$  and  $\lambda(I) \leq 1000C3^{-m(k)\delta(\epsilon)}$  therefore we see that

$$\sum_{i=0}^{k} \mathbb{1}_{I}(\{i \log 2/\log 3\}) \le 1000C3^{-m(k)\delta(\epsilon)}k + O(kD_{k}3^{m(k)(1-\delta(\epsilon))}).$$

Now we choose m(k) such that

$$1/D_k \le 3^{m(k)} \le 3/D_k.$$

This is possible because  $D_k \to 0$  as  $k \to \infty$ . As a result  $m(k) \to \infty$  as  $k \to \infty$ . It is easy to check that  $m(k) \le k \log 3/\log 2$  for all large enough k. We see that

$$\sum_{i=0}^{k} \mathbb{1}_{I}(\{i \log 2/\log 3\}) = O(kD_{k}^{\delta(\epsilon)}).$$

As  $\delta(\epsilon)>0$  we see that  $D_k^{\delta(\epsilon)}\to 0$  as  $k\to\infty.$  As a result we see that

$$\{i \in \{1, \dots, k\} : |d_{i,m(k)}/m(k) - 1/3| \ge \epsilon\} = O(kD_k^{\delta(\epsilon)}).$$

Let  $\rho > 0$  be a small number then we see that

$$\{i \in \{(1-\rho)k, \dots, k\} : |d_{i,m(k)}/m(k) - 1/3| \ge \epsilon\} = O(kD_k^{\delta(\epsilon)}).$$

Notice that we can choose the discrepancy estimate  $D_k$  such that  $D_k$  varies slowly in the sense that for each c>1 and  $k_1\geq 1$ ,  $|D_{k_1}/D_{[ck_1]}-1|=c'$ , where c' depends on c and  $c'\to 0$  as  $c\to 1$ . Therefore we see that for  $i\in\{(1-\rho)k\dots,k\}$  we have

$$\frac{m(k)}{m(i)} \frac{d_{i,m(k)} - (m(k) - m(i))}{m(k)} \le \frac{d_{i,m(i)}}{m(i)} \le \frac{d_{i,m(k)}}{m(k)} \frac{m(k)}{m(i)}.$$

For each  $\gamma > 0$ , by choosing  $\rho$  to be small enough ( $\epsilon$  also need to be small) we can achieve that

$$(1-\gamma)\frac{d_{i,m(k)}}{m(k)} \le \frac{d_{i,m(i)}}{m(i)} \le (1+\gamma)\frac{d_{i,m(k)}}{m(k)}.$$

Then we see that for each k

$$\{i \in \{(1-\rho)k, \dots, k\} : |d_{i,m(i)}/m(i) - 1/3| \ge \epsilon + \gamma\} = O(kD_k^{\delta(\epsilon)}).$$

Therefore we see that

$$BAD = \{k \in \mathbb{N} : |d_{k,m(k)}/m(k) - 1/3| \ge \epsilon + \gamma\}$$

has upper natural density 0. Denote  $GOOD = \mathbb{N} \setminus BAD$  we see that

$$\sum_{k=1}^{N} \frac{d_{k,m(k)}}{m(k)} = \sum_{GOOD \cap \{1,\dots,N\}} + \sum_{BAD \cap \{1,\dots,N\}}.$$

By construction we see that

$$\left(\frac{1}{3} - \epsilon - \gamma\right) \#GOOD \cap \{1, \dots, N\} \le \sum_{GOOD \cap \{1, \dots, N\}} \le \left(\frac{1}{3} + \epsilon + \gamma\right) \#GOOD \cap \{1, \dots, N\}$$

and

$$\sum_{BAD\cap\{1,\dots,N\}} \leq \#BAD\cap\{1,\dots,N\}.$$

Since GOOD has full lower natural density, by dividing N we see that

$$\frac{1}{3} - \epsilon - \gamma \le \liminf_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m(k)}}{m(k)} \le \limsup_{N \to \infty} \frac{1}{N} \sum_{k=1}^{N} \frac{d_{k,m(k)}}{m(k)} \le \frac{1}{3} + \epsilon + \gamma.$$

Since  $\epsilon$ ,  $\gamma$  can be arbitrarily small, this concludes the proof.

## 7. FURSTENBERG'S SLICING PROBLEM

<span id="page-23-0"></span>Furstenberg ( [\[F70\]](#page-45-21)) asked a series of questions about disjointness of dynamical systems. In particular, we list some special cases of the results and problems of this kind. The following result appeared in [\[HS12\]](#page-45-22).

**Theorem 7.1** (Hochman-Shmerkin)**.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively. For all real numbers* u, v *such that* uv 6= 0 *we have the following result*

$$\dim_{\mathbf{H}}(uA_2 + vA_3) = \max\{1, \dim_{\mathbf{H}} A_2 + \dim_{\mathbf{H}} A_3\}.$$

Recently the above result was strengthened in [\[S16\]](#page-45-3) and [\[W16\]](#page-45-4) independently.

**Theorem 7.2** (Shmerkin, Wu)**.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively. For all real numbers* u, v *such that* u 6= 0 *we have the following result*

$$\overline{\dim}_{\mathbf{B}}(A_2 \cap (uA_3 + v)) \le \min\{0, \dim_{\mathbf{H}} A_2 + \dim_{\mathbf{H}} A_3 - 1\}.$$

<span id="page-23-3"></span>**Conjecture 7.3** (Furstenberg intersection problem of Cantor sets)**.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively and such that* dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> < 1*. Then the intersection* A<sup>2</sup> ∩ A<sup>3</sup> *contains only rational numbers.*

Here we want to illustrate a possible consequence of the above conjecture. We consider real numbers in [0, 1]. We are interested in the binary and ternary expansions of x ∈ [0, 1]. If x has a terminating binary expansion then it is a rational number, therefore, it either has terminating or eventually periodic ternary expansion similar result holds when we switch the roles of binary and ternary expansions. When x has non-terminating binary and ternary expansions we denote the digit sequences as B(x), T(x) (for binary and ternary respectively) respectively.

**Theorem 7.4.** *Assuming Conjecture [7.3,](#page-23-3) for each* x ∈ [0, 1] \ Q*, if* B(x) *does not have arbitrarily long arithmetic progressions of positions of digit* 1*, then* T(x) *has arbitrarily long arithmetic progressions of positions of digit* 1*.*

*Proof.* The first observation we shall make is that the orbit Or2(x) of x under the ×2 mod 1 action consists of numbers whose binary expansions does not contain longer arithmetic progressions of positions of digit 1 than x does. Then we can see that Or2(x) has upper box dimension 0. This is a consequence of Szemeredi's theorem, for example see [\[Y18,](#page-45-19) Theorem 4.4]. Then a similar argument shows that Or3(x) has upper box dimension at most log 2/ log 3, where Or3(x) is the orbit of x under the ×3 mod 1 action. Since log 2/ log 3 < 1 we see that x ∈ Or3(x) ∩ Or2(x) ⊂ Q. This contradicts the assumption and the result follows.

## 8. SMALL SETS, DIPOLE CONFIGURATIONS

<span id="page-23-2"></span>In this section we study A<sup>2</sup> ∩ (uA<sup>3</sup> + v) when dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> is small.

<span id="page-23-1"></span>**Theorem 8.1.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively and* dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> = s < 1/2*. Then let* l = lu,v = A<sup>2</sup> ∩ (uA<sup>3</sup> + v), u 6= 0 *be the intersection. We have the following result*

$$|l-l|$$
 is super sparse near 0.

*Moreover, we have the following bound which is uniform with respect to* a ∈ N,

$$\#W(|l-l|) \cap [a+1, a+N] = O(N^{27s}).$$

*Proof.* We consider the product set  $K = A_3 \times A_2$ . Then l is, up to rescaling, the same as  $l_K = l' \cap K$  with  $l' = \{y = ux + v\}$ . For convenience we require that u > 1 but we note that the cases for other  $u \neq 0$  are similar. Now we want to show that  $|l_K - l_K|$  is super sparse near 0. We denote  $W_K = W(|l_K - l_K|)$  and we want to show that  $W_K$  has zero upper Banach density. Now for each  $k \in W_K$  we can find  $x_k, y_k \in l_K$  such that

$$|y_k - x_k| \in [2^{-k-1}, 2^{-k}].$$

Without loss of generality we shall assume that the vector  $y_k - x_k$  has positive Y-component. Now let  $\alpha = \log 2/\log 3$  and we can construct the map  $T = \mathbb{R}^2 \times [0,1] \to \mathbb{R}^2 \times [0,1]$ ,

$$T((t_1, t_2), t) = \begin{cases} ((t_1, 2t_2), R_{\alpha}(t)), & \text{if } t + \alpha \le 1\\ ((3t_1, 2t_2), R_{\alpha}(t)), & \text{if } t + \alpha > 1 \end{cases}$$

Now let  $x, y \in \mathbb{R}^2$  be two different points such that the line segment xy is not parallel to the coordinate axis. Then we can find the following sequence of pairs of points in  $\mathbb{R}^2$ ,

$$((x_n, t_n) = T^n(x, 0), (y_n, t_n) = T^n(y, 0))_{n \ge 0}.$$

Now construct the following sequences,

$$(\theta_{1,n}, \theta_{2,n}) = \frac{y_n - x_n}{|x_n - y_n|} \in S^1, \theta_n(x, y) = \log\left(\frac{\theta_{2,n}}{\theta_{1,n}}\right).$$

Then we see that  $\theta_0(x,y) = \log\left(\frac{\theta_{2,0}}{\theta_{1,0}}\right)$  and in general for each integer  $n \geq 1$ ,

$$\theta_n(x, y) = \log 3\{n \log 2 / \log 3\} + \theta_0.$$

Now we apply the above map T for k times with initial pair  $x_k, y_k$  and end up with the pair

$$((x, t_k) = T^k(x_k, 0), (y, t_k) = T^k(y_k, 0)).$$

Then we see that  $\theta_k(x_k, y_k) = \log 3\{k \log 2/\log 3\} + \theta_0(x_k, y_k) \in (\log u, \log u + \log 3)$ . We want to estimate the distance |x-y|, the Y-component of  $y_k - x_k$  lies in  $[2^{-k-1}/\sqrt{2}, 2^{-k}]$ . Therefore we see that the Y-component of y-x lies in  $[0.5/\sqrt{2}, 1]$  thus we see that

$$|y - x| \in [1/6, 1.5].$$

We still have to perform the  $\mod 1$  operation on each coordinate component of x and y. Denote the following doubled set of K

$$\tilde{K} = K \cup (K + (0,1)) \cup (K + (1,0)) \cup (K + (1,1)),$$

then because  $|y-x| \in [1/6, 1.5]$ , we can find  $\tilde{y}, \tilde{x} \in \tilde{K}$  such that

$$\tilde{y} - \tilde{x} = y - x$$
.

For each  $k \in W_K$  we have seen that there is a pair of points  $x, y \in \tilde{K}$  with  $|x - y| \in [1/6, 1.5]$  such that the direction vector y - x has slope

$$_{2/3}$$
{ $k \log 2/\log 3$ }

We denote the map  $e:[0,1]\to S^1$  such that e(t) is the direction vector in  $S^1\subset\mathbb{R}^2$  with slope  $u3^t$ . It is easy to see that this map is smooth therefore it is bi-Lipschitz. Then we see that

$$e\left(\left\{k\log 2/\log 3\right\}_{k\in W_K}\right)\subset DD(K).$$

However the dipole direction set DD(K) has upper box dimension at most 2s < 1 and therefore its Lebesgue measure is 0. By Lemma 5.1  $W_K$  must have upper Banach density 0. For the second conclusion, let N be a large integer and a be an arbitrarily chosen integer. We notice that  $\{k \log 2/\log 3\}_{k \in [a,a+N] \cap W_K}$  consists  $r_N$ -separated points for  $r_N = N^{-13.3}$ , see Lemma 5.4. Let  $\epsilon > 0$  be a small number then for all large enough N we see that

$$\#W_K \cap [a, a+N] \le \left(\frac{1}{r_N}\right)^{2s+\epsilon}$$
.

If we choose  $\epsilon$  to be small enough we see that

$$\#W_K \cap [a, a+N] = O(N^{27s}).$$

The method for proving the above theorem can also be applied to show the following result. Conjecture 7.3 states that  $A_2 \cap A_3$  contains only rational numbers if  $\dim_H A_2 + \dim_H A_3 < 1$ . The following theorem reveals some structural results of  $A_2 \cap A_3$  near rational numbers. The following result will be covered later by Theorem 10.1 but we record here a direct and simple proof for this specific case.

<span id="page-25-1"></span>**Theorem 8.2.** Let  $K = A_3 \times A_2 \subset [0,1]$  be such that  $\dim_H K < 1$ . Then for  $u, v \in \mathbb{Q}$  with  $u \neq 0$ , if  $a \in l = \{y = ux + v\}$  is a rational point then  $l \cap A_3 \times A_2$  is super sparse near a.

*Proof.* If a is a rational point then its  $(\times 3 \mod 1, \times 2 \mod 1)$  orbit contains only finitely many points. Now we assume that  $l \cap K$  is not super sparse near a. Then we can apply a similar argument as in the proof of Theorem 8.1. As a result we can find a point  $x^* \in [0,1]$  (not necessarily in K) and a set of directions  $E \in [0,2\pi]$  such that E has upper box dimension 1 and for each  $e \in E$  we can find a  $y_e \in \tilde{K}$  such that

$$|y_e - x^*| \in [1/6, 1.5].$$

This implies that  $\overline{\dim}_B K \ge 1$  and contradicts the assumption.

#### 9. SINAI'S FACTOR THEOREM: CASINO WITH CLOCKS

<span id="page-25-0"></span>In this section we introduce Sinai's factor theorem. For more details see [W16, Section 6]. For a concrete example, consider a sequence of i.i.d random variables  $\{X_n\}_{n\geq 1}$  with values in  $\{0,1\}$  For any irrational number  $\alpha$  we consider the sequence  $\{X_nR_\alpha^n(0)\}_{n\geq 1}$ . Intuitively, imagine a casino with a clock (which is unrealistic) with only one finger rotating with irrational angular speed ( $+\alpha \mod 1$  system). Whenever a gambler throws a coin with head up then he will check the clock. Then a sample path of the above random sequence would be a series of time a gambler observed. The results in this section can be intuitively stated as follows. For each gambler, almost surely, the time series he observed equidistributes in [0,1], that is, the time series he observed does not depend on whether he is winning or losing. We shall discuss

various different aspects towards the above intuition. Not all the results in this section will be used later in this paper. In fact we will only need Lemma 9.4, Theorem 9.6 and Theorem 9.10.

9.1. **Bernoulli system.** Let  $\Lambda$  be a finite set of symbols and let  $\Omega = \Lambda^{\mathbb{N}}$  be the space of one sided infinite sequences over  $\Lambda$ . We define S to be the shift operator, namely, for  $\omega = \omega_1 \omega_2 \cdots \in \Omega$ ,

$$S(\omega) = \omega_2 \omega_3 \dots$$

Then we take a  $\sigma$ -algebra on  $\Omega$  generated by cylinder subsets. A cylinder subset  $Z \subset \Omega$  is such that  $Z = \prod_{i \in \mathbb{N}} Z_i$  and  $Z_i = \Lambda$  for all but finitely many integers  $i \in \mathbb{N}$ . We construct a probability measure  $\mu$  on  $\Omega$  by giving a probability measure  $\mu_{\Lambda} = \{p_{\lambda}\}_{\lambda \in \Lambda}$  on  $\Lambda$  and set  $\mu = \mu_{\Lambda}^{\mathbb{N}}$ . We require here that  $p_{\lambda} \neq 0$  for all  $\lambda \in \Lambda$ . Then this system is weak-mixing and has entropy  $h(S,\mu) = \sum_{\lambda \in \Lambda} -p_{\lambda} \log p_{\lambda}$ . We call this system a Bernoulli system. We can also introduce a metric topology on  $\Omega$  by defining  $d(\omega,\omega') = \#\Lambda^{-\min\{i \in \mathbb{N}: \omega_i \neq \omega'_i\}}$ . This turns  $\Omega$  into a compact and totally disconnected space. For  $\omega \in \Omega$  and  $r \in (0,1)$ , we use  $B(\omega,r)$  to denote the r-ball around  $\omega$  with radius r with respect to the metric d constructed above.

#### 9.2. Sinai's factor theorem.

**Theorem 9.1** (Sinai's factor theorem). Let  $(X, S, \mu)$  be an ergodic dynamical system. Then any Bernoulli system  $(\Omega, S_B, \nu)$  with  $h(S_B, \nu) \leq h(S, \mu)$  is a factor of  $(X, S, \mu)$ .

Let  $Ber=(\Omega,S,\mu)$  be a Bernoulli system on  $\Omega=\Lambda^{\mathbb{N}}$ . Let  $\alpha\in(0,1)$  be an irrational number. Heuristically, the dynamical system T looks like a stochastic process with a sequence of i.i.d random variables. For any  $B\subset\Omega$  with  $\mu(B)>0$  and  $\omega\in\Omega$  the following set

$$K(\omega, B) = \{k \in \mathbb{N} : S^k(\omega) \in B\}$$

can be realized as randomly constructed by choosing each  $k \in \mathbb{N}$  independently with probability  $\mu(B)$ . Then for any subset  $K' \subset \mathbb{N}$  the chance that  $K(\omega, B) \cap K' = \emptyset$  is  $(1 - \mu(B))^{\#K'}$  and it is small when #K' is large unless  $\mu(B) = 0$  which we assumed not to be the case.

**Definition 9.2.** Let  $(X, S, \mu)$  be a dynamical system and let  $B \subset X$  be a subset. Then we can construct the following sequence

$$K(x,B) = \{k \in \mathbb{N} : S^k(x) \in B\},\$$

and the following set for  $\alpha \in [0, 1)$ ,

$$A_{K(x,B)}(\alpha) = \overline{\{R_{\alpha}^k(0)\}}_{k \in K(x,B)}.$$

<span id="page-26-0"></span>**Lemma 9.3.** Let  $K \subset \mathbb{N}$  be a set with positive upper natural density  $\rho > 0$ . Let  $\alpha \in (0,1)$  be an irrational number. Then  $A_K$  has Lebesgue measure at least  $\rho$ . Furthermore for any Bernoulli system  $Ber = (\Omega, S, \mu)$  and any ball  $B \subset \Omega$  with  $\mu(B) > 0$ , for  $\mu$  almost all  $\omega \in \Omega$ 

$$A_{K\cap K(\omega,B)}(\alpha)$$

*has Lebesgue measure at least*  $\rho$ *.* 

*Proof.* The first conclusion follows from the unique ergodicity of  $([0,1], R_{\alpha}, \lambda)$ , where  $\lambda$  is the Lebesgue measure on [0,1]. Since  $A_K(\alpha)$  is compact we see that if  $A_K(\alpha)$  has Lebesgue measure smaller than  $\rho$ , then its hitting time as a sequence has upper natural density smaller than  $\rho$ , see Lemma 5.1. Now we prove the second conclusion. First we see that  $B = B(\omega, r)$  for a  $\omega \in \Omega$  and

r > 0. We shall assume that  $r = \#\Lambda^{-n}$  for an integer n. Consider the following decomposition of the set of non-negative integers

$$\mathbb{N}(j) = \{an + j : a \ge 0\}, j \in \{0, \dots, n - 1\}.$$

Then we see that there exists a number j such that  $K \cap N(j)$  has upper natural density at least  $\rho/n$ . We consider the following set

$$A_{K\cap N(i)}(\alpha/n)$$
.

It is easy to see that the above set has Lebesgue measure at least  $\rho$ . Then we see that we can actually assume that n = 1. Let  $p = \mu(B)$  and we see that

$$K(\omega, B) = \{k \in \mathbb{N} : S^k(\omega) \in B\},\$$

viewed as a function  $\Lambda^{\mathbb{N}} \to \mathcal{P}(\mathbb{N})$ , can be identified as an i.i.d  $\{0,1\}$ -valued random sequence  $\{X_k\}_{k\geq 1}$  with  $X_k=1$  of probability p and  $X_k=0$  of probability 1-p.

In what follows we write  $A_K(\alpha)$  simply as  $A_K$ . Let  $\delta > 0$  be a small number and let  $I_\delta$  be a  $\delta$ -interval such that  $I_\delta \cap A_K$  has positive Lebesgue measure. In particular  $R_\alpha^k(0) \in I_\delta$  for infinitely many  $k \in K$ . Denote this infinite set as  $K(I_\delta)$ . We see that

$$\#K(\omega, B) \cap K(I_{\delta}) \geq 3$$

for  $\mu$  almost all  $\omega \in \Omega$ . Now we can cover  $A_K$  with finitely many disjoint  $\delta$ -intervals. As a result we see that with probability 1, every  $\delta$ -interval appeared above intersecting  $A_K$  with positive Lebesgue measure intersects  $A_{K(\omega,B)\cap K}$  with at least 3 different points.

Now assume that  $A_{K(\omega,B)\cap K}$  has Lebesgue measure strictly smaller than  $\rho$ . Then in particular  $A_{K(\omega,B)\cap K}$  is a proper subset of  $A_K$ . Since they are closed subsets of [0,1] we see that  $A_K\setminus A_{K(\omega,B)\cap K}$  has positive Lebesgue measure and can be written as

$$\bigcup_{i\geq 1} \left( A_K \setminus A_{K(\omega,B)\cap K}^{2^{-i}} \right)$$

where  $A^{\delta}$  is the open  $\delta$ -neighbourhood of A. Then we can find an i such that

$$A_K \setminus A_{K(\omega,B)\cap K}^{2^{-i}}$$

has positive Lebesgue measure. Now consider the open set  $[0,1] \setminus A_{K(\omega,B)\cap K}^{2^{-i}}$ . Apart from a subset with zero Lebesgue measure, it can be covered by a countable union of intervals  $\{J_l\}_{l\geq 1}$ , see [SS05, Theorem 1.3]. Since  $A_K \setminus A_{K(\omega,B)\cap K}^{2^{-i}}$  has positive Lebesgue measure and  $A_{K(\omega,B)\cap K} \setminus \bigcup_{i\geq 1} J_i$  has zero Lebesgue measure, there exist an interval in  $\{J_l\}_{l\geq 1}$  which we write as I such that  $I\cap A_K$  has positive Lebesgue measure. We claim that  $R_\alpha^k(0)\in I$  at most for two  $k\in K(\omega,B)\cap K$  and would conclude the proof because we saw that this is only possible on a set of zero  $\mu$  measure. Now we prove the claim by contradiction. Assuming the contrary we see that there is an interior point  $x\in I$  such that  $x=R_\alpha^k(0)$  for a  $k\in K(\omega,B)\cap K$ . Therefore we see that  $x\in A_{K\cap K(\omega,B)}$ . Since  $x\in [0,1]\setminus A_{K(\omega,B)\cap K}^{2^{-i}}$  we obtained a contradiction. This shows that, for  $\mu$  almost all  $\omega\in\Omega$ ,  $A_{K(\omega,B)\cap K}$  has Lebesgue measure at least  $\rho$ . This is precisely what we wanted to show.

<span id="page-28-0"></span>**Lemma 9.4.** Consider the Bernoulli system  $(\Omega, S, \mu)$ . Let  $\{B_i\}_{i\in\mathcal{I}}$  be a finite pairwise disjoint family of measurable subsets of  $\Omega$ . Suppose that  $\sum_{i\in\mathcal{I}}\mu(B_i)\geq 1-\delta$  for a  $\delta\in(0,1)$ . Then there exists a set  $\Omega'\subset\Omega$  with full  $\mu$ -measure such that for each  $\omega\in\Omega$  and any integer sequence K of lower natural density  $\rho$  larger than  $\delta$ , there exists an  $i=i(\omega,K)\in\mathcal{I}$  such that

$$A_{K(\omega,B_i)\cap K}$$

has Lebesgue measure at least  $\rho - \delta$ .

*Proof.* For each  $i \in \mathcal{I}$ ,  $K(\omega, B_i)$  can be essentially viewed as a random sequence of integers obtained by deciding to choose each integer independently with probability  $\mu(B_i)$ . It is helpful to have this intuition in mind for what follows. We see that for almost all  $\omega \in \Omega$ , by the ergodicity of Bernoulli systems,

$$d(K(\omega, B_i)) = \mu(B_i),$$

and the sequence of real numbers  $\{R_{\alpha}^k(0)\}_{k\in K(\omega,B_i)}$  equidistributes in [0,1] (we re-enumerate  $K(\omega,B_i)$  with  $\mathbb{N}$ ). This can be seen by considering the dynamical system  $(\Omega\times[0,1],S\times R_{\alpha},\mu\times\lambda)$  ( $\lambda$  is the Lebesgue measure) which is ergodic because it is the product of a weakly mixing and a uniquely ergodic system, see also [W16, Lemma 6.5]. Since  $\mathcal{I}$  is a finite family, we see that for almost all  $\omega\in\Omega$ , for each  $i\in\mathcal{I}$  the above results hold. We denote this full measure set as  $\Omega'$ . We see that for each  $\omega\in\Omega'$ 

$$d(\bigcup_{i\in\mathcal{I}}K(\omega,B_i))\geq 1-\delta.$$

Now let K be an arbitrarily chosen sequence with lower natural density  $\rho > \delta$ , then we see that  $K \cap (\cup_{i \in \mathcal{I}} K(\omega, B_i))$  has lower natural density at least  $\rho - \delta > 0$ . We denote for each  $i \in \mathcal{I}$ ,  $K_i = K \cap K(\omega, B_i)$  and  $\rho_i = \overline{d}(K_i)$ . Then we see that

$$\sum_{i \in \mathcal{T}} \rho_i \ge \rho - \delta.$$

Now if  $\rho_i < (\rho - \delta)\mu(B_i)$  for all  $i \in \mathcal{I}$  we see that

$$(\rho - \delta) \sum_{i \in \mathcal{I}} \mu(B_i) > \sum_{i \in \mathcal{I}} \rho_i \ge \rho - \delta.$$

This implies that  $\sum_{i\in\mathcal{I}}\mu(B_i)>1$  and it is impossible. So we see that there exists an  $i\in\mathcal{I}$  such that  $\rho_i\geq (\rho-\delta)\mu(B_i)$ . Now we denote  $\epsilon=\rho-\delta$ . For this i we see that  $K(\omega,B_i)\setminus K_i$  has lower natural density at most

$$\mu(B_i) - \rho_i \le (1 - \epsilon)\mu(B_i).$$

Now by the equidistribution property we see that for any interval  $I \subset [0,1]$ ,

$$K'' = \{ k \in K(\omega, B_i) : R_{\alpha}^k(0) \in I \}$$

has natural density  $\mu(B_i)|I|$  and therefore if  $|I|\mu(B_i)>(1-\epsilon)\mu(B_i)$  then K'' has natural density strictly larger than  $(1-\epsilon)\mu(B_i)$ . Therefore  $K_i\cap K''$  cannot be empty and thus we have  $I\cap A_{K(\omega,B_i)\cap K}\neq\emptyset$ . This argument works for finite unions of intervals as well. For any finite collection of intervals with disjoint interiors  $I_j, j\in\mathcal{J}$  with total length  $\sum_{j\in\mathcal{J}}|I_j|>1-\epsilon$  we see that

$$\left(\bigcup_{j\in\mathcal{J}}I_j\right)\cap A_{K(\omega,B_i)\cap K}\neq\emptyset.$$

Then we see that  $A^c_{K(\omega,B_i)\cap K}$  is open and has Lebesgue measure at most  $1-\epsilon$ . This is because for any open set  $O\subset [0,1]$ , there exist a countable family  $L_m, m\geq 1$  of intervals with disjoint interior such that  $\sum_m |L_m| = \lambda(O)$ , where  $\lambda$  is the Lebesgue measure, see [SS05, Theorem 1.3]. Then for any  $\eta>0$  we can find a finite collection of those intervals with total length at least  $\lambda(O)-\eta$ . We can apply this argument for  $A^c_{K(\omega,B_i)\cap K}$  and for arbitrary small  $\eta>0$ . As a result we see that  $\lambda(A_{K\cap K(\omega,B_i)})\geq \epsilon$  as required.

<span id="page-29-1"></span>**Theorem 9.5.** Let  $K \subset \mathbb{N}$  be a set with positive upper natural density  $\rho > 0$ . Let  $\alpha \in (0,1)$  be an irrational number. Let  $(X,S,\mu)$  be an ergodic dynamical system with  $h(S,\mu) > 0$ . We can find a Bernoulli factor  $Ber = (\Omega,S_B,\nu)$  of  $(X,S,\mu)$  with  $h(S_B,\nu) = h(T,\mu) > 0$ . We write  $f:X \to \Omega$  to denote the factorization map. Let  $B \subset \Omega$  be a ball such that  $\nu(B) > 0$ . Then for  $\mu.a.e.$   $x \in X$  we construct the following sequence

$$H(x) = \{k \in \mathbb{N} : S^k(f(x)) \in B\}$$

and the following set

$$A_{K\cap H(x)}(\alpha)$$

*has Lebesgue measure at least*  $\rho$ *.* 

*Proof.* We can find a Bernoulli factor  $Ber = (\Omega, S_B, \nu)$  of  $(X, S, \mu)$  with  $h(S_B, \nu) = h(S, \mu) > 0$ . Let  $f: X \to \Omega$  be the factorization map. Suppose we are given an irrational number  $\alpha > 0$  and a sequence  $K \subset \mathbb{N}$  with upper natural density  $\rho > 0$ . Then for any ball  $B \subset \Omega$  with positive  $\nu$  measure we have seen that

$$A_{K(\omega)\cap K}(\alpha)$$

has Lebesgue measure at least  $\rho$  for almost all  $\omega \in \Omega$ . Recall that we constructed  $K(\omega, B)$  as follows,

$$K(\omega, B) = \{k \in \mathbb{N} : S_B^k(\omega) \in B\}.$$

Now let  $x \in X$  and we consider the following set

$$H(x) = \{k \in \mathbb{N} : S^k(x) \in f^{-1}(B)\}.$$

Then we see that for  $\mu$ .a.e  $x \in X$ , H(x) = K(f(x)). Therefore for  $\mu$ -a.e  $x \in X$  we see that

$$A_{K\cap H(x)}(\alpha)$$

has Lebesgue measure at least  $\rho$ . This is what we wanted to show.

<span id="page-29-0"></span>**Theorem 9.6.** Let  $(X, S, \mu)$  be an ergodic dynamical system with  $h(S, \mu) > 0$ . We can find a Bernoulli factor  $Ber = (\Omega, S_B, \nu)$  of  $(X, S, \mu)$  with  $h(S_B, \nu) = h(T, \mu) > 0$ . Denote  $f: X \to \Omega$  to be the factorization map. For a  $\delta > 0$ , let  $B_i, i \in \mathcal{I}$  be a finite disjoint collection of measurable subsets in  $\Omega$  with  $\sum_{i \in \mathcal{I}} \nu(B_i) \geq 1 - \delta$ . Then for  $\mu$  almost all  $x \in X$ , for any integer sequence K with lower natural density  $\rho > \delta$  there exist an  $i \in \mathcal{I}$  such that

$$A_{K\cap H_i(x)}(\alpha)$$
 has Lebesgue measure at least  $\rho - \delta$ ,

where 
$$H_i(x) = \{k \in \mathbb{N} : S^k(x) \in f^{-1}(B_i)\}.$$

*Proof.* The proof is similar to that of Theorem 9.5 but we apply Lemma 9.4 instead of Lemma 9.3. We omit the full detail.

When Ber is a factor of  $(X, S, \mu)$  with the same entropy, then intuitively all the complicities are carried by Ber and therefore the fibres of f should not be too complicated with respect to the map S. The following result expresses this intuition in a clear way. The following result is known as Rohlin's disintegration theorem, and we adopt the version in [S12].

**Definition 9.7.** Let  $f: X \to Y$  be a measurable map between two measurable spaces and let  $\mu$  be a measure on X with projection  $\mu_Y = f\mu$  on Y. We call a collection of measures  $\{\mu_y\}_{y\in Y}$  a system of conditional measures if the following properties hold,

- 1 : For all  $y \in Y$ ,  $\mu_y$  is a measure supported on  $f^{-1}(y)$  and for  $\mu_Y$  almost all  $y \in Y$ ,  $\mu_y$  is a probability measure.
- 2 : We have the law of measure disintegration. For all Borel set  $B \subset X$ , we have

$$\mu(B) = \int \mu_y(B) d\mu_Y(y).$$

If X, Y are also metric spaces (f need not to be continuous) we require further that the following holds for  $\mu_Y$  almost all  $y \in Y$ .

 $3: \mu_y = \lim_{r \to 0} \mu_{f^{-1}(B(y,r))}$ , where the limit is in the weak\* sense and  $\mu_{f^{-1}(B(y,r))}$  is the conditional measure of  $\mu$  on  $f^{-1}(B(y,r))$ , namely, for any Borel set  $B \subset X$  with positive  $\mu$  measure,

$$\mu_{f^{-1}(B(y,r))}(B) = \frac{\mu(B \cap f^{-1}(B(y,r)))}{\mu(B)}.$$

**Theorem 9.8.** Let  $f: X \to Y$  be a measurable map between two metric spaces with corresponding Borel  $\sigma$ -algebra. Then there exists a system of conditional measures.

Then we have the following result due to [W16, Lemma 6.4] which is a direct consequence of the conditional Shannon-McMillan-Breiman theorem, Egorov's theorem and the Portmanteau theorem.

<span id="page-30-0"></span>**Theorem 9.9** (Wu). Let  $(X, S, \mu)$  be an ergodic dynamical system with X being a Borel space. Let  $\mathcal{A}$  be a finite partition of X such that  $\bigvee_{i=0}^{\infty} S^{-i}\mathcal{A}$  generates the sigma-algebra of X. For each  $x \in X$  not on the boundaries of sets in  $\bigvee_{i=1}^{n} S^{-i}\mathcal{A}$ , for each  $n \in \mathbb{N}$  we denote  $A_n(x)$  the unique atom A of  $\bigvee_{i=0}^{n} S^{-i}\mathcal{A}$  such that  $x \in A$ .

If  $\mu$  does not give positive measures to boundaries of  $S^{-i}\mathcal{A}$  for all  $i \in \mathbb{N}$  and  $h(S,\mu) > 0$  then there exist a Bernoulli factor  $(\Omega, S_B, \nu)$  with measurable factorization map  $f: X \to \Omega$  and for each  $\delta > 0$  there exist a  $X_\delta \subset X$  and a constant  $C_\delta$  with the following properties,

- 1 :  $\mu(X_{\delta}) > 1 \delta$ .
- 2 :For all  $x \in X_{\delta}$  and  $n \ge 1$ ,  $\mu_{f(x)}(A_n(x)) \ge C_{\delta} 2^{-n\delta}$  and  $\mu_{f(x)}$  is a probability measure.
- 3 :For all integers  $n \geq 1$ , there exists a measurable set  $B^n_\delta \subset \Omega$  with  $\nu(B^n_\delta) \geq 1 \delta$  and a  $r = r(\delta, n) > 0$  such that for all  $\omega \in B^n_\delta$  and all atoms  $A_n$  we have

$$\frac{\mu(f^{-1}(B(\omega,r))\cap A_n)}{\mu(f^{-1}(B(\omega,r)))} \ge (1-\delta)\mu_{\omega}(A_n).$$

The following result is a variant of [W16, Theorem 6.1].

<span id="page-31-0"></span>**Theorem 9.10.** We adopt the conditions in Theorem 9.9. In addition we let  $\epsilon > 0$  be arbitrarily chosen in (0,1) and  $\alpha$  be an arbitrary irrational number in (0,1). For each  $\delta \in (0,1)$ , there is a constant  $c_{\delta} > 0$  and  $X'_{\delta}$  with full  $\mu$  measure such that the following statement holds:

For all  $n \geq 1$ , all  $x \in X'_{\delta}$  and all  $K \subset \mathbb{N}$  with lower natural density at least  $\rho > 2\delta + \epsilon$ , there is a collection  $\mathcal{M}_n = \mathcal{M}_n(x,K)$  of at most  $c_{\delta}2^{n\delta}$  atoms of  $\vee_{i=0}^n S^{-i}\mathcal{A}$  with the following properties. Denote the union of elements in  $\mathcal{M}_n$  as  $M_n$ . We construct the following sequence

$$K'(x) = \{k \in \mathbb{N} : S^k(x) \in M_n\}.$$

Then the following set has Lebesgue measure at least  $\epsilon$ 

$$A_{K\cap K'(x)}(\alpha) = \overline{\{R_{\alpha}^k(0) : k \in K \cap K'(x)\}}$$

*Proof.* We use Theorem 9.9 to find a set  $X_\delta$  with  $\mu(X_\delta)>1-\delta$ . Then for each integer  $n\geq 1$  we can find  $B^n_\delta$  with  $\nu(B^n_\delta)\geq 1-\delta$  and  $r=r(\delta,n)>0$ . Without loss of generality we shall assume that  $r=d^{-k}$  where d is the number of digits of the Bernoulli system and k is an integer. For each  $\omega\in B^n_\delta$  we have

$$\frac{\mu(f^{-1}(B(\omega,r))\cap A_n)}{\mu(f^{-1}(B(\omega,r)))} \ge (1-\delta)\mu_{\omega}(A_n).$$

Now because of the topology we chose for  $\Omega$ , we see that  $B(\omega,r)$  consists of all sequences in  $\Omega$  with the same first k digits as  $\omega$ . In particular if  $\omega' \in B(\omega,r)$  then  $B(\omega',r) = B(\omega,r)$ . This property reflects the fact that  $\Omega$  is an ultrametric space. Notice that for any Bernoulli system  $(\Omega,S_B,\nu)$ , any ball of positive radius has positive  $\nu$  measure. In particular  $\mu(f^{-1}(B(\omega,r)))>0$  and by properties (2) and (3) in Theorem 9.9, for each  $\omega' \in B^n_\delta \cap B(\omega,r)$  we have

$$\frac{\mu(f^{-1}(B(\omega,r)) \cap A_n)}{\mu(f^{-1}(B(\omega,r)))} = \frac{\mu(f^{-1}(B(\omega',r)) \cap A_n)}{\mu(f^{-1}(B(\omega',r)))} \ge (1-\delta)\mu_{\omega'}(A_n) \ge (1-\delta)C_\delta 2^{-n\delta}$$

whenever  $A_n = A_n(x)$  for some  $x \in X_\delta \cap f^{-1}(\omega')$ . Now it is possible to see that for all x in the set  $X_\delta \cap f^{-1}(B(\omega, r) \cap B^n_\delta)$  we have

$$\frac{\mu(f^{-1}(B(\omega,r)) \cap A_n(x))}{\mu(f^{-1}(B(\omega,r)))} \ge (1 - \delta)C_{\delta}2^{-n\delta}.$$

On the other hand we clearly have

$$\sum_{\text{atoms } A_n} \frac{\mu(f^{-1}(B(\omega, r)) \cap A_n)}{\mu(f^{-1}(B(\omega, r)))} = 1.$$

Since  $\mu$  is not supported on boundaries of any atom we see that  $X_\delta \cap f^{-1}(B(\omega, r) \cap B^n_\delta)$  can intersect at most

$$\frac{2^{n\delta}}{(1-\delta)C_{\delta}}$$

many atoms of  $\bigvee_{i=0}^n S^{-i}\mathcal{A}$  since different atoms can intersect only on boundaries. Now let  $Y(\omega) = X_\delta \cap f^{-1}(B(\omega,r) \cap B^n_\delta)$ . Since there are only finitely many r balls in  $\Omega$  we see that as  $\omega$  varies in  $B^n_\delta$  there are finitely many different sets of form  $Y(\omega)$ . Denote the collection of these sets as  $\{Y_1,\ldots,Y_{N(n)}\}$  where N(n) is an integer. For each  $i \in \mathcal{I} = \{1,\ldots,N(n)\}$ , let  $\Omega(i) \subset B^n_\delta$ 

be the set of form  $B(\omega, r) \cap B^n_{\delta}$  such that  $Y_i = X_{\delta} \cap f^{-1}(\Omega(i))$ . We notice here that the union of all  $Y_i$  is a rather large subset of X, more precisely we have the following result,

$$\mu\left(\bigcup_{i\in\mathcal{I}}Y_i\right) = \mu\left(X_\delta\cap f^{-1}(B^n_\delta)\right) \ge 1 - 2\delta.$$

For each  $i \in \mathcal{I}$  we write the collection of atoms intersecting  $Y_i$  as  $\mathcal{M}_n(i)$  and write their union as  $M_n(i)$ . Then we saw that

$$\#\mathcal{M}_n(i) \le \frac{2^{n\delta}}{(1-\delta)C_\delta}.$$

Now we consider the following sequence for  $x \in X$ ,

$$K(x) = \{ k \in \mathbb{N} : S^k(x) \in X_{\delta} \}$$

by the ergodic theorem we see that for  $\mu$  almost all  $x \in X$ , K(x) has natural density at least  $1 - \delta$ . For each  $i \in \mathcal{I}$  and  $x \in X$  we construct the following set

$$K_i'(x) = \{k \in \mathbb{N} : S^k(x) \in M_n(i)\}$$

and we see that

$$K(x) \cap K'_i(x) = \{k \in \mathbb{N} : S^k(x) \in M_n(i) \cap X_\delta\}$$

$$\supset \{k \in \mathbb{N} : S^k(x) \in Y_i\}$$

$$= \{k \in \mathbb{N} : S^k(x) \in f^{-1}(\Omega(i)) \cap X_\delta\}$$

$$= K(x) \cap K(f(x), \Omega(i)).$$

By Lemma 9.4 and Theorem 9.6 we see that for  $\mu$  almost all  $x \in X$  and any sequence K with lower natural density at least  $2\delta + \epsilon$  there exists an  $i \in \mathcal{I}$  such that

$$A_{K\cap K(x)\cap K(f(x),\Omega(i))}$$

has Lebesgue measure at least  $\epsilon$ . This is because  $K \cap K(x)$  has lower natural density at least  $\delta + \epsilon$  for  $\mu$  almost all  $x \in X$  and  $\sum_{i \in \mathcal{I}} \nu(\Omega(i)) = \mu(B^n_\delta) \geq 1 - \delta$ . This theorem follows since the above argument holds for all  $n \geq 1$  and we can find a full measure set  $X'_\delta \subset X$  which satisfies all our requirements.  $\square$ 

### 10. Large sets, Bernoulli factors

<span id="page-32-1"></span><span id="page-32-0"></span>**Theorem 10.1.** Let  $A_2$ ,  $A_3$  be closed  $\times 2$ ,  $\times 3$  invariant sets respectively and  $\dim_H A_2 + \dim_H A_3 < 1$ . Then let  $l_{u,v} = A_2 \cap (uA_3 + v)$ ,  $u \neq 0$  be an intersection. Then for all  $a \in l_{u,v}$ ,  $l_{u,v}$  is super sparse near a. Moreover, for each  $\gamma > 0$ , the following bound is uniform with respect to  $|u| \in (\gamma, \gamma^{-1})$ ,  $a \in l_{u,v}$ ,  $k \in \mathbb{N}$ ,

$$\#(W(l_{u,v},a)\cap [k+1,k+N]) = o(N).$$

*Proof.* For the moment let  $A \subset \mathbb{R}^2$  be an arbitrary compact set. We define the following function  $g_A : \mathbb{R}^2 \times [0,1] \to \{0,1\}$ . For  $(a,t) \in \mathbb{R}^2 \times [0,1]$ , we assign the value

$$g_A(a,t) = 1$$
 if and only if  $([a + 0.5v_t, a + v_t] \cup [a - 0.5v_t, a - v_t]) \cap A \neq \emptyset$ ,

where we use [x, y] with  $x, y \in \mathbb{R}^2$  for the line segment from x to y and  $v_t$  is the vector with slope  $3^t$  whose Y-projection has length 1. To see that  $g_A$  is measurable it is enough to see that

 $\{g(a,t)=0\}$  is Borel measurable. Let  $(a,t)\in\mathbb{R}^2\times[0,1]$  be such that  $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])\cap A=\emptyset$ . Since A is compact, for each  $\eta\in[0,5,1]\cup[-1,-0.5]$  we see that  $a+\eta v_t\notin A$  and therefore there exists positive number  $r(\eta)>0$  such that  $B(a+\eta v_t,r(\eta))\cap A=\emptyset$ . We know that the segment  $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])$  is compact, therefore there exist positive number r>0 such that  $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])^r\cap A=\emptyset$ , where  $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])^r$  is the r-neighbourhood of  $[a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t]$ . Then it is easy to see that there exist two positive numbers r(a),r(t) such that for each  $(a',t')\in\mathbb{R}^2\times[0,1]$  with |a'-a|< r(a) and |t'-t|< r(t) we have

$$([a+0.5v_{t'}, a+v_{t'}] \cup [a-0.5v_{t'}, a-v_{t'}]) \cap A = \emptyset.$$

This shows that  $\{g_A(a,t)=0\}$  is in fact an open set and therefore  $g_A$  is measurable.

Now let  $A = (A_3 \times A_2) \cup (A_3 \times A_2 + (0, \pm 1)) \cup (A_3 \times A_2 + (\pm 1, 0)) \cup (A_3 \times A_2 + (\pm 1, \pm 1))$  (there are in total 9 translated copies of  $A_3 \times A_2$ ) and  $\alpha = \log 2/\log 3$ . In what follows we omit the subscript A in  $g_A$ .

Suppose the uniform sparseness condition does not hold. We shall restrict to the special case when  $u \in [1,3)$  and the general case follows similarly. We see that there is a positive number  $\rho$ , a sequence  $\{l_k\}_{k\geq 1}$  of lines with slope  $\{u_k\}_{k\geq 1}\subset [1,3)$ , a sequence  $\{a_k\}_{k\geq 1}\subset A_3\times A_2$  of points with  $a_k\in l_k, k\geq 1$  and sequences of integers  $N_k, n_k$  with  $N_k\to\infty$  such that

$$\frac{1}{N_k} \# W(l_k, a_k) \cap [n_k + 1, n_k + N_k] \ge \rho > 0.$$

For convenience, we have written  $W(l_k, a_k)$  for  $W(l_k \cap A, a_k)$ . Since we are always considering the intersection, it is possible to drop the  $\cap A$  without causing confusions. Denote  $t_k = \log u_k/\log 3 \in [0,1)$ . Now we define a dynamical system  $(U,S,\mu)$  according to this initial choice of  $a_k, l_k$ . First we set  $U = [0,1]^2 \times [0,1]$ . Let  $a = (x,y) \in A_3 \times A_2$  and  $\theta \in [0,1)$ 

$$S(a,\theta) = (T((x,y),\theta), R_{\alpha}(\theta)),$$

$$T((x,y),\theta) = \begin{cases} (x,2y \mod 1), & \text{if } \theta + \alpha \le 1\\ (3x \mod 1, 2y \mod 1), & \text{if } \theta + \alpha > 1. \end{cases}$$

We notice that for any  $a \in A$  and any  $t \in [0,1]$  the orbit of (a,t) always lies in  $(A_3 \times A_2) \times [0,1]$ . Having defined the dynamics we now construct a measure. Denote  $x_k = (a_k, t_k)$ . For each k we construct the following measure in  $\mathcal{P}(U)$ .

$$\mu_k = \frac{1}{N_k} \sum_{i=n_k+1}^{n_k+N_k} \delta_{S^i(x_k)}.$$

Then by taking a sub-sequence if necessary we assume that

$$\mu_k \to \mu$$

weakly in  $\mathcal{P}(U)$ . This measure  $\mu$  is not necessarily S-invariant because it might give positive measure on the discontinuities of S. If we identify  $[0,1]^2$  with  $\mathbb{R}^2/\mathbb{Z}^2 = \mathbb{T}^2$  then S is discontinuous precisely at points (a',t') with  $t'=1-\alpha$ . This is where we are about to choose a different multiplication map for the  $[0,1]^2$  component. However it is easy to see that the projection of  $\mu$  onto the [0,1] component is precisely the Lebesgue measure because  $\alpha \notin \mathbb{Q}$  and  $R_\alpha$  is uniquely ergodic. Thus S is  $\mu$ -a.e. continuous and therefore  $\mu$  is S-invariant (see Theorem 3.3, statement

3). Now we take a µ-typical x ∈ U. Suppose that x = (a 0 , t0 ), we want to estimate the following average,

$$\lim_{N \to \infty} \frac{1}{N} \sum_{i=0}^{N-1} g(S^{i}(a', t')).$$

Thus for µ.a.e (a 0 , t0 ) we denote µ<sup>a</sup> 0 ,t<sup>0</sup> to be the ergodic component of (a 0 , t0 ) and we see that,

$$\lim_{N \to \infty} \frac{1}{N} \sum_{i=0}^{N-1} g(S^i(a', t')) = \int g(a, t) \mu_{a', t'}(a, t).$$

Suppose σ(a 0 , t0 ) is the ergodic disintegration measure of µ against the S-invariant σ-algebra we see that

$$\int \int g(a,t)\mu_{a',t'}(a,t)\sigma(a',t') = \int g(a,t)\mu(a,t)$$

$$\geq \lim\sup_{k\to\infty} \frac{1}{N_k} \sum_{i=n_k+1}^{n_k+N_k} g(S^i(x_k))$$

$$\geq \lim\sup_{k\to\infty} \frac{1}{N_k} \#W(l_k,a_k) \cap [n_k+1,n_k+N_k] \geq \rho > 0.$$

In the second step, we have used the fact that {g(a, t) = 1} is a closed set and we also used the Portmanteau theorem ( Theorem [3.3,](#page-6-1) statement 2). For the third step we used the fact that A<sup>3</sup> is ×3 mod 1 invariant and A<sup>2</sup> is ×2 mod 1 invariant. We would get an equality in the third step if the sets A2, A<sup>3</sup> would be strictly invariant under the maps ×2, ×3 respectively. Intuitively we transferred the upper Banach density in our initial data to the upper natural density almost surely along the orbit average. For this reason, for each (a, t) ∈ U we denote W<sup>0</sup> (a, t) to be the following sequence,

$$W'(a,t) = \{k \in \mathbb{N} : g(S^k(a,t)) = 1\}.$$

We see that there is an ergodic component µ<sup>a</sup> 0 ,t<sup>0</sup> such that

$$\int g(a,t)\mu_{a',t'}(a,t) \ge \rho.$$

Consider now the dynamical system (U, S, µ<sup>a</sup> 0 ,t<sup>0</sup>), it is ergodic by construction with the property that for µ<sup>a</sup> 0 ,t<sup>0</sup> almost all (a <sup>00</sup>, t00) ∈ U

$$\lim_{N \to \infty} \frac{1}{N} \sum_{i=0}^{N-1} g(S^i(a'', t'')) \ge \rho.$$

In order to apply Theorem [9.10](#page-31-0) we need to address some issues. We divide the rest of proof into three subsections.

10.1. **Partitions and boundaries.** First we take an initial partition  $\mathcal{A}$  of  $[0,1]^2 \times [0,1]$  by taking

$$A_{i,j} \times C_k$$

where we define for  $(i, j) \in \{0, 1, 2\} \times \{0, 1\}$  the following partition  $\mathcal{B}$  of  $[0, 1]^2$ 

$$A_{i,j} = \left[\frac{i}{3}, \frac{i+1}{3}\right] \times \left[\frac{j}{2}, \frac{j+1}{2}\right],$$

and a partition  $\mathcal{C}$  of [0,1] as  $C_1=[1-\alpha,1], C_2=[0,1-\alpha)$ . We see that  $\bigvee_{i=0}^{\infty}S^{-i}\mathcal{A}$  generates the Borel  $\sigma$ -algebra of  $[0,1]^2\times S^1$  and therefore  $h(S,\mu_{a',t'})=h(S,\mu_{a',t'},\mathcal{A})$ . Our first issue is that  $\mu_{a',t'}$  could give positive measure on boundaries of  $\{S^{-i}\mathcal{A}\}_{i\geq 0}$ . We see that the [0,1] component of  $\mu_{a',t'}$  is  $+\alpha\mod 1$  invariant and thus it is the Lebesgue measure. If  $\mu_{a',t'}$  does give positive measure on boundaries of  $\{S^{-i}\mathcal{A}\}_{i\geq 0}$  then its  $[0,1]^2$  component gives positive measure on boundaries of the  $[0,1]^2$  component of  $\{S^{-i}\mathcal{A}\}_{i\geq 0}$ , which are rectangles with edges that project to either dyadic rational numbers on Y-axis or triadic rational numbers on X-axis. In this case the Y-component of  $\mu_{a',t'}$  is then supported on finitely many rational numbers since it is  $\times 2\mod 1$  invariant and we can focus on the X-component. For the other case, the projection on X-axis does not define a dynamical system. In this case it can be seen that the  $[0,1]^2$  component of  $\mu_{a',t'}$  supports on finitely many horizontal lines with rational X-coordinates. Suppose the former case and the later case can be treated in a similar way. We consider the following dynamical system

$$(A_3 \times [0,1], S_X, \mu_{a',t'}^X).$$

Here  $S_X$  is defined as follows,

$$S_X(x,\theta) = (T_X(x,\theta), R_\alpha(\theta)),$$

$$T_X(x,\theta) = \begin{cases} x, & \text{if } \theta + \alpha \le 1\\ 3x \mod 1, & \text{if } \theta + \alpha > 1, \end{cases}$$

and  $\mu^X_{a',t'}$  is the corresponding projected measure. If  $\mu^X_{a',t'}$  still supports on boundaries we see that the  $[0,1]^2$  component of  $\mu_{a',t'}$  supports on finitely many rational points and this case was already studied in Theorem 8.2. Therefore we can assume that at least one of the X or Y coordinate projections of  $\mu_{a',t'}$  does not support on boundaries and we then perform the following entropy arguments for either  $(U,S,\mu_{a',t'})$  or one of its projections. We only illustrate the argument for  $(U,S,\mu_{a',t'})$  and the arguments for its projections are similar.

10.2. **Zero entropy.** We now consider the case when  $h(S, \mu_{a',t'}) = 0$ . In this case for each integer  $n \geq 1$ , the atoms of  $\vee_{i=0}^n S^{-i} \mathcal{A}$  are of form  $B \times C$  where  $B \subset [0,1]^2$  is a rectangle with dimension  $3^{-n'} \times 2^n$  where n' satisfies  $2^{-n} \leq 3^{-n'} \leq 3 \times 2^{-n}$  (so the rectangle is almost a square) and C is one of the atoms of  $\vee_{i=0}^n R_\alpha^{-i} \mathcal{C}$ . The number of atoms in  $\vee_{i=0}^n R_\alpha^{-i} \mathcal{C}$  is at most  $2^n$  and for each C the number of different atoms  $B \times C$  is between  $2^{2n}/3$  and  $3 \times 2^{2n}$ . Now if the entropy  $\frac{1}{n}H(\mu_{a',t'},\vee_{i=0}^n S^{-i}\mathcal{A})$  is smaller than a given small number  $\epsilon$  for all large enough n then there exist  $\delta(\epsilon) = O(\epsilon)$  such that  $O(2^{\delta n})$  many atoms in  $\vee_{i=0}^n S^{-i}\mathcal{A}$  support at least  $1-\delta$  portion of  $\mu_{a',t'}$  measure.

To see this, let V be a finite set of points of cardinality greater than  $2^n$  and for each  $v \in V$  we give a probability  $p_v \in (0,1)$  such that  $\sum_{v \in V} p_v = 1$ . If the entropy, namely  $-\sum_{v \in V} p_v \log p_v < n\epsilon'$  for a number  $\epsilon' > 0$ , then for another number  $\delta' > 0$  we define the following subset

$$V_{\delta'} = \{ v \in V : p_v \ge 2^{-n\delta'} \}.$$

Then it is easy to see that

$$\sum_{v \in V} p_v(-\log p_v) = \sum_{v \in V_{\delta'}} p_v(-\log p_v) + \sum_{v \notin V_{\delta'}} p_v(-\log p_v) < n\epsilon'.$$

If  $v \notin V_{\delta'}$  then  $-\log p_v > n\delta' \log 2$  and therefore

$$n\epsilon' > \sum_{v \notin V_{\delta'}} p_v(-\log p_v) > \sum_{v \notin V_{\delta'}} n\delta' p_v \log 2.$$

Then we see that

$$\sum_{v \in V_{\delta'}} p_v = 1 - \sum_{v \notin V_{\delta'}} p_v > 1 - \frac{1}{\log 2} \frac{\epsilon'}{\delta'}.$$

On the other hand because  $\sum_{v \in V} p_v = 1$  we see that

$$\#V_{\delta'} < 2^{n\delta'}$$
.

Then we choose  $\delta' = \sqrt{\epsilon'}$  and we see that at least  $1 - \delta'/\log 2$  portion of the measure  $p_v, v \in V$  is supported in a collection of less than  $2^{n\delta'}$  many points in V.

Now we apply the above result to our dynamical system  $(U, S, \mu_{a',t'})$  and denote the collection of those  $O(2^{\delta n})$  atoms in  $\vee_{i=0}^n S^{-i} \mathcal{A}$  as  $\mathcal{M}_n$  and their union as  $M_n$ . We can choose an  $\epsilon > 0$  such that  $\delta = \delta(\epsilon) < \rho$ . Now because  $\mu_{a',t'}$  is an ergodic component of a',t' we see that by the ergodic theorem, for  $\mu_{a',t'}$  a.e  $(a'',t'') \in U$ ,

$$\{k \in \mathbb{N} : S^k(a'', t'') \in M_n\}$$

has natural density at least  $1 - \delta$ . Since  $1 - \delta + \rho > 1$  we see that

$$K = \{k \in \mathbb{N} : S^k(a'', t'') \in M_n\} \cap W'(a'', t'')$$

has natural density at least  $\rho-\delta$ . For each  $k\in K$  we see that  $S^k(a'',t'')\in M_n$  and  $g(S^k(a'',t''))=1$ . Denote  $a_k'',t_k''$  to be the  $[0,1]^2$  and [0,1] components of  $S^k(a'',t'')$  respectively. Then we can find a point  $b_k''\in A$  such that  $|\pi_Y(a_k''-b_k'')|\in [0.5,1]$  and the line segment  $[a_k'',b_k'']$  has slope  $3^{t_k''}$ . This implies that  $|a_k''-b_k''|\in [0.5,\sqrt{2}]\subset [1/6,1.5]$ .

As  $\mathcal{M}_n$  is a collection of at most  $O(2^{\delta n})$  many atoms in  $\vee_{i=0}^n S^{-i}\mathcal{A}$ , the  $[0,1]^2$  component of  $\mathcal{M}_n$  consist at most  $O(2^{\delta n})$  many almost squares, notices that they are not necessary disjoint. We denote the  $[0,1]^2$  component of  $\mathcal{M}_n$  as  $\mathcal{Q}_n$  and we see that for each  $k\in K$ , there exist a  $Q\in\mathcal{Q}_n$  such that  $a_k''\in Q$ . It is also easy to see that  $t_k''=R_\alpha^k(t'')$ . Let  $t^*$  be a limit point of  $\{t_k''\}_{k\in K}$ . Since  $\mathcal{Q}_n$  is a finite collection of closed sets we see that  $\bigcup_{Q\in\mathcal{Q}_n}Q$  s a closed set. Assume that  $\lim_{j\to\infty}t_{k_j}''=t^*$  for a subsequence  $\{k_j\}_{j\in\mathbb{N}}$  of K. Then  $\{a_{k_j}''\}_{j\in\mathbb{N}}$  has a limit point  $a^*$  in  $\bigcup_{Q\in\mathcal{Q}_n}Q$ . Since  $A_3,A_2$  are compact we see that this limit point is contained in  $A_3\times A_2$  as well. Moreover since A is also compact we see that we can assume the sequence  $\{b_{k_j}\}_{j\in\mathbb{N}}$  converges to a limit point  $b^*$  in A and  $|b^*-a^*|\in [1/6,1.5]$  and the line segment  $[a^*,b^*]$  has

slope  $3^{t^*}$ . We have seen that  $A_K = \overline{\{R_\alpha^k(t'') : k \in K\}}$  has Lebesgue measure at least  $\rho - \delta$ , see Lemma 5.1 and Lemma 9.3. Recall the smooth map  $e : [0,1] \to S^1$  constructed in the proof of Theorem 8.1. Then it is easy to see that there exists constant c > 0 such that we can find a set E of directions with Lebesgue measure at least  $c(\rho - \delta)$  such that for each  $e' \in E$  there is a point  $x_{e'} \in A_3 \times A_2$  and  $Q \in \mathcal{Q}_n$  such that  $x_{e'} \in Q$ . Moreover there exists  $y_{e'} \in A$  with distance  $|x_{e'} - y_{e'}| \in [1/6, 1.5]$  and

$$\frac{y_{e'} - x_{e'}}{|y_{e'} - x_{e'}|} = e'.$$

We notice that A and  $A_3 \times A_2$  have the same Hausdorff dimension. For all large enough integers n, we can find at least  $0.5c(\rho-\delta)2^n$  many  $2^{-n}$ -separated directions in E and we denote this collection of direction as  $\mathcal{E}_n$ . By the pigeonhole principle we see that there exists  $Q \in \mathcal{Q}_n$  such that it contains  $O(2^{-\delta n}(0.5c(\rho-\delta)2^n))$  many points of form  $\{x_{e'}\}_{e'\in\mathcal{E}_n}$ . Then the corresponding points  $y_{e'}$  are all at least  $0.5/2^n$ -separated. As this holds for all large enough n we see that this implies that  $\overline{\dim}_B A \geq 1 - \delta$  but we constructed  $\delta = O(\epsilon)$  therefore by letting  $\epsilon$  be small enough we obtain a contradiction because we assumed that  $\dim_H A_3 \times A_2 = \overline{\dim}_B A_3 \times A_2 < 1$ .

10.3. **Positive entropy.** Now finally we can assume that  $(U, S, \mu_{a',t'})$  has positive entropy, that is,  $h(S, \mu_{a',t'}) > 0$ . We saw that for  $\mu_{a',t'}$  almost all  $x = (a'', t'') \in U$ , W'(a'', t'') has lower natural density at least  $\rho$ . Now we want to apply Theorem 9.10. Let  $\delta > 0$  be such that  $\rho > 2\delta$ . Then exists a constant  $c_{\delta} > 0$  and for each  $n \geq 1$  there exist a set  $U_{\delta} \subset U$  with full  $\mu_{a',t'}$  measure such that for each  $x \in U_{\delta}$ , there is a collection  $\mathcal{M}_n$  of at most  $c_{\delta} 2^{\delta n}$  atoms in  $\vee_{i=0}^n S^{-i} \mathcal{A}$  with union  $M_n$  such that

$$A_{W'(a'',t'')\cap\{k\in\mathbb{N}:S^k(x)\in M_n\}}$$

has Lebesgue measure at least  $\rho - 2\delta$ . Then the rest of the argument is the same as that of the zero entropy case.

### 11. LARGER SET, DIMENSION DECOMPOSITIONS

<span id="page-37-0"></span>We have discussed in Section 1.2 that for the case when  $\dim_H A_2 + \dim_H A_3 > 1$ , one cannot expect sparseness in the sense of Definition 4.2 to hold for  $A_2 \cap A_3$ . Here we shall discuss a certain way to decompose  $A_2 \cap A_3$  into subsets which are super sparse in the sense of Definition 4.2. We notice that it is always possible to decompose any set into a union singletons. So what makes the decomposition discussed at the end of Section 1.2 special is that we can index the components of the decomposition in a certain uniform way which can be realized as a Cantor set with a certain dimension.

First, let  $A_2, A_3$  be as stated in Section 3.5 and  $\dim_H A_2 + \dim_H A_3 = s \in [1, 2]$ . Moreover suppose that there exist two closed  $\times 2 \mod 1$  invariant sets  $A_2', A_2''$  such that  $A_2 = A_2' + A_2'' \mod 1$ . Suppose that  $\dim_H A_2' + \dim_H A_3 < 1$ . Then we can decompose  $A_2 \cap A_3$  into everywhere super sparse components indexed by  $A_2''$ . Now we show the details. Let  $l_{u,v}$  be the line segment  $\{y = ux + v\} \cap [0,1]^2$ . For now we ignore the  $\mod 1$  actions and consider  $A_2, A_3$  as perodic subsets in  $\mathbb{R}^2$ . Then we see that

$$l_{u,v} \cap (A_3 \times A_2) = l_{u,v} \cap (A_3 \times (A_2' + A_2''))$$

<span id="page-38-1"></span>

FIGURE 1. An illustration

$$= \bigcup_{t \in A_2''} l_{u,v} \cap (A_3 \times (A_2' + t))$$

$$= \bigcup_{t \in A_2''} (l_{u,v} + (0, -t)) \cap (A_3 \times A_2') + (0, t)$$

Notice that in  $\mathbb{R}^2/\mathbb{Z}^2$ ,  $l_{u,v}+(0,-t)$  might not be a line segment but a finite union of line segments. Since  $\dim_H A_3 + \dim_H A_2' < 1$  we see that for each  $t \in A_2''$ ,  $(l_{u,v}+(0,-t)) \cap (A_3 \times A_2')$  is everywhere super sparse. Since sparseness does not change under translations we see that

$$l_{u,v,t} = l_{u,v} \cap (A_3 \times (A_2' + t))$$

is everywhere super sparse. Thus  $\bigcup_{t\in A_2''}l_{u,v,t}$  is the required decomposition. There is a more geometric way of viewing this decomposition which is already suggested in the above argument. We see that for each  $t\in A_2''$ ,  $l_{u,v,t}$  is a translated copy of  $(l_{u,v}+(0,-t))\cap (A_3\times A_2')$ . In this way, we can consider  $A_3\times A_2'$  as a fixed set and in order to obtain  $l_{u,v}\cap (A_3\times A_2)$  it is enough to construct the intersections  $l_{u,v}+(0,-t))\cap (A_3\times A_2')$  for each  $t\in A_2''$ . See Figure 1 for an illustration.

The above discussion holds only in the case when  $A_2$  can be written as a sum set of two closed  $\mod 1$  invariant sets. This seems to be rather restrictive. We shall see that the discussion above enjoys a great amount of generality.

<span id="page-38-0"></span>**Lemma 11.1.** Let  $A_2 \subset [0,1]$  be a closed  $\times 2 \mod 1$  invariant set with  $\dim_H A_2 = s \in (0,1]$ . Let s' < s be a fixed number. Then for each  $\epsilon > 0$ , there exists  $m \in \mathbb{N}$ , two closed  $\times 2^m \mod 1$  invariant sets  $A_2'$ ,  $A_2''$  such that

$$A \subset A_2' + A_2'' \mod 1$$

and

$$|\dim_{\mathrm{H}} A_2' - s'| \le \epsilon, \dim_{\mathrm{H}} A \ge \dim_{\mathrm{H}} A_2' + \dim_{\mathrm{H}} A_2'' - \epsilon.$$

*Proof.* Since  $A_2$  is  $\times 2 \mod 1$  invariant we see that

$$A_2 \subset \frac{1}{2}A_2 \cup \left(\frac{1}{2}A_2 + \frac{1}{2}\right).$$

Then  $A_2$  is a sub-self-similar set with respect to the following IFS,

$$f_1: x \in [0,1] \to \frac{1}{2}x, f_2: x \in [0,1] \to \frac{1}{2}x + \frac{1}{2}.$$

Now we construct a binary tree T associated with  $A_2$ . We take the root to be [0,1], the vertices of T are precisely the dyadic intervals intersecting  $A_2$  and the tree is constructed according to the ancestry of dyadic intervals. Precisely, for each  $k \in \mathbb{N}$  we consider the following collection of intervals

$$\mathcal{D}_k = \{ [l2^{-k}, (l+1)2^{-k}] : l \in \{0, \dots, 2^k - 1\} \}.$$

Then for each  $D_k \in \mathcal{D}_k$  such that  $D_k \cap A_2 \neq \emptyset$  we add it to the (level k) vertex set of T. For each pair of intervals  $D_{k+1} \subset D_k$  such that  $D_{k+1} \cap A_2 \neq \emptyset$  we draw a edge between  $D_{k+1}$  and  $D_k$  inside T. This tree T is sub-self-similar in the sense that if we take any vertex v of T and consider the binary subtree  $T_v$  of T rooted at v, then for any infinite path in  $T_v$  started with v, which can be written as sequence in  $\{l,r\}^{\mathbb{N}}$  according to the left or right branch we choose for constructing the path, the same path exists also in T started with the root of T. We call the tree T to be the associated tree of  $A_2$ , and we easily see that this procedure can be reversed in the sense that given any sub-self-similar tree T' we can find uniquely a sub-self-similar set T' whose associated tree is precisely T'. We then call T to be the limit set of T'.

Now let M be large enough such that the number  $N_M$  of intervals in  $\mathcal{D}_M$  intersecting  $A_2$  satisfies

$$2^{(s-\epsilon/2)M} \le N_M \le 2^{(s+\epsilon/2)M}.$$

Then we take this collection of  $N_M$  intervals and construct a self-similar set with scaling ratio  $2^{-M}$ . This can be seen as first take the subtree  $T_M$  up to vertices of level M, then for each vertex v of  $T_M$  with level M (leaves) we put a copy of  $T_M$  rooted at v. We can do this iteratively and as a result we obtained a self-similar tree  $\tilde{T}$  whose limit set is a self-similar set  $\tilde{A}_2$  such that  $A_2 \subset \tilde{A}_2$  and

$$s \le \dim_{\mathrm{H}} \tilde{A}_2 \le s + \frac{\epsilon}{2}.$$

It is also possible to see that  $\tilde{A}_2$  can be represented in the following way with a digit set  $D \subset \{0, \dots, 2^M - 1\}$ ,

$$\tilde{A}_2 = \left\{ \sum_{i \ge 1} a_i / 2^{Mi} : a_i \in D \subset \{0, \dots, 2^M - 1\} \right\}.$$

For each integer *N* denote

$$D(N) = D + 2^{M}D + \dots + 2^{NM-M}D$$

then we see that

$$\tilde{A}_2 = \left\{ \sum_{i \ge 1} a_i / 2^{NMi} : a_i \in D(N) \right\}.$$

For each  $n \in \{0, \dots, N-1\}$  We write  $D_I = D + \dots + 2^{nM}D, D_{II} = 2^{(n+1)M}D + \dots + 2^{NM-M}D$  then we see that

$$\tilde{A}_2 = \left\{ \sum_{i \ge 1} a_i / 2^{NMi} : a_i \in D_I \right\} + \left\{ \sum_{i \ge 1} a_i / 2^{NMi} : a_i \in D_{II} \right\} \mod 1.$$

Now we write  $A_I$  for the first term on the right hand size in the sum and  $A_{II}$  for the second term. It is easy to see that  $A_I, A_{II}$  are closed  $\times 2^{NM} \mod 1$  invariant sets. A straightforward counting shows that

$$\#D_I = \#D^{n+1}, \#D_{II} = \#D^{N-n-1},$$

thus in particular we see that

$$#D_I#D_{II} = #D(N).$$

We see that  $\dim_H A_I + \dim_H A_{II} = \dim_H \tilde{A}_2$ . Therefore we see that

$$\dim_{\mathrm{H}} A_I + \dim_{\mathrm{H}} A_{II} \le s + \frac{\epsilon}{2}.$$

Moreover we have

$$\dim_{\mathbf{H}} A_I = \frac{n}{N} \dim_{\mathbf{H}} \tilde{A}_2.$$

Then we can choose a suitable pair n, N such that

$$s' - \epsilon \le \frac{n}{N} \dim_{\mathbf{H}} \tilde{A}_2 \le s' + \epsilon.$$

The result follows by taking m = NM and  $A'_2 = A_I, A''_2 = A_{II}$ .

#### 12. FURTHER REMARKS AND PROBLEMS

12.1. **Casinos with multidimensional clocks.** In this paper we only considered problems related with intersections between two invariant sets. One reason is that in Theorem 9.10 we coupled a Bernoulli system with an irrational rotation on the unit circle. There is no problem if we replace the irrational rotation with an irrational torus rotation. Let  $\mathbb{T}^k$  be the unit torus. We view it as  $[0,1]^k$ . Suppose that  $\alpha_1, \ldots, \alpha_k$  are irrational numbers which are linearly independent over the field of rational numbers. Then the action

$$(x_1,\ldots,x_k)\to (x_1+\alpha_1\mod 1,\ldots,x_k+\alpha_k\mod 1)$$

is an irrational torus rotation. Like its one dimensional brother, irrational torus rotations are uniquely ergodic with the Lebesgue measure. One can also study discrepancy estimates, see [DT97]. All results in Section 9 can be generalized in this way. Let  $p_1,\ldots,p_k$  be  $k\geq 2$  integers such that  $1,\log p_2/\log p_1,\ldots,\log p_k/\log p_1$  are linearly independent over the field of rational numbers. In the proof of Theorem 10.1, we used the fact that  $1,\log 2/\log 3$  are linearly independent over rationals to construct the circle rotation  $+\log 2/\log 3 \mod 1$ . Arguing with the same manner, we can consider  $l\cap A_{p_1}\times\cdots\times A_{p_k}$  with a line l in  $\mathbb{R}^k$  which is not parallel with the

coordinate axis. We also assume that l is not contained in any subspaces generated by coordinate axis, otherwise we can drop some of  $A_{p_1}, \ldots, A_{p_k}$ . To see how to obtain a torus rotation, let  $(x_1, \ldots, x_k, \theta_2, \ldots, \theta_k) \in [0, 1]^{2k-1}$ , we define the following map (which can be viewed as a higher dimensional version of the map T defined in the proof of Theorem 10.1)

$$T(x_1, \ldots, x_k, \theta_2, \ldots, \theta_k) = (y_1, \ldots, y_k, \{\theta_2 + \log p_2 / \log p_1\}, \ldots, \{\theta_k + \log p_k / \log p_1\})$$

where  $y_1, \ldots, y_k$  are determined as follows

$$y_1 = \{p_1x_1\}$$

and for each  $i \in \{2, \ldots, k\}$ ,

$$y_i = \begin{cases} x_i & \text{if } \theta_i - \log p_1 > 0\\ \{p_i x_i\} & \text{else.} \end{cases}$$

Now we allow the direction vector of l range inside  $S^{k-1}$  whose coordinate components are contained in  $(\delta, 1-\delta)$  where  $\delta>0$  can be arbitrarily chosen. Then if  $l\cap A_{p_1}\times\cdots\times A_{p_k}$  is large (in terms of sparseness which can be defined similarly for lines in  $\mathbb{R}^k$ ), by using the torus rotation with vector  $(\log p_2/\log p_1,\ldots,\log p_k/\log p_1)$  we see that  $A_{p_1}\times\cdots\times A_{p_k}$  would have dimension at least k-1, the dimension of  $S^{k-1}$ . Therefore we can upgrade Theorem 10.1 for intersections among more than two sets. As the main technical steps are the same for all  $k\geq 2$ , we only illustrated the proof for k=2 in which case we have a better visualization. To be precise, we state the following higher dimensional version of Corollary 1.2.

**Corollary 12.1.** Let  $k \geq 2$  be an integer. Let  $A_{p_1}, \ldots, A_{p_k}$  be k closed invariant subsets of [0,1] with respect to  $\times p_1 \mod 1, \times p_2 \mod 1 \ldots$  respectively. Assume that  $\log p_i / \log p_1$  for  $i \in \{2, \ldots, k\}$  are irrational numbers which are linearly independent over the field of rational numbers. Suppose that  $\sum_{i=1}^k \dim_{\mathrm{H}} A_{p_i} < k-1$  then for each 2k-tuple  $u_1, \ldots, u_k, v_1, \ldots, v_k$  of non-zero real numbers we have

$$\overline{\dim}_{\mathbf{B}} \cap_{i=1}^k (u_i A_{p_i} + v_i) = 0.$$

Moreover, let  $\delta > 0$  be an arbitrarily chosen positive number and suppose that  $\delta < |u_i| < \delta^{-1}$  for each  $i \in \{1, ..., k\}$ . Then for each  $\epsilon > 0$ , there is an integer  $N_{\epsilon} > 0$  such that

$$N(\cap_{i=1}^{k} (u_i A_{p_i} + v_i), 2^{-N}) \le N^{\epsilon}$$

for all  $N \geq N_{\epsilon}$ . The choice of  $N_{\epsilon}$  does not depend on  $u_i, v_i$ .

12.2. **Beyond dimension zero: sparseness.** In Section 4.2 we discussed various properties of Sparseness. In particular, we showed that being sparse is a strictly stronger property than having dimension 0. There are still questions to be asked. The first question concerns pointwise sparseness and the upper box dimension.

**Question 12.2.** Let  $l \subset [0,1]$  be compact and (super) sparse near all  $a \in l$ . Does such a l necessarily have (Assouad) upper box dimension 0?

The main obstruction is that although l is sparse near all  $a \in l$ ,  $\#W(l,a) \cap [1,N] = O_a(N)$  is not uniform across  $a \in l$ . We can also ask the following question which is in some sense stronger than the above one.

**Question 12.3.** Let  $l \subset [0,1]$  be compact and l-l is not sparse near 0. Is it necessarily true that l is not sparse near some  $a \in l$ ?

12.3. **Target hitting estimates.** The discussions in Section 5 can be generalized. However, in general cases we have not defined a good notion of discrepancy. Let X be a compact metric space with finite upper box dimension. Denote Iso(X) to be the space of isometric maps from X to itself. We put the  $C^{\infty}$ -topology on Iso(X). Let  $G \subset Iso(X)$  be a compact subgroup with Haar measure  $\mu_G$ . In this case one of the question to ask is the following conjecture.

**Conjecture 12.4.** Let  $X, G, \mu_G$  be as above. There is a subset  $G' \subset G$  with full  $\mu_G$  measure such that for each  $g \in G'$  and  $A \subset X$  with  $\overline{\dim}_B A \in [0, \overline{\dim}_B X)$  we have the following target hitting estimate for all  $x \in X$  and  $\epsilon > 0$ ,

$$\#\{k \in \mathbb{N} : g^k(x) \in A\} \cap [1, N] = O_{x,\epsilon}(N^{s/\overline{\dim}_B X + \epsilon}).$$

12.4. Some number theory problems. Notice that Theorem 6.1 still holds when we consider 4 instead of 3 terms progressions. More generally for any integer  $n \geq 3$  we can consider n terms arithmetic progressions in  $A_k(\beta)$ . It is interesting to ask whether Theorem 6.1 holds when we consider arbitrarily long arithmetic progressions. We therefore formulate the following conjecture.

**Conjecture 12.5.** *For all*  $\beta > 1$  *such that*  $\log \beta / \log 2$  *is irrational, the following set* 

 $W = \{k \in \mathbb{N} : A_k(\beta) \text{ does not have arbitrarily long arithmetic progressions}\}$ 

has natural density 0.

Notice that the above conjecture holds when  $\beta$  is an integer such that  $GCD(\beta,2)=1$ , because in this case for all  $k\geq 1$ ,  $\beta^{-k}$  has an eventually periodic binary expansion and  $W=\{0\}$ . We also note that given a set  $A\subset [0,1]$  with Lebesgue measure 0, then for Lebesgue almost all  $\alpha\in (0,1)$ ,  $\{R_{\alpha}^k(0)\}_{k\geq 1}\cap A=\emptyset$ . If A has Hausdorff dimension s<1 then for all  $\alpha\in (0,1)$  apart from a set of Hausdorff dimension at most s,  $\{R_{\alpha}^k(0)\}_{k\geq 1}\cap A=\emptyset$ .

Similarly, we can consider Theorem 6.2, the ideal result of this kind would be  $\#W < \infty$  which is the statement of Conjecture 1.1, that is, all but only finitely many powers of 3 contain 3-term arithmetic progressions of digit 1 in their binary expansions. This problem is perhaps as hard as the Erdős ternary conjecture which says that all but only finitely many powers of 2 contain digit 1 in their ternary expansions. We ask here a seemingly simpler problem which is natural to ask since we have shown the bound  $O_{\epsilon}(N^{\epsilon})$  for each  $\epsilon > 0$ .

**Conjecture 12.6.** *Under the conditions in Theorem* 6.2,

$$\#W \cap [1, N] = O(\log N).$$

12.5. **Bernoulli factors, finer structures.** The discussions in Section 9 apply to general dynamical systems. The idea is that a general dynamical system with positive entropy has a certain sense of randomness which is driven by a Bernoulli factor. Towards this direction, there is a recent result which confirms this idea more strongly.

**Theorem** (Theorem A in [A18]). Let  $(X, T, \mu)$  be an ergodic invertible dynamical system. For each  $\epsilon > 0$  one can find a measurable isomorphism  $f: (X, T, \mu) \to (B \times Y, T_B \times T_Y, \mu_B \times \mu_Y)$   $(f, f^{-1}$  are

*both factorization maps) such that* (B, TB, µB) *is a (two sided) Bernoulli system and* (Y, T<sup>Y</sup> , µ<sup>Y</sup> ) *has entropy at most* .

We cannot say more about the system (Y, T<sup>Y</sup> , µ<sup>Y</sup> ) other that its entropy for general ergodic dynamical system (X, T, µ). In Section [10](#page-32-1) we constructed a special dynamical system (U, S, µ<sup>a</sup> 0 ,t<sup>0</sup>), this system is not invertible therefore we cannot apply the above result directly but it does indicate some other approaches to the Furstenberg's slicing problem.

12.6. **Dimension results of Furstenberg's slicing problem.** Here in this subsection, by using 'statement' we mean a mathematical sentence that has not been fully proven but we think it is perhaps not hard to find a proof. In Sections [8,](#page-23-2) [10](#page-32-1) and [11](#page-37-0) we discussed the sparseness of A2∩A<sup>3</sup> depending on the value of dim<sup>H</sup> A2+dim<sup>H</sup> A3. In Section [4.2](#page-8-0) we showed that sparseness implies smallness of fractal dimensions. Combining these two parts we can obtain dimension results about A<sup>2</sup> ∩ A<sup>3</sup> as discussed in Section [1.2.](#page-1-0) However, we want to point out that it is probably possible to extend a method in [\[W16\]](#page-45-4) to show the following statement. We call it a statement because we will not provide a detailed proof, instead, we will only provide a sketch of the main idea.

<span id="page-43-0"></span>**Statement 12.7.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively and* dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> < 2*. Then let* lu,v = A<sup>2</sup> ∩ (uA<sup>3</sup> + v), u 6= 0 *be the intersection. Then*

$$\dim_{\mathbf{A}} l_{u,v} \le \min\{0, \dim_{\mathbf{H}} A_2 + \dim_{\mathbf{H}} A_3 - 1\}.$$

*Sketch of the idea.* Here we adopt all definitions and notations in [\[W16,](#page-45-4) Section 4.2] and we write our argument in such a way that once we replace the CP-chain construction in [\[W16,](#page-45-4) Section 4.2] with ours then Statement [12.7](#page-43-0) probably follows. We start with the 11th line of [\[W16,](#page-45-4) Section 4.2]. Now instead of having dimBE = γ > 0 we shall require that dim<sup>A</sup> E = γ > 0. Now there are sequences of integers mk, n<sup>k</sup> and points e<sup>k</sup> ∈ E such that n<sup>k</sup> → ∞ and

$$\lim_{k \to \infty} \frac{\log N_{\alpha^{n_k + m_k}}(B(e_k, \alpha^{m_k}))}{-n_k \log \alpha} = \gamma.$$

Now define the following measure on B(ek, αm<sup>k</sup> ),

$$\mu_k = \frac{1}{N_{\alpha^{n_k+m_k}}(B(e_k,\alpha^{m_k}))} \sum_{u \in \Lambda^{n_k+m_k}: [u] \cap B(e_k,\alpha^{m_k} \neq \emptyset)} \delta_{x_u},$$

where x<sup>u</sup> is some point on [u] ∩ B(ek, αm<sup>k</sup> ). Then we define

$$P_k = \frac{1}{N_{\alpha^{n_k+m_k}}(B(e_k,\alpha^{m_k}))} \sum_{u \in \Lambda^{n_k+m_k}: [u] \cap B(e_k,\alpha^{m_k} \neq \emptyset)} \delta_{\mu_k,x_u,t_0}$$

and (this is the modification part)

$$Q_k = \frac{1}{n_k} \sum_{i=m_k}^{n_k + m_k - 1} \hat{M}^i P_k.$$

What remains to show is that Qk, k ≥ 1 has a weak \*-limit Q which is Mˆ invariant and Q-a.e µ does not support on boundaries and has positive entropy. We skip this part and leave the result as a unproven statement since it is not short and will create us a large detour from the main content of this paper.

As a final remark in this subsection, we want to mention that it is likely that via Wu's method, one can also prove the uniform estimate of box counting dimension (Corollary [1.2\)](#page-2-0). We do not give further details. For preciseness, we pose the following statement.

**Statement 12.8.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively and* dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> = s ∈ [1, 2)*. For each pair of real numbers* u, v *with* u 6= 0, *let* lu,v = A<sup>2</sup> ∩ (uA<sup>3</sup> + v), u 6= 0 *be the intersection. Let* γ > 0 *be fixed. For each* > 0 *there is an integer* N *such that whenever* |u| ∈ (γ, γ−<sup>1</sup> ),

$$N(l_{u,v}, 2^{-N}) \le 2^{(s-1+\epsilon)N}$$

*for all* N ≥ N.

- 12.7. **Intersections between sub-self-similar sets, slices of planar sub-self-similar sets.** We note here that with the method introduced in this paper it is probably possible to study the sparseness of intersections between two sub-self-similar sets in R with strong separation conditions as well as line slices of planar sub-self-similar sets with dense rotations. For more backgrounds and details see [\[FHR14\]](#page-45-25), [\[S16,](#page-45-3) Section 7.3] and [\[W16,](#page-45-4) Section 9].
- 12.8. **Hausdorff measures.** We have shown that if dim<sup>H</sup> A2+dim<sup>H</sup> A<sup>3</sup> = s < 1/27 then H<sup>g</sup> (A2∩ A3) = 0 for g(x) = exp(−(− log x) 27s ). We ask here whether the following conjecture is true.

<span id="page-44-6"></span>**Conjecture 12.9.** *Let* A2, A<sup>3</sup> *be closed* ×2, ×3 *invariant sets respectively with* dim<sup>H</sup> A<sup>2</sup> + dim<sup>H</sup> A<sup>3</sup> = s ∈ (0, 1], *then for* g(x) = exp(−(− log x) s ) *we have the following result,*

$$\mathcal{H}^g(A_2 \cap A_3) = 0.$$

If A2∩A<sup>3</sup> is countable then then its Hausdorff measure with respect to g(x) = exp(−(− log x) ) is zero for all > 0. Therefore we see that Conjecture [7.3](#page-23-3) implies Conjecture [12.9](#page-44-6) in a strong sense.

# 13. ACKNOWLEDGEMENT

HY was financially supported by the University of St Andrews.

# REFERENCES

- <span id="page-44-5"></span>[A18] T. Austin, *Measure concentration and the weak Pinsker property*, Publications mathématiques de l'IHÉS, (2018), 1-119.
- <span id="page-44-4"></span>[B15] Y. Bugeaud, *Effective irrationality measures for quotients of logarithms of rational numbers*, Hardy-Ramanujan Journal, **38**, (2015), 45-48.
- <span id="page-44-2"></span>[BHY18] S. Burrell, D. Howroyd and H. Yu, *Digit expansions of numbers*, under preparation, (2018).
- <span id="page-44-3"></span>[DT97] M. Drmota and R. Tichy, *Sequences, Discrepancies and Applications*, Lecture Notes in Mathematics, Springer-Verlag Berlin Heidelberg,(1997).
- <span id="page-44-1"></span>[DW16] T. Dupuy and D. Weirich, *Bits of* 3 n *in binary, Wieferich primes and a conjecture of Erd˝os*, Journal of Number theory, **158**, (2016), 268-280.
- [EW11] M. Einsiedler and T. Ward. *Ergodic theory: with a view towards number theory*, Graduate Texts in Mathematics, Springer-Verlag London, (2011).
- <span id="page-44-0"></span>[EKL06] M. Einsiedler, A. Katok and E. Lindenstrauss, *Invariant measures and the set of exceptions to Littlewood conjecture*, Annals of Mathematics, **164**(2),(2006),513-560.

- <span id="page-45-9"></span>[F05] K. Falconer, *Fractal geometry: Mathematical foundations and applications, second edition*, John Wiley and Sons, Ltd, (2005).
- <span id="page-45-25"></span>[FHR14] D-J. Feng, W. Huang and H. Rao, *Affine embeddings and intersections of Cantor sets*, Journal de Mathématiques Pures et Appliquées, **102**(6),(2014),1062–1079.
- <span id="page-45-10"></span>[F14] J. Fraser, *Assouad type dimensions and homogeneity of fractals*, Transactions of the American Mathematical Society, **366**,(2014), 6687–6733.
- <span id="page-45-0"></span>[F67] H. Furstenberg, *Disjointness in Ergodic Theory, Minimal Sets, and a Problem in Diophantine Approximation*, Mathematical systems theory, **1**(1),(1967), 1-49.
- <span id="page-45-21"></span>[F70] H. Furstenberg, *Intersections of Cantor sets and transversality of semigroups*, Problems in Analysis, Princeton University Press,(1970), 41-59.
- <span id="page-45-8"></span>[F08] H. Furstenberg, *Ergodic fractal measures and dimension conservation*, Ergodic Theory Dynamical Systems, **28**,(2008), 405–422.
- <span id="page-45-2"></span>[GT08] B. Green and T. Tao, *The primes contain arbitrarily long arithmetic progressions*, Annals of Mathematics, **167**(2),(2008), 481-547.
- <span id="page-45-22"></span>[HS12] M. Hochman and P. Shmerkin, *Local entropy averages and projections of fractal measures*, Annals of Mathematics, **175**,(2012), 1001-1059.
- <span id="page-45-11"></span>[K06] A. Klenke, *Probability Theory: A Comprehesive Course*,Springer-Verlag London, (2006).
- <span id="page-45-15"></span>[KRS12] A. Käenmäki, T. Rajala, and V. Suomala, *Existence of doubling measures via generalised nested cubes*, Proceedings of the American Mathematical Society **140**(9),(2012), 3275-281.
- <span id="page-45-5"></span>[L09] J. Lagarias, *Ternary expansions of powers of* 2, Journal of the London Mathematical Society, **79**,(2009), 562-588.
- <span id="page-45-14"></span>[L98] J. Luukkainen, *Assouad dimension:antifractal metrization, porous sets, and homogeneous measures*, Journal of the Korean Mathematical Society, **35**,(1998), 23-76.
- [MT10] J. Mackay and J. Tyson. *Conformal dimension. Theory and application*, University Lecture Series, 54, American Mathematical Society, Providence, RI, (2010).
- <span id="page-45-6"></span>[M99] P. Mattila, *Geometry of sets and measures in Euclidean spaces: Fractals and rectifiability*, Cambridge Studies in Advanced Mathematics, Cambridge University Press, (1999).
- <span id="page-45-1"></span>[M89] G. Margulis, *Discrete subgroups and ergodic theory*, *Number theory, Trace formulas and discrete groups*(Oslo, 1987), Academic Press, Boston,(1989),377-398.
- <span id="page-45-16"></span>[O21] A. Ostrowski, *Bemerkungen zur Theorie der diophantischen Approximationen*, Hamb. Abh.**1**(in German),(1921),77-98.
- <span id="page-45-7"></span>[PY98] M. Pollicott and M. Yuri, *Dynamical systems and ergodic theory*, London Mathematical Society Student Texts, Cambridge University Press, (1998).
- <span id="page-45-17"></span>[R85] G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des Nombres, Paris (1985–86), 155-164.
- <span id="page-45-18"></span>[R55] K. Roth, *Rational approximations to algebraic numbers*, Mathematika **2**(1),(1955), 1-20.
- <span id="page-45-3"></span>[S16] P. Shmerkin, *On Furstenberg's intersection conjecture, self-similar measures, and the* L q *norms of convolutions*, preprint, arxiv:1609.07802, (2016).
- <span id="page-45-24"></span>[S12] D. Simmons, *Conditional measures and conditional expectation; Rohlin's disintegration theorem*, Discrete and continuous dynamical systems, **32**(7), (2012), 2565-2582.
- <span id="page-45-23"></span>[SS05] E. Stein and R. Shakarchi, *Real analysis: Measure theory, integration and Hilbert spaces*,Princeton University Press, (2005).
- <span id="page-45-12"></span>[Su14] R-F. Sun, **URL:** <http://www.math.nus.edu.sg/~matsr/ProbI/Lecture5.pdf>, (2014).
- <span id="page-45-20"></span>[TV] T. Tao and Van H. Vu, *Additive combinatorics*, Cambridge University Press, (2006).
- <span id="page-45-13"></span>[VK] A. Vol'berg and S. Konyagin, *On measures with the doubling condition*, Izv.Akad.Nauk SSSR Ser. Mat., **51**(3),(1987),666-675.
- <span id="page-45-4"></span>[W16] M. Wu, *A proof of Furstenberg's conjecture on the intersections of* ×p *and* ×q*-invariant sets*, preprint,arxiv:1609.08053, (2016).
- <span id="page-45-19"></span>[Y18] H. Yu, *Erd˝os semi-groups, arithmetic progressions and Szemerédi's theorem* , preprint, to appear in Real Anal. Exchange, arxiv:1802.04137, (2018).

HAN YU, SCHOOL OF MATHEMATICS & STATISTICS, UNIVERSITY OF ST ANDREWS, ST ANDREWS, KY16 9SS, UK,

*E-mail address*: hy25@st-andrews.ac.uk