# Ternary Expansions of Powers of 2

Jeffrey C. Lagarias<sup>1</sup>
Dept. of Mathematics
University of Michigan
Ann Arbor, MI 48109-1109

(To Mel Nathanson on his 60-th birthday)

(July 11, 2008)

### **ABSTRACT**

P. Erdős asked how frequently does  $2^n$  have a ternary expansion that omits the digit 2. He conjectured that this holds only for finitely many values of n. We generalize this question to consider iterates of two discrete dynamical systems. The first considers truncated ternary expansions of real sequences  $x_n(\lambda) = \lfloor \lambda 2^n \rfloor$ , where  $\lambda > 0$  is a real number, along with its untruncated version, while the second considers 3-adic expansions of sequences  $y_n(\lambda) = \lambda 2^n$ , where  $\lambda$  is a 3-adic integer. We show in both cases that the set of initial values having infinitely many iterates that omit the digit 2 is small in a suitable sense. For each nonzero initial value we obtain an asymptotic upper bound as  $k \to \infty$  on the the number of the first k iterates that omit the digit 2. We also study auxiliary problems concerning the Hausdorff dimension of intersections of multiplicative translates of 3-adic Cantor sets.

### 1. Introduction

P. Erdős [4] asked the question of when the ternary expansion of  $2^n$  omits the digit 2. This happens for  $2^0 = (1)_3$ ,  $2^2 = 4 = (11)_3$  and  $2^8 = 256 = (100111)_3$ . He conjectured that it does not happen for all  $n \geq 9$ , and commented that: "As far as I can see, there is no method at our disposal to attack this conjecture." This question was initially studied by Gupta [12] who found by a sieving procedure that there are no other solutions for n < 4374. In 1980 Narkiewicz [18] showed that the number

$$N_1(X) := \#\{n \leq X : \text{ the ternary expansion } (2^n)_3 \text{ omits the digit } 2\}.$$

has  $N_1(X) \leq 1.62X^{\alpha_0}$  with  $\alpha_0 = \log_3 2 \approx 0.63092$ . The Erdős question remains open and has appeared in several problem lists, e.g. Erdős and Graham [5] and Guy [13, Problem B33]. In this paper we call the "Conjecture of Erdős" the weaker assertion that there are only finitely many exponents n such that the ternary expansion  $(2^n)_3$  of  $2^n$  omits the digit 2.

This paper considers analogues of the conjecture of Erdős for iterates of two discrete dynamical systems, one acting on the real numbers and the other acting on the 3-adic integers, with an additional degree of freedom given by a parameter  $\lambda$  specifying the initial condition. In

<span id="page-0-0"></span><sup>&</sup>lt;sup>1</sup>MSC Classification (2000): 11A63 (Primary), 11K16, 11K41, 26A18, 37A45 (Secondary)

both dynamical systems the parameter value  $\lambda = 1$  recovers the original sequence  $\{2^n : n \ge 0\}$  of Erdős as a forward orbit of the dynamics.

The first dynamical system is  $y \mapsto 2y$  acting on the real numbers, which is a homeomorphism of  $\mathbb{R}$  that is an expanding map. It produces a sequence of iterates  $y_n = 2^n y_0$  starting from  $y_0 = \lambda$ . The real dynamical system concerns the iterates  $y_n$ . We also consider an associated dynamical system which gives integers, by applying the floor operator, obtaining the sequence  $x_n = \lfloor y_n \rfloor$ ; that is,

$$x_n = x_n(\lambda) := |\lambda 2^n|, \quad \text{for } n \ge 0.$$
 (1.1)

We call this the truncated real dynamical system. Strictly speaking the truncated real dynamical system has forward orbits involving two variables  $O^+(\lambda) := \{(y_n(\lambda), x_n(\lambda)) : n \geq 0\}$ , with  $\{y_n(\lambda)\}$  driving the dynamics. However the expanding nature of the map  $y \mapsto 2y$  implies that the integer sequence  $\{x_n(\lambda) : n \geq 0\}$  contains enough information to uniquely determine the initial condition  $\lambda$  of the iteration; here we consider the ternary expansions of the  $x_n(\lambda)$ .

The second dynamical system is  $y \mapsto 2y$  acting on the 3-adic integers  $\mathbb{Z}_3$ , which is a 3-adic measure-preserving homeomorphism of  $\mathbb{Z}_3$ . It produces a sequence of iterates  $y_n = 2^n y_0$  starting from the initial condition  $y_0 = \lambda$ . We write

$$y_n = y_n(\lambda) = \lambda 2^n, \quad \text{for } n \ge 0,$$
 (1.2)

In this case we study membership of values  $y_n(\lambda)$  in the subset  $\Sigma_{3,\bar{2}}$  of all 3-adic integers whose 3-adic expansion omits the digit 2; this is the multiplicative translate  $\frac{1}{2}\Sigma_{3,\bar{1}}$  of the 3-adic analogue  $\Sigma_{3,\bar{1}}$  of the classical "middle-third" Cantor set.

In the real number case dynamical systems of a related nature have been studied by several authors. Flatto, Lagarias and Pollington [8] introduced a parameter  $\lambda$  in similar questions concering the fractional parts of the sequences  $\{\{\lambda\xi^n\}\}$ , for fixed  $\xi > 1$ , with the aim of proving results for the parameter value  $\lambda = 1$  by proving universal results valid for all parameter values  $\lambda > 0$ . Recently Dubickas and Novickas [3] considered the prime or compositeness properties of integers occurring in truncated recurrence sequences, including  $\lfloor \lambda 2^n \rfloor$  as a particularly simple case. Dubickas [2] further extends both these results to certain  $\lambda$  that are real algebraic numbers.

The paper contains both results and conjectures;. We now state them in detail.

### 1.1. Truncated Real Dynamical System: Results

For the truncated real dynamical system  $x_n = \lfloor \lambda 2^n \rfloor$ , we show that there is a uniform asymptotic upper bound valid for all nonzero  $\lambda$  on the number of  $n \leq X$  for which  $(\lfloor \lambda 2^n \rfloor)_3$  omits the digit 2. Let  $(k)_3$  denote the ternary digit expansion of the integer k.

<span id="page-1-0"></span>**Theorem 1.1.** For each  $\lambda > 0$ , the upper bound

<span id="page-1-1"></span>
$$N_{\lambda}(X) := \#\{n: 1 \le n \le X \text{ and } (\lfloor \lambda 2^n \rfloor)_3 \text{ omits the digit } 2\} \le 25X^{0.9725}$$
 (1.3)

holds for all all sufficiently large  $X \geq n_0(\lambda)$ .

In the complementary direction, the function  $N_{\lambda}(X)$  is not always bounded. The next result shows there exist uncountably many  $\lambda > 0$  such that the sequence  $x_n(\lambda)$  contains infinitely many integers omitting the digit 2 in their ternary expansion.

**Theorem 1.2.** There exists an infinite sequence  $S = \{n_k : k \ge 1\}$  satisfying  $n_1 = 2$  and

<span id="page-2-0"></span>
$$2^{\frac{1}{14}(n_{k-1}+2k-7)} \le n_k \le 2^{27(n_{k-1}+2k+6)},\tag{1.4}$$

having the following property: The set of real numbers  $\Sigma(S)$  consisting of all  $\lambda > 0$  for which all the integers  $\{x_n(\lambda) := \lfloor \lambda 2^n \rfloor : n \in S\}$  have ternary expansions omitting the digit 2 is an uncountable set.

The set of exponents produced in this theorem forms a very thin infinite set. One can show that (1.4) implies that for  $X \geq 2$ , its cardinality satisfies

$$\#\{n_k: 1 \le n_k \le X\} \ge \log_*(X) - 4. \tag{1.5}$$

in which  $\log_*(X)$  denotes the number of iterations of the logarithm function starting at X necessary to get a value of smaller than 1. Thus we obtain that for all  $\lambda \in \Sigma(S)$ ,

$$N_{\lambda}(X) \ge \log_*(X) - 4. \tag{1.6}$$

We next consider properties of the set of  $\lambda$  that have infinitely such integers. We define the truncated real exceptional set  $\mathcal{E}_T(\mathbb{R}_+)$  by

$$\mathcal{E}_T(\mathbb{R}_+) := \{\lambda > 0 : \text{ infinitely many ternary expansions } (\lfloor \lambda 2^n \rfloor)_3 \text{ omit the digit } 2\}$$
 (1.7)

<span id="page-2-1"></span>We prove the following result.

**Theorem 1.3.** The truncated real exceptional set has Hausdorff dimension

$$\dim_H(\mathcal{E}_T(\mathbb{R}_+)) = \log_3(2) = \frac{\log 2}{\log 3} \approx 0.63092.$$

It has nonzero  $\log_3(2)$ -dimensional Hausdorff measure.

This result gives an indication why it may be a hard problem to tell whether there are infinitely many exceptional powers of 2 for any particular  $\lambda$ , such as  $\lambda = 1$ . Namely, it is likely to be a hard problem to decide whether any particular real number belongs to this "small" exceptional set.

# 1.2. Real Dynamical System: Conjecture

Consider the real dynamical system  $y \mapsto 2y$  on  $\mathbb{R}_+$ , without truncation, having forward orbits  $O^+(\lambda) := \{y_n = \lambda 2^n : n \geq 0\}$ . We define the real exceptional set  $\mathcal{E}(\mathbb{R}_+)$  by

$$\mathcal{E}(\mathbb{R}_+) := \{\lambda > 0 : \text{ infinitely many ternary expansions } (\lambda 2^n)_3 \text{ omit the digit } 2\}.$$
 (1.8)

This set is much more constrained than the truncated exceptional set  $\mathcal{E}_T(\mathbb{R}_+)$  discussed above. As far as we know it could even be the empty set. The conjecture of Erdős is equivalent to the assertion that  $1 \notin \mathcal{E}(\mathbb{R}_+)$ .

Concerning this exceptional set we make the following conjecture.

Conjecture A. The real exceptional set

$$\mathcal{E}(\mathbb{R}) := \{\lambda \in \mathbb{R}_+ : \text{ infinitely many ternary expansions } (\lambda 2^n)_3 \text{ omit the digit } 2\}$$

has Hausdorff dimension zero.

A stronger form of this conjecture would be that the exceptional set is countable; even stronger would be the assertion that the real exceptional set is empty. Thus, for the moment, there remains the possibility that the conjecture of Erdős might hold for all initial conditions  $\lambda > 0$ , for the full ternary expansions  $(\lambda 2^n)_3$  as real numbers.

Note that if the real exceptional set is nonempty, it will necessarily be an infinite set, because it is forward invariant under multiplication by 2, i.e.  $2\mathcal{E}(\mathbb{R}_+) \subset \mathcal{E}(\mathbb{R}_+)$ . It is clearly also forward invariant under multiplication by 3, i.e.  $3\mathcal{E}(\mathbb{R}_+) \subset \mathcal{E}(\mathbb{R}_+)$ . Thus it is forward invariant under two commuting semigroup actions. But the real exceptional set is not known to be a (topologically) closed set, so that results on Hausdorff dimension on closed sets invariant under commuting semigroup actions cannot be directly applied.

# 1.3. 3-Adic Dynamical System: Results

For a 3-adic integer  $\lambda = \sum_{j=0}^{\infty} d_j 3^j$  with each  $d_j \in \{0, 1, 2\}$  we write  $(\lambda)_3 = (\cdots d_2 d_1 d_0)_3$  for its 3-adic digital expansion. Our first observation is an upper bound on the number of solutions valid for all nonzero  $\lambda \in \mathbb{Z}_3$ , which extends the result of Narkiewicz [18] for  $\lambda = 1$ , using essentially the same proof.

<span id="page-3-1"></span>**Theorem 1.4.** For each nonzero  $\lambda \in \mathbb{Z}_3$ , the 3-adic integers, and each  $X \geq 2$ ,

$$\tilde{N}_{\lambda}(X) := \#\{n \le X : (\lambda 2^n)_3 \in \mathbb{Z}_3 \text{ omits the digit } 2\} \le 2X^{\alpha_0}, \tag{1.9}$$

with  $\alpha_0 = \log_3 2 \approx 0.63092$ .

We next study the 3-adic exceptional set

$$\mathcal{E}(\mathbb{Z}_3) := \{ \lambda \in \mathbb{Z}_3 : \text{ infinitely many } 3 \text{-adic expansions } \lambda 2^n \text{ omit the digit } 2 \}.$$
 (1.10)

This set seems hard to study directly, so as approximations to the 3-adic exceptional set, we define for  $k \ge 1$  the sequence of sets

$$\mathcal{E}^{(k)}(\mathbb{Z}_3) := \{ \lambda \in \mathbb{Z}_3 : \text{ at least } k \text{ values of } \lambda 2^n \text{ omit the digit } 2 \}.$$
 (1.11)

These sets clearly form a nested family under inclusion,

$$\mathcal{E}^{(1)}(\mathbb{Z}_3)\supset\mathcal{E}^{(2)}(\mathbb{Z}_3)\supset\mathcal{E}^{(3)}(\mathbb{Z}_3)\supset\cdots,$$

