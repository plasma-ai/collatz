© 2022 European Mathematical Society Published by EMS Press and licensed under a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license

Boris Adamczewski · Jason Bell · Daniel Smertnig

# A height gap theorem for coefficients of Mahler functions

Received March 31, 2020

Abstract. We study the asymptotic growth of coefficients of Mahler power series with algebraic coefficients, as measured by their logarithmic Weil height. We show that there are five different growth behaviors, all of which being reached. Thus, there are *gaps* in the possible growths. In proving this height gap theorem, we find that a k-Mahler function is k-regular if and only if its coefficients have height in O.log n/. Moreover, we deduce that, over an arbitrary ground field of characteristic 0, a k-Mahler function is k-automatic if and only if its coefficients belong to a finite set. As a by-product of our results, we also recover a conjecture of Becker which was recently settled by Bell, Chyzak, Coons, and Dumas.

Keywords. Mahler functions, k-regular sequences, automatic sequences, Weil heights

# 1. Introduction

The study of power series solutions to linear differential equations with coefficients in QŒz provides a deep interplay between various fields of mathematics and physics, including combinatorics and number theory. For instance, the study of generating series in enumerative combinatorics benefits from the useful dictionary between asymptotics of coefficients of D-finite power series and the type of singularities of the corresponding differential equation (see [\[27\]](#page-45-0)). More surprisingly, prescribing some kind of arithmetic behavior for coefficients gives rise to powerful number-theoretical consequences, as first perceived by Siegel [\[44\]](#page-46-0) when introducing E- and G-functions, and pursued more recently by André [\[11,](#page-45-1) [12\]](#page-45-2) in his study of arithmetic Gevrey series.

This paper deals with the arithmetic behavior of coefficients of *Mahler functions*, or M*-functions*, which are power series of a very different kind. Unless it is rational,

Boris Adamczewski: Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 43 blvd. du 11 novembre 1918, 69622 Villeurbanne Cedex, France; [boris.adamczewski@math.cnrs.fr](mailto:boris.adamczewski@math.cnrs.fr)

Jason Bell (corresponding author): Department of Pure Mathematics, University of Waterloo, Waterloo, ON, Canada N2L 3G1; [jpbell@uwaterloo.ca](mailto:jpbell@uwaterloo.ca)

Daniel Smertnig: Institute for Mathematics and Scientific Computing, University of Graz, NAWI Graz, Heinrichstrasse 36, 8010 Graz, Austria; [daniel.smertnig@uni-graz.at](mailto:daniel.smertnig@uni-graz.at)

*Mathematics Subject Classification (2020)*: Primary 11J81; Secondary 39A06, 11B85, 11G50

an M-function never satisfies a linear or even an algebraic differential equation [3]. Instead, M-functions are solutions to linear difference equations with coefficients in  $\overline{\mathbb{Q}}[z]$  associated with the Mahler operator  $z \mapsto z^k$ , where  $k \ge 2$  is a natural number. Precisely, a power series  $f(z) \in \overline{\mathbb{Q}}[z]$  is a k-Mahler function, or for short is k-Mahler, if it satisfies an equation of the form

<span id="page-1-0"></span>
$$p_0(z) f(z) + \dots + p_d(z) f(z^{k^d}) = 0$$
 (1.1)

with  $p_0(z), \ldots, p_d(z) \in \overline{\mathbb{Q}}[z]$  and  $p_0(z)p_d(z) \neq 0$ . A power series is an M-function if it is a k-Mahler function for some k. The study of M-functions and their values was initiated at the end of the 1920s by Mahler [31–33], who developed a new direction in transcendental number theory, nowadays known as Mahler's method. In fact, Mahler only considered order one equations, but possibly inhomogeneous and also non-linear ones. The interest for M-functions of arbitrary order really took on a new significance at the beginning of the 1980s after Mendès France popularized among number theorists a result of Cobham [22] stating that *automatic power series* are M-functions. After recent results [5,42], the transcendence theory of M-functions mirrors exactly the one of E-functions. Beyond Mahler's method and automata theory, it is worth mentioning that M-functions naturally occur as generating functions in various other topics such as combinatorics of partitions, numeration, and analysis of algorithms. In particular, the regular power series introduced by Allouche and Shallit [9] form a distinguished class of M-functions. There is also a mysterious interplay between G-functions and M-functions that deserves more attention. Indeed, for some G-functions  $\sum_{n=0}^{\infty} a_n z^n \in \mathbb{Q}[\![z]\!]$ , the power series  $\sum_{n=0}^{\infty} \mathsf{v}_p(a_n) z^n$ , where  $v_p(a_n)$  is the p-adic valuation of  $a_n$ , turns out to be p-Mahler. This is likely related to the fact that Picard–Fuchs differential equations have a strong Frobenius structure for almost all primes. In recent years, there is renewed interest in M-functions, as evidenced by the flourishing literature on this topic. The latter includes discussions on various perspectives such as transcendence and algebraic independence, combinatorics and theoretical computer science, the study of Mahler's equations and associated Galois theories, and computational aspects. A number of references can be found in the survey [1]. See also [3,4,7,16] for more recent ones.

#### 1.1. The Height Gap Theorem

Let us first recall that the coefficients of a k-Mahler function  $\sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  satisfy some recurrence relation of the form

$$a_n = \sum_{j=1}^{s} -\alpha_j a_{n-j} + \sum_{i=1}^{d} \sum_{j=0}^{s} \beta_{i,j} a_{\frac{n-j}{k^i}},$$

where  $\alpha_j$  and  $\beta_{i,j}$  are algebraic numbers, and n is large enough (see (5.1) and Lemma 3.1). It follows that the field extension of  $\mathbb{Q}$  generated by all coefficients  $a_n$  is a number field. In what follows, we will measure the coefficients of an M-function by their logarithmic Weil height.

*1.1.1. The logarithmic Weil height.* For a number field, we normalize the non-trivial absolute values as in [\[20\]](#page-45-7). Thus, for Q and p a prime we let jpj<sup>p</sup> D 1=p; for the archimedean place of Q we use the usual absolute value. For K a number field and a place w of K extending a place v of Q, let

$$|\alpha|_{\mathsf{w}} := |\mathcal{N}_{K_{\mathsf{w}}/\mathbb{Q}_{\mathsf{v}}}(\alpha)|_{\mathsf{v}}^{1/[K:\mathbb{Q}]}.$$

Then the set M<sup>K</sup> of places on K satisfies the product formula. For ˛ 2 Q the *logarithmic absolute Weil height* is defined by

$$h(\alpha) = \log \prod_{v \in M_K} \max \{1, |\alpha|_v\},\,$$

where K is any number field containing ˛. The value h.˛/ in this definition does not depend on the choice of such a number field K. For a=b 2 Q X ¹0º with a, b 2 Z, b ¤ 0, and gcd.a; b/ D 1,

$$h(a/b) = \log \max \{|a|, |b|\}.$$

For more properties of the logarithmic Weil height, as well as for comparison with other notions of height, we refer the reader to [\[45,](#page-46-3) Chapter 3].

*1.1.2. Landau notation.* Let .an/n<sup>0</sup> be a sequence of non-negative real numbers and .bn/n<sup>0</sup> be a sequence of eventually positive real numbers. As usual, the notation a<sup>n</sup> 2 O.bn/ means that there exists a positive number c such that a<sup>n</sup> < cb<sup>n</sup> for every sufficiently large positive integer n, while the notation a<sup>n</sup> 2 o.bn/ means that an=b<sup>n</sup> tends to zero as n tends to infinity. Moreover, sticking to the usual practice in number theory, we write a<sup>n</sup> 2 .bn/ when a<sup>n</sup> 62 o.bn/, that is, when there exists a positive number c such that a<sup>n</sup> > cb<sup>n</sup> for infinitely many positive integers n. We also write a<sup>n</sup> 2 O \ .bn/ when both a<sup>n</sup> 2 O.bn/ and a<sup>n</sup> 2 .bn/.

We are now ready to state our first main result.

<span id="page-2-0"></span>Theorem 1.1 (Height Gap Theorem). *Let* f .z/ D P<sup>1</sup> nD0 anz <sup>n</sup> <sup>2</sup> <sup>Q</sup>Jz<sup>K</sup> *be an* <sup>M</sup>*-function. Then one of the following properties holds.*

- <span id="page-2-1"></span>(1) h.an/ 2 O \ .n/*.*
- <span id="page-2-2"></span>(2) h.an/ 2 O \ .log<sup>2</sup> n/*.*
- <span id="page-2-3"></span>(3) h.an/ 2 O \ .log n/*.*
- <span id="page-2-4"></span>(4) h.an/ 2 O \ .log log n/*.*
- <span id="page-2-5"></span>(5) h.an/ 2 O.1/*.*

Theorem [1.1](#page-2-0) implies that the coefficients of an M-function can only exhibit certain specific growth behaviors. For instance, as h.an/ 2 o.n/ forces h.an/ 2 O.log<sup>2</sup> n/, there cannot be such a power series with h.an/ log<sup>3</sup> n. Thus, there are *gaps* in the possible growths. Let us make a few comments on Theorem [1.1.](#page-2-0)

 In Section [2,](#page-4-0) we provide the reader with examples for each of the five growth classes, thereby showing that all of them occur.

- There is no chance in general of replacing lower bounds of the type  $\Omega$  by stronger ones. For instance, the 2-Mahler function  $\sum_{n=0}^{\infty} 2^n z^{2^n}$  belongs to class (3), but most of its coefficients vanish.
- An M-function f(z) can be uniquely specified by the finite data consisting of a k-Mahler equation it satisfies and sufficiently many initial coefficients of the power series. Assuming the knowledge of such data, we will show that it is decidable which of the five growth classes in Theorem 1.1 the function f(z) falls into. This is Theorem 12.1.

# 1.2. Height and structural properties of M-functions

We already alluded to the fact that inside the ring of k-Mahler functions two subsets are usually distinguished, leading to the following hierarchy:

 $\{k\text{-automatic functions}\} \subseteq \{k\text{-regular functions}\} \subseteq \{k\text{-Mahler functions}\}.$ 

We refer the reader to [8] and Section 3 for precise definitions and more details about automatic and regular power series. The following result shows that each of these two subsets can be characterized within the k-Mahler functions by their coefficient growth, using the refined hierarchy provided by Theorem 1.1.

<span id="page-3-1"></span>**Theorem 1.2.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. Then the following two properties hold.

- <span id="page-3-0"></span>(a) f(z) is k-automatic if and only if  $h(a_n) \in O(1)$ , that is, if and only if the sequence  $a_n$  takes values in a finite set.
- <span id="page-3-2"></span>(b) f(z) is k-regular if and only if  $h(a_n) \in O(\log n)$ .

Case (a) of Theorem 1.2 extends to arbitrary ground fields of characteristic 0 (see Theorem 11.1). This generalizes the well-known fact that k-regular sequences taking only finitely many values are k-automatic [8, Theorem 16.1.5].

In fact, in proving Theorem 1.1, we will show that each of the five growth classes corresponds to natural structural properties of the k-Mahler equation, respectively, the coefficient series. The corresponding results are stated in Theorems 6.1, 7.1, 8.3, and 9.1. Theorem 1.2 above provides only a sample. In order to get such structural results, we reinforce the importance of measuring the size of coefficients by their height and not only by their modulus. For instance, all the three Mahler functions

$$\prod_{n=0}^{\infty} (1 - z^{2^n}), \quad \sum_{n=0}^{\infty} 2^{-n} z^{2^n}, \quad \frac{1}{1 - z/2} \cdot \prod_{n=0}^{\infty} (1 - z^{2^n})$$

have bounded rational coefficients, so we cannot distinguish them through the growth of their coefficients. This is a deficiency, for the first one is automatic, the second one is regular but not automatic, and the third one is not regular. However, their coefficients have different height growth behaviors and they can be distinguished by Theorem 1.1. They belong respectively to classes (1), (3), and (5).

The decidability of growth properties of k-regular sequences with respect to the usual (archimedean) absolute value has recently been considered by Krenn and Shallit [29]. In contrast to our results, many of these properties become undecidable. For instance, it is undecidable whether the sequence of coefficients is bounded [29, Theorem D].

#### Outline

This article is organized as follows. Section 2 provides the reader with a collection of examples, showing that each of the five growth classes in the height gap theorem actually occurs. In Sections 3 and 4, we give some background about Mahler equations, automatic and regular power series, and Mahler's method. Sections 5 to 9 are then devoted to the proof of Theorem 1.1. In fact, we prove the much more precise Theorems 6.1, 7.1, 8.3, and 9.1. In Section 10, we discuss how our main results imply Becker's conjecture. In Section 11, we characterize those k-Mahler functions which are automatic over an arbitrary ground field of characteristic 0. In the final Section 12, we deal with the question of decidability in Theorem 1.1.

#### Notation

Throughout the paper, we use the following notation. We let  $k \geq 2$  be a natural number. We let  $\Sigma_k$  denote the alphabet  $\{0,1,\ldots,k-1\}$  and  $\Sigma_k^*$  denote the free monoid generated by  $\Sigma_k$ , with neutral element  $\varepsilon$ . Given a positive integer n, we set  $\langle n \rangle_k := w_r w_{r-1} \cdots w_0$  for the canonical base-k expansion of n (written from most to least significant digit), which means that  $n = \sum_{i=0}^r w_i k^i$  with  $w_i \in \Sigma_k$  and  $w_r \neq 0$ . Note that by convention  $\langle 0 \rangle_k := \varepsilon$ . Conversely, if  $w := w_0 \cdots w_r$  is a finite word over the alphabet  $\Sigma_k$ , we set  $[w]_k := \sum_{i=0}^r w_{r-i} k^i$ . We let  $\mathcal{U} \subseteq \overline{\mathbb{Q}}$  denote the set of all roots of unity. For  $\zeta \in \overline{\mathbb{Q}}$  with  $\zeta \neq 0$ , observe that there exists j > 0 with  $\zeta^{k^j} = \zeta$  if and only if  $\zeta \in \mathcal{U}$  and  $\zeta$  has order coprime to k. We let  $\mathcal{U}_k \subseteq \mathcal{U}$  denote the set of roots of unity whose order is not coprime to k.

#### <span id="page-4-0"></span>2. Witnessing examples

In this section, we provide examples of Mahler functions  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{Q}[\![z]\!]$  for each of the five growth classes occurring in the Height Gap Theorem. We recall that a rational power series is k-Mahler for all  $k \geq 2$ .

## *Examples in* $O \cap \Omega(n)$

The upper bound  $h(a_n) \in O(n)$  holds for every Mahler function, by Theorem 1.1. To give examples of Mahler functions whose coefficient sequence has growth in  $O \cap \Omega(n)$ , it therefore suffices to find examples whose coefficient series has growth in  $\Omega(n)$ .

(a) The coefficients of the rational function

$$\frac{1}{1 - 2z} = \sum_{n=0}^{\infty} 2^n z^n$$

have linear growth since h.2<sup>n</sup> / D n log 2.

(b) Let a, k 2 be integers and consider the transcendental infinite product

$$\prod_{n=0}^{\infty} \frac{1}{1 - az^{k^n}} = \sum_{n=0}^{\infty} a_n z^n.$$

This power series is k-Mahler and a<sup>n</sup> is at least as large as the coefficient of z n in 1=.1 az/, that is, a<sup>n</sup> a n . Hence h.an/ n log a.

<span id="page-5-0"></span>(c) The previous example has poles at a 1=k<sup>n</sup> for all n 1, but it can be refined to one that is analytic in the open unit disk of C. Let a, k 2 be integers and let us consider the infinite product

$$\prod_{n=0}^{\infty} \frac{1}{1 - a^{-1} z^{k^n}} = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{Q}[\![z]\!].$$

A partition of n into k-powers is an expression n D j1k <sup>n</sup><sup>1</sup> C C jrk <sup>n</sup><sup>r</sup> with r 2 Z0, 0 n<sup>1</sup> < < n<sup>r</sup> , and j1; : : : ; j<sup>r</sup> 2 Z0. Expanding the factors in the definition of the infinite product as geometric series, we see that

$$a_n = \sum_{n=j_1 k^{n_1} + \dots + j_r k^{n_r}} a^{-(j_1 + \dots + j_r)},$$

where the sum is over partitions of n into k-powers. The partition n D 1 C C 1 D n k <sup>0</sup> gives a summand a n , and for all other summands j<sup>1</sup> C C j<sup>r</sup> < n. Let p be a prime divisor of a. Then janj<sup>p</sup> p n , and therefore h.an/ n log p.

<span id="page-5-2"></span>*Examples in* O \ .log<sup>2</sup> n/

The following example is typical of the Mahler functions in the class O \ .log<sup>2</sup> n/. It will play a prominent role in Section [7.](#page-19-1)

<span id="page-5-1"></span>(d) Let k 2 be an integer and consider the infinite product of cyclotomic polynomials

$$\prod_{n=0}^{\infty} \frac{1}{1 - z^{k^n}} = \sum_{n=0}^{\infty} a_n z^n.$$

As in [\(c\)](#page-5-0) above, we see that the integer a<sup>n</sup> is equal to the number of partitions of n into k-powers. The asymptotics of the coefficient sequence a<sup>n</sup> were first studied by Mahler [\[34\]](#page-46-4), who proved that

$$\log a_n \sim \frac{\log^2 n}{2\log k} \cdot$$

These results of Mahler have been refined and generalized by de Bruijn [21] and most recently by Dumas and Flajolet [24].

(e) Multiplying the infinite product in (d) by any non-zero k-regular power series with positive coefficients provides a transcendental k-Mahler function with the required growth behavior. In fact, Theorem 3.8 shows that examples in the class  $O \cap \Omega(\log^2 n)$  are essentially all of that type.

# *Examples in O* $\cap$ $\Omega(\log n)$

For every regular sequence  $(a_n)_{n\geq 0}$ , the generating series  $\sum_{n=0}^{\infty} a_n z^n$  is an M-function, and examples for which  $h(a_n) \in O \cap \Omega(\log n)$  abound. We give some examples and refer the reader to [8, Chapter 16.5] and [9, 10] for more.

(f) The rational power series

$$\frac{z}{(1-z)^2} = \sum_{n=0}^{\infty} nz^n,$$

falls into this class, since  $h(n) = \log n$ . More generally, if p(z) is a non-constant polynomial with integer coefficients, then  $\sum_{n=0}^{\infty} p(n)z^n$  is a rational function with the required growth behavior.

(g) Let  $v_p(n)$  denote the *p*-adic valuation of the natural number *n*, where *p* is a prime number. The power series

$$\sum_{n=0}^{\infty} \mathsf{v}_p(n!) z^n,$$

is p-regular [9, Example 8]. Moreover, by Legendre's formula  $v_p(n!) \sim n/(p-1)$ .

- (h) Let  $\ell_n$  denote the number of positive integers at most equal to n that can be written as a sum of three squares. The power series  $\sum_{n=0}^{\infty} \ell_n z^n$  is 2-regular [8, Example 16.5.2]. Since every integer not of the form  $4^a(8b+7)$  can be written as a sum of three squares, the sequence has the required growth behavior.
- (i) Any linear representation  $(u, \mu, v)$  on the alphabet  $\Sigma_k$  gives rise to a k-regular sequence (see Definition 3.4). From our results, we will see that whenever there exists a word  $w \in \Sigma_k^*$  such that the matrix  $\mu(w)$  has an eigenvalue that is neither 0 nor a root of unity, then the sequence associated with this linear representation has the required growth behavior.

#### *Examples in* $O \cap \Omega(\log \log n)$

M-functions whose coefficients have growth in  $O \cap \Omega(\log \log n)$  can again be found by looking at generating functions of suitable k-regular sequences.

(i) The power series

$$\sum_{n=1}^{\infty} (1 + \lfloor \log_2 n \rfloor) z^n$$

is 2-regular [9, Example 11], and clearly has the required growth behavior.

(k) Let  $s_n$  denote the sum of digits in the base-k expansion of n. Then clearly  $(s_n)_{n\geq 0}$  is k-regular, and so the power series  $\sum_{n=0}^{\infty} s_n z^n$  is k-Mahler. Since  $s_n \in O(\log n)$ , we see that  $h(s_n) \in O(\log \log n)$ . Moreover, for  $e \geq 0$  and  $n = k^e - 1$  we have  $s_n = (k-1)e \sim (k-1)\log_k n$ . Hence  $s_n$  has the required growth behavior.

Examples in O(1)

By Theorem 1.2, this class of M-functions corresponds exactly to generating series of automatic sequences. We refer the reader to the monograph [8] for numerous examples, including the generating series of the Thue–Morse sequence, the Rudin–Shapiro sequence, the Baum–Sweet sequence, and the paperfolding sequence, to name a few.

#### <span id="page-7-1"></span>3. Preliminaries

Throughout this section, we let K be a field. We will later restrict ourselves to  $K = \overline{\mathbb{Q}}$ . We recall k-Mahler, k-automatic, k-regular, and k-Becker power series and their relation to each other.

3.1. Mahler functions, equations, and systems

Let us recall that a power series  $f(z) \in K[\![z]\!]$  is a k-Mahler function if it satisfies an equation of the form (1.1), that is, if there exist a non-negative integer d and polynomials  $p_0(z), \ldots, p_d(z) \in K[z]$ , not all zero, such that

$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0.$$

It can be shown that every Mahler function satisfies such a functional equation with  $p_0(z)p_d(z) \neq 0$  and  $p_0(z), \ldots, p_d(z)$  coprime [2, Lemma 4.1]. As we will only be interested in the asymptotic behavior of the coefficients, the following lemma allows a further simplification of the Mahler equation.

<span id="page-7-0"></span>**Lemma 3.1.** Suppose  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[[z]]$  satisfies a Mahler equation

$$p_0(z)f(z) = p_1(z)f(z^k) + \dots + p_d(z)f(z^{k^d})$$
 (3.1)

with  $p_0(z)p_d(z) \neq 0$  and  $p_0(z), \ldots, p_d(z)$  coprime. Then there exists  $n_0 \geq 0$  such that  $a_{n_0} \neq 0$  and  $f_0(z) := \sum_{n=0}^{\infty} a_{n+n_0} z^n$  satisfies a k-Mahler equation

$$q_0(z) f_0(z) = q_1(z) f_0(z^k) + \dots + q_{d+1}(z) f_0(z^{k^{d+1}})$$

with polynomials  $q_0(z), \ldots, q_{d+1}(z)$  satisfying the following conditions.

- (i)  $q_0(0) = 1$ .
- (ii) If  $\lambda \in K \setminus \{0\}$ , then  $p_0(\lambda) = 0$  implies  $q_0(\lambda) = 0$ .
- (iii) If  $\zeta \in K \setminus \{0\}$  with  $p_0(\zeta) = 0$  and  $\zeta^k = \zeta$ , then  $q_i(\zeta) \neq 0$  for some  $i \in \{1, ..., d+1\}$ . Moreover, if f(z) has at least two non-zero coefficients, then  $f_0(z)$  is non-constant.

*Proof.* By [2, Lemma 6.1]; the final statement requires an inspection of the proof.

We also need the following fact, a more general version of which is, for instance, proved in [2, Proposition 8.1].

<span id="page-8-1"></span>**Lemma 3.2.** If  $f(z) \in K[\![z]\!]$  is k-Mahler and e is a positive integer, then f(z) is also  $k^e$ -Mahler.

3.1.1. Linear Mahler systems. A power series  $f(z) \in K[\![z]\!]$  is k-Mahler if and only if it satisfies a linear k-Mahler system. That is, there exist  $f_1(z) := f(z), \ldots, f_d(z) \in K[\![z]\!]$  and  $A(z) \in GL_d(K(z))$  such that

<span id="page-8-0"></span>
$$\begin{pmatrix} f_1(z) \\ \vdots \\ f_d(z) \end{pmatrix} = A(z) \begin{pmatrix} f_1(z^k) \\ \vdots \\ f_d(z^k) \end{pmatrix}. \tag{3.2}$$

Indeed, given f(z) satisfying a k-Mahler equation  $f(z) = r_1(z) f(z^k) + \cdots + r_d(z) f(z^{k^d})$  with  $r_1(z), \ldots, r_d(z) \in K(z)$  and  $r_d(z) \neq 0$ , the vector

$$(f(z),\ldots,f(z^{k^{d-1}}))^T$$

satisfies an equation of the form (3.2) with A(z) a companion matrix. Conversely, iterating an equation of the form (3.2), and using the invertibility of A(z), it follows that each  $f_i(z^{k^j})$  is contained in the finite-dimensional K(z)-vector space spanned by  $f_1(z), \ldots, f_d(z)$ . Hence the power series  $f_1(z^{k^j})$ ,  $j \ge 0$ , are linearly dependent over K[z].

3.1.2. Analytic properties. Let us assume that  $K = \overline{\mathbb{Q}}$ . If  $f(z) \in \overline{\mathbb{Q}}[\![z]\!]$  is a k-Mahler function, then there exists a number field K with  $f(z) \in K[\![z]\!]$ . This is so because all sufficiently high coefficients of f(z) are determined recursively by lower ones (see [23, Chapitre 3.2.2] or [6]). Let v be a place of K and  $|\cdot|_v$  be an absolute value associated with v. We let  $K_v$  denote the completion of K with respect to the absolute value  $|\cdot|_v$ . We also let  $C_v$  denote the completion of the algebraic closure of  $K_v$  and  $K_v$  the algebraic closure of  $K_v$  in  $K_v$ . Recall that  $K_v$  is both algebraically closed and complete. The power series  $K_v$  is analytic in a neighborhood of 0 in  $K_v$  (see, for instance, [23, Chapitre 3.3]). The Mahler equation then implies that  $K_v$  is meromorphic in the open unit disk  $K_v$  (0, 1) in  $K_v$ .

## 3.2. Automatic and regular power series

We recall the notion of k-automatic and k-regular sequences. For more background see Allouche and Shallit [8] or Berstel and Reutenauer [19, Chapter 5].

A sequence  $(a_n)_{n\geq 0}$  is k-automatic if there exists a finite automaton that, given as input the base-k representation of n, reaches an output state labeled by  $a_n$ . Equivalently, the sequence  $(a_n)_{n\geq 0}$  is k-automatic if and only if its k-kernel is a finite set.

**Definition 3.3.** Let  $\mathbf{a} := (a_n)_{n \ge 0}$  be a sequence with values in a set S. The k-kernel of  $\mathbf{a}$  is

$$\{(a_{k^e n+r})_{n\geq 0}: e\in \mathbb{Z}_{\geq 0}, \ 0\leq r\leq k^e-1\}.$$

Let us now restrict to sequences taking values in the field K. Then a sequence  $(a_n)_{n\geq 0}$  is said to be k-regular if its k-kernel is contained in a finite-dimensional vector subspace of the K-vector space of all K-valued sequences. Obviously k-automatic sequences are k-regular. A k-regular sequence is k-automatic if and only if it takes only finitely many values [8, Theorem 16.1.5]. There are several other characterizations of k-regular sequences [8, Theorems 16.1.3 and 16.2.3]. We recall one characterization that is relevant for our purpose.

<span id="page-9-0"></span>**Definition 3.4.** A linear representation on the alphabet  $\Sigma_k$  is a triple  $(u, \mu, v)$  where  $u \in K^{1 \times d}$ ,  $v \in K^{d \times 1}$ , and  $\mu \colon \Sigma_k^* \to K^{d \times d}$  is a monoid homomorphism  $(d \in \mathbb{Z}_{\geq 0})$ . The linear representation is *minimal* if the dimension d is minimal amongst all  $d' \geq 0$  and d'-dimensional linear representations  $(u', \mu', v')$  such that  $u\mu(w)v = u'\mu'(w)v'$  for all  $w \in \Sigma_k^*$ . Equivalently,  $u\mu(\Sigma_k^*)$  spans  $K^{1 \times d}$  and  $\mu(\Sigma_k^*)v$  spans  $K^{d \times 1}$ .

<span id="page-9-2"></span>**Theorem 3.5.** Let  $(a_n)_{n\geq 0}$  be a sequence taking values in K. The following statements are equivalent.

- (a) The sequence  $(a_n)_{n\geq 0}$  is k-regular.
- (b) There exists a (minimal) linear representation  $(u, \mu, v)$  on the alphabet  $\Sigma_k$  such that  $a_{[w]_k} = u\mu(w)v$  for all words  $w \in \Sigma_k^*$ .

*Proof.* The result is proved in [8, Theorem 16.2.3].

A power series  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[\![z]\!]$  is said to be *k-automatic*, respectively *k-regular*, if the sequence  $(a_n)_{n\geq 0}$  is *k*-automatic, respectively *k*-regular.

# 3.3. Becker power series

The connection between k-regular sequences in the sense of Allouche and Shallit and coefficients of k-Mahler power series was studied by Becker, who proved that k-regular power series are k-Mahler [14, Theorem 1]. He also showed that the converse is false in general: a k-Mahler power series need *not* be k-regular [14, Proposition 1]. However, he did obtain a partial converse. This motivates the next definition.

<span id="page-9-3"></span>**Definition 3.6.** A power series  $f(z) \in K[\![z]\!]$  is a k-Becker function (or, in short, is k-Becker) if there exist a positive integer d and polynomials  $p_1(z), \ldots, p_d(z) \in K[z]$  such that

$$f(z) = p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}).$$

<span id="page-9-1"></span>**Theorem 3.7** ([14, Theorem 2]). If  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[[z]]$  is a k-Becker power series, then it is k-regular.

In view of these results, one may also ask for a precise characterization of k-regular power series in terms of k-Becker power series. This gives rise to a conjecture of Becker, recently settled in [\[16\]](#page-45-6), and discussed in Section [10.](#page-31-0) For Mahler functions, there exists the following useful decomposition due to Dumas.

<span id="page-10-0"></span>Theorem 3.8 ([\[23,](#page-45-12) Théorème 31, p. 153]). *Let* f .z/ <sup>2</sup> <sup>K</sup>Jz<sup>K</sup> *be* <sup>k</sup>*-Mahler satisfying an equation*

$$p_0(z)f(z) + p_1(z)f(z^k) + \dots + p_d(z)f(z^{k^d}) = 0$$

*with* p0.z/; : : : ; p<sup>d</sup> .z/ 2 KŒz *and* p0.0/ D 1*. Then*

$$f(z) = \frac{g(z)}{\prod_{i=0}^{\infty} p_0(z^{k^i})},$$

*where* g.z/ <sup>2</sup> <sup>K</sup>Jz<sup>K</sup> *is a* <sup>k</sup>*-Becker power series.*

# *3.4. The Mahler denominator*

As is already hinted at by Becker's result, the polynomial p0.z/ in a Mahler equation [\(1.1\)](#page-1-0) will play a prominent role in our arguments. This prompts the following definition.

Definition 3.9. Let f .z/ <sup>2</sup> <sup>K</sup>Jz<sup>K</sup> be a <sup>k</sup>-Mahler power series, and let

$$\mathfrak{F} = \left\{ p(z) \in K[z] : p(z)f(z) \in \sum_{i=1}^{\infty} K[z]f(z^{k^i}) \right\}.$$

The k*-Mahler denominator* of f .z/ is the unique generator d.z/ 2 KŒz of the ideal I, with the lowest non-zero coefficient of d.z/ being 1.

Since KŒz is a principal ideal domain, there indeed exists such a generator. Observe that f .z/ is k-Becker if and only if d.z/ 1. It is tempting to hope that the k-Mahler denominator is equal to the polynomial p0.z/ in the minimal k-Mahler equation, that is, the equation

$$p_0(z)f(z) + p_1(z)f(z^k) + \dots + p_d(z)f(z^{k^d}) = 0$$

with p0.z/p<sup>d</sup> .z/ ¤ 0, minimal d, and coprime p0.z/; : : : ; p<sup>d</sup> .z/. While this is often the case, in general this is *not* so. See Example [3.10](#page-10-1) for a counterexample. By definition d.z/ divides p0.z/. It is tempting to hope that, to determine the types of roots of d.z/, it suffices to consider those of p0.z/. Unfortunately, this hope is also thwarted by the following example.

# <span id="page-10-1"></span>Example 3.10. The equation

$$(z - 1/2) f(z) - (z - 1/8)(z^3 - 1/2) f(z^3) = 0$$

has only one non-zero solution (up to a scalar) and is minimal with respect to this solution. However, this solution is k-regular because

$$f(z) = (z - 1/8)(z^2 + 1/2z + 1/4)(z^9 - 1/2)f(z^9).$$

The expected pole at 1=2 disappears after one iteration of the equation.

We will see with Theorems 6.1 and 7.1 that locating the roots of the k-Mahler denominator provides a characterization of those k-Mahler functions with  $h(a_n) \in O(\log^2 n)$  and with  $h(a_n) \in O(\log n)$ . However, given a Mahler function with  $h(a_n) \in O(\log n)$ , its Mahler denominator is irrelevant in determining whether  $h(a_n) \in O(\log \log n)$  or  $h(a_n) \in O(1)$ . For instance, all the three 2-regular functions

$$\prod_{n=0}^{\infty} (1 - z^{2^n}), \quad \sum_{n=0}^{\infty} b_n z^n, \quad \left(\frac{1}{1 - z}\right)^2,$$

where we let  $b_n$  denote the number of 0's in the binary expansion of n (with  $b_0 = 1$ ), have a trivial Mahler denominator (i.e., b(z) = 1). However, their coefficients have height in O(1),  $O \cap \Omega(\log \log n)$ , and  $O \cap \Omega(\log n)$ , respectively.

#### <span id="page-11-0"></span>4. Background about Mahler's method

Let us consider a linear k-Mahler system

<span id="page-11-1"></span>
$$\begin{pmatrix} f_1(z) \\ \vdots \\ f_d(z) \end{pmatrix} = A(z) \begin{pmatrix} f_1(z^k) \\ \vdots \\ f_d(z^k) \end{pmatrix}, \tag{4.1}$$

where A(z) is a matrix in  $\operatorname{GL}_d(\overline{\mathbb{Q}}(z))$  and  $f_1(z), \ldots, f_d(z) \in \overline{\mathbb{Q}}[\![z]\!]$ . There exists a number field K such that the  $f_i(z)$ 's belong to  $K[\![z]\!]$  and  $A(z) \in \operatorname{GL}_d(K(z))$ . Let V be a place of K and  $|\cdot|_V$  be an absolute value associated with V. As before, we let  $K_V$  denote the completion of K with respect to the absolute value  $|\cdot|_V$ . We also let  $C_V$  denote the completion of the algebraic closure of K, and K the algebraic closure of K in  $C_V$ .

**Definition 4.1.** A point  $\alpha \in C_v$  is called *singular* with respect to (4.1) if there exists a non-negative integer n such that  $\alpha^{k^n}$  is a pole of one of the coefficients of the matrix A(z) or of the matrix  $A^{-1}(z)$ . We say that  $\alpha$  is *regular* otherwise, that is,  $\alpha$  is regular if both  $A(\alpha^{k^n})$  and  $A^{-1}(\alpha^{k^n})$  are well-defined for every non-negative integer n.

We recall that the power series  $f_1(z), \ldots, f_d(z)$  are meromorphic in the open unit disc of  $C_v$  and analytic in some neighborhood of the origin. Moreover, if  $\alpha$  is a regular point such that  $|\alpha|_v < 1$ , then the functions  $f_1(z), \ldots, f_d(z)$  are well-defined at  $\alpha$ . We also recall that given a field K, and elements  $a_1, \ldots, a_m$  in some field extension of K, the notation  $\operatorname{tr.deg}_K(a_1, \ldots, a_m)$  stands for the transcendence degree over K of the field extension  $K(a_1, \ldots, a_m)$ .

<span id="page-11-2"></span>**Theorem 4.2.** Let  $f_1(z), \ldots, f_d(z) \in K[\![z]\!]$  be related by a Mahler system of the form (4.1). Let  $\alpha \in \overline{K}$  with  $0 < |\alpha|_{\mathsf{v}} < 1$  be a regular point with respect to this system. Then

$$\operatorname{tr.deg}_{\overline{K}}(f_1(\alpha), \dots, f_d(\alpha)) = \operatorname{tr.deg}_{\overline{K}(z)}(f_1(z), \dots, f_d(z)).$$

In the case where jj<sup>v</sup> is the usual absolute value on C, this classical result is due to Nishioka [\[37\]](#page-46-5). The proof of Nishioka is based on some techniques from commutative algebra introduced in the framework of algebraic independence by Nesterenko in the late seventies. Recently, Fernandes [\[26\]](#page-45-15) observed that Theorem [4.2](#page-11-2) can also be deduced from a general algebraic independence criterion due to Philippon [\[40,](#page-46-6) [41\]](#page-46-7). This allows her to extend Nishioka's theorem to the framework of function fields of positive characteristic. Using the fact that the criteria obtained by Philippon also apply to any absolute value associated with a place of a number field (see for instance [\[40,](#page-46-6) Theorem 2.11]), we can argue exactly as in [\[26,](#page-45-15) proof of Theorem 1.3] to prove Theorem [4.2.](#page-11-2)

<span id="page-12-0"></span>Theorem 4.3. *Let* <sup>f</sup>1.z/; : : : ; f<sup>d</sup> .z/ <sup>2</sup> <sup>K</sup>Jz<sup>K</sup> *be related by a Mahler system of the form* [\(4.1\)](#page-11-1)*. Let* ˛ 2 K *with* 0 < j˛j<sup>v</sup> < 1 *be a regular point for this system. Then for all homogeneous polynomials* P .X1; : : : ; X<sup>d</sup> / 2 KŒX1; : : : ; X<sup>d</sup> *such that*

$$P(f_1(\alpha), \ldots, f_d(\alpha)) = 0,$$

*there exists* Q.z; X1; : : : ; X<sup>d</sup> / 2 KŒz; X1; : : : ; X<sup>d</sup> *, homogeneous in* X1; : : : ; X<sup>d</sup> *, such that*

$$Q(z, f_1(z), \dots, f_d(z)) = 0$$

*and*

$$Q(\alpha, X_1, \dots, X_d) = P(X_1, \dots, X_d).$$

*Proof.* In the case where jj<sup>v</sup> is the usual absolute value on C, this result is due to Adamczewski and Faverjon [\[5,](#page-44-1) Theorem 1.4]. It is obtained as a consequence of the main result of Philippon [\[42\]](#page-46-2), which itself is based on Nishioka's theorem. The strategy to deduce this result from Nishioka's theorem is detailed in [\[5,](#page-44-1) Proposition 3.1]. The arguments are based on basic facts from commutative algebra that also apply to our more general framework. The main two ingredients that we have to be careful about are the following ones.

- (i) A result by Krull saying that if p is a homogeneous ideal in KŒz; X0; : : : ; X<sup>d</sup> that is absolutely prime, then for all but finitely many ˛ 2 K, the ideal ev˛.p/ is a prime ideal of KŒX0; : : : ; X<sup>d</sup> . Here, we let ev˛W KŒz ! K denote the evaluation map at z D ˛. See [\[30\]](#page-45-16).
- (ii) The fact that the field extension L WD K.z/.f1.z/;: : :; f<sup>d</sup> .z// is regular, which means that an element of L is algebraic over K.z/ if and only if it belongs to K.z/.

We can use (i) in our framework, for Krull proved his result for any base field K. To prove that (ii) also holds true in our framework, we need to know that a k-Mahler function in <sup>K</sup>Jz<sup>K</sup> is either rational or transcendental over K.z/. There are several proofs for this result. For instance, [\[38,](#page-46-8) Theorem 5.1.7] provides a proof in the case where K is any field of characteristic 0. Then we can argue exactly as in [\[5,](#page-44-1) proof of Lemma 3.2] to deduce that the field extension K.z/.f1.z/; : : : ; f<sup>d</sup> .z// is regular.

<span id="page-12-1"></span>As a corollary of Theorem [4.3,](#page-12-0) we deduce the following result.

**Corollary 4.4.** Let  $f_1(z), \ldots, f_d(z) \in K[\![z]\!]$  be related by a Mahler system of the form (4.1). Assume that  $f_1(z), \ldots, f_d(z)$  are linearly independent over  $\overline{K}(z)$ . Then there exists a real number r, 0 < r < 1, such that for every  $\alpha \in \overline{K}$  with  $0 < |\alpha|_{\mathsf{v}} < r$ , the numbers  $f_1(\alpha), \ldots, f_d(\alpha)$  are well-defined and linearly independent over  $\overline{K}$ .

*Proof.* We first observe that if r is small enough, then  $\alpha$  is a regular point with respect to (4.1) and the numbers  $f_1(\alpha), \ldots, f_d(\alpha)$  are thus well-defined. Then the result follows directly from Theorem 4.3.

#### <span id="page-13-0"></span>5. Generic upper bound

To prove (1) of Theorem 1.1, giving a general upper bound on  $h(a_n)$  for a Mahler function  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$ , we use a classical recursion for the sequence  $(a_n)_{n\geq 0}$  that is deduced from the Mahler equation. Since this is somewhat lengthy and the proof of the upper bound for  $h(a_n)$  in case (2) of Theorem 1.1, where we assume  $h(a_n) \in o(n)$ , works similarly, we establish both these bounds at the same time.

We need the following lemma. For archimedean absolute values, a more general result for finitely generated semigroups of matrices can be found in [15].

<span id="page-13-1"></span>**Lemma 5.1.** Let d be a positive integer. Let  $|\cdot|$  be an absolute value on  $\overline{\mathbb{Q}}$ , and let  $||\cdot||$  be an operator norm on  $\overline{\mathbb{Q}}^{d\times d}$  with respect to  $|\cdot|$ . Let  $A\in\overline{\mathbb{Q}}^{d\times d}$  be a matrix such that  $|\lambda|\leq 1$  for every eigenvalue  $\lambda$  of A. Then

$$||A^n|| \in \begin{cases} O(n^{d-1}) & \text{if } |\cdot| \text{ is archimedean,} \\ O(1) & \text{if } |\cdot| \text{ is non-archimedean.} \end{cases}$$

*Proof.* It suffices to show the claim for a Jordan block  $\lambda \cdot I + N \in \overline{\mathbb{Q}}^{s \times s}$  where  $s \leq d$ , where  $|\lambda| \leq 1$ , and where N is the  $s \times s$  matrix with ones on the superdiagonal and zeroes everywhere else. Then  $N^i$  is the matrix that has ones on the ith superdiagonal and zeroes everywhere else, with  $N^i = 0$  for  $i \geq s$ . Thus

$$(\lambda \cdot I + N)^n = \sum_{i=0}^{s-1} \binom{n}{i} \lambda^{n-i} N^i \quad \text{for } n \ge s.$$

Now

$$\|(\lambda \cdot I + N)^n\| \le C \max\left(1, \left| \binom{n}{s-1} \right| \right)$$

for some constant C, and the claim follows.

<span id="page-13-2"></span>**Proposition 5.2.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. Then the following properties hold.

- (1)  $h(a_n) \in O(n)$ .
- <span id="page-13-3"></span>(2) Suppose in addition that all roots of the k-Mahler denominator of f(z) are contained in  $\{0\} \cup \mathcal{U}$ . Then  $h(a_n) \in O(\log^2 n)$ .

*Proof.* We may assume  $f(z) \neq 0$ . The series f(z) satisfies a k-Mahler equation

$$p_0(z) f(z) = p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d})$$

with  $p_0(z)=\mathfrak{b}(z)$  the k-Mahler denominator and  $d\geq 1$ . Extend the sequence  $a_n$  to rational indices by setting  $a_r=0$  for all  $r\in\mathbb{Q}\setminus\mathbb{Z}_{\geq 0}$ . Let  $s=\max\{\deg p_i(z):i\in 0,\ldots,d\}$ . Let  $p_0(z)=z^m(1+\alpha_1z+\cdots+\alpha_{s-m}z^{s-m})$  with  $\alpha_1,\ldots,\alpha_{s-m}\in\overline{\mathbb{Q}}$ , and, for  $i\in\{1,\ldots,d\}$ , let  $p_i(z)=\sum_{j=0}^s\beta_{i,j}z^j$  with  $\beta_{i,j}\in\overline{\mathbb{Q}}$ . Comparing coefficients in the Mahler equation, we have

$$a_{n-m} + \sum_{j=1}^{s-m} \alpha_j a_{n-m-j} = \sum_{i=1}^d \sum_{j=0}^s \beta_{i,j} a_{\frac{n-j}{k^i}}$$
 for  $n \in \mathbb{Z}$ .

Shifting the indices by m, we obtain

<span id="page-14-0"></span>
$$a_n = \sum_{i=1}^{s-m} -\alpha_i a_{n-j} + \sum_{i=1}^{d} \sum_{j=0}^{s} \beta_{i,j} a_{\frac{n+m-j}{k^i}} \quad \text{for } n \in \mathbb{Z}.$$
 (5.1)

If n > m, then  $n > (n+m)/2 \ge (n+m-j)/k^i$  for  $i \ge 1$  and  $j \ge 0$ . Thus, (5.1) allows the recursive computation of  $a_n$  for n > m from  $a_0, \ldots, a_m$ . We now write this as a matrix equation. For  $i \in \{0, \ldots, d\}$ , let

<span id="page-14-1"></span>
$$\mathbf{a}_{i}(n) := \begin{pmatrix} a_{n/k^{i}} \\ a_{(n-1)/k^{i}} \\ \vdots \\ a_{(n-s)/k^{i}} \end{pmatrix}. \tag{5.2}$$

Let  $A, B_1, \ldots, B_d \in \overline{\mathbb{Q}}^{(s+1)\times (s+1)}$  be given by

$$B_{i} = \begin{pmatrix} \beta_{i,0} & \beta_{i,1} & \dots & \beta_{i,s} \\ 0 & 0 & \dots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \dots & 0 \end{pmatrix} \quad \text{and} \quad A = \begin{pmatrix} -\alpha & 0 \\ I_{s \times s} & 0_{s \times 1} \end{pmatrix},$$

where  $\boldsymbol{\alpha} = (\alpha_1, \dots, \alpha_{s-m}, 0, \dots, 0) \in \overline{\mathbb{Q}}^{1 \times s}$ ,  $I_{s \times s}$  is the  $s \times s$  identity matrix, and  $0_{s \times 1}$  is the  $s \times 1$  matrix of zeroes. The characteristic polynomial of A is  $z^{s+1} + \alpha_1 z^s + \dots + \alpha_{s-m} z^{m+1} = z^{m+s+1} p_0(1/z) \in \overline{\mathbb{Q}}[z]$ .

Now

$$\mathbf{a}_0(n) = A\mathbf{a}_0(n-1) + \sum_{i=1}^d B_i\mathbf{a}_i(n+m) \text{ for } n > m.$$

Fix  $n_0 > m$ . Recursively substituting for  $\mathbf{a}_0(n-j)$ , for  $n \ge n_0$  we get

$$\mathbf{a}_0(n) = A^{n-n_0} \mathbf{a}_0(n_0) + \sum_{i=0}^{n-n_0-1} \sum_{i=1}^d A^j B_i \mathbf{a}_i(n+m-j).$$

The recursion formula for  $(a_n)_{n\geq 0}$  implies that there is a number field K containing all  $\alpha_i$ ,  $\beta_{i,j}$  and  $a_n$  for  $n\geq 0$ . For each place v of K, let  $|\cdot|_v$  be the corresponding absolute value and let  $\|\cdot\|_v$  be the induced maximum norm. We also write  $\|\cdot\|_v$  for the operator norm on  $K^{(s+1)\times (s+1)}$ . Let  $\varepsilon_v(n)=n$  if v is archimedean, and  $\varepsilon_v(n)=1$  if v is non-archimedean. Then

<span id="page-15-0"></span>
$$\|\mathbf{a}_{0}(n)\|_{\mathsf{v}} \leq \varepsilon_{\mathsf{v}}(dn) \cdot \max\{\|A^{n-n_{0}}\|_{\mathsf{v}} \cdot \|\mathbf{a}_{0}(n_{0})\|_{\mathsf{v}}, \|A^{j}\|_{\mathsf{v}} \cdot \|B_{i}\|_{\mathsf{v}} \cdot \|\mathbf{a}_{i}(n+m-j)\|_{\mathsf{v}}\},$$
(5.3)

where  $i \in \{1, \ldots, d\}$  and  $j \in \{0, \ldots, n-n_0-1\}$ . Let S be the *finite* set consisting of all places v that are archimedean or for which  $\|A\|_v > 1$ , or  $|a_n|_v > 1$  for some  $n \in \{0, \ldots, n_0\}$ , or  $\|B_i\|_v > 1$  for some  $i \in \{1, \ldots, d\}$ . Note that, for  $v \notin S$ , also  $\|A^n\|_v \le \|A\|_v^n \le 1$  for all  $n \ge 1$ . If  $v \notin S$ , then, by induction, the bound in (5.3) implies  $|a_n|_v \le \|\mathbf{a}_0(n)\|_v \le 1$  for all  $n \ge n_0$ . Therefore

$$h(a_n) = \log \prod_{\mathbf{v} \in S} \max \{1, |a_n|_{\mathbf{v}}\}.$$

To show the claims, it suffices to obtain suitable bounds on  $|a_n|_v$  for  $v \in S$ . We first prove the bound in (1).

Let  $v \in S$ . We show  $|a_n|_v \le c^n$  for some  $c \in \mathbb{R}_{\ge 1}$  and all  $n \ge 1$ . First enlarge  $n_0 > m$  and pick  $c_0 \in \mathbb{R}_{\ge 1}$  so that  $d \cdot n \cdot c^{1+m/2} \le c^{n/6}$  for all  $c \in \mathbb{R}_{\ge c_0}$  and  $n \ge n_0$ . Let  $c \in \mathbb{R}_{\ge c_0}$  be sufficiently large so that  $|a_n|_v \le c$  for all  $n \in \{1, \ldots, n_0\}$  and so that  $||B_i||_v \le c$  for all  $i \in \{1, \ldots, d\}$ . Enlarging c further, also suppose  $||A||_v \le c^{1/3}$ , so that  $||A^n||_v \le c^{n/3}$ .

We proceed by induction on n. For  $1 \le n \le n_0$  the claim is true by choice of c. For  $n > n_0$ , the inequality (5.3) gives

$$\|\mathbf{a}_0(n)\|_{\mathsf{v}} \leq \varepsilon_{\mathsf{v}}(dn) \cdot c^{(n-n_0)/3} \cdot \max\{\|\mathbf{a}_0(n_0)\|_{\mathsf{v}}, \|B_i\|_{\mathsf{v}} \cdot \|\mathbf{a}_i(n+m-j)\|_{\mathsf{v}}\},$$

where  $i \in \{1, ..., d\}$  and  $j \in \{0, ..., n - n_0 - 1\}$ . By induction hypothesis, we can use (5.2) to estimate  $\|\mathbf{a}_i(n+m-j)\|_{\mathsf{V}} \le c^{(n+m)/k} \le c^{(n+m)/2}$ , and therefore

$$\|\mathbf{a}_0(n)\|_{\mathsf{v}} \leq dn \cdot c^{(n-n_0)/3} \cdot c \cdot c^{(n+m)/2} = dn c^{1+m/2} \cdot c^{-n_0/3} \cdot c^{5n/6} \leq c^n.$$

Thus  $|a_n|_{\mathsf{v}} \leq c^n$ , as claimed.

To show (2), we now assume in addition that all roots of  $p_0(z)$  are contained in  $\{0\} \cup \mathcal{U}$ . Let  $v \in S$ . We show that there exists  $c \in \mathbb{R}_{\geq 1}$  such that  $|a_n|_v \leq n^{c \log n}$  for all sufficiently large n. To this end, first note that we may choose  $c_0 \in \mathbb{R}_{\geq 1}$  and enlarge  $n_0 > m$  so that  $dc^3n^{s+1} \leq n^{c \log(n)}$  for all  $n \geq n_0$  and  $c \geq c_0$ . Now let  $c \in \mathbb{R}_{\geq c_0}$  be sufficiently large so that  $|a_n|_v \leq c$  for all  $n \in \{1, \ldots, n_0\}$  and  $||B_i||_v \leq c$  for all  $i \in \{1, \ldots, d\}$ . By our assumption on the roots of  $p_0(z)$ , all the eigenvalues of A are contained in  $\{0\} \cup \mathcal{U}$ . Thus  $||A^n||_v \in O(n^s)$  by Lemma 5.1, and we can also assume  $||A^n||_v \leq cn^s$  for  $n \geq 1$ , enlarging c if necessary.

Since  $k \ge 2 > 1 + m/n_0$ , enlarging c further, we may also assume

$$c(\log k - \log(1 + m/n_0)) > s + 1$$

and even  $dc^2 \le n_0^{c(\log k - \log(1 + m/n_0)) - (s+1)}$ . Then  $dc^2 \le n^{c(\log k - \log(1 + m/n)) - (s+1)}$  for all  $n \ge n_0$ .

We show  $\|\mathbf{a}_0(n)\|_{\mathsf{v}} \le n^{c \log n}$  for all  $n \ge n_0$  by induction. Let  $n \ge n_0$ . The bound (5.3) gives

$$\|\mathbf{a}_0(n)\|_{\mathsf{v}} \leq \varepsilon_{\mathsf{v}}(dn)cn^s \cdot \max\{\|\mathbf{a}_0(n_0)\|_{\mathsf{v}}, \|B_i\|_{\mathsf{v}} \cdot \|\mathbf{a}_i(n+m-j)\|_{\mathsf{v}}\},$$

where  $i \in \{1, ..., d\}$  and  $j \in \{0, ..., n - n_0 - 1\}$ . By induction hypothesis, we can use (5.2) to estimate

$$\|\mathbf{a}_i(n+m-j)\|_{\mathsf{v}} \leq \max\left\{c, \left(\frac{n+m}{k}\right)^{c\log(\frac{n+m}{k})}\right\}.$$

With the latter bound of the maximum,

$$\|\mathbf{a}_{0}(n)\|_{\mathsf{v}} \leq dc n^{s+1} \cdot c \cdot \left(\frac{n+m}{k}\right)^{c \log(\frac{n+m}{k})} \leq dc^{2} n^{s+1+c \log(\frac{n+m}{k})}$$

$$< dc^{2} n^{s+1+c \log n+c \log(1+m/n)-c \log k} < n^{c \log n};$$

in case  $\|\mathbf{a}_i(n+m-j)\|_{\mathsf{v}} \le c$  we have

$$\|\mathbf{a}_0(n)\|_{\mathsf{V}} \le dc^3 n^{s+1} \le n^{c \log n}.$$

We have thus established the general growth bound for the coefficients of a Mahler function: the height of the nth coefficient is at most linear in n.

# 6. First gap: characterization of totally analytic Mahler functions

In this section, we characterize k-Mahler functions  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  with  $h(a_n) \in o(n)$ . Let  $f(z) \in \overline{\mathbb{Q}}[\![z]\!]$  be an M-function. There exists a number field K such that  $f(z) \in K[\![z]\!]$ , and for every place v of K, we may consider f(z) as a power series over the algebraic closure  $C_v$  of the completion  $K_v$ . Then f(z) has a positive radius of convergence, and it is meromorphic in the open unit disk of  $C_v$ . Moreover, for all but finitely many places of K, the radius of convergence of f(z) is equal to 1. Hence, an M-function is globally analytic. We say that f(z) is totally analytic if, for every place v of K, f(z) is analytic in the open unit disk of  $C_v$ .

<span id="page-16-0"></span>**Theorem 6.1.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. The following statements are equivalent.

- <span id="page-16-1"></span>(a)  $h(a_n) \in o(n)$ .
- <span id="page-16-3"></span>(b) Every non-zero root of the k-Mahler denominator of f(z) belongs to  $\mathcal{U}$  (i.e., is a root of unity).
- <span id="page-16-2"></span>(c) The power series f(z) is totally analytic.
- <span id="page-16-4"></span>(d)  $h(a_n) \in O(\log^2 n)$ .

The crucial step here lies in showing that all roots of the k-Mahler denominator are contained in  $\{0\} \cup \mathcal{U}$ . This relies on the deep results on Mahler's method by Nishioka, Philippon, Fernandes, as well as by Adamczewski and Faverjon that were recalled in Section 4. But first we need the following easy lemma.

<span id="page-17-1"></span>**Lemma 6.2.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a power series that is not a polynomial. If  $h(a_n) \in o(n)$ , then f(z) has radius of convergence 1 for every absolute value of  $\overline{\mathbb{Q}}$ .

*Proof.* Fix an absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$ , and let

$$\rho = \left(\limsup_{n \to \infty} \sqrt[n]{|a_n|}\right)^{-1} \in \mathbb{R}_{\geq 0} \cup \{\infty\}$$

be the radius of convergence of f(z).

We show  $\rho=1$  by contradiction. Suppose first  $\rho>1$ . Choose  $\rho'\in\mathbb{R}_{>0}$  with  $1<\rho'<\rho$ . Since  $\limsup_{n\to\infty}\sqrt[n]{|a_n|}=1/\rho<1/\rho'$ , we have  $|a_n|\le (1/\rho')^n$  for all sufficiently large n. Since f is not a polynomial, there exist infinitely many such n with  $a_n\ne 0$ , and for these  $|a_n^{-1}|\ge (\rho')^n$ . One has  $h(a_n)=h(a_n^{-1})$  as a consequence of the product formula. It follows that  $h(a_n)=h(a_n^{-1})\ge \log|a_n^{-1}|\ge n\log\rho'$ , in contradiction to our assumption.

Suppose now  $\rho < 1$ , and choose  $\rho < \rho' < 1$ . Then, for all  $n_0 \ge 0$ , there exists an  $n \ge n_0$  such that  $|a_n| \ge (1/\rho')^n$ . Hence  $h(a_n) \ge \log |a_n| \ge n \log(1/\rho')$  again yields a contradiction.

We also require the notion of Cartier operators in the next proof.

<span id="page-17-3"></span>**Definition 6.3.** For every  $r \in \Sigma_k$ , we define a *Cartier operator*  $\Delta_r : \overline{\mathbb{Q}}[\![z]\!] \to \overline{\mathbb{Q}}[\![z]\!]$  by

$$\Delta_r \Big( \sum_{n=0}^{\infty} a_n z^n \Big) = \sum_{n=0}^{\infty} a_{kn+r} z^n.$$

Note that if  $p(z) \in \overline{\mathbb{Q}}[z]$ , then  $\deg(\Delta_r(p(z))) \leq (\deg p)/k$ . Moreover, if  $j \geq 1$ , then a short computation yields

$$\Delta_r(p(z)f(z^{k^j})) = \Delta_r(p(z)) \cdot f(z^{k^{j-1}}).$$

<span id="page-17-2"></span>**Proposition 6.4.** Let  $f(z) \in \overline{\mathbb{Q}}[\![z]\!]$  be k-Mahler and let  $\mathfrak{d}(z) \in \overline{\mathbb{Q}}[\![z]\!]$  be its k-Mahler denominator. If  $\lambda \in \overline{\mathbb{Q}}$  is a root of  $\mathfrak{d}(z)$ , and  $|\cdot|$  is an absolute value on  $\overline{\mathbb{Q}}$  with  $0 < |\lambda| < 1$ , then the radius of convergence of f(z) with respect to this absolute value is strictly less than 1.

*Proof.* Let us first consider a minimal homogeneous equation associated with f(z):

<span id="page-17-0"></span>
$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0.$$
 (6.1)

By minimal, we mean that  $p_0(z)p_d(z) \neq 0$ , that d is minimal, and that  $p_0(z), \ldots, p_d(z) \in \overline{\mathbb{Q}}[z]$  are relatively prime. If f(z) = 0, then we can take d = 0 and  $p_0(z) = 1$ . Thus also  $\delta(z) = 1$  and the claim is trivially true. We may assume  $f(z) \neq 0$ , so that  $d \geq 1$ .

As in Section 4, we can assume that there exists a number field K containing  $\lambda$  and all coefficients of f(z) as well as the coefficients of the polynomials  $p_0(z), \ldots, p_d(z)$ . Further,  $|\cdot|$  on K arises from a place v of K, and  $C_v$  is the algebraic closure of the completion  $K_v$ , with  $\overline{K}$  denoting the algebraic closure of K inside  $C_v$ .

We claim that  $f(z), \ldots, f(z^{k^{d-1}})$  are linearly independent over  $\overline{K}(z)$ . By way of contradiction, suppose that this is not the case. Then there exist  $q_0(z), \ldots, q_{d-1}(z) \in \overline{K}[z]$ , not all zero, such that

$$q_0(z) f(z) + \dots + q_{d-1}(z) f(z^{k^{d-1}}) = 0.$$

Since the coefficients of  $q_0(z), \ldots, q_d(z)$  are all algebraic over  $\mathbb{Q}$ , we can assume  $q_0(z), \ldots, q_d(z) \in \overline{\mathbb{Q}}[z]$ . Let  $t \in \{0, \ldots, d-1\}$  be minimal with  $q_t(z) \neq 0$ , say  $q_t(z) = \sum_{j=m}^{M} b_j z^j$  with  $b_m, b_M \neq 0$ . Let  $m = \sum_{\nu=0}^{\infty} k^{\nu} m_{\nu}$  with  $m_{\nu} \in \Sigma_k$  be the base-k expansion of m (with all but finitely many  $m_{\nu}$  being zero). Setting  $\Delta = \Delta_{m_t} \circ \cdots \circ \Delta_{m_0}$ , we see  $\Delta(q_t(z)) \neq 0$ . Then

$$\Delta(q_t(z)) f(z) + \dots + \Delta(q_{d-1}(z)) f(z^{k^{d-1-t}}) = 0$$

is a k-Mahler equation for f(z), contradicting the minimality of d. Therefore  $f(z), \ldots, f(z^{k^{d-1}})$  must be linearly independent over  $\overline{K}(z)$ , as claimed.

Now

$$\begin{pmatrix} f(z) \\ \vdots \\ f(z^{k^{d-1}}) \end{pmatrix} = A(z) \begin{pmatrix} f(z^k) \\ \vdots \\ f(z^{k^d}) \end{pmatrix}$$

with

$$A(z) = \begin{pmatrix} -\frac{p_1(z)}{p_0(z)} & -\frac{p_2(z)}{p_0(z)} & \cdots & -\frac{p_{d-1}(z)}{p_0(z)} & -\frac{p_d(z)}{p_0(z)} \\ 1 & 0 & \cdots & 0 & 0 \\ 0 & 1 & \ddots & \vdots & \vdots \\ \vdots & \ddots & \ddots & 0 & \vdots \\ 0 & \cdots & 0 & 1 & 0 \end{pmatrix} \in \mathrm{GL}_d(K(z)).$$

By Corollary 4.4, we see that

$$f(\lambda^{k^n}), f(\lambda^{k^{n+1}}), \dots, f(\lambda^{k^{n+d-1}})$$

are linearly independent over  $\overline{K}$ , as long as n is large enough, say  $n \ge n_0$ .

Now, iterating (6.1), we obtain an equation of the form

$$r_0(z) f(z) + r_1(z) f(z^{k^{n_0}}) + \dots + r_d(z) f(z^{k^{n_0+d-1}}) = 0,$$
 (6.2)

where we assume without any loss of generality that  $r_0(z), \ldots, r_d(z) \in K[z]$  are relatively prime. We claim that f(z) has a pole at  $\lambda$ . Let us assume by contradiction that f(z) is well-defined at  $\lambda$ . Since  $\delta(\lambda) = 0$ , it follows that  $r_0(\lambda) = 0$  and we get

$$r_1(\lambda) f(\lambda^{k^{n_0}}) + \dots + r_d(\lambda) f(\lambda^{k^{n_0+d-1}}) = 0.$$

Since  $f(\lambda^{k^{n_0}}), \ldots, f(\lambda^{k^{n_0+d-1}})$  are linearly independent over  $\overline{K}$ , all the  $r_i(z)$  should vanish at  $\lambda$ , contradicting the fact that they are relatively prime. Hence, f(z) has a pole at  $\lambda$  and its radius of convergence is therefore less than 1.

We now have the ingredients to characterize Mahler functions with  $h(a_n) \in o(n)$ .

*Proof of Theorem* 6.1. Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[z]$  be k-Mahler.

- (a) $\Rightarrow$ (c) Suppose  $h(a_n) \in o(n)$ . By Lemma 6.2 the series f(z) has radius of convergence at least 1 with respect to every absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$ .
- (c) $\Rightarrow$ (b) Suppose now f(z) has radius of convergence at least 1 with respect to every absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$ . Let  $\mathfrak{b}(z) \in \overline{\mathbb{Q}}[z]$  be the k-Mahler denominator of f(z). Suppose there exists  $\lambda \in \overline{\mathbb{Q}} \setminus \{0\}$  with  $\mathfrak{b}(\lambda) = 0$  such that  $\lambda$  is *not* a root of unity. By Kronecker's Theorem there exists an absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$  for which  $|\lambda| < 1$ . By Proposition 6.4, the series f(z) has radius of convergence strictly less than 1 for this absolute value, a contradiction.
- (b) $\Rightarrow$ (d) Suppose all roots of the *k*-Mahler denominator  $\mathfrak{b}(z) \in \overline{\mathbb{Q}}[z]$  of f(z) are contained in  $\{0\} \cup \mathcal{U}$ . Then  $h(a_n) \in O(\log^2 n)$  by Proposition 5.2 (2).

(d)
$$\Rightarrow$$
(a) Clearly  $h(a_n) \in O(\log^2 n)$  implies  $h(a_n) \in o(n)$ .

#### <span id="page-19-1"></span>7. Second gap: characterization of regular Mahler functions

In this section, we characterize Mahler functions  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  with  $h(a_n) \in o(\log^2 n)$ . The following result also proves case (b) of Theorem 1.2.

<span id="page-19-0"></span>**Theorem 7.1.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. The following statements are equivalent.

- <span id="page-19-2"></span>(a)  $h(a_n) \in o(\log^2 n)$ .
- <span id="page-19-3"></span>(b) Every non-zero root of the k-Mahler denominator of f(z) belongs to  $\mathcal{U}_k$ .
- <span id="page-19-4"></span>(c) The power series f(z) is k-regular.
- <span id="page-19-5"></span>(d)  $h(a_n) \in O(\log n)$ .

We already know that if  $h(a_n) \in o(\log^2 n)$ , then every root  $\zeta$  of the k-Mahler denominator  $\mathfrak{b}(z)$  of f(z) is in  $\{0\} \cup \mathcal{U}$ . The brunt of the work in this section lies in showing  $\zeta \in \{0\} \cup \mathcal{U}_k$ , that is, if  $\zeta \neq 0$ , then  $\zeta^{k^j} \neq \zeta$  for all j > 0. This requires a careful analysis of the asymptotics of f(z) at such a hypothetical root of  $\mathfrak{b}(z)$  to establish a contradiction.

We start with some estimates.

**Lemma 7.2.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{R}[\![z]\!]$  be a power series with non-negative coefficients. Suppose there exists  $c \in \mathbb{R}_{>0}$  with  $a_n \leq n^{c \log n}$  for all sufficiently large n. Let  $c', \varepsilon \in \mathbb{R}_{>0}$  with c' > 2c. Then there exists  $t_0 \in [0, 1)$  such that

$$\sum_{n=\lceil m\log^2 m\rceil}^{\infty} a_n t^n < \varepsilon \quad \text{for all } t \in [t_0, 1) \text{ and } m \ge c'/(1-t).$$

*Proof.* By assumption, for large n,

$$a_n t^n \le \exp(c \log^2 n + n \log t).$$

We will show that, for sufficiently large m (ensured by choice of  $t_0$ ) and  $n \ge m \log^2 m$ ,

<span id="page-20-0"></span>
$$c\log^2 n + n\log t \le \frac{1}{2}n\log t. \tag{7.1}$$

We first show how to conclude the proof using (7.1). We have  $a_n t^n \le t^{n/2}$  and

$$\sum_{n=\lceil m\log^2 m\rceil}^{\infty} a_n t^n \le \frac{t^{\lceil m\log^2 m\rceil/2}}{1-\sqrt{t}} = \frac{(1+\sqrt{t})t^{\lceil m\log^2 m\rceil/2}}{1-t} < \frac{2t^{\lceil m\log^2 m\rceil/2}}{1-t}.$$

We need to bound the right side by a constant. Using  $m \ge c'/(1-t)$  and  $t \in [0, 1)$ , we have

<span id="page-20-1"></span>
$$\log\left(\frac{2t^{\lceil m\log^2 m \rceil/2}}{1-t}\right) \le \log 2 + \frac{c'\log t}{2(1-t)}\log^2\left(\frac{c'}{1-t}\right) - \log(1-t). \tag{7.2}$$

Recall  $\lim_{t\to 1} \log t/(1-t) = -1$  and  $\log^2(c'/(1-t)) \sim \log^2(1-t)$  for  $t\to 1^-$ . Hence the right side of (7.2) tends to  $-\infty$  as  $t\to 1^-$ . Choosing  $t_0\in[0,1)$  sufficiently close to 1, we get

$$\sum_{n=\lceil m\log^2 m\rceil}^{\infty} a_n t^n \le \varepsilon \quad \text{for } t \in [t_0, 1) \text{ and } m \ge c'/(1-t).$$

It remains to show the bound in (7.1). The latter is equivalent to  $c \log^2 n + \frac{1}{2}n \log t \le 0$ . Since  $\log t \le t - 1 \le -c'/m$ , it suffices to show

$$c\log^2 n - n\frac{c'}{2m} \le 0 \quad \text{for } n \ge m\log^2 m. \tag{7.3}$$

We first show this for  $n = m \log^2 m$ . Now

$$c \log^2(m \log^2 m) - m(\log^2 m) \frac{c'}{2m} \sim (c - c'/2) \log^2 m$$

as a function in m for  $m \to \infty$ , and c - c'/2 is negative by choice of c'. Thus, for sufficiently large m, we have  $c \log^2(m \log^2 m) - m(\log^2 m) \frac{c'}{2m} \le 0$ . We can ensure a large enough m by choosing  $t_0 \in [0, 1)$  sufficiently close to 1.

Now, set  $g(n) := c \log^2 n$  and  $h(n) := n \frac{c'}{2m}$ . Then  $g'(n) = \frac{2c \log n}{n}$ , and hence

$$g'(m\log^2 m) = \frac{2c\log m + 2c\log(\log^2 m)}{m\log^2 m} \sim \frac{2c}{m\log m}.$$

Thus, choosing m sufficiently large, we may also ensure

$$g'(m\log^2 m) \le h'(m\log^2 m) = \frac{c'}{2m}.$$

<span id="page-20-2"></span>Since g(n) is concave for  $n \ge \exp(1)$ , this ensures  $g(n) \le h(n)$  for  $n \ge m \log^2 m$ . This proves (7.1) and ends the proof of the lemma.

**Lemma 7.3.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{R}[\![z]\!]$  be a power series with non-negative coefficients. Let  $a \in \mathbb{R}_{\geq 0}$  and  $b, c \in \mathbb{R}_{> 0}$ . Assume that there exist a sequence  $(t_j)_{j \geq 0} \to 1$  in [0,1) and  $m_0 \in \mathbb{Z}_{> 0}$  such that

$$f(t_j) \ge (1 - t_j)^a \exp(c \log^2 m) t_j^{mb}$$
 for all  $j \ge 0$  and  $m \ge m_0$ .

Then there exist  $c' \in \mathbb{R}_{>0}$  and infinitely many  $n \ge 1$  with  $a_n > \exp(c' \log^2 n)$ .

*Proof.* Without any loss of generality we can assume that there exists a constant c' > 2c such that  $a_n \le \exp(c' \log^2 n)$  for all sufficiently large n. Indeed, otherwise the result holds trivially. By the previous lemma, for all sufficiently large j and  $m > 3c'/(1-t_j)$ , we have

$$\sum_{n=\lceil m\log^2 m\rceil}^{\infty} a_n t_j^n \le 1.$$

Let  $m_i = \lceil 3c'/(1-t_i) \rceil$  and

$$A_j = \log((1 - t_j)^a \exp(c \log^2 m_j) t_j^{m_j b}) = a \log(1 - t_j) + c \log^2 m_j + m_j b \log t_j.$$

Then, for sufficiently large j,

$$\sum_{n=0}^{\lfloor m_j \log^2 m_j \rfloor} a_n t_j^n \ge \exp(A_j) - 1.$$

Since

$$\left(\frac{3c'}{1-t_j}+1\right)b\log t_j \leq m_j b\log t_j \leq \frac{3c'}{1-t_j}b\log t_j,$$

and  $((\log t_j)/(1-t_j))_{j\geq 0} \to -1$ , we find  $(m_j b \log t_j)_{j\geq 0} \to -3c'b$ . Since we have  $\log^2(1/(1-t_j)) = \log^2(1-t_j)$  and therefore  $\log^2 m_j \sim \log^2(1-t_j)$ , we see that  $A_j \sim c \log^2 m_j$ . Choosing j sufficiently large, we may assume

$$A_j \ge \frac{c}{2} \log^2 m_j.$$

Therefore, again restricting to large enough j for the last inequality,

$$\sum_{n=0}^{\lfloor m_j \log^2 m_j \rfloor} a_n t_j^n \ge \exp A_j - 1 \ge \exp \left(\frac{c}{4} \log^2 m_j\right).$$

By the pigeonhole principle, there exists  $0 \le n_j \le m_j \log^2 m_j$  such that

$$a_{n_j} \ge \exp\left(\frac{c}{4}\log^2 m_j\right)/(1+m_j\log^2 m_j).$$

Thus

$$\log a_{n_j} \ge \frac{c}{4} \log^2 m_j - \log(m_j \log^2 m_j + 1) \sim \frac{c}{4} \log^2 m_j.$$

We may assume  $\log a_{n_i} \ge \frac{c}{8} \log^2 m_j$ . To finish, since  $n_i \le m_i \log^2 m_j$ , we have

$$\log^2 n_j \le \log^2(m_j \log^2 m_j) \sim \log^2 m_j.$$

We may take  $\log^2 n_j \le 2\log^2 m_j$ , so that  $\log a_{n_j} \ge \frac{c}{16}\log^2 n_j$ . Since  $\log a_{n_j} \ge \frac{c}{8}\log^2 m_j$  and  $(m_j)_{j\ge 0} \to \infty$ , also  $(n_j)_{j\ge 0} \to \infty$ . Thus there are in fact infinitely many distinct such  $n_j$ .

<span id="page-22-4"></span>**Lemma 7.4.** Let  $\zeta \in \mathbb{C}$  with  $\zeta^k = \zeta$ . Let  $p(z) \in \mathbb{C}[z]$  with p(0) = 1 and  $p(\zeta) \neq 0$ . Then there exists  $c \in \mathbb{R}_{>0}$  such that, for all  $t \in [0,1)$  with  $p(\zeta t^{k^n}) \neq 0$  for all  $n \geq 0$ ,

$$\left| \left( \prod_{n=0}^{\infty} p(\zeta t^{k^n}) \right)^{-1} \right| > |1 - t|^c.$$

*Proof.* The proof is the same as the one of the lower bound in [2, Lemma 9.5 and Proposition 9.2]. Let  $\alpha_1, \ldots, \alpha_s$  denote the roots of p(z) (with multiplicity). Then

$$p(z) = (1 - \alpha_1^{-1}z) \cdots (1 - \alpha_s^{-1}z).$$

It suffices to show the claim for  $1 - \alpha_1^{-1}z$ . Suppose  $t \in [0, 1]$  is such that  $\zeta t^{k^n} \neq \alpha_1$  for all  $n \geq 0$ . Then the infinite product  $\prod_{n=0}^{\infty} (1 - \alpha_1^{-1} t^{k^n})^{-1}$  converges, and

$$\left| \prod_{n=0}^{\infty} \frac{1}{1 - \alpha_1^{-1} \zeta t^{k^n}} \right| \ge \prod_{n=0}^{\infty} \frac{1}{1 + |\alpha_1^{-1}| t^{k^n}} \ge \prod_{n=0}^{\infty} \exp(-|\alpha_1^{-1}| t^{k^n}).$$

Then, by [2, Lemma 9.4],

$$\prod_{n=0}^{\infty} \exp(-|\alpha_1^{-1}|t^{k^n}) \ge \exp\left(-|\alpha_1^{-1}|(1-1/k)^{-1}\sum_{n=1}^{\infty} \frac{t^n}{n}\right) = (1-t)^{\frac{|\alpha_1^{-1}|k}{k-1}}.$$

Let  $B(\lambda, r) \subseteq \mathbb{C}$ , respectively  $\overline{B(\lambda, r)} \subseteq \mathbb{C}$ , denote the open, respectively closed, disc of radius  $r \in \mathbb{R}_{>0}$  with center  $\lambda \in \mathbb{C}$ .

<span id="page-22-0"></span>**Lemma 7.5** (Special case of [2, Lemma 10.2]). Let  $d \in \mathbb{Z}_{>0}$ , let  $\zeta \in \mathbb{C} \setminus \{0\}$  be such that  $\zeta^k = \zeta$ , and let  $A: \overline{B(0,1)} \to \mathbb{C}^{d \times d}$  be a continuous, matrix-valued function. Assume that  $w(z) \in \mathbb{C}[\![z]\!]^d$  satisfies the equation

$$w(\lambda) = A(\lambda)w(\lambda^k)$$
 for all  $\lambda \in B(0,1)$ .

Assume also that the following properties hold.

- <span id="page-22-1"></span>(i) The coordinates of w(z) are analytic in B(0, 1).
- <span id="page-22-2"></span>(ii) The matrix  $A(\zeta)$  is not nilpotent.
- <span id="page-22-3"></span>(iii) The set  $\{w(\lambda) : \lambda \in B(0,1)\}$  is not contained in a proper vector subspace of  $\mathbb{C}^d$ .

Then there exist  $c \in \mathbb{R}_{>0}$  and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0,1) such that

$$||w(t_j\zeta)|| > |1-t_j|^c$$
 for all  $j \ge 0$ .

*Proof.* This is [2, Lemma 10.2] in the special case  $\theta = 0$ . We do not assume w(z) to be continuous in  $\overline{B(0,1)}$ , but this assumption is never used in the proof and is therefore superfluous.

<span id="page-23-0"></span>**Lemma 7.6.** Let  $b \in \mathbb{Z}_{>0}$  and  $a, a' \in \mathbb{R}$  with a' > a > 0. Then there exists  $t_0 \in [0, 1)$  such that

$$(1-t^{1/b})^a > (1-t)^{a'}$$
 for all  $t \in [t_0, 1)$ .

*Proof.* For  $t \in [0, 1)$  we have

$$1 - t = (1 - t^{1/b}) \sum_{i=0}^{b-1} t^{i/b} \le b(1 - t^{1/b}).$$

Moreover,  $(1-t)^{a'-a} < 1/b^a$  for t sufficiently close to 1. Then

$$(1-t^{1/b})^a \ge \frac{(1-t)^{a'}}{(1-t)^{a'-a}b^a} > (1-t)^{a'}.$$

Armed with these estimates, we can finally prove a further restriction on the roots of the k-Mahler denominator. This is the key step in the current section. The arguments are in many aspects very similar to those used by Adamczewski and Bell [2, §11].

<span id="page-23-1"></span>**Proposition 7.7.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{C}[[z]]$  be a k-Mahler series that is analytic in B(0,1). Let  $\zeta \in \mathcal{U}$  with  $\zeta^{k^{j_0}} = \zeta$  for some  $j_0 \geq 1$ , and let  $l = k^{j_0}$ . Suppose there exists an l-Mahler equation

$$p_0(z) f(z) = p_1(z) f(z^l) + \dots + p_d(z) f(z^{l^d}),$$

with  $p_0(z), \ldots, p_d(z) \in \mathbb{C}[z]$  coprime, with  $p_0(z)p_d(z) \neq 0$ , and such that  $p_0(\zeta) = 0$ . Then there exist  $a, b, c \in \mathbb{R}_{>0}$ ,  $m_0, n_0 \in \mathbb{Z}_{\geq 0}$ , and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0, 1) such that

$$\left|\sum_{n=0}^{\infty} a_{n+n_0} (\zeta t_j)^n\right| \ge (1-t_j)^a \exp(b \log^2 m) t_j^{mc} \quad \text{for all } j \ge 0 \text{ and } m \ge m_0.$$

*Proof.* Applying Lemma 3.1, there exist  $n_0 \ge 0$  and  $q_0(z), \dots, q_{d+1}(z) \in \mathbb{C}[z]$  such that  $a_{n_0} \ne 0$  and

$$f_0(z) = \sum_{n=0}^{\infty} a_{n+n_0} z^n$$

satisfies

$$q_0(z) f_0(z) = q_1(z) f_0(z^l) + \dots + q_{d+1} f_0(z^{l^{d+1}}),$$

with  $q_0(0) = 1$ ,  $q_0(\zeta) = 0$ , and  $q_i(\zeta) \neq 0$  for some  $i \in \{1, ..., d+1\}$ . Let  $v_i \in \mathbb{Z}_{\geq 0}$  be the order of vanishing of  $q_i(z)$  at  $\zeta$ . Define

$$r := \min \left\{ \frac{v_i + (i-1)v_0}{i} : i \in 1, \dots, d+1 \right\} \in \mathbb{Q}_{\geq 0}.$$

Since  $v_0 > 0$  and  $v_i = 0$  for some  $i \in \{1, \dots, d+1\}$ , we have  $r < v_0$ . Defining

$$g(z) := f_0(\zeta z) \prod_{n=0}^{\infty} \frac{q_0(\zeta z^{l^n})}{(1 - z^{l^n})^r}$$

we obtain

$$g(z) = \sum_{i=1}^{d+1} r_i(z)g(z^{l^i}) \quad \text{with} \quad r_i(z) = q_i(\zeta z) \frac{1}{(1-z)^r} \prod_{n=1}^{i-1} \frac{q_0(\zeta z^{l^n})}{(1-z^{l^n})^r} \in \mathbb{C}(z).$$

In the expression for  $r_i(z)$ , the denominator has roots at every  $\omega \in \mathbb{C}$  for which  $\omega^{l^{i-1}} = 1$ . If  $\omega \neq 1$ , then  $r < \nu_0$  guarantees that  $r_i(z)$  does not actually have a pole at  $\omega$ . For  $\omega = 1$ , this is ensured by  $ir \leq \nu_i + (i-1)\nu_0$ . Thus, all  $r_i(z)$  are in fact polynomials. Moreover, by choice of r, there exists an  $i_0 \in \{1, \ldots, d+1\}$  such that  $r_{i_0}(1) \neq 0$ .

**Claim.** There exist  $a \in \mathbb{R}_{>0}$  and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0,1) with

$$|g(t_j)| \ge (1 - t_j)^a.$$

*Proof of Claim.* First we deal with the degenerate case in which g(z) is constant. Then g(z) = g(0) and from the definition of g we see  $g(0) \neq 0$  since  $f_0(0) \neq 0$  and  $q_0(0) = 1$ . Choosing a = 1, any sequence  $(t_j)_{j \geq 0} \to 1$  in [0, 1) satisfies  $|g(t_j)| > 1 - t_j$  for sufficiently large j. From now on we may assume that g(z) is *not* constant.

We are going to apply Lemma 7.5. Denote by  $\|\cdot\|$  the maximum norm with respect to  $|\cdot|$ . Let  $w(z) = (g(z), g(z^l), \dots, g(z^{l^d}))^T$  and

$$A(z) = \begin{pmatrix} r_1(z) & r_2(z) & \dots & r_{d-1}(z) & r_d(z) & r_{d+1}(z) \\ 1 & 0 & \dots & 0 & 0 & 0 \\ 0 & 1 & \dots & 0 & 0 & 0 \\ \vdots & 0 & \ddots & \vdots & \vdots & \vdots \\ \vdots & \vdots & \dots & 1 & 0 & 0 \\ 0 & 0 & \dots & 0 & 1 & 0 \end{pmatrix} \in \mathbb{C}(z)^{(d+1)\times(d+1)}.$$

Then  $w(z) = A(z)w(z^l)$ . The coordinates of A(z) are polynomials and hence of course continuous. We verify the conditions of Lemma 7.5.

- (i) The coordinates of w(z) are analytic in B(0, 1) since g(z) is analytic in B(0, 1).
- (ii) The characteristic polynomial of A(z) is

$$y^{d+1} - r_1(z)y^d - \dots - r_{d+1}(z) \in \mathbb{C}(z)[y].$$

Since  $r_{i_0}(1) \neq 0$ , the matrix A(1) is not nilpotent.

(iii) Suppose that  $S = \{w(\lambda) : \lambda \in B(0,1)\}$  is contained in a proper subspace of  $\mathbb{C}^d$ . Then there exist  $\alpha_0, \ldots, \alpha_d \in \mathbb{C}$ , not all zero, such that  $\alpha_0 g(\lambda) + \cdots + \alpha_d g(\lambda^{l^d}) = 0$  for all  $\lambda \in B(0,1)$ . Since g(z) is analytic in B(0,1) this forces  $\alpha_0 g(z) + \cdots + \alpha_d g(z^{l^d}) = 0$ . But then g(z) is constant by [2, Lemma 7.9], a contradiction. Hence the set S is not contained in a proper subspace of  $\mathbb{C}^d$ .

Applying Lemma 7.5, there exist  $a \in \mathbb{R}_{>0}$  and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0,1) such that

$$||w(t_i)|| > (1 - t_i)^a$$
 for all  $j \ge 0$ .

Restricting to a subsequence and making a substitution, we may assume that there exists  $i \in [0,d]$  and  $b=l^i$  such that  $|g(t_j)| > (1-t_j^{1/b})^a$  for  $j \ge 0$ . Applying Lemma 7.6 and replacing a by a slightly larger constant, we may actually take  $|g(t_j)| > (1-t_j)^a$  for all  $j \ge 0$ .

By the result of Mahler (see Example (d) in Section 2), there exists a constant  $c \in \mathbb{R}_{>0}$  such that, for some  $m_0 \ge 0$ ,

$$\prod_{n=0}^{\infty} (1 - t_j^{l^n})^{-1} \ge \sum_{n=m_0}^{\infty} \exp(c \log^2 n) t_j^n.$$

Thus

$$\prod_{n=0}^{\infty} (1 - t_j^{l^n})^{-1} \ge \exp(c \log^2 m) t_j^m \quad \text{for all } m \ge m_0.$$

The lower bound for g(z) together with the fact that  $f_0(z)$  is analytic in B(0, 1) implies  $q_0(\zeta t_i^{l^n}) \neq 0$  for all  $n \geq 0$ . By Lemma 7.4, there exists  $a' \in \mathbb{R}_{>0}$  such that

$$\left| \prod_{n=0}^{\infty} \frac{(1-t_j^{l^n})^{\nu_0}}{q_0(\zeta t_j^{l^n})} \right| > (1-t_j)^{a'} \quad \text{for } j \text{ large enough.}$$

With  $b = v_0 - r > 0$ , we conclude, for  $m \ge m_0$ , that

$$|f_0(t_j\zeta)| = |g(t_j)| \cdot \left| \prod_{n=0}^{\infty} \frac{(1 - t_j^{l^n})^r}{q_0(\zeta t_j^{l^n})} \right| > (1 - t_j)^{a+a'} \exp(cb \log^2 m) t_j^{mb}.$$

<span id="page-25-0"></span>**Proposition 7.8.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be k-Mahler and suppose that  $h(a_n) \in o(\log^2 n)$ . Then the roots of the k-Mahler denominator of f(z) are contained in  $\{0\} \cup \mathcal{U}_k$ .

*Proof.* Let  $\delta(z)$  be the k-Mahler denominator of f(z). Suppose that  $\zeta \in \overline{\mathbb{Q}} \setminus \{0\}$  is such that  $\delta(\zeta) = 0$ . Then  $\zeta \in \mathcal{U}$  by Theorem 6.1. We have to show  $\zeta^{k^j} \neq \zeta$  for all  $j \geq 1$ .

Suppose to the contrary that  $\zeta^{k^{j_0}} = \zeta$  for some  $j_0 \ge 1$ . Let  $l = k^{j_0}$ . Then f(z) is also l-Mahler by Lemma 3.2. Let  $p_0(z), \ldots, p_d(z) \in \overline{\mathbb{Q}}[z]$  be coprime, with  $p_0(z)p_d(z) \ne 0$ , such that

$$p_0(z) f(z) = p_1(z) f(z^l) + \dots + p_d(z) f(z^{l^d}).$$

Since this is also a k-Mahler equation for f(z), the k-Mahler denominator  $\mathfrak{d}(z)$  divides  $p_0(z)$ , hence  $p_0(\zeta) = 0$ . Fix any embedding  $\overline{\mathbb{Q}} \hookrightarrow \mathbb{C}$ , and thereby an archimedean absolute value on  $\overline{\mathbb{Q}}$ . We apply Proposition 7.7 to conclude that there exist  $a, b, c \in \mathbb{R}_{>0}$ ,  $m_0, n_0 \in \mathbb{Z}_{\geq 0}$ , and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0, 1) such that

$$|f_0(\zeta t_j)| \ge (1 - t_j)^a \exp(b \log^2 m) t_j^{mc}$$
 for all  $j \ge 0$  and  $m \ge m_0$ ,

where  $f_0(z) = \sum_{n=0}^{\infty} a_{n+n_0} z^n$ . Since  $\sum_{n=0}^{\infty} |a_{n+n_0}| t^n \ge |f_0(\zeta t)|$  for  $t \in [0, 1)$ , the conditions of Lemma 7.3 are satisfied for  $\sum_{n=0}^{\infty} |a_{n+n_0}| z^n$ . Thus there exist  $c' \in \mathbb{R}_{>0}$  such that  $|a_n| \ge \exp(c' \log^2 n)$  infinitely often. Thus  $h(a_n) \notin o(\log^2 n)$ ; a contradiction.

Once we know that all roots of the k-Mahler denominator of f(z) are contained in  $\{0\} \cup \mathcal{U}_k$  it is not hard to show that f(z) is k-regular. This was shown by Dumas [23, Théorème 30]; see also [16, Proposition 2]. We recall the proof.

Keep in mind that  $\mathcal{U}_k$  consists of all roots of unity  $\zeta$  for which  $\zeta^{k^j} \neq \zeta$  for all  $j \geq 1$ . In particular,  $1 \notin \mathcal{U}_k$ . By [2, Proposition 7.8], the infinite product

$$\prod_{n=0}^{\infty} (1 - \zeta^{-1} z^{k^n})^{-1}$$

is k-regular for  $\zeta \in \mathcal{U}_k$ .

<span id="page-26-0"></span>**Proposition 7.9.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler series and suppose that  $h(a_n) \in o(\log^2 n)$ . Then f(z) is a k-regular power series.

*Proof.* Since every polynomial is k-regular, and sums of k-regular sequences are k-regular, it suffices to show the claim for  $\sum_{n=0}^{\infty} a_{n+n_0} z^n$  for some  $n_0 \ge 0$ . By Lemma 3.1 we may therefore assume b(0) = 1 for the k-Mahler denominator b(z) of f(z). By Proposition 7.8, all roots of b(z) are contained in  $\mathcal{U}_k$ . By Theorem 3.8 we can write

$$f(z) = \frac{g(z)}{\prod_{n=0}^{\infty} \delta(z^{k^n})}$$

with a k-Becker series g(z). By Theorem 3.7, the series g(z) is k-regular. Because

$$\prod_{n=0}^{\infty} (1 - \zeta^{-1} z^{k^n})^{-1}$$

is k-regular for  $\zeta \in \mathcal{U}_k$ , and products of k-regular series are k-regular, also f(z) is k-regular.

Allouche and Shallit [9, Theorem 2.10] show  $|a_n| \in O(n^c)$  for a  $\mathbb{C}$ -valued k-regular sequence. A similar argument bounds the height of the coefficients.

<span id="page-26-1"></span>**Lemma 7.10.** If 
$$f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[[z]]$$
 is k-regular, then  $h(a_n) \in O(\log n)$ .

*Proof.* For  $n \in \mathbb{Z}_{\geq 0}$ , we recall that  $\langle n \rangle_k \in \Sigma_k^*$  is the canonical base-k expansion of n. By Theorem 3.5 there exists a linear representation  $(u, \mu, v)$  (of some dimension  $d \in \mathbb{Z}_{\geq 0}$ ) such that  $a_n = u\mu(\langle n \rangle_k)v$  for all  $n \in \mathbb{Z}_{\geq 0}$ . Moreover, using basic properties of the logarithmic Weil height (see [45, Chapter 3]), we deduce that

$$h(u\mu(w)v) \in O(|w|)$$
 for  $w \in \Sigma_k^*$ .

Noting that  $|\langle n \rangle_k| \in O(\log n)$ , we obtain  $h(a_n) \in O(\log n)$ .

At this point, we are ready to prove Theorem 7.1.

*Proof of Theorem* 7.1. Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[[z]]$  be a k-Mahler function.

(a) $\Rightarrow$ (b) Suppose  $h(a_n) \in o(\log^2 n)$ . By Proposition 7.8 all roots of the k-Mahler denominator of f(z) are contained in  $\{0\} \cup \mathcal{U}_k$ .

(b) $\Rightarrow$ (c) Suppose that all roots of the k-Mahler denominator are contained in  $\{0\} \cup \mathcal{U}_k$ . Then f(z) is k-regular by Proposition 7.9.

(c) $\Rightarrow$ (d) Suppose f(z) is k-regular. Then  $h(a_n) \in O(\log n)$  by Lemma 7.10.

(d)
$$\Rightarrow$$
(a) Clearly  $h(a_n) \in O(\log n)$  implies  $h(a_n) \in O(\log^2 n)$ .

#### 8. Third gap: word-convolution products of automatic sequences

In this section, we characterize Mahler functions  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \mathbb{Q}[\![z]\!]$  with  $h(a_n) \in o(\log n)$ . The arguments are similar to the ones used in [15, 18]. As before, we actually prove a more extensive characterization involving a structural property.

Before stating the main result of this section, we first recall the definition of the word-convolution product following [18].

**Definition 8.1.** Given two sequences of complex numbers  $(a(n))_{n\geq 0}$  and  $(b(n))_{n\geq 0}$ , their word-convolution product is the sequence  $a\star_w b$  defined by

$$a \star_w b(n) = \sum_{j=0}^s a([i_1 \cdots i_j]_k)b([i_{j+1} \cdots i_s]_k),$$

where  $\langle n \rangle_k = i_1 \cdots i_s \in \Sigma_k^*$ .

We also need the notion of tame semigroup of matrices.

**Definition 8.2.** Let d be a positive integer. A semigroup  $S \subseteq K^{d \times d}$  of matrices is *tame* if all eigenvalues of all matrices  $A \in S$  are contained in  $\{0\} \cup \mathcal{U}$ .

We are now ready to state the main result of this section. We already know that a k-Mahler function with  $h(a_n) \in O(\log n)$  is k-regular. The sequence  $(a_n)_{n\geq 0}$  of coefficients therefore has a minimal linear representation  $(u, \mu, v)$  by Theorem 3.5.

<span id="page-27-0"></span>**Theorem 8.3.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. The following statements are equivalent.

- <span id="page-27-1"></span>(a)  $h(a_n) \in o(\log n)$ .
- <span id="page-27-2"></span>(b) For every minimal linear representation  $(u, \mu, v)$  of  $(a_n)_{n\geq 0}$ , the matrix semigroup  $\mu(\Sigma_k^*)$  is tame.
- <span id="page-27-5"></span>(c) The sequence  $(a_n)_{n\geq 0}$  is a  $\overline{\mathbb{Q}}$ -linear combination of word-convolution products of k-automatic sequences.
- <span id="page-27-4"></span>(d)  $h(a_n) \in O(\log \log n)$ .

<span id="page-27-3"></span>Our first goal is to use the additional restriction  $h(a_n) \in o(\log n)$  to obtain a restriction on the possible eigenvalues of the matrices  $\mu(w)$ . The following lemma is similar to [15, Lemma 2.3].

**Lemma 8.4.** Let  $(a_n)_{n\geq 0}$  be a k-regular sequence in  $\overline{\mathbb{Q}}$ , with a minimal linear representation  $(u, \mu, v)$ . Suppose  $h(a_n) \in o(\log n)$ . Then the finitely generated matrix semigroup  $\mu(\Sigma_k^*)$  is tame.

*Proof.* By definition of the linear representation, we have  $a_{[w]_k} = u\mu(w)v$  for all  $w \in \Sigma_k^*$ . Since  $[w]_k \in O(k^{|w|})$  for all  $w \in \Sigma_k^*$ , our assumption on the sequence translates into  $h(u\mu(w)v) \in o(|w|)$ .

Write d for the dimension of  $(u,\mu,v)$ . If d=0, the claim is trivially true. Let d>0. Suppose there exist a word  $w\in \Sigma_k^*$  and  $\lambda\in\overline{\mathbb{Q}}\smallsetminus\{0\}$  not a root of unity such that  $\lambda$  is an eigenvalue of  $\mu(w)$ . Then there exists a non-zero vector  $v_0\in\overline{\mathbb{Q}}^{d\times 1}$  with  $\mu(w)v_0=\lambda v_0$ . By minimality of the linear representation, there exist  $w_1,\ldots,w_d\in\Sigma_k^*$  such that  $\mu(w_1)v,\ldots,\mu(w_d)v$  form a basis of  $\overline{\mathbb{Q}}^{d\times 1}$ . Let  $\alpha_1,\ldots,\alpha_d\in\overline{\mathbb{Q}}$  be such that  $v_0=\alpha_1\mu(w_1)v+\cdots+\alpha_d\mu(w_d)v$ . Again by minimality, the set  $\{u\mu(w'):w'\in\Sigma_k^*\}$  spans  $\overline{\mathbb{Q}}^{1\times d}$ . Therefore there exists  $w'\in\Sigma_k^*$  such that  $u\mu(w')v_0\neq 0$ .

Now

$$\sum_{i=1}^{d} \alpha_i u \mu(w'w^n w_i) v = u \mu(w') \mu(w^n) v_0 = \lambda^n u \mu(w') v_0 \neq 0.$$

Since  $\lambda$  is not a root of unity, there exists an absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$  with  $|\lambda| > 1$ . We conclude that there exists an  $i \in \{1, ..., d\}$  with

$$|\alpha_i u \mu(w'w^n w_i)v| \ge |\lambda|^n \cdot \frac{|u \mu(w')v_0|}{d}$$

for infinitely many  $n \ge 0$ . Hence there exists  $c' \in \mathbb{R}_{>0}$  such that, for these  $n \ge 0$ ,

$$h(u\mu(w'w^nw_i)v) \ge \log|u\mu(w'w^nw_i)v| \ge nc'.$$

This is a contradiction.

Tame semigroups afford a particular block diagonal decomposition.

<span id="page-28-0"></span>**Lemma 8.5.** Let  $S \subseteq \overline{\mathbb{Q}}^{d \times d}$  be a finitely generated tame semigroup. Then there exist  $d_1, \ldots, d_r \in \mathbb{Z}_{\geq 0}$  with  $d = d_1 + \cdots + d_r$ , finite semigroups  $S_i \in \overline{\mathbb{Q}}^{d_i \times d_i}$  for  $i \in \{1, \ldots, r\}$ , and a matrix  $T \in GL_d(\overline{\mathbb{Q}})$  such that

$$T^{-1}ST \subseteq \begin{pmatrix} S_1 & \overline{\mathbb{Q}}^{d_1 \times d_2} & \overline{\mathbb{Q}}^{d_1 \times d_3} & \dots & \overline{\mathbb{Q}}^{d_1 \times d_r} \\ 0 & S_2 & \overline{\mathbb{Q}}^{d_2 \times d_3} & \dots & \overline{\mathbb{Q}}^{d_2 \times d_r} \\ 0 & 0 & S_3 & \dots & \overline{\mathbb{Q}}^{d_3 \times d_r} \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & 0 & \dots & S_r \end{pmatrix}.$$

*Proof.* If S spans  $\overline{\mathbb{Q}}^{d \times d}$ , then  $\mu(\Sigma_k^*)$  is finite [18, Lemma 4] and we are done. Otherwise, we iterate [18, Lemma 5] to get a block-upper-triangular decomposition with finite semigroup diagonals.

The arguments in the following proof are similar to [15, Theorem 2.6].

Proof of Theorem 8.3. Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be k-Mahler.

(a) $\Rightarrow$ (b) Suppose  $h(a_n) \in o(\log n)$ . Then  $(a_n)_{n\geq 0}$  is k-regular by Theorem 7.1. Lemma 8.4 implies that  $\mu(\Sigma_k^*)$  is tame.

(b) $\Rightarrow$ (d) Let  $(u, \mu, v)$  be a minimal linear representation of the k-regular sequence  $(a_n)_{n\geq 0}$ . Suppose  $\mu(\Sigma_k^*)$  is tame. We have to show  $h(a_n)\in O(\log\log n)$ . For this, it suffices to show  $h(u\mu(w)v)\in O(\log|w|)$  for non-empty words  $w\in \Sigma_k^*$ . We can apply Lemma 8.5. Thus, there exists a finite semigroup  $\mathcal S$  of block-diagonal matrices such that, after a change of basis, for every  $w\in \Sigma_k^*$  the matrix  $\mu(w)$  is of the form D+N with  $D\in \mathcal S$  and N strictly upper triangular. We may assume that  $\mathcal S$  contains the identity matrix. Since  $\Sigma_k$  is finite, there exists a finite set  $\mathcal N$  of strictly upper triangular matrices such that  $\mu(\Sigma_k)\subseteq \mathcal S+\mathcal N$ .

Let  $w = a_1 \cdots a_l \in \Sigma_k^*$  with  $a_1, \dots, a_l \in \Sigma_k$ , and let  $\mu(a_i) = D_i + N_i$  with  $D_i \in \mathcal{S}$  and  $N_i \in \mathcal{N}$ . For  $J \subseteq \{1, \dots, l\}$  with  $J = \{j_1 < \dots < j_r\}$  define

$$b_J = uD_1 \cdots D_{j_1-1} N_{j_1} D_{j_1+1} \cdots D_{j_2-1} N_{j_2} D_{j_2+1} \cdots D_{j_r-1} N_{j_r} D_{j_r+1} \cdots D_l v.$$

Then

$$u\mu(w)v = u\mu(a_1 \cdots a_l)v = u(D_1 + N_1)\cdots(D_l + N_l)v = \sum_{J \subseteq \{1,\dots,l\}} b_J.$$

Any product that includes d or more of the  $N_i$ 's is 0, and hence  $b_J = 0$  whenever  $\#J \ge d$ . Thus, the previous sum reduces to

$$u\mu(w)v = \sum_{\substack{J \subseteq \{1,\dots,l\}\\ \#J < d}} b_J.$$

This sum has at most  $\binom{l}{d-1} + \cdots + \binom{l}{0} \leq C l^{d-1}$  non-zero terms for some constant  $C \in \mathbb{R}_{>1}$ . As  $\mathcal{S}$  is a semigroup, each product  $D_{j_i+1} \cdots D_{j_{i+1}-1}$  is again contained in the finite set  $\mathcal{S}$ . Hence

$$\#\{b_J: J \subseteq \{1,\ldots,l\}\} \le d \#S^d \#\mathcal{N}^{d-1} < \infty.$$

Let K be the number field generated by the finitely many coordinates of u, v, and  $\mu(a)$  for  $a \in \Sigma_k$ . Then  $b_J \in K$  for each  $J \subseteq \{1, \ldots, l\}$ . Since there are only finitely many of these elements, for every place v of K there exists a constant  $c_v \in \mathbb{R}_{>0}$  such that  $|b_J|_v \le c_v$  for all  $J \subseteq \{1, \ldots, l\}$ , and we can take  $c_v = 1$  for all but finitely many places. For  $m \in \mathbb{Z}_{\geq 0}$ , let

$$\varepsilon_{\mathsf{v}}(m) = \begin{cases} m & \text{if } \mathsf{v} \text{ is archimedean,} \\ 1 & \text{if } \mathsf{v} \text{ is non-archimedean.} \end{cases}$$

Note  $\prod_{v \in M_K} \varepsilon_v(m) \le m^{[K:\mathbb{Q}]}$ . With this definition  $|u\mu(w)v|_v \le \varepsilon_v(Cl^{d-1})c_v$  and

$$\begin{split} h(u\mu(w)v) &= \log \prod_{v \in M_K} \max{\{1, |u\mu(w)v|_v\}} \le \log \prod_{v \in M_K} \max{\{1, \varepsilon_v(Cl^{d-1})c_v\}} \\ &\le \log \left( (Cl^{d-1})^{[K:\mathbb{Q}]} \right) + \log \left( \prod_{v \in M_K} \max{\{1, c_v\}} \right) \in O(\log l). \end{split}$$

Since l = |w| this proves the claim.

(d) $\Rightarrow$ (a) Clearly  $h(a_n) \in O(\log \log n)$  implies  $h(a_n) \in o(\log n)$ .

Finally, the equivalence  $(b)\Leftrightarrow(c)$  is precisely the equivalence proved by Bell, Coons, and Hare [18, Theorem  $13(i)\Leftrightarrow(ii)$ ] (which does not require the sequences to be  $\mathbb{Z}$ -valued).

# <span id="page-30-1"></span>9. Fourth gap: characterization of automatic Mahler functions

In this section, we characterize Mahler functions  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  with  $h(a_n) \in o(\log \log n)$ , extending [17, Theorem 1.1].

<span id="page-30-0"></span>**Theorem 9.1.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be a k-Mahler function. The following statements are equivalent.

- <span id="page-30-2"></span>(a)  $h(a_n) \in o(\log \log n)$ .
- <span id="page-30-3"></span>(b) For every minimal linear representation of  $(a_n)_{n\geq 0}$ , the matrix semigroup  $\mu(\Sigma_k^*)$  is finite.
- <span id="page-30-5"></span>(c) The power series f(z) is k-automatic.
- <span id="page-30-6"></span>(d)  $h(a_n) \in O(1)$ . Equivalently, the set  $\{a_n : n \geq 0\}$  is finite.

The following lemma closely follows [17, Lemma 2.1]

<span id="page-30-4"></span>**Lemma 9.2.** Let  $(a_n)_{n\geq 0}$  be a k-regular sequence in  $\overline{\mathbb{Q}}$  with a minimal linear representation  $(u, \mu, v)$ . If  $h(a_n) \in o(\log \log n)$ , then the semigroup  $\mu(\Sigma_k^*)$  is finite.

*Proof.* Again  $a_{[w]_k} = u\mu(w)v$  for all  $w \in \Sigma_k^*$ . By our assumption

$$h(u\mu(w)v) \in o(\log |w|).$$

Now suppose to the contrary that  $\mu(\Sigma_k^*)$  is infinite. A theorem of McNaughton and Zalcstein [36] gives a positive answer to the strong Burnside problem for semigroups of matrices over a field. Since  $\mu(\Sigma_k^*)$  is a finitely generated semigroup of matrices, but not finite, this theorem implies that there exists  $w \in \Sigma_k^*$  such that  $\mu(w^m) \neq \mu(w^n)$  for all  $m, n \in \mathbb{Z}_{\geq 0}$  with  $m \neq n$ . Fix such a word w.

Set  $A := \mu(w)$ . By Lemma 8.4 every eigenvalue of A is either 0 or a root of unity. Our choice of w ensures that there exists at least one non-zero eigenvalue  $\zeta$  with a non-trivial Jordan block. Let  $B \in \overline{\mathbb{Q}}^{d \times d}$  be an invertible matrix such that  $B^{-1}AB$  is in Jordan normal form. Without restriction we may assume

$$B^{-1}AB = \begin{pmatrix} \zeta & 1 & 0 & \dots & 0 \\ 0 & \zeta & * & \dots & 0 \\ 0 & 0 & * & \dots & 0 \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \dots & \dots & * \end{pmatrix}.$$

The (1, 2) entry of  $B^{-1}A^n B$  is  $n\zeta^{n-1}$ . Hence  $h(e_1^T B^{-1}A^n B e_2) = h(n\zeta^{n-1}) \ge \log n$ .

Using the minimality of the linear representation, we can write  $e_1^T B^{-1} = \sum_{i=1}^d \lambda_i u \mu(w_i)$  and  $B e_2 = \sum_{i=1}^d \tau_i \mu(w_i') v$  with suitable  $\lambda_i, \tau_i \in \overline{\mathbb{Q}}$  and  $w_i, w_i' \in \Sigma_k^*$ . It follows that

$$h\left(\sum_{i,j=1}^{d} \lambda_i \tau_j u \mu(w_i w^n w_j') v\right) \ge \log n.$$

Hence there exist  $i, j \in \{1, ..., d\}$  and  $c \in \mathbb{R}_{>0}$  such that

$$h(u\mu(w_iw^nw_i')v) > c\log n$$
 for infinitely many  $n$ .

This contradicts  $h(u\mu(w_iw^nw_i')v) \in o(\log n)$ .

*Proof of Theorem* 9.1. Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[[z]]$  be a k-Mahler function.

- (a) $\Rightarrow$ (b) Let  $h(a_n) \in o(\log \log n)$ . Then  $(a_n)_{n \ge 0}$  is k-regular by Theorem 7.1, with a minimal linear representation  $(u, \mu, v)$ . By Lemma 9.2 the semigroup  $\mu(\Sigma_k^*)$  is finite.
- (b) $\Rightarrow$ (c) Let  $(u, \mu, v)$  be a minimal linear representation of the regular sequence  $(a_n)_{n\geq 0}$ . Suppose  $\mu(\Sigma_k^*)$  is finite. Then  $(a_n)_{n\geq 0}$  takes only finitely many values, and k-regular sequences taking finitely many values are automatic ([8, Theorem 16.1.5] or [19, Proposition 5.3.3]).
- (c) $\Rightarrow$ (d) Let  $(a_n)_{n\geq 0}$  be k-automatic. Then the sequence only takes finitely many values by definition.

(d)
$$\Rightarrow$$
(a) Clearly, if  $\{a_n : n \ge 0\}$  is finite, then  $h(a_n) \in o(\log \log n)$ .

## <span id="page-31-0"></span>10. Comments on Becker's conjecture

Every k-regular power series is k-Mahler, and as a partial converse Becker showed that a k-Becker power series is k-regular. He also conjectured a full description of k-regular power series in terms of k-Becker power series. This conjecture was recently proven by Bell, Chyzak, Coons, and Dumas [16]. The proof in [16] is stated for  $K = \mathbb{C}$ , but the same arguments apply equally well to arbitrary fields of characteristic 0.

<span id="page-31-1"></span>**Theorem 10.1** ([16, Theorem 1]). Let K be a field of characteristic 0. If  $f(z) \in K[z]$  is k-regular, then there exist  $q(z) \in K[z]$  with q(0) = 1 such that 1/q(z) is k-regular and a non-negative integer  $\gamma$  such  $f(z)/z^{\gamma}q(z)$  is a k-Becker Laurent series.

By a *k-Becker Laurent series*, we of course mean a Laurent series satisfying a functional equation as in Definition 3.6. We stress that it is not always possible to obtain a *k*-Becker power series of the form f(z)r(z) with r(z) a rational function [16, Theorem 14].

The proof of Bell, Chyzak, Coons, and Dumas breaks down into two steps:

(I) First they show that a k-regular  $f(z) \in K[z]$  satisfies a k-Mahler equation

$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0,$$

where all roots of  $p_0(z)$  belong to  $\{0\} \cup \mathcal{U}_k$ . Equivalently, the k-denominator  $\mathfrak{b}(z)$  of f(z) has all its roots in  $\{0\} \cup \mathcal{U}_k$ .

(II) They show that any such series has the required decomposition.

We now give alternative arguments for both of these steps using our results. In particular, for  $K = \overline{\mathbb{Q}}$ , step I is immediate from Theorem 7.1 and our argument for step II is somewhat shorter. We also recover [16, Proposition 2 and Corollary 3] (Corollary 3 follows as in the proof of Proposition 7.9).

10.1. Step (I)

For  $K = \overline{\mathbb{Q}}$ , Theorem 7.1 immediately establishes Step (I). We now show how to extend the relevant part of Theorem 7.1 to arbitrary fields of characteristic 0.

Let K be a field of characteristic 0 and let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[\![z]\!]$  be k-regular. Let  $\mathfrak{b}(z)$  denote the Mahler denominator of f(z) over K. We also know that the k-kernel of f(z) generates a finite-dimensional K-vector space. In particular, there is some fixed M > 0 such that for every  $j \in \{0, 1, \dots, k^M - 1\}$ , we have

$$a_{kM_{n+j}} = \sum_{e < M} \sum_{i=0}^{k^e - 1} c_{j,i,e} a_{k^e n + i}$$
 for  $n \ge 0$ .

For some  $s \ge 0$ , the power series f(z),  $f(z^k)$ ,...,  $f(z^{k^s})$  satisfy a Mahler system of the form (3.2) with some invertible matrix A(z) with entries in K(z). Let R be a finitely generated  $\mathbb{Z}$ -algebra that contains:

- (1)  $a_0, \ldots, a_{k^M-1}$ ;
- (2) the roots of  $\delta(z)$  and the reciprocals of non-zero roots of  $\delta(z)$ ;
- (3) the structure constants  $c_{i,j,e}$ .
- (4) the non-zero coefficients and their inverses of each polynomial appearing in either the numerator or denominator of an entry of A(z).

Then by construction,  $f(z) \in R[\![z]\!]$ . If  $\mathfrak p$  is a prime ideal of R and  $g(z) \in R[\![z]\!]$ , then we let  $g|_{\mathfrak p}(z)$  denote the power series in  $R/\mathfrak p[\![z]\!]$  obtained by reducing the coefficients of g(z) modulo  $\mathfrak p$ . Then by construction,  $f|_{\mathfrak p}(z)$  is a regular power series in  $(R_{\mathfrak p}/\mathfrak p_{\mathfrak p})[\![z]\!]$ .

**Lemma 10.2.** Let  $\lambda \in R$  be a non-zero root of  $\delta(z)$ . Then  $\lambda$  is a root of unity.

*Proof.* Suppose that  $\lambda$  is not a root of unity. Then, since the coefficients of A(z) have only finitely many poles, there is some n such that  $\lambda^{k^n}$  is a regular point with respect to this Mahler system. We now take a k-Mahler equation

<span id="page-32-0"></span>
$$q_0(z)f(z) = \sum_{i=1}^{L} q_i(z)f(z^{k^i}), \quad q_0(z), q_1(z), \dots, q_L(z) \in K[z],$$
 (10.1)

with  $q_0(z) \neq 0$  and L minimal. Iterating (10.1) we find an equation

<span id="page-33-0"></span>
$$r_0(z)f(z) = \sum_{i=n}^{L+n-1} r_i(z)f(z^{k^i}), \tag{10.2}$$

where we may assume that the polynomials  $r_0(z)$ ,  $r_n(z)$ , ...,  $r_{L+n+1}(z) \in K[z]$  are coprime. The Mahler denominator  $\mathfrak{d}(z)$  divides  $r_0(z)$  and so  $r_0(\lambda) = 0$ . By coprimality of the coefficients, in particular there is some  $i_0$  such that  $r_{i_0}(\lambda) \neq 0$ . Now we adjoin the coefficients of  $r_0(z)$  and  $r_n(z)$ , ...,  $r_{n+L-1}(z)$  to R.

By Noether normalization, there is a positive integer N and  $x_1,\ldots,x_d\in R$  such that  $x_1,\ldots,x_d$  are algebraically independent over  $\mathbb Q$  and such that R[1/N] is a finite integral extension of  $\mathbb Z[1/N][x_1,\ldots,x_d]$ . Let  $\mathcal S$  denote the set of prime ideals  $\mathfrak p$  of R[1/N] with the property that  $\mathfrak p\cap \mathbb Z[1/N][x_1,\ldots,x_d]=(x_1-b_1,\ldots,x_d-b_d)$  with  $b_1,\ldots,b_d$  integers. By integrality, there is at least one such prime for each d-tuple  $(b_1,\ldots,b_d)$  of integers. Moreover,  $R/\mathfrak p$  is a finite extension of  $\mathbb Z[1/N]$ , generated by at most  $\kappa$  elements for some  $\kappa$  that is independent of  $\mathfrak p$  (indeed, we may take  $\kappa$  to be the cardinality of the set of generators of R[1/N] as a  $\mathbb Z[1/N][x_1,\ldots,x_d]$ -module). Hence  $R_{\mathfrak p}/\mathfrak p_{\mathfrak p}$  is a number field of degree at most  $\kappa$  for each  $\mathfrak p\in \mathcal S$ .

Moreover, the intersection of the prime ideals in S is (0). For  $\mathfrak{p} \in S$ , we let  $\lambda_{\mathfrak{p}} = \lambda + \mathfrak{p} \in R/\mathfrak{p}$ . Then we reduce (10.2) modulo  $\mathfrak{p}$  and plug in  $z = \lambda_{\mathfrak{p}}$  to obtain

<span id="page-33-1"></span>
$$0 = \sum_{i=n}^{L+n-1} r_{i|\mathfrak{p}}(\lambda_{\mathfrak{p}}) f_{|\mathfrak{p}}(\lambda_{\mathfrak{p}}^{k^{i}}), \tag{10.3}$$

where the left side follows from the fact that  $\mathfrak{b}(z)$  divides  $r_0(z)$ . It is straightforward to see that  $\lambda_{\mathfrak{p}}^{k^n} \in (R/\mathfrak{p})_{\mathfrak{p}}$  is a regular point of the reduced Mahler system for  $f_{|\mathfrak{p}}(z), f_{|\mathfrak{p}}(z^k), \ldots, f_{|\mathfrak{p}}(z^{k^{L-1}})$  for  $\mathfrak{p}$  in a Zariski dense subset  $\mathcal{T}$  of  $\mathcal{S}$ . Moreover, there is a Zariski dense subset  $\mathcal{T}'$  of  $\mathcal{T}$  such that  $r_{i_0|\mathfrak{p}}(\lambda_{\mathfrak{p}}) \neq 0$  for  $\mathfrak{p} \in \mathcal{T}'$ . We remark that there is a Zariski dense subset  $\mathcal{T}''$  such that  $\lambda_{\mathfrak{p}}$  is not a root of unity. To see this, observe that if  $\mathfrak{p} \in \mathcal{T}'$  is such that  $\lambda_{\mathfrak{p}}$  is a root of unity, then  $\mathbb{Q}(\lambda_{\mathfrak{p}})$  is an extension of degree at most  $\kappa$  and hence there is some fixed  $M = M(\kappa)$  such that  $\lambda_{\mathfrak{p}}^M = 1$ . Since  $\mathcal{T}'$  is Zariski dense, this gives that  $\lambda$  is a root of unity, which is a contradiction.

Now for  $\mathfrak{p} \in \mathcal{T}''$ , we have  $\lambda_{\mathfrak{p}} \in K_{\mathfrak{p}} := (R/\mathfrak{p})_{\mathfrak{p}}$ . Then there is some place v on the number field  $K_{\mathfrak{p}}$  such that  $|\lambda_{\mathfrak{p}}|_{v} < 1$ . Equation (10.3) combined with Theorem 4.3 yields

$$0 = \sum_{i=n}^{L+n-1} r_{i|\mathfrak{p}}(z) f_{|\mathfrak{p}}(z^{k^i}).$$

By Zariski density of  $\mathcal{T}''$ , also  $0 = \sum_{i=n}^{L+n-1} r_i(z) f(z^{k^i}) \in R[\![z]\!] \cap K[\![z]\!]$ , in contradiction to the minimality of L. The result follows.

By looking at the asymptotic behavior on the unit circle we may once again strengthen the previous lemma.

**Lemma 10.3.** Let  $\lambda \in R$  be a non-zero root of  $\mathfrak{d}(z)$ . Then  $\lambda \in \mathcal{U}_k$ .

*Proof.* Let  $\lambda$  be a non-zero root of  $\mathfrak{b}(z)$ . By the previous lemma  $\lambda \in \mathcal{U}$ . Therefore it suffices to show  $\lambda^{k^j} \neq \lambda$  for all  $j \geq 1$ .

Suppose to the contrary that  $\lambda^{k^j} = \lambda$  for some  $j \ge 1$ . Since R is finitely generated, it embeds into  $\mathbb{C}$ . Let  $|\cdot|$  denote the induced absolute value on R. We may now conclude as in the proof of Proposition 7.8: from Proposition 7.7 we obtain  $\log |a_n| \ge c \log^2 n$  infinitely often. However, using the linear representation of a k-regular sequence, we easily obtain  $\log |a_n| \in O(\log n)$  as in Lemma 7.10 (or [9, Theorem 2.10]), a contradiction.

We thus have the following theorem, extending a part of Theorem 7.1 to fields of characteristic 0 and also generalizing [16, Proposition 2].

**Theorem 10.4.** Let K be a field of characteristic 0, let  $f(z) \in K[[z]]$  be k-Mahler, and let  $\mathfrak{b}(z)$  be the Mahler denominator of f(z). Then f(z) is k-regular if and only if every nonzero root of  $\mathfrak{b}(z)$  (in the algebraic closure  $\overline{K}$ ) is a root of unity with order not coprime to k.

*Proof.* If f(z) is k-regular, the claim follows from the previous lemma. The converse direction follows exactly as in the proof of Proposition 7.9.

10.2. Step (II)

We now provide a somewhat shorter argument for the second step of [16]. First recall the following easy lemma.

<span id="page-34-1"></span>**Lemma 10.5.** Let K be a field and let  $f(z) \in K[\![z]\!]$  be a k-Mahler power series solution to the equation

<span id="page-34-0"></span>
$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0.$$
 (10.4)

If there exists a polynomial q(z) such that  $p_0(z)q(z)$  divides  $q(z^{k^j})$  for all  $j, 1 \le j \le d$ , then  $f(z)/q(z) \in K((z))$  is a k-Becker Laurent series.

*Proof.* Set g(z) := f(z)/q(z). Then (10.4) gives

$$p_0(z)q(z)g(z) + p_1(z)q(z^k)g(z^k) + \dots + p_d(z)q(z^{k^d})g(z^{k^d}) = 0.$$

Thus, 
$$g(z) = -\sum_{i=1}^{d} r_i(z)g(z^{k^i})$$
, where  $r_i(z) = p_i(z)q(z^{k^i})/(p_0(z)q(z)) \in K[z]$ .

*Proof of Becker's conjecture (Theorem* 10.1). Since f(z) is k-regular, we know, by the first step, that f(z) satisfies an equation of the form

$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0,$$

where all roots of  $p_0(z)$  belong to  $\{0\} \cup \mathcal{U}_k$ . Thus, every non-zero root is a primitive  $\ell$ -root of unity for some  $\ell$  not coprime to k. For such a natural number  $\ell$ , there exist a positive integer r and a non-negative integer s such that  $\gcd(\ell, k^j) = r$  for all j > s. Let

s be minimal with this property. Let A denote the set of non-zero roots of  $p_0(z)$ , and, for  $\xi \in A$ , set  $a(\xi) := \ell(\xi)/r(\xi)$ . Let  $\phi_n(z)$  denote the nth cyclotomic polynomial. Then  $\phi_{\ell(\xi)}(z)\phi_{a(\xi)}(z^{k^s})$  divides  $\phi_{a(\xi)}(z^{k^{s+j}})$  for all  $j \ge 1$ . In particular,  $(z - \xi)\phi_{a(\xi)}(z^{k^s})$  divides  $\phi_{a(\xi)}(z^{k^{s+j}})$  for all  $j, 1 \le j \le m$ . Setting

$$q(z) := \prod_{\xi \in A} \phi_{a(\xi)}(z^{k^s}),$$

and applying Lemma 10.5, we find that  $f(z)/z^{\gamma}q(z)$  is a k-Becker Laurent series, where  $\gamma$  is the valuation of  $p_0(z)$ . Moreover, 1/q(z) is a k-Becker power series for

$$q(z)^{-1} = \frac{q(z^k)}{q(z)} \cdot q(z^k)^{-1}$$

and by construction q(z) divides  $q(z^k)$ . In particular, 1/q(z) is k-regular.

#### <span id="page-35-1"></span>11. Automatic Mahler power series over arbitrary fields

We first show how to extend our characterization of k-automatic Mahler functions to arbitrary ground fields of characteristic 0.

<span id="page-35-0"></span>**Theorem 11.1.** Let K be a field of characteristic 0 and let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[\![z]\!]$  be a k-Mahler power series. Then  $(a_n)_{n\geq 0}$  is k-automatic if and only if  $\{a_n : n \geq 0\}$  is finite.

In order to prove Theorem 11.1, we use a standard specialization argument.

<span id="page-35-2"></span>**Lemma 11.2.** Let K be a field of characteristic 0 containing  $\overline{\mathbb{Q}}$ , and let  $u_1, \ldots, u_d \in K$ . Then there exists a ring homomorphism  $\varphi: \overline{\mathbb{Q}}[u_1, \ldots, u_d] \to \overline{\mathbb{Q}}$  leaving  $\overline{\mathbb{Q}}$  invariant.

*Proof.* This is an easy consequence of the weak Nullstellensatz. A proof can be found in [25, Lemma 6.3.3].

*Proof of Theorem* 11.1. Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[\![z]\!]$  be a k-Mahler power series with finite set of coefficients. Replacing K by its algebraic closure, we may assume  $\overline{\mathbb{Q}} \subseteq K$ . Let  $p_0(z), \ldots, p_d(z) \in K[z]$  be such that

$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0.$$

Let C be the finite set consisting of all coefficients of f(z) and  $p_0(z),\ldots,p_d(z)$ . We apply Lemma 11.2 with the set  $\{u_1,\ldots,u_d\}$  consisting of all  $c\in C$ , all c-d with  $c,d\in C$ , as well as the inverses of all these elements that are non-zero. Thus  $\varphi(c)\neq 0$  for  $c\neq 0$  and  $\varphi(c)\neq \varphi(d)$  for  $c\neq d$ . The resulting homomorphism extends to  $\varphi:\overline{\mathbb{Q}}[u_1,\ldots,u_m][\![z]\!]\to \overline{\mathbb{Q}}[\![z]\!]$ , and

$$\varphi(p_0)(z) \cdot \varphi(f)(z) + \varphi(p_1)(z) \cdot \varphi(f)(z^k) + \dots + \varphi(p_d)(z) \cdot \varphi(f)(z^{k^d}) = 0$$

is a k-Mahler equation for  $\varphi(f)(z)$ . Thus Theorem 9.1 implies that the sequence  $(\varphi(a_n))_{n\geq 0}$  is k-automatic. Since  $\varphi\colon C\to \overline{\mathbb{Q}}$  is injective, the same is true for  $(a_n)_{n\geq 0}$ .

## 11.1. The case of a base field of positive characteristic

Theorem 11.1 strongly depends on the characteristic of the field being 0. If K is a field of characteristic p > 0, we still have a similar result for p-Mahler power series (see Proposition 11.3), but if k is coprime to p this is no longer true. Indeed, the series

$$\prod_{i=0}^{\infty} (1 - z^{k^i})^{-1} \in K[\![z]\!]$$

is not k-automatic by [14, Proposition 1], despite being k-Mahler with coefficients taking only finitely many values (because they belong to the prime field).

<span id="page-36-2"></span>**Proposition 11.3.** Let K be a field of characteristic p and let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[[z]]$  be a k-Mahler power series where k is a power of p. Then the sequence  $(a_n)_{n\geq 0}$  is k-automatic if and only if  $\{a_n : n > 0\}$  is finite.

*Proof.* Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[[z]]$  be  $p^m$ -Mahler for some positive integer m. Let us assume that  $\{a_n : n \ge 0\}$  is finite. Let us consider a non-trivial equation

$$p_0(z) f(z) + p_1(z) f(z^{p^m}) + \dots + p_d(z) f(z^{p^{md}}) = 0.$$

We let R denote the finitely generated  $\mathbb{F}_p$ -algebra generated by the coefficients  $a_n$ , the inverses of all non-zero differences  $a_i - a_j$ , and the coefficients of the polynomials  $p_i(z)$ , as well as the inverses of their non-zero coefficients.

Let  $\mathfrak{M}$  be some maximal ideal of R. Then  $R/\mathfrak{M}=\mathbb{F}_q$  with q a power of p, say  $q=p^\ell$ . Let  $f_{|\mathfrak{M}}(z):=\sum_{n=0}^\infty (a_n \mod \mathfrak{M})z^n$  denote the reduction of f(z) modulo  $\mathfrak{M}$ . Then  $f_{|\mathfrak{M}}(z)$  is  $p^m$ -Mahler and hence it is also  $p^{m\ell}$ -Mahler by Lemma 3.2. Thus, we deduce that  $f_{|\mathfrak{M}}(z)$  is algebraic over  $\mathbb{F}_q(z)$ . By Christol's theorem (see [8, Chapter 12]), the sequence  $(a_n \mod \mathfrak{M})_{n\geq 0}$  is p-automatic. But by definition of R, if  $a_i\neq a_j$  then  $a_i \mod \mathfrak{M} \neq a_j \mod \mathfrak{M}$ . Thus the sequence  $(a_n)_{n\geq 0}$  is also p-automatic, and hence  $p^m$ -automatic.

#### <span id="page-36-1"></span>12. Decidability

A k-Mahler function can be uniquely specified by the finite data consisting of a k-Mahler equation it satisfies and sufficiently many initial coefficients of the power series. Therefore it is reasonable to ask whether, for a given k-Mahler function, it can be decided which of the five cases of Theorem 1.1 it falls into. However, we neither try to describe an efficient algorithm to perform this task, nor do we provide an upper bound for the complexity of the algorithm that could be extracted from what follows.

<span id="page-36-0"></span>**Theorem 12.1.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[[z]]$  be a k-Mahler function (specified by a k-Mahler equation and sufficiently many initial coefficients). Then it is decidable which of the five growth classes in Theorem 1.1 the function f falls into.

Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be k-Mahler. As Theorems 6.1 and 7.1 show, the minimal denominator  $\mathfrak{d}(z) \in \overline{\mathbb{Q}}[z]$  of f(z) plays a crucial role in determining the growth class that f(z) falls into: the growth depends on whether  $\mathfrak{d}(z)$  has roots outside  $\{0\} \cup \mathcal{U}_k$ , respectively outside  $\{0\} \cup \mathcal{U}_k$ . This raises the question whether there is an effective way of deciding which of the three cases occurs. Along similar lines, if f(z) is k-regular, the question arises whether it is decidable into which of the three cases (k-regular,  $\overline{\mathbb{Q}}$ -linear combination of word-convolution products of k-automatic sequences, and k-automatic) the coefficients of f(z) fall. In this section, we establish that all these properties are decidable.

Suppose f(z) is specified by a k-Mahler equation and sufficiently many initial coefficients to determine the solution uniquely. Then we can compute any finite number of initial coefficients by recursion. By work of Adamczewski and Faverjon [6] it is possible to find a *minimal* (homogeneous) k-Mahler equation, that is, polynomials  $p_0(z), p_1(z), \ldots, p_d(z) \in K[z]$ , where K is a number field,

<span id="page-37-0"></span>
$$p_0(z) f(z) + p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d}) = 0,$$
 (12.1)

where d is minimal and  $p_0(z), \ldots, p_d(z)$  are coprime.

By definition  $\delta(z)$  divides  $p_0(z)$ . It is tempting to hope that, to determine the types of roots of  $\delta(z)$ , it suffices to consider those of  $p_0(z)$ . Unfortunately, this hope is thwarted by Example 3.10. We can however still determine the types of roots of  $\delta(z)$ .

<span id="page-37-1"></span>**Proposition 12.2.** There exists an algorithm to determine whether the k-Mahler denominator  $\mathfrak{d}(z)$  of a k-Mahler function f(z) has a root outside  $\{0\} \cup \mathcal{U}$ .

Moreover, if all roots of  $\mathfrak{d}(z)$  are contained in  $\{0\} \cup \mathcal{U}$ , then we can find an explicit k-Mahler equation

$$q_0(z) f(z) = q_1(z) f(z^{k^{n_0}}) + \dots + q_d(z) f(z^{k^{n_0+d-1}})$$

with  $n_0 \ge 1$ , with  $q_0(z), \ldots, q_d(z) \in \overline{\mathbb{Q}}[z]$  and all roots of  $q_0(z)$  contained in  $\{0\} \cup \mathcal{U}$ .

*Proof.* Let us consider the minimal equation (12.1). By [6], this equation can be explicitly determined (this is a variation of [6, Algorithme 1.3]). We may assume that the number field K contains all coefficients and roots of  $p_0(z), \ldots, p_d(z)$ . Set

$$\mathcal{S} := \{\lambda : p_0(\lambda) p_d(\lambda) = 0\}$$

and

$$\rho = \min_{\mathbf{v} \in \mathcal{M}_K} \{ \min \{ |\lambda|_{\mathbf{v}} : p_0(\lambda) p_d(\lambda) = 0 \} \}.$$

Now, let  $n_0$  be the minimal positive integer such that  $|\lambda^{k^{n_0}}|_{v} < \rho$  for all  $\lambda$  in S and all places v such that  $|\lambda|_{v} < 1$  (there are only a finite number of such places). The integer  $n_0$  can be explicitly determined. By repeated substitution, we can explicitly determine an equation

$$q_0(z) f(z) = q_1(z) f(z^{k^{n_0}}) + \dots + q_d(z) f(z^{k^{n_0+d-1}})$$
 (12.2)

for f .z/. Suppose first that q0.z/ does *not* have a non-zero root that is not a root of unity. Then neither does d.z/, because d.z/ divides q0.z/.

Suppose now q0.z/ has a non-zero root that is not a root of unity. By Kronecker's theorem, there exists a place <sup>v</sup> such that 0 < jj<sup>v</sup> < 1. Arguing exactly as in the proof of Proposition [6.4,](#page-17-2) we see that is a pole of f .z/. Thus f .z/ has a radius of convergence strictly less than 1 with respect to jjv. By Theorem [6.1](#page-16-0) also d.z/ must have a non-zero root that is not a root of unity.

Assuming d.z/ does not have a root outside of ¹0º [ U, we now want to determine if it has a root in U X Uk.

<span id="page-38-0"></span>Lemma 12.3. *Let* d 2 Z>0*, let* 2 C X ¹0º *be such that* <sup>k</sup> D *, and let* A.z/ 2 Q.z/<sup>d</sup>d *. Assume that* w.z/ <sup>2</sup> <sup>C</sup>Jz<sup>K</sup> d *satisfies the equation*

$$w(z) = A(z)w(z^k).$$

*Assume also that the following properties hold.*

- (i) *The coordinates of* A.z/ *have no poles at and no poles in* B.0; 1/*.*
- (ii) *The coordinates of* w.z/ *are continuous in* B.0; 1/*.*

*Then there exists* c 2 R>0 *such that*

$$||w(t\zeta)|| < |1-t|^{-c}$$
 for all  $t \in (0,1)$ .

*Proof.* Since the map Œ0; 1 ! C<sup>d</sup>d , t 7! A.t/, is continuous, there exists c<sup>0</sup> 1 such that kA.t/k c<sup>0</sup> for all t 2 Œ0; 1. Let " 2 .0; 1/ and c<sup>1</sup> D max ¹kw.t/k W t 2 Œ0; "º.

Let t 2 Œ0; 1/, and let n 2 Z<sup>0</sup> be minimal such that t k n ". We can obtain an upper bound on n as follows. The inequality t k n " is equivalent to k n log t log ", which is equivalent to k n . log t / log ". In turn, this is equivalent to n C log<sup>k</sup> . log t / log<sup>k</sup> . log "/. So

$$n = \lceil \log_k(-\log \varepsilon) - \log_k(-\log t) \rceil.$$

Thus

$$n \le c_2 - \log_k(-\log t)$$
 with  $c_2 = 1 + \log_k(-\log \epsilon)$ .

Now

$$k^n \le k^{c_2} k^{-\log_k(-\log t)} \le k^{c_2} \frac{1}{-\log t} \le k^{c_2} \frac{1}{1-t},$$

where we use log t t 1 for the last inequality. We have

$$w(t\zeta) = A(t\zeta)A(t^k\zeta)\cdots A(t^{k^{n-1}}\zeta)w(t^{k^n}\zeta),$$

and thus kw.t/k c n 0 c1. Now

$$c_0^n c_1 = c_1 k^{n \log_k c_0} \le c_1 k^{c_2 \log_k c_0} (1 - t)^{-\log_k c_0}.$$

<span id="page-38-1"></span>The constant may be absorbed by replacing the exponent by a bigger one.

**Proposition 12.4.** Let  $f(z) \in \overline{\mathbb{Q}}[\![z]\!]$  be k-Mahler with k-Mahler denominator  $\mathfrak{d}(z)$ . Suppose all roots of  $\mathfrak{d}(z)$  are contained in  $\{0\} \cup \mathcal{U}$ . There exists an algorithm to decide whether  $\mathfrak{d}(z)$  has a root in  $\mathcal{U} \setminus \mathcal{U}_k$ .

Moreover, if all roots of  $\mathfrak{d}(z)$  are contained in  $\{0\} \cup \mathcal{U}_k$ , then we can find an explicit k-Mahler equation

$$s_0(z) f(z) = s_1(z) f(z^k) + \dots + s_d(z) f(z^{k^d})$$

with  $s_0(z), \ldots, s_d(z) \in \overline{\mathbb{Q}}[z]$  and all roots of  $s_0(z)$  contained in  $\{0\} \cup \mathcal{U}_k$ .

*Proof.* Let  $b(z) f(z) = p_1(z) f(z^k) + \dots + p_d(z) f(z^{k^d})$  with  $p_1(z), \dots, p_d(z) \in \overline{\mathbb{Q}}[z]$ . Using the condition on b(z) together with the fact that f(z) converges in a neighborhood of 0, this equation implies that f(z) is analytic in  $B_{|\cdot|}(0,1)$  for every absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$ .

Now let  $q_0(z) f(z) = q_1(z) f(z^k) + \dots + q_d(z) f(z^{k^d})$  with  $q_0(z), \dots, q_d(z) \in \overline{\mathbb{Q}}[z]$  and  $q_0(z)q_d(z) \neq 0$  be an explicit k-Mahler equation for f(z). Since  $\mathfrak{b}(z)$  divides  $q_0(z)$ , we only have to check if any of the finitely many roots of  $q_0(z)$  in  $\mathcal{U} \setminus \mathcal{U}_k$  are roots of  $\mathfrak{b}(z)$ .

Suppose  $\zeta$  is such a root of  $q_0(z)$ . Then there exists an (explicitly determinable) integer  $j_0 \ge 1$  such that  $\zeta^{k^{j_0}} = \zeta$ . Let  $\ell = k^{j_0}$ . Again using [6] we can find an  $\ell$ -Mahler equation for f(z), say

<span id="page-39-0"></span>
$$r_0(z) f(z) = r_1(z) f(z^{\ell}) + \dots + r_e(z) f(z^{\ell^e})$$
 (12.3)

with  $r_0(z), \ldots, r_e(z) \in \overline{\mathbb{Q}}[z]$  coprime and  $r_0(z)r_e(z) \neq 0$ . If  $r_0(\zeta) \neq 0$ , then  $\mathfrak{d}(\zeta) \neq 0$ .

Suppose now  $r_0(\zeta) = 0$ . We will show  $\mathfrak{d}(\zeta) = 0$ . Fix any embedding  $\overline{\mathbb{Q}} \hookrightarrow \mathbb{C}$ , and thereby an archimedean absolute value  $|\cdot|$  on  $\overline{\mathbb{Q}}$ . Proposition 7.7 implies that there exist  $a, b, c \in \mathbb{R}_{>0}$ ,  $m_0, n_0 \in \mathbb{Z}_{\geq 0}$ , and a sequence  $(t_j)_{j\geq 0} \to 1$  in [0, 1) such that

$$\left|\sum_{n=0}^{\infty} a_{n+n_0} (\zeta t_j)^n\right| \ge (1-t_j)^a \exp(b \log^2 m) t_j^{mc} \quad \text{for all } j \ge 0 \text{ and } m \ge m_0.$$

Define  $f_0(z) = \sum_{n=0}^{\infty} a_{n+n_0} z^n$  and  $m_j = \lceil 1/(1-t_j) \rceil$ . Then

$$\log |f_0(\zeta t_i)| \ge a \log(1 - t_i) + b \log^2 \lceil 1/(1 - t_i) \rceil + \lceil 1/(1 - t_i) \rceil c \log t_i.$$

As in the proof of Lemma 7.3 we see that the right side is asymptotically equivalent to  $b \log^2(1-t_j)$ . Now, if we had  $\delta(\zeta) \neq 0$ , then Lemma 12.3 would give  $\log |f_0(\zeta t_j)| \leq -c \log(1-t_j)$  for some  $c \in \mathbb{R}_{>0}$ , a contradiction.

To explicitly find an equation with  $s_0(z)$  as desired, note that for each  $\zeta \in \mathcal{U} \setminus \mathcal{U}_k$  that is a root of  $q_0(z)$ , we have found some k-Mahler equation, (12.3), for f(z) with  $r_0(\zeta) \neq 0$ . Taking the greatest common divisor of  $q_0(z)$  and all these  $r_0(z)$  as  $\zeta$  varies over the roots, we obtain the desired equation.

We have now shown that it is possible to decide algorithmically which of cases (1) and (2) of Theorem 1.1 a given Mahler function  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  falls into. Suppose now that f(z) is k-regular. In this case, we wish to also decide whether f(z) belongs to class (3), (4), or (5) of Theorem 1.1.

## 12.1. From k-Mahler equations to linear representations

We have represented an arbitrary k-Mahler function f(z) by a k-Mahler equation and sufficiently many initial coefficients. If f(z) is k-regular, it is more natural to represent the sequence of coefficients by a linear representation. We show that such a linear representation is computable from a k-Mahler equation satisfied by f(z). Recall that  $\Delta_r$  with  $r \in \Sigma_k$  denotes the Cartier operators (Definition 6.3).

<span id="page-40-0"></span>**Lemma 12.5.** Let  $f_1(z), \ldots, f_d(z) \in \overline{\mathbb{Q}}[\![z]\!]$  with  $f_i(z) = \sum_{n=0}^{\infty} a_{i,n} z^n$ . Suppose that, for every  $r \in \Sigma_k$  and every  $1 \le i \le d$ , there are explicitly known coefficients  $\lambda_{r,1}, \ldots, \lambda_{r,d}$  in  $\overline{\mathbb{Q}}$  such that

$$\Delta_r(f_i(z)) = \lambda_{r,1,i} f_1(z) + \dots + \lambda_{r,d,i} f_d(z).$$

Then we get an explicit linear representation for the k-regular sequence  $(a_{1,n})_{n\geq 0}$ .

*Proof.* Let  $\mu: \Sigma_k^* \to \overline{\mathbb{Q}}^{d \times d}$  be defined by

$$\mu(r) := \begin{pmatrix} \lambda_{r,1,1} & \dots & \lambda_{r,1,d} \\ \vdots & \ddots & \vdots \\ \lambda_{r,d,1} & \dots & \lambda_{r,d,d} \end{pmatrix} \quad \text{and let} \quad \mathbf{a}(n) := (a_{1,n}, \dots, a_{d,n}).$$

Since  $\Delta_r(f_i(z)) = \sum_{n=0}^{\infty} a_{i,kn+r} z^n$ , we obtain  $\mathbf{a}(kn+r) = \mathbf{a}(n)\mu(r)$  for  $r \in \Sigma_k$ . Finally, let  $e_1 = (1,0,\ldots,0)^T \in \overline{\mathbb{Q}}^{d\times 1}$ . Then  $a_{1,[w]_k} = \mathbf{a}([w]_k)e_1 = \mathbf{a}(0)\mu(w)e_1$  for all words  $w \in \Sigma_k^*$ .

<span id="page-40-1"></span>**Lemma 12.6.** Let  $p_1(z), \ldots, p_d(z) \in \overline{\mathbb{Q}}[z]$  with  $e = \max \{\deg p_1(z), \ldots, \deg p_d(z)\}$ . If  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[z]$  satisfies the k-Becker equation

$$f(z) = p_1(z)f(z^k) + \dots + p_d(z)f(z^{k^d}),$$

then a linear representation for the k-regular sequence  $(a_n)_{n\geq 0}$  is computable from  $a_0$  and  $p_1(z), \ldots, p_d(z)$ .

*Proof.* Following Becker [14, Theorem 2], we see that the  $\overline{\mathbb{Q}}$ -vector space V spanned by  $\{z^i f(z^{k^j}) : 0 \le i \le e, \ 0 \le j \le d\}$  is closed under all Cartier operators. Explicitly, if  $r \in \Sigma_k, 0 \le i \le e$ , and  $j \ge 1$ , then

$$\Delta_r(z^i f(z^{k^j})) = \Delta_r(z^i) f(z^{k^{j-1}}) \in V,$$

since  $\Delta_r(z^i) = z^{(i-r)/k}$  if  $i \equiv r \mod k$  and  $\Delta_r(z^i) = 0$  otherwise. If j = 0, then  $\deg(\Delta_r(z^i p_j(z))) \le 2e/k \le e$ , and thus

$$\Delta_r(z^i f(z)) = \Delta_r \left( \sum_{j=1}^d z^i p_j(z) f(z^{k^j}) \right) = \sum_{j=1}^d \Delta_r(z^i p_j(z)) f(z^{k^{j-1}}) \in V.$$

Since  $\Delta_r(z^i p_j(z))$  can be explicitly computed, we may apply Lemma 12.5 to find a linear representation of  $(a_n)_{n\geq 0}$ . Since  $0^i f(0^{k^j}) \in \{0, a_0\}$ , the resulting linear representation only depends on  $p_1(z), \ldots, p_d(z)$  and  $a_0$ .

It is rather non-trivial that the convolution product of k-regular sequences is again k-regular. The standard way to show this uses the module-theoretic characterization of k-regularity; see [8, Theorem 16.4.1] or [19, Proposition 5.2.7]. To see that a linear representation of the convolution product is computable from linear representations, we need to revisit this proof.

**Remark 12.7.** Using the growth-based characterization of k-regular sequences in Theorem 6.1, it is easy to show that the convolution product of k-regular sequences is k-regular. However, since this characterization already makes use of this fact that convolution products of k-regular sequences are k-regular (in Proposition 7.9), this does not actually give a new, independent proof.

<span id="page-41-0"></span>**Lemma 12.8.** Let  $(a(n))_{n\geq 0}$  and  $(b(n))_{n\geq 0}$  be two k-regular sequences in  $\overline{\mathbb{Q}}$ , each being given by a linear representation. Then a linear representation of the convolution product  $(a \star b(n))_{n\geq 0}$  is computable.

Let us recall that by definition  $a \star b(n) = \sum_{i=0}^{n} a(i)b(n-i)$ .

Proof of Lemma 12.8. For  $r \in \Sigma_k$ , let  $(\Delta_r(a)(n))_{n \ge 0}$  be the sequence defined by  $\Delta_r(a)(n) := a(kn + r)$ . The key step in the proof of Allouche and Shallit [8, Theorem 16.4.1] is the reduction (with  $r \in \Sigma_k$ )

<span id="page-41-1"></span>
$$\Delta_r(a \star b)(n) = \sum_{0 \le s \le r} \Delta_s(a) \star \Delta_{r-s}(b)(n) + \sum_{r < s \le k-1} \Delta_s(a) \star \Delta_{k+r-s}(b)(n-1). \tag{12.4}$$

We will adapt this proof to the case where a and b are given by linear representations. Without restriction we can assume that the linear representations of a and b both have the same dimension  $d \geq 0$ . After a change of basis, we may take the linear representation of a to be  $(\mathbf{a}(0), \kappa, e_1)$ , where  $\mathbf{a}(0) = (a_1(0), \ldots, a_d(0))$  with  $a_1(0) = a(0)$ , where  $e_1 = (1, 0, \ldots, 0)^T$ , and where  $\kappa \colon \Sigma_k^* \to \overline{\mathbb{Q}}^{d \times d}$  is a monoid homomorphism. Define  $\mathbf{a}(n) \coloneqq \mathbf{a}(0)\kappa(\langle n \rangle_k)$ , where  $\langle n \rangle_k \in \Sigma_k^*$  is the canonical base-k expansion of n. Then, in particular,

$$(a_1(kn+r),\ldots,a_d(kn+r)) = (a_1(n),\ldots,a_d(n))\,\kappa(r) \quad \text{for } r \in \Sigma_k.$$

For b we have a linear representation  $(\mathbf{b}(0), \lambda, e_1)$  with analogous definitions.

We construct a linear representation for  $a \star b$  of dimension  $2d^2$ . For this, we index the first set of  $d^2$  coordinates by (i, j) in lexicographic order, and the second by (i', j'), where  $1 \leq i, j \leq d$ . That is, the coordinates are indexed by  $(1, 1), (1, 2), \ldots, (d, d), (1', 1'), (1', 2'), \ldots, (d', d')$ . We use subscripts to indicate the corresponding entry of a matrix, e.g.,  $\kappa(r)_{i,j}$  is the entry in the ith row and jth column of  $\kappa(r)$ . For  $1 \leq i, j \leq d$  and  $r, s \in \Sigma_k$ , we get

$$\Delta_r(a_i) \star \Delta_s(b_j) = \left(\sum_{\ell=1}^d a_{\ell} \kappa(r)_{\ell,i}\right) \star \left(\sum_{m=1}^d b_m \lambda(s)_{m,j}\right)$$
$$= \sum_{\ell=1}^d \kappa(r)_{\ell,i} \lambda(s)_{m,j} (a_{\ell} \star b_m).$$

Using (12.4), we obtain

$$\Delta_{r}(a_{i} \star b_{j})(n) = \sum_{0 \leq s \leq r} \sum_{\ell,m=1}^{d} \kappa(s)_{\ell,i} \lambda(r-s)_{m,j} (a_{\ell} \star b_{m})(n)$$

$$+ \sum_{r < s \leq k-1} \sum_{\ell,m=1}^{d} \kappa(s)_{\ell,i} \lambda(k+r-s)_{m,j} (a_{\ell} \star b_{m})(n-1)$$

$$= \sum_{\ell,m=1}^{d} \Big( \sum_{0 \leq s \leq r} \kappa(s)_{\ell,i} \lambda(r-s)_{m,j} \Big) (a_{\ell} \star b_{m})(n)$$

$$+ \sum_{\ell,m=1}^{d} \Big( \sum_{r < s < k-1} \kappa(s)_{\ell,i} \lambda(k+r-s)_{m,j} \Big) (a_{\ell} \star b_{m})(n-1).$$

Further, note that if  $r \ge 1$ , then  $a_i \star b_j(kn+r-1) = \Delta_{r-1}(a_i \star b_j)(n)$ . For r=0 we have  $a_i \star b_j(kn-1) = a_i \star b_j(k(n-1) + (k-1)) = \Delta_{k-1}(a_i \star b_j)(n-1)$ . In this case, in (12.4), the second sum vanishes, and we again obtain  $a_i \star b_j(kn-1)$  as a linear combination of the  $a_\ell \star b_m(n-1)$ , namely,

$$\Delta_{k-1}(a_i \star b_j)(n-1) = \sum_{\ell,m}^{d} \left( \sum_{0 \le s \le k-1} \kappa(s)_{\ell,i} \lambda(k-1-s)_{m,j} \right) (a_{\ell} \star b_m)(n-1).$$

For two  $d \times d$  matrices A, B, the Kronecker product  $A \otimes B$  is the  $d^2 \times d^2$  matrix defined by  $(A \otimes B)_{(i,j),(\ell,m)} = A_{i,\ell}B_{j,m}$ . For  $r \in \Sigma_k$  with  $r \neq 0$ , we define the  $2d^2 \times 2d^2$  matrix  $\mu(r)$  by the block structure

$$\mu(r) := \begin{pmatrix} \sum_{0 \leq s \leq r} \kappa(s) \otimes \lambda(r-s) & \sum_{0 \leq s \leq r} \kappa(s) \otimes \lambda(r-1-s) \\ \sum_{r < s \leq k-1} \kappa(s) \otimes \lambda(k+r-s) & \sum_{r < s \leq k-1} \kappa(s) \otimes \lambda(k+r-1-s) \end{pmatrix}.$$

Similarly

$$\mu(0) := \begin{pmatrix} \kappa(0) \otimes \lambda(0) & 0 \\ \sum_{s=1}^{k-1} \kappa(s) \otimes \lambda(k-s) & \sum_{s=0}^{k-1} \kappa(s) \otimes \lambda(k-1-s) \end{pmatrix}.$$

Define for each  $n \ge 0$  the  $2d^2$  row vector  $\mathbf{v}(n)$  by  $\mathbf{v}(n)_{(\ell,m)} = a_{\ell} \star b_m(n)$  and  $\mathbf{v}(n)_{(\ell',m')} = a_{\ell} \star b_m(n-1)$ . Then

$$\mathbf{v}(kn+r) = \mathbf{v}(n)\mu(r)$$
.

Now  $\mathbf{v}_{(1,1)}(n) = a_1 \star b_1(n) = a \star b(n)$ . Thus, the triple  $(\mathbf{v}(0), \mu, e_{(1,1)})$ , where  $e_{(1,1)}$  is the  $2d^2$  column vector with 1 in the coordinate (1,1) and zeroes everywhere else, is a linear representation for  $a \star b$ .

**Proposition 12.9.** Let  $f(z) = \sum_{n=0}^{\infty} a_n z^n \in \overline{\mathbb{Q}}[\![z]\!]$  be k-regular, given by a k-Mahler equation, the minimal  $n_0 \geq 0$  with  $a_{n_0} \neq 0$ , and the value  $a_{n_0}$ . Then a linear representation for the k-regular sequence  $(a_n)_{n\geq 0}$  is computable.

*Proof.* From a linear representation of  $(a_n)_{n\geq n_0}$  it is easy to find one for  $(a_n)_{n\geq 0}$ . We may therefore without restriction assume  $n_0 = 0$ . (An explicit k-Mahler equation for this power series can be found using [2, Lemma 6.1].)

Using Propositions 12.2 and 12.4, we can further find a k-Mahler equation

$$p_0(z) f(z) = p_1(z) f(z^k) + \dots + p_d f(z^{k^d}),$$

with  $p_0(z), \ldots, p_d(z) \in \overline{\mathbb{Q}}[z]$ , with  $p_0(z)$  and  $p_d(z)$  coprime, and with the property that all roots of  $p_0(z)$  are contained in  $\mathcal{U}_k$ . In particular, we may assume  $p_0(0) = 1$ .

Now Theorem 3.8 gives a decomposition

$$f(z) = g(z) \left( \prod_{i=0}^{\infty} p_0(z^{k^i}) \right)^{-1},$$

where g(z) is k-Becker, and a k-Becker equation for g(z) can be computed. Lemma 12.6 yields a linear representation for the coefficient sequence of g(z). Factoring  $p_0(z)$  into linear factors of the form  $1 - z\zeta^{-1}$  with  $\zeta \in \mathcal{U}_k$ , we recall that  $\prod_{i=0}^{\infty} (1 - z^{k^i}\zeta^{-1})^{-1}$  is k-regular. Indeed, by [2, Proposition 7.8], this infinite product factors as a polynomial and a k-Becker function (both computable). Using Lemma 12.8 we find a linear representation for  $\prod_{i=0}^{\infty} (1-z^{k^i}\zeta^{-1})^{-1}$ . Finally, Lemma 12.8 allows us to find a linear representation for f(z) itself.

#### 12.2. Tame and finite semigroups

From a linear representation, a minimal linear representation is computable, and we may now assume that the k-regular sequence  $(a_n)_{n\geq 0}$  is given by such a minimal linear representation  $(u,\mu,v)$ . To decide which of cases (3)–(5) of Theorem 1.1 the sequence belongs to, it now suffices to decide whether or not the finitely generated matrix semigroup  $\mu(\Sigma_k^*)$  is finite, respectively, tame.

For this, we first need the following two lemmas.

<span id="page-43-1"></span>**Lemma 12.10.** Let  $A_1, \ldots, A_t \in \overline{\mathbb{Q}}^{d \times d}$ . It is possible to decide whether or not the matrices  $A_1, \ldots, A_t$  have a proper non-zero common invariant subspace, and if so, to compute one.

*Proof.* This can be done using exterior powers and Gröbner bases; see Arapura and Peterson [13]. A model-theoretic approach is given by Pastuszak [39]. Both papers discuss the history of this problem.

<span id="page-43-0"></span>**Lemma 12.11.** Let K be a number field and  $d \ge 0$ . For every  $r \ge 0$ , there exists a computable n = n(r, K) with the following property: if  $S \subseteq K^{d \times d}$  is a finite semigroup generated by r matrices, then  $\#S \le n$ .

*Proof.* By a result of Mandel and Simon [35, Theorem 1.2] there exists such a bound n(r, K, g), which however also depends on the maximal size g of a subgroup of S. Over

a number field, Schur [\[43\]](#page-46-12) proved that there exists an explicit bound on the size of a finite subgroup of GL<sup>d</sup> .K/, so we can bound g independently of . (See also the (largely expository) article [\[28\]](#page-45-22) for this and later results.)

Proposition 12.12. *Let* Q dd *be a finitely generated matrix semigroup, given by a finite set of generators. It is decidable whether or not is*

- (1) *finite,*
- (2) *tame.*

*Proof.* Let A1; : : : ; A<sup>l</sup> be the given set of generators for , and let K be the number field generated by all the coefficients of the matrices A<sup>i</sup> . Then K<sup>d</sup>d and it suffices to consider the problem over the field K.

- (1) With the bound from Lemma [12.11,](#page-43-0) one can decide whether or not is finite.
- (2) This problem can be reduced to the finiteness problem using Lemma [8.5.](#page-28-0) Indeed, by iterated application of Lemma [12.10,](#page-43-1) we may decompose K<sup>d</sup>-<sup>1</sup> D V<sup>1</sup> ˚ ˚ V<sup>s</sup> with each V<sup>i</sup> an -invariant subspace that contains no proper, non-zero -invariant subspace. Then Lemma [8.5](#page-28-0) implies that is tame if and only if jV<sup>i</sup> is finite for each 1 i s. This can be decided using (1).

*Acknowledgments.* Part of the research was conducted while Smertnig was visiting University of Waterloo; he would like to extend his thanks for their hospitality.

*Funding.* This project has received funding from the European Research Council (ERC) under the European Union's Horizon 2020 research and innovation program under the Grant Agreement No 648132. Smertnig was supported by the Austrian Science Fund (FWF) project J4079-N32.

# References

- <span id="page-44-2"></span>[1] Adamczewski, B.: Mahler's method. Doc. Math. (Extra Volume Mahler Selecta), 95–122 (2019) Zbl [1451.11002](https://zbmath.org/?q=an:1451.11002)
- <span id="page-44-6"></span>[2] Adamczewski, B., Bell, J. P.: A problem about Mahler functions. Ann. Scuola Norm. Sup. Pisa Cl. Sci. (5) 17, 1301–1355 (2017) Zbl [1432.11086](https://zbmath.org/?q=an:1432.11086) MR [3752528](https://mathscinet.ams.org/mathscinet-getitem?mr=3752528)
- <span id="page-44-0"></span>[3] Adamczewski, B., Dreyfus, T., Hardouin, C.: Hypertranscendence and linear difference equations. J. Amer. Math. Soc. 34, 475–503 (2021) Zbl [1479.39004](https://zbmath.org/?q=an:1479.39004) MR [4280865](https://mathscinet.ams.org/mathscinet-getitem?mr=4280865)
- <span id="page-44-3"></span>[4] Adamczewski, B., Dreyfus, T., Hardouin, C., Wibmer, M.: Algebraic independence and linear difference equations. J. Eur. Math. Soc., to appear; arXiv[:2010.09266](https://arxiv.org/abs/2010.09266)
- <span id="page-44-1"></span>[5] Adamczewski, B., Faverjon, C.: Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques. Proc. London Math. Soc. (3) 115, 55–90 (2017) Zbl [1440.11132](https://zbmath.org/?q=an:1440.11132) MR [3669933](https://mathscinet.ams.org/mathscinet-getitem?mr=3669933)
- <span id="page-44-7"></span>[6] Adamczewski, B., Faverjon, C.: Méthode de Mahler, transcendance et relations linéaires: aspects effectifs. J. Théor. Nombres Bordeaux 30, 557–573 (2018) Zbl [1441.11179](https://zbmath.org/?q=an:1441.11179) MR [3891327](https://mathscinet.ams.org/mathscinet-getitem?mr=3891327)
- <span id="page-44-4"></span>[7] Adamczewski, B., Faverjon, C.: Mahler's method in several variables and finite automata. arXiv[:2012.08283](https://arxiv.org/abs/2012.08283) (2020)
- <span id="page-44-5"></span>[8] Allouche, J.-P., Shallit, J.: Automatic Sequences: Theory, Applications, Generalizations. Cambridge Univ. Press, Cambridge (2003) Zbl [1086.11015](https://zbmath.org/?q=an:1086.11015) MR [1997038](https://mathscinet.ams.org/mathscinet-getitem?mr=1997038)

- <span id="page-45-5"></span>[9] Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. Theoret. Computer Sci. 98, 163– 197 (1992) Zbl [0774.68072](https://zbmath.org/?q=an:0774.68072) MR [1166363](https://mathscinet.ams.org/mathscinet-getitem?mr=1166363)
- <span id="page-45-11"></span>[10] Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. II. Theoret. Computer Sci. 307, 3–29 (2003) Zbl [1058.68066](https://zbmath.org/?q=an:1058.68066) MR [2014728](https://mathscinet.ams.org/mathscinet-getitem?mr=2014728)
- <span id="page-45-1"></span>[11] André, Y.: Séries Gevrey de type arithmétique. I. Théorèmes de pureté et de dualité. Ann. of Math. (2) 151, 705–740 (2000) Zbl [1037.11049](https://zbmath.org/?q=an:1037.11049)
- <span id="page-45-2"></span>[12] André, Y.: Séries Gevrey de type arithmétique. II. Transcendance sans transcendance. Ann. of Math. (2) 151, 741–756 (2000) Zbl [1037.11050](https://zbmath.org/?q=an:1037.11050) MR [1765708](https://mathscinet.ams.org/mathscinet-getitem?mr=1765708)
- <span id="page-45-21"></span>[13] Arapura, D., Peterson, C.: The common invariant subspace problem: an approach via Gröbner bases. Linear Algebra Appl. 384, 1–7 (2004) Zbl [1067.15002](https://zbmath.org/?q=an:1067.15002) MR [2055339](https://mathscinet.ams.org/mathscinet-getitem?mr=2055339)
- <span id="page-45-14"></span>[14] Becker, P.-G.: k-regular power series and Mahler-type functional equations. J. Number Theory 49, 269–286 (1994) Zbl [0821.11013](https://zbmath.org/?q=an:0821.11013) MR [1307967](https://mathscinet.ams.org/mathscinet-getitem?mr=1307967)
- <span id="page-45-17"></span>[15] Bell, J. P.: A gap result for the norms of semigroups of matrices. Linear Algebra Appl. 402, 101–110 (2005) Zbl [1074.15033](https://zbmath.org/?q=an:1074.15033) MR [2141076](https://mathscinet.ams.org/mathscinet-getitem?mr=2141076)
- <span id="page-45-6"></span>[16] Bell, J. P., Chyzak, F., Coons, M., Dumas, P.: Becker's conjecture on Mahler functions. Trans. Amer. Math. Soc. 372, 3405–3423 (2019) Zbl [1475.30006](https://zbmath.org/?q=an:1475.30006) MR [3988615](https://mathscinet.ams.org/mathscinet-getitem?mr=3988615)
- <span id="page-45-19"></span>[17] Bell, J. P., Coons, M., Hare, K. G.: The minimal growth of a k-regular sequence. Bull. Austral. Math. Soc. 90, 195–203 (2014) Zbl [1348.11023](https://zbmath.org/?q=an:1348.11023)
- <span id="page-45-18"></span>[18] Bell, J. P., Coons, M., Hare, K. G.: Growth degree classification for finitely generated semigroups of integer matrices. Semigroup Forum 92, 23–44 (2016) Zbl [1356.20034](https://zbmath.org/?q=an:1356.20034) MR [3448399](https://mathscinet.ams.org/mathscinet-getitem?mr=3448399)
- <span id="page-45-13"></span>[19] Berstel, J., Reutenauer, C.: Noncommutative Rational Series with Applications. Encyclopedia Math. Appl. 137, Cambridge Univ. Press, Cambridge (2011) Zbl [1250.68007](https://zbmath.org/?q=an:1250.68007) MR [2760561](https://mathscinet.ams.org/mathscinet-getitem?mr=2760561)
- <span id="page-45-7"></span>[20] Bombieri, E., Gubler, W.: Heights in Diophantine Geometry. New Math. Monogr. 4, Cambridge Univ. Press, Cambridge (2006) Zbl [1115.11034](https://zbmath.org/?q=an:1115.11034)
- <span id="page-45-9"></span>[21] de Bruijn, N. G.: On Mahler's partition problem. Nederl. Akad. Wetensch. Proc. 51, 659–669 = Indag. Math. 10, 210–220 (1948) Zbl [0030.34502](https://zbmath.org/?q=an:0030.34502) MR [25502](https://mathscinet.ams.org/mathscinet-getitem?mr=25502)
- <span id="page-45-4"></span>[22] Cobham, A.: On the Hartmanis–Stearns problem for a class of tag machines. In: Conference Record of 1968 Ninth Annual Symposium on Switching and Automata Theory, Schenectady, NY, 51–60 (1968)
- <span id="page-45-12"></span>[23] Dumas, P.: Récurrences mahlériennes, suites automatiques, études asymptotiques. INRIA, Rocquencourt (1993) MR [1346304](https://mathscinet.ams.org/mathscinet-getitem?mr=1346304)
- <span id="page-45-10"></span>[24] Dumas, P., Flajolet, P.: Asymptotique des récurrences mahlériennes: le cas cyclotomique. J. Théor. Nombres Bordeaux 8, 1–30 (1996) Zbl [0869.11080](https://zbmath.org/?q=an:0869.11080) MR [1399944](https://mathscinet.ams.org/mathscinet-getitem?mr=1399944)
- <span id="page-45-20"></span>[25] Evertse, J.-H., Gyory, K.: Unit Equations in Diophantine Number Theory. Cambridge Stud. ˝ Adv. Math. 146, Cambridge Univ. Press, Cambridge (2015) Zbl [1339.11001](https://zbmath.org/?q=an:1339.11001) MR [3524535](https://mathscinet.ams.org/mathscinet-getitem?mr=3524535)
- <span id="page-45-15"></span>[26] Fernandes, G.: Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka. Ann. Inst. Fourier (Grenoble) 68, 2553–2580 (2018) Zbl [1436.11087](https://zbmath.org/?q=an:1436.11087) MR [3897974](https://mathscinet.ams.org/mathscinet-getitem?mr=3897974)
- <span id="page-45-0"></span>[27] Flajolet, P., Sedgewick, R.: Analytic Combinatorics. Cambridge Univ. Press, Cambridge (2009) Zbl [1165.05001](https://zbmath.org/?q=an:1165.05001) MR [2483235](https://mathscinet.ams.org/mathscinet-getitem?mr=2483235)
- <span id="page-45-22"></span>[28] Guralnick, R. M., Lorenz, M.: Orders of finite groups of matrices. In: Groups, Rings and Algebras, Contemp. Math. 420, Amer. Math. Soc., Providence, RI, 141–161 (2006) Zbl [1203.20042](https://zbmath.org/?q=an:1203.20042) MR [2279238](https://mathscinet.ams.org/mathscinet-getitem?mr=2279238)
- <span id="page-45-8"></span>[29] Krenn, D., Shallit, J.: Decidability and k-regular sequences. Theoret. Computer Sci. 907, 34–44 (2022) Zbl [07477123](https://zbmath.org/?q=an:07477123) MR [4383214](https://mathscinet.ams.org/mathscinet-getitem?mr=4383214)
- <span id="page-45-16"></span>[30] Krull, W.: Parameterspezialisierung in Polynomringen. II. Das Grundpolynom. Arch. Math. (Basel) 1, 129–137 (1948) Zbl [0034.16801](https://zbmath.org/?q=an:0034.16801) MR [32587](https://mathscinet.ams.org/mathscinet-getitem?mr=32587)
- <span id="page-45-3"></span>[31] Mahler, K.: Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichungen. Math. Ann. 101, 342–366 (1929) Zbl [55.0115.01](https://zbmath.org/?q=an:55.0115.01)

- [32] Mahler, K.: Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen. Math. Z. 32, 545–585 (1930) Zbl [56.0186.01](https://zbmath.org/?q=an:56.0186.01) MR [1545184](https://mathscinet.ams.org/mathscinet-getitem?mr=1545184)
- <span id="page-46-1"></span>[33] Mahler, K.: Über das Verschwinden von Potenzreihen mehrerer Veränderlichen in speziellen Punktfolgen. Math. Ann. 103, 573–587 (1930) Zbl [56.0185.03](https://zbmath.org/?q=an:56.0185.03) MR [1512638](https://mathscinet.ams.org/mathscinet-getitem?mr=1512638)
- <span id="page-46-4"></span>[34] Mahler, K.: On a special functional equation. J. London Math. Soc. 15, 115–123 (1940) Zbl [66.0563.02](https://zbmath.org/?q=an:66.0563.02) MR [2921](https://mathscinet.ams.org/mathscinet-getitem?mr=2921)
- <span id="page-46-11"></span>[35] Mandel, A., Simon, I.: On finite semigroups of matrices. Theoret. Computer Sci. 5, 101–111 (1977/78) Zbl [0368.20049](https://zbmath.org/?q=an:0368.20049) MR [473070](https://mathscinet.ams.org/mathscinet-getitem?mr=473070)
- <span id="page-46-9"></span>[36] McNaughton, R., Zalcstein, Y.: The Burnside problem for semigroups. J. Algebra 34, 292–299 (1975) Zbl [0302.20054](https://zbmath.org/?q=an:0302.20054) MR [374301](https://mathscinet.ams.org/mathscinet-getitem?mr=374301)
- <span id="page-46-5"></span>[37] Nishioka, K.: New approach in Mahler's method. J. Reine Angew. Math. 407, 202–219 (1990) Zbl [0694.10035](https://zbmath.org/?q=an:0694.10035) MR [1048535](https://mathscinet.ams.org/mathscinet-getitem?mr=1048535)
- <span id="page-46-8"></span>[38] Nishioka, K.: Mahler Functions and Transcendence. Lecture Notes in Math. 1631, Springer, Berlin (1996) Zbl [0876.11034](https://zbmath.org/?q=an:0876.11034) MR [1439966](https://mathscinet.ams.org/mathscinet-getitem?mr=1439966)
- <span id="page-46-10"></span>[39] Pastuszak, G.: The common invariant subspace problem and Tarski's theorem. Electron. J. Linear Algebra 32, 343–356 (2017) Zbl [1375.15017](https://zbmath.org/?q=an:1375.15017) MR [3722552](https://mathscinet.ams.org/mathscinet-getitem?mr=3722552)
- <span id="page-46-6"></span>[40] Philippon, P.: Critères pour l'indépendance algébrique. Inst. Hautes Études Sci. Publ. Math. 64, 5–52 (1986) Zbl [0615.10044](https://zbmath.org/?q=an:0615.10044) MR [876159](https://mathscinet.ams.org/mathscinet-getitem?mr=876159)
- <span id="page-46-7"></span>[41] Philippon, P.: Critères pour l'indépendance algébrique dans les anneaux diophantiens. C. R. Acad. Sci. Paris Sér. I Math. 315, 511–515 (1992) Zbl [0781.13011](https://zbmath.org/?q=an:0781.13011) MR [1181282](https://mathscinet.ams.org/mathscinet-getitem?mr=1181282)
- <span id="page-46-2"></span>[42] Philippon, P.: Groupes de Galois et nombres automatiques. J. London Math. Soc. (2) 92, 596– 614 (2015) Zbl [1391.11087](https://zbmath.org/?q=an:1391.11087) MR [3431652](https://mathscinet.ams.org/mathscinet-getitem?mr=3431652)
- <span id="page-46-12"></span>[43] Schur, I.: Über eine Klasse von endlichen Gruppen linearer Substitutionen. Sitzungsber. Königl. Preuss. Akad. Wiss. Berlin 1905, 77–91 JFM [36.0194.02](https://zbmath.org/?q=an:36.0194.02)
- <span id="page-46-0"></span>[44] Siegel, C. L.: Über einige Anwendungen diophantischer Approximationen. Abh. Preuss. Akad. Wiss. Phys.-Math. Kl. 1929, no. 1, 70 pp. JFM [56.0180.05](https://zbmath.org/?q=an:56.0180.05)
- <span id="page-46-3"></span>[45] Waldschmidt, M.: Diophantine Approximation on Linear Algebraic Groups. Grundlehren Math. Wiss. 326, Springer, Berlin (2000) Zbl [0944.11024](https://zbmath.org/?q=an:0944.11024) MR [1756786](https://mathscinet.ams.org/mathscinet-getitem?mr=1756786)