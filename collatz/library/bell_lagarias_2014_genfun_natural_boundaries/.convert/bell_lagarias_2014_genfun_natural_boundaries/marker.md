# 3x + 1 INVERSE ORBIT GENERATING FUNCTIONS ALMOST ALWAYS HAVE NATURAL BOUNDARIES

#### JASON P. BELL AND JEFFREY C. LAGARIAS

ABSTRACT. The 3x+k function  $T_k(n)$  sends n to (3n+k)/2 resp. n/2, according as n is odd, resp. even, where  $k\equiv \pm 1\pmod 6$ . The map  $T_k(\cdot)$  sends integers to integers, and for  $m\geq 1$  let  $n\to m$  mean that m is in the forward orbit of n under iteration of  $T_k(\cdot)$ . We consider the generating functions  $f_{k,m}(z)=\sum_{n>0,n\to m}z^n$ , which are holomorphic in the unit disk. We give sufficient conditions on (k,m) for the functions  $f_{k,m}(z)$  have the unit circle  $\{|z|=1\}$  as a natural boundary to analytic continuation. For the 3x+1 function these conditions hold for all  $m\geq 1$  to show that  $f_{1,m}(z)$  has the unit circle as a natural boundary except possibly for m=1,2,4 and 8. The 3x+1 Conjecture is equivalent to the assertion that  $f_{1,m}(z)$  is a rational function of z for the remaining values m=1,2,4,8.

#### 1. Introduction

The 3x + 1 function is given by

$$T(n) = T_1(n) := \begin{cases} \frac{3n+1}{2} & \text{if } n \text{ is odd,} \\ \frac{n}{2} & \text{if } n \text{ is even.} \end{cases}$$
 (1.1)

The 3x+1 problem (or Collatz problem) concerns the behavior of this map under iteration, restricted to the domain of positive integers  $\mathbb{N}^+$ . This domain is invariant under iteration, and it contains the periodic orbit  $\{1,2\}$  of T, which is the only periodic orbit known on  $\mathbb{N}^+$  at present. The 3x+1 Conjecture (or Collatz Conjecture) asserts that every positive integer under iteration enters this periodic orbit. The 3x+1 conjecture appears to be intractable at present, see for example [13, 19] and for recent viewpoints [15] and [8].

The 3x - 1 function is given by

$$T_{-1}(n) := \begin{cases} \frac{3n-1}{2} & \text{if } n \text{ is odd;} \\ \frac{n}{2} & \text{if } n \text{ is even.} \end{cases}$$
 (1.2)

It satisfies  $T_{-1}(n) = -T_1(-n)$ . There is an analogous 3x - 1 problem concerning its behavior under iteration on the positive integers  $\mathbb{N}^+$ , which has recently been studied by Berg and Opfer [5]. This function has three known periodic orbits on  $\mathbb{N}^+$ , which are

$$\{1\}, \{5,7,10\} \text{ and } \{17,25,37,55,82,41,61,91,136,68,34\}.$$

The 3x - 1 Conjecture asserts that every integer  $m \ge 1$  under iteration by  $T_{-1}$  eventually enters one of these three periodic orbits. This conjecture also appears intractable at present.

Date: August 22, 2014, v4.3.

<sup>2010</sup> Mathematics Subject Classification. Primary 30B40; Secondary 11B83, 11K31, 26A18, 30B10, 37A45.

The research of the second author was partially supported by NSF Grants DMS-1101373 and DMS-1401224.

More generally one may consider iteration of the 3x + k function, where  $k \equiv \pm 1 \pmod{6}$ , given by

$$T_k(n) := \begin{cases} \frac{3n+k}{2} & \text{if } n \text{ is odd;} \\ \frac{n}{2} & \text{if } n \text{ is even.} \end{cases}$$
 (1.3)

The 3x + k functions were studied in [14], in connection with rational cycles for the 3x + 1 function. Those periodic orbits of the  $3x \pm k$  function restricted to the domain of all integers n having (n, k) = 1 are known to correspond to those rational cycles for the 3x + 1 problem whose members each have denominator k, when written in lowest terms.

We let  $T^{\circ j}(m)$  denote the j-th iterate of a map  $T: \mathbb{Z} \to \mathbb{Z}$ , and denote the forward orbit of m by

$$\mathcal{O}_k^+(m):=\{n:\ n=T_k^{\circ j}(m)\ \text{for some}\ j\geq 0\}.$$

In terms of forward orbits the 3x + 1 Conjecture asserts that  $1 \in \mathcal{O}^+(m)$  for each integer  $m \ge 1$ . Additionally we define the *backward orbit* (or *inverse orbit*) of m by

$$\mathcal{O}_k^-(m) := \{ n : T_k^{\circ j}(n) := m, \text{ for some } j \ge 0 \}.$$

The set  $\mathcal{O}_K^-(m)$  comprises the forward orbit of m under the (multivalued) inverse map

$$T^{\circ -1}(n) = T_1^{\circ -1}(n) := \begin{cases} \{2n\} & \text{if } n \equiv 0, 1 \pmod{3}; \\ \{2n, \frac{2n-1}{3}\} & \text{if } n \equiv 2 \pmod{3}. \end{cases}$$
 (1.4)

The 3x+1 Conjecture formulated in terms of backwards orbits asserts that  $\mathcal{O}_1^-(1) = \mathbb{N}^+$ , where  $\mathbb{N}^+$  denotes the set of positive integers.

The main objects of study of this paper are the backward orbit generating functions

<span id="page-1-0"></span>
$$f_{k,m}(z) := \sum_{n \in \mathcal{O}_k^-(m) \cap \mathbb{N}^+} z^n, \tag{1.5}$$

with  $k \equiv \pm 1 \pmod{6}$  and  $m \in \mathbb{Z}$ . The functions  $f_{k,m}(z)$  are analytic functions of z in the open unit disk  $\{z \in \mathbb{C} : |z| < 1\}$ , and we consider the problem of when these generating functions are analytically continuable to larger domains in the complex plane.

Our main result, Theorem 1.1 below, formulates conditions characterizing for the 3x+k problem when the generating function of a finite union of backwards orbits is a rational function of z. There is a known dichotomy for analytic continuation of a class of functions including the type above: they either have the unit circle as a natural boundary to analytic continuation or else are rational functions (the Pólya-Carlson theorem). Using this dichotomy we deduce that for each  $k \in \mathbb{Z}$  with (k,6)=1 and for almost all  $m \geq 1$  the functions  $f_{k,m}(z)$  have the unit circle  $\{|z|=1\}$  as a natural boundary to analytic continuation.

The functions  $f_{k,m}(z)$  encode data on the orbit intersected with the positive integers. However with the proper choice two such functions one can cover the orbit on the negative integers as well. To see this, we first note that the 3x + k function and the 3x - k function are conjugate under the involution  $J: \mathbb{Z} \to \mathbb{Z}$  with J(x) = -x, i.e.