and their intersection contains the exceptional set  $\mathcal{E}(\mathbb{Z}_3)$ . These sets are somewhat easier to study.

<span id="page-3-0"></span>We consider the problem of estimating the Hausdorff dimension of the sets  $\mathcal{E}^{(k)}(\mathbb{Z}_3)$  (with respect to the 3-adic metric) and show the following result.

**Theorem 1.5.** (1) The exceptional set  $\mathcal{E}^{(1)}(\mathbb{Z}_3)$  has Hausdorff dimension

$$\dim_H(\mathcal{E}^{(1)}(\mathbb{Z}_3)) = \alpha_0 \approx 0.63092.$$
 (1.12)

(2) The exceptional set  $\mathcal{E}^{(2)}(\mathbb{Z}_3)$  has Hausdorff dimension bounded by

$$\frac{1}{2}\log_3(2) \le \dim_H(\mathcal{E}^{(2)}(\mathbb{Z}_3)) \le \frac{1}{2}.$$
(1.13)

(3) The exceptional set  $\mathcal{E}^{(3)}(\mathbb{Z}_3)$  has positive Hausdorff dimension bounded by

$$\frac{1}{6}\log_3 2 \le \dim_H(\mathcal{E}^{(3)}(\mathbb{Z}_3)) \le \dim_H(\mathcal{E}^{(2)}(\mathbb{Z}_3)). \tag{1.14}$$

This result is only a beginning of the study of  $dim_H(\mathcal{E}^{(k)})$  for general k. The (not necessarily closed) set  $\mathcal{E}^{(k)}(\mathbb{Z}_3)$  is a countable union of closed sets  $\mathcal{C}(2^{m_1}, 2^{m_2}, \cdots, 2^{m_k})$  consisting of those  $\lambda$  for which  $\{\lambda 2^{m_j} : 1 \leq j \leq k\}$  all have 3-adic expansions that omit the digit 2. One can use this to obtain upper and lower bounds on Hausdorff dimension of these sets by analyzing the Hausdorff dimension of the individual sets  $\mathcal{C}(2^{m_1}, 2^{m_2}, \cdots, 2^{m_k})$ . These sets are intersections of multiplicative translates of the 3-adic Cantor set, which we discuss in the next subsection. In Theorem 1.5 the upper bound in (2) is deduced using Theorem 1.6 below.

It is not clear whether  $\dim_H(\mathcal{E}^{(k)}(\mathbb{Z}_3)) > 0$  for all  $k \geq 1$ . Proving or disproving this assertion already seems a subtle question.

Since  $\mathcal{E}(\mathbb{Z}_3) \subseteq \mathcal{E}^{(k)}(\mathbb{Z}_3)$  for each  $k \geq 1$ , any upper bound on the Hausdorff dimension of  $\mathcal{E}^{(k)}(\mathbb{Z}_3)$  gives an upper bound for the Hausdorff dimension of the 3-adic exceptional set  $\mathcal{E}(\mathbb{Z}_3)$ . Each condition  $\lambda 2^{m_j} \in \Sigma_{3,\bar{2}}$  imposes more constraints, apparantly lowering the Hausdorff dimension. This motivates the following conjecture concerning the 3-adic exceptional set  $\mathcal{E}(\mathbb{Z}_3)$ .

## Conjecture B. The 3-adic exceptional set

$$\mathcal{E}(\mathbb{Z}_3) := \{ \lambda \in \mathbb{Z}_3 : infinitely \ many \ 3\text{-adic expansions } \lambda 2^n \ omit \ the \ digit \ 2 \}$$

has Hausdorff dimension zero.

As in the real dynamical system case, we do not know much about this exceptional set, except that it contains 0. Again, the conjecture of Erdős is equivalent to the assertion that  $1 \notin \mathcal{E}(\mathbb{Z}_3)$ . The 3-adic exceptional set  $\mathcal{E}(\mathbb{Z}_3)$  is forward invariant under multiplication by 2 and multiplication by 3, but is not known to be a closed set.

# 1.4. Intersection of Multiplicative Translates of Cantor Sets: Results

The study of the exceptional sets  $\mathcal{E}^{(k)}(\mathbb{Z}_3)$  leads to auxiliary questions concerning the Hausdoff dimensions of intersections of multiplicative translates of the standard 3-adic Cantor set  $\Sigma_{3,\bar{2}}$ , defined by

$$\Sigma_{3,\bar{2}} := \{ \lambda \in \mathbb{Z}_3 : \text{ the } 3\text{-adic expansion } (\lambda)_3 \text{ omits the digit } 2 \}.$$
 (1.15)

For integers  $1 \leq M_1 < M_2 < \cdots < M_k$  we study the multiplicative intersection sets

$$\mathcal{C}(M_1, M_2, \dots, M_k) := \left\{ \lambda \in \mathbb{Z}_3 : (M_j \lambda)_3 \text{ omits the digit 2 for } 1 \le j \le k \right\} \\
= \bigcup_{j=1}^k \left( \frac{1}{M_j} \Sigma_{3,\bar{2}} \right) \tag{1.16}$$

These sets are closed sets. The standard "middle third" Cantor set

$$\Sigma_{3,\bar{1}} := \{ \lambda \in \mathbb{Z}_3 : \text{ the 3-adic digit expansion } (\lambda)_3 \text{ omits the digit 1} \}.$$
 (1.17)

has  $\Sigma_{3,\bar{1}} = 2\Sigma_{3,\bar{2}}$ , so that all results given below for  $\Sigma_{3\bar{2}}$  convert to equivalent results for multiplicative translates of  $\Sigma_{3,\bar{1}}$ .

Multiplicative intersection sets arise in studying sets  $\mathcal{E}^{(k)}(\mathbb{Z}_3)$ , because they are given by countable unions of such sets, namely

$$\mathcal{E}^{(k)}(\mathbb{Z}_3) = \bigcup_{0 \le m_1 < m_2 < \dots < m_k} \mathcal{C}(2^{m_1}, 2^{m_2}, \dots, 2^{m_k})$$

What can be said about the Hausdorff dimension of sets  $C(M_1, M_2, ..., M_k)$ ? This dimension depends in a complicated manner on the 3-adic expansions of the  $M_i$ , and leads to various problems which seem interesting in their own right.

<span id="page-5-0"></span>**Theorem 1.6.** Let M be a positive integer which is not a power of 3. Let  $\Sigma_{3,\bar{2}}$  be the ternary Cantor set. Then the Hausdorff dimension of  $C(1,M) = \Sigma_{3,\bar{2}} \cap \frac{1}{M}\Sigma_{3,\bar{2}}$  satisfies

$$\dim_H(\mathcal{C}(1,M)) \le \frac{1}{2}.\tag{1.18}$$

We do not know if this bound is sharp. However it is possible to show that

$$\dim_H(\mathcal{C}(1,7)) = \log_3(\frac{1+\sqrt{5}}{2}) \approx 0.438.$$

<span id="page-5-1"></span>For lower bounds on the Hausdorff dimension of such sets, we give the following sufficient condition for positivity of the Hausdorff dimension.

**Theorem 1.7.** Let  $1 \leq M_1 < M_2 < \cdots < M_k$  be positive integers. Suppose there is a positive integer N belonging to the 3-adic Cantor set  $\Sigma_{3,\bar{2}} \cup \mathbb{Z}$  such that all the integers  $NM_i$  satisfy

$$NM_i \in \Sigma_{3,\bar{2}} \cap \mathbb{Z}, \quad 1 \le j \le k.$$
 (1.19)

Then

$$dim_H(\mathcal{C}(M_1, M_2, ..., M_k)) \ge \frac{\log_3(2)}{\lceil \log_3(NM_k) \rceil}.$$
 (1.20)

This is proved by direct construction of a Cantor set of positive Hausdorff dimension inside  $C(M_1, M_2, ..., M_k)$ .

This result gives a possible approach to obtaining a nonzero lower bound for  $\dim_H(\mathcal{E}^{(k)}(\mathbb{Z}_3))$  for k=4 or larger, if suitable  $M_i=2^{n_i}$  can be found that fulfill its hypotheses. However it can be shown that the sufficient condition of Theorem 1.7 is not necessary, e.g. N=1 and  $M_1=1, M_2=52$  does not satisfy the hypothesis of this theorem, but  $\mathcal{C}(1,52)$  has positive Hausdorff dimension. Thus further strengthenings of this approach may be possible.

Determining the structure and Hausdorff dimension of the sets  $C(M_1, ..., M_k)$  leads to many open problems.

Problem 1. Let

$$\mathcal{M}_C := \{ M \ge 1 : \text{ there exist integers } N_1, N_2 \in \Sigma_{3,\bar{2}} \text{ with } N_1 M = N_2 \}.$$

Obtain upper and lower bounds for the number of integers  $1 \leq M \leq X$  in  $\mathcal{M}_C$ .

Problem 2. Let

$$\mathcal{M}_H := \{ M \ge 1 : \dim_H(\mathcal{C}(1, M) > 0. \}$$

Obtain upper and lower bounds for the number of integers  $1 \leq M \leq X$  in  $\mathcal{M}_H$ .

These are different problems, because it can be shown that the inclusion  $\mathcal{M}_C \subset \mathcal{M}_H$  is strict.

## 1.5. Generalization of the Erdős Conjecture

We formulate the following strengthening of Erdős's original question, by analogy with a conjecture of Furtstenberg [10, Conjecture 2'], which is reviewed in §5.

**Conjecture E.** Let p and q be multiplicatively independent positive integers, i.e. all  $\{p^iq^j: i \geq 0, j \geq 0\}$  are distinct. Then the base q expansions of the powers  $\{(p^n)_q: n \geq 1\}$  have the property that any given finite pattern  $P = a_1a_2 \cdots a_k$  of consecutive q-ary digits occurs in  $(p^n)_q$ , for all sufficiently large  $n \geq n_0(P)$ .

Conjecture E generalizes Erdős's original problem, which is the special case p=2, q=3 with the single pattern P=2. We note that Furstenberg's original conjecture concerns d-ary expansions of  $\{(p^n)_d : n \geq 1\}$  with d=pq in which p and q are multiplicatively independent, i.e. his conjecture would apply to the 6-adic expansion  $\{(2^n)_6 : n \geq 0\}$ , rather than the 3-adic expansion above.

This conjecture might more properly be formulated as a question, since we present no significant new evidence in its favor. However we think that any mechanism that forces a single pattern to appear from some point on should apply to all patterns.

# 1.6. Summary

First, this paper places the original Erdős problem in a more general dynamical context.

The two dynamical generalizations seem to give restrictions on the original Erdős question of roughly equal strength, as formulated in Theorems 1.1 and 1.4. That is, they each reduce the number of candidate  $1 \le n \le X$  to at most  $X^c$  for some 0 < c < 1. What is interesting is that these arguments use "independent" information about the ternary expansions of  $2^n$ . The method used for the real dynamical system estimates the omission of 2 in the  $\log_3 X$  most significant ternary digits of  $2^n$ , while for the 3-adic dynamical system the method estimates the omission of 2 in the  $\log_3 X$  least significant ternary digits of  $2^n$ . Heuristically, the most significant digits and least significant digits seem uncorrelated; this is the "independence" referred to above. Furthermore, since the ternary expansion  $(2^n)_3$  has about  $\alpha_0 n$  ternary digits, the vast number of digits in the middle of the expansion are not exploited in either method; only a logarithmically small proportion of the available digits in the ternary expansion  $(2^n)_3$  are considered in the two methods.

It seems a challenging problem to find a method that effectively combines the two approaches to find better upper bounds on  $N_1(X)$  than that given by Narkiewicz. Can one obtain an upper bound of  $O(X^{\beta})$  for some  $\beta < \log_3 2$  in this way? Can one show that the high order digits and the low order digits in the ternary expansion  $(2^n)_3$  are "uncorrelated" in some quantifiable way?

Second, we formulate Conjecture A and Conjecture B, asserting Hausdorff dimension zero of exceptional sets, which seem more approachable questions than the original question of

Erdős. A much harder question seems to be to resolve whether the exceptional sets  $\mathcal{E}(\mathbb{R}_+)$  and  $\mathcal{E}(\mathbb{Z}_3)$  are countable or finite.

Third, our analysis leads to a variety of interesting auxiliary problems in combinatorial number theory. These concern the Hausdorff dimension of intersections of multiplicative translates of 3-adic Cantor sets. These Hausdorff dimensions depend in an complicated arithmetic way on the values of the integer multipliers. These sets seem worthy of further study.

Finally, we observe analogies with work of Furstenberg [9], [10] on actions of multiplicative semigroups and intersections of Cantor sets. This resulted in formulating Conjecture E.

#### 1.7. Contents and Notation

The contents of the rest of the paper are as follows. In §2 we prove results for the truncated real dynamical system. In §3 we prove results for the 3-adic dynamical system. In §4 we establish auxiliary results on the Hausdorff dimensions of intersections of a finite number of multiplicative translates (by positive integers) of the 3-adic Cantor set, and include several examples. These results are used to complete the proofs of one result in §3. In §5 we discuss work of Furstenberg. This includes a conjecure which motivates Conjecture E, and his formuation of a notion transversality of semigroup actions on a compact space and implications for intersections of Cantor sets. In the concluding section §6 we describe history associated to Erdős's original question.

