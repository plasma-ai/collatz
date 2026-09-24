# Wildness of iteration of certain residue-class-wise affine mappings

Stefan Kohl

*Institut für Geometrie und Topologie, Universität Stuttgart, 70550 Stuttgart, Germany*

Received 15 February 2006; accepted 3 August 2006

Available online 17 October 2006

---

## Abstract

A mapping  $f : \mathbb{Z} \rightarrow \mathbb{Z}$  is called *residue-class-wise affine* if there is a positive integer  $m$  such that  $f$  is affine on residue classes (mod  $m$ ). The smallest such  $m$  is called the *modulus* of  $f$ . In this article it is shown that if the mapping  $f$  is surjective but not injective, then the set of moduli of its powers is not bounded. Further it is shown by giving examples that the three other combinations of (non-)surjectivity and (non-)injectivity do not permit a conclusion on whether the set of moduli of powers of a mapping is bounded or not.

© 2006 Elsevier Inc. All rights reserved.

MSC: 11B99; 54H99

Keywords:  $3n + 1$  Conjecture; Residue-class-wise affine mapping; Wildness criterion; Furstenberg topology

---

## 1. Introduction

The following conjecture has been made by Lothar Collatz in the 1930s:

### 1.1. $3n + 1$ Conjecture. Iterated application of the mapping

$$T : \mathbb{Z} \rightarrow \mathbb{Z}, \quad n \mapsto \begin{cases} \frac{n}{2} & \text{if } n \text{ even,} \\ \frac{3n+1}{2} & \text{if } n \text{ odd} \end{cases}$$

---

*E-mail address:* [kohl@mathematik.uni-stuttgart.de](mailto:kohl@mathematik.uni-stuttgart.de).

to any positive integer yields 1 after a finite number of steps. In short this means that for all  $n \in \mathbb{N}$ , there exists  $k \in \mathbb{N}_0$  such that  $T^{(k)}(n) = 1$ .

This conjecture is still open today. See [7] for a survey article and [8] for an annotated bibliography.

Together with the fact that there is no  $k \in \mathbb{N}$  such that  $T^{(k)}$  maps all positive integers to smaller ones, a reason for the difficulty of this problem is that there is no upper bound on the number of different affine partial mappings of powers  $T^{(k)}$  of the Collatz mapping  $T$ .

The mapping  $T$  is surjective, but not injective. We ask whether in fact all surjective, but not injective mappings which are ‘similar to  $T$ ’ share the last-mentioned property. Further we ask how the situation looks like for the three other combinations of (non-)surjectivity and (non-)injectivity.

**1.2. Definition.** We call a mapping  $f : \mathbb{Z} \rightarrow \mathbb{Z}$  *residue-class-wise affine* if there is a positive integer  $m$  such that the restrictions of  $f$  to the residue classes  $r(m) \in \mathbb{Z}/m\mathbb{Z}$  are all affine. This means that for any residue class  $r(m)$  there are coefficients  $a_{r(m)}, b_{r(m)}, c_{r(m)} \in \mathbb{Z}$  such that the restriction of the mapping  $f$  to the set  $r(m) = \{r + km \mid k \in \mathbb{Z}\}$  is given by

$$f|_{r(m)} : r(m) \rightarrow \mathbb{Z}, \quad n \mapsto \frac{a_{r(m)} \cdot n + b_{r(m)}}{c_{r(m)}}.$$

We call the smallest possible  $m$  the *modulus* of  $f$ , written  $\text{Mod}(f)$ . To ensure uniqueness of the coefficients, we assume that  $\gcd(a_{r(m)}, b_{r(m)}, c_{r(m)}) = 1$  and that  $c_{r(m)} > 0$ . We define the *multiplier* of  $f$  by the least common multiple of the coefficients  $a_{r(m)}$ , and use the notation  $\text{Mult}(f)$ . Similarly, we define the *divisor* of  $f$  by the least common multiple of the coefficients  $c_{r(m)}$ , and use the notation  $\text{Div}(f)$ .

Now we can give a formal definition of the property mentioned above:

**1.3. Definition.** Let  $f : \mathbb{Z} \rightarrow \mathbb{Z}$  be a residue-class-wise affine mapping. We call  $f$  *tame* if the set  $\{\text{Mod}(f^{(k)}) \mid k \in \mathbb{N}\}$  is bounded, and *wild* otherwise.

