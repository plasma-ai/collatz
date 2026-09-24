# SETS OF BOUNDED DISCREPANCY FOR MULTI-DIMENSIONAL IRRATIONAL ROTATION

#### SIGRID GREPSTAD AND NIR LEV

ABSTRACT. We study bounded remainder sets with respect to an irrational rotation of the d-dimensional torus. The subject goes back to Hecke, Ostrowski and Kesten who characterized the intervals with bounded remainder in dimension one.

First we extend to several dimensions the Hecke-Ostrowski result by constructing a class of d-dimensional parallelepipeds of bounded remainder. Then we characterize the Riemann measurable bounded remainder sets in terms of "equidecomposability" to such a parallelepiped. By constructing invariants with respect to this equidecomposition, we derive explicit conditions for a polytope to be a bounded remainder set. In particular this yields a characterization of the convex bounded remainder polygons in two dimensions. The approach is used to obtain several other results as well.

#### 1. Introduction

<span id="page-0-2"></span>1.1. Let  $\alpha = (\alpha_1, \dots, \alpha_d)$  be a vector in  $\mathbb{R}^d$ , such that the numbers  $1, \alpha_1, \alpha_2, \dots, \alpha_d$  are linearly independent over the rationals. It is a classical fact that under this condition, the sequence  $\{n\alpha\}$  is equidistributed on the d-dimensional torus  $\mathbb{T}^d = \mathbb{R}^d/\mathbb{Z}^d$ , meaning that

<span id="page-0-0"></span>
$$\frac{1}{n} \sum_{k=0}^{n-1} \chi_S(x + k\alpha) \to \text{mes } S \quad (n \to \infty)$$
 (1.1)

for any  $x \in \mathbb{T}^d$  and any Riemann measurable set  $S \subset \mathbb{T}^d$  (a set S is Riemann measurable if its boundary has measure zero). Here,  $\chi_S$  denotes the indicator function of S.

The equidistribution of the sequence  $\{n\alpha\}$  with respect to the set S can be measured quantitatively by means of the discrepancy function, defined by

<span id="page-0-1"></span>
$$D_n(S, x) = \sum_{k=0}^{n-1} \chi_S(x + k\alpha) - n \operatorname{mes} S.$$
 (1.2)

Thus (1.1) can be reformulated by saying that  $D_n(S, x) = o(n), n \to \infty$ .

It was discovered that for certain special sets S, a far better estimate for the discrepancy can be given. Hecke [17] and Ostrowski [24, 25] showed that if  $I \subset \mathbb{T}$  is an interval with length in  $\mathbb{Z}\alpha + \mathbb{Z}$  then  $D_n(I, x)$  remains bounded as  $n \to \infty$ . The converse to this result, conjectured by Erdős and Szüsz in [5], was confirmed by Kesten [20], who proved that the discrepancy  $D_n(I, x)$  is bounded only if the length of I is in  $\mathbb{Z}\alpha + \mathbb{Z}$ .

The study of this phenomenon for sets more general than intervals, and in higher dimensions, has led to the notion of a *bounded remainder set* (BRS). A measurable set

Date: October 21, 2014.

<sup>2010</sup> Mathematics Subject Classification. 11K38, 11J71, 52B45.

Keywords. Discrepancy, bounded remainder set, equidecomposability, scissors congruence.

Research partially supported by the Israel Science Foundation grant No. 225/13.

S is called a BRS if there is a constant  $C = C(S, \alpha)$ , such that  $|D_n(S, x)| \leq C$  for every n and almost every x. One can show that if  $\sup_n |D_n(S, x)| < \infty$  for every x in some set of positive measure, or even just for one x if S is Riemann measurable, then  $D_n(S, x)$  is actually bounded almost everywhere with a uniform constant, which leads to the above definition of a bounded remainder set (see Propositions 2.1 and 2.2 in §2).

Bounded remainder sets have been studied by Szüsz [34, 35], Furstenberg, Keynes and Shapiro [7], Petersen [26], Halász [14], Oren [23], Rauzy [27, 28], Liardet [21], Ferenczi [6] and others, see also [16, 32, 36]. Some authors have also considered bounded remainder sets in  $\mathbb{R}^d$ , identifying S with its image under the canonical projection  $\mathbb{R}^d \to \mathbb{T}^d$ . In this context, the discussion was restricted to sets S which are simple, meaning that the canonical projection restricted to S is injective. Here we will extend the discussion to bounded sets S in  $\mathbb{R}^d$  which are not necessarily simple, by considering the projection of S as a multiset on  $\mathbb{T}^d$  with multiplicity function

<span id="page-1-0"></span>
$$\chi_S(x) = \sum_{k \in \mathbb{Z}^d} \mathbb{1}_S(x+k), \tag{1.3}$$

where  $\mathbb{1}_S$  is the indicator function of S in  $\mathbb{R}^d$ . The definition of a BRS can be easily extended to this setting by understanding  $\chi_S$  in (1.2) to be the multiplicity function defined by (1.3).

1.2. By the Hecke-Ostrowski-Kesten result mentioned above, an interval  $I \subset \mathbb{R}$  is a BRS if and only if its length belongs to  $\mathbb{Z}\alpha + \mathbb{Z}$ . Hartman [15] raised the question of whether this result admits a higher-dimensional analog.

Non-trivial examples of bounded remainder sets (parallelograms) in two dimensions were first given by Szüsz [34], which include, for instance, the parallelogram spanned by the vectors  $(\alpha_1, \alpha_2)$  and  $(\alpha_1/\alpha_2, 0)$ . An extension of this result for "cylindric" sets in higher dimensions was later obtained by Liardet [21] (see §2 below).

In the first of our main results in this paper we exhibit a new class of bounded remainder parallelepipeds.

<span id="page-1-1"></span>**Theorem 1.** Any parallelepiped in  $\mathbb{R}^d$  spanned by vectors  $v_1, \ldots, v_d$  belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a bounded remainder set.

By a parallelepiped spanned by vectors  $v_1, \ldots, v_d$  we mean a set of the form

$$P = \left\{ \sum_{k=1}^{d} t_k v_k : 0 \le t_k < 1 \right\},\,$$

where  $v_1, \ldots, v_d$  are linearly independent vectors in  $\mathbb{R}^d$ .

Theorem 1 may be viewed as an extension to higher dimensions of the Hecke-Ostrowski result on bounded remainder intervals in dimension one. See §3, where we also formulate a more general version of this result (Theorem 3.8).

Since the union of two disjoint BRS is a BRS, it follows from Theorem 1 that any polytope which can be tiled by a finite number of parallelepipeds spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a BRS. In particular, this implies:

<span id="page-1-2"></span>**Corollary 1.** Any convex, centrally symmetric polygon in  $\mathbb{R}^2$  with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^2$  is a bounded remainder set. More generally, any zonotope in  $\mathbb{R}^d$  with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a bounded remainder set.

Recall that a zonotope is a convex polytope which can be represented as the Minkowski sum of several line segments. Equivalently, a zonotope is a convex, centrally symmetric polytope with centrally symmetric k-dimensional faces for  $2 \le k \le d-1$ . Thus in  $\mathbb{R}^2$  the zonotopes are the convex, centrally symmetric polygons.

It is known that the measure  $\gamma$  of any bounded remainder set S must be of the form

<span id="page-2-0"></span>
$$\gamma = n_0 + n_1 \alpha_1 + \dots + n_d \alpha_d, \tag{1.4}$$

where  $n_0, \ldots, n_d$  are integers. This is a generalization of Kesten's theorem, see Proposition 2.4 in §2. Conversely, any positive number  $\gamma$  of the form (1.4) may be realized as the measure of some bounded remainder set [14]. It is a useful fact, as we will see below, that such a set may be chosen to be a parallelepiped of the form in Theorem 1.

<span id="page-2-2"></span>Corollary 2. Let  $\gamma$  be a positive number of the form (1.4). Then there exists a bounded remainder parallelepiped P, spanned by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , with mes  $P = \gamma$ .

We also show that if, moreover,  $\gamma \leq 1$ , then P may be chosen to be a simple set.

1.3. Two measurable sets S and S' in  $\mathbb{R}^d$  are said to be *equidecomposable*, or *scissors* congruent, if the set S can be partitioned into finitely many measurable subsets that can be reassembled by rigid motions to form, up to measure zero, a partition of S'. If S and S' belong to a restricted class of sets, e.g. they are Riemann measurable sets, or they are polytopes, then we shall require the pieces of the partition to belong to the same class.

Equidecomposability of polytopes has received much attention, as it goes back to Hilbert's third problem – the question of whether two polyhedra of equal volume are necessarily equidecomposable (by polyhedral pieces). In two dimensions any two polygons of equal area are equidecomposable, but in three dimensions it was shown by Dehn that such a result is no longer true (see [2] for a detailed exposition of the subject).

It is also interesting to consider a restricted notion of equidecomposability, where the pieces of the partition are allowed to be reassembled only by motions belonging to some given subgroup G of all rigid motions. In this context, the most well studied case is the equidecomposability with respect to the group of all translations of  $\mathbb{R}^d$ .

It is not difficult to show that if two sets S and S' are equidecomposable using only translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , and if S is a bounded remainder set, then so is S' (see Proposition 4.1 in §4). Our second main result establishes a converse statement in the case when the two sets are Riemann measurable.

<span id="page-2-1"></span>**Theorem 2.** Let S and S' be two Riemann measurable bounded remainder sets of the same measure. Then S and S' are equidecomposable (by Riemann measurable pieces) using translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  only.

In the case when S, S' are polytopes, our proof yields an equidecomposition using pieces which are polytopes as well.

A combination of Theorems 1, 2 and Corollary 2 allows us to obtain a characterization of the Riemann measurable bounded remainder sets:

<span id="page-2-3"></span>**Corollary 3.** A Riemann measurable set S in  $\mathbb{R}^d$  is a bounded remainder set if and only if it is equidecomposable to some parallelepiped spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , using translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ .

This characterization, in turn, enables us to prove several other results, which will be described next. See also [6] where a different characterization of bounded remainder sets is proposed.

1.4. A key idea in the study of equidecomposability of polytopes with respect to a group of motions G, is the concept of additive G-invariants. A function  $\varphi$  defined on the set of all polytopes in  $\mathbb{R}^d$  is said to be an additive G-invariant if (i) it is additive, namely if  $S_1, S_2$  are two polytopes with disjoint interiors then  $\varphi(S_1 \cup S_2) = \varphi(S_1) + \varphi(S_2)$ ; and (ii) it is invariant under motions of the group G, that is  $\varphi(S) = \varphi(g(S))$  whenever S is a polytope and  $g \in G$ . It is clear that a necessary condition for two polytopes S and S' to be G-equidecomposable is that  $\varphi(S) = \varphi(S')$  for any additive G-invariant  $\varphi$ . A general problem is to construct a "complete set" of additive G-invariants, namely invariants which together provide a necessary and sufficient condition for two polytopes of the same volume to be G-equidecomposable.

In his solution to Hilbert's third problem, Dehn found additive invariants with respect to the group of all rigid motions, which allowed him to show that a cube and a regular tetrahedron in  $\mathbb{R}^3$  are not equidecomposable. Dehn invariants for polytopes in  $\mathbb{R}^d$  have also been studied, and shown to form a complete set in dimension d = 3, 4 [18, 33], but it remains an open problem to explicitly describe invariants which give a necessary and sufficient condition for equidecomposability in dimension  $d \geq 5$ .

Additive invariants with respect to the group of all translations of  $\mathbb{R}^d$  were introduced by Hadwiger and proved to form a complete set in any dimension [12, 13, 19, 29].

By constructing Hadwiger-type invariants with respect to the group of translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  (a countable, dense subgroup of all the translations), we can derive from Corollary 3 explicit conditions for a polytope S to be a bounded remainder set. This applies already in dimension one, where it yields the characterization due to Oren [23] of the finite unions of intervals with bounded remainder:

Let  $S \subset \mathbb{R}$  be the union of N disjoint intervals  $[a_j, b_j]$ ,  $1 \leq j \leq N$ . Then S is a bounded remainder set if and only if there exists a permutation  $\sigma$  of  $\{1, \ldots, N\}$  such that  $b_{\sigma(j)} - a_j \in \mathbb{Z}\alpha + \mathbb{Z}$  for each  $1 \leq j \leq N$ .

In two dimensions we obtain the following characterization of the convex polygons with bounded remainder:

<span id="page-3-2"></span>**Theorem 3.** Let S be a convex polygon in  $\mathbb{R}^2$ . Then S is a bounded remainder set if and only if it is centrally symmetric, and for each pair of parallel edges e and e' the following two conditions are satisfied:

- <span id="page-3-0"></span>(i) There are two points, one on the edge e and the other on the edge e', which differ by a vector in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ ;
- <span id="page-3-1"></span>(ii) If the midpoints of the edges e and e' do not differ by a vector in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ , then the vectors e, e' themselves belong to  $\mathbb{Z}\alpha + \mathbb{Z}^2$ .

Notice that conditions (i) and (ii) are satisfied if the vertices of S lie in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ . See also [1], where a similar characterization is given of the convex polygons S for which the function  $\chi_S$  is constant a.e. (in particular, such a polygon is a BRS).

In higher dimensions we also get non-trivial conditions for a polytope S to be a bounded remainder set. For example:

<span id="page-4-2"></span>**Theorem 4.** For a convex polytope S in  $\mathbb{R}^d$  to be a bounded remainder set, it is necessary that S is centrally symmetric and has centrally symmetric (d-1)-dimensional faces.

Recall that we also gave a sufficient condition for a convex polytope to be a BRS, namely that it is a zonotope with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  (Corollary 1). In three dimensions, we thus obtain the following

<span id="page-4-3"></span>**Corollary 4.** Let S be a convex polyhedron in  $\mathbb{R}^3$  with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^3$ . Then S is a bounded remainder set if and only if it is a zonohedron, namely S is centrally symmetric and has centrally symmetric faces.

As another application to our approach, we show how to derive a result due to Liardet [21] that characterizes the bounded remainder multi-dimensional rectangles with sides parallel to the coordinate axes:

If  $S \subset \mathbb{R}^d$  is the product of d intervals  $I_1 \times \cdots \times I_d$  then S is a bounded remainder set if and only if the length of one of the intervals  $I_j$  belongs to  $\mathbb{Z}\alpha_j + \mathbb{Z}$ , while the lengths of all the other intervals belong to  $\mathbb{Z}$ .

The above results merely illustrate how the characterization of bounded remainder polytopes in terms of equidecomposability may be used in some special cases of interest. The general conditions, formulated in terms of Hadwiger-type invariants with respect to the group of translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , are presented in §5.

1.5. We continue with some further applications to the characterization of Riemann measurable bounded remainder sets.

Let us indicate the property that the numbers  $1, \alpha_1, \alpha_2, \ldots, \alpha_d$  are linearly independent over the rationals by saying that  $\alpha$  is an *irrational vector*. Given two irrational vectors  $\alpha$  and  $\beta$  in  $\mathbb{R}^d$ , one may attempt to find relations between the bounded remainder sets corresponding to the vector  $\alpha$  and those corresponding to the vector  $\beta$ .

For example, it is known that the condition  $\alpha \in \mathbb{Z}\beta + \mathbb{Z}^d$  implies that any BRS with respect to  $\alpha$  is also a BRS with respect to  $\beta$  (see Proposition 2.5 in §2).

We consider a more general situation of an invertible linear map T on  $\mathbb{R}^d$ , which maps bounded remainder sets with respect to  $\alpha$  to bounded remainder sets with respect to  $\beta$ . The following result describes completely the linear maps satisfying this condition with respect to Riemann measurable bounded remainder sets.

<span id="page-4-1"></span>**Theorem 5.** Let  $\alpha$  and  $\beta$  be two irrational vectors in  $\mathbb{R}^d$ , and let T be an invertible linear map on  $\mathbb{R}^d$ . In order for the image under T of every Riemann measurable BRS with respect to  $\alpha$  to be a BRS with respect to  $\beta$ , it is necessary and sufficient that

<span id="page-4-0"></span>
$$T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d.$$
 (1.5)

In particular, using this for the identity map allows us to characterize the situation when every BRS with respect to  $\alpha$  is also a BRS with respect to  $\beta$ :

<span id="page-4-4"></span>**Corollary 5.** Let  $\alpha$  and  $\beta$  be two irrational vectors in  $\mathbb{R}^d$ . In order for every bounded remainder set with respect to  $\alpha$  to be a bounded remainder set also with respect to  $\beta$ , it is necessary and sufficient that  $\alpha \in \mathbb{Z}\beta + \mathbb{Z}^d$ .

See §6, where we also give a parametrization of all the couples  $(\beta, T)$  satisfying condition (1.5) for a given irrational vector  $\alpha$  (Theorem 6.1), and prove a version of Theorem 5 for not necessarily Riemann measurable bounded remainder sets (Theorem 6.2).

1.6. Another result is concerned with the notion of the transfer function of a bounded remainder set. It is well-known that a measurable set S is a BRS if and only if there exists a bounded, measurable function q on the torus  $\mathbb{T}^d$  such that

$$\chi_S(x) - \operatorname{mes} S = g(x) - g(x - \alpha) \quad \text{a.e.}$$
 (1.6)

This equation is known as the *cohomological equation* for S (sometimes this equation is considered with  $g(x + \alpha)$  instead of  $g(x - \alpha)$  on the right hand side, but it is easy to change from one convention to the other). The function g is unique a.e. up to an additive constant, and is called the *transfer function* for S.

Our proof of Theorem 1 is based on the explicit construction of a bounded transfer function for a parallelepiped spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . Theorem 2, in turn, is proved by the explicit construction of an equidecomposition of any two Riemann measurable bounded remainder sets. These results thus essentially enable us to determine the transfer function g of a Riemann measurable BRS explicitly. In particular, we obtain:

<span id="page-5-2"></span>**Theorem 6.** If  $S \subset \mathbb{R}^d$  is a Riemann measurable bounded remainder set, then it has a Riemann integrable transfer function.