Notation. Let

$$\{\{x\}\} := x - \lfloor x \rfloor = x \pmod{1}$$

denote the fractional part of a real number x. Let

$$\langle\langle x\rangle\rangle := \{\{x+1/2\}\} - 1/2$$

denote the (signed) distance of x to the nearest integer.

**Acknowledgments.** I am grateful to A. Pollington, K. Soundararajan and H. Furstenberg for helpful comments and references. I thank the reviewer for helpful comments and suggestions. The author was supported by NSF grant DMS-0500555.

#### 2. Real Dynamical System: Proofs

We consider the sequence of real numbers  $x_n^* := \lambda 2^n$ , and consider the associated integers

$$x_n(\lambda) = |x_n^*|.$$

On taking logarithms to base 3 we have

$$\log_3 x_n^* = \log_3 \lambda + n \log_3 2 = m_n + w_n,$$

in which  $m_n = \lfloor \log_3 x_n^* \rfloor$  is the integer part and  $w_n := \log_3 x_n^* \pmod{1}$  is the fractional part, with  $0 \le w_n < 1$ . Now the digits in the ternary expansion of  $x_n(\lambda)$  are completely determined by knowledge of the real number  $w_n$ , since  $x_n(\lambda) = 3^{m_n} 3^{w_n}$ , so they are the first  $m_n$  ternary digits in the ternary expansion of  $3^{w_n}$ , since multiplication by  $3^{m_n}$  simply shifts ternary digits to the left without changing them.

On the other hand, the sequence of  $w_n$  form an orbit under iteration of the map  $T:[0,1] \mapsto [0,1]$  given by

$$T(w) = w + \log_3 2 \pmod{1}.$$
 (2.1)

on taking initial condition  $w_0 = \log_3 \lambda$ , with  $w_{n+1} = T(w_n)$ . Since  $\alpha_0 = \log_3 2$  is irrational, the map T is an irrational rotation on the torus  $\mathbb{R}/\mathbb{Z}$ , which is known to be uniquely ergodic. In particular, every forward orbit of iteration of T is uniformly distributed (mod 1), with the convergence rate to uniform distribution determined by properties of the continued fraction expansion of  $\alpha_0$ . We now examine the consequences of this property for the ternary expansions of  $x_n^*$ .

First, the leading ternary digits of  $3^{w_n}$  specify the position of  $w_n$  in the interval [0,1] to a small subinterval. The property of omitting the digit 2 in a leading digit of a ternary expansion of  $x_n$  will prohibit  $w_n$  from certain subintervals in [0,1]; the allowed subintervals will have small measure. Using the fact that the distribution of  $w_n \pmod{1}$  approaches the uniform distribution fairly rapidly, one can show that most  $w_n$  have some leading digit that is a 2; Theorem 1.1 is deduced using this idea, where the number k of leading digits used will depend on the interval [1, X] considered.

Second, one use a construction selecting a rapidly growing set of values of  $n = n_k$ , chosen using the continued fraction expansion of  $\alpha_0$ , in such a way as to permit each  $w_{n_k}$  to fall in a "good" interval where the initial ternary digits for a large set of short intervals have  $x_{n_k}(\lambda)$ 's with ternary expansions avoiding any 2's. A recursive intervals construction, which modifies  $\lambda$  slightly at each stage while not disturbing the initial ternary digits already selected, produces the sets in Theorem 1.2. Finally, we use a quantitative version of such an intervals construction producing the set of Hausdorff dimension  $\alpha_0$  in Theorem 1.3.

<span id="page-8-1"></span>We begin with two preliminary lemmas, the first on the spacings of multiples of an irrational number (modulo one) and the second on Diophantine approximation properties of  $\alpha_0 = \log_3 2$ .

### **Lemma 2.1.** Let $\theta$ be irrational and consider the N+1 numbers

$${x + j\theta \pmod{1} : 0 \le j \le N},$$

viewed as subdividing the torus  $\mathbb{R}/\mathbb{Z}$  (the interval [0,1] with endpoints identified) into N+1 subintervals ("steps").

- (1) These subintervals take at most three distinct lengths. If three different lengths occur, say  $L_1, L_2, L_3$ , then one of them is the sum of the other two, say  $L_1 + L_2 = L_3$ .
- (2) Let the continued fraction expansion of  $\theta = [a_0, a_1, a_2, \cdots]$ , have partial quotients  $a_i$  and convergents  $\frac{p_n}{q_n}$  with denominators satisfying  $q_{n+1} = a_{n+1}q_n + q_{n-1}$ . Write uniquely

<span id="page-8-0"></span>
$$N = (j+1)q_n + q_{n-1} + k, \quad 0 \le k \le q_n - 1$$
(2.2)

with  $0 \le j \le a_{n+1} - 1$ . Then the subintervals have lengths

$$L_{1} = |\langle\langle q_{n}\theta\rangle\rangle|$$

$$L_{2} = |\langle\langle q_{n-1}\theta\rangle\rangle + (j+1)\langle\langle q_{n}\theta\rangle\rangle|$$

$$L_{3} = |\langle\langle q_{n-1}\theta\rangle\rangle + j\langle\langle q_{n}\theta\rangle\rangle|$$

and occur with multiplicities  $jq_n + q_{n-1} + k + 1$ , k + 1, and  $q_n - (k + 1)$ , respectively. Here  $L_3 = L_1 + L_2$ , and  $L_1 < L_2$  if  $0 \le j \le a_{n+1} - 2$ , while  $L_2 < L_1$  if  $j = a_{n+1} - 1$ . The intervals of size  $L_3$  do not occur if and only if  $k = q_n - 1$ .

(3) For  $N = q_{n+1} - 1$ , there occur intervals of exactly two lengths  $L_1, L_2$  as above, and these lengths satisfy

$$L_2 < L_1 < 2L_2. (2.3)$$

**Proof.** (1), (2) These results have a long history, which is detailed in Slater [23]. In particular, (2) implies (1) and the formulas in (2) appear in Slater [23, eqn. (33), p. 1120]. The ordering of  $L_1$  and  $L_2$  follows from the fact that the  $\langle \langle q_n \theta \rangle \rangle$  alternate in sign with successive n.

(3) Let  $N = q_{n+1} - 1$ . If  $a_n \ge 2$  then the decomposition (2.2) is

$$N = (a_{n+1} - 1)q_n + q_{n-1} + (q_n - 1)$$

with  $k = q_n - 1$  and  $j = a_{n+1} - 1$ , Now (2) says there are steps of exactly two lengths  $L_1$  and  $L_2$  given by

$$L_1 = |\langle \langle q_n \theta \rangle \rangle|$$
  

$$L_2 = |\langle \langle q_{n-1} \theta \rangle \rangle + (a_{n+1} - 1) \langle \langle q_n \theta \rangle \rangle|$$

and  $L_2 < L_1$ . Next we have

$$\langle \langle q_{n+1}\theta \rangle \rangle = \langle \langle q_{n-1}\theta \rangle \rangle + a_{n+1} \langle \langle q_n\theta \rangle \rangle = (\langle \langle q_{n-1}\theta \rangle \rangle + (a_{n+1} - 1) \langle \langle q_n\theta \rangle \rangle) + (\langle \langle q_n\theta \rangle \rangle).$$

Since  $\langle \langle q_{n+1}\theta \rangle \rangle$  and  $\langle \langle q_n\theta \rangle \rangle$  have opposite signs, and

$$|\langle\langle q_{n+1}\theta\rangle\rangle| \le L_2$$

we must have

$$L_2 < L_1 = L_2 + |\langle\langle q_{n+1}\theta\rangle\rangle| < 2L_2.$$

(The fact that  $\theta$  is irrational gives the strict inequality at the last step.)

There remains the case  $a_{n+1} = 1$ . Now we find that the decomposition (2.2) is

$$N = q_n + q_{n-1} - 1 = a_n q_{n-1} + q_{n-2} + (q_{n-1} - 1),$$

with  $k = q_{n-1} - 1$  and  $j = a_{n-1} - 1$ . As before, there are intervals of exactly two lengths

$$L_1 = |\langle \langle q_{n-1}\theta \rangle \rangle|$$
  

$$L_2 = |\langle \langle q_{n-2}\theta \rangle \rangle + (a_n - 1)\langle \langle q_{n-1}\theta \rangle \rangle|,$$

with  $L_2 < L_1$ . We deduce as in the case  $a_{n+1} \ge 2$  that

$$L_2 < L_1 = L_2 + |\langle\langle q_n \theta \rangle\rangle| < 2L_2,$$

as required.

The point of Lemma 2.1 is that for the choice  $N = q_n - 1$  the points  $\{x + j\theta \pmod{1} : 0 \le j \le N\}$  are very close to uniformly spaced on the interval [0,1]. The next result obtains information on the convergent denominators  $q_n$  for the irrational number  $\alpha_0$ .

<span id="page-9-2"></span>**Lemma 2.2.** For the irrational number  $\alpha_0 = \log_3 2$  the following hold.

(1) For all  $q \geq 1$ , and all integer p there holds the Diophantine inequality

<span id="page-9-0"></span>
$$|\alpha_0 - \frac{p}{q}| \ge \frac{1}{1200} \frac{1}{q^{c_0 + 1}}. (2.4)$$

with  $c_0 = 13.3$ .

(2) The denominators  $q_n$  of the continued fraction convergents  $\frac{p_n}{q_n}$  of  $\alpha_0$  satisfy

<span id="page-9-1"></span>
$$q_n \le 1200(q_{n-1})^{c_0}. (2.5)$$

**Proof.** (i) The existence of a bound of this general form, aside from the precise constants, follows from A. Baker's results on linear forms in logarithms [1, Theorem 3.1], applied to the linear form  $\Lambda = k + q \log 2 - p \log 3$ , taking k = 0, noting that its height  $B := \max\{|p|, q\} \le 2q$ .

The particular bound (2.4) is obtained from a result of Simons and de Weger [22, Lemma 12], who show that for  $k \ge 1$  and all integers l,

$$|(k+l)\log 2 - k\log 3| > \exp(-13.3(0.46057))k^{-13.3} > \frac{1}{484}k^{-13.3}$$

Their result is proved using a transcendence result of G. Rhin [19, Proposition, p. 160] for linear forms in two logarithms. We may suppose k < k + l < 1.6k, and obtain

$$|\log_3 2 - \frac{k}{k+l}| > \frac{1}{\log 3} \exp(-13.3(0.46057))(k+l)^{-1}k^{-13.3} \ge \frac{1}{1200}(k+l)^{-14.3},$$

which on taking p = k, q = k + l gives the needed bound.

(2) Since  $\alpha_0$  lies in the interval between two successive continued fraction convergents  $\frac{p_{n-1}}{q_{n-1}}$  and  $\frac{p_n}{q_n}$ , we obtain using (2.4) that

$$\frac{1}{q_n q_{n-1}} = \left| \frac{p_n}{q_n} - \frac{p_{n-1}}{q_{n-1}} \right| = \left| \alpha_0 - \frac{p_{n-1}}{q_{n-1}} \right| + \left| \alpha_0 - \frac{p_n}{q_n} \right| \ge \frac{1}{1200} \frac{1}{(q_{n-1})^{c_0 + 1}}$$

Multiplying by  $1200q_nq_{n-1}^{c_0}$  gives (2.5).

**Proof of Theorem 1.1.** Let  $\lambda > 0$ . We study for  $1 \le n \le X$  the ternary expansion of

$$x_n = x_n(\lambda) = |\lambda 2^n|.$$

We will study the first k leading ternary digits of the  $\{x_n : 1 \le n \le X\}$  where we choose k as follows. If  $\frac{p_j}{q_j}$  are the convergents of the continued fraction expansion of  $\alpha_0 = \log_3 2$ , pick that l such that  $q_{l-1} < X \le q_l$ , and then choose k to be the number of ternary digits in  $q_{l-1}$ , so that  $3^{k-1} < q_{l-1} \le 3^k$ . Note that  $k = \lceil \log_3 q_{l-1} \rceil \le \lceil \log_3 X \rceil$ .

We now set  $w_n := \log_3(\lambda 2^n) \pmod{1}$ , with  $0 \le w_n < 1$ , so that

<span id="page-10-0"></span>
$$w_n = n\alpha_0 + \log_3 \lambda \pmod{1}. \tag{2.6}$$

We now observe that where  $w_n$  falls in the interval [0,1) specifies the first k ternary digits in the ternary expansion of  $e^{w_n}$ , with  $1 \le e^{w_n} < 3$ , we can partition the interval [0,1) into half-open intervals corresponding to each such ternary expansion. Consider a ternary expansion

$$\mathbf{b} = [b_0 b_1 \cdots b_{k-1}]_3, \quad b_i \in \{0, 1, 2\}, \ b_0 \neq 0,$$

of length k, noting there are  $2 \cdot 3^{k-1}$  such expansions. Set