**1.4. Example.** For the Collatz mapping we have  $\text{Mod}(T) = 2$ ,  $\text{Mult}(T) = 3$  and  $\text{Div}(T) = 2$ . The Collatz mapping is surjective. However it is not injective—the preimage of  $n \in 2(3)$  under  $T$  is  $\{2n, (2n - 1)/3\}$ . For any  $k \in \mathbb{N}$  we have  $\text{Mod}(T^{(k)}) = 2^k$ . Therefore the mapping  $T$  is wild. Another mapping which is also surjective but not injective is

$$T_1 : \mathbb{Z} \rightarrow \mathbb{Z}, \quad n \mapsto \begin{cases} \frac{n}{2} & \text{if } n \text{ even,} \\ \frac{n+1}{2} & \text{if } n \text{ odd.} \end{cases}$$

There we have  $\text{Mod}(T_1) = \text{Div}(T_1) = 2$  and  $\text{Mult}(T_1) = 1$ , and the preimage of an integer  $n$  under  $T_1$  is  $\{2n, 2n - 1\}$ .

The main result of this article is that a residue-class-wise affine mapping which is surjective but not injective is always wild. Further it is shown by giving counterexamples that no such conclusion can be made if the mapping is either bijective or not surjective.

Surjectivity and injectivity are easily computable properties of residue-class-wise affine mappings. A couple of necessary and sufficient conditions can be found in [9]. Straightforward tests involve only computing images of residue classes under affine mappings, checking whether a given finite set of residue classes entirely covers the set of integers and checking whether two given residue classes intersect nontrivially (Chinese Remainder Theorem).

Detailed background on the subject is given in [6]. That thesis is mainly about residue-class-wise affine *groups*. These are permutation groups whose elements are bijective residue-class-wise affine mappings. However, apart from this also some further criteria are derived for deciding whether a given residue-class-wise affine mapping is tame or wild.

There is an article [11] by G. Venturini which certainly should be mentioned in this context. This article studies the iteration of residue-class-wise affine mappings. It is mainly concerned with classifying ergodic sets of such mappings which are unions of finitely many residue classes. It discusses a considerable number of examples.

Investigating residue-class-wise affine mappings and groups by means of computation is feasible—see the package RCWA [5] for the computer algebra system GAP [2]. Both [6] and the manual of [5] discuss numerous examples.

## 2. Surjective and non-injective means wild

In the sequel it will be convenient to regard  $\mathbb{Z}$  as a topological space with the following topology:

**2.1. Definition.** The *Furstenberg topology* on  $\mathbb{Z}$  (cp. [1], and see also [4] and [10]) is the topology which is induced by taking the set of residue classes  $(\text{mod } m)$  for all integers  $m \geq 1$  as a basis.

We need a notion of density for open and closed subsets of  $\mathbb{Z}$ :

**2.2. Definition.** Given a residue class  $r(m) \subseteq \mathbb{Z}$ , let  $\mu(r(m)) := 1/m$ . Given a subset  $S \subseteq \mathbb{Z}$ , let  $\mu(\mathbb{Z} \setminus S) := 1 - \mu(S)$ , and given two subsets  $S_1, S_2 \subseteq \mathbb{Z}$  let  $\mu(S_1 \cup S_2) := \mu(S_1) + \mu(S_2) - \mu(S_1 \cap S_2)$ . We call  $\mu(S)$  the *natural density* of  $S$ .

This notion of density complies in a natural way with the generally used definition of the natural density of a set of integers.

We need a basic lemma on the density of images and preimages of open sets under residue-class-wise affine mappings:

**2.3. Lemma.** *Let  $S \subseteq \mathbb{Z}$  be an open set in the Furstenberg topology. Further let  $\alpha \in \text{Aff}(\mathbb{Q}) : n \mapsto (an + b)/c$ , and let  $f$  be a residue-class-wise affine mapping. Then the following hold:*

1. (1)  $\alpha(S) \subseteq \mathbb{Z} \implies \mu(\alpha(S)) = \mu(S) \cdot |c/a|$ .
2. (2)  $\mu(f(S)) \leq \mu(S) \cdot \text{Div}(f)$ .

**Proof.** By definition the set of residue classes is a basis of our topology on  $\mathbb{Z}$ . Consequently there is a partition  $\mathcal{P}$  of the open set  $S$  into residue classes.