$$T_k \circ J = J \circ T_{-k}$$

an operation which exchanges positive and negative integers. Consequently the behavior of the function  $T_k$  restricted to the negative integers exactly matches that of  $T_{-k}$  restricted to the positive

integers, with the latter encoded by the generating function above. Thus the two generating functions  $f_{k,m}(z)$  and  $f_{-k,-m}(z)$  between them give full information for the inverse orbit  $\mathcal{O}_k^{-1}(m)$  on  $\mathbb{Z}$ .

For the special case  $k=\pm 1$  corresponding to the 3x+1 function and the 3x-1 function respectively, the positive integers  $\mathbb{N}^+$  and negative integers  $\mathbb{N}^-=-\mathbb{N}^+$  are each bi-invariant sets for  $T_k$ ; i.e., they are closed under forward and backward iteration. The conjugacy function J above shows that the 3x-1 function on  $\mathbb{N}^+$  has iterates matching those of the 3x+1 function on the negative integers. In this special case we need only consider  $m\geq 1$ , using  $f_{1,m}(z)$  and  $f_{-1,m}(z)$ . The generating functions  $f_{1,m}(z)=f_{-1,m}(z)\equiv 0$  for all  $m\leq -1$ .

1.1. **Main results.** The results of this paper concern properties of generating functions for the set union of a finite number of backward orbits of the 3x + k map.

We first observe that the backward orbits of a general function  $T: X \to X$  have a trichotomy of possible behaviors: Two distinct such orbits  $\mathcal{O}_T^-(m_1)$  and  $\mathcal{O}_T^-(m_2)$  either are disjoint or have one of them properly contained in the other. These three outcomes correspond to one of:

- (i)  $m_1 \in \mathcal{O}_T^-(m_2);$
- (ii)  $m_2 \in \mathcal{O}_T^-(m_1)$ ;
- (iii) neither (i) nor (ii) holds.

It follows from this trichotomy that for any map T on a countable set X, the set union S of any finite collection of backward orbits can always be partitioned into a set of *disjoint* backward orbits of single elements, whose set union equals that of the whole collection.

Our main result characterizes when a finite union of backwards orbits has generating function that is a rational function.

<span id="page-2-0"></span>**Theorem 1.1.** Consider the 3x + k map  $T_k$  for an integer  $k \equiv \pm 1 \pmod{6}$ . The following two conditions on a set union  $S = \bigcup_{i=1}^{\ell} \mathcal{O}_k^-(m_i)$  of a finite set of backward orbits  $\{\mathcal{O}_k^-(m_i); 1 \leq i \leq \ell\}$  of  $T_k$  are equivalent.

(1) The generating function of S restricted to  $\mathbb{N}^+$ , which is

$$g(z) := \sum_{n \in \mathcal{S} \cap \mathbb{N}^+} z^n,$$

is a rational function of z.

(2) There is a set X of residue classes  $\pmod{|k|}$  and a positive integer  $k_0$  such that the rational function

$$h(z) = \sum_{\substack{n>0\\ n (\bmod |k|) \in X}} z^n = \sum_{\substack{a \in X\\1 \le a \le |k|}} \frac{z^a}{1 - z^{|k|}},$$

has power series coefficients agreeing with g(z) for all  $n \ge k_0$ , so that g(z) - h(z) is a polynomial of degree at most  $k_0 - 1$ . That is, the set of all  $n \ge k_0$  belonging to S contains exactly those  $n \ge k_0$  that belong to the union of the arithmetic progressions  $\pmod{|k|}$  in X.

If the equivalent conditions (1), (2) hold, then the set X of residue classes in (2) is closed under the action of the maps  $r \mapsto 2r$  and  $r \mapsto 3r$  acting on residue classes (mod |k|).

<span id="page-2-1"></span><sup>&</sup>lt;sup>1</sup>For functions  $T_k$  that we consider no orbit contains m = 0 except for the single point orbit  $\{0\}$ .

We prove Theorem 1.1 in Section 3. The proof uses the Skolem-Mahler-Lech Theorem, whose statement we recall in Section 2, together with the trichotomy above. The logical status of this result is interesting: At present we do not know of a single case of a value k and a set union  $\mathcal{S}$  where either of conditions (1) or (2) hold unconditionally. However if the 3x+1 conjecture is true then for k=1 there exist infinitely many examples of finite unions of backward orbits  $\mathcal{S}$  where conditions (1)–(2) hold. See Section 6 for discussion of the case of general  $k\equiv \pm 1\pmod{6}$ .

We deduce from Theorem 1.1 several consequences about backward orbit generating functions having natural boundaries, given in Theorems 1.2 - 1.4 below.

First we consider natural boundaries for the 3x + 1 function.

<span id="page-3-0"></span>**Theorem 1.2.** Consider the 3x+1 map  $T_1$  on the positive integers  $\mathbb{N}^+$ . For the inverse orbit generating functions  $f_{1,m}(z) = \sum_{n \in \mathcal{O}_1^-(m)} z^n$  with starting value  $m \geq 1$  the following hold.

- (1) For each  $m \ge 1$  except possibly m = 1, 2, 4 and 8 the generating function  $f_{1,m}(z)$  has the unit circle  $\{|z| = 1\}$  as a natural boundary to analytic continuation.
- (2) If the 3x + 1 Conjecture is true, then for m = 1, 2, 4 and 8 the generating function  $f_{1,m}(z)$  analytically continues to a rational function of z. If the 3x + 1 Conjecture is false, then each of these four functions has the unit circle  $\{|z| = 1\}$  as a natural boundary to analytic continuation.

Secondly we consider natural boundaries for the 3x - 1 function.

<span id="page-3-2"></span>**Theorem 1.3.** Consider the 3x - 1 map  $T_{-1}$  on the positive integers  $\mathbb{N}^+$ . For every starting value  $m \geq 1$  the backward orbit generating function

$$f_{-1,m}(z) = \sum_{n \in \mathcal{O}_{-1}^{-}(m)} z^n$$

has the unit circle  $\{|z|=1\}$  as a natural boundary to analytic continuation.

This result proves a conjecture of Berg and Opfer [5, Conjecture 2.4], which concerns analytic continuability of the three functions  $\eta_1(z)=f_{-1,1}(z), \eta_2(z)=f_{-1,5}(z)$  and  $\eta_3(z)=f_{-1,17}(z)$ . Theorems 1.2 and 1.3 are proved in Section 4 and make use of the Pólya-Carlson theorem given in Section 2.

Finally, in Section 5 we establish an analogous result for the general case  $k \equiv \pm 1 \pmod{6}$ , which is less specific about exceptional cases.