1.7. The rest of the paper is organized as follows. In §2 we survey the basic results on bounded remainder sets. In §3 we study parallelepipeds of bounded remainder, and in particular prove that any parallelepiped spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a bounded remainder set. In §4 we characterize the Riemann measurable bounded remainder sets in terms of equidecomposability with respect to translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . In §5 we study bounded remainder polytopes using Hadwiger-type invariants. In §6 we describe linear maps on  $\mathbb{R}^d$  which map bounded remainder sets with respect to another irrational vector  $\beta$ . In the last §7 we give additional remarks and mention some open problems.

<span id="page-5-0"></span>**Acknowledgement.** We are grateful to Lev Buhovski, Leonid Polterovich and Barak Weiss for their help in various respects related to this work.

#### 2. Preliminaries

2.1. Notation and terminology. A vector  $\alpha = (\alpha_1, \alpha_2, \dots, \alpha_d) \in \mathbb{R}^d$  will be called an *irrational vector* if the numbers  $1, \alpha_1, \dots, \alpha_d$  are linearly independent over the rationals. Thus  $\alpha$  is irrational if and only if the points  $\{n\alpha\}$  are dense on the torus  $\mathbb{T}^d = \mathbb{R}^d/\mathbb{Z}^d$ .

For a bounded, measurable set  $S \subset \mathbb{R}^d$  we denote by

$$\chi_S(x) = \sum_{k \in \mathbb{Z}^d} \mathbb{1}_S(x+k)$$

the multiplicity function of the projection of S on  $\mathbb{T}^d$ . Since  $\chi_S$  is  $\mathbb{Z}^d$ -periodic, we shall consider it as a function on  $\mathbb{T}^d$ . We say that S is a *simple set* if  $\chi_S$  is  $\{0,1\}$ -valued.

We say that S is a bounded remainder set (BRS) if there is a constant  $C = C(S, \alpha)$  such that

<span id="page-5-1"></span>
$$\left| \sum_{k=0}^{n-1} \chi_S(x+k\alpha) - n \operatorname{mes} S \right| \leqslant C \quad (n=1,2,3,\dots) \quad \text{a.e. } x \in \mathbb{T}^d.$$
 (2.1)

A measurable function g on  $\mathbb{T}^d$  will be called a transfer function for S if

<span id="page-6-2"></span>
$$\chi_S(x) - \text{mes } S = g(x) - g(x - \alpha) \quad \text{a.e.}$$
 (2.2)

We denote by  $\widehat{f}(n)$ ,  $n \in \mathbb{Z}^d$ , the Fourier coefficients of a function f on  $\mathbb{T}^d$ . It is easy to check that for a bounded set  $S \subset \mathbb{R}^d$  we have

<span id="page-6-7"></span>
$$\widehat{\chi}_S(n) = \int_S e^{-2\pi i \langle n, x \rangle} dx, \qquad (2.3)$$

and that the cohomological equation (2.2) is equivalent to the condition

<span id="page-6-6"></span>
$$\widehat{g}(n) = \frac{\widehat{\chi}_S(n)}{1 - e^{-2\pi i \langle n, \alpha \rangle}}, \quad n \in \mathbb{Z}^d \setminus \{0\}.$$
 (2.4)

A bounded set  $S \subset \mathbb{R}^d$  is called *Riemann measurable* if its boundary has measure zero, or equivalently, if its indicator function  $\mathbb{1}_S$  is a Riemann integrable function.

2.2. Basic facts on bounded remainder sets. Here we survey the basic results on bounded remainder sets. These results are basically well-known, but in order to make the exposition complete and self-contained we have included short proofs of them.

We start with two propositions clarifying why the definition of a BRS is indeed a natural one. The proofs essentially follow an argument of Petersen [26] (see also [14]).

<span id="page-6-0"></span>**Proposition 2.1.** Let  $S \subset \mathbb{R}^d$  be a bounded, measurable set, and suppose that for each x in some set of positive measure we have

<span id="page-6-3"></span>
$$\sup_{n} \left| \sum_{k=0}^{n-1} \chi_S(x + k\alpha) - n \operatorname{mes} S \right| < \infty. \tag{2.5}$$

Then S is a BRS.

<span id="page-6-1"></span>**Proposition 2.2.** Let  $S \subset \mathbb{R}^d$  be a bounded, Riemann measurable set, and suppose that there exists at least one x satisfying (2.5). Then S is a BRS.

Proof of Proposition 2.1. Let  $f(x) = \chi_S(x) - \text{mes } S$ , and denote

<span id="page-6-5"></span>
$$S_n(x) = \sum_{k=0}^{n-1} f(x+k\alpha).$$
 (2.6)

It is given that  $\sup_n |S_n(x)| < \infty$  for all x in some set E of positive measure in  $\mathbb{T}^d$ . Then there is a constant M such that  $\sup_n |S_n(x)| \leq M$  in some subset  $E' \subset E$  of positive measure. Since

<span id="page-6-4"></span>
$$|S_n(x+j\alpha)| = |S_{n+j}(x) - S_j(x)| \le 2M$$
 (2.7)

for  $x \in E'$ , it follows that  $|S_n| \leq 2M$  on the union  $\bigcup_{j=1}^{\infty} (E' + j\alpha)$ , a set of full measure in  $\mathbb{T}^d$ . Hence S is a BRS.

Proof of Proposition 2.2. With the same notations, we are given that there is a point  $x_0$  such that  $M := \sup_n |S_n(x_0)| < \infty$ . By (2.7) we obtain  $|S_n| \leq 2M$  on the set  $\{x_0 + j\alpha\}$ , a dense subset of  $\mathbb{T}^d$ . Since S is Riemann measurable,  $S_n$  is continuous at almost every point. It follows that  $|S_n| \leq 2M$  a.e., hence S is a BRS.

We proceed with the equivalence of the bounded remainder property and the existence of a bounded transfer function.

**Proposition 2.3.** For a bounded, measurable set  $S \subset \mathbb{R}^d$ , the following are equivalent:

- (i) S is a bounded remainder set.
- (ii) There exists a (real-valued) bounded, measurable function g on  $\mathbb{T}^d$  satisfying the cohomological equation (2.2).

*Proof.* Let  $f(x) = \chi_S(x) - \text{mes } S$ . The cohomological equation (2.2) is equivalent to

<span id="page-7-2"></span>
$$f(x) = h(x) - h(x + \alpha)$$
 a.e., (2.8)

where g and h are related by  $g(x) = -h(x + \alpha)$ . Suppose first that there exists a bounded function h satisfying (2.8). Then the sum  $S_n$  defined by (2.6) becomes  $S_n(x) = h(x) - h(x + n\alpha)$ , and so  $|S_n(x)| \leq 2 ||h||_{\infty}$  a.e. Hence S is a BRS.

Conversely, assume that S is a BRS. Then  $|S_n(x)| \leq C$  a.e., so the function

$$h(x) := \liminf_{n \to \infty} S_n(x)$$

belongs to  $L^{\infty}(\mathbb{T}^d)$ . Taking the liminf as  $n \to \infty$  of both sides in the equality

$$S_n(x+\alpha) = S_{n+1}(x) - f(x)$$

yields  $h(x + \alpha) = h(x) - f(x)$  a.e., so we obtain the required condition (2.8).

**Remark.** It is easy to see that if S is a BRS then the smallest constant  $C = C(S, \alpha)$  satisfying (2.1) is  $C = \operatorname{ess\,sup} g - \operatorname{ess\,inf} g$ , where g is the transfer function of S.

The next result imposes an arithmetical restriction on the measure of a bounded remainder set S. In the case when S is an interval on  $\mathbb{R}$ , this is Kesten's theorem [20]. The proof given is based on an argument due to Furstenberg, Keynes and Shapiro [7] and Petersen [26] (see also [14]).

<span id="page-7-0"></span>**Proposition 2.4.** Let S be a BRS. Then there exist integers  $n_0, n_1, \ldots, n_d$  such that

$$\operatorname{mes} S = n_0 + n_1 \alpha_1 + \dots + n_d \alpha_d. \tag{2.9}$$

*Proof.* Let g be the transfer function in (2.2), and define  $\tau(x) := \exp 2\pi i g(x)$ . We have

$$\tau(x - \alpha) = e^{2\pi i g(x - \alpha)} = e^{2\pi i (g(x) - \chi_S(x) + \text{mes } S)} = \tau(x)e^{2\pi i \text{ mes } S}$$
 a.e.,

since  $\chi_S(x)$  is integer-valued. This shows that  $\tau(x)$  is an eigenfunction of the irrational rotation by  $\alpha$  with eigenvalue  $\exp 2\pi i \operatorname{mes} S$ . All eigenvalues are known to be of the form  $\exp 2\pi i \langle n, \alpha \rangle$  where  $n \in \mathbb{Z}^d$ , so the conclusion follows.

**Remark.** Since the eigenfunction corresponding to the eigenvalue  $\exp 2\pi i \langle n, \alpha \rangle$  is the exponential  $\exp -2\pi i \langle n, x \rangle$ , the proof also shows that the transfer function g(x) (extended to  $\mathbb{R}^d$  as a periodic function) is equal, up to an additive constant, to the difference of an integer-valued function and the linear function  $x \mapsto \langle n, x \rangle$ .

We conclude this section with a simple, yet useful, relation between bounded remainder sets corresponding to different irrational vectors.

<span id="page-7-1"></span>**Proposition 2.5.** Let  $\beta \in \mathbb{Z}\alpha + \mathbb{Z}^d$ ,  $\beta \notin \mathbb{Z}^d$ . If  $S \subset \mathbb{R}^d$  is a BRS with respect to  $\beta$ , then it is also a BRS with respect to  $\alpha$ .

*Proof.* Let  $\beta = q\alpha + p$ , where  $0 \neq q \in \mathbb{Z}$  and  $p \in \mathbb{Z}^d$ . Suppose that q > 0 (the case q < 0 is similar). Since S is a BRS with respect to  $\beta$ , there is a bounded function q such that

$$\chi_S(x) - \text{mes } S = g(x) - g(x - \beta)$$
 a.e.  $x \in \mathbb{T}^d$ .

From the periodicity of g we have

$$g(x) - g(x - \beta) = g(x) - g(x - q\alpha) = g'(x) - g'(x - \alpha),$$

where  $g'(x) := \sum_{k=0}^{q-1} g(x - k\alpha)$ . Hence, we see that g' is a bounded transfer function with respect to  $\alpha$  for the set S, so S is a BRS with respect to  $\alpha$ .

2.3. Hecke-Ostrowski and Szüsz-Liardet constructions of BRS. Next we recall the constructions of bounded remainder sets due to Hecke [17], Ostrowski [24, 25], Szüsz [34] and Liardet [21]. Simple proofs, based on an explicit construction of the transfer function, are included. The proofs show that these results, initially formulated for simple sets, can be extended to sets in  $\mathbb{R}^d$  which are not necessarily simple.

The first result on bounded remainder sets is due to Hecke [17] and Ostrowski [24, 25], who identified the bounded remainder intervals in one dimension. The proof given below is well-known.

<span id="page-8-3"></span>**Theorem 2.6** (Hecke-Ostrowski). Any interval  $I \subset \mathbb{R}$  with length in  $\mathbb{Z}\alpha + \mathbb{Z}$  is a BRS.

Proof. As the bounded remainder property is independent of position, we may assume that  $I = [0, \beta)$ , where  $\beta \in \mathbb{Z}\alpha + \mathbb{Z}$ ,  $\beta \notin \mathbb{Z}$  (the case  $\beta \in \mathbb{Z}$  is trivial). By Proposition 2.5 it is sufficient to show that I is a BRS with respect to  $\beta$ . We will show that  $g(x) := -\{x\}$  is a transfer function for I, where  $\{x\}$  denotes the fractional part of a number x. Indeed, the function  $g(x) - g(x - \beta)$  has a jump discontinuity of magnitude +1 at x = 0 and of magnitude -1 at  $x = \beta$ , it is constant between these jumps, and has zero integral on  $\mathbb{T}$ . These properties determine it uniquely as  $\chi_I(x) - \text{mes } I$ , and so the claim is proved.  $\square$ 

Recall that by Kesten's theorem, for an interval to be a BRS it is not only sufficient, but also necessary, that its length belongs to  $\mathbb{Z}\alpha + \mathbb{Z}$  (Proposition 2.4).

In two dimensions the first non-trivial examples of bounded remainder sets were given by Szüsz [34], who constructed a family of bounded remainder parallelograms.

<span id="page-8-1"></span>**Theorem 2.7** (Szüsz). Let  $v = (v_1, v_2) \in \mathbb{Z}\alpha + \mathbb{Z}^2$ ,  $v \notin \mathbb{Z}^2$ , and let  $\sigma \in \mathbb{Z}v_1/v_2 + \mathbb{Z}$ . Then the parallelogram spanned by the vectors  $(v_1, v_2)$  and  $(\sigma, 0)$  is a BRS.

(to be more precise, in [34] this was proved in the special case when  $0 < v_1 < v_2 < 1$  and  $\sigma = v_1/v_2$ , but this case is not essentially different from the more general one above.)

This construction was extended to higher dimensions by Liardet [21, Theorem 4], who showed how one can obtain "cylindric" BRS in dimension d from BRS in dimension d-1. Let us denote a point in  $\mathbb{R}^d = \mathbb{R}^{d-1} \times \mathbb{R}$  as (x,y) where  $x \in \mathbb{R}^{d-1}$  and  $y \in \mathbb{R}$ .

<span id="page-8-0"></span>**Theorem 2.8** (Liardet). Let  $v = (v_1, \ldots, v_d) \in \mathbb{Z}\alpha + \mathbb{Z}^d$ ,  $v \notin \mathbb{Z}^d$ , and let  $\Sigma \subset \mathbb{R}^{d-1}$  be a BRS with respect to the vector  $(v_1/v_d, v_2/v_d, \ldots, v_{d-1}/v_d)$ . Then the set

<span id="page-8-2"></span>
$$S = S(\Sigma, v) = \{(x, 0) + tv : x \in \Sigma, 0 \leqslant t < 1\},$$
(2.10)

is a BRS (with respect to  $\alpha$ ).

Starting with a Hecke-Ostrowski type interval, and applying Theorem 2.8 iteratively, one can construct non-trivial bounded remainder sets in any dimension. In two dimensions this yields the bounded remainder parallelograms given by Theorem 2.7.

The proof below differs from those in [21, 34] in that we do not estimate the discrepancy of S directly, but rather explicitly construct the transfer function for S and use Fourier coefficients to verify that it satisfies the cohomological equation.

Proof of Theorem 2.8. We have  $S(\Sigma, v) = S(\Sigma, -v) + v$ , so we may restrict ourselves to the case when  $v_d$  (the last entry in the vector v) is positive. By Proposition 2.5 it will be enough to show that S is a BRS with respect to v.

Let  $v_0 = (v_1, v_2, \dots, v_{d-1})$  be the vector in  $\mathbb{R}^{d-1}$  consisting of the first d-1 entries of v. We wish to find a bounded function g on  $\mathbb{T}^d$  satisfying the cohomological equation

<span id="page-9-0"></span>
$$\chi_S(x,y) - \text{mes } S = g(x,y) - g(x - v_0, y - v_d) \quad \text{for a.e. } (x,y) \in \mathbb{T}^{d-1} \times \mathbb{T}.$$
 (2.11)

We use (2.4) to reformulate this equation in terms of the Fourier coefficients  $\widehat{g}(m,n)$  and  $\widehat{\chi}_S(m,n)$ , where  $(m,n) \in \mathbb{Z}^{d-1} \times \mathbb{Z}$ . The latter are easy to calculate using (2.3) and (2.10). This yields that the cohomological equation (2.11) is equivalent to the condition

<span id="page-9-1"></span>
$$\widehat{g}(m,n) = \frac{\widehat{\chi}_{\Sigma}(m)}{2\pi i \left(\langle m, v_0 \rangle / v_d + n\right)}, \quad (m,n) \neq (0,0). \tag{2.12}$$

We know that  $\Sigma$  is a BRS with respect to the vector  $v_0/v_d$ , so it admits a bounded transfer function  $h: \mathbb{T}^{d-1} \to \mathbb{R}$  satisfying

<span id="page-9-3"></span><span id="page-9-2"></span>
$$\widehat{h}(m) = \frac{\widehat{\chi}_{\Sigma}(m)}{1 - e^{-2\pi i \langle m, v_0 \rangle / v_d}}, \quad m \neq 0.$$
(2.13)

Combining (2.12) and (2.13) we thus get that equation (2.11) is equivalent to

$$\widehat{g}(m,n) = \widehat{h}(m) \cdot \frac{1 - e^{-2\pi i \langle m, v_0 \rangle / v_d}}{2\pi i \left( \langle m, v_0 \rangle / v_d + n \right)}, \qquad m \neq 0,$$
 (2.14)

$$\widehat{g}(m,n) = \frac{\text{mes }\Sigma}{2\pi i n}, \qquad n \neq 0, \ m = 0.$$
 (2.15)

Now consider the bounded function q defined by

<span id="page-9-4"></span>
$$g(x,y) = h\left(x - \frac{v_0}{v_d}\{y\}\right) - \operatorname{mes} \Sigma \cdot \{y\},\,$$

where  $\{y\}$  denotes the fractional part of y. Note that g is  $\mathbb{Z}^d$ -periodic, so it may be considered as a function on  $\mathbb{T}^d$ . It is straightforward to check that the Fourier coefficients of this function g satisfy (2.14) and (2.15). Hence g is a bounded transfer function for S, so the set S is a BRS with respect to v.

**Remark.** Actually, in [21] a more general version of Theorem 2.8 was formulated, where the cylindric set S does not necessarily have  $\Sigma \times \{0\}$  as its basis. Namely, under the conditions of Theorem 2.8, the set S of the form

$$S = \{(x,0) + tv : x \in \Sigma, \varphi(x) \le t < \varphi(x) + 1\}$$

is a BRS, where  $\varphi : \Sigma \to \mathbb{R}$  is any bounded, measurable function. This is deduced from the special case above by an argument similar to Proposition 4.1 in §4 (see [21, p. 277]).

#### 3. Parallelepipeds of bounded remainder