1. (1) This holds since provided that it is a subset of  $\mathbb{Z}$ , the image of a residue class  $r(m) \in \mathcal{P}$  under  $\alpha$  is a residue class with modulus  $am/c$ .

(2) This assertion follows from (1), applied to the affine partial mappings of  $f$  and the intersections of  $S$  with their sources. Images under constant mappings have natural density 0, thus can be ignored in this context.  $\square$ 

We need a term which denotes the sum of the densities of the images of the affine partial mappings of a residue-class-wise affine mapping:

**2.4. Definition.** Let  $f$  be a residue-class-wise affine mapping, and let  $m$  be its modulus. Further assume that the restrictions of  $f$  to the residue classes  $r(m) \in \mathbb{Z}/m\mathbb{Z}$  are given by  $n \mapsto (a_{r(m)}n + b_{r(m)})/c_{r(m)}$ . Then we define the *image density*  $\mu_{\text{img}}(f)$  of  $f$  by

$$\mu_{\text{img}}(f) := \sum_{r(m) \in \mathbb{Z}/m\mathbb{Z}} \mu(f(r(m))).$$

If  $\text{Mult}(f) \neq 0$ , as a consequence of Lemma 2.3, Assertion (1) we have  $\mu_{\text{img}}(f) = \sum_{r(m) \in \mathbb{Z}/m\mathbb{Z}} c_{r(m)}/(a_{r(m)} \cdot m)$ . From this we immediately read off that the image density of a residue-class-wise affine mapping with given multiplier and divisor can neither be arbitrary large nor arbitrary small, and that the denominator of the fraction is bounded as well:

**2.5. Lemma.** Given a residue-class-wise affine mapping  $f$  with  $\text{Mult}(f) \neq 0$ , it holds  $1/\text{Mult}(f) \leq \mu_{\text{img}}(f) \leq \text{Div}(f)$  and  $\text{Mod}(f) \cdot \text{Mult}(f) \cdot \mu_{\text{img}}(f) \in \mathbb{N}_0$ .

Stronger assertions hold under the assumption that the corresponding mapping is injective, surjective or even bijective:

**2.6. Lemma.** Given a residue-class-wise affine mapping  $f$ , the following hold:

- (1)  $f$  is injective  $\Rightarrow \mu_{\text{img}}(f) \leq 1$ .
- (2)  $f$  is surjective  $\Rightarrow \mu_{\text{img}}(f) \geq 1$ .
- (3)  $f$  is bijective  $\Rightarrow \mu_{\text{img}}(f) = 1$ .

In Assertion (1) and (2) equality holds for a mapping without constant affine partial mappings if and only if it is bijective.

**Proof.** The assertions follow from the additivity of the density function and from the setting  $\mu(\mathbb{Z}) := 1$ .  $\square$ 

We make use of the following property of non-injective residue-class-wise affine mappings:

**2.7. Lemma.** Assume that  $f$  is a non-injective residue-class-wise affine mapping and that there is no residue class on which  $f$  is constant. Then there is a residue class  $r_0(m_0)$  and two disjoint residue classes  $r_1(m_1)$  and  $r_2(m_2)$  of  $\mathbb{Z}$  such that  $r_0(m_0) = f(r_1(m_1)) = f(r_2(m_2))$ .

**Proof.** Let  $m$  be the modulus of  $f$ . Since  $f$  is not injective, there are two residue classes  $\tilde{r}_1(m)$  and  $\tilde{r}_2(m)$  whose images under  $f$  are not disjoint. Since we have required that  $f$  is not constant on any residue class,  $f(\tilde{r}_1(m))$  and  $f(\tilde{r}_2(m))$  are residue classes as well. Therefore  $r_0(m_0) := f(\tilde{r}_1(m)) \cap f(\tilde{r}_2(m))$  is also a residue class. The preimages  $r_1(m_1)$  and  $r_2(m_2)$  of  $r_0(m_0)$  under

the affine mappings  $f|_{\tilde{r}_1(m)}$  resp.  $f|_{\tilde{r}_2(m)}$  are residue classes, too. They are disjoint since they are subsets of distinct residue classes (mod  $m$ ).  $\square$ 

Multiplying by a surjective, but not injective mapping increases the image density:

**2.8. Lemma.** *Let  $f$  and  $g$  be surjective residue-class-wise affine mappings without constant affine partial mappings, and assume that  $f$  is not injective. Then  $\mu_{\text{img}}(f \cdot g) > \mu_{\text{img}}(g)$ .*