<span id="page-3-1"></span>**Theorem 1.4.** Consider the 3x + k map  $T_k$  with  $k \equiv \pm 1 \pmod{6}$  on the positive integers  $\mathbb{N}^+$ . Then for all but finitely many starting values  $m \geq 1$  the backward orbit generating function  $f_{k,m}(z)$  has the unit circle  $\{|z| = 1\}$  as a natural boundary to analytic continuation.

Establishing Theorem 1.4 involves two additional difficulties. First, the orbits of  $T_k$  for general k are more complicated than those for  $k=\pm 1$ ; they can have several collections of residue classes (mod |k|) that are forward-and-backward invariant sets for the general 3x+k-function as given in Lemma 5.1. (There is only one such class for  $k=\pm 1$ .) Second, some orbits may simultaneously contain infinitely many positive integers and infinitely negative integers. This latter fact necessitated our definition of orbit generating functions in (1.5) to require intersecting the orbit with the set of positive integers.

1.2. Complexity of backwards orbits in the 3x+1 problem. The 3x+1 Conjecture asserts that the backward orbit  $\mathcal{O}_1^-(1)$  has a simple form. However the simplicity of form of this statement seems to be an illusion that hides the difficulty of the problem. The results above show that most

backward orbits  $\mathcal{O}_1^-(m)$  for variable m have considerable complexity; that is, they cannot have the regular structure required for the backward orbit generating function to be a rational function.

Indeed, the backward orbits of the 3x + k maps for different k appear to have an extremely complicated structure. The complexity of backward orbits was noted already for the 3x-1 problem by Berg and Opfer [5, Figure 1]. They presented numerical data of membership in the three disjoint backward orbits  $\mathcal{O}_{-1}^-(1)$ ,  $\mathcal{O}_{-1}^-(5)$ ,  $\mathcal{O}_{-1}^-(17)$  in blocks of consecutive integers. Each of these three orbits appears experimentally to contain a positive density of integers, and the members of the different backward orbits appear to interlace in a complicated way on these blocks of integers. It would be interesting to formulate and study statistics which measure the amount of intertwining complexity between two disjoint backward orbits of a fixed function  $T_k$ .

1.3. **Effective Computability Issues.** The computational problem of deciding whether, given input data (k,m), the function  $f_{k,m}(z)$  has  $\{|z|=1\}$  as a natural boundary is not known to be effectively computable. There does exist a computational algorithm<sup>2</sup> which, given k as input, if it halts, will list a finite exceptional set  $E_k \subset \mathbb{Z}$  and a proof that for all integers m not in  $E_k$ , the generating function  $f_{k,m}(z)$  has the unit circle as a natural boundary to analytic continuation. This algorithm is described at the end of Section 5. Standard conjectures analogous to the 3x+1 Conjecture would imply that this algorithm will always halt. At present it remains an open problem to prove (or disprove) that this algorithm always halts.

There are two obstacles to proving effective computability for individual inputs (k, m).

- (1) There is no effective algorithm known which when given  $m_1, m_2$  will determine whether the backward orbits of  $m_1$  and  $m_2$  under  $T_k$  are disjoint.
- (2) It is not known whether each bi-invariant component of the 3x + k map contains a finite cycle, although conjecturally this is always the case ([14, Sect. 3.1]).

Each of these obstacles appears to be an intractable problem at present.

1.4. **Contents of paper.** In Section 2 we recall several well known results on the structure of power series with integer coefficients being rational functions or having a natural boundary to analytic continuation. In Section 3 we prove Theorem 1.1; in Section 4 we prove Theorems 1.2 and 1.3, and in Section 5 we prove Theorem 1.4.

In Section 6 we complement Theorem 1.2 by showing that standard conjectures on the iteration of the 3x+k maps imply that there will exist infinitely many cases where a a finite sum of backward orbit generating functions is a rational function.

In the concluding section we describe other known results for different analytic generating functions associated to 3x + k mappings which are (or may sometimes be) rational functions.

#### 2. Preliminary Facts

<span id="page-4-0"></span>The proofs of the paper use several well-known results in analytic function theory.

2.1. **Fabry Gap Theorem.** The following basic result on natural boundaries of analytic functions given by lacunary expansion can be applied to very special cases of backwards orbits above.

<span id="page-4-1"></span><sup>&</sup>lt;sup>2</sup>By an algorithm we mean a procedure which can be programmed on a Turing machine. Such a procedure, however, is not certified to halt on all inputs.

<span id="page-5-0"></span>**Theorem 2.1.** (Fabry Gap Theorem) Let  $f(z) = \sum_{j=0}^{\infty} a_j z^{n_j}$  be a power series a positive finite radius of convergence R, and have gaps between its exponents  $n_j$  in the sense that

$$\lim_{j \to \infty} \frac{n_j}{j} = +\infty.$$

Then the disk  $B_R(0) = \{|z| < R\}$  is a maximal domain of holomorphy for f(z), i.e. the circle |z| = R is a natural boundary to analytic continuation.

The original result of Fabry [12] in 1896 proved this theorem under the weaker assumption that the exponents are lacunary in the sense that there is a constant C > 1 such that  $n_{k+1}/n_k > C$  for all sufficiently large k. The stronger result stated above is due to Faber [11] in 1906, see Remmert [18, p. 256]. There are now much stronger gap theorem results known, showing that if the average gap size tends to infinity then there is a natural boundary, see [18, p. 256].

Theorem 2.1 has an immediate application to the 3x+k problem based on the observation that for any  $k \equiv \pm 1 \pmod{6}$ , the backwards orbit of any  $m \equiv 0 \pmod{3}$  is  $\mathcal{O}_k^{-1}(m) = \{2^k m : k \geq 0\}$ . It follows that for any positive  $m \equiv 0 \pmod{3}$  the generating function of its inverse orbit

$$f_{k,m}(z) = \sum_{n \in \mathcal{O}_k^-(m)} z^n = \sum_{n=0}^{\infty} z^{m2^n}$$

satisfies the hypotheses of the Fabry gap theorem, so has  $\{|z|=1\}$  as a natural boundary.

For the 3x + 1 function  $T_1$  it has been conjectured that for  $m \not\equiv 0 \pmod{3}$  the expected number of inverse iterates below x is asymptotically bounded below by c(m)x for a positive constant, see [?, Conjecture A]. If such a conjecture were true, then the existing gap-type theorems do not apply to infer the existence of a natural boundary to analytic continuation. The main results of this paper are proved without appeal to the Fabry Gap Theorem.

2.2. **Pólya-Carlson Theorem.** The following dichotomy theorem was conjectured by Pólya [16] in 1915, and proved by Carlson [6] in 1921.