<span id="page-10-0"></span>This section is devoted mainly to the proof of Theorem 1, which states that any parallelepiped P spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a bounded remainder set. In the end of the section we also prove Corollaries 1 and 2 (see §1) on zonotopes of bounded remainder, and on parallelepipeds of bounded remainder with pre-given measure. We also formulate an extension of Theorem 1 which provides a more general construction of bounded remainder parallelepipeds.

The proof of Theorem 1 is based on the explicit construction of a bounded transfer function g satisfying the cohomological equation

<span id="page-10-1"></span>
$$\chi_P(x) - \operatorname{mes} P = g(x) - g(x - \alpha) \quad \text{a.e.}$$
(3.1)

Moreover, we show that g is Riemann integrable, a fact that will be needed later on for the proof of Theorem 6. We thus reformulate the result as follows.

<span id="page-10-5"></span>**Theorem 3.1.** Let P be a parallelepiped in  $\mathbb{R}^d$  spanned by vectors  $v_1, \ldots, v_d$  belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . Then P is a bounded remainder set, and moreover, P admits a Riemann integrable transfer function.

Below we will assume  $d \ge 2$ . The parallelepiped P is thus given by

$$P = P(v_1, \dots, v_d) = \left\{ \sum_{k=1}^d t_k v_k : 0 \le t_k < 1 \right\},$$

where  $v_1, \ldots, v_d$  are linearly independent vectors of the form

<span id="page-10-3"></span>
$$v_k = q_k \alpha + p_k, \quad q_k \in \mathbb{Z}, \ p_k \in \mathbb{Z}^d.$$
 (3.2)

3.1. Fourier series of the transfer function. Recall that by (2.4) the cohomological equation (3.1) is equivalent to the condition

$$\widehat{g}(\lambda) = \frac{\widehat{\chi}_P(\lambda)}{1 - e^{-2\pi i \langle \alpha, \lambda \rangle}}, \quad \lambda \in \mathbb{Z}^d \setminus \{0\}.$$

The Fourier coefficients  $\hat{\chi}_P(\lambda)$  are easy to calculate; using (2.3) we have

$$\widehat{\chi}_{P}(\lambda) = \int_{P} e^{-2\pi i \langle \lambda, x \rangle} dx = D \prod_{k=1}^{d} \widehat{\mathbb{1}}_{I} (\langle v_{k}, \lambda \rangle),$$

where  $D := |\det(v_1, \ldots, v_d)| = \operatorname{mes} P$ , and

$$\widehat{1}_I(\xi) = \frac{1 - e^{-2\pi i \xi}}{2\pi i \xi} \quad (\xi \in \mathbb{R})$$

is the Fourier transform of the indicator function of the interval I = [0, 1). Our goal is thus to show that there is a Riemann integrable (and, in particular, bounded) function g with Fourier series

<span id="page-10-2"></span>
$$\sum_{\lambda \in \mathbb{Z}^d} c(\lambda) e^{2\pi i \langle \lambda, x \rangle},\tag{3.3}$$

where the coefficients  $\{c(\lambda)\}\$  are given by

<span id="page-10-4"></span>
$$c(\lambda) = \frac{D}{1 - e^{-2\pi i \langle \alpha, \lambda \rangle}} \cdot \prod_{k=1}^{d} \widehat{\mathbb{1}}_{I} \left( \langle v_k, \lambda \rangle \right), \quad \lambda \in \mathbb{Z}^d \setminus \{0\},$$
 (3.4)

and where c(0) may be any real number.

3.2. **Directional derivatives.** For a vector  $h = (h_1, h_2, \dots, h_d) \in \mathbb{R}^d$ , we denote by  $\partial/\partial h$  the differentiation operation with respect to h. Thus

$$\frac{\partial}{\partial h} = h_1 \frac{\partial}{\partial x_1} + h_2 \frac{\partial}{\partial x_2} + \dots + h_d \frac{\partial}{\partial x_d}.$$

By applying this operation term-by-term to the formal Fourier series (3.3) we obtain another formal series

<span id="page-11-0"></span>
$$\sum_{\lambda \in \mathbb{Z}^d} 2\pi i \langle h, \lambda \rangle c(\lambda) e^{2\pi i \langle \lambda, x \rangle}.$$
 (3.5)

Let us identify the series (3.5) in the case when h is one of the vectors  $v_1, \ldots, v_d$  spanning the parallelepiped P. Recall that these vectors are of the form (3.2). Fix  $1 \leq r \leq d$ , and assume for the moment that  $q_r > 0$ . Since  $p_r \in \mathbb{Z}^d$ , we have

$$2\pi i \langle v_r, \lambda \rangle \widehat{\mathbb{1}}_I(\langle v_r, \lambda \rangle) = 1 - e^{-2\pi i \langle v_r, \lambda \rangle} = 1 - e^{-2\pi i q_r \langle \alpha, \lambda \rangle}$$
$$= (1 - e^{-2\pi i \langle \alpha, \lambda \rangle}) \sum_{j=0}^{q_r - 1} e^{-2\pi i j \langle \alpha, \lambda \rangle}.$$

Hence, it follows from (3.4) that for  $\lambda \in \mathbb{Z}^d \setminus \{0\}$  we have

<span id="page-11-1"></span>
$$2\pi i \langle v_r, \lambda \rangle c(\lambda) = D \cdot \prod_{k \neq r} \widehat{\mathbb{1}}_I(\langle v_k, \lambda \rangle) \cdot \sum_{j=0}^{q_r - 1} e^{-2\pi i j \langle \alpha, \lambda \rangle}.$$
 (3.6)

Let  $\theta_k$   $(1 \leq k \leq d)$  denote the image of the Lebesgue measure on the interval I = [0, 1) under the mapping  $t \mapsto tv_k$  into  $\mathbb{T}^d$ . It is easy to verify that

$$\widehat{\theta}_k(\lambda) = \widehat{\mathbb{1}}_I(\langle v_k, \lambda \rangle), \quad \lambda \in \mathbb{Z}^d.$$

It thus follows from (3.6) that if  $h = v_r$ , then (3.5) is the Fourier series of the measure

<span id="page-11-2"></span>
$$D \cdot \left(\prod_{k \neq r} \theta_k - dx\right) * \sum_{j=0}^{q_r - 1} \delta_{j\alpha}$$
(3.7)

where by  $\prod_{k\neq r} \theta_k$  we mean the convolution of the measures  $\theta_k$   $(k \neq r)$ , and dx is the Lebesgue measure on  $\mathbb{T}^d$  (the measure dx enters into the formula (3.7) due to the vanishing of the central Fourier coefficient in (3.5)).

To describe the measure (3.7) more explicitly, let  $\Pi_{rj}$  denote the (d-1)-dimensional parallelepiped spanned by the vectors  $\{v_k\}_{k\neq r}$  and based at the point  $j\alpha$  on  $\mathbb{T}^d$ , that is

<span id="page-11-3"></span>
$$\Pi_{rj} = \left\{ j\alpha + \sum_{k \neq r} t_k v_k : 0 \leqslant t_k < 1 \right\},\tag{3.8}$$

and let  $\sigma_{rj}$  denote the (d-1)-dimensional volume measure on  $\Pi_{rj}$ . Then the measure (3.7) is seen to be equal to

$$\frac{D}{D_r} \sum_{j=0}^{q_r-1} \sigma_{rj} - Dq_r \, dx,$$

where  $D_r$  denotes the common (d-1)-dimensional volume of the parallelepipeds  $\Pi_{rj}$  corresponding to a fixed r. Observe that the first term consists of the singular part of the measure, while the second term is the absolutely continuous part.

In a similar way, one can identify (3.5) with  $h = v_r$  as the Fourier series of a measure also in the cases when  $q_r < 0$  and  $q_r = 0$ . This yields the following

<span id="page-12-0"></span>**Lemma 3.2.** For each  $1 \le r \le d$ , the series

$$\sum_{\lambda \in \mathbb{Z}^d} 2\pi i \langle v_r, \lambda \rangle c(\lambda) e^{2\pi i \langle \lambda, x \rangle}$$

is the Fourier series of the measure

$$\frac{D}{D_r} \sum_{j=0}^{q_r - 1} \sigma_{rj} - Dq_r dx, \qquad q_r > 0,$$

$$-\frac{D}{D_r} \sum_{j=q_r}^{-1} \sigma_{rj} - Dq_r dx, \qquad q_r < 0,$$

$$0, \qquad q_r = 0.$$

on the torus  $\mathbb{T}^d$ .

3.3. Gradient of the transfer function. With the help of Lemma 3.2, we can also identify the vector-valued series

<span id="page-12-2"></span>
$$\sum_{\lambda \in \mathbb{Z}^d} 2\pi i \lambda c(\lambda) e^{2\pi i \langle \lambda, x \rangle}, \tag{3.9}$$

obtained by applying the gradient operator  $\left(\frac{\partial}{\partial x_1}, \frac{\partial}{\partial x_2}, \cdots, \frac{\partial}{\partial x_d}\right)$  term-by-term to the formal series (3.3). Observe that

<span id="page-12-1"></span>
$$\lambda = \sum_{r=1}^{d} \langle v_r, \lambda \rangle v_r^* \tag{3.10}$$

where  $v_1^*, \ldots, v_d^*$  is the system of vectors biorthogonal to  $v_1, \ldots, v_d$  satisfying

$$\langle v_k, v_r^* \rangle = \begin{cases} 1, & k = r \\ 0, & k \neq r. \end{cases}$$

Using (3.10) and Lemma 3.2 we get that (3.9) is the Fourier series of the vector-valued measure

<span id="page-12-3"></span>
$$\sum_{r=1}^{d} \left( \pm \frac{D}{D_r} v_r^* \sum_j \sigma_{rj} \right) - D \left( \sum_{r=1}^{d} q_r v_r^* \right) dx, \tag{3.11}$$

where the sign  $\pm$  is equal to the sign of  $q_r$ , and the summation with respect to j is taken for  $0 \le j < q_r$  if  $q_r > 0$ , for  $q_r \le j < 0$  if  $q_r < 0$ , and understood to be zero if  $q_r = 0$ .

A more convenient expression for this measure can be obtained if we define a measure

$$\sigma := \sum_{r=1}^{d} \sum_{j} \sigma_{rj},$$

where the summation with respect to j is understood as in (3.11), and let N(x) be the vector-valued function on the support of  $\sigma$  given by

$$N(x) := +\frac{v_r^*}{\|v_r^*\|}, \quad x \in \Pi_{rj}, \quad q_r > 0,$$

$$N(x) := -\frac{v_r^*}{\|v_r^*\|}, \quad x \in \Pi_{rj}, \quad q_r < 0.$$

Note that on each parallelepiped  $\Pi_{rj}$ , the vector N(x) is a unit normal vector to this parallelepiped. We also define the vector

$$\omega := D \sum_{r=1}^{d} q_r v_r^*. \tag{3.12}$$

Using the fact that  $||v_r^*|| = D_r/D$ , the measure in (3.11) thus may be written as

$$N(x) d\sigma(x) - \omega dx$$
.

This can be summarized by the following

<span id="page-13-0"></span>Lemma 3.3. The vector-valued series

<span id="page-13-3"></span>
$$\sum_{\lambda \in \mathbb{Z}^d} 2\pi i \lambda c(\lambda) e^{2\pi i \langle \lambda, x \rangle} \tag{3.13}$$

is the Fourier series of the vector-valued measure

<span id="page-13-1"></span>
$$(\mu_1, \dots, \mu_d) = N(x) \, d\sigma(x) - \omega \, dx \tag{3.14}$$

on the torus  $\mathbb{T}^d$ .

It follows from Lemma 3.3 that the measures  $\mu_1, \ldots, \mu_d$  in (3.14) satisfy the conditions

<span id="page-13-4"></span>
$$\int_{\mathbb{T}^d} d\mu_k = 0 \qquad (1 \leqslant k \leqslant d) \tag{3.15}$$

and

<span id="page-13-2"></span>
$$\frac{\partial \mu_k}{\partial x_r} = \frac{\partial \mu_r}{\partial x_k} \qquad (k \neq r), \tag{3.16}$$

where (3.16) is understood in the sense of distributions. This is immediate from the fact that the Fourier series of  $(\mu_1, \ldots, \mu_d)$  is of the form (3.13), that is,  $\mu_1, \ldots, \mu_d$  are formally the partial derivatives of the series (3.3).

We remark that the converse is also true: if  $\mu_1, \ldots, \mu_d$  are measures (or distributions) on  $\mathbb{T}^d$  satisfying (3.15) and (3.16), then  $\mu_1, \ldots, \mu_d$  are the partial derivatives of some formal Fourier series (which can be shown to represent a distribution on  $\mathbb{T}^d$ ).

With Lemma 3.3 established, we shall no longer need to refer to the specific form of the parallelepiped P and the parallelepipeds  $\Pi_{rj}$  associated to it. The rest of the argument essentially relies on (3.15) and (3.16) only.

3.4. Hypersurface of singularity. We shall denote by  $\Pi$  the collection of parallelepipeds  $\{\Pi_{rj}\}$  (where  $1 \leq r \leq d$  and, as before,  $0 \leq j < q_r$  if  $q_r > 0$ , and  $q_r \leq j < 0$  if  $q_r < 0$ ) equipped with the orientation determined by the unit normal vector N(x). We think of  $\Pi$  as a piecewise-linear, oriented hypersurface on  $\mathbb{T}^d$ . This hypersurface may be self-intersecting, and overlapping parts of the  $\Pi_{rj}$  are counted with the corresponding multiplicity. Such an object is standard in homology theory, and is called a "(d-1)-chain". Thus the measure  $\sigma$  is the (d-1)-dimensional volume measure on  $\Pi$ .

<span id="page-13-5"></span>**Lemma 3.4.** The oriented hypersurface  $\Pi$  has no boundary, that is,  $\Pi$  is a closed hypersurface.