**Proof.** By Lemma 2.7, there are a residue class  $r_0(m_0)$  and two disjoint residue classes  $r_1(m_1)$  and  $r_2(m_2)$  such that  $f(r_1(m_1)) = f(r_2(m_2)) = r_0(m_0)$ . Let  $m_g := \text{Mod}(g)$ . Then the residue classes  $r_0(m_g)$  and  $r_0(m_0)$  intersect nontrivially. Let  $r_0(m)$  be their intersection. Due to the surjectivity of  $f$  we have  $\mu_{\text{img}}(f \cdot g) \geq \mu_{\text{img}}(g) + \mu(g(r_0(m))) > \mu_{\text{img}}(g)$ , which had to be shown.  $\square$ 

Now we can prove the validity of our criterion:

**2.9. Theorem.** *Let  $f$  be a residue-class-wise affine mapping. If  $f$  is surjective but not injective, then  $f$  is wild.*

**Proof.** Assume that  $f$  is tame. Let  $m := \text{lcm}_{k \in \mathbb{N}} \text{Mod}(f^{(k)})$ . Then the restrictions  $f^{(k)}|_{r(m)}$  ( $k \in \mathbb{N}$ ) of powers of  $f$  to residue classes (mod  $m$ ) are affine. The images of the residue classes  $r(m)$  under the mappings  $f^{(k)}$  are either single residue classes as well, or (caused by constant affine partial mappings) sets of cardinality 1. We have to distinguish two different cases:

1. (1) The mapping  $f$  has a constant partial mapping  $f|_{r_1(m)} \equiv n$ . In this case, due to the surjectivity of the mapping  $f$  and the choice of  $m$  there is an infinite sequence  $r_2(m), r_3(m), r_4(m), \dots$  of pairwise distinct residue classes (mod  $m$ ) such that  $\forall k \in \mathbb{N} f^{(k)}|_{r_k(m)} \equiv n$ . Since there are only finitely many residue classes (mod  $m$ ), this yields a contradiction.
2. (2) The mapping  $f$  does not have a constant partial mapping. In this case, we know from Lemma 2.8 that  $\forall k \in \mathbb{N} \mu_{\text{img}}(f^{(k+1)}) > \mu_{\text{img}}(f^{(k)})$ . By Lemma 2.5,  $\text{Div}(f^{(k)})$  is an upper bound on  $\mu_{\text{img}}(f^{(k)})$ . Since the divisor of a residue-class-wise affine mapping divides its modulus, we have  $\text{Div}(f^{(k)}) \leq m$ . Using the ‘denominator bound’ from Lemma 2.5, we conclude that the sequence  $(\text{Mult}(f^{(k)}))_{k \in \mathbb{N}}$  is not bounded.

Let  $d := m + 2$ . We can choose  $k_0 \in \mathbb{N}$  and  $r_1(m) \in \mathbb{Z}/m\mathbb{Z}$  such that  $\mu(f^{(k_0)}(r_1(m))) < 1/m^d$ . By choice of  $m$ , the set  $f^{(k_0)}(r_1(m)) =: r_0(\tilde{m})$  is a residue class as well. Since the divisor of a residue-class-wise affine mapping divides its modulus, we can conclude from Lemma 2.3, Assertion (2) that  $\forall k \in \mathbb{N} \mu(f^{(k)}(r_0(\tilde{m}))) < 1/m^{d-1}$ . Using the method described below, we show that there is an exponent  $e \in \mathbb{N}$  such that for any  $k \in \mathbb{N}$  and any  $r(m) \in \mathbb{Z}/m\mathbb{Z}$  the equation

$$\mu(f^{(e+k)}(r(m))) < \frac{1}{m} \quad (1)$$

Table 1