$$\beta(\mathbf{b}) = \sum_{j=0}^{k-1} \frac{b_j}{3^j},\tag{2.7}$$

which has  $1 \le \beta(\mathbf{b}) < 3$  and associate the subinterval of [0, 1),

$$J(\mathbf{b}) := [\log_3 \beta(\mathbf{b}), \log_3(\beta(\mathbf{b}) + \frac{1}{3^{k-1}})).$$
 (2.8)

These  $2 \cdot 3^{k-1}$  subintervals partition [0,1), from  $J([10 \cdots 0]_3) = [\log_3(1), \log_3(1+\frac{1}{3^{k-1}}))$  to  $J([22\cdots 2]_3) = [\log_3(3 - \frac{1}{3^{k-1}}), \log_3 3).$ 

We claim that the following conditions (C1) and (C2) are equivalent for  $x_n$  with  $3^m \le x_n \le$  $3^{m+1}$ , with  $m \ge k$ .

(C1)  $x_n$  has ternary expansion having the k leading digits  $\mathbf{b} = [b_0 b_1 \cdots b_{k-1}]_3$ , i.e  $x_n =$  $\sum_{j=0}^{m} b_j 3^{m-j}$ , for some  $(b_{k+1}, ..., b_m)$ .

(C2)  $w_n = \log_3 x_n \pmod{1}$  has  $w_n \in J(\mathbf{b})$ .

The claim follows because the definition of  $J(\mathbf{b})$  specifies the k leading ternary digits of  $3^{w_n}$ , while  $x_n = 3^m 3^{w_n}$  and the effect of multiplying by  $3^m$  simply shifts all ternary digits m places to the left without changing the leading digits.

Next we note that the intervals  $J(\mathbf{b})$  all have the same length to within a factor of 3, namely

<span id="page-11-0"></span>
$$\frac{1}{3^k} \le |J(\mathbf{b})| \le \frac{1}{3^{k-1}}.\tag{2.9}$$

This holds using

$$|J(\mathbf{b})| = \log(\beta(\mathbf{b}) + \frac{1}{3^{k-1}}) - \log(\beta(\mathbf{b})) = \int_{\beta(\mathbf{b})}^{\beta(\mathbf{b}) + \frac{1}{3^{k-1}}} \frac{dx}{x},$$

and the bounds (2.9) follow since  $\frac{1}{3} \leq \frac{1}{x} \leq 1$ .

Next we examine the  $w_n$  in consecutive blocks of length  $N = q_{l-1} - 1$ , i.e the set  $\{w_n : v_n = 1\}$  $j(q_{l-1}-1) \le n < (j+1)(q_{l-1}-1)$ . By (2.6) we may apply Lemma 2.1(3) to this sequence of numbers, to infer that the spacings between them are of two lengths  $L_1$  and  $L_2$  which satisfy  $L_2 < L_1 < 2L_2$ . In particular since  $3^{k-1} \le q_{l-1} \le 3^k$  these block sizes satisfy

$$\frac{1}{2 \cdot 3^k} \le \frac{1}{2(q_{l-1} - 1)} \le L_1 < L_2 \le \frac{2}{q_{l-1} - 1} \le \frac{2}{3^{k-1}}.$$

We conclude using (2.9) that at each subinterval  $J(\mathbf{b})$  contains at most six points  $w_n$  from this block. Thus at most six values of n in  $j(q_{l-1}-1) \le n < (j+1)(q_{l-1}-1)$  give an  $x_n$  having given intial k-digit ternary expansion  $\mathbf{b} = [b_0 b_1 \cdots b_{k_1}]_3$ .

We know there are exactly  $2^{k-1}$  values of  $\mathbf{b} = [b_0 b_1 \cdots b_{k_1}]_3$  that omit the ternary digit 2, so the above shows there are at most  $6 \cdot 2^{k-1}$  values of n in each such block giving an  $x_n$  whose initial k ternary digits avoid 2. There are  $\lfloor \frac{X}{q_{l-1}-1} \rfloor + 1$  such blocks covering all  $1 \le n \le X$ hence we conclude there are at most

$$M := 6 \cdot 2^{k-1} \left( \frac{X}{q_{l-1} - 1} + 1 \right) \le 6 \cdot 2^{k-1} \left( \frac{X}{3^{k-1}} + 1 \right)$$

$$\le 6 \left( \left( \frac{2}{3} \right)^{k-1} X + 2^{k-1} \right) \le 12 \left( \frac{2}{3} \right)^{k-1} X,$$

values of  $x_n$  whose initial k ternary digits omit the digit 2. (In the last inequality we used  $X \ge q_{l-1} > 3^{k-1}$ .

It remains to upper bound M as a function of X. Using Lemma 2.2(2) we have

$$X \le q_l \le 1200(q_{l-1})^{c_0} \le 1200(3^k)^{c_0}$$

with  $c_0 = 13.3$ . We apply this bound to obtain

$$\left(\frac{3}{2}\right)^k = \left(3^{c_0 k}\right)^{\log_3(3/2)c_0^{-1}} \ge \left(\frac{1}{1200}X\right)^{\left(\frac{1-\alpha_0}{c_0}\right)},$$

Here  $\frac{1}{37} < (\log_3(3/2))c_0^{-1} = \frac{1-\alpha_0}{c_0} \le \frac{1}{36}$ , so we obtain

$$(\frac{2}{3})^k \le (1200)^{\frac{1-\alpha_0}{c_0}} X^{-(\frac{1-\alpha_0}{c_0})}$$

Substituting this into the definition of M we obtain,

$$M \le 18(\frac{2}{3})^k X \le 18 \cdot (1200)^{\frac{1}{36}} X^{1 - \frac{1 - \alpha_0}{c_0}} \le 25 X^{\frac{36}{37}} \le 25 X^{0.9725}$$

and the result follows.

**Proof of Theorem 1.2.** We will construct a rapidly increasing sequence of integers  $S_0 = \{m_k : k \geq 1\}$  having the form

$$m_k = l_0 + l_1 + \dots + l_k, (2.10)$$

such that there is an uncountable set of real numbers  $\tilde{\Sigma}$  such that all the numbers  $\lambda \in \Sigma$  have the property: for each  $k \geq 1$ , the integer  $M_k := \lfloor \lambda 2^{m_k} \rfloor$  has a ternary expansion that omits the digit 1. We now claim that all the integers  $N_k := \lfloor \lambda 2^{m_k-1} \rfloor$  have ternary expansions  $(N_k)_3$  that omit the digit 2. This holds because for each  $N_k$  either  $M_k = 2N_k$  or  $M_k = 2N_k + 1$ , but  $M_k$  is necessarily an even integer since all its ternary digits are 0 or 2, so we must have  $M_k = 2N_k$ . Thus  $N_k$  has only digits 0 and 1 in its ternary expansion, so we have for  $S = \{m_k - 1 : k \geq 1\}$  that

$$\tilde{\Sigma} \subset \Sigma(S) := \{ \lambda : (|\lambda 2^{n_k}|)_3 \text{ omits the digit } 2 \},$$

hence  $\Sigma(S)$  is an uncountable set.

We choose the  $l_k$  recursively, taking  $l_0=m_0=0$  and  $l_k$  to be the smallest integer satisfying  $l_k\geq 2k$  and

<span id="page-12-1"></span>
$$0 < \{\{\log_3 2^{l_k}\}\} = \{\{l_k \alpha_0\}\} < 2^{-m_{k-1} - 2k - 4}.$$
(2.11)

Here  $m_k = l_0 + l_1 + \cdots + l_k$ . We set

$$r_k := \lfloor l_k \alpha_0 \rfloor, \qquad \alpha_0 = \log_3 2.$$

The condition  $l_k \geq 2k$  ensures that  $r_k \geq k$ . Then we have

$$2^{l_k} = 3^{l_k \alpha_0} = 3^{r_k + \{\{l_k \alpha_0\}\}\}} = 3^{r_k} 3^{\{\{l_k \alpha_0\}\}\}}.$$

Using  $e^x \le 1 + 2x$  for  $0 \le x \le 1$  we have

$$3^{\{\{l_k\alpha_0\}\}} = e^{\{\{l_k\alpha_0\}\}\log 3} \le 1 + 2\log 3\{\{l_k\alpha_0\}\} \le 1 + \frac{2\log 3}{2^{m_{k-1}+2k+4}}.$$

Thus we obtain

<span id="page-12-0"></span>
$$3^{r_k} < 2^{l_k} < 3^{r_k} \left( 1 + \frac{2\ln 3}{2^{m_{k-1} + 2k + 4}} \right) \le 3^{r_k} \left( 1 + \frac{1}{3^{(m_{k-1} + 2k + 2)\alpha_0}} \right)$$
 (2.12)

This says that the ternary expansion of  $2^{l_k}$  has leading digit 1 followed by a string of at least  $(m_{k-1} + 2k + 2)\alpha_0$  zeros.

Given this choice of  $\{l_k : k \ge 1\}$ , we define the set  $\Sigma$  to consist of all real numbers

<span id="page-12-2"></span>
$$\tilde{\Sigma} := \{ \lambda := \sum_{k=0}^{\infty} \frac{d_k}{2^{m_k}} : \lambda \text{ is admissible} \}$$
 (2.13)

where  $\lambda$  is called *admissible* if, for all  $k \geq 1$  it has the two properties

(P1) The digit  $d_k$  satisfies

$$0 \le d_k \le 3^{r_k} - 3^{r_k - k}. (2.14)$$

(P2) Let  $\lambda_k := \sum_{j=0}^k \frac{d_j}{2^{m_j}}$ . Then the integer

$$M_k := \lambda_k 2^{m_k} \tag{2.15}$$

has a ternary expansion  $(M_k)_3$  which omits the digit 1.

Claim 1. Any  $\lambda = \sum_{j=0}^{\infty} \frac{d_j}{2^{m_j}}$  with all  $d_k$  satisfying (P1) satisfies

$$1 \le \lambda < 2 \tag{2.16}$$

and

$$M_k = \lambda_k 2^{m_k} = \lfloor \lambda 2^{m_k} \rfloor, \text{ for all } k \ge 1.$$
 (2.17)

To prove the claim, we observe that (P1) gives

<span id="page-13-0"></span>
$$1 \le \lambda \le 1 + \sum_{k=1}^{\infty} \frac{1}{2^{m_{k-1}}} \left( \frac{3^{r_k} - 3^{r_k - k}}{2^{l_k}} \right)$$

$$\le 1 + \sum_{k=1}^{\infty} \frac{1}{2^{m_{k-1}}} (1 - 3^{-k}) < 2.$$
(2.18)

Next, (P1) gives

$$0 \le \lambda - \lambda_k = \sum_{j=k+1}^{\infty} \frac{d_j}{2^{m_j}} = \frac{1}{2^{m_k}} \left( \sum_{j=k+1}^{\infty} \frac{d_j}{2^{m_j - m_k}} \right)$$

$$\le \frac{1}{2^{m_k}} \left( \sum_{j=k+1}^{\infty} (1 - \frac{1}{3^j}) \frac{1}{2^{m_{j-1} - m_k}} \right)$$

$$\le \frac{1}{2^{m_k}} \left( \sum_{j=k+1}^{\infty} (1 - \frac{1}{3^j}) \frac{1}{2^{(j-k-1)(2j)}} \right) < \frac{1}{2^{m_k}},$$

proving Claim 1.

Claim 2. For any choice of  $\{d_j : 1 \leq j \leq k-1\}$  that satisfy both (P1) and (P2), there are at least  $2^{r_k} - 2^{r_k-k}$  choices of  $d_k$  that satisfy (P1) and (P2).

To prove this, first note that

<span id="page-13-2"></span>
$$\lambda_{k-1} 2^{m_k} = M_{k-1} 2^{m_k - m_{k-1}} = M_{k-1} 2^{l_k} = M_{k-1} 3^{r_k} + M_{k-1} (2^{l_k} - 3^{r_k}). \tag{2.19}$$

We assert that

<span id="page-13-1"></span>
$$0 \le M_{k-1}(2^{l_k} - 3^{r_k}) \le 3^{r_k - k}. (2.20)$$

The left inequality is immediate, and using (2.18) we have  $M_{k-1} \leq \lambda 2^{m_{k-1}} \leq 2^{m_{k-1}+1}$ , while (2.12) gives

$$M_{k-1}(2^{l_k} - 3^{r_k}) \le 2^{m_{k-1}+1} \left( 3^{r_k} \frac{\ln 3}{2^{m_{k-1}+2k+4}} \right)$$
  
  $\le 3^{r_k} \frac{1}{2^{2k+3}} \le 3^{r_k-k},$ 

proving (2.20).

From (2.19) and (2.20) we see that the ternary expansion of  $\lambda_{k-1}2^{m_k}$  repeats that of  $M_{k-1}$  shifted  $r_k$  positions to the left, then has a block of at least k zeros, and following this has the ternary expansion of the integer  $M_{k-1}(2^{l_k}-3^{r_k})$ . It follows that choosing from the range of values  $0 \le d_k \le 3^{r_k} - 3^{r_k-k}$ , and setting  $\lambda_k := \sum_{j=0}^k \frac{d_j}{2^{m_j}}$ , the integers