**Theorem 2.2.** (Pólya-Carlson Theorem) Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n$  have integer coefficients and have radius of convergence R = 1. Then exactly one of the following holds.

- (i) The power series f(z) has the circle  $\{|z|=1\}$  as a natural boundary to analytic continuation;
- (ii) The power series f(z) can be analytically continued to a rational function of the form  $\frac{p(z)}{(1-z^m)^n}$  for a polynomial  $p(z) \in \mathbb{Z}[z]$  with m,n positive integers.

This results has since been strengthened and extended in various ways, see Remmert [18, p. 265] and Bell, Coons and Rowland [1].

2.3. **Skolem-Mahler-Lech theorem.** The Skolem-Mahler-Lech theorem has many different incarnations, for which see van der Poorten [17] and Everest et al [9, Chap. 2]. It can be formulated in terms of zeros of recurrence sequences or zeros of Taylor series coefficients of rational functions; for more recent algebraic geometric versions, see [2]. We will use the following version.

**Theorem 2.3.** (Skolem-Mahler-Lech theorem) Let  $R(z) \in \mathbb{C}(z)$  be a rational function. Suppose that R(z) is holomorphic at z=0 and let its Taylor series expansion around z=0 be

$$R(z) = \sum_{n=0}^{\infty} c_n z^n.$$

Then the set of indices of vanishing Taylor coefficients  $Z(R; z = 0) := \{n : c_n = 0\}$  can be partitioned into a finite (possibly empty) set of complete half-infinite arithmetic progressions  $P(a; d)^+ := \{n : n \equiv a \pmod{d} \text{ with } n > 0\}$ , for some modulus d, up to the inclusion or exclusion of a finite set.

*Proof.* This result is a consequence of two results given in [9]. The first is a result showing that the Taylor coefficients of a rational function R(z) satisfy a linear recurrence with constant coefficients, with a converse stating that any Taylor expansion having this property is the Taylor expansion of a rational function ([9, Theorem 1.5]). The second result is the recurrence sequence form of the Skolem-Mahler-Lech theorem ([9, Theorem 2.1]). For a detailed proof of the latter result, see [17].

Rather remarkably, the known proofs of the Skolem-Mahler-Lech theorem use p-adic methods for some suitably chosen prime p, despite this theorem statement being an assertion over the complex numbers.

At present there is no general algorithm known to effectively determine the set of zero coefficients of a rational function. There does exist an effectively computable algorithm to determine a set of arithmetic progressions satisfying the conclusion of the theorem, and in particular, there is an effectively computable algorithm to determine whether the exceptional set Z(R;z=0) is finite or infinite. Evertse, Shlickewei and Schmidt [10] establish an effective upper bound on the number of exceptional zeros in the case where Z(R;z=0) is finite; they do not, however, obtain a bound on the size of such zeros.

#### 3. BACKWARD ORBITS OF 3x + k MAPS AND THE SML PROPERTY

<span id="page-6-0"></span>It is convenient to restate the conclusion of the Skolem-Mahler-Lech theorem as asserting a general property of sequences.

Definition 3.1. We say that a sequence  $\{c_n : n \ge 0\}$  of complex numbers has the SML property if the set  $\{n \ge 0 : c_n = 0\}$  can be partitioned into a finite set of half-infinite arithmetic progressions

$$P^{+}(a;d) := \{n : n \equiv a \; (\bmod d) \; \text{with} \; n > 0\}$$
 (3.1)

plus a finite set (possibly empty).

We now prove Theorem 1.1.

Proof of Theorem 1.1. We set  $\mathcal{O} := \left(\bigcup_{i=1}^{\ell} \mathcal{O}_k^-(m_i)\right) \cap \mathbb{N}^+$ . By the remark just before Theorem 1.1, we may assume without loss of generality that the  $\mathcal{O}_k^-$  are pairwise disjoint sets.

Suppose first that property (2) holds. Then letting the members of X be the least nonnegative residues in the congruence classes (mod |k|) we may write

$$g(z) := \sum_{n \in \mathcal{O}} z^n = \sum_{j=0}^{k_0 - 1} a_i z^i + \sum_{j \in X} \frac{z^{k_0 + j}}{1 - z^{|k|}},$$

which certifies that g(z) is a rational function, so property (1) holds.

Now suppose property (1) holds. Then by hypothesis

$$g(z) = \sum_{j=1}^{\ell} f_{k,m_j}(z) = \sum_{j=1}^{\infty} c_n z^n$$

is a rational function, so the Skolem-Mahler-Lech theorem applies to show that

$$S := \{m : c_m = 0\} := \mathbb{N}^+ \setminus \mathcal{O}$$

has the SML property, i.e. its members are eventually periodic modulo some finite modulus  $d \ge 1$ , i.e

<span id="page-7-0"></span>
$$n \in S \Rightarrow n + d \in S \quad \text{for all} \quad n \ge n_0(d).$$
 (3.2)

That is, S coincides with the set union of a finite set of complete arithmetic progressions

$$P(a_i; d) := \{ n \ge 1 : n \equiv a \pmod{d} \},$$

up to the inclusion or exclusion of a finite set of exceptional values. We call a modulus d admissible if it has the eventual periodicity property (3.2). Here S is admissible if and only if its complement  $S^c := \mathbb{N}^+ \setminus S = \mathcal{O}$  is admissible.

We first consider the minimal admissible d for which such a property holds. Now we have a partition of all residue classes  $\pmod{d}$  given by  $X \cup Y$  with

$$\begin{array}{lll} X &:=& \{i \ (\operatorname{mod} d) : P(i;d) \cap S^c & \text{is finite} \} \\ Y &:=& \{i \ (\operatorname{mod} d) : P(i;d) \cap S & \text{is finite} \}. \end{array}$$

In particular, if a coset  $j \pmod{d}$  contains infinitely many elements of  $\mathcal{O}$  then this coset must belong to X.

#### <span id="page-7-1"></span>**Claim 1.** *The minimal admissible modulus d is odd.*

*Proof.* Suppose to the contrary that d = 2d' were even. By minimality there must exist a residue class  $i \pmod{d}$  such that  $i \pmod{d} \in X$  while  $i + d' \pmod{d}$  in Y.

We assert that the residue class  $2i \pmod{d} \in X$ . Pick a modulus  $m_j$  such that there are infinitely many inverse iterates of m in the class  $i \pmod{d}$ . Now for  $n \in X$  with  $n \in \mathcal{O}_k^-(m_i)$  then  $2n \in \mathcal{O}_k^-(m_i)$ . This gives infinitely many elements of X in the residue class  $2i \pmod{d}$ , whence this entire residue class is in X. We conclude that all sufficiently large members of P(2i;d) belong to X.

However