This means that the oriented boundaries of the parallelepipeds {Πrj} fit together in such a way that the resulting hypersurface Π has no boundary. In the language of homology theory this means that Π is a "cycle". Lemma [3.4](#page-13-5) may be verified directly, using the explicit definition [\(3.8\)](#page-11-3) of the parallelepipeds {Πrj} constituting Π. However, the proof below shows that this is a more general fact which follows from [\(3.16\)](#page-13-2).

Proof of Lemma [3.4.](#page-13-5) We will prove the assertion by showing that

$$\int_{\partial\Pi}\eta=0$$

for every smooth differential (d − 2)-form η on T d .

Observe first that if φ is a smooth (d − 1)-form given by

$$\phi = \varphi(x)dx_1 \wedge \cdots d\hat{x}_m \cdots \wedge dx_d,$$

where dxˆ<sup>m</sup> means that the term dx<sup>m</sup> is omitted, then

<span id="page-14-2"></span>
$$\int_{\Pi} \phi = (-1)^{m-1} \int_{\mathbb{T}^d} \varphi(x) N_m(x) d\sigma(x), \tag{3.17}$$

where Nm(x) is the m'th coordinate of the vector N(x).

Now suppose that η is a smooth (d − 2)-form. By Stokes' theorem

<span id="page-14-0"></span>
$$\int_{\partial\Pi} \eta = \int_{\Pi} d\eta, \tag{3.18}$$

so it will be enough to prove that the right-hand side of [\(3.18\)](#page-14-0) vanishes. It is enough to consider the case when

<span id="page-14-1"></span>
$$\eta = \varphi(x)dx_1 \wedge \cdots d\hat{x}_k \cdots d\hat{x}_m \cdots \wedge dx_d \tag{3.19}$$

where 1 6 k < m 6 d, since any (d − 2)-form may be expressed as the sum of basic (d − 2)-forms as in [\(3.19\)](#page-14-1). In this case, we have

$$d\eta = (-1)^m \frac{\partial \varphi}{\partial x_m} dx_1 \wedge \cdots d\hat{x}_k \cdots \wedge dx_d - (-1)^k \frac{\partial \varphi}{\partial x_k} dx_1 \wedge \cdots d\hat{x}_m \cdots \wedge dx_d,$$

and hence by [\(3.17\)](#page-14-2) we get

$$\int_{\Pi} d\eta = (-1)^{k+m} \left\{ \int_{\mathbb{T}^d} \frac{\partial \varphi}{\partial x_k} N_m \, d\sigma - \int_{\mathbb{T}^d} \frac{\partial \varphi}{\partial x_m} N_k \, d\sigma \right\}.$$

By [\(3.14\)](#page-13-1) and since the partial derivatives of ϕ have zero integral on T d , this implies

$$\int_{\Pi} d\eta = (-1)^{k+m} \left\{ \int_{\mathbb{T}^d} \frac{\partial \varphi}{\partial x_k} d\mu_m - \int_{\mathbb{T}^d} \frac{\partial \varphi}{\partial x_m} d\mu_k \right\} = (-1)^{k+m} \left\langle \frac{\partial \mu_k}{\partial x_m} - \frac{\partial \mu_m}{\partial x_k}, \varphi \right\rangle$$

which vanishes according to [\(3.16\)](#page-13-2) and so yields the desired conclusion.

Let γ be a smooth oriented curve in T d , connecting two points a and b lying outside of the hypersurface Π. We assume that γ is in "general position" in the sense that it intersects Π only at interior points of the parallelepipeds {Πrj}, and that at each intersection point the curve γ is transversal to Π. To each point x in Π∩γ one can then associate a sign +1 if γ crosses Π in the direction of the normal vector N(x), or −1 if γ crosses Π in the opposite direction. The sum of all these signs is called the intersection number of Π and γ and will be denoted by #(Π · γ).

<span id="page-15-1"></span>**Lemma 3.5.** If  $\gamma$  is a closed, oriented curve in  $\mathbb{T}^d$  (in general position) then

<span id="page-15-0"></span>
$$\#(\Pi \cdot \gamma) = \int_{\gamma} \omega_1 dx_1 + \dots + \omega_d x_d \tag{3.20}$$

where  $\omega = (\omega_1, \dots, \omega_d)$  is the vector from (3.14).

*Proof.* Suppose that the lifting to  $\mathbb{R}^d$  of the curve  $\gamma$  is connecting the point a to the point b, which (since  $\gamma$  is closed) necessarily satisfy  $b-a \in \mathbb{Z}^d$ . Since the hypersurface  $\Pi$  is closed, the number  $\#(\Pi \cdot \gamma)$  depends on the difference b-a only (this is a well-known fact in homology theory, that the intersection number depends only on the homology classes of  $\Pi$  and  $\gamma$ , see e.g. [9, Section 0.4]). The same is true for the right-hand side of (3.20), which is equal to  $\langle b-a,\omega \rangle$ .

Since both sides of (3.20) are additive with respect to concatenation of curves, it will be enough to prove (3.20) in the case when  $\gamma$  is one of the "basic cycles"

$$\tau_k: t \mapsto te_k, \quad 0 \leqslant t \leqslant 1,$$

where  $e_1, \ldots, e_d$  denote the standard basis vectors in  $\mathbb{R}^d$ . Let  $x + \tau_k$  denote the curve

$$t \mapsto x + te_k, \qquad 0 \leqslant t \leqslant 1,$$

obtained by translating  $\tau_k$  along x. We then have

$$\#(\Pi \cdot (x + \tau_k)) = \#(\Pi \cdot \tau_k), \quad x \in \mathbb{T}^d,$$

and hence

$$\#(\Pi \cdot \tau_k) = \int_{\mathbb{T}^d} \#(\Pi \cdot (x + \tau_k)) dx = \int_{\mathbb{T}^d} N_k(x) \, d\sigma(x),$$

where  $N_k(x)$  is the k'th coordinate of the vector N(x). By (3.14) and (3.15), we have

$$\int_{\mathbb{T}^d} N_k(x) \, d\sigma(x) = \int_{\mathbb{T}^d} \omega_k \, dx = \omega_k = \int_{\mathcal{T}_k} \omega_1 dx_1 + \dots + \omega_d dx_d.$$

This establishes (3.20) for  $\gamma = \tau_k$  ( $1 \le k \le d$ ) and thus proves the lemma.

**Remark.** As the proof shows, we have  $\omega_k = \#(\Pi \cdot \tau_k)$ , and hence  $\omega$  is a vector in  $\mathbb{Z}^d$  representing the hypersurface  $\Pi$  in the (d-1)'th homology group of  $\mathbb{T}^d$ .

3.5. Construction of the transfer function. Consider a function g(x) defined on  $\mathbb{T}^d \setminus \Pi$  by

<span id="page-15-2"></span>
$$g(x) = \#(\Pi \cdot \gamma(x)) - \int_{\gamma(x)} \omega_1 dx_1 + \dots + \omega_d dx_d, \tag{3.21}$$

where  $\gamma(x)$  is any curve (in general position) connecting some fixed point  $x_0$  to the point x. It follows from Lemma 3.5 that the right-hand side of (3.21) does not depend on the particular choice of the curve  $\gamma(x)$ . The function g(x) is linear on each connected component of  $\mathbb{T}^d \setminus \Pi$  (and in particular is continuous there), and presents a jump discontinuity on  $\Pi$ .

Lemma 3.6. We have

$$\frac{\partial g}{\partial x_k} = \mu_k \quad (1 \leqslant k \leqslant d)$$

in the sense of distributions.

*Proof.* It is enough to prove that given any point  $a \in \mathbb{T}^d$ , there is an open neighborhood U of a such that

<span id="page-16-3"></span>
$$\frac{\partial g}{\partial x_k} = \mu_k \quad \text{in } U. \tag{3.22}$$

If we choose U to be a sufficiently small ball around the point a, then the (possibly self-intersecting) hypersurface  $\Pi$  can be represented in U as a finite union of non self-intersecting hypersurfaces  $\Pi^{(i)}$ , such that each one of the  $\Pi^{(i)}$  divides U into two connected components. We denote by  $U_+^{(i)}$  the connected component of  $U \setminus \Pi^{(i)}$  for which the normal vector N(x) on  $\Pi^{(i)}$  is inward-pointing, and by  $U_-^{(i)}$  the other component, having N(x) outward-pointing. Thus, we have

$$g(x) = \sum_{i} \mathbb{1}_{U_{+}^{(i)}}(x) - \langle x, \omega \rangle + c, \quad x \in U$$

for an appropriate constant c.

Now let  $\varphi$  be a smooth function with compact support contained in U. Then

<span id="page-16-0"></span>
$$\left\langle \frac{\partial g}{\partial x_k}, \varphi \right\rangle = -\int_{\mathbb{T}^d} \frac{\partial \varphi}{\partial x_k}(x) g(x) dx = -\sum_i \int_{U_{\perp}^{(i)}} \frac{\partial \varphi}{\partial x_k}(x) dx + \int_U \frac{\partial \varphi}{\partial x_k}(x) \langle x, \omega \rangle dx \quad (3.23)$$

(the constant term c does not appear since the integral of  $\partial \varphi / \partial x_k$  over U vanishes). The part common to the support of  $\varphi$  and to the boundary of  $U_+^{(i)}$  lies in  $\Pi^{(i)}$ , and N(x) is the inward-pointing normal to  $U_+^{(i)}$  on this part. Hence, by the divergence theorem,

<span id="page-16-1"></span>
$$-\int_{U_{\perp}^{(i)}} \frac{\partial \varphi}{\partial x_k}(x) \, dx = \int_{\Pi^{(i)}} \varphi(x) N_k(x) \, d\sigma(x), \tag{3.24}$$

where  $N_k(x)$  is the k'th coordinate of the vector N(x). Also, integration by parts yields

<span id="page-16-2"></span>
$$\int_{U} \frac{\partial \varphi}{\partial x_{k}}(x) \langle x, \omega \rangle dx = -\omega_{k} \int_{\mathbb{T}^{d}} \varphi(x) \, dx, \tag{3.25}$$

again since  $\varphi$  is supported in U. Combining (3.23), (3.24) and (3.25), we get

$$\left\langle \frac{\partial g}{\partial x_k}, \varphi \right\rangle = \int \varphi(x) d\mu_k(x).$$
 (3.26)

As this holds for any smooth function  $\varphi$  with compact support contained in U, this proves (3.22).

3.6. Conclusion of the proof of Theorem 3.1. We have thus constructed a Riemann integrable (and, in particular, bounded) function g(x) satisfying

<span id="page-16-4"></span>
$$\left(\frac{\partial g}{\partial x_1}, \dots, \frac{\partial g}{\partial x_d}\right) = (\mu_1, \dots, \mu_d) \tag{3.27}$$

in the sense of distributions. Hence both sides of (3.27) have the same Fourier series. But the Fourier series of the left-hand side of (3.27) is

$$\sum_{\lambda \in \mathbb{Z}^d} 2\pi i \lambda \widehat{g}(\lambda) e^{2\pi i \langle \lambda, x \rangle},$$

while the Fourier series of the right-hand side is the series (3.13). This shows that we must have

$$\widehat{g}(\lambda) = c(\lambda), \qquad \lambda \in \mathbb{Z}^d \setminus \{0\},$$

and this completes the proof of Theorem 3.1.

3.7. **Zonotopes of bounded remainder.** With Theorem 3.1 established, we can now deduce Corollary 1, which says that any zonotope in  $\mathbb{R}^d$  with vertices in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  is a bounded remainder set. Recall again that a zonotope is a convex polytope which can be represented as the Minkowski sum of several line segments. Equivalently, a zonotope is a convex, centrally symmetric polytope with centrally symmetric k-dimensional faces for  $2 \leq k \leq d-1$  (see e.g. [37, Section 7.3]). Thus in  $\mathbb{R}^2$  the zonotopes are the convex, centrally symmetric polygons.

Proof of Corollary 1. It is known that any zonotope S can be tiled by a finite number of parallelepipeds, and one can see from the proof that if the vertices of S lie in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , then all the parallelepipeds in this tiling are spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  ([31], see also [4, Theorem 2.48, p. 50]). Thus by Theorem 1, each of these parallelepipeds is a BRS. Since the union of finitely many disjoint (up to measure zero) bounded remainder sets is also a BRS, Corollary 1 follows.

3.8. Parallelepipeds of bounded remainder with pre-given measure. Recall (Proposition 2.4) that the measure  $\gamma$  of any BRS must be of the form

<span id="page-17-0"></span>
$$\gamma = n_0 + n_1 \alpha_1 + \dots + n_d \alpha_d \quad (n_j \in \mathbb{Z}). \tag{3.28}$$

Here we prove Corollary 2, which states that conversely, for any positive number  $\gamma$  of the form (3.28) there exists a parallelepiped P of bounded remainder, spanned by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , with mes  $P = \gamma$ . Moreover, we show that if  $\gamma \leq 1$  then P can be chosen to be a simple set.

As Theorem 1 is already proved, it remains only to show

**Proposition 3.7.** For any positive number  $\gamma$  of the form (3.28) there is a parallelepiped P in  $\mathbb{R}^d$ , spanned by vectors  $v_1, \ldots, v_d$  belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , such that  $\text{mes } P = \gamma$ . If  $\gamma \leq 1$ , then P may be chosen to be a simple set.

Proof. We assume  $d \geq 2$  (the one-dimensional case is trivial). Write  $\gamma = q\langle \alpha, m \rangle + r$ , where  $q, r \in \mathbb{Z}$  and  $m \in \mathbb{Z}^d$  is a nonzero vector such that the gcd of its nonzero entries is 1. Then one can choose vectors  $m_1, \ldots, m_d \in \mathbb{Z}^d$  satisfying  $\det(m_1, \ldots, m_d) = 1$  and such that  $m_d = m$  (see e.g. [3, Corollary 4, p. 14]). Let  $p_1, \ldots, p_d$  be the biorthogonal system satisfying  $\langle m_i, p_j \rangle = \delta_{ij}$ . Then we have  $p_1, \ldots, p_d \in \mathbb{Z}^d$  and  $\det(p_1, \ldots, p_d) = 1$ . Let P be the parallelepiped spanned by the vectors  $p_1, \ldots, p_{d-1}$  and  $q\alpha + rp_d$ . Since  $\alpha = \sum_{j=1}^d \langle \alpha, m_j \rangle p_j$  it follows that  $\det(p_1, \ldots, p_{d-1}, \alpha) = \langle \alpha, m \rangle$ , and hence

$$\operatorname{mes} P = \det(p_1, \dots, p_{d-1}, q\alpha + rp_d) = q\langle \alpha, m \rangle + r = \gamma.$$

Now suppose that  $\gamma \leq 1$ . Observe that a set S is simple if and only if  $(S-S) \cap \mathbb{Z}^d = \{0\}$ . A point  $z \in P - P$  is of the form

$$z = \sum_{j=1}^{d-1} t_j p_j + t_d (q\alpha + rp_d), \quad -1 < t_j < 1.$$

If, in addition,  $z \in \mathbb{Z}^d$ , then

$$\mathbb{Z} \ni \langle z, m_d \rangle = t_d \langle q\alpha + rp_d, m \rangle = t_d \gamma,$$

and since  $0 < \gamma \le 1$ , it follows that  $t_d = 0$ . Similarly, for each  $j = 1, \ldots, d-1$  we have  $t_j = \langle z, m_j \rangle \in \mathbb{Z}$ , and thus  $t_j = 0$ . We conclude that z = 0. Hence, P is simple.

3.9. Generalization of Theorem 1. Actually we can give a somewhat more general construction of bounded remainder parallelepipeds, that can be formulated as follows.

<span id="page-18-0"></span>**Theorem 3.8.** Let  $v_1, \ldots, v_d \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , and let P be a parallelepiped spanned by vectors  $w_1, \ldots, w_d$  satisfying

$$w_1 = v_1, \quad w_k \in v_k + \text{span}\{v_1, v_2, \dots, v_{k-1}\} \quad (2 \le k \le d).$$

Then P is a BRS.

For example, this includes Szüsz' construction of bounded remainder parallelograms in two dimensions (Theorem 2.7). It can be obtained by choosing two vectors  $v_1 \in \mathbb{Z}\alpha + \mathbb{Z}^2$  and  $v_2 \in \mathbb{Z}^2$ , and taking P to be the parallelogram spanned by the vectors  $w_1 = v_1$  and  $w_2 = v_2 + tv_1$ , where  $t \in \mathbb{R}$  is chosen such that the vector  $w_2$  lies on the x-axis.

<span id="page-18-2"></span>Since we derive Theorem 3.8 from Theorem 1 using the notion of equidecomposability, we postpone its proof to the next §4.

## 4. Equidecomposability of bounded remainder sets

4.1. The main goal of this section is to obtain a characterization of the Riemann measurable bounded remainder sets in terms of equidecomposability. Recall that if G is a group of motions of the space  $\mathbb{R}^d$ , then two measurable sets S and S' are said to be G-equidecomposable if the set S can be partitioned into finitely many measurable subsets that can be reassembled by motions of the group G to form, up to measure zero, a partition of S'. If S and S' belong to a restricted class of sets, e.g. they are Riemann measurable sets, or they are polytopes, then we require the pieces of the partition to belong to the same class.

We first show that if two sets S and S' are equidecomposable with respect to the group of translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , and if S is a bounded remainder set, then so is S'. This is basically known, see e.g. [21, p. 277].

Then we prove the main result of this section, Theorem 2, which states that any two Riemann measurable bounded remainder sets of the same measure are equidecomposable (by Riemann measurable pieces) using translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  only. The equidecomposition is constructed by an explicit iterative procedure. In the case when the given sets are polytopes, this procedure yields an equidecomposition using pieces which are polytopes as well.

Combining this with Theorem 1 and Corollary 2 thus yields a characterization of the Riemann measurable bounded remainder sets, in terms of equidecomposability to a parallelepiped spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  (Corollary 3).

Finally, we show that every Riemann measurable BRS admits a Riemann integrable transfer function (Theorem 6), and also give the proof of Theorem 3.8 stated above.

## 4.2. We turn to the details, starting with the following

<span id="page-18-1"></span>**Proposition 4.1.** Let S and S' be two bounded, measurable sets in  $\mathbb{R}^d$ . Suppose that S and S' are equidecomposable using only translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . If S is a bounded remainder set, then so is S'.

*Proof.* We assume that S may be partitioned into a finite number of measurable subsets  $S_i$ , and that each  $S_i$  may be translated by a vector  $\gamma_i \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , such that the translated

sets  $S'_j := S_j + \gamma_j$  form, up to measure zero, a partition of S'. We also assume that S is a BRS, so there is a function  $g \in L^{\infty}(\mathbb{T}^d)$  such that

$$\chi_S(x) - \text{mes } S = g(x) - g(x - \alpha)$$
 a.e.

Write  $\gamma_j = n_j \alpha + m_j$  where  $n_j \in \mathbb{Z}$  and  $m_j \in \mathbb{Z}^d$ . If  $n_j > 0$ , observe that the function

$$g_j(x) := \sum_{k=0}^{n_j-1} \chi_{S_j}(x - k\alpha)$$

satisfies

<span id="page-19-0"></span>
$$\chi_{S_j}(x) - \chi_{S_j'}(x) = g_j(x) - g_j(x - \alpha). \tag{4.1}$$

If  $n_j < 0$  one can define a function  $g_j$  satisfying (4.1) similarly, while in the case  $n_j = 0$  we just take  $g_j = 0$ . Since S and S' have the same measure, it follows that the function  $g'(x) := g(x) - \sum g_j(x)$  satisfies

$$\chi_{S'}(x) - \text{mes } S' = g'(x) - g'(x - \alpha)$$
 a.e., (4.2)

that is, q' is a bounded transfer function for S'. Hence, S' is a BRS.

4.3. Auxiliary lemmas. The next two lemmas will be needed since we are working with sets in  $\mathbb{R}^d$  which are not necessarily simple sets.

<span id="page-19-3"></span>**Lemma 4.2.** Let  $A \subset \mathbb{R}^d$  be a bounded, Riemann measurable set, and suppose that  $\varphi : \mathbb{T}^d \to \mathbb{Z}$  is a Riemann integrable function satisfying

<span id="page-19-1"></span>
$$0 \leqslant \varphi(x) \leqslant \chi_A(x), \quad a.e. \ x \in \mathbb{T}^d.$$
 (4.3)

Then there exists a Riemann measurable subset  $A' \subset A$  for which  $\chi_{A'} = \varphi$  a.e.

*Proof.* Consider  $Q = [0,1)^d$  as a representative for  $\mathbb{T}^d$ . Since A is bounded, there exist distinct vectors  $m_1, \ldots, m_M \in \mathbb{Z}^d$  such that  $A = \bigcup (A_i + m_i)$ , where

$$A_i := (A - m_i) \cap Q, \quad 1 \leqslant i \leqslant M.$$

Restrict the function  $\varphi$  to Q, and define sets  $S_1, \ldots, S_M \subset Q$  by their indicator functions

$$\mathbb{1}_{S_1} := \min\{\varphi, \mathbb{1}_{A_1}\},\$$

and by induction

$$\mathbb{1}_{S_i} := \min\{\varphi - \mathbb{1}_{S_1} - \ldots - \mathbb{1}_{S_{i-1}}, \mathbb{1}_{A_i}\}, \quad i = 2, 3, \ldots, M.$$

It is easy to check, using (4.3), that

<span id="page-19-2"></span>
$$\sum_{i=1}^{M} \mathbb{1}_{S_i}(x) = \varphi(x) \quad \text{a.e. } x \in Q.$$

$$(4.4)$$

Hence  $A' := \bigcup_{i=1}^{M} (S_i + m_i)$  is the union of disjoint sets contained in A, and it follows from (4.4) that we have  $\chi_{A'}(x) = \varphi(x)$  a.e., as required.

<span id="page-19-5"></span>**Lemma 4.3.** Let A and B be two bounded, Riemann measurable sets in  $\mathbb{R}^d$  such that

<span id="page-19-4"></span>
$$\chi_A(x) = \chi_B(x), \quad a.e. \ x \in \mathbb{T}^d.$$
(4.5)

Then A, B are equidecomposable (by Riemann measurable pieces) using only translations by vectors in  $\mathbb{Z}^d$ .

*Proof.* Since A and B are bounded, there exist distinct vectors  $m_1, \ldots, m_M \in \mathbb{Z}^d$  such that  $A, B \subset \bigcup (Q + m_i)$ , where  $Q = [0, 1)^d$ . Define  $A^1 := A \cap (Q + m_1)$ . We have that

$$\chi_{A^1} \leqslant \chi_A = \chi_B$$
 a.e.,

so by Lemma 4.2 there is a subset  $B^1 \subset B$  for which  $\chi_{A^1} = \chi_{B^1}$  a.e. Subtract  $\chi_{A^1} = \chi_{B^1}$  from both sides in (4.5) to obtain

$$\chi_{A \setminus A^1}(x) = \chi_{B \setminus B^1}(x)$$
, a.e.  $x \in \mathbb{T}^d$ ,

and repeat this procedure for  $A^i := A \cap (Q + m_i)$  with i = 2, ..., M. With each iteration we find a subset  $B^i \subset B$  for which  $\chi_{B^i} = \chi_{A^i}$  a.e. At the M'th step both A and B are exhausted, and we obtain two partitions  $A = \bigcup_1^M A_i$  and  $B = \bigcup_1^M B_i$  up to measure zero. Finally we split each  $A^i$  further by letting

$$A_i^i = A^i \cap (B^i + m_i - m_j), \quad 1 \leqslant j \leqslant M.$$

Then (since  $\chi_{A^i} = \chi_{B^i}$  a.e.) we obtain

$$A = \bigcup_{i,j=1}^{M} A_j^i$$
 and  $B = \bigcup_{i,j=1}^{M} \left( A_j^i + k_j^i \right)$ 

up to measure zero, where  $k_i^i := m_j - m_i \in \mathbb{Z}^d$ .

4.4. **Main lemma.** The next lemma is the key step in the proof of Theorem 2.

**Lemma 4.4.** Let A and B be bounded, Riemann measurable sets in  $\mathbb{R}^d$  such that

<span id="page-20-0"></span>
$$\chi_A(x) - \chi_B(x) = g(x) - g(x - \alpha) \quad a.e. \ x \in \mathbb{T}^d, \tag{4.6}$$

where g is a measurable, non-negative function on  $\mathbb{T}^d$ . Assume that

<span id="page-20-3"></span>
$$\chi_A(x) \cdot \chi_B(x + k\alpha) = 0 \quad a.e. \text{ for } 0 \leqslant k \leqslant n - 1, \tag{4.7}$$

and let  $A' \subset A$  be a Riemann measurable set such that

<span id="page-20-1"></span>
$$\chi_{A'}(x) = \min\left\{\chi_A(x), \chi_B(x + n\alpha)\right\} \quad a.e. \tag{4.8}$$

We then have

<span id="page-20-2"></span>
$$g'(x) := \sum_{k=0}^{n-1} \chi_{A'}(x - k\alpha) \leqslant g(x) \quad a.e.$$
 (4.9)

**Remark.** Observe that condition (4.6) implies (by integration) that A and B have the same measure. Furthermore, Lemma 4.2 ensures that a set  $A' \subset A$  satisfying (4.8) indeed exists. It also ensures the existence of a set  $B' \subset B$  for which  $\chi_{A'}(x) = \chi_{B'}(x + n\alpha)$  a.e. Notice that the function g' defined in (4.9) is then a transfer function for the difference  $\chi_{A'} - \chi_{B'}$ , that is,

$$\chi_{A'}(x) - \chi_{B'}(x) = g'(x) - g'(x - \alpha)$$
 a.e.  $x \in \mathbb{T}^d$ .

The lemma then says that under the above conditions, this new transfer function is dominated by the given transfer function g. This fact will not enter in the proof of Lemma 4.4, but it will be used later on, in the proof of Theorem 2.

Proof of Lemma 4.4. Let S denote the image of A' under the canonical projection  $\mathbb{R}^d \to \mathbb{T}^d$ . Then  $\chi_{A'}$  is supported by S. Since  $g \geqslant 0$  it is clear from the definition (4.9) of g' that it suffices to show

<span id="page-21-3"></span>
$$g'(x+m\alpha) \leqslant g(x+m\alpha)$$
, a.e. on  $S$ ,  $0 \leqslant m \leqslant n-1$ . (4.10)

Fix the integer m. First we claim that

<span id="page-21-0"></span>
$$q'(x + m\alpha) = \chi_{A'}(x) \quad \text{a.e. on } S. \tag{4.11}$$

This follows from the fact that the functions  $\chi_{A'}(x-k\alpha)$ ,  $k=0,1,\ldots,n-1$ , have a.e. disjoint supports. Indeed, by (4.7) and (4.8), we have

$$\chi_{A'}(x-k\alpha)\cdot\chi_{A'}(x-j\alpha)\leqslant\chi_A(x-k\alpha)\cdot\chi_B(x+(n-j)\alpha)=0$$
 a.e.,

when  $0 \le k < j \le n-1$ . Using the definition of g' this implies (4.11).

Secondly, we argue that

<span id="page-21-1"></span>
$$g(x + m\alpha) = g(x)$$
 a.e. on  $S$ . (4.12)

This is because both terms on the left hand side in (4.6) are zero a.e. on  $S + k\alpha$  for  $k = 1, \ldots, n-1$ . Indeed  $\chi_B(x + k\alpha) = 0$  a.e. on S, as

$$\chi_B(x+k\alpha)\cdot\chi_{A'}(x)\leqslant\chi_B(x+k\alpha)\cdot\chi_A(x)=0$$
 a.e.

We also have that  $\chi_A(x + k\alpha) = 0$  a.e. on S, since

$$\chi_A(x+k\alpha)\cdot\chi_{A'}(x)\leqslant\chi_A(x+k\alpha)\cdot\chi_B(x+n\alpha)=0$$
 a.e.

From (4.6) it then follows that

$$g(x+m\alpha)=g(x+(m-1)\alpha)=\cdots=g(x+\alpha)=g(x)$$
 a.e. on S.

Lastly, observe that

<span id="page-21-2"></span>
$$\chi_{A'}(x) \leqslant \chi_A(x) + q(x - \alpha) = q(x) \quad \text{a.e. on } S,$$
(4.13)

where the inequality is true since  $g \ge 0$ , while the equality follows from the cohomological equation (4.6). Combining (4.11), (4.12) and (4.13) we obtain (4.10).

4.5. **Proof of Theorem 2.** Let A and B be two Riemann measurable bounded remainder sets of the same measure. Then there exists a bounded, measurable function g on  $\mathbb{T}^d$  such that

<span id="page-21-4"></span>
$$\chi_A(x) - \chi_B(x) = g(x) - g(x - \alpha) \quad \text{a.e. } x \in \mathbb{T}^d.$$
(4.14)

Indeed, g is the difference of the transfer functions for A and B. By adding an appropriate constant to g, we may assume that g is non-negative.

We partition A and B simultaneously in the following inductive manner. First let  $A^0 \subset A$  be a set with

$$\chi_{A^0}(x) = \min\{\chi_A(x), \chi_B(x)\}$$
 a.e.

Lemma 4.2 ensures the existence of such a set, and also guarantees that there is a subset  $B^0 \subset B$  with  $\chi_{B^0}(x) = \chi_{A^0}(x)$  a.e. We observe that the difference  $\chi_{A \setminus A^0}(x) - \chi_{B \setminus B^0}(x)$  satisfies the cohomological equation (4.14) with the same function g(x).

We proceed (again by Lemma 4.2) by finding a set  $A^1 \subset A \setminus A^0$  such that

$$\chi_{A^1}(x) = \min\{\chi_{A \setminus A^0}(x), \chi_{B \setminus B^0}(x+\alpha)\}$$
 a.e.

Since the sets  $A \setminus A^0$  and  $B \setminus B^0$  satisfy (4.7) for n = 1, we conclude from Lemma 4.4 that

$$g_1(x) := \chi_{A^1}(x) \leqslant g(x)$$
 a.e.

We also find a set  $B^1 \subset B \setminus B^0$  for which  $\chi_{B^1}(x + \alpha) = \chi_{A^1}(x)$  a.e., and observe that  $g - g_1$  is a non-negative transfer function for the difference  $\chi_{A \setminus (A^0 \cup A^1)} - \chi_{B \setminus (B^0 \cup B^1)}$ .

We then continue in the same way. At the n'th step in the iteration we have two sets,  $A' = A \setminus \bigcup_{i=0}^{n-1} A^i$  and  $B' = B \setminus \bigcup_{i=0}^{n-1} B^i$ , which satisfy the cohomological equation with non-negative transfer function  $g - \sum_{i=1}^{n-1} g_i$ . We find a subset  $A^n \subset A'$  such that

$$\chi_{A^n}(x) = \min\{\chi_{A'}(x), \chi_{B'}(x + n\alpha)\}$$
 a.e.

Since the sets A' and B' satisfy (4.7), we can apply Lemma 4.4 and conclude that

<span id="page-22-0"></span>
$$g_n(x) := \sum_{j=0}^{n-1} \chi_{A^n}(x - j\alpha)$$
 (4.15)

satisfies  $g_n(x) \leq g(x) - \sum_{i=1}^{n-1} g_i(x)$  a.e. We also find a subset  $B^n \subset B'$  such that

<span id="page-22-1"></span>
$$\chi_{A^n}(x) = \chi_{B^n}(x + n\alpha) \quad \text{a.e.}$$
 (4.16)

This process yields an infinite sequence of disjoint subsets  $A^n$  of A (respectively  $B^n$  of B). We claim that in fact, the sets  $A^n$  (respectively  $B^n$ ) exhaust all of A (respectively of B) up to measure zero. Indeed, since mes  $A^n = \text{mes } B^n$ , the sets  $U = A \setminus \bigcup_{n=0}^{\infty} A^n$  and  $V = B \setminus \bigcup_{n=0}^{\infty} B^n$  have the same measure and satisfy

$$\chi_U(x) \cdot \chi_V(x + k\alpha) = 0$$
 a.e.  $k = 1, 2, 3, ...$ 

Since the points  $\{k\alpha\}$  are dense in  $\mathbb{T}^d$ , this is possible only if U, V have measure zero.

Next we claim that actually only finitely many of the sets  $A^n$  can have positive measure. Suppose to the contrary that there are infinitely many  $A^n$  for which mes  $A^n > 0$ . All the sets  $A^n$  are Riemann measurable, so each  $A^n$  must contain a ball. Since the finite set  $\{j\alpha\}$   $(0 \le j \le n-1)$  is  $\varepsilon$ -dense in  $\mathbb{T}^d$  for all sufficiently large  $n \ge n(\alpha, \varepsilon)$ , and due to the definition (4.15) of the function  $g_n$ , we can find an increasing sequence  $n_j$  and a sequence of balls  $\mathcal{B}_j$ , such that  $\mathcal{B}_{j+1} \subset \mathcal{B}_j$  and  $g_{n_j}(x) \ge 1$  a.e. on  $\mathcal{B}_j$ . It follows that the sum  $\sum_{i=1}^n g_i$  admits, with positive measure, arbitrarily large values as  $n \to \infty$ . But  $\sum_{i=1}^n g_i(x) \le g(x)$  a.e, and g is a bounded function, so this is a contradiction.

We thus obtain a finite partition  $A = \cup A^n$  a.e. and a corresponding partition  $B = \cup B^n$  a.e., where  $A^n$  and  $B^n$  are related by (4.16). Finally, by using Lemma 4.3, we partition each  $A^n$  further into finitely many sets  $A_i^n$ , and find corresponding vectors  $k_i^n \in \mathbb{Z}^d$ , such that setting  $B_i^n := A_i^n + n\alpha + k_i^n$  we have

$$A = \bigcup_{n,i} A_i^n$$
 and  $B = \bigcup_{n,i} B_i^n$ 

up to measure zero. This completes the proof of Theorem 2.

**Remarks.** (i) Observe that we have actually constructed a partition of A which is reassembled to obtain B using only translations by vectors in  $\mathbb{Z}^+\alpha + \mathbb{Z}^d$  (where  $\mathbb{Z}^+$  is the set of non-negative integers).

(ii) The pieces of the partition are constructed by a finite number of translations, intersections and differences, starting from the sets A, B and the unit cube Q. It

follows that if A and B are polytopes, then the pieces of the partition constructed will be polytopes as well.

4.6. Characterization of Riemann measurable bounded remainder sets. The characterization given by Corollary 3 now follows.

Proof of Corollary 3. Suppose first that a Riemann measurable set  $S \subset \mathbb{R}^d$  is equide-composable to some parallelepiped P spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , using translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . By Theorem 1, P is a BRS, so it follows from Proposition 4.1 that S is a BRS as well.

Conversely, suppose that S is a Riemann measurable BRS. By Proposition 2.4 and Corollary 2 there exists a parallelepiped P of bounded remainder, spanned by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , with mes P = mes S. Theorem 2 implies that S is equidecomposable to P using only translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ .

4.7. Riemann integrability of the transfer function. We continue to show that a Riemann measurable BRS admits a Riemann integrable transfer function, thus proving Theorem 6.

This relies essentially on the observation that (i) the transfer function for a parallelepiped spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , constructed in the proof of Theorem 1, is Riemann integrable; and (ii) the equidecomposition of two Riemann measurable bounded remainder sets of the same measure, constructed in the proof of Theorem 2, consists of Riemann measurable pieces.

Proof of Theorem 6. Let S be a Riemann measurable BRS. By Corollary 3, S is equide-composable (with Riemann measurable pieces) to some parallelepiped P spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , using translations by vectors belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . By Theorem 3.1, P is a bounded remainder set, and moreover has a Riemann integrable transfer function. The proof of Proposition 4.1 then shows that S has a Riemann integrable transfer function as well (it is the difference of the transfer function for P and the function  $\sum g_j(x)$  from the proof of Proposition 4.1).

4.8. **Proof of Theorem 3.8.** Now we can also give a proof of Theorem 3.8 formulated in §3 above. It is based on the following

<span id="page-23-0"></span>**Lemma 4.5.** Let P be a parallelepiped spanned by vectors  $v_1, \ldots, v_d$ , and suppose that for some j we have  $v_j \in \mathbb{Z}\alpha + \mathbb{Z}^d$ . Let P' be another parallelepiped, spanned by the vectors  $v_1, \ldots, v_{k-1}, v_k + sv_j, v_{k+1}, \ldots, v_d$ , where  $s \in \mathbb{R}$  and  $k \neq j$ . Then P and P' are equidecomposable using only translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ .

*Proof.* Suppose first that  $0 < s \le 1$ . In this case we partition the parallelepiped P into two disjoint subsets  $S_1$  and  $S_2$  defined by

$$S_1 = \left\{ \sum_{i=1}^d t_i v_i : 0 \leqslant t_j < st_k, \ 0 \leqslant t_i < 1 \ (i \neq j) \right\}$$

and

$$S_2 = \left\{ \sum_{i=1}^d t_i v_i : st_k \leqslant t_j < 1, \ 0 \leqslant t_i < 1 \ (i \neq j) \right\}.$$

It is easy to verify that the two sets  $S_1 + v_j$  and  $S_2$  constitute a partition of P'. Since  $v_j \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , this proves the claim.

Since equidecomposability (with respect to any group of motions) is an equivalence relation, the result can now be extended to the case s > 1 by repeating the previous argument several times, and to the case s < 0 by exchanging the roles of P and P'.  $\square$ 

Proof of Theorem 3.8. Let  $P_0$  be the parallelepiped spanned by the vectors  $v_1, \ldots, v_d$ . By iteratively applying Lemma 4.5 we conclude (again, since equidecomposability is an equivalence relation) that P is equidecomposable to  $P_0$  using translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  only. Since  $P_0$  is a BRS (by Theorem 1) it follows from Proposition 4.1 that P is also a BRS.

## <span id="page-24-0"></span>5. Polytopes of bounded remainder and Hadwiger invariants

In this section we use the characterization of Riemann measurable bounded remainder sets to study polytopes of bounded remainder. The approach is based on the concept of *additive invariants*.

Recall that if G is a group of motions of the space  $\mathbb{R}^d$ , then a function  $\varphi$  defined on the set of all polytopes is said to be an additive G-invariant if (i) it is additive, namely if  $S_1, S_2$  are two polytopes with disjoint interiors then  $\varphi(S_1 \cup S_2) = \varphi(S_1) + \varphi(S_2)$ ; and (ii) it is invariant under motions of the group G, that is  $\varphi(S) = \varphi(g(S))$  whenever S is a polytope and  $g \in G$ . It is clear that a necessary condition for two polytopes S and S' to be G-equidecomposable is that  $\varphi(S) = \varphi(S')$  for any additive G-invariant  $\varphi$ .

Additive invariants with respect to the group of all translations of  $\mathbb{R}^d$  were introduced by Hadwiger, see [10, 11]. It was proved that these invariants form a complete set, in the sense that together they provide a necessary and sufficient condition for two polytopes of the same volume to be equidecomposable by translations. This was shown by Hadwiger and Glur in dimension two [13], by Hadwiger in dimension three [12], and by Jessen and Thorup [19], and independently Sah [29], in any dimension.

In this section we first define Hadwiger-type invariants with respect to an arbitrary subgroup of all the translations of  $\mathbb{R}^d$ .

Using the characterization of Riemann measurable bounded remainder sets, in terms of equidecomposability with the respect to the group of translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , we thus obtain necessary conditions for a polytope in  $\mathbb{R}^d$  to be a bounded remainder set (Theorem 5.1).

This is then used to analyze certain specific cases. In particular, we consider finite unions of intervals in one dimension, and convex polytopes in dimensions two and higher.

## 5.1. Flags and additive weight functions. Fix an integer $0 \le k \le d-1$ , and let

$$V_k \subset V_{k+1} \subset \cdots \subset V_{d-1} \subset V_d = \mathbb{R}^d$$

be a sequence of affine subspaces such that  $V_j$  has dimension j (by an affine subspace we mean a translated linear subspace). Each subspace  $V_j$  ( $k \le j \le d-1$ ) divides  $V_{j+1}$  into two half-spaces; let us call one of them the positive half-space, and the other the negative half-space. Such a sequence, consisting of affine subspaces and positive/negative half-spaces, will be called a k-flag, and will be denoted by  $\Phi$  (to motivate the name "flag", imagine a 0-flag in three dimensions).

Let S be a polytope in  $\mathbb{R}^d$ . Suppose that S has a sequence of faces

$$F_k \subset F_{k+1} \subset \cdots \subset F_{d-1} \subset F_d = S$$
,

where  $F_j$  is a j-dimensional face contained in  $V_j$  for each  $j = k, \ldots, d-1$ . To each face  $F_j$  we associate a coefficient  $\varepsilon_j$ , where  $\varepsilon_j = +1$  if  $F_{j+1}$  adjoins  $V_j$  from the positive side, and  $\varepsilon_j = -1$  if  $F_{j+1}$  adjoins  $V_j$  from the negative side. We then define the "weight function"

<span id="page-25-1"></span>
$$\omega_{\Phi}(S) = \sum \varepsilon_k \varepsilon_{k+1} \cdots \varepsilon_{d-1} \operatorname{Vol}_k(F_k), \tag{5.1}$$

where the sum runs though all sequences of faces of S with the above mentioned property, and where  $\operatorname{Vol}_k$  stands for the k-dimensional volume. In particular, if no such sequences of faces of S exist, then  $\omega_{\Phi}(S) = 0$ . Remark that a 0-dimensional face is simply a vertex p of S, and  $\operatorname{Vol}_0(p) = 1$ . The function  $\omega_{\Phi}$  is then an additive function on the set of all polytopes in  $\mathbb{R}^d$  (see e.g. [29, Section 2.6]).

It should be mentioned that here, a "polytope" is not assumed to be convex, nor even connected. Thus, a polytope may be understood as any finite union of d-dimensional simplices with disjoint interiors.

5.2. **Hadwiger-type invariants.** Let  $\Gamma$  be an arbitrary subgroup of  $\mathbb{R}^d$ . For each k-flag  $\Phi$  we now define an additive invariant  $H_{\Phi}$  with respect to the group of translations by vectors in  $\Gamma$ . This is done by considering the sum of weights

<span id="page-25-0"></span>
$$H_{\Phi}(S) = H_{\Phi}(S, \Gamma) = \sum_{\Psi} \omega_{\Psi}(S), \tag{5.2}$$

where  $\Psi$  runs through all distinct k-flags such that  $\Psi = \Phi + \gamma$  for some  $\gamma \in \Gamma$ . Notice that only finitely many terms in the sum can be nonzero, as the number of nonzero terms is limited by the number of k-dimensional faces of S. The function  $H_{\Phi}$  is easily seen to be an additive invariant, and will be called the Hadwiger invariant associated to  $\Phi$ . If  $\Phi$  is a k-flag, then we will say that  $H_{\Phi}$  is an invariant of rank k.

Notice that if two k-flags  $\Phi$  and  $\Psi$  correspond to the same sequence of affine subspaces  $V_k \subset \cdots \subset V_d = \mathbb{R}^d$ , then the Hadwiger invariants  $H_{\Phi}$  and  $H_{\Psi}$  are either equal, or differ by a factor -1. Thus, each sequence of affine subspaces essentially provides one Hadwiger invariant. For this reason we will not always specify the choices of positive and negative half-spaces of the subspaces  $V_i$  in what follows.

If  $\Gamma = \mathbb{R}^d$ , then the invariants  $H_{\Phi}$  are precisely the classical invariants proposed by Hadwiger. The case where  $\Gamma$  is a proper subgroup of  $\mathbb{R}^d$ , however, seems to be less explored. In this case we do not know whether equality of Hadwiger invariants is not just a necessary, but also a sufficient, condition for two polytopes of equal volume to be equidecomposable using translations by vectors in  $\Gamma$ .

We remark that in the classical case  $\Gamma = \mathbb{R}^d$ , 0-rank invariants have not been considered, as they vanish identically and thus do not provide any information. To the contrary, when  $\Gamma$  is a proper subgroup of  $\mathbb{R}^d$ , 0-flags do provide nontrivial invariants.

5.3. Bounded remainder polytopes and Hadwiger invariants. Now we consider the case when  $\Gamma = \mathbb{Z}\alpha + \mathbb{Z}^d$ . Using the characterization of the Riemann measurable bounded remainder sets, we can use Hadwiger invariants to give explicit necessary conditions for a polytope to be a BRS.

<span id="page-26-0"></span>**Theorem 5.1.** For a polytope S in  $\mathbb{R}^d$  to be a bounded remainder set, it is necessary that

$$H_{\Phi}(S, \mathbb{Z}\alpha + \mathbb{Z}^d) = 0$$

for any k-flag  $\Phi$   $(0 \le k \le d-1)$ .

Proof. If S is a bounded remainder set, then by Corollary 3 it is equidecomposable to a parallelepiped P, spanned by vectors in  $\mathbb{Z}\alpha+\mathbb{Z}^d$ , using translations by vectors in  $\mathbb{Z}\alpha+\mathbb{Z}^d$ . Hence,  $H_{\Phi}(S) = H_{\Phi}(P)$  for any k-flag  $\Phi$  ( $0 \le k \le d-1$ ). We claim that  $H_{\Phi}(P) = 0$  for any such k-flag. To see this, observe that for any sequence  $F_k \subset F_{k+1} \subset \cdots \subset F_d$  of faces of P, there is a unique k-dimensional face  $F'_k$  of P such that  $F'_k \subset F_{k+1} \subset \cdots \subset F_d$  and  $F'_k = F_k + \gamma$  for some  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^d$ . Hence, if the sequence of faces containing  $F_k$  contributes to  $H_{\Phi}(P)$  for some k-flag  $\Phi$ , then the sequence containing  $F'_k$  will contribute equally, but with opposite sign, to  $H_{\Phi}(P)$ . Thus, we must have  $H_{\Phi}(P) = 0$ , and therefore  $H_{\Phi}(S) = 0$ .

It might be that the condition given in Theorem 5.1 is also sufficient for S to be a bounded remainder set. We do not attempt to prove this in general. However, we will see that this is indeed true in certain special cases.

5.4. Dimension one. Finite unions of intervals. Let us first discuss what Theorem 5.1 says in dimension one. The polytope S is then just a finite union of disjoint intervals  $[a_j, b_j]$ , and a 0-flag  $\Phi$  is simply a point p, dividing  $\mathbb R$  into a positive and a negative part. The corresponding Hadwiger invariant  $H_{\Phi}$  sums up the number of endpoints  $a_j$ , with one sign, and  $b_j$ , with the opposite sign, contained in the orbit  $\{p + \gamma : \gamma \in \mathbb{Z}\alpha + \mathbb{Z}\}$ . Theorem 5.1 states that  $H_{\Phi}(S) = 0$  for any chosen point p. Hence, for a finite union of intervals to be a set of bounded remainder it is necessary that any orbit contains an equal number of left and right endpoints. This is a consequence of a result due to Oren [23, Theorem A] which shows that the latter condition in fact characterizes the finite unions of intervals with bounded remainder.

**Theorem 5.2** (Oren). Let  $S \subset \mathbb{R}$  be the union of N disjoint intervals  $[a_j, b_j]$ ,  $1 \leq j \leq N$ . Then S is a bounded remainder set if and only if there exists a permutation  $\sigma$  of  $\{1, \ldots, N\}$  such that

<span id="page-26-1"></span>
$$b_{\sigma(j)} - a_j \in \mathbb{Z}\alpha + \mathbb{Z} \quad (1 \leqslant j \leqslant N).$$
 (5.3)

Thus, the necessity part in this result is a consequence of Theorem 5.1. For completeness of the exposition, we also include a proof of the (easier) sufficiency part.

Proof of the sufficiency part in Theorem 5.2. Suppose that there exists a permutation  $\sigma$  satisfying (5.3). For each  $1 \leq j \leq N$ , denote by  $\varphi_j$  the function  $\mathbbm{1}_{[a_j,b_{\sigma(j)}]}$  if  $a_j < b_{\sigma(j)}$ , or  $-\mathbbm{1}_{[b_{\sigma(j)},a_j]}$  if  $a_j > b_{\sigma(j)}$ . The function  $\sum_{j=1}^N \varphi_j$  then has the following properties: it has a jump discontinuity of magnitude +1 at each  $a_j$  and of magnitude -1 at each  $b_j$ , it is constant between these jumps, and it vanishes off the interval  $[\min S, \max S]$ . This determines  $\sum \varphi_j$  uniquely a.e. as the indicator function  $\mathbbm{1}_S$ . Hence,  $\mathbbm{1}_S$  is a finite linear combination (with coefficients  $\pm 1$ ) of indicator functions of bounded remainder intervals, due to (5.3) and the Hecke-Ostrowski Theorem 2.6. It follows that S must be a BRS.

5.5. **Dimension two. Convex polygons.** Consider now the case when S is a convex polygon in  $\mathbb{R}^2$ . If S is a bounded remainder set, then by Theorem 5.1 we have  $H_{\Phi}(S) = 0$  for every Hadwiger invariant  $H_{\Phi}$  of rank 0 or 1. We will see that this condition in fact characterizes the convex polygons of bounded remainder, and that this is an equivalent formulation of Theorem 3.

Let us first check that the vanishing of Hadwiger invariants is equivalent to S being centrally symmetric and satisfying conditions (i) and (ii) in Theorem 3.

Let e be an edge of S, and consider the 1-flag  $\Phi$  defined by the line l containing e. The set S is convex, so there is at most one other edge e' parallel to e. The condition  $H_{\Phi}(S) = 0$  guarantees that there is indeed such an edge e', and the length of e' equals that of e. Since this holds for any edge e, S must be centrally symmetric. Furthermore, for every pair of parallel edges e and e' there must exist a vector  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^2$  such that  $e' \subset l + \gamma$ , where l is the line containing e.

Now let again e be an edge of S, and let p be one of the endpoints of e. Consider the 0-flag  $\Phi$  defined by the point p and the line l containing e. The condition  $H_{\Phi}(S) = 0$  implies that if the other endpoint of e does not belong to the orbit  $\{p+\gamma: \gamma \in \mathbb{Z}\alpha + \mathbb{Z}^2\}$ , then this orbit must contain the unique endpoint p' of e' whose contribution to the sum (5.2) would cancel that of p. This is illustrated in Figure 1, and implies condition (ii) in Theorem 3. Combined with the fact that  $e' \subset l + \gamma$  for some  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^2$ , this also implies condition (i).

FIGURE 1. A convex polygon S with parallel edges e and e'. Condition (ii) says that e or p' - p must lie in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ .

<span id="page-27-0"></span>In a similar way one can see that conversely, if S is centrally symmetric and satisfies (i) and (ii), then it has vanishing rank 0 and 1 Hadwiger invariants. An equivalent formulation of Theorem 3 is thus the following.

<span id="page-27-1"></span>**Theorem 5.3.** Let S be a convex polygon in  $\mathbb{R}^2$ . Then S is a bounded remainder set if and only if  $H_{\Phi}(S, \mathbb{Z}\alpha + \mathbb{Z}^2) = 0$  for all 0- and 1-flags  $\Phi$ .

We now turn to the proof of this theorem.

Proof of Theorem 5.3. By Theorem 5.1, the vanishing of all rank 0 and 1 invariants is a necessary condition for S to be a BRS, so only the proof of the sufficiency remains. We therefore suppose that  $H_{\Phi}(S) = 0$  for all 0- and 1-flags  $\Phi$ , and prove that S is a BRS.

As S is a centrally symmetric polygon, it can be represented as the Minkowski sum of several line segments. By translating S, we may thus assume that it is of the form

$$S = \left\{ \sum_{i=1}^{n} t_i v_i : 0 \leqslant t_i < 1 \right\},\,$$

where the vectors  $v_1, \ldots, v_n$  denote n consecutive edges, enumerated in counterclockwise order, among a total of 2n edges of S. This is illustrated in Figure 2. The proof is done by induction on n.

In the case n=2, S is a parallelogram spanned by two vectors  $v_1$  and  $v_2$ . By conditions (i) and (ii) in Theorem 3, one of these vectors, say  $v_1$ , belongs to  $\mathbb{Z}\alpha + \mathbb{Z}^2$ , while the other vector satisfies  $v_2 + tv_1 \in \mathbb{Z}\alpha + \mathbb{Z}^2$  for some  $t \in \mathbb{R}$ . Thus, S is a BRS by Theorem 3.8.

Now assume that n > 2. If all the vectors  $v_1, \ldots, v_n$  lie in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ , then S is a BRS by Corollary 1. So suppose this is not the case, and without loss of generality assume that  $v_n \notin \mathbb{Z}\alpha + \mathbb{Z}^2$ . Condition (ii) then implies that the midpoints of the two edges parallel to  $v_n$  differ by a vector in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ . This means that the vector  $\gamma_1$ , shown in Figure 2, is in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ . Again by (i) and (ii), one can find a point on the edge parallel to  $v_1$  which differs from the origin by a vector  $\gamma_2 \in \mathbb{Z}\alpha + \mathbb{Z}^2$  (again see Figure 2).

FIGURE 2. The convex polygon S and the vectors  $\gamma_1, \gamma_2 \in \mathbb{Z}\alpha + \mathbb{Z}^2$ .

<span id="page-28-0"></span>We now partition the polygon S into five subsets  $S_1, \ldots, S_5$ , as illustrated in Figure 3, where the vector w in the figure is defined by  $w = v_n - \gamma_2$ . Consider the union  $A = S_2 \cup S_3 \cup S_4$ . It is equidecomposable (using translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^2$ ) to the (disjoint) union  $P = S_3 \cup (S_2 + \gamma_1) \cup (S_4 + \gamma_2)$ . Notice that P is a parallelogram spanned by the vectors  $\gamma_1$  and  $\gamma_2$ , and hence it is a BRS (by Theorem 1). By Proposition 4.1 it follows that A is a BRS, which implies by Theorem 5.1 that  $H_{\Phi}(A) = 0$  for any 0-or 1-flag  $\Phi$ . From the additivity of  $H_{\Phi}$  it follows that also  $H_{\Phi}(B) = 0$ , where  $B = S_1 \cup S_5$ . Notice that B is equidecomposable to the disjoint union  $S' = (S_1 - \gamma_2) \cup (S_5 - \gamma_1)$ , a convex polygon which is the Minkowski sum of n-1 line segments. We have  $H_{\Phi}(S') = H_{\Phi}(B) = 0$ , so by the induction hypothesis S' is a BRS. Again by Proposition 4.1 it follows that B is a BRS. The set S is thus a union of two disjoint bounded remainder sets A and B. Hence, S is a BRS.

5.6. Dimension three and higher. We have seen that the vanishing of Hadwiger invariants is a necessary and sufficient condition for S to be a BRS in the case when S is a finite union of intervals in dimension one, and when S is a convex polygon in two dimensions. In higher dimensions, this condition is still necessary (Theorem 5.1), but we do not know if it is sufficient even when the polytope S is convex.

FIGURE 3. The partition of the convex polygon S.

<span id="page-29-0"></span>The condition that S is centrally symmetric, obtained for a convex polygon in  $\mathbb{R}^2$ , remains a necessary condition for a convex polytope in  $\mathbb{R}^d$  to be a BRS, in any dimension d. Moreover, also the (d-1)-dimensional faces of S must be centrally symmetric. This is the assertion of Theorem 4, which we shall now prove:

Proof of Theorem 4. This follows from a result of Mürner [22, Section 3.3], who showed that for a convex polytope S, the vanishing of all the (classical) Hadwiger invariants  $H_{\Phi}(S, \mathbb{R}^d)$  is equivalent to S being centrally symmetric and having centrally symmetric (d-1)-dimensional faces. Observe that the condition  $H_{\Phi}(S, \Gamma) = 0$  for all k-flags  $\Phi$ , where  $\Gamma$  is a proper subgroup of  $\mathbb{R}^d$ , clearly implies that also  $H_{\Phi}(S, \mathbb{R}^d) = 0$ . If S is a BRS, the former condition holds with  $\Gamma = \mathbb{Z}\alpha + \mathbb{Z}^d$  by Theorem 5.1, and so the result follows.

Of course, the condition that  $H_{\Phi}(S, \mathbb{Z}\alpha + \mathbb{Z}^d) = 0$  for all k-flags  $\Phi$ , gives more information. For example, if H is the hyperplane containing a (d-1)-dimensional face of S, then the parallel face must be contained in  $H + \gamma$  for some  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^d$ .

Recall that we also gave a sufficient condition for a convex polytope to be a BRS, namely that it is a zonotope with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^d$  (Corollary 1). In dimension  $d \geq 4$ , the class of convex, centrally symmetric polytopes with centrally symmetric (d-1)-dimensional faces, is strictly larger than the class of all zonotopes. However, if d=3 then these two classes coincide. We thus obtain that a convex polyhedron in  $\mathbb{R}^3$  with vertices belonging to  $\mathbb{Z}\alpha + \mathbb{Z}^3$  is a BRS if and only if it is a zonohedron, namely it is centrally symmetric and has centrally symmetric faces (Corollary 4).

We mention another necessary condition which follows from Theorem 5.1, and which will be useful later on (here, the polytope S need not be convex).

<span id="page-29-1"></span>**Theorem 5.4.** Let S be a polytope in  $\mathbb{R}^d$ . If S is a bounded remainder set, then any vertex of S differs by a vector in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  from at least one other vertex.

Proof. Let p be a vertex of S. Choose a sequence  $p = F_0 \subset \cdots \subset F_d = S$  of faces of S, and let  $\Phi$  be a 0-flag defined by the sequence of affine subspaces  $V_0 \subset \cdots \subset V_d$  satisfying  $F_j \subset V_j$  ( $0 \le j \le d$ ). We then have  $\omega_{\Phi}(S) = \pm 1$ . Now consider the Hadwiger invariant  $H_{\Phi}(S)$ . Since  $H_{\Phi}(S) = 0$  by Theorem 5.1, there is at least one 0-flag  $\Psi = \Phi + \gamma$ , where  $0 \ne \gamma \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , such that  $\omega_{\Psi}(S) = -\omega_{\Phi}(S)$ . This means that there exists a sequence of faces  $p' = F'_0 \subset \cdots \subset F'_d = S$  such that  $F'_j \subset V_j + \gamma$  for each  $j = 0, \ldots, d$ . In particular, the two vertices p and p' satisfy  $p' = p + \gamma$ , and this confirms the claim.  $\square$ 

5.7. Rectangles with sides parallel to the coordinate axes. We conclude this section by demonstrating how another result, due to Liardet [21, Theorem 3], may also be deduced from Theorem 5.1. The result characterizes the bounded remainder multi-dimensional rectangles with sides parallel to the coordinate axes:

**Theorem 5.5** (Liardet). If  $S \subset \mathbb{R}^d$  is the product of d intervals  $I_1 \times \cdots \times I_d$  then S is a bounded remainder set if and only if the length of one of the intervals  $I_j$  belongs to  $\mathbb{Z}\alpha_j + \mathbb{Z}$ , while the lengths of all the other intervals belong to  $\mathbb{Z}$ .

*Proof.* We assume  $d \ge 2$ . The sufficiency of the condition follows easily from the Hecke-Ostrowski Theorem 2.6, so we move on to prove the necessity. Suppose that S is a BRS. By translating S we may assume that  $I_j = [0, l_j)$ , where  $l_j > 0$  for each  $j = 1, \ldots, d$ .

We first show that at least (d-1) of the intervals  $I_j$  must be of integer length. This is equivalent to saying that among any two values  $l_i$  and  $l_j$   $(i \neq j)$ , at least one is an integer. As the argument is the same for any pair, we show this for  $l_1$  and  $l_2$ . Let  $\Phi$  be a (d-2)-flag defined by the subspaces  $V_{d-2} = \operatorname{span}\{e_3, \ldots, e_d\}$  and  $V_{d-1} = \operatorname{span}\{e_2, \ldots, e_d\}$ , where  $e_1, \ldots, e_d$  denote the standard basis vectors in  $\mathbb{R}^d$ . Since the two faces

$$F_{d-2} = \{0\} \times \{0\} \times I_3 \times \cdots \times I_d, \qquad F_{d-1} = \{0\} \times I_2 \times I_3 \times \cdots \times I_d,$$

are the only pair contributing to the sum (5.1), then by an appropriate choice of positive-negative half-spaces of the flag  $\Phi$  we have  $\omega_{\Phi}(S) = \operatorname{Vol}_{d-2}(F_{d-2})$ .

Now consider the Hadwiger invariant  $H_{\Phi}$ , which by Theorem 5.1 vanishes on S. This implies that there is a (d-2)-flag  $\Psi = \Phi + \gamma$  for some nonzero  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , such that  $\omega_{\Psi}(S)$  is negative. Hence, there is a pair of faces  $F'_{d-2} \subset F'_{d-1}$  of S such that  $F'_{d-2} \subset V_{d-2} + \gamma$  and  $F'_{d-1} \subset V_{d-1} + \gamma$ , and this pair must be one among the following two possible pairs:

- (i)  $F'_{d-2} = F_{d-2} + l_2 e_2$  and  $F'_{d-1} = F_{d-1}$ . In this case,  $F_{d-2} + l_2 e_2 \subset V_{d-2} + \gamma$  implies that the vector  $\gamma l_2 e_2$  has vanishing first and second entries. The first entry is simply  $\gamma_1 \in \mathbb{Z}\alpha_1 + \mathbb{Z}$ , and since  $\alpha_1$  is irrational this implies that  $\gamma \in \mathbb{Z}^d$ . The second entry is  $\gamma_2 l_2$ , and since  $\gamma \in \mathbb{Z}^d$  it follows that  $l_2 = \gamma_2 \in \mathbb{Z}$ .
- (ii)  $F'_{d-2} = F_{d-2} + l_1 e_1$  and  $F'_{d-1} = F_{d-1} + l_1 e_1$ . In this case, it follows by a similar argument that  $l_1 \in \mathbb{Z}$ .

Thus we have shown that there is at most one j for which  $l_j$  is not an integer.

We now show that if  $l_j \notin \mathbb{Z}$  for some j, then  $l_j$  must belong to  $\mathbb{Z}\alpha_j + \mathbb{Z}$ . Again, the argument is the same for any j, so consider the case j = 1. Let  $\Phi$  be a (d-1)-flag defined by the subspace  $V_{d-1} = \operatorname{span}\{e_2, \dots e_d\}$ . The face  $F_{d-1} = \{0\} \times I_2 \times I_3 \times \dots \times I_d$  is the unique one contained in  $V_{d-1}$ , and we may suppose that  $\omega_{\Phi}(S) = \operatorname{Vol}_{d-1}(F_{d-1})$ . Since  $H_{\Phi}(S) = 0$  (Theorem 5.1), it follows that the parallel face  $F'_{d-1} = F_{d-1} + l_1 e_1$  must satisfy  $F'_{d-1} \subset V_{d-1} + \gamma$  for some  $\gamma \in \mathbb{Z}\alpha + \mathbb{Z}^d$ . This implies that the vector  $\gamma - l_1 e_1$  has vanishing first entry, and therefore  $l_1 = \gamma_1 \in \mathbb{Z}\alpha_1 + \mathbb{Z}$ . This completes the proof.  $\square$ 

## 6. Linear maps and bounded remainder sets

<span id="page-30-0"></span>In this section we study relations between bounded remainder sets which correspond to two different irrational vectors  $\alpha$  and  $\beta$  in  $\mathbb{R}^d$ . Specifically, we consider the situation of an invertible linear map T on  $\mathbb{R}^d$ , which maps bounded remainder sets with respect to  $\alpha$  to bounded remainder sets with respect to  $\beta$ .

First we prove Theorem 5, which provides a description of the linear maps T which map every Riemann measurable BRS with respect to  $\alpha$  to a BRS with respect to  $\beta$ . We show that this is the case if and only if  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$ .

In particular, this allows us to characterize the situation when every BRS with respect to  $\alpha$  is also a BRS with respect to  $\beta$ , by the condition  $\alpha \in \mathbb{Z}\beta + \mathbb{Z}^d$  (Corollary 5).

Then we explain how to construct all the irrational vectors  $\beta$  and the invertible linear maps T satisfying the condition  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$  for a given irrational vector  $\alpha$ , and show that they can be parametrized by the  $(d+1) \times (d+1)$  integer matrices with non-zero determinant (Theorem 6.1).

Finally, we prove by a different argument that T maps every BRS with respect to  $\alpha$  to a BRS with respect to  $\beta$  if the stronger condition  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) = \mathbb{Z}\beta + \mathbb{Z}^d$  is satisfied (Theorem 6.2). The advantage of this proof is that it does not rely on the characterization of the Riemann measurable bounded remainder sets (i.e. Corollary 3), and hence it is also valid for bounded remainder sets which are not Riemann measurable.

6.1. **Proof of Theorem 5.** Assume first that  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$ . We show that if S is a Riemann measurable BRS with respect to  $\alpha$ , then T(S) is a BRS with respect to  $\beta$ . Indeed, by Corollary 3, S is equidecomposable to a parallelepiped P, spanned by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ , using translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ . Thus, S may be partitioned into a finite number of Riemann measurable subsets  $S_j$  such that if each  $S_j$  is translated by an appropriate vector  $\gamma_j \in \mathbb{Z}\alpha + \mathbb{Z}^d$ , then the translated sets  $S_j + \gamma_j$  form, up to measure zero, a partition of P.

It follows that the set T(S) admits a partition into sets  $T(S_j)$ , such that the translated sets  $T(S_j) + T(\gamma_j)$  form, up to measure zero, a partition of T(P). The set T(P) is a parallelepiped spanned by vectors in  $\mathbb{Z}\beta + \mathbb{Z}^d$ , and the vectors  $T(\gamma_j)$  lie in  $\mathbb{Z}\beta + \mathbb{Z}^d$ . Hence, again by Corollary 3, T(S) is a BRS with respect to  $\beta$ . This proves one part of the theorem.

Now we turn to prove the converse part. Assume that T maps any Riemann measurable BRS with respect to  $\alpha$ , to a BRS with respect to  $\beta$ . We show that  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$ . In the one-dimensional case this follows easily from the Hecke-Ostrowski-Kesten characterization of the bounded remainder intervals, so we consider the case  $d \geq 2$ .

Suppose to the contrary that there is a vector  $v \in \mathbb{Z}\alpha + \mathbb{Z}^d$  such that  $Tv \notin \mathbb{Z}\beta + \mathbb{Z}^d$ . Choose any system of d linearly independent vectors  $v_1, \ldots, v_d \in \mathbb{Z}\alpha + \mathbb{Z}^d$  with  $v_1 = v$ . For each  $t \in \mathbb{R}$ , consider a parallelepiped  $P_t$  spanned by the vectors  $w_1(t), \ldots, w_d(t)$  defined by

$$w_1(t) := v_1, \qquad w_k(t) := v_k + tv_1 \qquad (2 \le k \le d).$$

By Theorem 3.8, the (non-degenerate) parallelepiped  $P_t$  is a BRS with respect to  $\alpha$ . Hence its image  $T(P_t)$  is a BRS with respect to  $\beta$ .

The set  $T(P_t)$  is also a parallelepiped, spanned by the vectors  $Tw_1(t), \ldots, Tw_d(t)$ . Hence the vertices of  $T(P_t)$  are the vectors of the form

$$\sum_{j \in I} Tw_j(t),$$

where J goes through all subsets of  $\{1, 2, ..., d\}$ . The vertex which corresponds to the empty subset lies at the origin, and by Theorem 5.4 it must differ from at least one

other vertex by a vector in  $\mathbb{Z}\beta + \mathbb{Z}^d$ . We conclude that there exists a non-empty subset  $J_t$  of  $\{1, 2, \ldots, d\}$  such that

$$\sum_{j \in J_t} Tw_j(t) \in \mathbb{Z}\beta + \mathbb{Z}^d.$$

Since  $Tw_1(t) = Tv \notin \mathbb{Z}\beta + \mathbb{Z}^d$ , we have  $J_t \neq \{1\}$ .

Since there is only a finite number of possibilities for the set  $J_t$ , there must exist a fixed set J such that  $J_t = J$  for all t in some uncountable set  $E \subset \mathbb{R}$ . For such t we have

$$\sum_{j \in J_t} Tw_j(t) = \sum_{j \in J} Tw_j(t) = a + th,$$

where

$$a = \sum_{j \in J} Tv_j$$

and h is the non-zero vector given by  $h = |J \setminus \{1\}| \cdot Tv$ . It follows that  $\mathbb{Z}\beta + \mathbb{Z}^d$  contains all the vectors of the form a + th,  $t \in E$ , which is an uncountable set of vectors. But  $\mathbb{Z}\beta + \mathbb{Z}^d$  is a countable set, so this yields the desired contradiction. This completes the proof of Theorem 5.

Proof of Corollary 5. By Proposition 2.5, the condition  $\alpha \in \mathbb{Z}\beta + \mathbb{Z}^d$  implies that any BRS with respect to  $\alpha$  is also a BRS with respect to  $\beta$ . Conversely, using Theorem 5 for the identity map shows that the condition  $\alpha \in \mathbb{Z}\beta + \mathbb{Z}^d$  is also necessary.

6.2. **Parametrization of the pairs**  $(\beta, T)$ . We now explain how to construct all the irrational vectors  $\beta$  and the invertible linear maps T on  $\mathbb{R}^d$  satisfying the condition  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$  for a given irrational vector  $\alpha$ . We will show that they can be parametrized by the  $(d+1) \times (d+1)$  integer matrices with non-zero determinant.

Observe that any such  $\beta$  and T induce a mapping U on  $\mathbb{Z}^d \times \mathbb{Z}$  defined by U(m, n) = (m', n'), where (m', n') is the unique element in  $\mathbb{Z}^d \times \mathbb{Z}$  such that

<span id="page-32-0"></span>
$$T(n\alpha + m) = n'\beta + m'. \tag{6.1}$$

Since the mapping U is additive, there is a  $d \times d$  integer matrix A, two vectors  $p, q \in \mathbb{Z}^d$  and a scalar  $r \in \mathbb{Z}$ , such that

<span id="page-32-1"></span>
$$m' = Am + pn, (6.2)$$

<span id="page-32-2"></span>
$$n' = \langle q, m \rangle + rn. \tag{6.3}$$

Thus U may be identified with a  $(d+1) \times (d+1)$  matrix with integer entries.

We claim that  $\det U \neq 0$ . Indeed, if not, there would necessarily exist a non-zero vector  $(m, n) \in \mathbb{Z}^d \times \mathbb{Z}$  which is mapped by U to (0, 0). By (6.1) this would imply that  $T(n\alpha + m) = 0$ . But since T is invertible and  $\alpha$  is irrational, this is possible only if (m, n) = (0, 0), a contradiction.

Next we claim that the map T is given by

<span id="page-32-3"></span>
$$Tx = Ax + \langle q, x \rangle \beta \tag{6.4}$$

for every  $x \in \mathbb{R}^d$ . Indeed, it follows from (6.1), (6.2) and (6.3) that equality (6.4) is true for all integer vectors x. But since two linear maps which agree on integer vectors must agree everywhere, this implies that (6.4) indeed holds for every  $x \in \mathbb{R}^d$ .

It also follows from (6.1), (6.2) and (6.3) that  $T\alpha = r\beta + p$ . Combining this with (6.4), we arrive at the equality

<span id="page-33-1"></span>
$$\beta = \frac{A\alpha - p}{r - \langle q, \alpha \rangle} \tag{6.5}$$

(observe that the denominator is non-zero, as  $\alpha$  is irrational and det  $U \neq 0$ ). To conclude, we have shown that any irrational vector  $\beta$  and invertible linear map T satisfying  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$  are of the form (6.5) and (6.4).

Now we shall verify that the converse statement is also true. Namely, let A be a  $d \times d$  integer matrix, p,q be two vectors in  $\mathbb{Z}^d$ , and r be a scalar in  $\mathbb{Z}$ , such that the mapping  $U:(m,n)\mapsto (m',n')$  given by (6.2), (6.3) has  $\det U\neq 0$ . We will show that (6.5) and (6.4) indeed define an irrational vector  $\beta$  and an invertible linear map T such that  $T(\mathbb{Z}\alpha+\mathbb{Z}^d)\subset \mathbb{Z}\beta+\mathbb{Z}^d$ .

First we show that the vector  $\beta$  defined by (6.5) is irrational. If not, there would exist a non-zero  $(k,j) \in \mathbb{Z}^d \times \mathbb{Z}$  such that  $\langle \beta, k \rangle = j$ . Using (6.5) this is equivalent to

$$\langle \alpha, A^{\top}k + qj \rangle = \langle p, k \rangle + rj.$$

Since  $\alpha$  is irrational, this implies

$$A^{\mathsf{T}}k + qj = 0,$$

$$\langle p, k \rangle + rj = 0,$$

that is,  $U^{\top}(k,j) = 0$ . But since we have  $\det U \neq 0$ , this is not possible unless (k,j) = (0,0). Hence  $\beta$  is irrational.

Now we let T be the linear map defined by (6.4). First observe that T satisfies (6.1), and therefore we have  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$ . Let us show that T is invertible. Indeed, since the image of  $\mathbb{Z}^{d+1}$  under U contains  $(\det U) \cdot \mathbb{Z}^{d+1}$ , it follows from (6.1) that the image of T contains  $(\det U) \cdot (\mathbb{Z}\beta + \mathbb{Z}^d)$ , a dense subset of  $\mathbb{R}^d$ . Hence T must be invertible.

To summarize the above, we have proved the following

<span id="page-33-0"></span>**Theorem 6.1.** Let  $\alpha$  be an irrational vector in  $\mathbb{R}^d$ . Let A be a  $d \times d$  integer matrix, p, q be two vectors in  $\mathbb{Z}^d$ , and r be a scalar in  $\mathbb{Z}$ , such that the mapping  $U:(m,n)\mapsto (m',n')$  given by (6.2), (6.3) has non-zero determinant. Then (6.5) and (6.4) define an irrational vector  $\beta$  and an invertible linear map T such that

$$T(\mathbb{Z}\alpha + \mathbb{Z}^d) \subset \mathbb{Z}\beta + \mathbb{Z}^d$$
.

Conversely, any such  $\beta$  and T can be obtained in this way.

**Remark.** In the next section we will need expressions for the determinant of the maps U and T in terms of the parameters A, p, q and r, so we mention them now. By the formula for the determinant of a block matrix, we have

<span id="page-33-2"></span>
$$\det U = r \det A - \langle q, \operatorname{adj}(A)p \rangle \tag{6.6}$$

where adj(A) is the adjugate matrix of A. We also have

<span id="page-33-3"></span>
$$\det T = \det A + \langle q, \operatorname{adj}(A)\beta \rangle = \frac{\det U}{r - \langle q, \alpha \rangle}.$$
 (6.7)

The first equality follows from (6.4), for instance by Sylvester's determinant identity. The second equality is obtained by using the expression (6.5) for  $\beta$ , together with the fact that  $\operatorname{adj}(A) \cdot A = (\det A) \cdot I$  (where I is the identity matrix) and equality (6.6).

6.3. Linear maps and non-Riemann measurable sets. The proof of Theorem 5 given above depends on the characterization of the Riemann measurable bounded remainder sets (Corollary 3). We do not know whether the result can be extended to all bounded remainder sets, namely also those which are not Riemann measurable. Nevertheless, we shall now present a different argument which shows that this is true under the stronger assumption that  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) = \mathbb{Z}\beta + \mathbb{Z}^d$ .

<span id="page-34-0"></span>**Theorem 6.2.** Let  $\alpha$  and  $\beta$  be two irrational vectors in  $\mathbb{R}^d$ , and let T be an invertible linear map on  $\mathbb{R}^d$ . Then the condition

<span id="page-34-1"></span>
$$T(\mathbb{Z}\alpha + \mathbb{Z}^d) = \mathbb{Z}\beta + \mathbb{Z}^d \tag{6.8}$$

is equivalent to the following one: for every bounded, measurable set S in  $\mathbb{R}^d$  (not necessarily Riemann measurable), S is a bounded remainder set with respect to  $\alpha$  if and only if its image T(S) is a bounded remainder set with respect to  $\beta$ .

**Remark.** Condition (6.8) means that the mapping U of Theorem 6.1 is a bijection over  $\mathbb{Z}^d \times \mathbb{Z}$ , which is the case if and only if  $\det U = \pm 1$ . Hence the irrational vectors  $\beta$  and the invertible linear maps T satisfying condition (6.8) for a given irrational vector  $\alpha$  are parametrized by the  $(d+1) \times (d+1)$  integer matrices with determinant  $\pm 1$ .

**Remark.** Notice that also in Corollary 5 it was not required that the sets are Riemann measurable, and that this case is not covered by Theorem 6.2.

Proof of Theorem 6.2. It will be enough if we prove the following claim: if condition (6.8) is satisfied, and if S is a BRS with respect to  $\alpha$ , then T(S) is a BRS with respect to  $\beta$ . Indeed, combining this with Theorem 5, and applying the same considerations also for the inverse map  $T^{-1}$  in place of T, yields the full assertion of Theorem 6.2.

We thus suppose that (6.8) holds, and let S be a BRS with respect to  $\alpha$ . Denote

$$\nu_M(\beta, T(S), y) = \sum_{n'=0}^{M-1} \chi_{T(S)}(y + n'\beta)$$

where  $y \in \mathbb{R}^d$ , and observe that  $\nu_M(\beta, T(S), y)$  is equal to the number of vectors  $(m', n') \in \mathbb{Z}^d \times \mathbb{Z}$  satisfying the two constraints

<span id="page-34-2"></span>
$$0 \leqslant n' \leqslant M - 1,\tag{6.9}$$

<span id="page-34-3"></span>
$$y + n'\beta + m' \in T(S). \tag{6.10}$$

By condition (6.8), the mapping  $U:(m,n)\mapsto (m',n')$  is a bijection over  $\mathbb{Z}^d\times\mathbb{Z}$ . By (6.1) and (6.3), the two constraints (6.9) and (6.10) may thus be reformulated as

<span id="page-34-4"></span>
$$0 \leqslant rn + \langle q, m \rangle \leqslant M - 1, \tag{6.11}$$

<span id="page-34-5"></span>
$$x + n\alpha + m \in S, \tag{6.12}$$

where  $x \in \mathbb{R}^d$  is the point such that Tx = y.

According to (6.7) we have  $(\det T)^{-1}(\det U) = r - \langle q, \alpha \rangle$ , and  $\det U = \pm 1$  since U is a bijection over  $\mathbb{Z}^d \times \mathbb{Z}$ . Hence another reformulation of the constraint (6.11) is

$$0 \leqslant \pm \frac{n}{|\det T|} + \langle q, n\alpha + m \rangle \leqslant M - 1$$

where the  $\pm$  is the sign of  $(\det U) \cdot (\det T)$ . In what follows, we shall consider the case when this sign is positive (the other case can be treated similarly).

Assume that y belongs to the unit cube  $Q = [0, 1)^d$ . Hence x belongs to the bounded set  $T^{-1}(Q)$ . Since also S is bounded, it follows from (6.12) that

$$|\langle q, n\alpha + m \rangle| \leqslant C_1,$$

where  $C_1$  is a constant not depending on M or y. Thus, if we consider the following new set of constraints on the vector  $(m, n) \in \mathbb{Z}^d \times \mathbb{Z}$ , namely

<span id="page-35-1"></span>
$$0 \leqslant \frac{n}{|\det T|} \leqslant M - 1,\tag{6.13}$$

<span id="page-35-2"></span>
$$x + n\alpha + m \in S, \tag{6.14}$$

then the number of solutions differs from  $\nu_M(\beta, T(S), y)$  by at most some constant  $C_2$ . But observe that the number of solutions to (6.13) and (6.14) is just

$$\nu_N(\alpha, S, x) = \sum_{n=0}^{N-1} \chi_S(x + n\alpha),$$

where

<span id="page-35-3"></span>
$$N = \left[ |\det T| \cdot (M-1) \right] + 1. \tag{6.15}$$

To summarize, we have proved that

<span id="page-35-4"></span>
$$|\nu_M(\beta, T(S), y) - \nu_N(\alpha, S, x)| \leqslant C_2, \tag{6.16}$$

where N is related to M by (6.15) and where x is related to y by Tx = y.

Now we can show that T(S) is a BRS with respect to  $\beta$ . Indeed, we have

$$|\nu_{M}(\beta, T(S), y) - M \operatorname{mes} T(S)| \leq |\nu_{M}(\beta, T(S), y) - \nu_{N}(\alpha, S, x)| + |\nu_{N}(\alpha, S, x) - N \operatorname{mes} S| + |N \operatorname{mes} S - M \operatorname{mes} T(S)|.$$

The first summand on the right hand side is bounded by (6.16). The second summand is bounded by some constant  $C_3$  for a.e. x, since S is a BRS with respect to  $\alpha$ . The last summand is equal to

$$(\text{mes } S) \cdot |N - |\det T| \cdot M| \leqslant C_4,$$

due to (6.15). We conclude that

$$|\nu_M(\beta, T(S), y) - M \operatorname{mes} T(S)| \leq C$$

<span id="page-35-0"></span>for every M and a.e.  $y \in Q = [0,1)^d$ , where the constant C depends neither on M nor on y. This shows that T(S) is a BRS with respect to  $\beta$ , and concludes the proof.  $\square$ 

### 7. Remarks

7.1. An interesting question which is left open concerns the completeness of Hadwiger invariants with respect to the group of translations by vectors belonging to a general subgroup  $\Gamma$  of  $\mathbb{R}^d$ . The condition that  $H_{\Phi}(S,\Gamma) = H_{\Phi}(S',\Gamma)$  for all k-flags  $\Phi$  ( $0 \leq k \leq d-1$ ) is necessary for two polytopes S and S' of the same volume to be equidecomposable using translations by vectors in  $\Gamma$ . Is this condition also sufficient?

For our purpose, the case  $\Gamma = \mathbb{Z}\alpha + \mathbb{Z}^d$  is important. An affirmative answer in this case would imply that the bounded remainder polytopes can be characterized by the condition that  $H_{\Phi}(S, \mathbb{Z}\alpha + \mathbb{Z}^d) = 0$  for any k-flag  $\Phi$   $(0 \le k \le d-1)$ .

7.2. Another problem concerns the characterization of bounded remainder sets which are not necessarily Riemann measurable. Recall that in Proposition 4.1, the sets S and S' were not required to be Riemann measurable. Can one extend Theorem 2 and prove that any two bounded remainder sets of the same measure (not necessarily Riemann measurable) are equidecomposable using translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$  only?

An affirmative answer would allow, in particular, to extend Theorem 5 to all bounded remainder sets, including those which are not Riemann measurable. We proved this in the special case when  $T(\mathbb{Z}\alpha + \mathbb{Z}^d) = \mathbb{Z}\beta + \mathbb{Z}^d$  (Theorem 6.2). It is also true if T is the identity map (Corollary 5).

7.3. Let A and B be two bounded, measurable sets in  $\mathbb{R}^d$  of the same measure. One may ask when the difference in visiting times remains bounded as  $n \to \infty$ , that is

<span id="page-36-0"></span>
$$\left| \sum_{k=0}^{n-1} \chi_A(x + k\alpha) - \sum_{k=0}^{n-1} \chi_B(x + k\alpha) \right| \leqslant C \quad (n = 1, 2, 3, \dots) \quad \text{a.e. } x \in \mathbb{T}^d.$$
 (7.1)

In particular, this condition is satisfied if A and B are two bounded remainder sets of the same measure.

The case when A, B are two intervals on  $\mathbb{R}$  was considered by Furstenberg, Keynes and Shapiro [7] who characterized the pairs of intervals with this property:

Two intervals A = [a, a + h) and B = [b, b + h) satisfy condition (7.1) if and only if  $h \in \mathbb{Z}\alpha + \mathbb{Z}$  or  $b - a \in \mathbb{Z}\alpha + \mathbb{Z}$ .

One can see that in our proof of Theorem 2, the assumption that A, B are bounded remainder sets of the same measure was merely used as a sufficient condition for (7.1). Hence Theorem 2 remains true under this weaker assumption. Moreover, the converse statement is also true in this case, and can be proved in a similar way to Proposition 4.1. In other words, we have the following more general version of Theorem 2.

**Theorem 7.1.** Let A and B be two Riemann measurable sets in  $\mathbb{R}^d$ . Then condition (7.1) is satisfied if and only if A, B are equidecomposable (by Riemann measurable pieces) using translations by vectors in  $\mathbb{Z}\alpha + \mathbb{Z}^d$ .

If A, B are two polytopes in  $\mathbb{R}^d$  satisfying (7.1), then they are equidecomposable by pieces which are also polytopes. It follows that:

**Theorem 7.2.** For two polytopes A, B in  $\mathbb{R}^d$  to satisfy (7.1) it is necessary that

$$H_{\Phi}(A, \mathbb{Z}\alpha + \mathbb{Z}^d) = H_{\Phi}(B, \mathbb{Z}\alpha + \mathbb{Z}^d)$$

for any k-flag  $\Phi$   $(0 \le k \le d-1)$ .

In the case when A, B are two intervals on  $\mathbb{R}$  this yields the necessity part in the characterization obtained in [7] (the sufficiency part is easy to prove).

7.4. A bounded, measurable function f on  $\mathbb{T}^d$  is called a bounded remainder function if there is a constant  $C = C(f, \alpha)$  such that

$$\left| \sum_{k=0}^{n-1} f(x+k\alpha) - n \int f \right| \leqslant C \quad (n=1,2,3,\dots) \quad \text{a.e. } x \in \mathbb{T}^d.$$

Thus a set S is a BRS if and only if  $f = \chi_S$  is a bounded remainder function.

Bounded remainder functions have been studied by various authors. For example, Oren [23, Theorem A] characterized the piecewise constant functions of bounded remainder in dimension one. Other results may be found in [30] and the references therein.

The case when f is a  $\mathbb{Z}$ -valued function is basically covered by the theory of bounded remainder sets. Indeed, for such f there exists a bounded remainder set S such that

$$f(x) - \int f = \chi_S(x) - \operatorname{mes} S,$$

and if f is Riemann integrable then S may be chosen to be a Riemann measurable set.

On the other hand, some of the basic results on bounded remainder sets extend, with essentially the same proofs, to general functions of bounded remainder. In particular, this is so for the equivalence of the bounded remainder property and the existence of a bounded transfer function. Namely, f is a bounded remainder function if and only if there exists a bounded, measurable function g on  $\mathbb{T}^d$  satisfying the cohomological equation

$$f(x) - \int f = g(x) - g(x - \alpha)$$
 a.e.

By a classical theorem of Gottschalk and Hedlund [8, Theorem 14.11] if a bounded remainder function f is continuous, then it admits a continuous transfer function g. What about the analog of Theorem 6? That is, if f is a Riemann integrable function of bounded remainder, does it have a Riemann integrable transfer function? See [30, Theorem 1] where such a result is proved for the class of piecewise continuous functions in dimension one.

## References

- <span id="page-37-8"></span>[1] U. Bolle, On multiple tiles in  $E^2$ , Intuitive geometry. Proceedings of the 3rd international conference held in Szeged, Hungary, from 2 to 7 September, 1991, Amsterdam: North-Holland; Budapest: János Bolyai Mathematical Society, 1994, pp. 39–43.
- <span id="page-37-11"></span><span id="page-37-5"></span>[2] V. Boltianski, Hilbert's third problem, Wiley, 1978.
- <span id="page-37-10"></span>[3] J. W. S. Cassels, An Introduction to the Geometry of Numbers, Springer, 1997.
- [4] C. De Concini and C. Procesi, *Topics in hyperplane arrangements, polytopes and box-splines*, New York, NY: Springer, 2011.
- <span id="page-37-3"></span><span id="page-37-0"></span>[5] P. Erdős, Problems and results on Diophantine approximations, Compos. Math. 16 (1964), 52–65.
- <span id="page-37-1"></span>[6] S. Ferenczi, Bounded remainder sets, Acta Arith. 61 (1992), no. 4, 319–326.
- [7] H. Furstenberg, H. Keynes, and L. Shapiro, Prime flows in topological dynamics, Isr. J. Math. 14 (1973), 26–38.
- <span id="page-37-14"></span>[8] W.H. Gottschalk and G.A. Hedlund, *Topological dynamics*, (Colloquium Publications of the American Mathematical Society (AMS). Vol. 36.) Providence, R.I.: American Mathematical Society (AMS). VIII, 151 p., 1955.
- <span id="page-37-12"></span><span id="page-37-9"></span>[9] P. Griffiths and J. Harris, Principles of algebraic geometry, Wiley, New York, 1978.
- [10] H. Hadwiger, Translationsinvariante, additive und schwachstetige Polyederfunktionale, Arch. Math. 3 (1952), 387–394 (German).
- <span id="page-37-13"></span>[11] H. Hadwiger, Vorlesungen über Inhalt, Oberfläche und Isoperimetrie, Die Grundlehren der Mathematischen Wissenschaften. 93. Berlin- Göttingen-Heidelberg: Springer-Verlag XIII, 312 S., 1957.
- <span id="page-37-6"></span>[12] H. Hadwiger, Translative Zerlegungsgleichheit der Polyeder des gewöhnlichen Raumes, J. Reine Angew. Math. 233 (1968), 200–212 (German).
- <span id="page-37-7"></span>[13] H. Hadwiger and P. Glur, Zerlegungsgleichheit ebener Polygone, Elem. Math. 6 (1951), 97–106 (German).
- <span id="page-37-2"></span>[14] G. Halász, Remarks on the remainder in Birkhoff's ergodic theorem, Acta Math. Acad. Sci. Hung. 28 (1976), 389–395.
- <span id="page-37-4"></span>[15] S. Hartman, Collog. Math. 1 (1947), 239–240 (French).

- <span id="page-38-11"></span>[16] A. Haynes and H. Koivusalo, Constructing bounded remainder sets and cut-and-project sets which are bounded distance to lattices, (2014), arXiv:1402.2125.
- <span id="page-38-0"></span>[17] E. Hecke, Über analytische Funktionen und die Verteilung von Zahlen mod. eins, Abh. Math. Semin. Univ. Hamb. 1 (1921), 54–76 (German).
- <span id="page-38-14"></span>[18] B. Jessen, Zur Algebra der Polytope, Nachr. Akad. Wiss. Gttingen Math.-Phys. Kl. II (1972), 47–53 (German).
- <span id="page-38-16"></span><span id="page-38-3"></span>[19] B. Jessen and A. Thorup, The algebra of polytopes in affine spaces, Math. Scand. 43 (1978), 211–240.
- [20] H. Kesten, On a conjecture of Erdős and Szüsz related to uniform distribution mod 1, Acta Arith. 12 (1966), 193–212.
- <span id="page-38-20"></span><span id="page-38-10"></span>[21] P. Liardet, Regularities of distribution, Compos. Math. 61 (1987), 267–293.
- <span id="page-38-7"></span>[22] P. Mürner, Translative Zerlegungsgleichheit von Polytopen, Arch. Math. 29 (1977), 218–224 (German).
- <span id="page-38-1"></span>[23] I. Oren, Admissible functions with multiple discontinuities, Isr. J. Math. 42 (1982), 353–360.
- [24] A. Ostrowski, Mathematische Miszellen IX: Notiz zur Theorie der Diophantischen Approximationen, Jahresber. Dtsch. Math.-Ver. 36 (1927), 178–180 (German).
- <span id="page-38-2"></span>[25] \_\_\_\_\_\_, Mathematische Miszellen. XVI: Zur Theorie der linearen diophantischen Approximationen, Jahresber. Dtsch. Math.-Ver. **39** (1930), 34–46 (German).
- <span id="page-38-6"></span>[26] K. Petersen, On a series of cosecants related to a problem in ergodic theory, Compos. Math. 26 (1973), 313–317.
- <span id="page-38-9"></span><span id="page-38-8"></span>[27] G. Rauzy, Nombres algébriques et substitutions, Bull. Soc. Math. Fr. 110 (1982), 147–178 (French).
- [28] G. Rauzy, *Ensembles à restes bornés*, Sémin. Théor. Nombres, Univ. Bordeaux I 1983-1984, Exp. No.24, 12 p., 1984 (French).
- <span id="page-38-17"></span>[29] C.-H. Sah, *Hilbert's third problem: scissors congruence*, Research Notes in Mathematics. 33. San Francisco, London, Melbourne: Pitman Advanced Publishing Program. X, 188 p., 1979.
- <span id="page-38-21"></span><span id="page-38-19"></span>[30] J. Schoissengeier, Regularity of distribution of  $(n\alpha)$ -sequences, Acta Arith. 133 (2008), no. 2, 127–157.
- <span id="page-38-12"></span>[31] G. C. Shephard, Combinatorial properties of associated zonotopes, Can. J. Math. 26 (1974), 302–321.
- [32] A. V. Shutov, On a family of two-dimensional bounded remainder sets, Chebyshevskii Sb. 12 (2011), no. 4(40), 264–271 (Russian).
- <span id="page-38-15"></span>[33] J.-P. Sydler, Conditions nécessaires et suffisantes pour l'équivalence des polyèdres de l'espace euclidien à trois dimensions, Comment. Math. Helv. 40 (1965), 43–80 (French).
- <span id="page-38-4"></span>[34] P. Szüsz, Über die Verteilung der Vielfachen einer komplexen Zahl nach dem Modul des Einheitsquadrats, Acta Math. Acad. Sci. Hungar. 5 (1954), 35–39 (German).
- <span id="page-38-13"></span><span id="page-38-5"></span>[35] P. Szüsz, Lösung eines Problems von Herrn Hartman, Stud. Math. 15 (1955), 43–55 (German).
- <span id="page-38-18"></span>36 V. G. Zhuravlev, Bounded remainder polyhedra, Proc. Steklov Inst. Math. 280 (2013), 71–90.
- [37] G. M. Ziegler, Lectures on polytopes, Berlin: Springer-Verlag, 1995.

DEPARTMENT OF MATHEMATICAL SCIENCES, NORWEGIAN UNIVERSITY OF SCIENCE AND TECHNOLOGY (NTNU), NO-7491 TRONDHEIM, NORWAY.

E-mail address: sigrid.grepstad@math.ntnu.no

DEPARTMENT OF MATHEMATICS, BAR-ILAN UNIVERSITY, RAMAT-GAN 52900, ISRAEL.

E-mail address: levnir@math.biu.ac.il