$$M_k := \lambda_k 2^{m_k} = \lambda_{k-1} 2^{m_k} + d_k \tag{2.21}$$

can be selected to give all ternary integers which

- (i) have the ternary expansion matching  $M_{k-1}$  to the left of the  $r_k$ -th position,
- (ii) omit the digit 1, and
- (iii) have at least one 2 and at least one 0 in positions between  $r_k$  and  $r_k k$ ; call these allowable values. In these k + 1 positions the largest allowed value is  $222 \cdots 20$  and the smallest is  $000 \cdots 02$ . These produce exactly  $2^{r_k} 2^{r_k k}$  such ternary integers  $M_k$ , constructed by choice of the same number of allowable values  $d_k$ . This proves Claim 2.

Claim 3. The set  $\tilde{\Sigma}$  contains uncountably many admissible  $\lambda$ , and each of them has the property that every

<span id="page-14-0"></span>
$$M_k = |\lambda 2^{m_k}|, \quad k \ge 1, \tag{2.22}$$

has a ternary expansion  $(M_k)_3$  that omits the digit 1.

Indeed Claim 2 implies there are uncountably many such  $\lambda$ , since the construction has a Cantor set form which gives an infinite tree of values with branching at least two at every node at every level  $k \geq 2$ . The relation (2.22) holds by Claim 1, and these  $M_k$  have ternary expansions omitting 2 by (P2). Thus Claim 3 follows.

It remains to verify the upper and lower bounds (1.4) on the growth rate of the sequence  $m_k$ . The size of  $m_k$  is determined by the Diophantine condition on  $l_k$  given by equation (2.11). (The numbers  $l_k$  grow so rapidly that the side condition  $l_k \geq 2k$  is automatically satisfied for  $k \geq 2$ .) Note that we cannot directly use Dirichlet's box principle to get an upper bound for the size of the minimal  $l_k$  satisfying (2.11) because this is a one-sided approximation condition. Instead we have that the minimal  $l_k$  will be no larger than that even-numbered convergent  $q_{2l}$  of the continued fraction expansion of  $\alpha_0$  satisfying

$$q_{2l-2} \le 2^{m_{k-1}+2k+4} < q_{2l}.$$

Lemma 2.2 (2) gives the bound

$$q_{2l} \le \frac{1}{C_0^2} (q_{2l-2})^{2c_1} = (1200)^2 (q_{2l-2})^{26.6} \le 2^{27m_{k-1} + 54k + 132}. \tag{2.23}$$

Since  $n_k = m_k - 1$  we obtain

$$n_k \le m_k \le m_{k-1} + q_{2l} \le m_{k-1} + 2^{27m_{k-1} + 54k + 132} \le 2^{27(n_{k-1} + 2k + 6)},$$

which is the upper bound in (1.4).

Lemma 2.2 implies a lower bound on how small  $l_{k+1}$  can be to make (2.11) hold, namely we must have

$$(l_{k+1})^{c_0} \ge 2^{m_k + 2j - 7},\tag{2.24}$$

with  $c_0 = 13.3$ , to avoid contradicting 2.2(1). This yields the lower bound in (1.4), which holds for  $n_k = m_k - 1$  produced in this construction.

**Proof of Theorem 1.3.** We consider the truncated exceptional set  $\mathcal{E}_T(\mathbb{R}_+)$ . We first establish the upper bound  $dim_H(\mathcal{E}_T(\mathbb{R}_+)) \leq \alpha_0$ . We have

$$\mathcal{E}_T(\mathbb{R}_+) = \bigcup_{M=2}^{\infty} \left( \mathcal{E}_T(\mathbb{R}_+) \cap \left[ \frac{1}{M}, M \right] \right).$$

Since the Hausdorff dimension of a countable union of sets is the supremum of the Hausdorff dimensions of the separate sets, it suffices to show that

<span id="page-15-1"></span>
$$dim_H(\mathcal{E}_T(\mathbb{R}_+) \cap [\frac{1}{M}, M]) \le \alpha_0 = \log_3 2. \tag{2.25}$$

To show this we find suitable coverings of these sets. For each  $n \geq 1$  we have

<span id="page-15-0"></span>
$$\mathcal{E}_T(\mathbb{R}_+) \cap \left[\frac{1}{M}, M\right]) \subset S_n(M) := \bigcup_{j=N}^{\infty} \Sigma_j(\left[\frac{1}{M}, M\right])$$
 (2.26)

with

$$\Sigma_j([\frac{1}{M}, M]) := \{\lambda : -\frac{1}{M} \le \lambda \le M \text{ and } (\lfloor \lambda 2^j \rfloor)_3 \text{ omits the digit } 2\}.$$

The set  $S_n(M)$  thus encodes a "tail event" that there are arbitrarily large j for which  $(\lfloor \lambda 2^j \rfloor)_3$  that omit the digit 2. We will eventually let  $n \to \infty$  so we suppose that  $n \ge \log_3 M + 2$ , so that  $\lambda 2^j \ge 1$ , for any  $j \ge n$ . Now consider such j as fixed, and note that  $\lfloor \lambda 2^j \rfloor$  takes a fixed integer value on an interval of length  $\frac{1}{2^j}$ . Letting  $\mathbf{b} = (\lfloor \lambda 2^j \rfloor)_3$ , we see that allowable values of  $\mathbf{b}$  satisfy  $1 \le \mathbf{b} \le M2^j$ . As  $\lambda$  varies over  $[\frac{1}{M}, M]$  these integers vary over a subset of  $[1, M2^j]$  and of these, the number of such ternary expansions  $\mathbf{b}$  that omit the digit 2 is at most (counting integers over successive blocks  $[3^{k-1}, 3^k)$ ),

$$\begin{array}{rcl} 1 + 2 + \dots + 2^{\lceil \log_3(2^j M) \rceil} & \leq & 2^{\log_2(2^j M) + 2} \\ & \leq & 2^{j\alpha_0 + \log_3 M + 2} \leq 4M2^{j\alpha_0}. \end{array}$$

Thus we obtain a collection

$$\mathcal{I}_j(M) := \{I_j(\mathbf{b}) : \mathbf{b} \text{ gives an admissible interval for } \lfloor \lambda 2^j \rfloor, \ \frac{1}{M} \leq \lambda \leq M\}.$$

of at most  $4M2^{j\alpha_0}$  intervals of length  $\frac{1}{3^j}$ , and these intervals cover the set  $\Sigma_j([\frac{1}{M}, M])$ . Summing over all  $j \geq n$  we obtain an infinite collection of intervals

$$\mathcal{I}(n,M) := \bigcup_{j=n}^{\infty} \mathcal{I}_j(M),$$

which cover the set  $\mathcal{E}_T(\mathbb{R}_+) \cap [\frac{1}{M}, M]$ ) by (2.26), and every interval included has length at most  $\frac{1}{2n}$ . Now fix  $\epsilon > 0$  and observe that

$$\sum_{I \in \mathcal{I}(n,M)} |I|^{\alpha_0 + \epsilon} = \sum_{j=n}^{\infty} \left( \sum_{I \in \mathcal{I}_j(M)} (\frac{1}{2^j})^{\alpha_0 + \epsilon} \right)$$

$$\leq \sum_{j=n}^{\infty} 4M 2^{j\alpha_0} (\frac{1}{2^j})^{\alpha_0 + \epsilon}$$

$$= 4M \left( \sum_{j=n}^{\infty} 2^{-j\epsilon} \right) = (\frac{4M}{1 - 2^{-\epsilon}}) 2^{-n\epsilon}.$$

Letting  $n \to \infty$ , the diameter of the covering  $\mathcal{I}(n, M)$  goes to zero, and the scaled length goes to zero as well, which establishes

$$dim_H\left(\mathcal{E}_T(\mathbb{R}_+)\cap \left[\frac{1}{M},M\right]\right)\leq \alpha_0+\epsilon.$$

Now we can let  $\epsilon \to 0$  to obtain (2.25), and the upper bound  $\dim_H(\mathcal{E}_T(\mathbb{R}_+)) \leq \alpha_0$  follows.

To establish the lower bound  $dim_H(\mathcal{E}_T(\mathbb{R})) \geq \alpha_0$  is more difficult, as it requires controlling all coverings of the set. We will actually establish the stronger result that

<span id="page-16-0"></span>
$$meas_{\alpha_0}(\tilde{\Sigma}) > \frac{1}{16},$$
 (2.27)

where  $\tilde{\Sigma} \subset [1,2]$  is the set constructed in Theorem 1.2 in (2.13). The set  $\tilde{\Sigma}$  had a construction resembling a Cantor set, with two differences. The first difference is that the dissection at each layer k depended on the previous layers, and the second difference is that the layer at level k involved denominators  $2^{m_k}$  with

$$m_k = l_0 + l_1 + \dots + l_k,$$

with the  $l_k$  growing extremely rapidly. We can however adapt an argument given in Falconer [7, Example 2.7, p. 31] for the Cantor set to show (2.27).

We claim that  $\tilde{\Sigma}$  has a representation as

$$\tilde{\Sigma} = \bigcap_{s=1}^{\infty} X_s, \tag{2.28}$$

in which  $X_s$  consists of a union of a collection  $\mathcal{J}_s$  of disjoint intervals of size proportional to  $3^{-s}$ , and the sets are nested:

$$\cdots X_3 \subset X_2 \subset X_1$$
.

Here the intervals in  $\mathcal{J}_s$  will play the role of the Cantor set dissection into intervals at level s, for each power of  $3^s$ .

We first define the collection  $\mathcal{J}_s$  for those levels  $s = s_k$  with

$$s_j := \lfloor m_j \alpha_0 \rfloor, \tag{2.29}$$

which are directly given in the construction of Theorem 1.2. Then we show one can fill in all the intermediate layers  $s_k \leq s < s_{k+1}$ .

We have  $3^{s_k} < 2^{m_k} < 3^{s_k+1}$ , and the set  $\mathcal{J}_{s_k}$  is the union of all closed intervals

$$\mathcal{J}_{s_k} := \left\{ \left[ \frac{M}{2^{m_k}}, \frac{M+1}{2^{m_k}} \right] : M = \lambda_k 2^{m_k} \text{ with } \lambda_k = \sum_{j=0}^k \frac{d_j}{2^{m_j}} \text{ admissible.} \right\}$$

with admissibility in the construction in Theorem 1.2. Here we have

$$2^{m_k} = 2^{l_1 + \dots + l_k} = 3^{l_1 \alpha_0 + \dots + l_k \alpha_0} = 3^{r_1 + r_2 + \dots + r_k} \cdot 3^{\{\{l_1 \alpha_0\}\} + \dots + \{\{l_k \alpha_0\}\}\}} \le 2 \cdot 3^{r+1 + \dots + r_k}$$

using the fact that

$$\sum_{k=1}^{\infty} \{\{l_k \alpha_0\}\} \le \sum_{k=1}^{\infty} 2^{-m_{k-1}-2k-2} \le \frac{1}{2},$$

using (2.11). This also establishes that

$$s_k = r_1 + r_2 + \dots + r_k. (2.30)$$

Inside each interval at level  $s = s_{k-1}$  there fit exactly  $2^{r_k} - 2^{r_k - k}$  subintervals at ternary level  $s = s_k$ , each of length  $2^{-m_k}$ , and we now know that  $\frac{1}{2}3^{-s_k} \le 2^{-m_k} \le 3^{-s_k}$ . This dissection of an interval at ternary level  $s_{k-1}$  into subintervals at ternary level  $s_k$  is exactly that of the Cantor set, except that the two ends of the interval are trimmed off a small amount, to a relative distance  $3^{-k}$  from each end of the interval.

We now fill in the intermediate levels  $X_s$  for  $s_{k-1} < s < s_k$  by gluing together all intervals in  $\mathcal{J}_{s_k}$  that have matching initial ternary expansions  $[M]_3$  of  $M = \lambda_k 2^{m_k}$ , disregarding the last  $s_k - s$  ternary digits of  $[M]_3$ , and filling in the space between them. The resulting intervals of  $\mathcal{J}_s$  all have size exactly  $3^{s_k-s}2^{-m_k}$  (except possibly for two subintervals adjacent to the truncated ends); their size lies between  $\frac{1}{2}3^{-s}$  and  $3^{-s}$ . Also, the gaps between any two adjacent intervals at ternary level s are of size at least as large as

$$G_s = 3^{s_k - s} 2^{-m_k} \ge \frac{1}{2} 3^{-s}. (2.31)$$

This fact holds because this construction uses ternary integers omitting the digit 1; the set of ternary integers omitting the digit 2 has some intervals of this kind that are adjacent, so the gap size would be zero in that case.