|                               | Tame                                                                                                 | Wild                                                                                                                                                                                      |
|-------------------------------|------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| not injective, not surjective | $n \mapsto \begin{cases} 2n & \text{if } n \in 0(2), \\ 2n + 2 & \text{if } n \in 1(2). \end{cases}$ | $n \mapsto \begin{cases} \frac{3n}{2} & \text{if } n \in 0(2), \\ 2n + 2 & \text{if } n \in 1(2). \end{cases}$                                                                            |
| injective, not surjective     | $n \mapsto 2n.$                                                                                      | $n \mapsto \begin{cases} \frac{3n}{2} & \text{if } n \in 0(2), \\ 3n + 2 & \text{if } n \in 1(2). \end{cases}$                                                                            |
| not injective, surjective     | Does not exist, by Theorem 2.9.                                                                      | $n \mapsto \begin{cases} \frac{n}{2} & \text{if } n \in 0(2), \\ \frac{3n+1}{2} & \text{if } n \in 1(2). \end{cases}$ (cp. Conjecture 1.1).                                               |
| bijective                     | $n \mapsto n + 1.$                                                                                   | $n \mapsto \begin{cases} \frac{2n}{3} & \text{if } n \in 0(3), \\ \frac{4n-1}{3} & \text{if } n \in 1(3), \text{ (cp. [3,7,12]).} \\ \frac{4n+1}{3} & \text{if } n \in 2(3). \end{cases}$ |

- (1) Put  $i := 2$ .
- (2) Since the mapping  $f^{(k_0)}$  is surjective, there is an  $r_i(m) \in \mathbb{Z}/m\mathbb{Z}$  such that  $\mu(f^{(k_0)}(r_i(m)) \cap r_{i-1}(m)) \geq 1/m^2$ . According to the choice of  $m$ , for any  $k \in \mathbb{N}_0$  the mappings  $f^{((i-1)k_0+k)}|_{f^{(k_0)}(r_i(m))}$  and  $f^{((i-1)k_0+k)}|_{r_{i-1}(m)}$  are affine and differ at most by their sources. Hence using this inequality one can conclude inductively that

$$\mu(f^{(ik_0)}(r_i(m))) \leq m^{i-1} \cdot \mu(f^{(k_0)}(r_1(m))) < 1/m^{d-(i-1)}$$

and that  $\mu(f^{(ik_0+k)}(r_i(m))) < 1/m^{d-i}$ . Thus in particular for  $i \leq m$  no image of  $f^{(ik_0)}(r_i(m))$  under a power of  $f$  can have an intersection of density  $\geq 1/m^2$  with any residue class  $r_7(m)$ .

- (3) If  $i < m$ , put  $i := i + 1$  and continue with step (2), otherwise done. Due to the last sentence of the description of step (2), the  $m$  residue classes  $r_i(m) \in \mathbb{Z}/m\mathbb{Z}$  which we get this way are pairwise distinct. Hence Inequality (1) holds for  $e := m \cdot k_0$ . This is a contradiction to the assumption that  $f$  is surjective.  $\square$

Three of the four possible combinations of (non-)injectivity and (non-)surjectivity do not permit a conclusion on whether the respective residue-class-wise affine mapping is tame or wild (see Table 1).

**References**

- [1] H. Furstenberg, On the infinitude of primes, *Amer. Math. Monthly* 62 (1955) 353.
- [2] The GAP Group, GAP—Groups, Algorithms, and Programming, version 4.4.7, 2006, <http://www.gap-system.org>.
- [3] T.P. Keller, Finite cycles of certain periodically linear permutations, *Missouri J. Math. Sci.* 11 (3) (1999) 152–157.
- [4] J. Knopfmacher, S. Porubsky, Topologies related to arithmetical properties of integral domains, *Expo. Math.* 15 (2) (1997) 131–148.
- [5] S. Kohl, RCWA—Residue Class-Wise Affine Groups, 2005, GAP package. <http://www.gap-system.org/Packages/rcwa.html>.
- [6] S. Kohl, Restklassenweise affine Gruppen, *Dissertation*, Universität Stuttgart, 2005.
- [7] J.C. Lagarias, The  $3x + 1$  problem and its generalizations, *Amer. Math. Monthly* 92 (1985) 1–23.
- [8] J.C. Lagarias, The  $3x + 1$  problem: An annotated bibliography, 2006. <http://arxiv.org/abs/math.NT/0309224>.
- [9] D. Levy, Injectivity and surjectivity of Collatz functions, *Discrete Math.* 285 (2004) 190–199.
- [10] S. Porubsky, Arithmetically related ideal topologies and the infinitude of primes, *Quaest. Math.* 24 (3) (2001) 373–391.

- [11] G. Venturini, Iterates of number-theoretic functions with periodic rational coefficients (generalization of the  $3x + 1$  problem), *Stud. Appl. Math.* **86** (3) (1992) 185–218.
- [12] G.J. Wirsching, The dynamical system on the natural numbers generated by the  $3n + 1$  function, *Habilitationsschrift, Katholische Universität Eichstätt*, 1996.