$$T_k(2i + dn) = T_k(2(i + d'n)) = i + d'n,$$

hence half of the elements P(2i;d), those with n odd, arise as preimages under  $T_k$  of the residue class P(i+d';d). Since all sufficiently large elements of X are the preimage under  $T_k$  of some other element of X, we conclude that infinitely many elements of X fall into the class  $i+d' \pmod{d}$ , whence this class also belongs to X. But this contradicts the hypothesis that this class belonged to Y, and Claim 1 follows.

#### <span id="page-7-2"></span>**Claim 2.** The minimal admissible modulus d is not divisible by 3.

*Proof.* Suppose to the contrary that d=3d' were divisible by 3. Then there must exist a residue class  $i \pmod{d} \in X$ , with at least one of  $i+d' \pmod{d}$  and  $i+2d' \pmod{d}$  in Y. By Claim 1 d is odd, so by replacing i by i+d if necessary we may assume that i is odd. The residue class  $i \pmod{d}$  contains all sufficiently large elements of form n=i+2dn' in X, and since these are odd numbers, with at most  $\ell$  exceptions

$$T_k(n) = \frac{3i+k}{2} + 3dn' \in X.$$

This exhibits infinitely many numbers  $\frac{3i+k}{2} \pmod{d}$  in X, so it follows that  $\frac{3i+k}{2} \pmod{d}$  belongs to X. However one has

$$T_k(i+2d'+2dn') = \frac{3i+k}{2} + d(3n'+1) \subset P((3i+k)/2;d)$$

and also

$$T_k(i+d'+(d+2dn')) = \frac{3i+k}{2} + d(3n'+1) \subset P((3i+k)/2;d).$$

Thus each residue class  $i + d' \pmod{d}$  and  $i + 2d' \pmod{d}$  contains infinitely many elements of X, so both these residue classes must belong to X. This contradicts the fact that one of these classes is in Y and Claim 2 follows.

### **Claim 3.** The modulus d = |k| is an admissible modulus.

*Proof.* Since we now know the minimum admissible modulus d has (d,6)=1, by splitting into smaller residue classes as necessary we may obtain an admissible modulus d' such that |k| divides d', and (d',6)=1. We now redefine  $d\geq 1$  to be the minimal admissible modulus having the property that |k| divides d. The claim asserts that d=|k|.

Since (d,6)=1, both 2 and 3 are invertible  $(\operatorname{mod} d)$ . By applying forward iteration, since  $n\in\mathcal{O}_k^-(m_j)$  implies  $T_k(n)\in\mathcal{O}_k^-(m_j)$  with at most one exception, and since each residue class  $(\operatorname{mod} d)$  contains infinitely many even integers and infinitely many odd integers, we conclude that

$$i \pmod{d} \in X \Rightarrow \frac{i}{2} \pmod{d} \in X.$$

Since each congruence class  $\pmod{d}$  contains infinitely many odd numbers, we also have

$$i \pmod{d} \in X \Rightarrow \frac{3i+k}{2} \pmod{d} \in X.$$

By applying a single step of backward iteration of  $T_k$ , and observing each residue class  $\pmod{d}$  has infinitely many integers in each residue class  $\pmod{6}$  we obtain

$$i \pmod{d} \in X \Rightarrow 2i \pmod{d} \in X.$$

$$i \pmod{d} \in X \Rightarrow \frac{2i-k}{3} \pmod{d} \in X.$$

These results show that the set of residue classes  $\pmod{d}$  in X is closed under the action of the transformations  $S_1(r)=2r$  and  $S_2(r)=\frac{3r+k}{2}$  as well as under their inverses  $(S_1)^{-1}(r)=\frac{r}{2}$  and  $(S_2)^{-1}(r)=\frac{2r-k}{3}$ . Now set  $S_3(r):=S_1\circ S_2(r)=3r+k$ , with inverse map  $(S_3)^{-1}(r)=\frac{r-k}{3}$ . One calculates the commutator map

$$S_1S_3(S_1)^{-1}(S_3)^{-1}(r) = r + k$$

and

$$S_3S_1(S_3)^{-1}(S_1)^{-1}(r) = r - k,$$

We deduce that for all sufficiently large members of X,

$$n \in X \Rightarrow n + |k| \in X$$
.

This fact shows that we may choose the modulus d = |k|, proving Claim 3.

Claim 3 now establishes that the set of residue classes in both  $X \pmod{|k|}$  is invariant under the action of the maps  $x\mapsto 2x$  and  $x\mapsto 3x+k\equiv 3x\pmod{|k|}$ . It follows that the complementary set Y of residues is also invariant under these maps, which are invertible since (k,6)=1. This shows that property (2) holds, and also gives the extra invariance condition on the residue classes on X.

#### 4. Natural Boundaries for Backward Orbits of $3x \pm 1$ functions

<span id="page-9-0"></span>We use Theorem 1.1 to show the existence of natural boundaries for the generating functions of most backward orbits for the  $3x \pm 1$  functions, as stated in Theorems 1.2 and 1.3.

Proof of Theorem 1.2. (1) By the Pólya-Carlson Theorem, for  $\mathcal{O}_{-}(m)$  the associated generating function  $f_{1,m}(z)$  will have  $\{|z|=1\}$  as a natural boundary if and only if  $f_{1,m}(z)$  is not a rational function. By Theorem 1.1, the orbit generating function  $f_{1,m}(z)$  will be a rational function if and only if the backward orbit  $\mathcal{O}_{1}^{-}(m)$  is eventually periodic modulo 1, i.e. it contains all sufficiently large integers n. To show a given backward orbit  $\mathcal{O}_{1}^{-}(m)$  for  $m \geq 1$  has generating function  $f_{1,m}(z)$  that is not a rational function, it suffices to show there is another backward orbit  $\mathcal{O}_{1}(m')$  disjoint from it for some  $m' \geq 1$ .

If the 3x+1 Conjecture is false, then there exists a backward orbit  $\mathcal{O}_1^-(m')$  of positive integers disjoint from  $\mathcal{O}_1^-(1)$ , and these orbits are infinite. It follows that  $f_{1,m}(z)$  is not a rational function of z for all  $m \geq 1$ , since the backward orbit  $\mathcal{O}^{-1}(m)$  must be disjoint from at least one of the orbits  $\mathcal{O}_1^-(1)$  or  $\mathcal{O}^-(m)$ .

If the 3x + 1 Conjecture is true, then for m = 1, 2, 4, 8 we have

$$f_{1,m}(z) = (\sum_{n=1}^{\infty} z^n) - p_m(z) = \frac{z}{1-z} - p_m(z),$$

in which  $p_m(z)=0, z, z+z^2, z+z^2+z^4$ , and all these  $f_{1,m}(z)$  are rational functions. All other  $m\in\mathbb{N}^-$  then belong to one of  $m\in\mathcal{O}_1^-(5)$  or  $m\in\mathcal{O}_1^-(16)$ . These two backward orbits are infinite and are disjoint, which certifies that the elements  $\mathcal{O}_1^-(m)$  for such m are eventually periodic modulo 1, whence the contrapositive of Theorem 1.1 implies  $f_{1,m}(z)$  is not a rational function.

Proof of Theorem 1.3. For the 3x-1 function, it is known that  $\mathcal{O}_{-1}^-(1)$ ,  $\mathcal{O}_{-1}^-(5)$  and  $\mathcal{O}_{-1}^-(17)$  are infinite disjoint sets. It follows that for any  $m \geq 1$  the elements in the backward orbit  $\mathcal{O}_{-1}^-(m)$  cannot be eventually periodic modulo 1. The contrapositive of Theorem 1.1 for k=-1 implies that  $f_{-1,m}(z)$  is not a rational function. By the Pólya-Carlson theorem it then must have the unit circle  $\{|z|=1\}$  as a natural boundary to analytic continuation.

#### 5. Natural Boundaries for Backward Orbits of 3x + k functions

<span id="page-9-1"></span>We first discuss complications in the iteration of general 3x + k maps compared with the  $3x \pm 1$  maps, and then prove Theorem 1.4.

The behavior of general 3x+k maps under iteration exhibit three features not occurring for  $3x\pm 1$  maps. The first of these additional features is that the domain  $\mathbb{Z}$  splits into various bi-invariant sets for  $T_k$ , as follows.

<span id="page-10-0"></span>**Lemma 5.1.** For  $k \equiv \pm 1 \pmod{6}$ , partition the congruence classes  $\pmod{|k|}$  into bi-invariant sets under the action of the group generated by multiplication by 2 and 3 on  $(\mathbb{Z}/k\mathbb{Z})^*$ . Then for 1 < a < |k| each of the sets

$$X_{a,k} := \bigcup_{i,j \ge 1} P(2^i 3^j a; |k|)$$

is forward invariant and backward invariant under  $T_k$ .

*Proof.* Using (|k|, 6) = 1 the two transformations acting on the finite group  $\mathbb{Z}/k\mathbb{Z}$  given by  $S_1(r) = 2r$  and  $S_2(r) = \frac{3r+k}{2}$  are invertible and so form a group. The proof of Claim 3 of Theorem 1.2 shows that this group is generated by  $S_1(r)$  and  $S_3(r) = 3r$ . The projections on  $\mathbb{Z}/k\mathbb{Z}$  of the sets  $X_{a,k}$  are minimal sets closed under the action of these generators. The forward and backward invariance of these sets immediately follows from this fact.

The second additional feature of general 3x + k maps is that for positive divisors d of k, each of the sets

$$S_{d,k} := \bigcup_{a:(a,|k|)=d} P(a;|k|)$$

is bi-invariant set for  $T_k$ , and is a disjoint unions of classes  $X_{a,k}$ . Furthermore the map  $M_d$  of multiplication by d has

$$M_d(S_{1,k/d}) = S_{d,k}.$$

It defines a conjugacy map between  $T_{k/d}$  and  $T_k$  restricted to these invariant sets, i.e.

$$M_{k/d}T_{k/d}(n) = T_k M_{k/d}(n)$$
 for all  $n \in S_{1,k/d}$ .

This conjugacy also applies at the level of the smaller bi-invariant sets  $X_{a,k}$ , for if (a,k)=d then

$$M_d(X_{a/d,k/d}) = X_{a,k},$$

The third additional feature is that 3x+k maps may contain backward orbits that have infinite intersection with both  $\mathbb{N}^+$  and with the negative integers  $\mathbb{N}^-$ . As an example of a backward orbit unbounded for positive and negative integers, take any k>0 with  $k\equiv 5\pmod 6$  and the backward orbit  $\mathcal{O}_k^-(1)$ . We have  $\frac{2-k}{3}\in\mathcal{O}_k^-(1)$ , hence

$$\{(2-k)2^j, 2^j : j \ge 1\} \bigcup \{2^j : j \ge 1\} \subset \mathcal{O}_k^-(1).$$

There are only finitely many such exceptional orbits, and each of them contains an odd integer in the "critical interval" [-k, -1].

Proof of Theorem 1.4. We treat separately the action of  $T_k$  on each bi-invariant subset  $X_{a,k}$  of  $\mathbb Z$  given by Lemma 5.1. There are finitely many such subsets, so it suffices to prove for each  $X_{a,k}$  that for all but finitely many  $m \in X_{a,k}$  with  $m \geq 1$  the generating function  $f_{k,m}(z)$  has  $\{|z|=1\}$  as a natural boundary. By the Pólya-Carlson theorem this is equivalent to the assertion that  $f_{k,m}(z)$  is a rational function for only finitely many  $m \in X_{a,k}$  with  $m \geq 1$ . (Here the condition  $m \geq 1$  must be imposed in the hypothesis of Theorem 1.4 because there always exist infinitely many negative m with  $\mathcal{O}_k^-(m) \subset \mathbb{N}^-$  whence  $f_{k,m}(z) = 0$  is a rational function.)

Now suppose that  $m \in X_{a,k} \cap \mathbb{N}^+$  is such that  $f_{k,m}(z)$  is a rational function. Then by criterion (2) of Theorem 1.2, the backward orbit  $\mathcal{O}_k^-(m)$  (which is infinite) must contain all sufficiently large positive integers in  $X_{a,k}$ . However a backward orbit  $\mathcal{O}_k^-(m)$  cannot have this property whenever there exists another  $m' \in X_{a,k} \cap \mathbb{N}^+$  such that  $\mathcal{O}_k^-(m')$  is disjoint from  $\mathcal{O}_k^-(m)$ . Since all backward

orbits on positive integers are infinite, the finitely many elements  $\left(X_{a,k}\cap\mathbb{N}^+\right)\smallsetminus\mathcal{O}_k^-(m)$  must by trichotomy have backward orbits intersecting  $\mathcal{O}_k^-(m)$ , and therefore containing it. By replacing m with such an element, we may enlarge the backward orbit, and thus in a finite number of steps arrive at a single positive element m' whose backward orbit  $\mathcal{O}_k-(m)$  contains all of  $X_{a,k}\cap\mathbb{N}^+$ . We now study this backward orbit; note that it may contain some negative integers. There are two cases to consider.

## **Case 1.** The backward orbit $\mathcal{O}^-(m')$ is a tree.

This tree must necessarily branch at a lowest point where both subtrees at the branch contain infinitely many positive integers, otherwise its density on the positive integers in  $X_{a,k}$  would be zero, contradicting that it covers all positive integers in  $X_{a,k}$ . That is, there can be at most a finite number of branchings where only one of the two branch subtrees contain positive integers. Go to the lowest such branching where both subtrees have positive integers, hence infinitely many such integers. Let  $m_1, m_2$  be the lowest nodes in these two subtrees. Now  $\mathcal{O}_k^-(m_1)$  and  $\mathcal{O}_k^-(m_2)$  cover all but finitely many elements of  $X_{a,k} \cap \mathbb{N}^+$  and each certifies that all nodes in the other have backward orbit generating functions having  $\{|z|=1\}$  as a natural boundary.

## **Case 2.** The backward orbit $\mathcal{O}^-(m')$ contains a periodic orbit.

In this case m' itself must be in the periodic orbit, and  $\mathcal{O}^-(m')$  consists of this periodic orbit plus a finite number of trees that enter it under forward iteration. Let  $m_1,\ldots,m_k$  denote the lowest node in each such tree that does not belong to the periodic orbit. If there are more than two such trees containing a positive element, then together they certify that all positive elements m'' in all these trees have generating functions  $f_{k,m''}(z)$  having  $\{|z|=1\}$  as a natural boundary. In this case only the elements of the periodic orbit itself have  $f_{k,m''}(z)$  being a rational function. If, however, there is exactly one tree entering the periodic orbit, then we must go backward to the first branching node in this tree such that both subtrees contain positive elements, and repeat the argument in Case 1. This latter case will occur for the 3x+1 function if the 3x+1 Conjecture is true, taking m'=1 in that case.

#### <span id="page-11-0"></span>6. EXISTENCE OF FINITE BACKWARD ORBITS COVERING ALMOST ALL POSITIVE INTEGERS

Standard conjectures for the 3x + k problem on the integers when (k, 6) = 1 (see [14]) assert that the following hold.

- (i) (Finite Cycles Conjecture) There are only finitely many periodic orbits of  $T_k$  on the integers  $\mathbb{Z}$ .
- (ii) (Divergent Trajectories Conjecture) There are no divergent trajectories of  $T_k$ , i.e. for no integer m is its forward orbit  $\mathcal{O}_k^+(m)$  of infinite cardinality.

The first conjecture follows from the Finite Primitive Cycles Conjecture made in [14], taken over all the divisors of k. The second conjecture is a generalization of the Divergent Trajectories Conjecture given for the 3x+1 problem in [13, Sect. 2.7]; the heuristic argument justifying it applies just as well to the 3x+k problem with  $\gcd(k,6)=1$ .

We will show these two conjectures together imply the existence of collections of orbits satisfying the hypotheses (1)–(2) of Theorem 1.1. We make some preliminary definitions.

Definition 6.1. Two analytic functions  $f_1(z)$ ,  $f_2(z)$  will be called rationally equivalent if their difference  $f_1(z) - f_2(z)$  is a rational function. Otherwise they are rationally inequivalent.

Definition 6.2. Two collections of analytic functions  $(f_1(z), f_2(z), \ldots, f_n(z))$  and  $(g_1(z), \ldots, g_m(z))$  are called *rationally equivalent* if there is a one-to-one correspondence of rationally equivalent pairs  $(f_i(z), g_{\sigma(i)}(z))$  where if the sequences are of unequal length one is padded with zeros to be the same length, and  $\sigma$  is a permutation of indices of that length. Otherwise they are *rationally inequivalent*.

**Theorem 6.3.** Suppose that the Finite Cycles Conjecture and the Divergent Trajectories Conjecture both hold for  $T_k$ . Then for each set X of residue classes (mod |k|) that is closed under the action of the maps  $r \mapsto 2r$  and  $r \mapsto 3r$  acting on residue classes (mod |k|) there are infinitely many different finite collections of disjoint backward orbits of form  $\{\mathcal{O}_k^-(m_i); 1 \le i \le \ell\}$  (with all  $m_i > 0$ ) that are pairwise rationally inequivalent, such that:

- (1) all orbits  $\mathcal{O}_k^-(m_i)$  take values only in residue classes in X;
- (2) all sufficiently large positive integers in congruence classes in X belong to their set union:  $S := \bigcup_{i=1}^{\ell} \mathcal{O}_k^-(m_i)$ .

In all these cases the associated generating function  $g_{\mathcal{S}}(z) := \sum_{n \in \mathcal{S} \cap \mathbb{N}^+} z^n$  is a rational function.

*Proof.* The truth of the Divergent Trajectories Conjecture implies that each integer enters a periodic orbit under forward iteration. The truth of the Finite Cycles Conjecture predicts there are finitely many cycles, call their generators  $\{m_i : 1 \le i \le \ell\}$ , taking  $m_i$  the element of smallest absolute value in each cycle, making if positive if there is a tie.

We need only consider those backward orbits  $\mathcal{O}_k^-(m_i)$  that contain infinitely many positive integers, which is the same as those that contain at least one positive integer. The collection of these finite sets of backward orbits whose members  $m_i$  belong to  $X_{a,k}$  in Lemma 5.1 will cover  $X_{a,k} \cap \mathbb{N}^+$ . They are disjoint backward orbits, and

$$\sum_{m_i \in X_{a,k}} f_{k,m_i}(z) = \sum_{n \in X_{a,k} \cap \mathbb{N}^+} x^n,$$

which is a rational function. Thus we obtain a finite sum of generating functions of elements in each  $X_{a,k}$  that is rational function.

To get infinitely many distinct such identities we trace back their trees of inverse iterates. We note that at each step one has the set partition identity

$$\mathcal{O}^{-}(m) = \{m\} \cup \left(\bigcup_{\{m': T_k(m') = m\}} \mathcal{O}_k^{-}(m')\right).$$

This identity allows us to replace the generating function of the left side element by the sum of generating functions of the right side. We may then drop the generating function of the one element set, and we get another identity. Whenever a branching of the backward iterate trees occurs we split the partition of  $X_{a,k}$  into one larger set. Some of these inverse iterate trees must infinitely branch, otherwise there will not be enough elements in the inverse image to cover all elements of  $X_{a,k} \cap \mathbb{N}^+$ , so we obtain an infinite set of finite collections of backward orbit sets on  $X = X_{a,k}$  for which property (2) holds.

In the process above, each time a node is split we get a new collection of orbits whose associated collection of generating functions are rationally inequivalent to each such set that was constructed earlier. Here we use the criterion of Theorem 1.2 to certify the two new functions are rationally inequivalent to the function they replace and to each other, and to all other generating functions in the current partition.  $\Box$ 

#### 7. CONCLUDING REMARKS

We describe some related problems for 3x+1-type iterations which involve generating functions with integer coefficients which are (or sometimes may be) rational functions.

Berg and Meinardus [3] (see also [4]) introduced a set of generating functions for encoding information about 3x + 1 iterates, given by power series with integer coefficients. They introduced for each fixed  $m \ge 1$  and for k = 1 the function

$$g_k^{(m)}(z) := \sum_{n=1}^{\infty} T_k^{\circ m}(n) z^n, \tag{7.1}$$

which encodes the teration exactly m times, where the input value varies. One may call these functions m-th iterate generating functions. These functions converge on the open unit disk  $\{|z| < 1\}$ . Berg and Meinardus [3, Theorem 2] showed that for each  $m \ge 1$  these functions are rational functions of z, and determined properties of these rational functions: all of their poles fall on the circle  $\{|z|=1\}$ , comprise a subset of the  $2^m$ -th roots of unity, and are at most double poles. Chamberland [7] extended their results to general  $k \equiv \pm 1 \pmod{6}$ , and to more general maps  $(qx + k \pmod{6})$ , and studied the structure of these rational functions in more detail.

Berg and Meinardus [3] also introduced for fixed  $n \ge 1$  and k = 1 the forward orbit generating functions

$$h_{k,n}(w) := \sum_{m=0}^{\infty} T_k^{\circ m}(n) w^m.$$
 (7.2)

which encode the complete sequence of forward iterates of a fixed integer n. These power series have integer coefficients, but their radii of convergence are not known in general. For given  $T_k$  and starting value  $n \geq 1$ , if the forward orbit of n is eventually periodic then the power series for  $h_{k,n}(w)$  will converge on  $\{|w|<1\}$  and  $h_{k,m}(w)$  will be a rational function of w. In particular if the 3x+1 Conjecture is true, then all  $h_{1,n}(w)$  will be rational functions. In the remaining case that the forward orbit  $\mathcal{O}_k^+(n)$  is a divergent trajectory, Berg and Meinardus only assert that the radius of the disk on which the series converges must be at least  $\frac{2}{3}$ . One might expect that  $h_{k,n}(w)$  will not be a rational function of w in this case, but justifying this expectation is an open problem.

Thirdly Berg and Meinardus [3] introduced for k = 1 the bivariate generating functions

$$F_k(z, w) := \sum_{m=0}^{\infty} \sum_{n=0}^{\infty} T_k^{\circ m}(n) z^n w^m.$$

They gave a system of functional equations which this generating function satisfies, see [3, Theorem 4]. It is not known whether this function is ever a bivariate rational function.

#### REFERENCES

- <span id="page-13-0"></span>[1] J. P. Bell, M. Coons and E. Rowland, The rational-transcendental dichotomy of Mahler functions, J. Integer Seq. **16** (2013), no. 2, Article 13.2.10, 11 pp.
- <span id="page-13-1"></span>[2] J. P. Bell and J. C. Lagarias, A Skolem-Mahler-Lech theorem for iterated automorphisms of *K*-algebras, Canadian J. Math., in press, online first, 2014-02-10.
- <span id="page-13-2"></span>[3] L. Berg and G. Meinardus, Functional equations connected with the Collatz problem, Results in Math. **25** (1994), 1–12.
- <span id="page-13-3"></span>[4] L. Berg and G. Meinardus, The 3n + 1 Collatz problem and functional equations, Rostock Math. Kolloq. **48** (1995), 11–18.

- <span id="page-14-4"></span>[5] L. Berg and G. Opfer, An analytic approach to the Collatz 3n+1 problem for negative start values, Computational Methods and Function Theory, **13** (2013), 225–236. [DOI 10.1007/s40315-013-0017-z]
- <span id="page-14-14"></span><span id="page-14-10"></span>[6] F. Carlson, Uber Potenzreihen mit ganzzahlingen Koeffizienten, Math. Z ¨ etischrift **9** (1921), 1–13.
- <span id="page-14-3"></span>[7] M. Chamberland, Averaging structure in the 3x + 1 problem, preprint 2013.
- <span id="page-14-12"></span>[8] J. H. Conway, On Unsettleable Arithmetical Problems, Amer. Math. Monthly **120** (2013), No. 3, 192–198.
- <span id="page-14-13"></span>[9] G. Everest, A. van der Poorten, I. Shparlinski and T. Ward, *Recurrence Sequences,* Amer. Math. Soc.: Providence, RI 2003.
- [10] J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables which lie in a multiplicative group. Ann. of Math. (2) **155** (2002), no. 3, 807–836.
- <span id="page-14-7"></span>[11] G. Faber, Uber potenzreihen mit unendlich vielen verschwindenden Ko ¨ effiziienten, Sitz. Ber. K¨oningl. Bayer. Akad. Wiss. Math.-Phys. Kl. **36** (1906 581–583
- <span id="page-14-6"></span><span id="page-14-0"></span>[12] E. Fabry, Sur les points singuliers d'une fonction donn´ee par son d´evellopement en s´erie et l'impossibilit´e du prolongement analytique dans les cas tr`es g´en´eraux, Ann. Sci. Ec. Norm. Sup. ´ **13**, Ser. 3, (1896), 367–399.
- <span id="page-14-5"></span>[13] J. C. Lagarias, The 3x + 1 problem and its generalizations, Amer. Math. Monthly **92** (1985), 3–23.
- <span id="page-14-2"></span>[14] J. C. Lagarias, The set of rational cycles of the 3x + 1 function, Acta Arith. **56** (1990), no. 1, 33–53.
- <span id="page-14-9"></span>[15] J. C. Lagarias (Editor), *The Ultimate Challenge: The* 3x + 1 *Problem,* American Math. Soc., Providence, RI 2010.
- [16] G. P´olya, Uber Potenzreihen mit ganzzahligen Koeffizienten, Math. An ¨ nalen **77** (1916), no. 4, 497–513. [Included in: *Collected Papers: Vol. 1: Singularities of analytic functions. Edited by R. P. Boas*, MIT Press: Cambridge, Mass. -London 1974.]
- <span id="page-14-11"></span><span id="page-14-8"></span>[17] A. van der Poorten, Some facts that should be better known, especially about rational functions, in: *Number Theory and Applications (Banff, AB 1988)*, Kluwer Acad. Publ., Dordrecht 1989, pp. 497–528.
- <span id="page-14-1"></span>[18] R. Remmert, *Classical Topics in Complex Function Theory,* Translated by Leslie Kay. Springer-Verlag: New York 1998.
- [19] G. J. Wirsching, *The Dynamical System Generated by the* 3n + 1 *Problem,* Lecture Notes in Mathematics 1681, Springer: New York 1998.

DEPT. OF MATHEMATICS, UNIVERSITY OF WATERLOO, WATERLOO, ON *E-mail address*: jpbell@uwaterloo.ca

DEPT. OF MATHEMATICS, UNIVERSITY OF MICHIGAN, ANN ARBOR, MI 48109-1043, USA *E-mail address*: lagarias@umich.edu