The above construction defines the intervals in  $\mathcal{J}_s$  at level s for all s. This dissection imitates the Cantor set in that each interval at level s, contains at most  $2^{s'-s}$  subintervals at any deeper ternary level  $s' \geq s$ . It may contain fewer subintervals, due to the trimming at ends of the subinterval, but it always contains at least  $2^{s'-s-1}$  such subintervals.

The set  $\Sigma$  is a compact set contained in the interval [1,2]. To bound its  $\alpha_0$ -dimensional Hausdorff measure from below, we must show that in *every* covering  $\{U_i\}$  by closed intervals there holds

<span id="page-17-0"></span>
$$\sum_{i} |U_i|^{\alpha_0} \ge \frac{1}{16}.\tag{2.32}$$

By enlarging the intervals slightly (by  $1 + \epsilon$ ) and observing that their interiors give an open cover of  $\tilde{\Sigma}$ , we can extract a finite subcover. Since we can extract a finite subcover for any  $\epsilon > 0$ , it suffices to verify (2.32) holds for every finite cover  $\{U_i\}$  of  $\tilde{\Sigma}$  by intervals.

Given an interval  $U_i$  in a covering, define s by

<span id="page-17-1"></span>
$$3^{-s} \le |U_i| < 3^{-s+1}. (2.33)$$

Then  $U_i$  can touch at most two subintervals at level s because all subintervals in  $\mathcal{J}_s$  are separed by gaps of size at least  $\frac{1}{2}3^{-s}$ . If  $s' \geq s$  then  $U_i$  intersects at most  $2 \cdot 2^{s'-s}$  subintervals at level s' - s; by (2.33) this number is bounded above by

$$2 \cdot 2^{s'-s} \le 2^{s'} 3^{-\alpha_0 s} \le 2 \cdot 2^{s'} (3^{\alpha_0} |U_i|^{\alpha_0}) = 4 \cdot 2^{s'} |U_i|^{\alpha_0}). \tag{2.34}$$

Given a finite cover, choose  $s' = s_k$  large enough so that  $|U_i| \geq 3^{-s'}$  for all i. Then the collection  $\{U_i\}$  necessarily covers all subintervals at level  $s' = s_k$ . By construction  $\mathcal{I}_{s_k}$  contains at least

$$\prod_{i=1}^{k} (2^{r_i} - 2^{r_i - i}) = 2^{r_1 + \dots + r_k} \prod_{i=1}^{n} (1 - 2^{-i}) \ge \frac{1}{4} 2^{s_k}$$
(2.35)

intervals, since where  $\prod_{i=1}^k (1-2^{-i}) \ge \prod_{i=1}^\infty (1-2^{-i}) \ge \frac{1}{4}$ . Now we count how many intervals at level  $s_k$  are covered. Since  $U_i$  intersects at most  $4 \cdot 2^{s_k} |U_i|^{\alpha_0}$  such intervals we must have

$$\sum_{i} 4 \cdot 2^{s_k} |U_i|^{\alpha_0} \ge |\mathcal{J}_{s_k}| \ge \frac{1}{4} 2^{-s_k}.$$

This yields

$$\sum_{i} |U_i|^{\alpha_0} \ge \frac{1}{16},$$

which establishes (2.27).

**Remark.** More generally we may consider the real dynamical system  $y \to \beta y$ , where  $\beta > 1$ , and consider the truncated ternary expansions  $\{(\lfloor \lambda \beta^n \rfloor)_3 : n \ge 0\}$ . The methods above should extend to those  $\beta$  such that  $\alpha := \log_3 \beta$  satisfies a Diophantine condition

$$\left|\alpha - \frac{p}{q}\right| \ge c_2 \frac{1}{q^{c_1 + 1}}, \text{ for all } p, q \text{ with } q \ge 1,$$
 (2.36)

for constants  $c_1 > 1$  and  $c_2 > 0$ . The conclusions of the results require appropriate modification, with constants depending on the Diophantine condition.

# 3. 3-adic Integer Dynamical System: Proofs

We consider the 3-adic integers  $\mathbb{Z}_3$  and write the 3-adic expansion of  $\lambda \in \mathbb{Z}_3$  as

$$\lambda = \sum_{j=0}^{\infty} d_j 3^j$$
 with each  $d_j \in \{0, 1, 2\}.$  (3.1)

We write the 3-adic digit expansion as  $(\lambda)_3 = (\cdots d_2 d_1 d_0)_3$ .

This dynamical system consider the sequence of 3-adic integers,  $y_n = \lambda 2^n$ , where  $\lambda$  is a given nonzero 3-adic integer. Here  $y_n$  form the forward orbit of the first order linear recurrence  $y_n = 2y_{n-1}$ , with initial condition  $y_0 = \lambda$ . The map  $T: x \to 2x$  is an automorphism of the 3-adic integers  $\mathbb{Z}_3$ , which leaves each of the sets  $\Sigma_j := 3^j \mathbb{Z}_3^*$  for  $j \geq 0$  invariant. (Here  $\mathbb{Z}_3^*$  are the 3-adic units.) These sets partition  $\mathbb{Z}_3$  and this map acts ergodically on each component  $\Sigma_j$ .

We are interested in the possible ways that the orbit  $\{y_n : n \geq 0\}$  can intersect the set  $\Sigma_{3,\bar{2}} := \{w : w = \sum_{j=0}^{\infty} a_j 3^j \in \mathbb{Z}_3, \text{ with each } a_j = 0 \text{ or } 1\}$ . We now upper bound the number of  $n \leq X$  that can fall in the set  $\Sigma_{3,\bar{2}}$ .

**Proof of Theorem 1.4.** Let  $\lambda \in \mathbb{Z}_3$  with  $\lambda \neq 0$ . We study the set

$$\tilde{N}_{\lambda}(X) := \#\{1 \le n \le X : (\lambda 2^n)_3 \text{ omits the digit 2}\}. \tag{3.2}$$

Write  $\lambda = 3^j \lambda^*$  with  $\lambda^* \in \mathbb{Z}_3^{\times} := \{\lambda \in \mathbb{Z}_3 : \lambda \not\equiv 0 \pmod{3}\}$ . Then we have  $\tilde{N}_{\lambda}(X) = \tilde{N}_{\lambda^*}(X)$ , since multiplication by  $3^j$  simply shifts 3-adic digits to the left. Thus to prove the desired inequality there is no loss of generality to require  $\lambda \neq 0 \pmod{3}$ , by replacing  $\lambda$  with  $\lambda^*$ .

The proof is based on the fact that 2 is a primitive root (mod  $3^k$ ) for each  $k \ge 1$ . Thus, for each  $k \ge 1$ 

<span id="page-19-0"></span>
$$\{\lambda 2^n \pmod{3} : 1 \le n \le \phi(3^k) = 2 \cdot 3^{k-1}\}$$
(3.3)

runs over all  $2 \cdot 3^{k-1}$  invertible residue classes (mod  $3^k$ ). Of these, exactly  $2^{k-1}$  residue classes have a 3-adic expansion that omits the digit 2. Now, given X, pick that k such that

$$2 \cdot 3^{k-2} < X \le 2 \cdot 3^{k-1}.$$

Then applying (3.3) over  $1 \le n \le 2 \cdot 3^{k-1}$  we have exactly  $2^{k-1}$  values of n with  $(\lambda 2^n)_3$  omitting the digit 2 in its first k 3-adic digits  $(d_{k-1} \cdots d_1 d_0)_3$ . Thus

$$\begin{array}{lcl} \tilde{N}_{\lambda}(X) & \leq & 2^{k-1} = 2 \cdot 2^{k-2} = 2 \cdot 3^{\alpha_0(k-2)} \\ & = & 2^{1-\alpha_0} \left( 2 \cdot 3^{k-2} \right)^{\alpha_0} \leq 2X^{\alpha_0}, \end{array}$$

which is the desired upper bound.

The object of Theorem 1.5 is to establish upper bounds on the Hausdorff dimension of the 3-adic exceptional set  $\mathcal{E}(\mathbb{Z}_3)$  through upper bounds on various  $\mathcal{E}^{(j)}(\mathbb{Z}_3)$  which contain it.

We note that Hausdorff dimension is a metric notion (cf. Rogers [20]), and its version for 3-adic integers uses the 3-adic metric is quite similar to Hausdorff dimension for real numbers on the interval [0,1]. In fact we have a continuous (and almost one-to-one) mapping  $\iota: \mathbb{Z}_3 \to [0,1]$  which sends a 3-adic number  $\lambda = (\cdots d_2 d_1 d_0)_3$  to the real number with ternary expansion  $d_0 d_1 d_2 \cdots$ . One can show that this mapping preserves Hausdorff dimension of sets, i.e a 3-adic set X and its image  $\iota(X)$  have the same Hausdorff dimension. This holds because one can expand each set in a 3-adic covering of a set X to a closed-open disk

 $B(m,3^j)=\{x\in\mathbb{Z}_3:\ x\equiv m\ (\mathrm{mod}\ 3^j)\}$ , with at most a factor of 3 increase in diameter, and similarly one can inflate any real covering to a covering with ternary intervals  $[\frac{m}{3^j},\frac{m+1}{3^j}]$  with at most a factor of 3 increase in diameter. But these special intervals are assigned the same diameter under their respective metrics, and this can be used to show the Hausdorff dimensions of X and  $\iota(X)$  coincide. In particular the standard 3-adic Cantor set  $\Sigma_{3,\bar{1}}$  maps under  $\iota$  to the usual Cantor set in [0,1] hence it has Hausdorff dimension  $d_H(\Sigma_{3,\bar{1}})=\log_3(2)\approx 0.63092$ . Now  $\Sigma_{3,\bar{1}}=2\Sigma_{3,\bar{2}})$  hence  $\dim_H(\Sigma_{3,\bar{2}})=\log_3(2)$  as well.

**Proof of Theorem 1.5.** This proof assumes that Theorem 1.6 is proved in order to deduce the upper bound in (2).

(1) We have

$$\mathcal{E}^{(1)}(\mathbb{Z}_3) = \bigcup_{m=0}^{\infty} \mathcal{C}(2^m),$$

with  $C(2^m) := \{\lambda : (\lambda 2^n)_3 \text{ omits the digit } 2\}$ . Then

$$C(2^m) = \frac{1}{2^m}C(1) = \frac{1}{2^m}(\Sigma_{3,\bar{2}}) = \frac{1}{2^{m+1}}(\Sigma_{3,\bar{1}}).$$

Each  $\mathcal{C}(2^m)$  is a linearly rescaled version of the Cantor set  $\Sigma_{3,\bar{1}}$  so has Hausdorff dimension  $\log_3 2$ . Thus

$$\log_3 2 = \dim_H(\mathcal{C}(1)) \le \dim_H(\mathcal{E}^{(1)}(\mathbb{Z}_3)) \le \sup_{m \ge 0} \dim_H(\mathcal{C}(2^m)) = \log_3 2,$$

as required.

(2) We have

$$\mathcal{E}^{(2)}(\mathbb{Z}_3) = \bigcup_{0 \le m_1 < m_2} \mathcal{C}(2^{m_1}, 2^{m_2}).$$

with  $\mathcal{C}(2^{m_1}, 2^{m_2}) := \{\lambda : (\lambda 2^{m_i})_3 \text{ omits the digit } 2\}$ . Now

$$\mathcal{C}(2^{m_1}, 2^{m_2}) = \frac{1}{2^{m_1}} \mathcal{C}(1, 2^{m_2 - m_1}),$$

which gives  $\dim_H(\mathcal{C}(2^{m_1}, 2^{m_2})) = \dim_H(\mathcal{C}(1, 2^{m_2 - m_1}))$ . Since  $m_2 - m_1 \ge 1$ , Theorem 1.6 applies to give

$$\dim_H(\mathcal{C}(1, 2^{m_2 - m_1})) \le \frac{1}{2}$$
, for all  $m_2 > m_1 \ge 0$ .

This yields the upper bound

$$\dim_H(\mathcal{E}^{(2)}(\mathbb{Z}_3)) = \sup_{0 \le m_1 < m_2} \dim_H(\mathcal{C}(2^{m_1}, 2^{m_2})) \le \frac{1}{2}.$$

To establish the lower bound, we use the fact that  $4 = (11)_3$ . Then the set

$$\Sigma_A := \{\lambda = (\cdots d_2 d_1 d_0)_3 : \text{ all blocks } d_{2n+1} d_{2n} \in \{00, 01\} \} \subset \Sigma_{3,\bar{2}},$$

satisfies

$$4\Sigma_A = \{\lambda = (\cdots d_2 d_1 d_0)_3 : \text{ all blocks } d_{2n+1} d_{2n} \in \{00, 11\} \} \subset \Sigma_{3,\bar{2}},$$

which shows that  $\Sigma_A \subset \mathcal{C}(1,4)$ . Now  $\Sigma_A$  is given by a Cantor set construction, which permits its Hausdorff dimension to be computed in a standard way. We obtain

$$\dim_H(\mathcal{E}^{(2)}(\mathbb{Z}_3)) \ge \dim_H(\mathcal{C}(1, 2^2)) \ge \dim_H(\Sigma_A) = \frac{\log_3(2)}{\log_3(9)} = \frac{1}{2}\log_3(2) \approx 0.31596.$$

(3) We have

$$\mathcal{E}^{(2)}(\mathbb{Z}_3) = \bigcup_{0 < m_1 < m_2 < m_3} \mathcal{C}(2^{m_1}, 2^{m_2}, 2^{m_3}).$$

The upper bound  $\dim_H(\mathcal{E}^{(3)}(\mathbb{Z}_3) \leq \dim_H(\mathcal{E}^{(2)}(\mathbb{Z}_3))$  is immediate. To establish the lower bound, we use the facts that  $4 = (11)_3$  and  $256 = (100111)_3$ . Then

$$\Sigma_B := \{ \lambda = (\cdots d_2 d_1 d_0)_3 : \text{ all } d_{6n+5} d_{6n+4} d_{6n+3} d_{6n+2} d_{6n+1} d_{6n} \in \{000000, 000001\} \} \subset \Sigma_{3,\bar{2}}.$$

has

$$4\Sigma_B = \{\lambda = (\cdots d_2d_1d_0)_3: \text{ all } d_{6n+5}d_{6n+4}d_{6n+3}d_{6n+2}d_{6n+1}d_{6n} \in \{000000,\ 000011\} \ \} \subset \Sigma_{3,\bar{2}}.$$

$$256\Sigma_B = \{\lambda = (\cdots d_2 d_1 d_0)_3 : \text{all } d_{6n+5} d_{6n+4} d_{6n+3} d_{6n+2} d_{6n+1} d_{6n} \in \{000000, 100111\} \} \subset \Sigma_{3,\bar{2}}.$$

Thus  $\Sigma_B \subset \mathcal{C}(1,4,256) \subset \mathcal{E}^{(3)}(\mathbb{Z}_3)$ . Now  $\Sigma_B$  has a Cantor set construction showing that

$$\dim_H(\Sigma_B) = \frac{\log_3(2)}{\log_3(3^6)} = \frac{1}{6}\log_3(2) \approx 0.10515,$$

which gives the asserted lower bound.

**Remark.** The proof of Theorem 1.5 exploited the known solutions to Erdős's problem. Consequently this approach does not extend to give a nonzero lower bound for  $\dim_H(\mathcal{E}^{(k)}(\mathbb{Z}_3))$ , for any  $k \geq 4$ . Theorem 1.7 offers more flexibility in finding ternary expansion identities for integers that could potentially yield nonzero lower bounds in these cases.

# 4. Intersections of Multiplicative Translates of the 3-Adic Cantor Set: Proofs

We study the 3-adic Cantor set  $\Sigma_{3,\bar{1}}$ , defined by

$$\Sigma_{3,\bar{2}} := \{ \lambda \in \mathbb{Z}_3 : \text{ the 3-adic digit expansion } (\lambda)_3 \text{ omits the digit 2} \}.$$
 (4.1)

For integers  $1 \leq M_1 < M_2 < \cdots < M_k$  we define the intersection set

$$\mathcal{C}(M_1, M_2, \dots, M_k) := \{\lambda \in \mathbb{Z}_3 : (M_i \lambda)_3 \text{ omits the digit } 2\}$$
 (4.2)

$$= \bigcap_{i=1}^{k} \frac{1}{M_i} \Sigma_{3,\bar{1}} \tag{4.3}$$

In §3 we used integers  $M_i = 2^{m_i}$  but here we allow arbitrary positive integers  $M_i$ . We study  $\mathcal{C}(1, M)$  for general M and note first that  $\mathcal{C}(1, 3^j M) = \mathcal{C}(1, M)$ . Thus without loss of generality we may reduce to the case gcd(M, 3) = 1. Another simple fact is the following.

<span id="page-21-0"></span>**Lemma 4.1.** Let M be a positive integer.

- (1) If  $M \equiv 2 \pmod{3}$  then  $C(1, M) = \{0\}$ .
- (2) If  $M \equiv 1 \pmod{3}$  then C(1, M) is an infinite set.
- **Proof.** (1) Suppose  $M \equiv 2 \pmod{3}$ . If  $\mathcal{C}(1,M) \neq \{0\}$ , then it necessarily contains some  $\lambda$  with  $\lambda \neq 0 \pmod{3}$ , since we may divide out any powers of 3, and multiplication by  $3^j$  simply shifts digits to the left. Then  $\lambda \in \Sigma_{3,\bar{2}}$  implies  $\lambda \equiv 1 \pmod{3}$ . Then  $M\lambda \equiv 2 \pmod{3}$  so  $M\lambda \notin \Sigma_{3,\bar{2}}$ , a contradicting membership in (1,M). Hence no such  $\lambda$  exist, and  $\mathcal{C}(1,M) = \{0\}$ .
- (2) Suppose  $M \equiv 1 \pmod{3}$ . To show  $\mathcal{C}(1,M)$  is an infinite set it suffices to exhibit one nonzero element  $\lambda \in \mathcal{C}^*(1,M)$ , because  $3^j \lambda \in \mathcal{C}^*(1,M)$  for all  $j \geq 0$ . We may construct such an element  $\lambda = (\cdots d_2 d_1 d_0)_3$  recursively, starting with the choice  $d_0 = 1$ . Write  $M = \sum_{j=0}^n a_j 3^j$ , with  $a_0 = 1$ . Let  $M\lambda = \sum_{j=0}^{\infty} c_j 3^j$ . Then the k-th digit satisfies

$$c_k \equiv d_k + \left(\sum_{j=1}^n a_j d_{n-j}\right) + e_{k-1} \pmod{3}$$

(with the convention  $d_{-1} = d_{-2} = \cdots = d_{-n} = 0$ ), and with  $e_{k-1}$  encoding the "carry digit" information, from the previous terms, which is completely determined by  $(d_0, d_1, ..., d_{k-1})$  Since we have two choices 0, 1 for  $d_k$ , at least one of them will foce  $c_k \neq 2 \pmod{3}$ . Thus we can recursively construct an admissible  $\lambda$  by induction on k.

It is possible to make a detailed analysis of the structure of C(1, M) with  $M \equiv 1 \pmod{3}$ , and determine their Hausdorff dimensions, which we consider elsewhere. One can show that infinite set C(1, M) can be either countable or uncountable, e.g. C(1, 49) is countably infinite, while C(1, 7) is uncountable.

Now we upper bound the Hausdorff dimension of  $\mathcal{C}(1, M)$ . For  $M = 3^j$ ,  $(j \ge 0)$  we have  $\mathcal{C}(1, 3^j) = \Sigma_{3,\bar{2}}$ , whence  $\dim_H(\mathcal{C}(1, 3^j)) = \log_3(2) \approx 0.63$ . The following result treats all other  $M \ge 1$ .

**Proof of Theorem 1.6.** We suppose that M > 1 is an integer that is not a power of 3, i.e. its ternary expansion  $(M)_3$  contains at least two nonzero ternary digits. Our object is to upper bound the Hausdorff dimension of

$$\mathcal{C}(1,M) := \Sigma_{3,\bar{2}} \cap M\Sigma_{3,\bar{2}},$$

by  $\frac{1}{2}$ . By the discussion above we may reduce to the case that gcd(M,3) = 1, and by Lemma 4.1 we may suppose  $M \equiv 1 \pmod{3}$ , since the Hausdorff dimension is 0 if  $M \equiv 2 \pmod{3}$ . Thus we can write

<span id="page-22-1"></span>
$$(M)_3 = b_0 + b_m 3^m + \sum_{j=m+1}^n b_j 3^j, \quad b_j \in \{0, 1, 2\}, \text{ with } b_0 b_m \neq 0.$$
 (4.4)

and  $b_0 = 1$ , where the m-th digit is the first nonzero ternary digit after the 0-th digit.

We will study the minimal covers of  $\mathcal{C}(1,M)$  with 3-adic open sets of measure  $3^{-r-1}$  that specify the first r+1 digits of the 3-adic expansion of a number  $\lambda \in \mathcal{C}(1,M)$ . These sets are congruence classes (mod  $3^{r+1}$ ) and they have diameter  $3^{-(r+1)}$ . We call a congruence class  $\lambda$  (mod  $3^{r+1}$ ) admissible if  $\mathcal{C}^*(1,M)$  contains at least one element in this congruence class. Our object is to bound above the number of admissible congruence classes  $\lambda$  (mod  $3^{r+1}$ )

Set  $\lambda = \sum_{j=0}^{\infty} d_j 3^j \in \Sigma_{3,\bar{2}}$ , so that each  $d_j = 0$  or 1. Now define the digits  $a_j$  by

$$M\lambda = \sum_{j=0}^{\infty} a_j 3^j, \quad a_j \in \{0, 1, 2\}.$$

The condition that  $M\lambda \in \Sigma_{3,\bar{2}}$  means each  $a_j = 0$  or 1 which imposes extra constraints on the  $d_j$ 's.

Claim 1. Suppose that  $(d_0, d_1, ..., d_{2lm+k-1})$  with  $0 \le k < m$  of  $\lambda \in C(1, M)$  are fixed. Then at least one of the following conditions holds:

- (i) There is at most one admissible value for  $d_{2lm+k}$  in  $\lambda$  (mod  $3^{2lm+k+1}$ ).
- (ii) There are two admissible values for  $d_{2lm+k}$  for  $\lambda$  (mod  $3^{2lm+k+1}$ ) and for any fixed choices of  $(d_{2lm+k+1}, d_{2lm+k+2}, ..., d_{(2l+1)m+k-1})$  at most three of the four possible values of  $(d_{2lm+k}, d_{(2l+1)m+k})$  give admissible sequences for  $\lambda$  (mod  $3^{(2l+1)m+k}$ ).

To prove the claim, suppose that condition (i) doesn't hold. We then examine the digit  $a_{(2l+1)m+k}$  using

<span id="page-22-0"></span>
$$M\lambda \equiv b_0 d_{(2l+1)m+k} 3^{(2l+1)m+k} + b_m d_{(2l+m)+k} 3^{(2l+1)m+k} + M(\sum_{j=0}^{2lm+k-1} d_j 3^j) + b_0 d_{2lm+k} 3^{2lm+k} \pmod{3^{(2l+1)m+k+1}}.$$
(4.5)

Define the digits  $r_i$  by

$$M(\sum_{j=0}^{2lm+k-1} d_j 3^j) = \sum_{j=0}^{\infty} r_j 3^j, \quad r_j \in \{0, 1, 2\}.$$

We assert that (4.5) then gives the congruence

<span id="page-23-0"></span>
$$a_{(2l+1)m+k} \equiv b_0 d_{(2l+1)m+k} + b_m d_{2lm+k} + r_{(2l+l)m+k} \pmod{3}. \tag{4.6}$$

That is, we assert there cannot be any extra "carry digit" from lower order terms that affects the (2l+1)m+k-th 3-adic digit, coming from the addition of  $b_0d_{2lm+k}3^{2m+k}$  in (4.5). Namely, the extra term  $b_0d_{2lm+k}3^k$ , where  $d_{2lm+k}=0$  or 1 contributes nothing if  $d_{2lm+k}=0$ , while if  $d_{2lm+k}=1$  By our assumption that (i) doesn't hold, both values  $d_{2lm+k}=0$ , 1 occur for admissible  $\lambda \pmod{3^{2lm+k}}$  for these digits. Since  $b_0=1$  and the 3-adic digit of  $M\lambda$  in the (2lm+k+1)-st place is 0 or 1, this digit must have been 0 when  $d_{2lm+k}=0$ , and 1 when  $d_{2lm+k}=1$ , so there can be no "carry digit" in the addition of  $b_0d_{2lm+k}3^k$ , as asserted.

Now consider the pairs  $(d_{2lm+k}, d_{(2l+1)m+k})$ . Of the four values (00), (01), (10), (11) that these may take, the quantities  $b_0d_{(2l+1)m+k} + b_md_{2lm+k}$  with  $b_0 = 1$  and  $b_m = 1$  or 2 will cover all residue classes ( mod 3). In particular, at least one choice will result in  $a_{(2l+1)m+k} \equiv 2 \pmod{3}$  in (4.6), and so give a non-admissible set of digits (mod  $3^{(2l+1)m+k}$ ). This proves (ii), and the claim.

Claim 2. For M having the ternary expansion (4.4) and a given  $r \geq 2m$  there are at most  $3^{\frac{1}{2}r+2m}$  admissible congruence classes in C(1, M) (mod  $3^r$ ).

To prove the claim, we group the 3-adic digits in pairs  $(d_{2jm+k}, d_{(2j+1)m+k)})$ ,  $0 \le k < m$ , for all pairs with  $(2j+1)m+k \le r$ . There are at most 2m-1 unpaired digits. Claim 1 establishes that, conditional on the choice of all other allowed digits, there are at most three permitted choices for the set of paired digits. For each unpaired digit there are at most two choices for its value. Since the number of paired digits is at most  $\frac{1}{2}(r+1)$  the total number of admissible sequences (mod  $3^{r+1}$ ) is at most  $3^{\frac{1}{2}(r+1)}2^{2m-1}$ , which implies Claim 2.

To conclude the proof, Claim 2 implies that we have a covering  $\mathcal{I}_r$  of  $\mathcal{C}(1, M)$  with a set of at most  $3^{(\frac{1}{2}r+2m)}$  sets, each of diameter  $3^{-(r+1)}$ . For each  $\epsilon > 0$  this covering satisfies

$$\sum_{I \in \mathcal{I}_r} |I|^{\frac{1}{2} + \epsilon} \le 3^{(\frac{1}{2}r + 2m} (3^{-(r+1)})^{\frac{1}{2} + \epsilon} \le 3^{-(r+1)\epsilon}.$$

Letting  $r \to \infty$ , this bound implies  $\dim_H(\mathcal{C}(1,M)) \leq \frac{1}{2} + \epsilon$ . Letting  $\epsilon \to 0$  gives the result.

We do not know whether the bound in Theorem 1.5 is sharp. However it is possible to show that C(1,7) has  $\dim_H C(1,7) = \log_3(\frac{1+\sqrt{5}}{2}) \approx 0.43$ .

**Proof of Theorem 1.7.** We suppose are given N a positive integer with  $N \in \Sigma_{3,\bar{2}} \int \mathbb{Z}$  and  $1 \leq M_1 < M_2 < \cdots < M_k$  with all  $NM_i \in \Sigma_{3,\bar{2}}$ . Our object is to obtain an explicit nonzero lower bound on the Hausdorff dimension  $\dim_H(\mathcal{C}(M_1, M_2, \cdots, M_k))$ . We set n equal to the number of ternary digits in  $NM_k$ , so that  $n = \lceil \log_3 NM_k \rceil$ . Now we consider the set

$$\Sigma_C := \{ \lambda = (\cdots d_2 d_1 d_0)_3 : \text{ all blocks } d_{(k+1)n-1} \cdots d_{kn+1} d_{kn} \in \{0^n, \ (N)_3\} \ \} \subset \Sigma_{3,\overline{2}}.$$

Since each  $NM_j \in \Sigma_{3,\bar{2}}$  is an integer with at most n ternary digits, we have

$$M_j\Sigma_C := \{\lambda = (\cdots d_2d_1d_0)_3 : \text{ all blocks } d_{(k+1)n-1}\cdots d_{kn+1}d_{kn} \in \{0^n, (NM_j)_3\} \} \subset \Sigma_{3,\bar{2}}.$$

Thus  $\Sigma_C \subset \mathcal{C}(M_1, M_2, \dots, M_k)$ . By inspection  $\Sigma_C$  is a Cantor set which has Hausdorff dimension

$$\dim_H \Sigma_C = \frac{\log_3(2)}{\log_3(3^n)} = \frac{\log_3(2)}{\lceil \log_3(NM_k) \rceil},$$

and the result follows.

## 5. Furstenberg Conjecture and Transversality of Semigroup Actions

In 1970 Furstenberg [10, p. 43] formulated the following conjecture which is in the same direction as Erdős's question.

**Conjecture 2'.** (Furstenberg) Suppose p and q are not powers of the same integer. Then the expansions to the base B = pq of the powers  $\{(p^n)_{pq} : n \ge 1\}$  have the property that any given finite pattern of consecutive base B digits occurs in  $(p^n)_{pq}$  for all sufficiently large n.

For example, for p=2 and q=3, this conjecture asserts that any given pattern of base B=6 digits will occur as consecutive digits in the base 6 expansion of  $(2^n)_6$ , for all sufficiently large n. The restriction to products B=pq of two (or more) multiplicatively independent elements was motivated by results in Furstenberg's seminal work [9]. There he showed that for any irrational number  $\theta$  the set  $\{p^mq_n\theta(mod\ 1): m, n \geq 0\}$  is dense on the torus  $\mathbb{R}/\mathbb{Z}$ . However it is well known that there is an uncountable set of irrational numbers  $\theta$  for which  $\{p^m\theta: m \geq 0\}$  is not dense on the torus.

Conjecture E in the introduction proposes nevertheless that Furstenberg's conjecture continues to hold when the base B=q is a prime (in the special case p=2, q=3). More generally one can ask whether Furstenberg's conjecture might be valid more generally for base B expansions for arbitrary B with gcd(B,p)=1.

A main object of Furstenberg [10] was to introduce a notion of transversality of two semigroups of transformations  $S_1$  and  $S_2$  acting on a compact metric space X with respect to a (suitable) dimension function dim(A) defined on all closed sets A.

**Definition 5.1.** Two closed sets A and B in a compact metric space X are transverse (for a given dimension function) if

$$dim(A \cap B) \le \max(dim(A) + dim(B) - dim(X), 0).$$

**Definition 5.2.** Two semigroups  $S_1$  and  $S_2$  acting on a compact metric space X are transverse (for a given dimension function) if any closed  $S_1$ -invariant set A and any closed  $S_2$ -invariant set B are themselves transverse, for that dimension function.

He obtained as an immediate consequence of this definition the following result concerning simultaneous invariant sets ([10, p. 42]), which draws on earlier work ([9]).

**Proposition 5.1.** (Furstenberg) Suppose that  $S_1$  and  $S_2$  are transverse semigroups acting on a compact metric space X, and that  $S_1$  has the additional property:

(\*) If A is a closed 
$$S_1$$
-invariant set with  $dim(A) = dim(X)$ , then  $A = X$ .

Then any proper closed subset of X invariant under both  $S_1$  and  $S_2$  has dim(A) = 0.

Furstenberg does not construct any transverse semigroups, but as evidence for their existence shows for the following pair of transformation semigroups that their (nontrivial) simultaneously invariant closed sets satisfy this property ([10, Theorem 3]).

**Proposition 5.2.** (Furstenberg) Let  $\mathbb{Z}_r$  be the ring of r-adic integers, and suppose that r = pq with p > 1 and q > 1 not both powers of the same integer. Define transformations  $D_s(x) = \lfloor \frac{x}{s} \rfloor$ , for s = p, q, and pq, and note that  $D_{pq} = D_p D_q = D_q D_p$ . Let  $\mathcal{S}_p$  and  $\mathcal{S}_q$  denote the semigroups generated by  $D_p$  and  $D_q$ , respectively. If A is a simultaneously  $\mathcal{S}_p$  and  $\mathcal{S}_q$  invariant proper closed subset of  $\mathbb{Z}_r$ , then A has Hausdorff dimension zero.

The proof of this result draws on his earlier work ([9]). Furstenberg [10, p. 45] goes on to conjecture that  $S_p$  and  $S_q$  are transverse semigroups acting on  $\mathbb{Z}_r$ .

Conjectures A and B in the introduction are partially motivated by Furstenberg's framework but fall outside it. One could approach Conjecture A by considering only the ternary expansions of fractional parts  $\{\{\lambda 2^n\}\}$ , and thus iterating  $x \to 2x$  on the compact space  $X = \mathbb{R}/\mathbb{Z}$ . This defines a larger exceptional set  $\mathcal{E}(\mathbb{R}/\mathbb{Z})$ , which contains  $\mathcal{E}(\mathbb{R})$ . Does  $\mathcal{E}(\mathbb{R}/\mathbb{Z})$  have Hausdorff dimension zero? This set includes all dyadic rationals (thus  $\lambda = 1$ ), which is a dense set in  $\mathbb{R}/\mathbb{Z}$ , so its closure is the whole space X, and is not covered by Furstenberg's results.

Furstenberg's formulation does not apply to semigroups of transformations on the real numbers because  $\mathbb{R}$  is not compact. One may ask: Can Furstenberg's framework be generalized to apply to semigroups of operators acting on the real numbers, or the integers?

### 6. Concluding Remarks

We conclude by reviewing some history related to Erdős's question. Erdős [4] raised his question on ternary expansions of  $2^n$  in connection with his conjecture that the binomial coefficient  $\binom{2n}{n}$  is not squarefree for all  $n \geq 5$ . This binomial coefficient is divisible by 4 except for  $n = 2^k$ , so it is natural to examine when larger primes divide  $\binom{2^{k+1}}{2^k}$ . Here one has

3 does not divide 
$$\binom{2^{k+1}}{2^k} \iff$$
 The ternary expansion of  $2^n$  omits the digit 2,

as follows from Lucas's theorem (Lucas[16], see Graham et al. [14, Exercise 5.61]). This led Erdős to raise his ternary expansion question, since a positive answer to it would establish his binomial coefficient conjecture.

As it turned out, Erdős's binomial coefficient conjecture was later resolved affirmatively, without answering the ternary expansion question. In 1985 Sarkozy [21] proved that  $\binom{2n}{n}$  is not squarefree for all sufficiently large n. About 1995, Granville and Ramaré [11] and, independently, Velammal [24] proved it for all  $n \geq 5$ .

The theme of this paper is that Erdős's unconventional question retains interest for its own sake, even though the problem that originally motivated its study has been solved.

# <span id="page-26-9"></span>References

- <span id="page-26-6"></span>[1] A. Baker, Transcendental Number Theory, Cambridge University Press: Cambridge 1975
- <span id="page-26-5"></span>[2] A. Dubickas, Arithmetical properties of powers of algebraic integers, Bull. Lond. Math. Soc. 38 (2006), 70–80.
- <span id="page-26-0"></span>[3] A. Dubickas and A. Novikas, Integer parts of powers of rational numbers, Math. Z. 251 (2005), 635–648.
- <span id="page-26-2"></span>[4] P. Erd˝os, Some unconventional problems in number theory, Math. Mag. 52, No. 2 (1979), 67–70.
- [5] P. Erd˝os and R. L. Graham, Old and New Problems and Results in Combinatorial Number Theory, Monograph No. 28 de L'Enseign. Math., Univ. of Geneva 1980.
- <span id="page-26-10"></span>[6] K. Falconer, The geometry of fractal sets, Cambridge Tracts in Mathematics No. 85, Cambridge Univ. Press: Cambridge 1985.
- <span id="page-26-4"></span>[7] K. Falconer, Fractal Geometry: Mathematical Foundations and Applications, John Wiley & Sons: Chichester 1990.
- [8] L. Flatto, J. C. Lagarias and A. Pollington, On the range of fractional parts {ξ( p q ) <sup>n</sup>}, Acta Arith. 70 (1995), 125–147.
- <span id="page-26-8"></span>[9] H. Furstenberg, Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation, Math. Systems Theory 1 (1967) 1–49.
- <span id="page-26-7"></span>[10] H. Furstenberg, Intersections of Cantor sets and transversality of semigroups, in: Problems in Analysis: (Symposium Salomon Bochner, Princeton Univ. 1969), pp. 41–59, Princeton Univ. Press; Princeton 1970.
- <span id="page-26-13"></span>[11] A. Granville and O. Ramar´e, Explicit bounds on exponential sums and the scarcity of sqarefree binomial coefficients, Mathematika 43 (1996), 73–107.
- <span id="page-26-1"></span>[12] H. Gupta, Powers of 2 and sums of distinct powers of 3, Univ. Beograd Publ. Elecktrotehn. Fak. Ser. Mat. Fiz. No. 602–633 (1978), 151–158. (MR 0580438)
- <span id="page-26-12"></span><span id="page-26-3"></span>[13] R. K. Guy, Unsolved Problems in Number Theory, Second Edition, Springer-Verlag: New York 1994.
- [14] R. L. Graham, D. Knuth and O. Patashnik, Concrete Mathematics, Second Edition. Addison-Wesley: Reading, Mass. 1994.
- [15] D. Lind and B. Marcus, An Introduction to Symbolic Dynamics and Coding, Cambridge Univ. Press: Cambridge 1995.
- <span id="page-26-11"></span>[16] E. Lucas, Sur les congruences des nombres eul´eriens et des coefficients diff´erentials des fonctions trigonom´etriques, suivant un module premier, Bull. Soc. Math. France 6 (1878), 49–54.
- [17] R. D. Mauldin and S. C. Williams, Hausdorff dimension in graph directed constructions, Trans. Amer. Math. Soc. 309 (1988), 811–829.

- <span id="page-27-3"></span><span id="page-27-0"></span>[18] W. Narkiewicz, A note on a paper of H. Gupta concerning powers of 2 and 3, Univ. Beograd Publ. Elecktrotehn. Fak. Ser. Mat. Fiz. No. 678–715 (1980), 173–174. (MR 0623247)
- <span id="page-27-4"></span>[19] G. Rhin, Approximants de Pad´e et mesures effectives d'irrationalit´e, Progress in Mathematics, 71 (1987), 155–164.
- [20] C. A. Rogers, Hausdorff Measures, Cambridge University Press: Cambridge 1970. (Reprint: 1998).
- <span id="page-27-5"></span><span id="page-27-2"></span>[21] A. S´ark¨ozy, On divisors of binomial coefficients I, J. Number Theory 20 (1985) , 70–80.
- [22] J. Simons and B. M. M. de Weger, Theoretical and computational bounds for m-cycles of the 3n + 1 problem, Acta Arith. 117 (2005), 51–70.
- <span id="page-27-1"></span>[23] N. E. Slater, Gaps and steps for the sequence nθ (mod 1), Math. Proc. Camb. Phil. Soc. 63 (1967), 1115–1123.
- <span id="page-27-6"></span>[24] G. Velammal, Is the binomial coefficient 2n n squarefree?, Hardy-Ramanujan J. 18 (1995), 23–45.

Jeffrey C. Lagarias Dept. of Mathematics The University of Michigan Ann Arbor, MI 48109-1043 email: lagarias@umich.edu